# keep the spots that are clearly brighter than NEOWISE year 11 and AllWISE predict
import erupt,glob,regions,pandas as pd,numpy as np,time
from scipy.spatial import cKDTree
from astropy.coordinates import SkyCoord
F1,F2=309.54e3,171.79e3
def flux(w1,w2,lam):
    w1=np.asarray(w1,float); w2=np.asarray(w2,float); w1=np.where(np.isfinite(w1),w1,w2+1); f1=F1*10**(-.4*w1); f2=F2*10**(-.4*w2); a=np.clip(np.log(f2/f1)/np.log(4.6/3.35),-3,6); return f2*(np.asarray(lam)/4.6)**a
hp=erupt.hp
def run(minm=3.5,minup=0.9):
    fs=glob.glob('sc/a*.pkl'); o=pd.concat([pd.read_pickle(f) for f in fs],ignore_index=True); n0=len(o); o=o[o.inbase&(o.core<.6)&(o.core>.16)&((o.flag&7)==0)]
    P=np.array(list(regions.pats())); 
    for k in range(8):
        a=k*np.pi/4; q=hp.ang2pix(32,o.ra+90/3600*np.cos(a)/np.cos(np.radians(o.dec)),o.dec+90/3600*np.sin(a),nest=True,lonlat=True); o=o[np.isin(q,P)]
    o=o[o.meas>minm].sort_values('meas',ascending=False).reset_index(drop=True); X=erupt.sky(o); T=cKDTree(X); used=np.zeros(len(o),bool); k=[]
    for i in range(len(o)):
        if used[i]: continue
        m=T.query_ball_point(X[i],7*erupt.ARC); used[m]=True; k.append((i,len(m)))
    d=o.iloc[[a for a,_ in k]].copy().reset_index(drop=True); d['nim']=[b for _,b in k]; X=erupt.sky(d); n1=len(d)
    B=pd.concat([pd.read_pickle(f) for f in glob.glob('base/*.pkl')],ignore_index=True); A=pd.concat([pd.read_pickle(f) for f in glob.glob('aw/*.pkl')],ignore_index=True)
    TA=cKDTree(erupt.sky(A)); TB=cKDTree(erupt.sky(B)); R=[]
    for x,q,b in zip(d.itertuples(),TA.query_ball_point(X,9*erupt.ARC),TB.query_ball_point(X,9*erupt.ARC)):
        s=A.iloc[q]; f=flux(s.w1mpro,s.w2mpro,x.lam); t=B.iloc[b]; g=flux(t.w1,t.w2,x.lam); i=int(np.argmax(f)) if len(f) else -1; j=int(np.argmax(g)) if len(g) else -1
        R.append((np.nansum(f),s.w1mpro.values[i] if i>=0 else np.nan,s.w2mpro.values[i] if i>=0 else np.nan,np.nansum(g),t.w1.values[j] if j>=0 else np.nan,t.w2.values[j] if j>=0 else np.nan))
    d[['aw','aww1','aww2','ba','baw1','baw2']]=np.array(R)
    for lim in (3,5,7,9):
        C=A[A.w2mpro<lim]; q,i=cKDTree(erupt.sky(C)).query(X); d[f'b{lim}']=q/erupt.ARC
    C=B[B.w2<3.5]; q,i=cKDTree(erupt.sky(C)).query(X); d['b3b']=q/erupt.ARC
    d['old']=d[['aw','ba','pred']].max(axis=1); d['up']=2.5*np.log10(d.meas/d.old.clip(.3)); g=SkyCoord(d.ra.values,d.dec.values,unit='deg').galactic; d['l']=g.l.deg;d['b']=g.b.deg
    d['reg']=[regions.pats().get(int(p),'') for p in hp.ang2pix(32,d.ra.values,d.dec.values,nest=True,lonlat=True)]
    z=d[(d.up>minup)&(d.b3>120)&(d.b3b>120)&(d.b5>50)&(d.b7>20)&((d.b9>14)|(d.meas>60))].copy().reset_index(drop=True); return len(fs),n0,n1,d,z
if __name__=='__main__':
    t=time.time(); r=run(); pd.to_pickle(r,'weed.pkl'); print(r[0],r[1],r[2],(r[3].up>.9).sum(),len(r[4]),time.time()-t); z=r[4]; print(np.histogram(z.meas,[3.5,5,7,10,15,30,100,1000,1e5])); print(z.reg.value_counts().head(50).to_string()); print(z[['ra','dec','meas','old','up','core','baw2','aww2','nim','l','b','reg']].round(2).head(40).to_string())
