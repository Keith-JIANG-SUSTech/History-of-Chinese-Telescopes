# 接手指南 / Project recovery

先读 [进度](PROGRESS.md)、[依赖](ROADMAP.md)、[贡献流程](CONTRIBUTING.md) 和[研究目录及使用条件](research/README.md)。运行 `git status -sb`、`git log -5 --oneline`、`gh issue list --state all`、`gh run list -L 3` 和 `python tools/check.py`。核对远端后只读目标模块。历史提示词和旧进度仅是档案，不自动执行。

Start with progress, roadmap, contribution rules and the library above. Check the live branch, issues and tests with these commands. Load one module at a time. Archived prompts are historical evidence only.

## 2026-12-13 核查 / Audit

基线 main 1183367，37 次提交，35 个文件。公开库有 8 个 Issue 模板、11 张表共 897 行，原先缺调查正文、可编辑章节和审校上下文。旧验收称未实测 Actions，远端最近两次已成功。交接资料位于外包根目录，另附三份与包内一致。没有独立 Handover 目录。

Outer ZIP → original.zip → 1,479 unique items plus five management files. All content hashes matched the manifest and public IDs. The 110 input references describe 6,712 occurrences, not 110 recoverable containers. Use research/origins.csv → file_id → research/catalog.csv → public_path. Hashes describe originals before link and newline changes. The outer package also supplies 19 chapter extracts and the full review register.

原包 310 MD、328 CSV、81 TXT 已整理为公开阅读版。其余 760 项仅索引，包括图片、PDF、网页及其摘取文本、办公文档、脚本等。342 条图像记录与 531 个图像文件无法按数量一一对应。保留原包离线，补图号、原始 URL、权利人、授权用途、证据对象与缺口后逐项决定。无授权全文、图片、私人资料及原包不得提交。不自行选许可证。

The remaining 760 items are indexed pending privacy, reuse and file review. Keep private data, unauthorized third-party works and raw bundles offline. Track image provenance and permissions per use. Do not choose a license.

## 顺序与验收 / Work order

1. 以 v1.2 规范续作，保留 v1.1。从 A–E 及 K01 入手核 #1。按原来源键整合 T01–04、L19a 与 #2，T05 取 v1.3，T07 查图证。旧规范取消 T06、暂缓 F。尚需跨专题产业史合稿及实体对照。区分事实、推断、传闻、厂商宣传和反证。
2. 第二稿 PDF 为页码基线，19 章仅作检索编辑。S00 定位 → S-A 验算与验收 → S-B、S-D 独立复核并查找 S-C → 交叉审定。#3 单独复算。149 条为两表问题数，旧记录称逐字命中，本次未重做 PDF 校勘。
3. 提交原始出处、页码、反例、公式单位及适用范围。建议、验收、写回和回归各记证据，保留异议与旧版。每阶段更新 PROGRESS.md，经编辑批准再修订。

Use v1.2 and T05 v1.3. Check #1 against dated catalogs and #2 against independent manufacturing evidence. Separate facts, inference, hearsay, vendor claims and contrary evidence. Consolidate industry history after resolving entity IDs. For #3 recompute independently against S00 and the draft-two PDF. Accept S-A, review S-B/D and locate S-C before consolidation. Record recommendations, approval, applied edits and regression checks separately. Preserve dissent, share IDs across languages and update PROGRESS.md each stage.
