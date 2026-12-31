"""same nightly binned points: blended point lens against the best supernova template"""
import json,sys,os,numpy as np,pandas as pd,warnings;warnings.filterwarnings('ignore')
from scipy.optimize import least_squares
W=os.environ['CS_WORKDIR']+'/.cache/'
N=[l.split()[0] for l in open(W+'sn.txt')];o=[]
for n in N:
    f=W+f'sn_{n}.json'
    if not os.path.exists(f):continue
    j=json.load(open(f));d=pd.DataFrame(j['data'],columns=['t','b','f','e'])
    def A(p):
        u=np.sqrt(p[1]**2+((d.t-p[0])/p[2])**2);return (u*u+2)/u/np.sqrt(u*u+4)-1
    def lin(p):
        a=A(p);r=np.zeros(len(d))
        for b in ('mr','mb'):
            w=(d.b==b).values;X=np.c_[a[w],np.ones(w.sum())]/d.e[w].values[:,None];c,*_=np.linalg.lstsq(X[:,:1] ,d.f[w]/d.e[w],rcond=None);r[w]=d.f[w]/d.e[w]-X[:,:1]@c
        return r
    pk=d.t[(d.f/d.e).idxmax()];best=1e9
    for t0 in (pk-4,pk+5):
        for te in (12,40):
            for u in (.1,.7):
                r=least_squares(lin,[t0,u,te],bounds=([pk-60,.001,1],[pk+60,3,400]),x_scale=[5,.3,20]);
                if 2*r.cost<best:best=2*r.cost;P=r.x
    s={k:min(v) if isinstance(v,list) and v else None for k,v in j.items() if k.startswith(('salt','nug'))}
    cc=min([(v[0],k[7:],v[1]) for k,v in s.items() if v and k!='salt2'] or [(np.nan,'',0)]);cal=j['cal']
    o.append(dict(n=n,pts=len(d),flat=j['flat'],lens=best,tE=P[2],t0=P[0],salt=s['salt2'][0] if s['salt2'] else np.nan,cc=cc[0],cct=cc[1],zR=cal[1][0],zV=cal[0][0],ncal=cal[0][3]))
o=pd.DataFrame(o);o['lens_minus_sn']=o.lens-o[['salt','cc']].min(axis=1);print(o.round(1).to_string());o.to_csv(W+'lensvs.csv',index=False)
