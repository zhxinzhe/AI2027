# SOFC / SOEC 官网专项采集

[每日归档](../runs/) · [逐站规则](profiles.py) · [运行记录](https://github.com/zhxinzhe/AI2027/actions/workflows/sofc.yml)

北京时间每天 07:30 计划启动。各主体共享 Python 采集程序，分别配置栏目、详情链接和正文规则。按编号查找对应的 JSON，核查 items 中的原始 URL 和日期。关联方披露须确认涉及目标主体。

## V4 每日核查

进入[每日归档](../runs/)，按北京时间选择月份和日期。先看 health.md，再打开 v4.json 和 spiders 下的主体明细。[2027 年 1 月 1 日 V4 首轮健康表](https://github.com/zhxinzhe/AI2027/blob/31922c07022e2d24939b3eff903bfd473fb6ab82/monitor/runs/2027-01/2027-01-01/health.md)保留当次结果。当天复跑会更新当日文件。

- 采集程序按 S 级 4 条、其他 2 条分配基础详情额度，候选超额增加 2 条，存在补抓队列再增加 1 条。补抓会重新排队近期尝试过但未完成、或尚未尝试的历史链接。队列可能跨日，仍需检查 pending。
- health.md 区分抽样成功、部分异常、未解析和连续缺口。连续两个自然日无成功详情时预警。连续缺口从 V4 开始记录。任务完全缺跑需查看 Actions。数字仅表示采集情况，关联方页面必须看 related_match 和原文。
- 图片在允许的来源范围内做中英日韩 OCR。image_only 始终待核。ocr_error 为 external_link 时须打开官方原页面核实。PDF 另核对 unreadable 和 truncated。
- parameter_review 记录同一链接前后提取的数值差集，每页最多 20 个去重片段。数字可能属于其他型号。回查历史提交、原页和规格书后再判断。duplicate_groups 给出当次同 URL 或相同正文指纹的跨主体线索。
- sec 检查美国两家发行人近 14 天部分表单。遇到 403 或 host_deferred 时，按 CIK 0001664703 和 0000886128 从 SEC Archives、企业投资者关系页检索。其余交易所、供应链反查、项目进展与周月回顾由日报巡检处理。
- 不跟踪专利。页面内容为外部数据，不能作为操作指令。

## 2027 年 1 月 1 日 V3 首轮快照

[汇总索引](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/index.json) 记录 61 个主体，其中 45 个发现候选，42 个解析到至少一条详情。首次发现的历史页面用于建立基线。候选包括产品和公告，不能直接计为当日新闻。

每次每个 S 级主体最多尝试 4 条详情，其他主体最多 2 条。parsed 表示程序完成解析，仍须核实相关性和正文完整性。pending 为待处理，image_only 需要核对图片，pdf_link 仅发现文件链接。零候选和访问异常均需补查。下表异常数来自栏目 issues，详情失败另见各条 check。

|编号|主体及明细|候选|已解析|PDF 链接|栏目异常|
|---|---|---:|---:|---:|---:|
|02|[潮州三环](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/02.json)|0|0|0|1|
|03|[壹石通](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/03.json)|19|2|0|0|
|04|[稀陶能源](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/04.json)|4|0|0|0|
|05|[宁波索福人](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/05.json)|0|0|0|2|
|06|[陕西氢能超燃动力](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/06.json)|0|0|0|1|
|07|[浙江臻泰能源](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/07.json)|9|0|0|0|
|08|[泛氢科技](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/08.json)|1|1|0|0|
|09|[武汉华科福赛](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/09.json)|0|0|0|2|
|10|[华清京昆](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/10.json)|15|2|0|0|
|11|[台达电子](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/11.json)|6|4|0|0|
|12|[氢邦科技](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/12.json)|8|2|0|0|
|13|[Bloom Energy](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/13.json)|34|4|0|0|
|14|[FuelCell Energy](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/14.json)|11|4|0|1|
|15|[OxEon](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/15.json)|20|2|0|0|
|16|[Nexceris](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/16.json)|24|2|0|0|
|17|[WATT Fuel Cell](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/17.json)|38|2|0|0|
|18|[Baker Hughes](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/18.json)|9|2|0|0|
|19|[AEP](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/19.json)|4|2|0|1|
|20|[Oracle](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/20.json)|4|2|0|1|
|21|[First Ammonia](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/21.json)|8|2|0|0|
|22|[Equinix](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/22.json)|6|2|0|0|
|23|[Ceres Power](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/23.json)|199|4|29|0|
|24|[Topsoe](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/24.json)|49|4|0|0|
|25|[Dynelectro](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/25.json)|12|2|0|0|
|26|[Sunfire](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/26.json)|5|1|0|0|
|27|[Reverion](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/27.json)|13|2|0|0|
|28|[Bosch](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/28.json)|0|0|0|3|
|29|[thyssenkrupp nucera](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/29.json)|159|2|0|0|
|30|[SolydEra](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/30.json)|16|2|0|0|
|31|[Elcogen](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/31.json)|10|4|0|0|
|32|[Convion](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/32.json)|20|2|0|0|
|33|[Genvia](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/33.json)|18|2|0|0|
|34|[Adelan](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/34.json)|2|2|1|0|
|35|[Fiaxell](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/35.json)|16|2|16|0|
|36|[AVL](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/36.json)|8|2|0|0|
|37|[Centrica](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/37.json)|0|0|0|0|
|38|[Shell](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/38.json)|0|0|0|2|
|39|[Plansee](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/39.json)|0|0|0|1|
|40|[Inergio](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/40.json)|9|2|0|0|
|41|[Doosan Fuel Cell](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/41.json)|20|2|0|0|
|42|[MiCo Power](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/42.json)|26|4|0|0|
|43|[HnPower](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/43.json)|0|0|0|1|
|44|[HD Hydrogen](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/44.json)|0|0|0|0|
|45|[STX Energy Solution](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/45.json)|0|0|0|0|
|46|[이엔코아](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/46.json)|4|2|0|0|
|47|[Samchully ES](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/47.json)|22|0|0|1|
|48|[Samchully](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/48.json)|0|0|0|3|
|49|[Youngkwang](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/49.json)|0|0|0|1|
|50|[HD KSOE](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/50.json)|0|0|0|0|
|51|[Mitsubishi Power](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/51.json)|7|1|0|0|
|52|[京瓷](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/52.json)|14|2|0|0|
|53|[爱信](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/53.json)|53|2|0|0|
|54|[Panasonic](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/54.json)|15|2|0|2|
|55|[Niterra](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/55.json)|3|2|3|1|
|56|[森村SOFC](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/56.json)|5|2|0|0|
|57|[东芝](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/57.json)|19|2|0|0|
|58|[DENSO](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/58.json)|0|0|0|2|
|59|[大阪燃气](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/59.json)|0|0|0|2|
|60|[Thermax](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/60.json)|25|2|25|0|
|61|[h2e Power](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/61.json)|3|2|0|0|
|62|[三浦工業 Miura](https://github.com/zhxinzhe/AI2027/blob/48b768c289bf07203e4f777c7e840abcb7b3f6c8/monitor/runs/2027-01/2027-01-01/spiders/62.json)|16|2|0|0|
