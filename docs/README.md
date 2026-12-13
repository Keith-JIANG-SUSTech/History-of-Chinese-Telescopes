# 资料导航 · Research guide

[第一次来？先看成果总目录 / Start here](library.md)

[项目总览 / Overview](overview.md) · [项目沿革 / Project timeline](project-timeline.md) · [协作 / Contributing](../CONTRIBUTING.md)

| 想查什么 / Question | 从哪里开始 / Records | 边界 / Limits |
|---|---|---|
| 行业何时变化 / Industry milestones | [81 条事件](../data/industry.csv) · [71 条来源](../data/sources.csv) | T05 的 S001 对应 T05-S001，跨专题键须回原表 / Resolve keys within each module |
| 谁在制造 / Manufacturers | [信达 Synta](../data/synta.csv) · [裕众、天虎及其他企业 KUO and others](../data/relations.csv) · [博冠 Bosma](../data/bosma.csv) | 企业级合同不自动指向一个型号 / Contracts may cover multiple models |
| 型号如何演变 / Product families | [产品 Products](../data/products.csv) · [海外对照 Models](../data/models.csv) | 报价、配置与成交分开 / Distinguish quotes and sales |
| 哪个结论有依据 / Claims | [论断示例 Claims](../data/claims.csv) · [图像 Images](../data/images.csv) | 只列来源，授权另核 / Check rights separately |
| 书稿改到哪里 / Manuscript | [章节 Chapters](../data/chapters.csv) · [审校 Reviews](../data/reviews.csv) | implemented 为 unverified 表示尚未证实写回 / Check adoption separately |
| 原件在哪 / Originals | [文件清单 Inventory](../inventory/files.csv) | file_id 取 SHA-256 前十二位，加 F- 前缀 / Match to the private manifest by hash prefix |

文件分类采用 images 图片、review 审校及底本、research 续作材料、handover 历史交接、topics 专题增量、early 早期补充。图片优先分类，其余按来源包区分。原表空字段表示未记录，来源键保留原命名。工具只检查结构，不裁决真实性。

Images take priority over provenance categories. Blank fields preserve missing data. Source keys retain their original namespace. Structural checks cannot verify historical or scientific claims.
