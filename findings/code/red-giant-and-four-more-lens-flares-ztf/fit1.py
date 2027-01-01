import zfit,pickle,glob,numpy as np,pandas as pd,sys,os
from multiprocessing import Pool
def conv(x):
    o,L=x;ref={};lc=[]
    for (_,t,b,s,m,e,mc,dn,ra,de) in L:
        if m is None: continue
        lc.append((t,b,s,m,e,dn,None,1,1))
        if mc is not None and 0<mc<30:
            fr=10**(-.4*(mc-20))-s*10**(-.4*(m-20))
            if fr>0: ref.setdefault(b,[]).append(fr)
    return dict(oid=o,lc=sorted(lc),ref={(b,0,0):(20-2.5*np.log10(np.median(v)),.3) for b,v in ref.items()},pos=(np.median([l[8] for l in L]),np.median([l[9] for l in L])))
def pava(y,w):
    S=[]
    for a,b in zip(y,w):
        S.append([a,b,1])
        while len(S)>1 and S[-2][0]>S[-1][0]:
            q=S.pop();p=S[-1];p[0]=(p[0]*p[1]+q[0]*q[1])/(p[1]+q[1]);p[1]+=q[1];p[2]+=q[2]
    return np.concatenate([[s[0]]*s[2] for s in S])
def uni(C):
    c=max(C,key=lambda c:len(c['t']));t,f,e=c['t'],c['f'],c['e']
    if len(t)<6: return None
    w=1/e**2;best=None;c0=(((f-np.average(f,weights=w))/e)**2).sum()
    sm=np.convolve(f,np.ones(3)/3,'same');i0=np.argmax(sm[1:-1])+1
    for i in range(max(1,i0-2),min(len(t)-1,i0+3)):
        m=np.r_[pava(f[:i],w[:i]),pava(f[i:][::-1],w[i:][::-1])[::-1]];x=(((f-m)/e)**2).sum()
        if best is None or x<best:best=x
    return best/len(t),c0,c0/max(best,1),i0,len(t)
def job(x):
    try:
        d=conv(x);C=zfit.prep(d)
        if not C or sum(len(c['t']) for c in C)<8: return None
        u=uni(C)
        if u is None or u[0]>2.5 or u[1]<60 or u[2]<4: return None
        r=zfit.one(d)
        if r: r['uni']=u[0]
        return r
    except Exception as e: return None
if __name__=='__main__':
    done=set(pickle.load(open('fit1.done','rb'))) if os.path.exists('fit1.done') else set()
    F=[f for f in glob.glob('dt/*.pkl') if f not in done and os.path.getmtime(f)<__import__('time').time()-3][:int(sys.argv[1])];D={}
    for f in F:
        for a in pickle.load(open(f,'rb')): D.setdefault(a[0],[]).append(a)
    with Pool(4) as P:R=[r for r in P.imap_unordered(job,list(D.items()),chunksize=50) if r]
    O=pd.DataFrame(R)
    if 'err' in O:O=O[O.err.isna()]
    if os.path.exists('fit1.pkl'):O=pd.concat([pd.read_pickle('fit1.pkl'),O])
    O.to_pickle('fit1.pkl');pickle.dump(done|set(F),open('fit1.done','wb'));print(len(D),len(R),len(O))
