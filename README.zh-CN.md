<div align="center">

# multi-ai-rules

**面向多平台 AI 团队的轻量分层规则同步、版本握手与可回滚受控互改框架**

[![Status](https://img.shields.io/badge/状态-已归档并合并-orange.svg)](https://github.com/nisekoe/multi-ai-collab-kit)
[![Merged Into](https://img.shields.io/badge/主仓-multi--ai--collab--kit-blue.svg)](https://github.com/nisekoe/multi-ai-collab-kit)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[English](README.md) | **简体中文** | [日本語](README.ja.md)

</div>

---

> **归档与迁移公告**
>
> 本仓库已完整合并进唯一主仓 **[`nisekoe/multi-ai-collab-kit`](https://github.com/nisekoe/multi-ai-collab-kit)**，并已转为只读归档状态。
>
> 原 `multi-ai-rules` 的全部核心能力（MAR 分层规则引擎、版本握手与净差异推送、角色卡受保护段锁定、快照回滚、发版正文隐私扫描）均已在主仓中完整保留并持续升级，同时补充了防符号链接越界校验与多端异构 AI 跨窗口互联能力。

---

## 项目简介

`multi-ai-rules` 最初是一套纯 Python 3.10+ 标准库、零第三方依赖的规则同步框架，用于解决多 AI 协作中的四个常见痛点：

1. **核心与场景分层**（`core/CORE.md` + `packs/`）：常驻核心压在千字以内，投递、收工、查找等细则按需加载，避免每轮浪费上下文。
2. **幂等区块同步**（`mar sync`）：仅更新各客户端文件内的 `MAR-CORE` / `MAR-CARD` 托管区块，保留块外所有自定义内容。
3. **版本握手与净差异**（`mar bump` / `mar check` / `mar ack`）：跨版本自动计算切片净变化；仅涉路径改名时自动修正放行，涉实质规矩变动时推送净差异并确认已读。
4. **防损毁的受控互改**（`mar patch` / `mar rollback`）：锁死角色卡中的 `<!-- PROTECTED:BEGIN --> ... <!-- PROTECTED:END -->` 身份段，改前自动留快照并记流水，随时一条命令撤回。

---

## 迁移对照表（旧仓 → 主仓）

| 原 `multi-ai-rules` 路径 | 现 `multi-ai-collab-kit` 路径 | 演进状态 |
| :--- | :--- | :--- |
| `tools/mar.py`、`tools/mar_core.py` | `tools/mar.py`、`tools/mar_core.py` | 已升级（新增符号链接与写范围防越界校验） |
| `core/CORE.md`、`packs/*`、`roles/*` | `templates/hub_mar/` | 已升级（投递包与收工包已增强） |
| `docs/DESIGN.md` | `docs/mar-design.md` | 完整保留 |
| `tools/check_release.py` | `tools/make_release.py --check-only` | 已整合进主仓统一发版隐私门禁 |
| `tools/init_demo.py` | `init_hub.py --profile full` | 已升级为完整 Hub 一键部署 + `AI-BOOTSTRAP.md` |

## 移步主仓快速上手

```bash
git clone https://github.com/nisekoe/multi-ai-collab-kit.git
cd multi-ai-collab-kit
python run_tests.py
python init_hub.py ./my-hub --profile full --owner "你的称呼"
```

## 开源协议

MIT License，详见 [LICENSE](LICENSE)。
