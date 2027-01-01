
import warnings;warnings.filterwarnings('ignore')
from lib import *
from pipe import load
from scipy.ndimage import median_filter,uniform_filter1d
from multiprocessing import Pool
def conj(P,tp,e,wdeg):
    o=[]
    for a in (90,270):
        f=np.radians(a-wdeg);E=2*np.arctan2(np.sqrt(1-e)*np.sin(f/2),np.sqrt(1+e)*np.cos(f/2));o.append(tp+936.875+P*(E-e*np.sin(E))/2/np.pi)
    return o
def flat(t,y,P):
    o=[]
    br=np.flatnonzero(np.diff(t)>.5)+1
    for tt,yy in zip(np.split(t,br),np.split(y,br)):
        if len(tt)<60:continue
        if P>3:
            m=median_filter(yy,min(121,len(yy)//2*2-1),mode='nearest');r=yy/m
        else:
            x=(tt-tt.mean())/np.ptp(tt);k=np.ones(len(tt),bool)
            for _ in range(4):
                c=np.polyfit(x[k],yy[k],3);r=yy/np.polyval(c,x);k=r>np.median(r)-2*1.48*np.median(abs(r-np.median(r)))-1e-4
        o.append((tt,r))
    return (np.concatenate([a[0] for a in o]),np.concatenate([a[1] for a in o])) if o else (None,None)
def getlc(tic,P,nb=1/48.):
    T=[];Y=[];S=[]
    for f in sorted(glob.glob(f'lc/{tic}_*.fits'),key=lambda f:int(f.split('_')[-1][:-5])):
        try:r=load(f,nb)
        except Exception:continue
        if r is None or len(r[0])<60:continue
        t,y=flat(*r,P)
        if t is None:continue
        T.append(t);Y.append(y);S.append(np.full(len(t),int(f.split('_')[-1][:-5])))
    if not T:return None
    return np.concatenate(T),np.concatenate(Y),np.concatenate(S)
def box(ph,y,sg,P,hw):
    """box depth and S/N at every phase bin for half width hw (days)"""
    n=int(max(40,min(2000,round(P*24))));b=np.minimum((ph*n).astype(int),n-1);c=np.bincount(b,minlength=n);s=np.bincount(b,1-y,minlength=n)
    w=max(1,int(round(2*hw/P*n)));cc=uniform_filter1d(c.astype(float),w,mode='wrap')*w;ss=uniform_filter1d(s,w,mode='wrap')*w
    d=np.where(cc>1.5,ss/np.maximum(cc,1),0);return (np.arange(n)+.5)/n,d,d/sg*np.sqrt(np.maximum(cc,1)),cc
def go(r):
    from types import SimpleNamespace;r=SimpleNamespace(**r)
    try:
        L=getlc(int(r.tic),r.period)
        if L is None:return None
        t,y,S=L;P0=r.period;e=0 if r.eccentricity!=r.eccentricity else r.eccentricity;w=0 if r.arg_periastron!=r.arg_periastron else r.arg_periastron
        t1,t2=conj(P0,r.t_periastron,e,w);t0=np.median(t);N=np.round((t0-t1)/P0)
        sT=np.hypot(r.t_periastron_error if e<.05 else r.t_periastron_error,abs(N)*r.period_error)
        sg=1.48*np.median(abs(y-np.median(y)))+1e-4;yy=np.clip(y,0,1+4*sg);span=np.ptp(t)
        nP=int(np.clip(np.ceil(8*r.period_error*span/P0/.05),1,301));best=None
        sep=((t2-t1)/P0)%1;tol=min(.06,max(.02,5*sT/P0+.01))
        for P in (np.linspace(P0-4*r.period_error,P0+4*r.period_error,nP) if nP>1 else [P0]):
            ph=((t-(t1+N*P0))/P)%1
            for hw in (.06,.12,.22,.4):
                if hw>.12*P and hw>.06:continue
                x,d,z,cc=box(ph,yy,sg,P,hw)
                dx1=abs((x+.5)%1-.5);dx2=abs((x-sep+.5)%1-.5);a=dx1<tol;b=dx2<tol;c=~a&~b
                za=z[a].max() if a.any() else 0;zb=z[b].max() if b.any() else 0;zc=z[c].max() if c.any() else 0
                sc=max(za,0)+max(zb,0)
                if best is None or sc>best[0]:
                    ia=np.flatnonzero(a)[np.argmax(z[a])] if a.any() else 0;ib=np.flatnonzero(b)[np.argmax(z[b])] if b.any() else 0
                    best=(sc,P,hw,za,zb,zc,d[ia],d[ib],cc[ia],cc[ib],(x[ia]+.5)%1-.5,(x[ib]-sep+.5)%1-.5)
        return dict(source_id=r.source_id,tic=int(r.tic),sg=sg,nsec=len(set(S)),npt=len(t),sT=sT,sep=sep,tol=tol,deep=float(1-np.percentile(y,.3)),**dict(zip('score Pfit hw za zb zc d1 d2 n1 n2 off1 off2'.split(),best)))
    except Exception as ex:return dict(source_id=r.source_id,tic=int(r.tic),err=repr(ex)[:100])
def run(df,out):
    with Pool(4) as p:R=[x for x in p.imap_unordered(go,df.to_dict('records'),chunksize=4) if x]
    o=pd.DataFrame(R);o.to_csv(out,index=False);return o
