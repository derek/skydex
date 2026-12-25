# Control for motion: same fit with the picture dates shuffled
import sys; sys.path.insert(0,'/root/cold/code')
import mover,numpy as np
ra,dec,a,b,N=map(float,sys.argv[1:6]); c=mover.cube(ra,dec); print('real',{k:round(float(v),3) for k,v in mover.fit(c,ra,dec,a,b).items()},flush=True)
for band in (1,):
    try: c1=mover.cube(ra,dec,band=1); print('W1 pictures',{k:round(float(v),3) for k,v in mover.fit(c1,ra,dec,a,b).items()},flush=True)
    except Exception as e: print('W1',e)
rg=np.random.default_rng(3); t=c['t'].copy(); s=[]
import time; t0=time.time()
for i in range(int(N)):
    q=t.copy()
    for k in (0,1): g=np.where(c['s']==k)[0]; q[g]=t[rg.permutation(g)]
    c['t']=q; s.append(mover.fit(c,ra,dec,a,b)['sn_mv'])
    if time.time()-t0>100: break
print('shuffled',len(s),'max',round(max(s),2),'median',round(float(np.median(s)),2))
