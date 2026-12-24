
"""Search every plate history for fades and brightenings, short (150 d) and long (500 d windows), and count how many plate series agree."""
import sys;sys.path.insert(0,'code')
from det import *;import glob,os
from multiprocessing import Pool
MODES=dict(short=dict(W=150,step=25,base_yr=8,excl=1.5,nmin=5),long=dict(W=500,step=60,base_yr=18,excl=3.5,nmin=12))
def series_ok(d,e,mode,sg):
    W=MODES[mode]['W'];B=MODES[mode]['base_yr']*365;X=MODES[mode]['excl']*365;dt=(d.date_jd-e['jd']).abs();out=[]
    for s,q in d.groupby('series'):
        i=q[(dt.loc[q.index]<W/2)].m;b=q[(dt.loc[q.index]>X)&(dt.loc[q.index]<B)].m
        if len(i)>=2 and len(b)>=5: out.append(sg*(i.median()-b.median()))
    return len(out),sum(x>=0.6*e['depth'] for x in out)
def scan(d,g):
    R=[]
    for md,kw in MODES.items():
        w=win(g,**kw)
        for sg in (1,-1):
            ev,S=events(w,sg,z=4 if md=='short' else 3)
            for e in ev:
                a,b=series_ok(d,e,md,sg);R.append(dict(mode=md,sg=sg,ns=a,nok=b,**e))
    return R
def f(p):
    k=os.path.basename(p)[:-4]
    try:x,_,d=pd.read_pickle(p);c=clean(d) if len(d) else None
    except Exception: c=None
    if c is None: return dict(k=k,ok=0),[]
    d,g=c
    s=dict(k=k,ok=1,rc=x['rc'],col=float(x['color']),mag=g.m.median(),nights=len(g),nser=d.series.nunique(),sd=1.4826*np.median(abs(g.m-g.m.median())),yrs=len(win(g))*25/365.25,yrsL=len(win(g,**MODES['long']))*60/365.25,y0=g.yr.min(),y1=g.yr.max())
    return s,[dict(k=k,**e) for e in scan(d,g)]
if __name__=='__main__':
    t=sys.argv[1];P=sorted(glob.glob(f'work/{t}/{sys.argv[2]}*.pkl'))
    with Pool(3) as p:R=p.map(f,P,chunksize=8)
    n=sys.argv[3];pd.DataFrame([r[0] for r in R]).to_csv(f'work/S_{n}.csv',index=False);pd.DataFrame([e for r in R for e in r[1]]).to_csv(f'work/E_{n}.csv',index=False);print('done',len(P))
