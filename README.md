# 仓库维护工具包

把 dsh 的文档分工和 PR 检查移植到新仓库，不依赖 Code Wiki、LLM 或第三方 Python 包。需要 Git 和 Python 3.9+。安装器只复制文件，不提交、不推送、不改已有文件。

## 现在就能练，不需要已有项目

在本工具包目录运行：

```sh
python3 template/scripts/maintenance-docs.py --self-test
```

演示用临时目录生成默认值为 10 的参考页，然后把源定义改为 20。检查必须失败且不能修改旧文档；重新生成之后检查必须通过。演示结束后临时目录自动清理。

## 回到个人电脑后启用

保存并解压本工具包。对新项目先执行 `git init`；旧项目直接传仓库根目录：

```sh
cd repo-maintenance-kit
python3 install.py /path/to/project --dry-run
python3 install.py /path/to/project
```

`--no-ci` 跳过 GitHub Actions 工作流。目标路径已有文件、目录或符号链接时，安装器保留原项，不自动合并；如果上级目录是符号链接或被文件占用，则跳过该路径。如果同名检查脚本与工具包版本不同，安装器连依赖它的新工作流也一起跳过，避免误运行项目原有脚本。

模板只复用维护方式。安装后按实际需要补上模块入口、项目约束以及构建和测试命令。有项目自己的 `AGENTS.md` 或 PR 模板时，只手工合并有用的条目；已有 CI 的项目可把需要的命令接进原工作流，不必再加一个。审查新增文件后再决定是否提交。

- `AGENTS.md`：定位入口和指导维护。用现有文档、搜索或可选的 Code Wiki 找线索，回当前分支核查源码、测试和承诺。
- `docs/decisions/README.md`：长期设计取舍跟代码一起归档。只在确实有决定需要说明时写 ADR。
- `.github/pull_request_template.md`：说明契约变更、验证结果和决策理由；不强制每个 PR 改 Markdown。
- GitHub Actions：会运行文档生成器自测，以及已启用的文档检查。要让失败挡住合并，需有权限的维护者在默认分支的 ruleset 或分支保护中把 `maintenance-docs` 设为必需状态检查。工作流不会替你配置保护，也不替代项目原有测试。默认分支不是 `main` 时，可修改 `push.branches`；PR 触发不受此限制。

## 需要时再启用精确的配置参考页

只在项目有一份权威的配置 JSON Schema 时使用，比如应用由该 Schema 读取默认值，或已有测试核对运行时默认值。JSON Schema 的 `default` 单独只是注解，生成器不会证明应用真的使用它。没有这样的定义就先不用这一项；CI 会明确显示跳过。CLI 帮助等其他事实可将来改用实际 `--help` 或项目自己的生成器。

在目标仓库根目录创建 `maintenance-docs.json`，路径按实际情况替换：

```json
{
  "schema": "config/schema.json",
  "output": "docs/reference/config.md"
}
```

生成并校验，再把配置和生成结果一起提交：

```sh
python3 scripts/maintenance-docs.py --write
python3 scripts/maintenance-docs.py --check
```

脚本只列出 JSON Schema 顶层 `properties` 里的字段以及类型、是否必需、默认值和描述。不会展开 `$ref` 或复杂条件。`--check` 会报告产物漂移，不会修改文件；自然语言是否准确、兼容性是否保留仍要靠测试和评审。变更检查范围或关闭生成应在 PR 里说明理由。

Code Wiki 可在将来作为仓库导览使用，不参与生成检查或合并权限。不要把未经允许的公司仓库接入外部服务。
