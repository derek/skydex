from phot11 import *
import multiprocessing as mp
G_={}
def _one(a):
    r,ks,ra,dec,D=a; n=f'/m_{ra:.5f}_{dec:.5f}_{r.filefracday}_{r.filtercode}_{int(r.field)}_{int(r.ccdid)}_{int(r.qid)}.fits'; p=CACHE+n
    if not os.path.exists(p): return []
    b=open(p,'rb').read(); out=[]
    for k in ks:
        try: x=tphot(D,b,CB[r.b],k)
        except Exception: x=None
        if x: out.append((r.yr,r.b,int(r.field),int(r.ccdid),int(r.qid),r.seeing,r.maglimit,k)+x)
    return out
def phall(S,ks,ra,dec,D,n=4):
    with mp.get_context('fork').Pool(n) as P: L=P.map(_one,[(r,ks,ra,dec,D) for _,r in S.iterrows()],chunksize=8)
    return pd.DataFrame([x for l in L for x in l],columns='yr b field ccd qid seeing lim k f e scat n'.split())
def tabm(X,D,b,k,w=12,per=None):
    col=CB[b]; x=X[(X.b==b)&(X.k==k)&(X.e>0)].copy(); bs=per or 10**(.4*(25-D[col][k])); x['p']=x.f/bs*100; x['s']=np.hypot(x.e/bs*100,1); x['m']=np.floor(x.yr*w)/w; o=[]
    for m,g in x.groupby('m'):
        w_=1/g.s**2; v=(g.p*w_).sum()/w_.sum(); e=max(w_.sum()**-.5, 1.25*(g.p-v).abs().mean()/np.sqrt(len(g)) if len(g)>2 else 0); o.append((m+.5/w,v,e,len(g)))
    return o
