from unittest import main,TestCase
import pymupdf
import collect as c
import shutil
class Tests(TestCase):
    def test_feed(self):
        a=c.feed('https://example.org/',b'<rss><channel><item><title>SOFC</title><link>/a?utm_source=abc</link><pubDate>Thu</pubDate></item></channel></rss>')
        b=c.feed('https://example.org/',b'<feed xmlns="http://www.w3.org/2005/Atom"><entry><title>SOEC</title><link href="/b"/></entry></feed>')
        self.assertEqual(a['links']['https://example.org/a']['date'],'Thu')
        self.assertEqual(c.compare(None,a)['status'],'baseline')
        self.assertEqual(c.compare(a,a)['items'],[])
        self.assertEqual(c.compare(a,b)['items'][0]['url'],'https://example.org/b')
        self.assertEqual(c.compare(b,'HTTP_403')['status'],'failed')
        with self.assertRaises(ValueError):c.feed('https://example.org',b'<html/>')
    def test_doc(self):
        def doc(v):
            with pymupdf.open() as d:
                d.new_page().insert_text((40,80),'Fuel cell test fixture SOFC - rated output '+v)
                return c.pdf(d.tobytes())
        x,y=doc('300 kW'),doc('400 kW')
        self.assertEqual(c.compare(x,y)['changed_pages'],[1])
        self.assertEqual(x['keyword_pages'],[1])
    def test_ocr(self):
        if not shutil.which('tesseract'):self.skipTest('Tesseract missing')
        with pymupdf.open() as d:
            p=d.new_page()
            p.insert_text((24,80),'SOLID OXIDE FUEL CELL SYSTEM',fontsize=21)
            image=p.get_pixmap().tobytes('png')
        with pymupdf.open() as d:
            p=d.new_page()
            p.insert_image(p.rect,stream=image)
            v=c.pdf(d.tobytes())
            self.assertEqual(v['ocr'],[1])
            self.assertEqual(v['keyword_pages'],[1])
if __name__=='__main__': main()
