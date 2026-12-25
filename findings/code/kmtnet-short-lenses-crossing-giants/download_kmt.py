"""Download KMTNet pySIS light curves for the events named in a CSV (column name) into lc/<event>/."""
import io, os, sys, tarfile, time, requests, pandas as pd
from concurrent.futures import ThreadPoolExecutor
def f(n):
    d = "lc/"+n; y, m = n.split("-")[1], n.split("-")[3]
    if os.path.isdir(d) and os.listdir(d): return "have"
    for a in range(3):
        try:
            r = requests.get(f"https://kmtnet.kasi.re.kr/ulens/event/{y}/data/KB{y[2:]}{m}/pysis/pysis.tar.gz", timeout=90)
            if r.status_code == 404: return "404"
            r.raise_for_status(); os.makedirs(d, exist_ok=True)
            with tarfile.open(fileobj=io.BytesIO(r.content)) as t:
                for q in t.getmembers():
                    if q.isfile() and q.name.endswith(".pysis"): open(d+"/"+os.path.basename(q.name), "wb").write(t.extractfile(q).read())
            return "ok"
        except Exception as e: err = type(e).__name__; time.sleep(1)
    return err
if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex: print(pd.Series(list(ex.map(f, pd.read_csv(sys.argv[1]).name))).value_counts())
