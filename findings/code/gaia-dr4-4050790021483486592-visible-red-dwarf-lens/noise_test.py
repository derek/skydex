
"""Can ordinary noise fake the match? Puts a copy of the 2018 flare into the KMTNet light curves of 358 other stars (their own short flares cut out),
once with no Earth motion and once with the red dwarf as the lens, and fits each one like the real flare.
Run: python3 noise_test.py [number of stars]      all 358 take about 4 minutes on 4 cores, plus the downloads; writes noise_test_rerun.csv"""
import sys
from harder_tests import *
from multiprocessing import Pool
q0=[8189.85,np.log(47),.03,.19,1.22]
def setup():
    L=DL(raw(EV)); [L.scale(q0) for _ in range(2)]
    b=nopar(L); d=dwarf(L); qn=[*b.x[:2],b.x[2]*np.exp(3.87-b.x[1]),0,0]; qd=track_of(L,d.x,PM)[0]; o={}
    for nm,qq in (('still',qn),('dwarf',qd)):
        for (dd,S,N,lb) in zip(L.D,L.S,L.N,L.lab):
            A,_=mag(*L.track(qq,S,dd[:,0])); c=np.linalg.lstsq(np.c_[A-1,np.ones(len(A))]/dd[:,2:3],dd[:,1]/dd[:,2],rcond=None)[0]; o[nm,lb[3]]=(c[0],c[1],np.median(dd[:,2]))
    return qn,qd,o
def quiet(a):
    n,y,t0,te,u0=a; P=raw(n,(2018-y)*365.25); t0+=(2018-y)*365.25; out={}
    for lb,d in P:
        if lb[3] in out or len(d)<60: continue
        def g(z):
            u=np.hypot((d[:,0]-z[0])/z[1],z[2]); A=(u*u+2)/(u*np.sqrt(u*u+4)); X=np.c_[A-1,np.ones(len(d))]/d[:,2:3]; return d[:,1]/d[:,2]-X@np.linalg.lstsq(X,d[:,1]/d[:,2],rcond=None)[0]
        s=least_squares(g,[t0,te,max(u0,.02)],x_scale=[.5,te/4,.1],bounds=([t0-te-2,.2*te,.001],[t0+te+2,4*te+1,3]),loss='soft_l1',max_nfev=40); r=g(s.x)
        k=(abs(d[:,0]-t0)>1.5*te)&(abs(r-np.median(r))<5*1.4826*np.median(abs(r-np.median(r))))
        if k.sum()<50: continue
        out[lb[3]]=(d[k],r[k]/np.sqrt(np.mean(r[k]**2)),np.median(d[k,2]))
    return out
def one(a):
    try:
        Q=quiet(a[:5]); qn,qd,o=a[5]
        if len(Q)<2: return None
        res=dict(name=a[0],ntel=len(Q))
        for nm,qq in (('still',qn),('dwarf',qd)):
            P=[]
            for k,(d,z,em) in Q.items():
                S=W4.shifts(d[:,0],T0,RA,DEC); A,_=mag((d[:,0]-qq[0])/np.exp(qq[1])+qq[3]*S[0]+qq[4]*S[1],qq[2]-qq[3]*S[1]+qq[4]*S[0]); fs,fb,e=o[nm,k]; x=d.copy(); w=d[:,2]/em; x[:,1]=fs*(A-1)+fb+z*w*e; x[:,2]=w*e; P.append(['KMT'+k,x])
            for lab,kw in (('plain',{}),('drift',dict(cov=('fw','sky','am'),deg=2))):
                L=DL(P); L.set(**kw); L.scale(q0)
                b=nopar(L,tes=(25,60)); f,pt,ep,te=free(L,tes=(47,)); d_=dwarf(L,src0=((-3,-5),))
                res[nm,lab]=(2*b.cost,2*f.cost,2*d_.cost,*pt,*ep)
        return res
    except Exception as e: return dict(name=a[0],err=repr(e)[:90])
if __name__=='__main__':
    s=pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)),'quiet_stars.csv')); n=int(sys.argv[1]) if len(sys.argv)>1 else len(s); s=s.sample(min(n,len(s)),random_state=1); m=setup()
    with Pool(4) as p: out=[r for r in p.imap_unordered(one,[(r['name'],r.year,r.t0,r.te,r.u0,m) for _,r in s.iterrows()]) if r]
    print('failed',[x for x in out if 'err' in x]); out=[x for x in out if 'err' not in x]
    k=('chi2_no_earth_motion','chi2_free','chi2_red_dwarf','signal_north_days','signal_east_days')
    pd.DataFrame([dict(event=x['name'],telescopes=x['ntel'],**{f'{a}_{b}_{j}':round(float(v),2) for a in ('still','dwarf') for b in ('plain','drift') for j,v in zip(k,x[a,b])}) for x in out]).sort_values('event').to_csv('noise_test_rerun.csv',index=False)
    for a in ('still','dwarf'):
        for b,real in (('plain',99.9),('drift',30.9)): print({'still':'fakes with no Earth motion','dwarf':'fakes with the red dwarf'}[a],{'plain':'as measured','drift':'conditions and curved drift out'}[b],sum(x[a,b][0]-x[a,b][2]>=real for x in out),'of',len(out),'reach the real lead of',real)
