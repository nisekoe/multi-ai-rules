# multi-ai-rules

用一份核心规则给多个 AI 角色同步工作约定。按需读取场景包，按版本检查规则，并用快照撤回受控修改。

## 快速上手

需要 Python 3.10 或更新版本。在克隆或解压得到的项目根目录运行以下命令。macOS 和 Linux 可以使用 `python3`。

```sh
python tools/init_demo.py
python tools/mar.py status
python tools/mar.py find 交付
python tools/mar.py run --agent planner --seen 1 demo_echo "示例交付"
```

初始化会在 `local/` 建好两个示例角色的配置、注入文件和可搜索的示例档案，无需安装第三方包。Windows 也可以用 `.\bin\mar.cmd` 启动规则工具。

## 功能

- `read` 读场景包，`scan` 和 `find` 检索团队已有资料。
- `render` 预览角色会收到的内容，`sync --check` 检查注入文件，`sync --write` 更新托管区块。
- `bump` 记录规则变化，`check` 对照角色读到的版本，`ack` 登记已读新版。
- `patch` 保护已登记文件的身份段并记录快照及写入流水，`rollback` 按流水号撤回可恢复的写入。

从 [接入说明](SETUP.md) 了解演示文件位置、如何登记自己的角色和如何从解压包验收。维护者可查阅 [设计说明](docs/DESIGN.md) 和 [脱敏及打包说明](SANITIZATION.md)。

本项目采用 [MIT License](LICENSE)。
