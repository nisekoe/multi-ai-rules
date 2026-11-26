#!/usr/bin/env python3
"""核对公开源目录或 ZIP 的文件清单及文本。通过后可以从已检查的字节生成 ZIP。"""
from __future__ import annotations

import argparse
import hashlib
import re
import stat
import sys
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
ZIP_ROOT = "multi-ai-rules/"
MAX_FILE_BYTES = 2 * 1024 * 1024
MUST_INCLUDE = frozenset({
    ".gitignore", "LICENSE", "README.md", "SETUP.md", "SANITIZATION.md",
    "bin/mar.cmd", "config/hosts.example.json", "core/CORE.md", "docs/DESIGN.md",
    "examples/archive/rules/交付确认.md", "examples/archive/tools/demo_echo.py",
    "examples/cards/planner.md", "examples/cards/reviewer.md",
    "index/changelog.json", "index/index.json", "index/releases/v1/slices.json",
    "index/tags.json", "packs/投递包.md", "packs/收工包.md", "packs/查找包.md",
    "roles/README.md", "roles/template.md", "tests/test_mar.py",
    "tools/check_release.py", "tools/init_demo.py", "tools/mar.py", "tools/mar_core.py",
})
ALLOWED_DIRS = frozenset(
    parent.as_posix()
    for name in MUST_INCLUDE for parent in Path(name).parents
    if parent != Path(".")
)
VERSION_DIR = re.compile(r"index/releases/v[1-9][0-9]*")
VERSION_FILE = re.compile(VERSION_DIR.pattern + r"/slices\.json")
HOST_PATH = re.compile(
    r"""(?<![\w])(?:[A-Za-z]:[\\/]+|/(?:Users|home|mnt|Volumes|private)/)[^\s<>"']+""",
    re.IGNORECASE,
)
TEST_PATH = re.compile(r"X:[\\/]+example[\\/]+")
TEXT_CHECKS = {
    "网络地址": re.compile(r"(?<![\w.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![\w.])|\blocalhost:[0-9]{2,5}\b", re.I),
    "网络共享路径": re.compile(r"(?<![\w/:\\])\\{2,4}[a-zA-Z0-9_-]+\\{1,2}[a-zA-Z0-9_-]+"),
    "邮箱": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
    "凭据格式": re.compile(
        r"\b(?:sk-[a-zA-Z0-9_-]{20,}|gh[pousr]_[a-zA-Z0-9]{20,}|github_pat_[a-zA-Z0-9_]{20,}"
        r"|AKIA[A-Z0-9]{16}|xox[a-z]-[a-zA-Z0-9-]{20,})\b"
        r"|-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----"
    ),
    "凭据赋值": re.compile(
        r"""\b(?:token|api[-_]?key|secret|password|authorization)\b["']?\s*[:=]\s*["'][^"'\r\n]{12,}["']""",
        re.I,
    ),
}


def allowed_file(name: str) -> bool:
    return name in MUST_INCLUDE or VERSION_FILE.fullmatch(name) is not None


def read_tree(root: Path, issues: list[str]) -> dict[str, bytes]:
    files: dict[str, bytes] = {}

    def visit(directory: Path) -> None:
        for path in sorted(directory.iterdir()):
            name = path.relative_to(root).as_posix()
            attributes = path.lstat()
            if name == ".git":
                continue  # 工作树内容验收，Git 历史需单独审查。
            if path.is_symlink() or getattr(attributes, "st_file_attributes", 0) & 0x400:
                issues.append(f"{name}：发布目录发现链接")
            elif stat.S_ISDIR(attributes.st_mode):
                if name in ALLOWED_DIRS or VERSION_DIR.fullmatch(name):
                    visit(path)
                else:
                    issues.append(f"{name}/：目录未列入发布清单")
            elif not allowed_file(name):
                issues.append(f"{name}：文件未列入发布清单")
            elif not stat.S_ISREG(attributes.st_mode) or attributes.st_size > MAX_FILE_BYTES:
                issues.append(f"{name}：文件类型或体积超出发布范围")
            else:
                with path.open("rb") as stream:
                    files[name] = stream.read(MAX_FILE_BYTES + 1)

    visit(root)
    return files


def read_archive(path: Path, issues: list[str]) -> dict[str, bytes]:
    files: dict[str, bytes] = {}
    with zipfile.ZipFile(path) as archive:
        if archive.comment:
            issues.append("ZIP 包含额外注释")
        for entry in archive.infolist():
            name = entry.filename.removeprefix(ZIP_ROOT)
            mode = entry.external_attr >> 16
            if entry.orig_filename != entry.filename or not entry.filename.startswith(ZIP_ROOT) or not allowed_file(name):
                issues.append(f"{entry.filename}：ZIP 条目未列入发布清单")
            elif name in files:
                issues.append(f"{name}：ZIP 中存在重复条目")
            elif stat.S_IFMT(mode) not in (0, stat.S_IFREG) or entry.file_size > MAX_FILE_BYTES:
                issues.append(f"{name}：ZIP 条目类型或体积超出发布范围")
            elif entry.comment or entry.extra:
                issues.append(f"{name}：ZIP 条目含额外元数据")
            else:
                with archive.open(entry) as stream:
                    files[name] = stream.read(MAX_FILE_BYTES + 1)
    return files


def inspect_text(files: dict[str, bytes], private_terms: list[str], issues: list[str]) -> None:
    for missing in sorted(MUST_INCLUDE - files.keys()):
        issues.append(f"{missing}：缺少发布文件")
    for name, data in sorted(files.items()):
        if len(data) > MAX_FILE_BYTES:
            issues.append(f"{name}：文件体积超出发布范围")
            continue
        try:
            body = data.decode("utf-8")
        except UnicodeDecodeError:
            issues.append(f"{name}：发布文件须为 UTF-8 文本")
            continue
        if body.startswith("\ufeff") or any(ord(char) < 32 and char not in "\t\n\r" for char in body):
            issues.append(f"{name}：存在 BOM 或控制字符")
        for number, line in enumerate([name, *body.splitlines()]):
            location = f"{name}:{number}" if number else name
            if any(term in line.casefold() for term in private_terms):
                issues.append(f"{location}：命中本地敏感词清单")
            if any(name != "tests/test_mar.py" or not TEST_PATH.match(hit.group())
                   for hit in HOST_PATH.finditer(line)):
                issues.append(f"{location}：发现绝对路径")
            for label, pattern in TEXT_CHECKS.items():
                if pattern.search(line):
                    issues.append(f"{location}：发现可能的{label}")


def build_archive(path: Path, files: dict[str, bytes]) -> None:
    with zipfile.ZipFile(path, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for name, data in sorted(files.items()):
            entry = zipfile.ZipInfo(ZIP_ROOT + name)
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, data, compress_type=zipfile.ZIP_DEFLATED)


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deny-file", type=Path, help="库外的敏感词清单，每行一个")
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--zip", type=Path, help="检查已有的公开 ZIP")
    action.add_argument("--build", type=Path, help="检查通过后写入新的 ZIP 文件")
    args = parser.parse_args()

    try:
        issues: list[str] = []
        terms = []
        if args.deny_file:
            terms = [line.strip().casefold() for line in args.deny_file.read_text(
                encoding="utf-8-sig").splitlines() if line.strip()]
        files = read_archive(args.zip, issues) if args.zip else read_tree(ROOT, issues)
        inspect_text(files, terms, issues)
        if issues:
            print("\n".join(issues), file=sys.stderr)
            print(f"发布检查未通过，发现 {len(issues)} 项。", file=sys.stderr)
            return 1

        print(f"发布检查通过，共 {len(files)} 个文件。")
        if args.build:
            build_archive(args.build, files)
            digest = hashlib.sha256(args.build.read_bytes()).hexdigest()
            print(f"SHA-256 {digest}  {args.build}")
    except (OSError, UnicodeError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
        print(f"发布检查失败：{error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
