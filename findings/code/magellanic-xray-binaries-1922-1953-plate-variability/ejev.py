
import numpy as np,pandas as pd
from ejdet import win,events
def nights(d):
    d=d.assign(nt=np.floor(d.jd));g=d.groupby('nt').agg(jd=('jd','mean'),m=('f','median'),n=('f','size')).reset_index();g['yr']=2000+(g.jd-2451545)/365.25;return g
def star(a,wk={},**kw):
    i,d=a;g=nights(d)
    if len(g)<100:return None,[]
    w=win(g,**wk);E=[]
    if len(w)<10:return None,[]
    for sg in(1,-1):
        e,S=events(w,sg,**kw)
        for q in e:
            u=d[abs(d.jd-q['jd'])<wk.get('W',150)*.6];b=d[(abs(d.jd-q['jd'])>wk.get('excl',1.5)*365)&(abs(d.jd-q['jd'])<wk.get('base_yr',8)*365)].groupby('ser',observed=True).f.median()
            v=u.groupby('ser',observed=True).f.median()-b;q['nser']=int((sg*v>0.5*q['depth']).sum());q['nall']=int(v.notna().sum());q['npl']=len(u);E.append(dict(i=i,sg=sg,**q))
    bn=g.groupby(np.floor(g.yr/3)).m.agg(['median','size']);bn=bn[bn['size']>=8]['median'];k=len(bn)>5
    return dict(i=i,mag=g.m.median(),plates=len(d),nights=len(g),sd=1.4826*np.median(abs(g.m-g.m.median())),S=S,yrs=len(w)*25/365.25,slow=bn.max()-bn.min() if k else np.nan,y_br=bn.idxmin()*3 if k else np.nan,y_fa=bn.idxmax()*3 if k else np.nan),E
