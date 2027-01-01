import sys,os;  os.environ['OMP_NUM_THREADS']='1'
import search_fast as F, pairs as Q, numpy as np, pickle, time
from multiprocessing import Pool
AS=F.AS
def load():
    global T,I,S,P
    Q.init('data/prep.pkl'); z=np.load('data/slowtrk.npz'); T={k:z[k] for k in z.files}; I=np.load('data/itf.npy',mmap_mode='r'); S=T['s']
    P={h:np.degrees(np.r_[[Q.rot(np.radians(T['r0']),np.radians(T['d0']),h),Q.rot(np.radians(T['r1']),np.radians(T['d1']),h)]].reshape(4,-1)) for h in (0,2,-2,4,-4)}
SMAX=1500.
def one(j):
    a=Q.O[j]; g=np.arange(51400,61500,5.); 
    if a['arc']<5: return []
    X,t=G; 
    try: o=F.sky(a['f'],t,X)
    except Exception: return []
    ra=np.unwrap(o[:,0]); out=[]
    r0=np.degrees(np.interp(T['m0'],g,ra)); d0=np.degrees(np.interp(T['m0'],g,o[:,1])); far=(T['m0']<a['m'][0]-25)|(T['m0']>a['m'][-1]+25)
    N=a['f'][2]; s=np.sqrt(np.diag(N))
    try: C=np.linalg.inv(N/s[:,None]/s)/s[:,None]/s
    except Exception: return []
    for h,p in P.items():
        dx=((p[0]-r0+180)%360-180)*np.cos(np.radians(d0)); dy=p[1]-d0; k=np.flatnonzero((np.hypot(dx,dy)<.25)&far)
        for i in k:
            m=np.array([T['m0'][i],T['m1'][i]]); q=S[[T['i0'][i],T['i0'][i]+T['n'][i]-1]]; c=[x.decode() for x in I['site'][q]]
            X2,t2=F.obspos(m,c); oo,J=F.jac(a['f'],t2,X2); R=np.radians(np.array([p[0][i],p[2][i]])); D=np.radians(np.array([p[1][i],p[3][i]]))
            e=np.stack([((R-oo[:,0]+np.pi)%(2*np.pi)-np.pi)*np.cos(D),D-oo[:,1]],1).ravel()*AS; A=np.array([[1,0,0,0],[0,1,0,0],[-1,0,1,0],[0,-1,0,1.]]); JJ=A@J.reshape(4,6); e=A@e
            V=JJ@C@JJ.T; sm=np.sqrt(np.linalg.eigvalsh(V[:2,:2])[-1]); n0=.07**2 if c[0]=='273' else .15**2 if c[0]=='T09' else .35**2
            if sm>SMAX: continue
            V=V+np.diag([n0,n0,2*n0,2*n0])+np.diag([(.02*sm)**2]*2+[.01]*2); c2=e@np.linalg.solve(V,e)
            if c2<40: 
                al=S[T['i0'][i]:T['i0'][i]+T['n'][i]]; X3,t3=F.obspos(np.array(I['mjd'][al]),[x.decode() for x in I['site'][al]]); rr,dd=np.radians(np.array(I['ra'][al])),np.radians(np.array(I['dec'][al]))
                if h: rr,dd=Q.rot(rr,dd,h)
                sg=np.full(len(al),.07 if c[0]=='273' else .15 if c[0]=='T09' else .35)
                zz=F.fit(np.r_[a['t'],t3],np.r_[a['X'],X3],np.r_[a['ra'],rr],np.r_[a['de'],dd],np.r_[a['s'],sg],x0=a['f'][0],B=a['f'][3],t0=F.G0+F.H*a['f'][4],pr=.3,nit=40)
                if zz is None: continue
                # own straight-line fit of the tracklet
                tt=t3-t3.mean(); own=0
                for y in (rr*np.cos(dd.mean()),dd):
                    f=np.polyfit(tt,y,1) if len(al)>2 else None; own+=0 if f is None else (((y-np.polyval(f,tt))*AS/sg)**2).sum()
                out.append((h,a['d'],I['trk'][al[0]].decode(),c[0],float(m[0]),len(al),round(float(sm),1),round(float(c2),1),round(float(zz[1]-a['f'][1]-own),2),round(float(zz[1]),1),' '.join(x.decode().strip() for x in I['mag'][al]),a['arc'],float(a['m'][0])))
    return out
if __name__=='__main__':
    load(); g=np.arange(51400,61500,5.); G=F.obspos(g,['500']*len(g)); t0=time.time(); n=len(Q.O); js=list(range(n)); js=js[::n//60] if sys.argv[1]=='test' else js
    with Pool(3) as p: R=[x for r in p.imap_unordered(one,js,chunksize=8) for x in r]
    pickle.dump(R,open('data/trk_%s.pkl'%sys.argv[1],'wb')); print(len(js),len(R),time.time()-t0)
    import collections; print(collections.Counter(r[0] for r in R),collections.Counter(r[0] for r in R if r[8]<12))
    for r in sorted(R,key=lambda r:r[8])[:0]: print(r)
