from unittest import TestCase,main
from run import *
class TestProfiles(TestCase):
    def test_registry(self):
        data=scan.read(ROOT/'sources.json',[])
        self.assertEqual({x['id'] for x in data},set(SITES))
        for s in data:
            with self.subTest(name=s['name']):
                p=SITES[s['id']]
                self.assertTrue(any(re.search(p.sections,path(u),re.I) for u in s['pages']))
                for selector in [p.body,p.date,p.title]:BeautifulSoup('','html.parser').select(selector)
                self.assertFalse(p.match('/'))
                self.assertFalse(p.match('/privacy-policy/'))
    def test_doosan(self):
        fixture='<table><tr><td><a href="/kr/media-center/medi-0101_view/?page=2&amp;id=199">SOFC news</a></td><td>2026-12-31</td></tr></table>'
        row=listing(41,'https://www.doosanfuelcell.com/kr/',fixture)[0][0]
        self.assertEqual(row,('https://www.doosanfuelcell.com/kr/media-center/medi-0101_view/?id=199','SOFC news','2026-12-31'))
        d=extract(41,row[0],'<div class="titleWrap"><h2 class="title">Stack News</h2><span class="date">2026-12-21</span></div><div class="viewContents"><img src="x"></div>')
        self.assertTrue(d['image_only'])
        self.assertEqual(d['published'],'2026-12-21')
    def test_detail_pdf(self):
        d=extract(13,'https://www.bloomenergy.com/news/example','<h1 class="entry-title">Fuel cell project</h1><div class="post-date">January 2, 2026</div><div class="et_pb_post_content">SOFC 300 kW '+'text '*30+'<a href="/a.pdf">Download</a></div>')
        self.assertEqual(d['published'],'2026-01-02')
        self.assertEqual(d['values'],['300 kW'])
        self.assertEqual(d['files'],['https://www.bloomenergy.com/a.pdf'])
    def test_types(self):
        self.assertTrue(SITES[42].match('/kr/ir/board.php?bgu=view&idx=538'))
        self.assertFalse(SITES[42].match('/kr/ir/board.php?page=1'))
        self.assertEqual(date('2026年12月23日'),'2026-12-23')
        self.assertFalse(date('2026-02-31'))
        self.assertEqual(canonical('https://host.org','/story?token=abc'),'')
        self.assertEqual(canonical('https://host.org','javascript:void(0)'),'')
        self.assertTrue(SITES[47].match('/board/common_notice/read/438'))
        self.assertTrue(SITES[62].match('/news/newsrelease/2026/2058.php'))
if __name__=='__main__':main()
