
import pandas as pd,numpy as np,glob,os
BAD=sum(1<<k for k in (6,7,9,10,11,12,13,15,23,24,25,27))
def clean(d,minser=15):
    d=d[d.magcal_magdep.notna()&d.limiting_mag_local.notna()]
    af=d.aflags.fillna(0).astype('int64')
    d=d[((af&BAD)==0)&(d.magcal_magdep<d.limiting_mag_local-0.2)&(d.magcal_local_rms<0.6)&(d.time_accuracy_days.fillna(0)<5)].copy()
    d['yr']=2000+(d.date_jd-2451545)/365.25
    d=d[d.series.map(d.series.value_counts())>=minser]
    if len(d)<100:return None
    m=d.magcal_magdep.astype(float).values.copy();k=np.floor(d.yr.values/5).astype(int);s=d.series.values
    for _ in range(3):
        base=pd.Series(m).groupby(k).transform('median').values
        m=m-pd.Series(m-base).groupby(s).transform('median').values
    d['m']=m
    g=d.assign(nt=np.floor(d.date_jd)).groupby('nt').agg(yr=('yr','mean'),jd=('date_jd','mean'),m=('m','median'),n=('m','size'),ser=('series','first')).reset_index()
    return d,g
def win(g,W=150,step=25,base_yr=8,excl=1.5,nmin=5):
    t=g.jd.values;m=g.m.values;c=np.arange(t[0],t[-1],step);a=np.searchsorted(t,c-W/2);b=np.searchsorted(t,c+W/2);out=[]
    for C,i,j in zip(c,a,b):
        if j-i<nmin:continue
        i0,i1=np.searchsorted(t,[C-base_yr*365,C-excl*365]);j0,j1=np.searchsorted(t,[C+excl*365,C+base_yr*365])
        if i1-i0<8 or j1-j0<8:continue
        B=np.concatenate([m[i0:i1],m[j0:j1]]);w=m[i:j]
        out.append((C,j-i,np.median(w),np.median(m[i0:i1]),np.median(m[j0:j1]),np.median(B),np.percentile(w,25),np.percentile(w,75),1.4826*np.median(abs(B-np.median(B)))))
    return pd.DataFrame(out,columns='jd n med pre post base q25 q75 s'.split())
def events(w,sign=1,dmin=0.4,z=5):
    if len(w)<10:return [],np.nan
    D=(sign*(w.med-w.base)).values;S=max(1.4826*np.median(abs(D-np.median(D))),0.03)
    edge=(sign*(w.med-(w[['pre','post']].max(axis=1) if sign>0 else w[['pre','post']].min(axis=1)))).values
    q=((w.q25-w.base) if sign>0 else (w.base-w.q75)).values
    ok=(D>=dmin)&(D>=z*S)&(q>=0.5*dmin)&(edge>=0.7*dmin);ev=[];cur=None;J=w.jd.values
    for i in np.where(ok)[0]:
        if cur is not None and J[i]-J[cur[-1]]<400:cur.append(i)
        else:cur=[i];ev.append(cur)
    r=[]
    for e in ev:
        k=e[int(np.argmax(D[e]))];r.append(dict(jd=J[k],yr=2000+(J[k]-2451545)/365.25,depth=D[k],n=int(w.n[k]),z=D[k]/S,S=S,span=J[e[-1]]-J[e[0]]+25,s=w.s[k]))
    return r,S
def full(p):
    i=int(os.path.basename(p)[:-4])
    try:x,c0,d=pd.read_pickle(p);c=clean(d)
    except Exception as e:return i,None,[]
    if c is None:return i,None,[]
    d,g=c;w=win(g);E=[]
    for sg in(1,-1):
        e,S=events(w,sg)
        for q in e:
            u=d[abs(d.date_jd-q['jd'])<120];b=d[(abs(d.date_jd-q['jd'])>500)&(abs(d.date_jd-q['jd'])<2920)].groupby('series').m.median()
            v=u.groupby('series').m.median()-b;q['nser']=int((sg*v>0.5*q['depth']).sum());q['nserall']=int(v.notna().sum());E.append(dict(i=i,sg=sg,**q))
    # slow change: 3-yr bins
    bn=g.groupby(np.floor(g.yr/3)).m.agg(['median','size']);bn=bn[bn['size']>=10]['median']
    sm=1.4826*np.median(abs(g.m-g.m.median()))
    return i,dict(i=i,rc=x['rc'],std=float(x['stdmag']),sep=x['sep'],mag=g.m.median(),plates=len(d),nights=len(g),sd=sm,S=events(w)[1],yrs=len(w)*25/365.25,slow=(bn.max()-bn.min()) if len(bn)>5 else np.nan,slowyr_b=bn.idxmin()*3 if len(bn)>5 else np.nan,slowyr_f=bn.idxmax()*3 if len(bn)>5 else np.nan),E
