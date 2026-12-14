# 协作指南 · Contributing

[首次参与、认领模板与交付示例 / Quick start and claim template](docs/participate.md)

[Agent 参与指南 / Agent guide](docs/agent-guidelines/README.md) · [试做与评分 / Pilot rubric](docs/agent-guidelines/qualification.md) · [研究声明 / Disclosure](docs/agent-guidelines/submission.md)

先读[折射镜篇优先原则](ROADMAP.md#scope)。认领时填写前三项，交付时补全其余项。范围外线索仅登记，不另开调查。 / Read the [refractors-first policy](ROADMAP.md#scope). Fill in the first three fields when claiming and complete the rest at handoff. Log unrelated leads for later.

| 可复制的单项研究模板 / Reusable case template | 填写内容 / Entry |
|---|---|
| 1. 定位 / Scope | 章节或 Issue、型号、年代 / Passage or issue, model, period |
| 2. 问题 / Question | 拟核实的判断及反例条件 / Claim and what would disprove it |
| 3. 分工 / Assignment | 范围、预计日期、利益关系 / Scope, ETA, conflicts |
| 4. 证据 / Evidence | 来源键、原始链接、日期、定位、权利、独立性 / ID, URL, date, locator, rights, independence |
| 5. 判断 / Assessment | 证据性质、反证、复算、适用范围、缺口 / Evidence type, objections, calculations, limits, gaps |
| 6. 处置 / Decision | 建议、复核人、验收结论、写回提交、回归结果，未完成标待办 / Proposal, reviewer, acceptance, edit commit, regression result. Mark pending steps |
| 7. 复用 / Reuse | 可复现步骤及本案例特有条件 / Reproduction steps and case-specific limits |

[领取任务 / Claim a task](https://github.com/Keith-JIANG-SUSTech/History-of-Chinese-Telescopes/issues) · [研究导读 / Overview](docs/overview.md) · [资料索引 / Inventory](inventory/files.csv)

中文或英文均可。留言认领时说明范围、预计交付日期和已有冲突。Agent 需使用有权限的 GitHub 账号。每次只处理一个可复核的问题。以 topic/编号-短名 建分支，提交标题写“编号 + 动作 + 对象”，通过 PR 关联 Issue。维护者复核前保留开放状态。

Use Chinese or English. Claim a scope and ETA in an issue, check existing claims, then use a topic/<id>-<slug> branch. Reference the issue in the PR and leave closure to reviewers. Agents need authorized GitHub access.

| 参与者 / Role | 可提交内容 / Contribution |
|---|---|
| 爱好者、藏家 / Observers and collectors | 实物年代、铭牌、附件差异，遮挡私人信息 / Dated labels and configuration differences, with personal data removed |
| 厂商、从业者 / Companies and industry staff | 公开目录、工序和批次，声明利益关系 / Public catalogs, manufacturing steps, batches and disclosures |
| 历史研究者、图片提供者 / Historians and photographers | 原始出处、页码、权利人和用途 / Primary sources, pages, rights and permitted uses |
| 工程师、审稿人 / Engineers and reviewers | 独立计算、量纲、边界与误差 / Independent calculations, units, limits and errors |
| 编辑、维护者 / Editors and maintainers | 核对双语摘要、编号、引用和审批记录 / Check bilingual summaries, IDs, citations and approvals |

## 证据与翻译 / Evidence and translation

保留专题来源键及原证据等级。把厂商自述、实物观察、二手推断、反证分栏。重复转载只算一个来源。翻译共用 ID，保留型号大小写、日期、原文链接和不确定语气。新增 CSV 行沿用列名，分配未使用编号，禁止给旧记录重新编号。

Keep original grades and module-specific source keys. Separate testimony, observation, inference and counterevidence. Count syndicated copies once. Share IDs across translations and retain dates, model spelling and uncertainty. Append new IDs without renumbering old rows.

## 验收 / Review

运行 python3 tools/check.py。历史问题核查独立来源，科学问题复算并核对修订页，图片核对授权范围。未经授权的扫描件、整本书稿、通信和原图不提交。

Run python3 tools/check.py. Independently verify historical claims and calculations. Check image permissions. Keep restricted scans, private correspondence and manuscript files outside the public tree.
