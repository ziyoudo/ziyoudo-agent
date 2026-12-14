# Ziyoudo Agent

[English](README.md) · [立项章程](docs/PROJECT_CHARTER.md) · [项目状态](docs/progress/STATUS.md)

Ziyoudo Agent 是一套跨平台、跨模型、跨业务领域的开源 AI 软件工程管理框架。它从三个问题入手。谁可以改动哪些文件？其他人怎样复验？谁有权决定放行？

**当前为 Phase 0，候选版本待独立审核。** 本阶段交付工程规范、设计和本仓库的公开前检查。项目生成工具、调度运行时和平台接入均未交付。

## 用本项目核对一次交付

1. 从[任务单](docs/progress/plans/ZA-INIT-001-plan.md)核对授权、基线、禁区和验收标准。
2. 对照[交接单](docs/progress/handoffs/ZA-INIT-001-handoff.md)，在 GitHub 审核申请中取完整提交 SHA，按该版本复验。
3. 在干净检出的仓库根目录执行下列命令。第二条只查 Git 暂存区。正式复验还要按任务单扫描基线后的每次提交。

```sh
python3 -B tests/test_public.py -v
python3 scripts/check_public.py
```

自检通过后，独立审核人员仍须在另一会话只读复验。产品负责人决定是否合并及是否另行授权下一阶段。

## 阅读索引

- [架构草案](docs/ARCHITECTURE.md)与[路线图](docs/ROADMAP.md)说明选择理由和阶段边界。
- [角色权限](docs/governance/ROLE_AND_PERMISSION_MODEL.md)与[流程及表单](docs/governance/PROCESS.md)规定调度、复验和签批。
- [经验清单](docs/research/EXTRACTION_INVENTORY.md)区分真实使用、局部试验、模拟和待验证事项。
- [审核申请](https://github.com/ziyoudo/ziyoudo-agent/pull/1)记录固定版本。[Phase 1 方案](docs/progress/plans/ZA-BOOTSTRAP-001-plan.md)只供决策。
- 参与贡献前请阅读[贡献流程](CONTRIBUTING.md)、[开源边界](docs/governance/OPEN_SOURCE_BOUNDARY.md)和[安全报告方式](SECURITY.md)。

初始提交已包含 [Apache License 2.0](LICENSE)。本阶段只增加原创内容。原项目代码、业务资料和平台组件均不随本仓库分发。
