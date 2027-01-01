"""Local HTML spool. Only public metadata and digests leave the ephemeral runner."""
from pathlib import Path
import sys,os,hashlib
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
import scan
def spool(u):
    return Path(os.environ['RUNNER_TEMP'])/'soc-static'/hashlib.sha256(u.encode()).hexdigest()
if __name__=='__main__':
    parse=scan.parse
    def cache(u,raw):
        value=parse(u,raw)
        f=spool(u)
        f.parent.mkdir(parents=True,exist_ok=True)
        f.write_bytes(raw)
        return value
    scan.parse=cache
    scan.main()
