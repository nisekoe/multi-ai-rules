<div align="center">

# multi-ai-rules

**Lightweight Layered Rule Synchronization, Version Handshake, and Rollback-Safe Cross-Agent Editing**

[![Status](https://img.shields.io/badge/status-archived%20%26%20merged-orange.svg)](https://github.com/nisekoe/multi-ai-collab-kit)
[![Merged Into](https://img.shields.io/badge/merged%20into-multi--ai--collab--kit-blue.svg)](https://github.com/nisekoe/multi-ai-collab-kit)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**English** | [简体中文](README.zh-CN.md) | [日本語](README.ja.md)

</div>

---

> **Archival & Migration Notice**
>
> This repository has been **merged into [`nisekoe/multi-ai-collab-kit`](https://github.com/nisekoe/multi-ai-collab-kit)** and is now archived in read-only mode.
>
> All capabilities from `multi-ai-rules`—including the MAR layered rule engine, version handshake, protected role cards, snapshot rollback, and release privacy regex scanning—now live and continue to evolve inside `multi-ai-collab-kit`, together with additional symlink/write-scope hardening and cross-platform live-window collaboration tools.

---

## What This Project Was

`multi-ai-rules` was created as a zero-dependency Python 3.10+ framework to solve four recurring problems when coordinating multiple AI assistants across different platforms:

1. **Layered Rules (`core/CORE.md` + `packs/`)**: Keep always-injected core instructions concise while loading scenario-specific procedures (`delivery`, `closeout`, `lookup`) on demand.
2. **Idempotent Sync (`mar sync`)**: Update only managed `MAR-CORE` / `MAR-CARD` blocks across client files without overwriting surrounding user content.
3. **Version Handshake (`mar bump` / `mar check` / `mar ack`)**: Compute slice-level net diffs across versions, auto-rewrite migrated paths/flags when safe, and require acknowledgment on substantive rule changes.
4. **Rollback-Safe Peer Edits (`mar patch` / `mar rollback`)**: Protect role identity sections (`<!-- PROTECTED:BEGIN --> ... <!-- PROTECTED:END -->`), store pre/post snapshots, log an append-only journal, and support one-command rollback.

---

## Migration Map to `multi-ai-collab-kit`

| Former Path in `multi-ai-rules` | New Location in `multi-ai-collab-kit` | Status |
| :--- | :--- | :--- |
| `tools/mar.py`, `tools/mar_core.py` | `tools/mar.py`, `tools/mar_core.py` | Upgraded (added symlink & write-scope guards) |
| `core/CORE.md`, `packs/*`, `roles/*` | `templates/hub_mar/` | Upgraded (expanded delivery & closeout packs) |
| `docs/DESIGN.md` | `docs/mar-design.md` | Preserved |
| `tools/check_release.py` | `tools/make_release.py --check-only` | Integrated into unified release privacy gate |
| `tools/init_demo.py` | `init_hub.py --profile full` | Replaced by full Hub bootstrap + `AI-BOOTSTRAP.md` |

## Getting Started with the Unified Repository

```bash
git clone https://github.com/nisekoe/multi-ai-collab-kit.git
cd multi-ai-collab-kit
python run_tests.py
python init_hub.py ./my-hub --profile full --owner "YourName"
```

## License

MIT License. See [LICENSE](LICENSE).
