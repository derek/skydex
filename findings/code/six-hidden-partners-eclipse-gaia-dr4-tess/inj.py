import sys; sys.path.insert(0,'work'); import numpy as np,pandas as pd,det,os
from multiprocessing import Pool
Y=pd.read_csv('work/Y.csv').drop_duplicates(['source_id','s']); Y=Y[[os.path.exists(f'work/cut/{a}_{b}.npz') for a,b in zip(Y.source_id,Y.s)]].sample(480,random_state=20)
def one(a):
    sid,s,h,dur,Tm=a
    try:
        rng=np.random.default_rng(int(sid)%2**31+int(s)); z=np.load(f'work/cut/{sid}_{s}.npz'); z={k:z[k] for k in z.files}
        t,y,b,F=det.lc2(z)
        if F<20 or len(t)<200: return (sid,s,h,Tm,0,np.nan,0,'nolight')
        D=min(max(dur/24*np.sqrt(1-rng.random()**2),.15),1.2); tc=rng.choice(t[(t>t[0]+1)&(t<t[-1]-1)]); u=2*(z['t']-tc)/D; w=np.clip((1-abs(u))/.15+.5,0,1)
        H=z['f'].shape[1]//2; z['f']=z['f']+(h*F*w)[:,None,None]*det.prf(float(z['x']),float(z['y']),H=H); t,y,b,F2=det.lc2(z); best=(0,0,0)
        for d in (.3,.5,.75,1.1):
            B=det.bump(t,y,d,step=.06)
            if len(B)<25: continue
            v=B[:,1]; sg=1.4826*np.median(abs(v-np.median(v))); k=abs(B[:,0]-tc)<.3
            if k.any(): best=max(best,(v[k].max()/sg,v[k].max(),d))
        return (sid,s,h,Tm,best[0],best[1]/h,best[2],'ok')
    except Exception as e: return (sid,s,h,Tm,0,np.nan,0,'err')
if __name__=='__main__':
    with Pool(4) as p: R=p.map(one,list(zip(Y.source_id,Y.s,Y.h,Y.dur,Y.Test)),chunksize=6)
    R=pd.DataFrame(R,columns='source_id s h T z frac D st'.split()); R.to_csv('work/inj.csv',index=False); print(R.st.value_counts().to_dict())
    print('z>5 %.3f z>7 %.3f z>10 %.3f'%tuple((R.z>k).mean() for k in (5,7,10)),'median recovered height',R[R.z>5].frac.median()); R['hb']=pd.cut(R.h,[0,.003,.005,.008,.012,.03]); R['Tb']=pd.cut(R['T'],[0,11,12,13,14,16]); print(R.pivot_table(index='Tb',columns='hb',values='z',aggfunc=lambda v:round((v>5).mean(),2)).to_string()); print(R.groupby('Tb').size())
