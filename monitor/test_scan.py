from unittest import TestCase, main
from tempfile import TemporaryDirectory
from unittest.mock import patch
from pathlib import Path
import scan

class Tests(TestCase):
    def test_delta(self):
        def sample(extra=''):
            return scan.parse('https://site.com/',('<main>'+80*'a'+extra+'</main>').encode())
        a=sample()
        self.assertEqual(scan.delta(a,None),('baseline',[]))
        self.assertEqual(scan.delta(a,a),('same',[]))
        self.assertEqual(scan.delta(sample('more'),a),('changed',[]))
        b=sample('<a href="/b?utm_campaign=a">SOFC</a><a href="/c">General news</a>')
        signals=scan.delta(b,a)[1]
        self.assertEqual(len(signals),2)
        self.assertTrue(signals[0]['relevant'])
        self.assertEqual(signals[0]['url'],'https://site.com/b')
        self.assertEqual(scan.delta(sample('<a href="/b">SOEC</a>'),b)[1][0]['kind'],'retitled')
    def test_error(self):
        for html in ['<title>Access denied</title>','<iframe></iframe>','']:
            with self.assertRaises(ValueError):scan.parse('https://site.com/',html)
        self.assertFalse(scan.clean('https://site.com','/a?token=private'))
    def test_history(self):
        with TemporaryDirectory() as folder,patch.object(scan,'ROOT',Path(folder)):
            url='https://example.org/'
            scan.write(scan.ROOT/'sources.json',[dict(id=i,name=str(i),pages={url:'news'} if i==1 else {}) for i in range(1,62)])
            def run(v):
                with patch.object(scan,'scan_host',return_value={url:v}):scan.main()
            value=dict(links={},sha='0',title='a',iframe=False)
            run(value)
            run('HTTP_503')
            self.assertEqual(scan.read(scan.ROOT/'state/01.json',{})[url]['sha'],'0')
            run(dict(value,sha='1'))
            run(dict(value,sha='1'))
            self.assertEqual(len(scan.read(next((scan.ROOT/'runs').rglob('01.json')),{} )['signals']),1)

if __name__=='__main__':main()
