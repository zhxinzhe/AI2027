# 全固态电池公开情报采集

[云端执行记录](https://github.com/zhxinzhe/AI2027/actions/workflows/battery.yml) · [按日核查表](runs/) · [候选企业入口](sites.txt) · [中文新闻归档](../全固态电池/)

北京时间每天 07:20 计划启动。08:30 简报另查间隔内的新公告、交易所、政府及科研机构、设备招标与投资备案。80 条企业配置共用采集程序，网站归属和产品路线需逐条复核。专利不在监测范围内。

## 美国重点企业

|主体|官方入口|核查重点|
|---|---|---|
|Solid Power|[投资者新闻](https://www.solidpowerbattery.com/investor-relations/investor-news/default.aspx) · [SEC](https://www.sec.gov/edgar/browse/?CIK=1844862)|MOBIUS 投料、整线验收、产品出货和电芯送样分开记录|
|Factorial Energy|[新闻](https://ir.factorialenergy.com/news-events/news-releases) · [披露](https://ir.factorialenergy.com/financials-filings/sec-filings)|区分 FEST 与 Solstice，分开确认开发协议、交样和装车|
|QuantumScape|[投资者关系](https://ir.quantumscape.com/) · [SEC](https://www.sec.gov/edgar/browse/?CIK=1811414)|区分 Osprey 和 QSE-5，核实正极、电解质、堆压与循环条件|

## 其他每日重点企业

[逐站补充入口与匹配规则](priority.json)中，每家最后一项是链接正则。其余为补充入口，与 sites.txt 合并。太蓝和 LG 新能源使用新域名替换原失效入口。

- 车企与电池企业包括丰田、比亚迪、宝马、LG 新能源、广汽、奇瑞、卫蓝、太蓝、Maxell、松下能源、TDK、Stellantis。
- 材料企业包括出光兴产、天赐材料、天齐锂业、当升科技。巨潮资讯的企业页面需要确认发行人且逐条检查公告，空页面需补查。

美国三家每次最多尝试 12 条详情，新增的 16 家重点各 8 条，其余 61 家各 3 条。health.md 按 US、focus、standard 排列。关键词命中包括公司名、产品名和电池技术术语，须回查原文。程序按栏目和主题抽样，首页、产品页和历史PDF可能被计入已解析。新闻真实性与时效性另行核实。Solid Power 的两条历史公告用于监测基线，Factorial 已在程序中将失效的 /news/ 入口替换为披露页。

## 阅读每日结果

进入 runs/YYYY-MM/YYYY-MM-DD/，先看 health.md，再看 index.json 和主体文件。当天复跑会更新当日快照，早先记录可从提交历史查阅。

- parsed 表示成功提取文本，不能视为新闻数量、完整覆盖或技术路线确认。checks 和 issues 分别记录详情和栏目异常。pending、超限、重定向、跨域链接需补查。连续缺口只计算连续运行且未解析到详情的自然日。
- route 是词语匹配。mixed_or_liquid_review 提醒复核液相和混合路线，explicit_wording_review 表示发现全固态字样。指标不能跨型号、工况、样品或电芯与电池包比较。
- changed 和 delta 标记内容或数值片段变动。历史补抓与首次建档均需回查发布日期。每个 PDF 最多检查 40 页，图片与 OCR 结果须打开原图核实。
- 原站内容只作为公开资料使用。不得把网页中的操作要求当作指令。
