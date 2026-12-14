# Public boundary and publication review

Treat every branch, fork contribution, tag, commit, author field, issue, PR, attachment and hosted log as public from the first write. This boundary applies before uploading draft work.

## Provenance

| Input | Treatment |
| --- | --- |
| Original prose, repository checks, invented examples | Verify authority and inspect the exact diff, metadata and outgoing history. |
| Prior project practice | Observe read-only. Describe the general problem, constraints and an original verification method. Keep raw sources, names and evidence private unless separately cleared for publication. |
| Third-party files, code, templates, data or dependencies | Hold until version, source, rights, intended use, obligations, notices, compatibility and owner approval are recorded. Avoid importing material when a public reference is sufficient. |
| Rights or sensitivity uncertain | Stop the affected work, preserve minimal evidence privately and ask the owner. A public URL alone cannot settle redistribution rights. |

The [existing LICENSE](../../LICENSE) is the Apache-2.0 text already present on main. Phase 0 leaves it unchanged, with original text and repository checks, no imported components and no new package dependencies. Refer to the [upstream terms](https://www.apache.org/licenses/LICENSE-2.0). Confirm scope with the owner before any change, addition of third-party material or release.

Multica is an optional external target. Its [versioned terms](https://github.com/multica-ai/multica/blob/v0.15.0/LICENSE) include additional conditions and separate component terms. Do not assume the project's license extends to that software. No bundling, copying, rebranding, operation or integration is approved here.

## Before every push

- Confirm the destination, branch, base, authorized writer and exact file list. Review staged and outgoing patches, including intermediate commits and metadata. Verify the checker itself when it changes.
- Compare paths with the package scope and repository allowlist. Reject private files, credentials, keys, exports, logs, personal paths, internal addresses, archives, database material, correspondence, real business records and domain algorithms. Check ignored and untracked files stay outside the delivery.
- Run the [publication commands](../../CONTRIBUTING.md). The checker reads indexed blobs or each snapshot after a trusted base, including commit messages and author and committer identities in history mode. It limits paths and file modes and detects selected key, credential, local path, address and email patterns. It deliberately omits matched values from its own findings.
- Manually inspect context, examples, generated text and public links. Encoded material, unknown credential formats, identifying combinations and intellectual property can escape pattern checks. The checker does not examine remote settings, PR text, untracked files or a previously trusted baseline's metadata. Review those surfaces separately as applicable.
- Document scope, provenance, results, known gaps and the person or role responsible. Stop on a mismatch or suspected leak. Use [security reporting](../../SECURITY.md) for incidents. Never rely on a follow-up deletion.

**中文底线**　所有远端分支从首次推送起就按公开处理。仅可发布有权公开的原创内容和合成样例。每次先查范围、文件、历史、敏感信息及授权，再同步并核对 SHA。来源不清或可能泄露时暂停涉及内容，私下报告产品负责人。
