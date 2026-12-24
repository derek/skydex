import conf17,pandas as pd,numpy as np,time
z,R=pd.read_pickle('conf17.pkl'); r=R[(R.nan==0)]; g=r.groupby('i'); z['nc']=g.size(); z['fmed']=g.f.median(); z['fmin']=g.f.min(); z['cra']=g.cra.median(); z['cde']=g.cde.median(); z['pk']=g.pk.median(); z['csep']=np.hypot((z.cra-z.ra)*np.cos(np.radians(z.dec)),z.cde-z.dec)*3600
ok=z[(z.nc>=2)&(z.fmed>.6*z.meas)&(z.fmin>1.6*z.old)&(z.fmed>2.0*z.old)&(z.csep<5)].copy(); print(len(z),(z.nc>=2).sum(),len(ok)); ok=ok.drop(columns=['url'])
if __name__=='__main__':
    t=time.time(); D=conf17.allpos(); J=conf17.jobs(ok,D,'all',7); print(len(J),flush=True); T=conf17.go(J); pd.to_pickle((ok,T),'ser17.pkl'); print(len(T),time.time()-t)
