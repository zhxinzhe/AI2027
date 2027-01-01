import sys,tempfile,json,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'spiders'))
from run import v4,scan,reason

class Checks(unittest.TestCase):
    def test_values(self):
        self.assertIsNone(v4.delta({'values':['1','2']},{'values':['2','1']}))
        self.assertEqual(v4.delta({'values':['60%']},{'values':['62%']})['before'],['60%'])
    def test_reports(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            base=root/'run'
            rows=[dict(id=k,name=k) for k in ('02','03')]
            for day in ['01','01','02','03']:
                for r in rows:
                    scan.write(base/'spiders'/(r['id']+'.json'),dict(items=[] if day!='03' else [dict(check='parsed',event='known',url='https://example.org/a')]))
                v4.report(root,base,'2027-01-'+day,rows,[])
                report=scan.read(base/'v4.json',{})
                self.assertEqual(report['health'][0]['streak'],int(day)%3)
            self.assertEqual(len(report['duplicate_groups']),1)
    def test_sec(self):
        class Fake:
            def __init__(self,hosts):self.s=type('S',(),{'headers':{}})()
            def get(self,url):
                return json.dumps(dict(cik=int(url[-15:-5]),filings=dict(recent=dict(filingDate=['2026-12-31','2025-03-04'],accessionNumber=['0000000000-26-000123']*2,form=['8-K']*2,primaryDocument=['a.htm']*2))))
        self.assertEqual([len(r['items']) for r in v4.filings(Fake,reason,'2027-01-01')],[1,1])
if __name__=='__main__':unittest.main()
