
import requests,io,os,re,time,sys,pandas as pd
from concurrent.futures import ThreadPoolExecutor
C='ra,dec,mag_j,mag_ks,mag3_6,mag4_5,mag5_8,mag8_0'; SH='ra,dec,mag_j,mag_ks,mag3_6,mag4_5'
Q=[]
def add(t,cols,a,b,s,w='l'):
    x=a
    while x<b: Q.append((f'{t}_{x}',f'select {cols} from {t} where {w}>={x} and {w}<{x+s} and mag4_5<11.5 and mag4_5>6 and mag3_6>6')); x+=s
add('glimpse_s07',C,10,66,5); add('glimpse_s07',C,295,350,5); add('glimpse2_v2cat',C,0,10,2); add('glimpse2_v2cat',C,350,360,2)
add('velcarc',C,255,296,8); add('glimpsecygxc',C,75,84,4); add('glimpsesmogc',C,101,111,10)
add('glimpse3d_v1cat_tbl',C,0,32,4); add('glimpse3d_v1cat_tbl',C,328,360,4)
def tap(q,t=290):
    er=''
    for k in range(5):
        try:
            x=requests.get('https://irsa.ipac.caltech.edu/TAP/sync',params=dict(QUERY=q,FORMAT='csv'),timeout=t).text
            if x.startswith('ra,'): return pd.read_csv(io.StringIO(x))
            er=re.sub(r'<[^>]+>',' ',x)[:300]
        except Exception as e: er=repr(e)[:200]
        time.sleep(5)
    raise RuntimeError(er)
def f(a):
    n,q=a; p=f'.cache/gl/{n}.pkl'
    if os.path.exists(p): return
    t=time.time()
    try: d=tap(q); d.astype('f8').to_pickle(p); print(n,len(d),round(time.time()-t),flush=True)
    except Exception as e: print(n,'ERR',e,flush=True)
os.makedirs('.cache/gl',exist_ok=True)
with ThreadPoolExecutor(7) as ex: list(ex.map(f,Q))
print('DONE',flush=True)
