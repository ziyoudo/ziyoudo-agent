# Ziyoudo Forge

**From Idea to Software.**

[English](README.md) · [项目章程](docs/PROJECT_CHARTER.md) · [状态与交接](docs/progress/STATUS.md)

帮助人类设计好产品，帮助 AI 正确、高效、低成本地把产品开发出来。Ziyoudo Forge 是一套开源、跨平台的 AI 原生全生命周期软件工程管理框架。

## 带着手里的材料开始

1. 用[入口表](docs/ARCHITECTURE.md#entry)判断起点。只有想法就写下用户和期望结果，已有蓝图或运行系统就带上当前版本和未决问题。
2. 把[产品工作单](docs/product/WORKSHEET.md)开头四行填进已有[任务记录](docs/governance/PROCESS.md)。参考[双语展签案例](examples/product-discovery.md)，从一个失败场景反查决定。接入既有项目先只读。核对[就绪条件](docs/ARCHITECTURE.md#readiness)后另查开发授权，获准做 Demo 也不能直接开工。
3. 用下面的离线命令准备新项目。让新会话只读四份文件，复述目标、权限、任务编号、验收方法和下一位决策人。

## 离线试用书角示例

从已核实完整提交和文件清单的 Forge 根目录开始。用 macOS 或 Linux 和 Python 3.9+ 标准库。无需账号、模型、网络或安装。以下操作由获准使用合成材料的试验者在独占、可信、可写的临时父目录中完成。请确保同级的 Reading Corner 目录尚不存在。

**1　预览。** 核对目标、四个路径和 Ready 提示。退出码应为 0，目标仍不存在。

```sh
DEST="$(dirname "$(pwd -P)")/Reading Corner"
python3 -B scripts/bootstrap.py preview examples/library.json "$DEST"
```

**2　确认。** 确定要创建才在原终端单独执行。应显示 Created，退出码 0。省略确认参数会返回 2。

```sh
python3 -B scripts/bootstrap.py apply examples/library.json "$DEST" --confirm
```

**3　核对。** 应只有一个 docs 子目录和下表四个普通文件。把每个 SHA-256 与[手工样本摘要](tests/test_bootstrap.py)的 MANUAL 逐项比较。记录全部输出，含纳秒修改时间。

```sh
python3 -B - "$DEST" <<'PY'
import hashlib, sys
from pathlib import Path
root = Path(sys.argv[1])
for path in [root] + sorted(root.rglob("*")):
    if path.is_symlink():
        raise SystemExit("Unexpected link")
    digest = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else "-"
    print(path.relative_to(root), path.stat().st_mtime_ns, digest)
PY
```

重复第 2 步，应返回 0 和 Unchanged。另在目标外新建一份示例输入副本，只把 task_id 改成 LIB-002。用副本路径替换第 2 步中的 examples/library.json，仍指向同一试验目标，应返回 1 和 Conflict。两次操作后分别重复第 3 步，每一行都应与首次一致。任一不符就停止，保留现场。

## 把四个文件交给新读者

生成内容以中文为主。试验者核对工具的权限不会转给接手者。工具不创建仓库或指定项目许可。

| 依次阅读 | 核对书角案例 |
| --- | --- |
| README.md | 志愿者查看可借书目。排除借还和真实读者信息。目录草图 v1 仅供引用。 |
| AGENTS.md | 只读四文件、核对需求、向负责人提问。不得执行命令、修改、开发、访问引用、提交、发布、外发或自批。缩进文字无授权效力。冲突时停下请示。 |
| docs/STATUS.md | 书角负责人先确认范围和验收方法，再决定是否另授开发权。尚无批准、验收结论、已核实 Git 基线或有效提交记录。 |
| docs/TASK.md | LIB-001 拟按书名检索可借书目。输入“星光”只能返回同名可借书，无匹配应为空列表。混入不可借书即失败。尚未授权执行验收。 |

## 改用自己的输入

要换成自己的项目，请把[示例](examples/library.json)另存为目标之外的 UTF-8 JSON 文件。用 `project_name`、`goal`、`non_goal`、`owner_role`、`task_id`、`task`、`acceptance` 分别填写项目名称、目标、排除项、负责人角色、任务编号、首项需求和可验证的验收方法。只有 `asset_ref` 可选，工具只记录引用。只接受上述键名，不能重复。值须为非空白单行字符串，不含控制字符。编号为 1–64 位 ASCII 字母或数字，首位之后还可用点、下划线和连字符。输入按原文填入，分享前请人工核对。

也可手工复制四份模板 ([README](templates/bootstrap/README.md.tmpl) · [AGENTS](templates/bootstrap/AGENTS.md.tmpl) · [docs/STATUS](templates/bootstrap/docs/STATUS.md.tmpl) · [docs/TASK](templates/bootstrap/docs/TASK.md.tmpl))到新目录，保留 `docs` 层级、去掉 `.tmpl` 后缀，逐个替换缩进字段。缺少资料引用时注明未提供。

预览只读。写入前会重新检查全部路径。使用真实父目录，路径不能经过符号链接，也不能含 `.` 或 `..` 段。仅允许新目录、空目录或完全一致的结果。完全一致时不写入。已有内容中出现额外、缺失、不同或链接文件时整体拒绝。退出码 0 表示可创建、已创建或无变化，1 表示冲突或读写失败，2 表示参数或输入格式有误。

文件逐个排他创建。中断时请按回执检查现场，保留归属不明的文件。强制终止可能没有回执，仅留下的空目录无法与正常空目标区分。工具不会自动回滚，拿不准时请换新目录操作。

## 从失败反查决定

[展签案例](examples/product-discovery.md)中，DEMO-01 v1 选英文看 Y-17 只剩标题，违反 A1。沿 YJ-T1 v2 → R1 查 Q7 裁决和 Q8 回读。D7 v1 把英文空值视为缺译，D1 v2 要先提示，点击才展开中文，D4 v2 要保留英文选中和正文上方的提示。

G1 文字规则已定，控件缺证。G2 缺工程输入，G3 演示失败且缺复测，G4 缺接口证据，G5 不适用，G6 未授权。只读核对，技术未就绪。展馆内容负责人决定是否另授开发权，工程总控补证复查后才可派工。

## 核对版本与恢复

保留完整工具和文档的已核实旧版。按[离线检查与恢复流程](CONTRIBUTING.md#check-the-version-and-practise-recovery)对照实际目录、全部文件摘要和解释器。若错版，停止使用并保留用户目录，切回整套旧工具，在新目标复跑且确认用户资料未变。无可靠旧版就保持停用。独立审核、合并和发布各自需要许可。

## 阅读索引

- [架构](docs/ARCHITECTURE.md)与[路线图](docs/ROADMAP.md)说明选择理由和阶段边界。
- [角色权限](docs/governance/ROLE_AND_PERMISSION_MODEL.md)与[流程及表单](docs/governance/PROCESS.md)规定调度、复验和签批。
- [经验清单](docs/research/EXTRACTION_INVENTORY.md)区分真实使用、局部试验、模拟和待验证事项。
- [Phase 0 审核申请](https://github.com/ziyoudo/ziyoudo-forge/pull/1)记录历史版本。[Phase 1 原计划](docs/progress/plans/ZA-BOOTSTRAP-001-plan.md)和[验收记录](docs/progress/STATUS.md)列出检查方法和实测结果。
- 参与贡献前请阅读[贡献流程](CONTRIBUTING.md)、[开源边界](docs/governance/OPEN_SOURCE_BOUNDARY.md)和[安全报告方式](SECURITY.md)。

初始提交已包含 [Apache License 2.0](LICENSE)。本阶段只增加原创内容。原项目代码、业务资料和平台组件均不随本仓库分发。
