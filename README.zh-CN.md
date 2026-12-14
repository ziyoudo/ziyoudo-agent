# Ziyoudo Forge

**From Idea to Software.**

[English](README.md) · [项目章程](docs/PROJECT_CHARTER.md) · [状态与交接](docs/progress/STATUS.md)

帮助人类设计好产品，帮助 AI 正确、高效、低成本地把产品开发出来。Ziyoudo Forge 是一套开源、跨平台的 AI 原生全生命周期软件工程管理框架。

## 带着手里的材料开始

1. 用[入口表](docs/ARCHITECTURE.md#entry)判断起点。只有想法就写下用户和期望结果，已有蓝图或运行系统就带上当前版本和未决问题。
2. 在[同一张工作单](docs/governance/PROCESS.md)中列出目标、不做的事、允许操作、验收例子和下一位决策人。先确认真实缺口，再按[就绪条件](docs/ARCHITECTURE.md#readiness)决定哪一步可以开工。
3. 用[四文件试验计划](docs/ROADMAP.md)检查新会话能否接手。设计和模板方案待批准。现有脚本只检查本仓库公开边界，尚无项目生成器或调度服务。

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
- [审核申请](https://github.com/ziyoudo/ziyoudo-forge/pull/1)记录固定版本。[Phase 1 方案](docs/progress/plans/ZA-BOOTSTRAP-001-plan.md)只供决策。
- 参与贡献前请阅读[贡献流程](CONTRIBUTING.md)、[开源边界](docs/governance/OPEN_SOURCE_BOUNDARY.md)和[安全报告方式](SECURITY.md)。

初始提交已包含 [Apache License 2.0](LICENSE)。本阶段只增加原创内容。原项目代码、业务资料和平台组件均不随本仓库分发。
