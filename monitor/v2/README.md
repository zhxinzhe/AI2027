# SOFC 官网增强巡检

与原有 242 个静态入口分开统计。订阅与公开页面不使用付费数据接口。所有外部内容只用于发现候选信息。

- [固定配置](config.json) 以 sources.json 的企业编号为准。移除主体后不会再为该编号发请求。
- [工作流](../../.github/workflows/sofc.yml) 先运行原扫描，增强步骤失败时仍尝试保存静态结果。
- [每日记录](../runs/) 在 YYYY-MM/YYYY-MM-DD/enhanced.json。results 是逐项状态，signals 保留当天多次运行累积的变化。state/enhanced.json 保存上次成功读取的摘要和订阅条目。失败不覆盖基线。

## 范围

RSS 和 Atom 读取标题、来源日期、链接，最多 100 条。首轮只建基线，同一链接在后续巡检中更改标题或日期也会被标记。订阅栏目不一定覆盖投资者公告和产品更新。

Playwright 试点台达、斗山燃料电池、HD Hydrogen、三千里 ES。仅允许原域名的公开 HTTPS GET 请求，不使用登录态，不提交表单，不绕过访问限制。跨域框架和需要额外接口的页面可能不完整。渲染成功仅代表得到可解析链接。

PDF 固定检查 Bloom Energy、WATT Fuel Cell、Ceres 的三份文件；另从当天静态变化记录中筛选与技术词相关的同站点 PDF，每个主体最多补一个，增强任务总计最多 25 个目标。单份文件上限 16 MB，解析前 40 页，其中低文本页面最多尝试 OCR 3 页。识别语种视运行环境而定。文件指纹和正文页指纹分别记录，不将版本更改直接认定为技术突破。OCR 结果、网页原文和 PDF 文件不入库。

## 本地复查

在仓库根目录按工作流安装 Python 依赖和浏览器、Tesseract。运行以下命令可测试并从已归档增强记录生成 SQLite 索引。数据库在运行器内临时重建，长期保留 JSON，避免向公开仓库反复提交二进制数据库。

    python monitor/v2/test_collect.py
    python monitor/v2/collect.py --sqlite history.db

history 表的主键为 day、company、kind、url。status 为 baseline、same、changed 或 failed。detail 为对应结果的 JSON。该索引不追溯增强版启用前的日报。
