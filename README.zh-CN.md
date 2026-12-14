# Ziyoudo Forge

**From Idea to Software.**

[English](README.md) · [项目章程](docs/PROJECT_CHARTER.md) · [状态与交接](docs/progress/STATUS.md)

帮助人类设计好产品，帮助 AI 正确、高效、低成本地把产品开发出来。Ziyoudo Forge 是一套开源、跨平台的 AI 原生全生命周期软件工程管理框架。

## 带着手里的材料开始

1. 用[入口表](docs/ARCHITECTURE.md#entry)判断起点。只有想法就写下用户和期望结果，已有蓝图或运行系统就带上当前版本和未决问题。
2. 把[产品工作单](docs/product/WORKSHEET.md)开头四行填进已有[任务记录](docs/governance/PROCESS.md)。参考[双语展签案例](examples/product-discovery.md)，从一个失败场景反查决定。接入既有项目先只读。核对[就绪条件](docs/ARCHITECTURE.md#readiness)后另查开发授权，获准做 Demo 也不能直接开工。
3. 用下面的离线命令准备新项目。让新会话只读四份文件，复述目标、权限、任务编号、验收方法和下一位决策人。

## 离线初始化新项目

在 Forge 仓库根目录使用 macOS 或 Linux 上的 Python 3.9+ 标准库。参见[实测版本及限制](docs/progress/STATUS.md)。以下命令预览虚构书角项目，目标位于 Forge 的同级目录。请先确认父目录可信、可写，操作期间无人同时改动。

```sh
DEST="$(dirname "$(pwd -P)")/Reading Corner"
python3 -B scripts/bootstrap.py preview examples/library.json "$DEST"
```

核对目标位置和四个文件名。确认创建后，在同一终端单独执行下列命令。

```sh
python3 -B scripts/bootstrap.py apply examples/library.json "$DEST" --confirm
```

依次阅读目标中的 `README.md`、`AGENTS.md`、`docs/STATUS.md` 和 `docs/TASK.md`。当前只允许阅读、核对和提问。正式开发前必须核实真实 Git 基线并取得明确授权。工具不建仓、不指定许可证、不安装软件，不调用模型或网络服务。

要换成自己的项目，请把[示例](examples/library.json)另存为目标之外的 UTF-8 JSON 文件。用 `project_name`、`goal`、`non_goal`、`owner_role`、`task_id`、`task`、`acceptance` 分别填写项目名称、目标、排除项、负责人角色、任务编号、首项需求和可验证的验收方法。只有 `asset_ref` 可选，工具只记录引用。只接受上述键名，不能重复。值须为非空白单行字符串，不含控制字符。编号为 1–64 位 ASCII 字母或数字，首位之后还可用点、下划线和连字符。输入按原文填入，分享前请人工核对。

也可手工复制四份模板 ([README](templates/bootstrap/README.md.tmpl) · [AGENTS](templates/bootstrap/AGENTS.md.tmpl) · [docs/STATUS](templates/bootstrap/docs/STATUS.md.tmpl) · [docs/TASK](templates/bootstrap/docs/TASK.md.tmpl))到新目录，保留 `docs` 层级、去掉 `.tmpl` 后缀，逐个替换缩进字段。缺少资料引用时注明未提供。

预览只读。写入前会重新检查全部路径。使用真实父目录，路径不能经过符号链接，也不能含 `.` 或 `..` 段。仅允许新目录、空目录或完全一致的结果。完全一致时不写入。已有内容中出现额外、缺失、不同或链接文件时整体拒绝。退出码 0 表示可创建、已创建或无变化，1 表示冲突或读写失败，2 表示参数或输入格式有误。

文件逐个排他创建。中断时请按回执检查现场，保留归属不明的文件。强制终止可能没有回执，仅留下的空目录无法与正常空目标区分。工具不会自动回滚，拿不准时请换新目录操作。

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

- [架构](docs/ARCHITECTURE.md)与[路线图](docs/ROADMAP.md)说明选择理由和阶段边界。
- [角色权限](docs/governance/ROLE_AND_PERMISSION_MODEL.md)与[流程及表单](docs/governance/PROCESS.md)规定调度、复验和签批。
- [经验清单](docs/research/EXTRACTION_INVENTORY.md)区分真实使用、局部试验、模拟和待验证事项。
- [Phase 0 审核申请](https://github.com/ziyoudo/ziyoudo-forge/pull/1)记录历史版本。[Phase 1 原计划](docs/progress/plans/ZA-BOOTSTRAP-001-plan.md)和[验收记录](docs/progress/STATUS.md)列出检查方法和实测结果。
- 参与贡献前请阅读[贡献流程](CONTRIBUTING.md)、[开源边界](docs/governance/OPEN_SOURCE_BOUNDARY.md)和[安全报告方式](SECURITY.md)。

初始提交已包含 [Apache License 2.0](LICENSE)。本阶段只增加原创内容。原项目代码、业务资料和平台组件均不随本仓库分发。
