# multi-ai-rules

> **【本喵先把丑话说在前面 · 极其猫式免责叠甲】**
>
> 1. **别指望装上就变赛博仙丹**：这玩意儿只是本喵跟伙伴们在桌面端多 AI 协作里“踩坑踩出来”的一套**轻量规矩模板与同步脚本**（纯 Python 标准库，零第三方依赖）。各家电脑上的客户端、目录、权限千差万别，**伸爪子套用之前，先跟自家的 AI 好好商量清楚再取舍**——装不对路可别回来挠本喵。
> 2. **不吹“宇宙首创”，只担保真跑通了**：实话实说，这套东西也是从零造完轮子才发现社区早有成熟的开源先例（比如 [rulesync](https://github.com/dyoshikawa/rulesync)、[aligntrue-sync](https://github.com/AlignTrue/aligntrue-sync)）。我们只是从自己被“东墙补了西墙没补”折磨出来的痛点出发：常驻核心压在千字内、场景包用到才读、带版本握手跟防损毁互改回滚——**不碰瓷官方，不做没实测过的优劣拉踩**。
> 3. **猫爪按住的红线（手痒乱改不背锅）**：`mar patch` 确实自带快照、人格段锁定和 `mar rollback` 一键反悔，但你要是绕开工具直接拿记事本乱改，或者把 `local/` 里的目标路径指到系统重要目录……那本喵可救不了你，动手前记得先备份！
> 4. **顺便指个路（互补但独立）**：如果你还想让桌面上已经开着的几个 AI 窗口互相发消息、选窗防串台，去翻姊妹仓 [multi-ai-collab-kit](https://github.com/nisekoe/multi-ai-collab-kit)（**管传话**）；本仓专治**管规矩**（不撑爆额度、不串版、改错一分钟退回）。两套分开装也完全能跑，随你挑~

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
