# multi-ai-rules

> **【本喵先叠个甲 · 免责与诚实声明】**
>
> 1. **不保证“装上即仙丹”**：本仓库只是一套从日常桌面多 AI 协作里“踩坑踩出来”的**轻量规矩模板与同步脚本**（只用 Python 标准库，零第三方依赖）。它不是万能最佳实践，每家电脑上的客户端、路径、权限都不一样——**怎么接进你自己的环境，请务必先和你的 AI 助手充分聊清楚再自行取舍**。
> 2. **不保证先进性，只保证在我们这儿真跑通了**：和之前一样，这套东西也是从零造完轮子以后，才发现社区里早已有成熟的同类开源方案（例如 [rulesync](https://github.com/dyoshikawa/rulesync)、[aligntrue-sync](https://github.com/AlignTrue/aligntrue-sync) 等）。本仓库纯属从自身需求出发的特色解法：常驻核心压在千字以内、其余按场景包按需读取、带运行时版本握手与防损毁互改回滚——**不吹首创，不碰瓷官方，也不做未实测的对比定论**。
> 3. **猫爪按住的红线（改坏不背锅）**：`mar patch` 虽带有快照、受保护段锁定与 `mar rollback` 撤回闸，但如果你绕过工具手改文件、或者自己把 `local/` 里的托管目标指向了重要系统目录，本喵可没法替你“时光倒流”——动手前请先备份。
> 4. **与协作包的互补关系**：如果你还需要让多个已打开的 AI 窗口跨平台互相发消息、选窗防误投，请看姊妹仓库 [multi-ai-collab-kit](https://github.com/nisekoe/multi-ai-collab-kit)（**通信层**）；本仓库聚焦**治理层**（怎么让多平台 AI 共守同一套规矩、不发胖、不串版、改错能退回）。两者互补但完全独立，只装其中一个也能正常跑。

---

用一份核心规则给多个 AI 角色同步工作约定：常驻核心压到千字以内，其余按需读取场景包；改一处发版推净差异；开工按版本握手并自动改对旧调用；AI 之间互相改规矩前先存快照、锁住身份人格段，随时一条命令撤回。

## 快速上手

需要 Python 3.10 或更新版本。在克隆或解压得到的项目根目录运行以下命令（macOS 和 Linux 可将 `python` 替换为 `python3`）：

```sh
python tools/init_demo.py
python tools/mar.py status
python tools/mar.py find 交付
python tools/mar.py run --agent planner --seen 1 demo_echo "示例交付"
```

也可以跑一遍全套自动化测试，全绿即说明本地环境就绪：

```sh
python -B -m unittest discover -s tests -v
```

初始化会在 `local/` 建好两个示例角色的配置、注入文件和可搜索的示例档案，无需安装任何第三方包。Windows 也可以直接用 `.\bin\mar.cmd` 启动规则工具。

## 核心四件套

- **分层与检索**：`read` 读场景包，`scan` 只读扫描已有资料并报出未打标签的孤儿，`find` 按关键词统一检索。
- **同步预览与写入**：`render` 预览角色会收到的内容，`sync --check` 检查注入文件漂移，`sync --write` 仅更新托管区块（不动块外内容）。
- **发版与版本握手**：`bump` 记录规则变化与净差异，`check` 对照角色读到的版本（旧版自动修正或提示差异，连旧多次报注入链路根因），`ack` 登记已读新版。
- **可回滚的受控互改**：`patch` 保护已登记文件的身份人格段并记录快照与写入流水，`rollback` 按流水号一分钟撤回可恢复的写入。

## 更多文档

- 新手接入与实操步骤：[接入说明 (SETUP.md)](SETUP.md)
- 架构设计与接口契约：[设计说明 (docs/DESIGN.md)](docs/DESIGN.md)
- 脱敏边界与打包自检：[脱敏及打包说明 (SANITIZATION.md)](SANITIZATION.md)
- 开源协议：[MIT License](LICENSE)
