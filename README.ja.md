<div align="center">

# multi-ai-rules

**マルチ AI チームのための軽量階層ルール同期・バージョンハンドシェイク・ロールバック対応フレームワーク**

[![Status](https://img.shields.io/badge/ステータス-アーカイブ済・統合済-orange.svg)](https://github.com/nisekoe/multi-ai-collab-kit)
[![Merged Into](https://img.shields.io/badge/統合先-multi--ai--collab--kit-blue.svg)](https://github.com/nisekoe/multi-ai-collab-kit)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

[English](README.md) | [简体中文](README.zh-CN.md) | **日本語**

</div>

---

> **アーカイブおよび移行のお知らせ**
>
> 本リポジトリは **[`nisekoe/multi-ai-collab-kit`](https://github.com/nisekoe/multi-ai-collab-kit)** へ完全統合され、読み取り専用アーカイブとなりました。
>
> MAR 階層ルール同期、バージョンハンドシェイク、保護領域付きロールカード、スナップショットによるロールバック、リリース前のプライバシー正規表現検査といった全機能は、統合先リポジトリでさらに強化・保守されています。

---

## 主な移行先マッピング

| 旧 `multi-ai-rules` | 統合先 `multi-ai-collab-kit` | 状態 |
| :--- | :--- | :--- |
| `tools/mar.py`, `tools/mar_core.py` | `tools/mar.py`, `tools/mar_core.py` | 強化済（シンボリックリンク・書き込み範囲検証を追加） |
| `core/CORE.md`, `packs/*`, `roles/*` | `templates/hub_mar/` | 強化済（配送パック・完了パックを拡充） |
| `docs/DESIGN.md` | `docs/mar-design.md` | そのまま継承 |
| `tools/check_release.py` | `tools/make_release.py --check-only` | 統合リリース検査へ吸収 |
| `tools/init_demo.py` | `init_hub.py --profile full` | フル Hub 初期化＋ `AI-BOOTSTRAP.md` へ統合 |

## 統合先リポジトリでのクイックスタート

```bash
git clone https://github.com/nisekoe/multi-ai-collab-kit.git
cd multi-ai-collab-kit
python run_tests.py
python init_hub.py ./my-hub --profile full --owner "YourName"
```

## ライセンス

MIT License（[LICENSE](LICENSE)）。
