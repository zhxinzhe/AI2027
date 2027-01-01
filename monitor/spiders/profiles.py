"""Publisher-specific link schemas, detail roots, date nodes and monitor scope.
Numbers refer to stable publisher ids. Section selectors are matched against URLs,
not the order of a company's pages. Empty lists never prove absence of news.
"""
from dataclasses import dataclass
import re

@dataclass(frozen=True)
class Profile:
    sections: str
    article: str
    body: str
    date: str = 'time'
    title: str = 'h1'
    mode: str = 'news'
    extra: tuple = ()
    def match(self, path):
        return bool(re.search(self.article,path,re.I))

P=Profile
# Sections and article regexes apply to path plus query after host validation.
SITES={
 2:P(r'news(_en)?\.html',r'/newsDetail(?:_en)?\.html\?.*\bid=\d+', '.newsDetail,.news-content','.newsTime,.news-date','.newsTitle,h1'),
 3:P(r'info\.php',r'/display\.php\?.*\bid=\d+', '.article .bd,.article','.article .info,.article .time','.article h1'),
 4:P(r'SOFC_System|SOC_Stack|SOC_Cell|hydrogen_production',r'^/zh-cn/(SOFC_System|SOC_Stack|SOC_Cell|hydrogen_production)/?$', '.product-detail,.product,main,body',mode='product'),
 5:P(r'^/$|/fzlc',r'/newsinfo/\d+\.html','.wqd-article,.article-content,.w-article','.w-article-date,time','.article-title,h1'),
 6:P(r'^/$',r'/(?:news|article|detail|info|content)[^ ]*(?:\d{2,}|\.html)', '.article-content,.news_detail,.TRS_Editor','.publish_time,.time','h1,.news_title','related'),
 7:P(r'/news1/',r'^/news/\d+\.html','.news-detail,.news-main','.news-time,.news-item-time','.news-title,h1','related'),
 8:P(r'gongsixinwen\.html',r'/gongsixinwen/\d+\.html','.page-content-card .card-body','.page-content-timeline i','.page-content-title'),
 9:P(r'^/$|/xwzx',r'/newsinfo/\d+\.html','.w-article,.article-content,.wqd-article','.article-date,time','h1,.article-title'),
 10:P(r'^/$',r'/(?:news|company_news|technical_article|product)_\d+\.html','.pro_detail,.content,.main,body','.date,.time','h1,.product_name','catalog',('https://huatsing.cnpowder.com.cn/company_news.html',)),
 11:P('/en-US/press',r'/en-US/press/\d+', '.eip-article','time,.press-date','h1.whitespace-pre-line,h1'),
 12:P(r'gongsixinwen|xinwenzixun',r'^/news_detail/[^/]+', '[class*=e_richText]','[class*=e_time],time','h1,.s_title'),
 13:P(r'^/newsroom/',r'^/news/[^/?]{8,}', '#news-main-column .entry-content,.et_pb_post_content,.et_pb_text_inner','.post-date','h1.entry-title'),
 14:P(r'^/$|/press-releases/default|/Investors/default',r'/(?:press-releases/press-release-details/20\d\d/|blog/)[^/?]+','.prDetails .ModuleBody,.ModuleBody','.ModuleDate,.date','.ModuleTitle,h1'),
 15:P(r'/projects',r'^/post/[^/?]+','.text-rich-text.w-richtext','.blog-post_date,time','h1,h2'),
 16:P('/newsroom/',r'^/newsroom/(?!page/)[^/?]{9,}', '.elementor-widget-theme-post-content,.elementor-widget-text-editor','.elementor-post-info__item--type-date,time','h1.elementor-heading-title'),
 17:P('/press/',r'^/news/[^/?]+','.et_pb_post_content,.entry-content','.published,.post-meta','h1.entry-title'),
 18:P('/company/newsroom',r'^/company/(?:news|press-releases)/[^/?]+','.field--name-body,.bh-article__body','.bh-date,time','h1,.bh-title'),
 19:P(r'^/$|/news/stories/',r'/news/stories/view/\d+','.view-individual-article-text','.content-li-date-light','.view-individual-article-text h1,.view-individual-article-text h2'),
 20:P('/news/|/press',r'/(?:news/announcement/|investor-news/news-details/20\d\d/)[^/?]+','.rc24,.news-content,.ModuleBody','.rc24date,time','h1,.ModuleTitle'),
 21:P(r'^/$|/news/',r'^/(?:[a-z0-9]+-){3,}[a-z0-9-]+/?$', '.elementor-widget-theme-post-content,.elementor-widget-text-editor','.elementor-post-date,time','h1,.elementor-heading-title'),
 22:P(r'/news-events/press-releases',r'/news-events/press-releases/detail/\d+/', '.xn-content,.press-release-content','time.date','h1.article-heading'),
 23:P('/newsroom/$|/investors/results|/products-and-applications/products',r'^/newsroom/news-and-insights/[^/?]{7,}|^/media/[^/]+/[^?]*(?:sofc|soec|endura|results).*\.pdf','.article .blocks,.richText','.article time,.article__date,.article p:first-child','.article h1.heading',extra=('https://ceres.tech/newsroom/news-and-insights/',)),
 24:P('/news$|/financial-releases',r'^/(?:news|investors/financial-releases)/[^/?]{7,}', '.text-area-1,.blog-post__body','span.date,time','h1.heading'),
 25:P(r'^/news$',r'^/news/(?!category/|tag/)[^/?]{6,}/?$', '.editor.text-xl,.editor','time,.post-date','h1'),
 26:P('/en/newsroom/$|sunfire-hylink-soec',r'^/en/(news|cases)/[^/?]+', '.prose,.wysiwyg,main,.page-content','time,.text-date','h1.text-primaryDark,h1'),
 27:P('^/news/',r'^/[^/?]{18,}/?$', '.article_text.page_content,.article_text','time.article_date','h1.article_title'),
 28:P('/news/|overview/presse',r'/pressportal/de/en/(?:[^/?]+-\d{4,}\.html|news\?id=\d+)|/media/.*pi\d+_en\.pdf','.press-release,.article-body','.releaseDate,time','h1,.headline'),
 29:P('/newsroom/news-press-releases',r'/newsroom/(?:news-press-releases|blog)/[^/?]+','.textblock,.richtext','time,.date','h1.h1big'),
 30:P('news-events|press-archive',r'^/en/[^/?]{23,}/?$','.simpleText .text,.news-content','.date,time','h1.text'),
 31:P('newsinsights',r'^/[a-z0-9-]{22,}/?$','.elementor-widget-theme-post-content,.elementor-widget-text-editor','.elementor-post-info__item--type-date,time','h1.elementor-heading-title'),
 32:P('^/news/',r'^/[a-z0-9-]{17,}/?$','.entry-content','time.entry-date','h1.entry-title'),
 33:P('news-press|publications',r'^/[a-z0-9-]{20,}/?$','.post-content,article,.single-post main','.post-date,time','h1,.post-title'),
 34:P('/media|newgensofc',r'^/app/uploads/.*\.pdf|^/newgensofc/?$', '.entry-content,main,body',mode='archive'),
 35:P('/news|/products/',r'/images/.*\.pdf|^/news/.{4,}', '.com-content-article__body,.item-page','time,.published','h1,.page-header','catalog'),
 36:P('/press/press-releases|^/en$',r'^/en/press/press-release/[^/?]+','.field--name-body,.text','.publisher-date,time','main h1,h1'),
 37:P('/media-centre/news',r'/media-centre/news/20\d\d/[^/?]+', '.rich-text,.rte,main','time,.news-date','h1',extra=('https://www.centrica.com/media-centre/news/company-news/',)),
 38:P('newsroom|news-and-filings',r'/news-and-media-releases/20\d\d/[^/?]+', '.textcomponent,.cmp-text,main','.date-published,time','h1',extra=('https://www.shell.com/news-and-insights/newsroom/news-and-media-releases.html',)),
 39:P('^/en/',r'^/en/.*(?:news|stories|press)/[^/?]{6,}', '.ce-bodytext,.news-text,main','time,.news-list-date','h1'),
 40:P('/blog',r'^/post/[^/?]+','.c-paragraph.w-richtext,.w-richtext','time,.blog-date','h1.heading'),
 41:P('medi-0101|inve-0101|inve-0501',r'/kr/(?:media-center/medi-0101|ir/inve-0[15]01)_view/?\?.*\bid=\d+', '.viewContents','.titleWrap .date,.viewWrap .date','.titleWrap .title'),
 42:P('/kr/(notice|ir)/board|/kr/index',r'/kr/(?:(?:ir|notice)/board|example/example_view)\.php\?.*idx=\d+','.bbs-view-content','.bbs-view-top','.bbs-view-top .bbs-tit'),
 43:P('^/$',r'/(?:bbs/board\.php\?.*wr_id=\d+|[^/]*(?:notice|news)[^ ]*(?:view|idx=)\S+)', '#bo_v_con,.view_cont','#bo_v_info,.date','#bo_v_title,h1'),
 44:P('/news-room/list',r'/(?:kr|en)/news-room/view\?.*detailsKey=\d+', '.view-content,.board-view,.view-con,main','.view-date,.date','.view-title,h1'),
 45:P('page[.]do',r'/page\.do\?.*BOARD_ID=\d+', '.board_view,.board-view','.board_date,.date','.board_title,h1','historical'),
 46:P('/board/news',r'^/post/\d+', '.contents-view','.time','.board h1,.board .title'),
 47:P('common_notice/list|finance_notice|generatingCeil',r'/board/(?:inner_news|outer_news|common_notice|finance_notice)/read/\d+|/upload_data/board/brochure/.*\.pdf','.board_cont,.board_view,.board_editor,main','.board_date,.date','.board_tit,h1',extra=('https://www.samchullyes.co.kr/board/inner_news/list','https://www.samchullyes.co.kr/board/outer_news/list')),
 48:P('result-list|annual-report',r'/(?:en/)?(?:pr/news-center/news-(?:view|detail)|invest/pds/result-(?:view|detail))\.do\?|/attach/download/', '.viewCont,.board-view,.view-con','.date,.viewDate','h1,.tit',extra=('https://www.samchully.co.kr/en/pr/news-center/news-list.do',)),
 49:P('^/$',r'/(?:.*(?:board|news|notice).*?(?:wr_id|idx|no|seq|id)=\d+|news/\d+)', '#bo_v_con,.news_view,.board_view','#bo_v_info,.date','#bo_v_title,.subject'),
 50:P('newsroom/list|monthly-ir/list',r'/kr/(?:media/newsroom|investors/ir-dataroom/monthly-ir)/view\?.*(?:Key|Seq|id)=\d+', '.view-con,.view-content,.board-cont','.date,time','h1,.view-tit'),
 51:P('^/news',r'^/(?:regions/[^/]+/)?news/\d{6,}', '.blogArticle--inner,.field--name-body','.field--name-field-date,time','h1.page-title,h1'),
 52:P('/newsroom/',r'/newsroom/(news|topics|information)/20\d\d/\d+\.html', '.entry-body-inner','time','h1.asset-name'),
 53:P('/jp/news',r'^/jp/news/20\d\d/\d+\.html', '.detailBody,.news-detail,.article_body,main','time,.news_date,p.date','h1,.news_ttl'),
 54:P('^/jp/$|/jp/articles',r'^/jp/(?:stories/\d+|press/j\w+[-\w]+)', '.p-detailBody,.p-articleBody,main','.p-detailHeader__date','.p-detailHeader h1,.p-detailHeader__title'),
 55:P('^/news/|/ir/news',r'^/(?:ir/)?news/(?:upload/.+\.pdf|20\d\d/[^/]+)', '.c-article,.c-news-detail,main','.c-news__date,time','h1'),
 56:P('/company/press',r'/company/press/(?:[^/]+/)*20\d\d_\d+_\d+_', '.fr-view','p[class*=date]','h1,h2[class*=h2]','related'),
 57:P('/jp/news',r'/jp/news/.*20\d\d/\d+/news-[^/]+\.html','.tgw-page-main-area,.cmp-text,.newsdetail,main','.news-date,time','h1'),
 58:P('/newsroom/news|/ir-news',r'/jp/ja/newsroom/news/20\d\d/\d{6,}', '.mod-text,.mod-news-detail,main','.mod-news-date,time','h1,.mod-heading'),
 59:P('/company/press|whatsnew',r'/company/press/(?:pr20\d\d/)?\d{5,}[^/]*\.html|/company/press/.*\.pdf', '#contents,.press-detail','.date,time','h1,.tit'),
 60:P('press-releases|intimations',r'/sites/default/files/20\d\d-\d\d/.*\.pdf', '.field--name-body','.date,time','h1','filing'),
 61:P('^/$',r'^/solid-oxide-(?:fuel|electrolyser)-cell/?$','.elementor-widget-text-editor,main,body',mode='product'),
 62:P('/news/newsrelease/',r'/news/newsrelease/20\d\d/\d+\.php', '.fr-view,.p-detailBody,.f-container__content','time,.p-detailHeader__date','.p-detailHeader__title,h1')
}
