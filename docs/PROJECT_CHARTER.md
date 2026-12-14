# Project charter

**Mandate** · ZA-INIT-001 v1.0 · Phase 0 authorized by the Product Owner. Codex executes. ChatGPT reviews in an independent context. These are assignments for this task. Other projects choose their own people, tools and models.

## Purpose and test of value

A developer starting a project should be able to give a new agent a task with explicit limits. A reviewer who never saw the conversation should be able to locate the baseline, reproduce the checks and identify what still requires a human decision. A team can adopt this discipline with a repository and a text editor.

We will measure usefulness by successful fresh handoffs, reproducible results and detected mistakes. Keep failed trials and unverified assumptions visible. Never manufacture activity, endorsements, adoption or eligibility for external programs.

## Constraints reserved to the owner

- Keep protocols portable across platforms, models and industries. Multica is the first proposed integration target. Business logic, model credentials and platform internals stay outside the core.
- Activate only the roles a task needs. Separate execution from review by actual session or runtime context. A new title or prompt in the same session cannot establish independence.
- Record authority, scope, revision, checks, open risks and verdict separately. The owner decides material changes, release and advancement. No agent can extend its own grant.
- Prefer proven practice. Label proposals and experiments, test them using synthetic examples, and remove complexity that lacks a demonstrated use.
- Keep the public record safe from its first commit. Protect sources, minimize disclosure and stop when rights are unclear.

## Current boundary

Only repository setup, read-only research, architecture, governance, a publication check and a Phase 1 plan are authorized. Excluded work includes changing source projects, running agents on them, developing a product CLI, operating a service, merging and releasing. The owner must approve changes to these principles.

**中文摘要**　先让陌生接手者能凭任务单和固定版本复查成果。框架独立于模型、平台与业务。执行和审核分开，角色按需设置，产品负责人保留授权、合并和发布决定权。本阶段仅立项、调研、设计、治理及下一阶段规划。
