import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ.setdefault(k,'1')
import warnings,time;warnings.filterwarnings('ignore')

import sys,os,glob
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *;import fitlib
from concurrent.futures import ProcessPoolExecutor
def fitone(x):
    try:
        D=fitlib.bands(x);w=max((x['tb']-x['ta'])/3,3);ts=.5*(x['ta']+x['tb']);p,c,co,r,_=fitlib.fitlens(D,ts,[w,w*3]);pu,cu,_,_,_=fitlib.fitlens(D,ts,[w,w*2.5],blend=False);pb,cb,cbn=fitlib.fitbump(D,ts,[w]);N=len(r)
        c0=sum((fitlib.rob((f-np.average(f,weights=1/s**2))/s)**2).sum() for _,f,s in D)
        te=np.exp(p[1]);tt=np.concatenate([d[0] for d in D]);M=fitlib.A(tt,*p);inn=M>1.05
        x_=(tt-p[0])/te;q=[int(((x_>a)&(x_<b)).sum()) for a,b in ((-2,-.7),(-.7,0),(0,.7),(.7,2))]
        ci=(fitlib.rob(r[inn])**2).sum()/max(inn.sum(),1);co_=(fitlib.rob(r[~inn])**2).sum()/max((~inn).sum(),1)
        return dict(F=x['F'],TL=x['TL'],s=x['s'],plant=x['plant'],te_in=x['te'],u0_in=x['u0'],t0_in=x['t0'],rb=x['rb'],bb=x['bb'],S1=x['S1'],S2=x['S2'],t0=p[0],te=te,u0=abs(p[2]),fsr=co[0][1],fsb=co[1][1],chi=c,chi_u=cu,te_u=np.exp(pu[1]),u0_u=abs(pu[2]),t0_u=pu[0],bump=cb,flat=c0,N=N,ci=ci,co=co_,nin=int(inn.sum()),q0=q[0],q1=q[1],q2=q[2],q3=q[3],rise=np.exp(pb[1]),fall=np.exp(pb[2]),scr=x['scr'],scb=x['scb'],hr=cbn[0][1],hb=cbn[1][1],t_first=x['T'][0],t_last=x['T'][-1])
    except Exception as e:return dict(F=x['F'],TL=x['TL'],s=x['s'],plant=x['plant'],err=repr(e)[:80])

def fittile(f):
    o=f[:-4]+'.fit.csv'
    if os.path.exists(o):return 0
    r=[fitone(x) for x in readbin(f) if not x['plant'] or x['s']%6==0]
    pd.DataFrame(r).to_csv(o+'.tmp',index=False);os.rename(o+'.tmp',o);return len(r)
if __name__=='__main__':
    idle=0
    with ProcessPoolExecutor(int(sys.argv[1])) as p:
        while idle<60:
            fs=[f for f in glob.glob(C+'/out/F*.bin') if os.path.exists(f[:-4]+'.ok') and not os.path.exists(f[:-4]+'.fit.csv')]
            if not fs:idle+=1;time.sleep(5);continue
            idle=0;list(p.map(fittile,fs[:24]))
