# Project maintenance

- 先用现有项目文档、仓库搜索或可选的 Code Wiki 定位，再读当前分支相关实现、契约和测试。Wiki 不是当前 PR 的证据。
- 用户可见行为、公开接口或配置发生变化时，同一 PR 更新对应说明和验证。每条事实只维护在一个位置，其他文档链接过去。内部重构无需为通过评审而硬改文档。
- 有长期影响的设计取舍记录在 [docs/decisions](docs/decisions/README.md)。简单改动把理由说明在 PR 即可。
- 运行项目已有的测试。若仓库已启用配置参考生成，改 Schema 后运行 `python3 scripts/maintenance-docs.py --write`，提交生成结果，并用 `python3 scripts/maintenance-docs.py --check` 检查。不要手改生成页，也不要为了让检查变绿而降低验收标准。

<!-- 接入时补上：真实模块入口、关键项目约束、构建与测试命令。 -->
