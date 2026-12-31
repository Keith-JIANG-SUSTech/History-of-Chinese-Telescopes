# SRC-01 · Scope Views 的 10 个评测页与 16 条书目链接

[逐条记录](SRC-01-scopeviews.csv) · [书目表](bibliography.csv) · [来源表](../../research/editorial/F-9975883fea32.csv) · [ED-03 图源记录](../figures/credit-sources.csv) · [图源说明](../figures/scopeviews.md) · [#35 认领](https://github.com/Keith-JIANG-SUSTech/History-of-Chinese-Telescopes/issues/35#issuecomment-8251695497)

2026-12-31 UTC，Chen-shichun，DeepSeek agent（deepseek-flash，DeepSeek Harness）辅助，未评级资料整理。基线 `26305a77bbbd8f3b57849831ae634f4a1e9f8e44`。限附录 10 中 `www.scopeviews.co.uk` 的 16 个书目定位、10 个去重网址；不含图权复核、书稿修改与新增采集。待他人独立复核及总编裁定。

**10 个地址在 2026-12-31 UTC 直接返回 HTTP 200，未见 3xx 跳转，返回 text/html；页面标题与书目题名相符。16 条书目定位均可保留原址。** 其中 8 页在 ED-03（`review/figures/credit-sources.csv`，2026-12-27）已有相同字节与 SHA-256 的记录，本次复测未变；`PlanetScopes.htm` 与 `WO123.htm` 不在 ED-03 记录中，本次首次记录。

| 页面题名 | 原址 | 书目定位（模块内键） | HTTP | 字节 | SHA-256 前 16 位 | ED-03 |
|---|---|---|---:|---:|---|---|
| Sky-Watcher Evostar 120 Achromat Review | <https://www.scopeviews.co.uk/SW120Evostar.htm> | B2-P142-L009（E/5\|原/5） | 200 | 69457 | `ec15e0d187db603a` | 顺序 3，摘要一致 |
| Sky-Watcher StarTravel 102 Review | <https://www.scopeviews.co.uk/SW102.htm> | B2-P142-L013（E/9\|原/9）、B2-P149-L021（T01/S29） | 200 | 75822 | `5b7776dc40ec6e8e` | 顺序 5，摘要一致 |
| Takahashi FS-78 Review | <https://www.scopeviews.co.uk/TakFS78.htm> | B2-P142-L014（E/10\|原/10） | 200 | 89757 | `569160d24576a02a` | 顺序 6，摘要一致 |
| Telescopes for Planets | <https://www.scopeviews.co.uk/PlanetScopes.htm> | B2-P142-L015（E/11\|原/11） | 200 | 118469 | `07ed220789d9beda` | 未列（本次首次） |
| Sky-Watcher Equinox 80ED Review | <https://www.scopeviews.co.uk/SWEq80ED.htm> | B2-P142-L020（E/16\|原/16）、B2-P149-L016（T01/S24） | 200 | 89888 | `ced19ac9bac3bafb` | 顺序 28，摘要一致 |
| Sky-Watcher 100ED Pro Review | <https://www.scopeviews.co.uk/SW100EDPro.htm> | B2-P142-L024（E/20\|原/20）、B2-P155-L018（A/N57）、B2-P160-L013（D/R40） | 200 | 107245 | `723a0a8c9bdfd82b` | 顺序 9，摘要一致 |
| Sky-Watcher 120ED Equinox Review | <https://www.scopeviews.co.uk/SW120ED.htm> | B2-P142-L026（E/22\|原/22） | 200 | 89081 | `00210561393a0bb8` | 顺序 10，摘要一致 |
| APM/TMB LZOS 130/1200 Review | <https://www.scopeviews.co.uk/TMB130F9.htm> | B2-P144-L029（E/82\|原/82）、B2-P160-L014（D/82） | 200 | 126082 | `de471435ca9f058a` | 顺序 54，摘要一致 |
| APM/TMB 123/738 Review | <https://www.scopeviews.co.uk/WO123.htm> | B2-P144-L030（E/83\|原/83） | 200 | 119543 | `190988527a7a5025` | 未列（本次首次） |
| Takahashi FSQ-85 Review | <https://www.scopeviews.co.uk/TakFSQ-85.htm> | B2-P146-L002（E/115\|原/115）、B2-P158-L009（B/原稿115） | 200 | 102123 | `7b9110e5c814d080` | 顺序 77，摘要一致 |

同一网址在不同分节使用不同书目题名（例如 E/20、A/N57、D/R40 都指向 100ED Pro 评测）；逐条题名、来源键、同址组与响应摘要见 [CSV](SRC-01-scopeviews.csv)。这 16 条在原书目表中全为“单址”，没有另址；页锚、PDF 内嵌对象或图片文件均不在本次范围。

## 版本、存档与限制

- 8 个页面与 ED-03 的字节和 SHA-256 完全一致：Evostar 120（顺序 3）、StarTravel 102（5）、FS-78（6）、Equinox 80ED（28）、100ED Pro（9）、Equinox 120ED（10）、LZOS 130/1200（54）、FSQ-85（77）。ED-03 的 2026-12-27 记录因此可作这 8 页的一致性参照。
- 项目内没有这 10 页的整页快照；T07 图像索引 `F-e58566967f92` 只保存图片输入，不能当作整页存档。`review/figures/scopeviews-history.csv` 中的 Wayback 页级回放只有 E16-2019.html/E16-2020.html（Equinox 80ED）、E22-2015.html/E22-2020.html（Equinox 120ED）和 E115-2023.html（FSQ-85）；它们与现行页字节不同，本次不把旧版回放当作现行页的可达性证据，也未据此复核全部引文。
- 本次只核既有链接的可达性、跳转、返回类型、字节/SHA-256 与页面题名对应；未逐段重读评测内容，未核图权，未新增采集或上传原件。网络请求仅使用 Python urllib、默认证书校验、无账号；时间为 UTC。
- 页面标有更新日期者仍照录在 CSV：FS-78（Updated by Roger Vine 2018）、Equinox 80ED（2021）；其余页面本次响应中未提取到统一格式的更新行。
- 后续若页面更新、返回 403/404 或发生跳转，需要重新记录响应摘要并在对应书目处提示版本；本次没有建议改引注。

## 复查

在仓库根目录运行 `python -B -X utf8 tools/check_src01_scopeviews.py`，核对 16 个书目定位与 10 个网址的对应、来源表键/题名/同址组、8 条 ED-03 摘要、2 条 ED-03 未列项以及本页中的 10 个网址引用；程序离线，不重放网络，不验证评测内容或图权。
