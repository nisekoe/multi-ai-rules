# 安装和接入

## 运行本地演示

安装 Python 3.10 或更新版本。进入克隆或解压后的项目根目录。以下命令的 `python` 可替换为系统的 `python3`。

```sh
python tools/init_demo.py
python tools/mar.py status
python tools/mar.py sync --check
python tools/mar.py read delivery
python tools/mar.py find 交付
python tools/mar.py run --agent planner --seen 1 demo_echo "示例交付"
python -B -m unittest discover -s tests -v
```

`status` 显示规则 v1 和同步正常的目标。`find` 搜到场景包及示例规则，`demo_echo` 输出 `["示例交付"]`。示例文件、生成的注入文件、规则扫描缓存和写入记录都在 `local/`。

`local/hosts.json` 来自 `config/hosts.example.json`。重复运行初始化时保留已有示例正文，按当前基线对齐演示托管区块。配置改成自用后，继续使用 `mar` 命令管理，初始化脚本会跳过自用配置。

Windows 用户可以用 `.\bin\mar.cmd status` 等命令。启动脚本按 `MAR_PYTHON`、`local/python.txt`、PATH 上的 `python` 顺序找解释器。各平台可以在项目根目录直接运行 `python tools/mar.py`。下文用 `mar` 简写。

## 接入自己的团队

1. 编辑 `local/hosts.json` 中的 `vars`、`agents` 和 `tool_dirs`。相对路径从项目根目录解析。可以用 `--hosts` 指定另外的配置文件。
2. 为各角色登记核心注入文件 `targets`。角色卡可通过 `card_target` 单独同步。多个角色共用一个注入文件时，设置 `include_card: false`，让它们写入同一份核心区块。
3. 用 `mar render <角色> --with-markers` 预览。为真实目标保留副本，再用 `mar sync --check` 查看漂移，确认路径后运行 `mar sync --write`。
4. 用 `mar scan` 更新本机目录。可以在 `index/tags.json` 为来源条目增加场景词，键采用 `来源ID:相对路径去掉扩展名`。场景包用 `mar read <包名或ID>` 查阅。
5. 更新核心及场景包后用 `mar bump --author <维护者> --note <说明>` 发布新规则版本。让各角色用 `mar check --agent <角色> --seen <已读版本>` 对照差异，读完后用 `mar ack --agent <角色> --version <新版>` 登记。

### 可选通道

本框架管理规则、配置和版本。团队已有投递、查账等本地脚本时，可以把它们的目录加入 `tool_dirs`，按各自的接入说明完成配置，再通过 `mar run` 转发调用。演示使用同一个接口调用内置的参数回显示例。
