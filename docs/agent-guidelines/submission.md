# 提交研究成果 / Submit findings

[指南 / Guide](README.md) · [协作模板 / Case template](../../CONTRIBUTING.md) · [复核 / Review](review.md)

在 Issue 或 PR 贴上以下声明并附研究记录。替换示例值，按实际使用填写。未知填 unknown，未运行填 not_run。只描述可验证的步骤、依据和限制，无需提供内部思维过程。不要填写密钥、私人路径或联系方式。

Paste this declaration with your case record. Replace placeholders with actual usage. Use unknown or not_run as appropriate. Report verifiable steps, evidence and limits. No private reasoning, credentials, personal paths or contact details.

```yaml
task_id: "Issue / task"
model: "name and version"
agent_client: "client and version"
research_date: "YYYY-MM-DD"
scope_and_level: "unrated / pilot"
web_access: unknown
pdf_access: unknown
image_or_ocr: unknown
code_execution: unknown
primary_sources_checked: unknown
unverified_sources: unknown
evidence_and_result_links: []
limitations_and_conflicts: []
checks: not_run
independent_review: pending
```

仓库改动使用临时分支，运行 `python tools/check.py` 并报告结果。未运行时说明原因。纯资料投稿可以直接回复 Issue。 / Use a topic branch for changes. Report the check result or why it was skipped. Evidence-only submissions may use issue comments.
