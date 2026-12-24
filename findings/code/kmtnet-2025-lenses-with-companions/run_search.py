
import os,sys; os.environ["OPENBLAS_NUM_THREADS"]="1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bumps, pandas as pd
from multiprocessing import Pool
if __name__=="__main__":
    y=sys.argv[1]; os.chdir(os.environ.get("LENS_DIR", ".")); e=bumps.events(y); f=f"search_{y}.csv"
    done=pd.read_csv(f) if os.path.exists(f) else pd.DataFrame(columns=["name"])
    x=e[e.name.map(lambda n: os.path.exists(f"kmt/{n}/ok"))&~e.name.isin(done.name)][["name","t0","te","u0"]].values
    with Pool(3) as p: r=p.map(bumps.one,list(x),chunksize=8)
    d=pd.concat([done,pd.DataFrame(r)]); d.to_csv(f,index=False); print(len(d),len(x))
