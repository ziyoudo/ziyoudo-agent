# ZA-INIT-001 · Phase 0 execution plan

| Field | Value |
| --- | --- |
| Authority | Product Owner, ZA-INIT-001 v1.0, Phase 0 only |
| Repository | https://github.com/ziyoudo/ziyoudo-agent · public |
| Base | main at `fecff840c9234925f5b8b031f6bbff16cf8ad80b` |
| Branch | `work/ZA-INIT-001` |
| Execution / external review | Codex / ChatGPT in a separate read-only context |
| Risk | High for public disclosure. Owner-approved scope only. No merge authority. |

## Packages and acceptance

| Package | Work and allowed changes | Completion check |
| --- | --- | --- |
| WP-01 | Repository, charter, bilingual entry, ignore rules, this plan, publication check and tests | Confirm visibility, branch, isolated clone, initial files and license. Run clean and rejection tests. |
| WP-02 | Sanitized research inventory | Distinguish observed use, simulations, excluded material and owner questions. No writes to sources. |
| WP-03 | Architecture and roadmap | Answer all twelve design questions. Compare options, dependencies, costs and failure cases. |
| WP-04 | Agent and contribution instructions, security, governance, reusable forms | Trace a task through limited access, review, rework and sign-off. Check both reviewer routes. |
| WP-05 | Phase 1 proposal and final review package | Specify dependencies, minimum output and falsifiable acceptance tests. Verify full tree and links. No product implementation. |

All packages update status and handoff. Keep the two entry pages aligned as documents land. The exact Phase 0 path set lives in `scripts/check_public.py`. Keep the existing license unchanged. No dependencies, private evidence, operational data or copied assets may enter the branch.

## Environment and delivery

Use Git, a UTF-8 editor and Python 3.9+ with the standard library for repository checks. Tests create disposable synthetic repositories in a writable temporary directory. Reading the specifications requires no service, database, account or model. Network access and write rights are needed only for delivery. Platform portability remains to be tested.

For each package review the staged diff and file list, check whitespace, run tests, scan the index and manually review privacy, provenance and scope. Commit only the inspected tree. Scan all commits since the verified base including author information and messages, push this branch only, read its full SHA back and record it in the following checkpoint. Stop on mismatches or unclear rights. Never force-push. The final SHA and PR URL belong in the external review request, avoiding a self-referential commit.

```sh
git diff --cached --check
python3 -B tests/test_public.py -v
python3 scripts/check_public.py
python3 scripts/check_public.py fecff840c9234925f5b8b031f6bbff16cf8ad80b
```

Run the last command after committing. Add `--complete` at final review. Independent PASS and explicit owner approval are required before merge or closure. A new phase needs separate start authority.
