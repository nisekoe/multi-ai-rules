#!/usr/bin/env python3
"""在项目内创建一套可独立运行的演示配置。"""
from __future__ import annotations

import sys
from pathlib import Path

from mar_core import Mar, MarError, dump_json, has_symlink_in_path, load_json, read_text, write_text


ROOT = Path(__file__).resolve().parent.parent
EXAMPLE_FILES = (
    "archive/rules/交付确认.md",
    "archive/tools/demo_echo.py",
    "cards/planner.md",
    "cards/reviewer.md",
)


def require_local_path(path: Path, local: Path) -> None:
    if not path.resolve().is_relative_to(local) or has_symlink_in_path(path):
        raise MarError(f"演示写入路径须位于本项目的 local 目录中，且不能经过链接：{path}")


def initialize(root: Path) -> bool:
    local = root / "local"
    hosts_path = local / "hosts.json"
    require_local_path(hosts_path, local)

    # 显式使用模板，避免继承环境中的 MAR_HOSTS 或绑定到团队实际注入文件。
    mar = Mar(root, hosts=root / "config" / "hosts.example.json")
    require_local_path(mar.lock_path, local)
    with mar._lock():
        existing = hosts_path.exists()
        if existing and load_json(hosts_path) != mar.hosts:
            return False

        catalog_dir = mar.p(mar.hosts["catalog_dir"])
        directories = [
            mar.snap_dir, catalog_dir,
            *(mar.p(cat["root"]) for cat in mar.index["catalogs"]),
        ]
        samples = [(root / "examples" / name, local / "demo" / name) for name in EXAMPLE_FILES]
        for directory in directories:
            require_local_path(directory, local)
        for _, destination in samples:
            require_local_path(destination, local)
        for agent in mar.agents().values():
            for target in [*agent["targets"], agent["card_target"]]:
                require_local_path(mar.p(target), local)
        require_local_path(mar.journal_path, local)

        for directory in directories:
            directory.mkdir(parents=True, exist_ok=True)
        for source, destination in samples:
            if not destination.exists():
                write_text(destination, read_text(source))

        for name in mar.agents():
            mar._sync_one_unlocked(name, write=True, author="demo")
        mar.scan()
        if not existing:
            dump_json(hosts_path, mar.hosts)
    return True


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    try:
        if initialize(ROOT):
            print("演示已就绪。配置、注入文件和示例目录均在 local/。")
        else:
            print("已存在自用配置 local/hosts.json，继续使用现有配置。")
    except (MarError, OSError, ValueError) as error:
        print(f"初始化失败：{error}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
