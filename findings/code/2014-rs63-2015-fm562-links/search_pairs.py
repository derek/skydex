import sys; 
import search_fast as F, numpy as np, json, time, pickle, os
from multiprocessing import Pool
AS=F.AS; BADSITE={'250','274','C51','C57','258','C49','C50','275'}
def sg(m,c):
    new={'X05':.12,'W84':.15,'T09':.15,'T14':.15,'568':.2,'G37':.15,'F51':.2,'F52':.2}
    return np.array([new.get(cc,.3) if mm>56000 else (.3 if mm>54500 else .45) for mm,cc in zip(m,c)])
def prep(rec):
    o=sorted(x for x in (F.parse80(l) for l in (rec['o'] or '').splitlines()) if x and x[3] not in BADSITE)
    if len(o)<3: return None
    m=np.array([x[0] for x in o]); arc=m[-1]-m[0]
    if arc<2.5 or m[0]<47500 or m[-1]>61590: return None
    # cap the number of points: at most 60, spread evenly
    if len(o)>60: o=[o[i] for i in np.unique(np.linspace(0,len(o)-1,60).astype(int))]; m=np.array([x[0] for x in o])
    c=[x[3] for x in o]; X,t=F.obspos(m,c); ra=np.array([x[1] for x in o]); de=np.array([x[2] for x in o]); s=sg(m,c)
    f=F.fit(t,X,ra,de,s)
    if f is None or f[1]/(2*len(t)-5)>3 or f[0][2]>1/4.5: return None
    return dict(d=rec['d'],arc=arc,t=t,X=X,ra=ra,de=de,s=s,f=f,c=c,m=m,mag=[x[4]+x[5] for x in o])
ob=np.radians(23.4392911); RX=np.array([[1,0,0],[0,np.cos(ob),np.sin(ob)],[0,-np.sin(ob),np.cos(ob)]])  # eq->ecl
def rot(ra,de,deg):
    v=np.stack([np.cos(ra)*np.cos(de),np.sin(ra)*np.cos(de),np.sin(de)],-1)@RX.T; a=np.radians(deg); Z=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]]); v=v@Z.T@RX
    return np.arctan2(v[:,1],v[:,0])%(2*np.pi),np.arcsin(v[:,2])
SH=tuple(int(x) for x in os.environ.get('SH','0,2,-2,4,-4').split(',')); SMAX=float(os.environ.get('SMAX',8))*3600.; CMAX=float(os.environ.get('CMAX',20)); TAG=os.environ.get('TAG','')
def init(fn):
    global O,TT,XX,RR,DD,ARC,MID
    O=pickle.load(open(fn,'rb')); TT=[];XX=[];P={h:[] for h in SH}
    for x in O:
        n=len(x['t']); k=max(1,n//4)
        # end points: smoothed by own fit
        tt=np.array([x['t'][:k].mean(),x['t'][-k:].mean()]); i0=int(np.argmin(abs(x['t']-tt[0]))); i1=int(np.argmin(abs(x['t']-tt[1]))); tt=x['t'][[i0,i1]]; X2=x['X'][[i0,i1]]; o=F.sky(x['f'],tt,X2)
        TT.append(tt);XX.append(X2)
        for h in SH: P[h].append(rot(o[:,0],o[:,1],h))
    TT=np.array(TT);XX=np.array(XX); ARC=np.array([x['arc'] for x in O]); MID=TT.mean(1); RR={h:np.array([p[0] for p in P[h]]) for h in SH}; DD={h:np.array([p[1] for p in P[h]]) for h in SH}
def thin(a,n=8):
    k=np.unique(np.linspace(0,len(a['t'])-1,n).astype(int)); return {**a,**{q:a[q][k] for q in('t','X','ra','de','s')}}
def joint(j,i,h,f0,full=False):
    a,b=O[j],O[i]
    if not full: a,b=thin(a),thin(b)
    ra,de=(b['ra'],b['de']) if h==0 else rot(b['ra'],b['de'],h)
    t=np.r_[a['t'],b['t']]; X=np.r_[a['X'],b['X']]; RA=np.r_[a['ra'],ra]; DE=np.r_[a['de'],de]; s=np.r_[a['s'],b['s']]
    p0=a['f'][0]; best=None
    # one-parameter family: move along the weakest direction of j's fit
    N=a['f'][2]; S=np.sqrt(np.diag(N)); w,V=np.linalg.eigh(N/S[:,None]/S); v=V[:,0]/S*np.sqrt(1/max(w[0],1e-12))
    for u in ((0,-1,1,-2.5,2.5) if not full else (None,)):
        q=p0+u*v if not full else f0
        if not 1/2000<q[2]<1/3.: continue
        z=F.fit(t,X,RA,DE,s,x0=q,B=a['f'][3],t0=F.G0+F.H*a['f'][4],pr=.3,nit=25,stop=400*len(t))
        if z and (best is None or z[1]<best[1]): best=z
        if best and best[1]<4*len(t): break
    if best is None: return None
    o=F.sky(best,t,X); dr=((o[:,0]-RA+np.pi)%(2*np.pi)-np.pi)*np.cos(DE)*AS; dd=(o[:,1]-DE)*AS; n=len(a['t']); q=dr**2+dd**2
    return best[1],2*len(t)-6,np.sqrt(q[:n].mean()),np.sqrt(q[n:].mean()),best[0]
def one(j):
    a=O[j]
    if a['arc']<10: return []
    # i = the less constrained partner (shorter arc), different apparition
    I=np.where((ARC<a['arc']+1e-9)&(np.arange(len(O))!=j)&(abs(MID-a['t'].mean())>200))[0]
    if not len(I): return []
    o,J=F.jac(a['f'],TT[I].ravel(),XX[I].reshape(-1,3)); o=o.reshape(len(I),2,3); J=J.reshape(len(I),4,6)
    N=a['f'][2]; s=np.sqrt(np.diag(N)); 
    try: C=np.linalg.inv(N/s[:,None]/s)/s[:,None]/s
    except Exception: return []
    out=[]; nt=0
    for h in SH:
        dr=((RR[h][I]-o[...,0]+np.pi)%(2*np.pi)-np.pi)*np.cos(o[...,1]); dd=DD[h][I]-o[...,1]; th=np.hypot(dr[:,0],dd[:,0]); k=np.where(th<.3)[0]
        if not len(k): continue
        D=np.stack([dr[:,0],dd[:,0],dr[:,1]-dr[:,0],dd[:,1]-dd[:,0]],1)[k]*AS
        J2=J[k].copy(); J2[:,2:]-=J2[:,:2]; S=np.einsum('kab,bc,kdc->kad',J2,C,J2); wide=S[:,0,0]+S[:,1,1]>SMAX**2; t=th[k]; mv=np.hypot((RR[SH[0]][I[k],1]-RR[SH[0]][I[k],0]+np.pi)%(2*np.pi)-np.pi,DD[SH[0]][I[k],1]-DD[SH[0]][I[k],0])
        nl=(.5+.5*t**2*AS)**2; nr=(.5+.5*t*mv*AS)**2
        for m,q in enumerate((nl,nl,nr,nr)): S[:,m,m]+=q
        c=np.einsum('ka,ka->k',D,np.linalg.solve(S,D[...,None])[...,0]); 
        for kk in k[(c<CMAX)&~wide]:
            nt+=1; z=joint(j,I[kk],h,None)
            if z and z[0]/z[1]<9: z=joint(j,I[kk],h,np.array(z[4]),True)
            if z and z[0]/z[1]<4: out.append((h,a['d'],O[I[kk]]['d'],a['arc'],O[I[kk]]['arc'],z[0],z[1],z[2],z[3],th[kk]*57.3,z[4].tolist()))
    return [(j,nt,out)]
if __name__=='__main__':
    t0=time.time(); fn='data/prep.pkl'
    if sys.argv[1]=='prep':
        R=[json.loads(l) for l in open('data/single.jsonl')]
        with Pool(4) as p: O=[x for x in p.map(prep,R,chunksize=40) if x]
        pickle.dump(O,open(fn,'wb')); q=np.array([x['f'][1]/(2*len(x['t'])-5) for x in O]); print(len(R),len(O),'chi2/dof pct',np.percentile(q,[5,25,50,75,95]),time.time()-t0)
    else:
        init(fn); n=len(O); js=list(range(n)); 
        if sys.argv[1]=='test': js=js[::n//60]
        with Pool(4,initializer=init,initargs=(fn,)) as p: 
            R=[]
            for q,r in enumerate(p.imap_unordered(one,js,chunksize=4)):
                R+=r
                if q%100==0: pickle.dump([o for x in R for o in x[2]],open('data/part'+TAG+'.pkl','wb')) if R else 0
                if q%100==0: print(q,len(js),round(time.time()-t0),sum(len(x[2]) for x in R),flush=True)
        out=[o for r in R for o in r[2]]; pickle.dump(out,open(f'data/{sys.argv[1]}{TAG}.pkl','wb')); import collections
        print(n,len(js),'joint fits',sum(r[1] for r in R),'kept',collections.Counter(o[0] for o in out),time.time()-t0)
