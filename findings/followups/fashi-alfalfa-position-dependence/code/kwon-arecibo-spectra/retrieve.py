"""Retrieve the checksummed archived radio measurements in a fresh working copy."""
from pathlib import Path
import hashlib,requests,pandas as pd
from concurrent.futures import ThreadPoolExecutor
import gzip

def get(r):
 file=Path(r.path)
 if not file.exists():
  req=requests.get(r.url,timeout=120)
  req.raise_for_status()
  content=req.content
  if r.path.startswith('spectra/') and content[:2]==b'\x1f\x8b':content=gzip.decompress(content)
  file.parent.mkdir(parents=True,exist_ok=True)
  file.write_bytes(content)
 digest=hashlib.sha256(file.read_bytes()).hexdigest()
 if digest!=r.sha256:raise ValueError('Input changed, inspect '+r.path)
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=3) as ex:list(ex.map(get,pd.read_csv('manifest.csv').itertuples()))
 print("Verified all archive files")
