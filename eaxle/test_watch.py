from unittest.mock import patch
import tempfile
from pathlib import Path
import watch as w
rows=w.sources()
assert len(rows)==86
assert len([r for r in rows if r[1]=='核心车桥'])==13
assert any(r[0]=='零一汽车' and r[1]=='核心车桥' for r in rows)
assert w.extract('Matrix矩石四合一电驱桥')['topic']
assert not w.extract('惊蛰雷震子S上市')['topic']
for phrase in ('集成式电驱桥','electric beam axle','eAxle','e-Achse','電動アクスル','전기구동차축','轮边电驱桥'):
    assert w.extract(phrase)['topic'],phrase
for phrase in ('中央电机 600 kW','传统车桥','新能源汽车','electric motor 200 kW','inverter'):
    assert not w.extract(phrase)['topic']
assert w.extract('e-axle 320 kW 4500 N·m 440 kWh')['values']==['320 kW','4500 N·m']
assert 'regen' in w.extract('trailer e-axle refrigeration')['review_tags']
with tempfile.TemporaryDirectory() as d:
    w.HERE=Path(d);w.BASE=w.HERE/'runs'
    def page(self,u):
        return ('<html><body><main>'+'eAxle 100 kW '*10+'</main>'+''.join('<a href="/news/2026/test'+str(i)+'">test</a>' for i in range(15))+'</body></html>').encode()
    with patch.object(w.Client,'get',page),patch.object(w.v4,'render',return_value={}):
        for row in rows:
            r=w.one(row)
            assert r['parsed']==(12 if row[1]=='核心车桥' else 8 if row[1] in w.FOCUS else 3),row
            assert r['parsed']==r['topic_pages']
print('86 profiles and topic checks passed')
