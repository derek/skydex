# all SPHEREx bands at one spot, from IRSA's list and the public S3 copy
import conf,scan,sys,io,time,requests,pandas as pd,numpy as np,warnings; warnings.filterwarnings('ignore')
import hunt3 as h3
from concurrent.futures import ThreadPoolExecutor
def planes(ra,de):
    q=f"select obs_publisher_did,t_min,energy_bandpassname as band,access_url from spherex.obscore where contains(point('ICRS',{ra},{de}),poly)=1"
    for k in range(20):
        try:
            d=pd.read_csv(io.StringIO(requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params=dict(QUERY=q,FORMAT='csv'),timeout=60).text)); assert 't_min' in d; return d
        except Exception as e: er=e; time.sleep(1)
    raise er
if __name__=='__main__':
    tag,ra,de=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); t=time.time(); d=planes(ra,de); print(len(d),d.t_min.min(),d.t_min.max(),time.time()-t,flush=True); d.to_pickle(f'sx/pl_{tag}.pkl')
    with ThreadPoolExecutor(24) as ex: R=list(ex.map(conf.look,[(u,ra,de) for u in d.access_url]))
    o=[dict(r,t=t_,band=b) for r,t_,b in zip(R,d.t_min,d.band) if r and 'err' not in r]; pd.to_pickle(o,f'sx/lk_{tag}.pkl'); print(len(o),time.time()-t)
    o=pd.DataFrame([{k:v for k,v in x.items() if k!='img'} for x in o]); o['v']=(o.t/30).round(); print(o.groupby(['band','v']).agg(t=('t','median'),n=('f','size'),f=('f','median'),lo=('f','min'),hi=('f','max'),ra=('cra','median'),de=('cde','median')).round(4).to_string())
