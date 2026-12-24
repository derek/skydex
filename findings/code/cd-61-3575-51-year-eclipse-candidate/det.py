import pandas as pd,numpy as np
BAD=sum(1<<k for k in (6,7,9,10,11,12,13,15,23,24,25,27))
def clean(d,minser=15):
    d=d[d.magcal_magdep.notna()].copy()
    af=d.aflags.fillna(0).astype('int64')
    d=d[((af&BAD)==0)&(d.magcal_magdep<d.limiting_mag_local-0.2)&(d.magcal_local_rms<0.6)]
    d=d[d.time_accuracy_days.fillna(0)<5]
    d['yr']=2000+(d.date_jd-2451545)/365.25
    n=d.series.value_counts(); d=d[d.series.map(n)>=minser]
    if len(d)<100: return None
    # per-series offset vs running (5-yr) median of all, two passes
    m=d.magcal_magdep.astype(float).values.copy(); y=d.yr.values
    for _ in range(3):
        k=np.floor(y/5).astype(int); base=pd.Series(m).groupby(k).transform('median').values
        off=pd.Series(m-base).groupby(d.series.values).transform('median').values
        m=m-off
    d['m']=m
    # night-level medians
    g=d.assign(nt=np.floor(d.date_jd-0.0)).groupby('nt').agg(yr=('yr','mean'),jd=('date_jd','mean'),m=('m','median'),n=('m','size'),ser=('series','first')).reset_index()
    return d,g
def win(g,W=150,step=25,base_yr=8,excl=1.5,nmin=5):
    t=g.jd.values;m=g.m.values;o=np.argsort(t);t=t[o];m=m[o]
    c=np.arange(t[0],t[-1],step);a=np.searchsorted(t,c-W/2);b=np.searchsorted(t,c+W/2)
    out=[]
    for C,i,j in zip(c,a,b):
        if j-i<nmin: continue
        i0,i1=np.searchsorted(t,[C-base_yr*365,C-excl*365]);j0,j1=np.searchsorted(t,[C+excl*365,C+base_yr*365])
        if i1-i0<8 or j1-j0<8: continue
        x1=np.median(m[i0:i1]);x2=np.median(m[j0:j1]);B=np.concatenate([m[i0:i1],m[j0:j1]])
        w=m[i:j]
        out.append((C,j-i,np.median(w),x1,x2,np.median(B),np.percentile(w,25),np.percentile(w,75),1.4826*np.median(abs(B-np.median(B)))))
    return pd.DataFrame(out,columns='jd n med pre post base q25 q75 s'.split())
def events(w,sign=1,dmin=0.5,z=4,recov=True):
    if len(w)<10: return [],np.nan
    D=sign*(w.med-w.base); S=max(1.4826*np.median(abs(D-np.median(D))),0.05)
    edge=sign*(w.med-(w[['pre','post']].max(axis=1) if sign>0 else w[['pre','post']].min(axis=1)))
    q=(w.q25-w.base) if sign>0 else (w.base-w.q75)
    ok=(D>=dmin)&(D>=z*S)&(q>=0.5*dmin)&(edge>=0.8*dmin)
    ev=[];cur=None
    for i in np.where(ok)[0]:
        if cur is not None and w.jd[i]-w.jd[cur[-1]]<400: cur.append(i)
        else: cur=[i];ev.append(cur)
    r=[]
    for e in ev:
        k=e[int(np.argmax(D.iloc[e]))]
        r.append(dict(jd=w.jd[k],yr=2000+(w.jd[k]-2451545)/365.25,depth=D[k],n=int(w.n[k]),z=D[k]/S,S=S,span=w.jd[e[-1]]-w.jd[e[0]],s=w.s[k]))
    return r,S
