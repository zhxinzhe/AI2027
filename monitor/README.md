# 全球 SOFC/SOEC 官网巡检

[工作流运行记录](https://github.com/zhxinzhe/AI2027/actions/workflows/sofc.yml) · [每日扫描结果](runs/) · [固定入口](sources.json) · [首轮本地核查明细](initial-audit.json)

计划在北京时间每天 07:30 开始。08:30 日报读取当天目录内的 index.json，根据企业编号查看同目录下的明细。GitHub 排队或扫描延迟时，日报直接补查，不会沿用昨日记录。日常修改名单或程序也会触发扫描。可在 Actions 中选择 Run workflow 手动补扫。

## 如何解读结果

- baseline 为首次建立基线。same 仅表示网页可解析部分未变化。changed 指页面文字、标题或链接变化，需要进一步核对事件和日期。
- failed 表示访问或解析失败。保留前一次有效记录。iframe 为嵌入内容提示。动态加载、未翻页的历史记录及附件内容不计入静态核查。
- signals 保留当日各次变化。relevant 仅用于排序，不能替代正文核实。页面改版或语言差异也会引起变化。
- state 记录最近成功的页面摘要和公开链接。baseline.json 保存本地首次扫描的摘要与链接指纹，供缺少历史的页面首次比对。
- 只收录公开网页。不发布个人信息、凭证、完整第三方文章或非公开合同。网站访问受阻时按地区语言从公告、交易所和合作方补查。

## 2027 年 1 月 1 日本地初检

共 62 个跟踪对象，其中包含项目客户、合作方、历史业务和间接来源。韩国 [STX Energy Solution 已于 2024 年 7 月完成清算](https://kind.krx.co.kr/external/2026/03/16/002135/20260316006113/11011.htm)，仅跟踪历史披露。[三浦工业](https://www.miuraz.co.jp/news/newsrelease/index.php)另列。

本地扫描解析了 247 个固定入口中的 194 个。下表仅记录初检情况。每日云端结果以 runs 目录为准。

| 编号 | 跟踪对象 | 来源 | 解析数 / 配置数 | 未完成原因 |
|---|---|---|---:|---|
| 01 | 潍柴动力 | 企业入口 | 5 / 5 | — |
| 02 | 潮州三环 | 企业入口 | 0 / 2 | HTTP_404、blocked_or_maintenance |
| 03 | 壹石通 | 企业入口 | 3 / 3 | — |
| 04 | 稀陶能源 | 企业入口 | 6 / 6 | — |
| 05 | 宁波索福人 | 企业入口 | 0 / 2 | sparse_or_dynamic |
| 06 | 陕西氢能超燃动力 | 关联来源 | 0 / 1 | robots_HTTP_503 |
| 07 | 浙江臻泰能源 | 关联来源 | 2 / 2 | — |
| 08 | 泛氢科技 | 企业入口 | 6 / 6 | — |
| 09 | 武汉华科福赛 | 企业入口 | 0 / 4 | sparse_or_dynamic |
| 10 | 华清京昆 | 关联来源 | 1 / 1 | — |
| 11 | 台达电子 | 企业入口 | 2 / 5 | sparse_or_dynamic |
| 12 | 氢邦科技 | 企业入口 | 6 / 6 | — |
| 13 | Bloom Energy | 企业入口 | 8 / 8 | — |
| 14 | FuelCell Energy | 企业入口 | 8 / 9 | iframe_or_dynamic |
| 15 | OxEon | 企业入口 | 3 / 3 | — |
| 16 | Nexceris | 企业入口 | 5 / 5 | — |
| 17 | WATT Fuel Cell | 企业入口 | 5 / 5 | — |
| 18 | Baker Hughes | 企业入口 | 3 / 3 | — |
| 19 | AEP | 企业入口 | 3 / 5 | iframe_or_dynamic |
| 20 | Oracle | 企业入口 | 0 / 3 | robots_HTTP_403 |
| 21 | First Ammonia | 企业入口 | 3 / 3 | — |
| 22 | Equinix | 企业入口 | 3 / 5 | robots_HTTP_403、robots_redirect |
| 23 | Ceres Power | 企业入口 | 7 / 7 | — |
| 24 | Topsoe | 企业入口 | 7 / 7 | — |
| 25 | Dynelectro | 企业入口 | 5 / 5 | — |
| 26 | Sunfire | 企业入口 | 5 / 5 | — |
| 27 | Reverion | 企业入口 | 5 / 5 | — |
| 28 | Bosch | 企业入口 | 0 / 4 | robots_redirect |
| 29 | thyssenkrupp nucera | 企业入口 | 5 / 7 | iframe_or_dynamic |
| 30 | SolydEra | 企业入口 | 4 / 4 | — |
| 31 | Elcogen | 企业入口 | 5 / 5 | — |
| 32 | Convion | 企业入口 | 4 / 4 | — |
| 33 | Genvia | 企业入口 | 4 / 4 | — |
| 34 | Adelan | 企业入口 | 3 / 3 | — |
| 35 | Fiaxell | 企业入口 | 4 / 4 | — |
| 36 | AVL | 企业入口 | 2 / 2 | — |
| 37 | Centrica | 企业入口 | 3 / 3 | — |
| 38 | Shell | 企业入口 | 0 / 4 | sparse_or_dynamic |
| 39 | Plansee | 企业入口 | 0 / 1 | robots_HTTP_403 |
| 40 | Inergio | 企业入口 | 3 / 3 | — |
| 41 | Doosan Fuel Cell | 企业入口 | 9 / 9 | — |
| 42 | MiCo Power | 企业入口 | 4 / 4 | — |
| 43 | HnPower | 企业入口 | 0 / 1 | sparse_or_dynamic |
| 44 | HD Hydrogen | 企业入口 | 2 / 3 | sparse_or_dynamic |
| 45 | STX Energy Solution | 关联来源 | 2 / 2 | — |
| 46 | 이엔코아 | 企业入口 | 3 / 3 | — |
| 47 | Samchully ES | 企业入口 | 5 / 7 | iframe_or_dynamic、sparse_or_dynamic |
| 48 | Samchully | 企业入口 | 0 / 4 | robots_redirect |
| 49 | Youngkwang | 企业入口 | 0 / 1 | robots_redirect |
| 50 | HD KSOE | 企业入口 | 3 / 3 | — |
| 51 | Mitsubishi Power | 企业入口 | 4 / 4 | — |
| 52 | 京瓷 | 企业入口 | 4 / 4 | — |
| 53 | 爱信 | 企业入口 | 5 / 5 | — |
| 54 | Panasonic | 企业入口 | 1 / 5 | iframe_or_dynamic、robots_HTTP_403 |
| 55 | Niterra | 企业入口 | 4 / 5 | iframe_or_dynamic |
| 56 | 森村SOFC | 关联来源 | 1 / 1 | — |
| 57 | 东芝 | 企业入口 | 3 / 3 | — |
| 58 | DENSO | 企业入口 | 0 / 4 | robots_HTTP_403 |
| 59 | 大阪燃气 | 企业入口 | 0 / 3 | robots_HTTP_403 |
| 60 | Thermax | 企业入口 | 4 / 4 | — |
| 61 | h2e Power | 企业入口 | 1 / 1 | — |
| 62 | 三浦工業 Miura | 企业入口 | 1 / 2 | soft_404 |

## 栏目直达

- **潍柴动力**　[首页或主入口](https://www.weichai.com/) · [新闻与事件](https://www.weichai.com/group/weichai/cn/media-hub/news2/index.html) · [固体氧化物燃料电池](https://product.weichai.com/group/product/cn/products/energy-power/sofc/index.html) · [招标采购](https://www.weichai.com/group/weichai/cn/media-hub/tendering/index.html) · [信息公开](https://www.weichai.com/group/weichai/cn/media-hub/information-disclosure/index.html)
- **潮州三环**　[首页或主入口](https://www.cctc.cc/) · [news_en.html](https://www.cctc.cc/news_en.html)
- **壹石通**　[首页或主入口](https://www.estonegroup.com/) · [企业新闻](https://www.estonegroup.com/info.php?class_id=103101) · [投资者关系](https://www.sse.com.cn/assortment/stock/list/info/announcement/index.shtml?productId=688733)
- **稀陶能源**　[首页或主入口](https://www.xtalenergy.com/) · [SOFC发电系统](https://www.xtalenergy.com/zh-cn/SOFC_System) · [SOC电堆](https://www.xtalenergy.com/zh-cn/SOC_Stack) · [电池片](https://www.xtalenergy.com/zh-cn/SOC_Cell) · [电解制氢](https://www.xtalenergy.com/zh-cn/hydrogen_production) · [稀陶技术](https://www.xtalenergy.com/zh-cn/Technical)
- **宁波索福人**　[首页或主入口](https://www.sofc.com.cn) · [fzlc](https://www.sofc.com.cn/fzlc)
- **陕西氢能超燃动力**　[陕西氢能集团关联入口，非独立官网](https://www.sxqn.cn/)
- **浙江臻泰能源**　[历史投资方西子洁能，非独立官网](https://www.xizice.com/) · [西子洁能新闻（关联）](https://www.xizice.com/news1/)
- **泛氢科技**　[首页或主入口](https://www.phpowers.com/) · [公司新闻](https://www.phpowers.com/gongsixinwen.html) · [SOFC发电系统](https://www.phpowers.com/Genset.html) · [SOEC电解系统](https://www.phpowers.com/SOECdianjiechi.html) · [电堆](https://www.phpowers.com/chanpinxilie2.html) · [单电池](https://www.phpowers.com/chanpinxilie1.html)
- **武汉华科福赛**　[首页或主入口](https://www.hkfcchina.com) · [xwzx](https://www.hkfcchina.com/xwzx) · [cpzx](https://www.hkfcchina.com/cpzx) · [sofcjs](https://www.hkfcchina.com/sofcjs)
- **华清京昆**　[行业平台商铺（非官网）](https://huatsing.cnpowder.com.cn/)
- **台达电子**　[首页或主入口](https://www.deltaww.com/en-US/index) · [Press](https://www.deltaww.com/en-US/press) · [Investors](https://www.deltaww.com/en-US/investors) · [Financials](https://www.deltaww.com/en-US/investors/financials) · [Download Center](https://www.deltaww.com/en-US/service-support/download-center)
- **氢邦科技**　[首页或主入口](https://www.h2-bank.com) · [gongsixinwen.html](https://www.h2-bank.com/gongsixinwen.html) · [xinwenzixun.html](https://www.h2-bank.com/xinwenzixun.html) · [Product_detail/pingguanxingdianchi](https://www.h2-bank.com/Product_detail/pingguanxingdianchi.html) · [Product_detail/pingbanxingdianchi.](https://www.h2-bank.com/Product_detail/pingbanxingdianchi.html) · [Product_detail/gutiyanghuawuranlia](https://www.h2-bank.com/Product_detail/gutiyanghuawuranliaodianchifadianxitong-SOFC-.html)
- **Bloom Energy**　[首页或主入口](https://www.bloomenergy.com/) · [Newsroom](https://www.bloomenergy.com/newsroom/) · [Investors](https://investor.bloomenergy.com/overview/default.aspx) · [Technology](https://www.bloomenergy.com/technology/) · [Events](https://www.bloomenergy.com/events/) · [Data Centers](https://www.bloomenergy.com/industries/data-center-power/) · [Reports](https://www.bloomenergy.com/resources) · [financials-and-filings/sec-filings](https://investor.bloomenergy.com/financials-and-filings/sec-filings/default.aspx)
- **FuelCell Energy**　[首页或主入口](https://www.fuelcellenergy.com/) · [Press & Media](https://www.fuelcellenergy.com/coverage) · [Events](https://www.fuelcellenergy.com/events) · [Investors](https://investor.fce.com/Investors/default.aspx) · [Financial Information](https://investor.fce.com/Financial-Information/default.aspx) · [Electrolysis](https://www.fuelcellenergy.com/applications/solid-oxide-electrolysis) · [Data Centers](https://www.fuelcellenergy.com/industries/data-centers) · [press-releases/default.aspx](https://investor.fce.com/press-releases/default.aspx) · [Financial-Information/Quarterly-Re](https://investor.fce.com/Financial-Information/Quarterly-Results/default.aspx)
- **OxEon**　[首页或主入口](https://www.oxeonenergy.com/) · [News](https://www.oxeonenergy.com/projects) · [Technology](https://www.oxeonenergy.com/technology)
- **Nexceris**　[首页或主入口](https://nexceris.com/) · [Newsroom](https://nexceris.com/newsroom/) · [Events](https://nexceris.com/events/) · [Fuel Cells & Electrolysis](https://nexceris.com/industries/fuel-cells-electrolysis/) · [Resource Library](https://nexceris.com/resources/)
- **WATT Fuel Cell**　[首页或主入口](https://wattfuelcell.com/) · [News](https://wattfuelcell.com/press/) · [Resources](https://wattfuelcell.com/resources/) · [Technology](https://wattfuelcell.com/technology/) · [Products](https://wattfuelcell.com/products/)
- **Baker Hughes**　[首页或主入口](https://www.bakerhughes.com/) · [Newsroom](https://www.bakerhughes.com/company/newsroom) · [Investors](https://investors.bakerhughes.com/)
- **AEP**　[首页或主入口](https://www.aep.com/) · [View More News](https://www.aep.com/news/stories/?yearPublished=-1&topic=Press_Releases&page=1) · [Investor Info](https://www.aep.com/investors/) · [Events & Presentations](https://www.aep.com/investors/events/) · [Filings & Reports](https://www.aep.com/investors/financial/)
- **Oracle**　[首页或主入口](https://www.oracle.com/news/) · [press](https://search.oracle.com/press) · [corporate/rss/](https://www.oracle.com/corporate/rss/)
- **First Ammonia**　[首页或主入口](https://firstammonia.com/) · [News & Updates](https://firstammonia.com/news/) · [Projects](https://firstammonia.com/projects/)
- **Equinix**　[首页或主入口](https://www.equinix.com) · [](https://newsroom.equinix.com/) · [news-events/press-releases](https://investor.equinix.com/news-events/press-releases) · [financial-information](https://investor.equinix.com/financial-information) · [sec-filings/annual-reports](https://investor.equinix.com/sec-filings/annual-reports)
- **Ceres Power**　[首页或主入口](https://ceres.tech/) · [News and insights](https://ceres.tech/newsroom/) · [Regulatory news](https://ceres.tech/investors/regulatory-news/) · [Results, reports and presentations](https://ceres.tech/investors/results-reports-and-presentations/) · [Press](https://ceres.tech/press/) · [Events](https://ceres.tech/newsroom/events/) · [Products](https://ceres.tech/products-and-applications/products/)
- **Topsoe**　[首页或主入口](https://www.topsoe.com/) · [News](https://www.topsoe.com/news) · [Events](https://www.topsoe.com/events) · [Press room](https://www.topsoe.com/press-room) · [Financial reports](https://www.topsoe.com/investors/financial-reports) · [Financial releases](https://www.topsoe.com/investors/financial-releases) · [Technical articles](https://www.topsoe.com/knowledge-and-insights/technical-articles)
- **Dynelectro**　[首页或主入口](https://dynelectro.com/) · [All news](https://dynelectro.com/news) · [Products](https://dynelectro.com/products) · [Technology](https://dynelectro.com/technology) · [Projects](https://dynelectro.com/projects)
- **Sunfire**　[首页或主入口](https://sunfire.de/en/) · [News](https://sunfire.de/en/newsroom/) · [Media Center](https://sunfire.de/en/newsroom/media-center/) · [Events](https://sunfire.de/en/newsroom/events/) · [Sunfire-HyLink SOEC](https://sunfire.de/en/products/sunfire-hylink-soec/)
- **Reverion**　[首页或主入口](https://reverion.com/) · [News](https://reverion.com/news/) · [Projekte](https://reverion.com/projekte/) · [Technologie](https://reverion.com/technologie/) · [Alle Veranstaltungen](https://reverion.com/category/veranstaltungen/)
- **Bosch**　[首页或主入口](https://www.bosch-presse.de/pressportal/de/en/news/) · [Press Releases](https://www.bosch-presse.de/pressportal/de/en/overview/pressemeldungen.html) · [Events](https://www.bosch-presse.de/pressportal/de/en/overview/events.html) · [Energy and Building Technology](https://www.bosch-presse.de/pressportal/de/en/news/energy-and-building-technology/)
- **thyssenkrupp nucera**　[首页或主入口](https://www.thyssenkrupp-nucera.com/) · [News & Press Releases](https://www.thyssenkrupp-nucera.com/newsroom/news-press-releases) · [SOEC Test Facility](https://www.thyssenkrupp-nucera.com/technologies/future-solutions/soec-test-facility) · [Publications & Media](https://www.thyssenkrupp-nucera.com/newsroom/publications-media) · [Events](https://www.thyssenkrupp-nucera.com/newsroom/events) · [Publications](https://investors.thyssenkrupp-nucera.com/investors/publications) · [Financial news](https://investors.thyssenkrupp-nucera.com/investors/financial-news)
- **SolydEra**　[首页或主入口](https://www.solydera.com/) · [News & Events](https://www.solydera.com/en/the-company/news-events/) · [Media](https://www.solydera.com/en/the-company/press-area/) · [Business Areas & Solutions](https://www.solydera.com/en/business-areas-solutions/)
- **Elcogen**　[首页或主入口](https://elcogen.com/) · [News & Insights](https://elcogen.com/newsinsights) · [View products](https://elcogen.com/products-overview) · [Technology](https://elcogen.com/technology) · [Reports & Updates](https://elcogen.com/reports-updates/)
- **Convion**　[首页或主入口](https://convion.fi/) · [News](https://convion.fi/news/) · [Products](https://convion.fi/products/) · [Technology](https://convion.fi/technology/)
- **Genvia**　[首页或主入口](https://www.genvia.com/) · [News](https://www.genvia.com/news-press/) · [Publications](https://www.genvia.com/publications/) · [EU Collaborations](https://www.genvia.com/eu-collaborations/)
- **Adelan**　[首页或主入口](https://adelan.co.uk/) · [Archived Media](https://adelan.co.uk/media) · [NewGenSOFC New Generation Solid Ox](https://adelan.co.uk/newgensofc/)
- **Fiaxell**　[首页或主入口](https://fiaxell.com/) · [News](https://fiaxell.com/news) · [All SOFC / SOEC Fiaxell Brochures ](https://fiaxell.com/products/auxiliaries/sofc-soec-button-fuel-cell-test-fixture-rig-bench-10x10-stack-system-water-h2o-hydrogen-h2-co2-co-electrolysis-electrolyser-electrolyzer-steam-steamer-sealing-glass-mica-protective-layer-comno4-ceramic-interconnect-crofer-chromium-poisoning-tubular-gold-au-platinum-pt-mesh-gauze-grid-fabric-eis-fra-impedance-spectroscopy-bode-nyquist-plot-h2-generator-inks-paste-slurry-lscf-ysz-nio-gdc-tape-caster) · [Short stack kit](https://fiaxell.com/products/test-set-up-short-stack-and-other-kits/short-stack-setup-cell-test-bench-rig-stand-fixture-station-equipment-manufacturer-interconnect-crofer-protective-coating-sealing-glass-mica-solid-oxide-fuel-button-single-large-cell-testing-sofc-soec-electrolysis-steamer-hydrogen-methane-ammonia-h2-ch4-nh3-h2o-co2-alcohol-steam-reforming-pox-gas-processing-iv-curve-eis-analysis-impedance-fuelcell-material-store-greenlight-fuelcon-probostat)
- **AVL**　[首页或主入口](https://www.avl.com/en) · [en/press/press-releases](https://www.avl.com/en/press/press-releases)
- **Centrica**　[首页或主入口](https://www.centrica.com) · [media-centre/news](https://www.centrica.com/media-centre/news) · [investors](https://www.centrica.com/investors)
- **Shell**　[首页或主入口](https://www.shell.com/) · [news-and-insights/newsroom.html](https://www.shell.com/news-and-insights/newsroom.html) · [investors/news-and-filings.html](https://www.shell.com/investors/news-and-filings.html) · [investors/results-and-reporting/an](https://www.shell.com/investors/results-and-reporting/annual-report)
- **Plansee**　[首页或主入口](https://www.plansee.com/en/)
- **Inergio**　[首页或主入口](https://www.inergio.com/) · [Blog](https://www.inergio.com/blog) · [Product](https://www.inergio.com/product)
- **Doosan Fuel Cell**　[首页或主入口](https://www.doosanfuelcell.com/kr/) · [뉴스](https://www.doosanfuelcell.com/kr/media-center/medi-0101/) · [IR자료](https://www.doosanfuelcell.com/kr/ir/inve-0101/) · [공시](https://www.doosanfuelcell.com/kr/ir/inve-0401/) · [전자공고](https://www.doosanfuelcell.com/kr/ir/inve-0501/) · [SOFC](https://www.doosanfuelcell.com/kr/prod/prod-0201/) · [PAFC](https://www.doosanfuelcell.com/kr/prod/prod-0101/) · [카탈로그 & 영상](https://www.doosanfuelcell.com/kr/media-center/medi-0201/) · [SOFC Stack](https://www.doosanfuelcell.com/kr/prod/prod-0202/)
- **MiCo Power**　[首页或主入口](https://www.micopower.com/kr/index.php) · [보도자료](https://www.micopower.com/kr/notice/board.php) · [공지사항](https://www.micopower.com/kr/ir/board.php) · [연료전지 TUCY](https://www.micopower.com/kr/sofc/tucy.php)
- **HnPower**　[首页或主入口](https://www.hnpower.co.kr)
- **HD Hydrogen**　[首页或主入口](https://hdhydrogen.com/) · [kr/news-room/list](https://hdhydrogen.com/kr/news-room/list) · [en/news-room/list](https://hdhydrogen.com/en/news-room/list)
- **STX Energy Solution**　[原母公司新闻](https://www.hd-marineengine.com/page.do?MENU_ID=M05-01-00) · [原母公司IR](https://www.hd-marineengine.com/page.do?MENU_ID=M03-09-00)
- **이엔코아**　[首页或主入口](https://www.enkoa.co.kr/) · [NEWS](https://www.enkoa.co.kr/board/news) · [PRODUCT](https://www.enkoa.co.kr/page/product)
- **Samchully ES**　[首页或主入口](https://www.samchullyes.co.kr/) · [뉴스센터](https://www.samchullyes.co.kr/news/news_iframe) · [栏目](https://www.samchullyes.co.kr/business/generatingCeil) · [주요연혁](https://www.samchullyes.co.kr/introduce/history) · [홍보자료](https://www.samchullyes.co.kr/board/finance_notice) · [브로슈어](https://www.samchullyes.co.kr/board/brochure/list) · [电子公告](https://www.samchullyes.co.kr/board/common_notice/list)
- **Samchully**　[首页或主入口](https://www.samchully.co.kr/en/) · [IR자료실](https://www.samchully.co.kr/en/invest/pds/result-list.do) · [뉴스센터](https://www.samchully.co.kr/en/pr/news-center/annual-report.do) · [R&D](https://www.samchully.co.kr/en/company/rnd/overview.do)
- **Youngkwang**　[首页或主入口](https://ykmc.com/)
- **HD KSOE**　[首页或主入口](https://www.hd-ksoe.com/) · [뉴스룸](https://www.hd-ksoe.com/kr/media/newsroom/list) · [월간 IR뉴스](https://www.hd-ksoe.com/kr/investors/ir-dataroom/monthly-ir/list)
- **Mitsubishi Power**　[首页或主入口](https://power.mhi.com/) · [Latest News](https://power.mhi.com/news) · [Fuel Cells](https://power.mhi.com/products/sofc) · [Technical Information](https://power.mhi.com/products/gasturbines/technology)
- **京瓷**　[首页或主入口](https://www.kyocera.co.jp/) · [一覧を見る](https://www.kyocera.co.jp/newsroom/index.html) · [株主・投資家の 皆様へ](https://www.kyocera.co.jp/ir/index.html) · [電子公告](https://www.kyocera.co.jp/ir/announcement.html)
- **爱信**　[首页或主入口](https://www.aisin.com/jp/) · [一覧を見る](https://www.aisin.com/jp/news/) · [IR資料（決算・有価証券報告書）](https://www.aisin.com/jp/investors/settlement/) · [IRイベント（事業説明会等）](https://www.aisin.com/jp/investors/business-briefing/) · [公告](https://www.aisin.com/jp/investors/publicnotice/)
- **Panasonic**　[首页或主入口](https://news.panasonic.com/jp/) · [IR関連リリース](https://holdings.panasonic/jp/corporate/investors/relevant.html) · [IR資料室](https://holdings.panasonic/jp/corporate/investors/library.html) · [技術・研究開発](https://news.panasonic.com/jp/articles/search/category/tech-rd/recent) · [企業・経営](https://news.panasonic.com/jp/articles/search/category/company/recent)
- **Niterra**　[首页或主入口](https://www.niterragroup.com/) · [ニュース](https://www.niterragroup.com/news/) · [IRニュース](https://www.niterragroup.com/ir/news/) · [Integrated Report 統合 報告書 統合報告書](https://www.niterragroup.com/ir/library/integration_report.html) · [電子公告](https://www.niterragroup.com/ir/public_notice/)
- **森村SOFC**　[股东TOTO新闻（非独立官网）](https://jp.toto.com/company/press/)
- **东芝**　[首页或主入口](https://www.global.toshiba/jp/news/corporate.html) · [トピックス・お知らせ一覧 トピックス・お知らせ一覧](https://www.global.toshiba/jp/news/corporate/other-announcements.html) · [研究開発・技術](https://www.global.toshiba/jp/technology/corporate.html)
- **DENSO**　[首页或主入口](https://www.denso.com/jp/ja/) · [jp/ja/newsroom/news/](https://www.denso.com/jp/ja/newsroom/news/) · [global/en/investors/](https://www.denso.com/global/en/investors/) · [global/en/investors/ir-news/](https://www.denso.com/global/en/investors/ir-news/)
- **大阪燃气**　[首页或主入口](https://www.osakagas.co.jp) · [company/press/](https://www.osakagas.co.jp/company/press/) · [en/whatsnew/list.html](https://www.osakagas.co.jp/en/whatsnew/list.html)
- **Thermax**　[首页或主入口](https://www.thermaxglobal.com) · [press-releases](https://www.thermaxglobal.com/press-releases) · [in-the-news](https://www.thermaxglobal.com/in-the-news) · [investors/stock-exchange-intimatio](https://www.thermaxglobal.com/investors/stock-exchange-intimations)
- **h2e Power**　[首页或主入口](https://www.h2epower.net)
- **三浦工業 Miura**　[燃料电池产品](https://www.miuraz.co.jp/product/thermoelectric/sofc.html) · [新闻稿](https://www.miuraz.co.jp/news/newsrelease/index.php)
