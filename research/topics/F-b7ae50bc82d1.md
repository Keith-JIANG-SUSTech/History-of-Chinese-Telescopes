> 历史材料 / Historical record · F-b7ae50bc82d1 · [目录与使用条件 / Guide](../README.md)

# 玻璃数据与计算附录

|牌号|n_d|V_d|n_F−n_C|P_g,F|来源与复核|
|---|---:|---:|---:|---:|---|
|OHARA S-FPL51|1.49700|81.54|0.006095|0.5375|2023年5月OHARA目录，PDF第26页截图 [N40]|
|OHARA S-FPL53|1.43875|94.93|0.004622|0.5340|同上|
|OHARA S-FPL55|1.43875|94.66|0.004635|0.5340|同上|
|CDGM H-FK61|1.497000|81.61|0.006090|0.5379|成都光明原厂单页截图 [N41]|
|HOYA FCD1|1.49700|81.61|0.00609003|0.53885|HOYA 2017 Zemax目录镜像公式复算[N59]|
|HOYA FCD100|1.43700|95.10|0.00459515|0.53362|HOYA 2017 Zemax目录镜像公式复算[N60]|

校勘：OHARA三种玻璃直接使用原厂公布的θg,F，而非之前聊天中用舍入数值反算的0.5386/0.5346/0.5356。HOYA FCD100不同二手目录可见0.5336，应以取得的同版本原厂表为准；FCD1亦不应把0.5388与0.5389混用。

公式：V_d=(n_d−1)/(n_F−n_C)，P_g,F=(n_g−n_F)/(n_F−n_C)。高阿贝数只说明F-C范围色散较小；二级光谱须考虑配对片相对部分色散。薄透镜近轴双片的一阶消色差条件为 Φ1/V1+Φ2/V2=0，Φ1+Φ2=Φ。两条条件不能确定所有曲率和球差。球差随波长变化（spherochromatism，色球差）也不能从V_d单独预测。

原始链接：[OHARA FPL51目录](https://oharacorp.com/wp-content/uploads/2025/04/all-detailed-data-20250418.pdf#page=39)、[FPL53](https://oharacorp.com/wp-content/uploads/2025/04/esfpl53.pdf)、[FPL55](https://oharacorp.com/wp-content/uploads/2025/04/esfpl55.pdf)、[CDGM数据库](https://www.cdgmgd.com/database/toWebDatabase.htm?typeId=1&url=database)、[HOYA对应表](https://www.hoya-opticalworld.com/english/products/crossreference.html)、[HOYA光学定义](https://www.hoya-opticalworld.com/english/technical/002.html)。

原稿AiryLab多波长图表继续保留，但没有把旧报告重新核验为本轮实测。斯特列尔比应按波长、最佳焦点、共同焦面、是否加校正器及像差扣除方式分开。

## 第三轮：HOYA目录公式的可重复复算

使用2017-04-01 HOYA Zemax目录的公开镜像[N59][N60]，波长以µm为单位，谱线g=0.4358343、d=0.5875618、F=0.4861327、C=0.6562725。

|牌号|n_g|n_d|n_F|n_C|V_d|P_g,F|
|---|---:|---:|---:|---:|---:|---:|---:|
|FCD1|1.50450913|1.49699723|1.50122750|1.49513748|81.60838|0.53885183|
|FCD100|1.44263717|1.43700056|1.44018511|1.43558996|95.10039|0.53361906|

FCD1的舍入值0.5389和FCD100的0.5336与本次公式相符。历史专利0.5334仍保留为异来源记录，不再作为默认值。2026原厂中文下载入口存在但正文/文件未取得，不能称为最新目录直接核验。计算结果有效数字多于实际目录精度，仅用于复算。
