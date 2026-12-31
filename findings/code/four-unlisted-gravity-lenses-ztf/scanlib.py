
"""One-bump search in ZTF DR24 HATS partitions. Stage 1: longest run of bright nights in a flat r-band curve."""
import numpy as np, io, time, requests, pyarrow.parquet as pq, pyarrow as pa
from concurrent.futures import ThreadPoolExecutor
import numba as nb
B='https://ipac-irsa-ztf.s3.us-east-1.amazonaws.com/ztf/enhanced/dr24/lc/hats/ztf_dr24_lc-hats/dataset/'
S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=32,max_retries=4))
def path(o,p): return f'{B}Norder={o}/Dir={p//10000*10000}/Npix={p}/part0.snappy.parquet'
def get(u,a,b):
    for k in range(6):
        try:
            r=S.get(u,headers={'Range':f'bytes={a}-{b}'},timeout=60)
            if r.status_code==206 and len(r.content)==b-a+1: return r.content
        except Exception: pass
        time.sleep(.5*2**k)
    raise IOError(u)
class RF(io.RawIOBase):
    """File made of pre-fetched byte ranges."""
    def __init__(s,u,ex):
        s.u=u;s.ex=ex
        for k in range(5):
            try: s.n=int(S.head(u,timeout=30).headers['Content-Length']);break
            except Exception: time.sleep(1+k)
        s.pos=0;s.c=[];a=max(0,s.n-2000000);s.c.append((a,get(u,a,s.n-1)))
    def fetch(s,rs):
        R=[]
        for a,b in sorted(rs):
            if R and a-R[-1][1]<200000: R[-1][1]=max(b,R[-1][1])
            else: R.append([a,b])
        J=[(a,min(a+16000000,b)-1) for x,b in R for a in range(x,b,16000000)]
        D=list(s.ex.map(lambda j:get(s.u,*j),J));m={j[0]:d for j,d in zip(J,D)}
        for x,b in R: s.c.append((x,b''.join(m[a] for a in range(x,b,16000000))))
        s.nb=sum(b-a for a,b in R)
    def readable(s):return True
    def seekable(s):return True
    def tell(s):return s.pos
    def size(s):return s.n
    def seek(s,o,w=0): s.pos=o if w==0 else (s.pos+o if w==1 else s.n+o);return s.pos
    def read(s,n=-1):
        if n is None or n<0:n=s.n-s.pos
        for a,d in s.c:
            if a<=s.pos and s.pos+n<=a+len(d):
                x=d[s.pos-a:s.pos-a+n];s.pos+=n;return x
        x=get(s.u,s.pos,min(s.pos+n,s.n)-1);s.pos+=len(x);return x
COL=['objectid','filterid','objra','objdec','nepochs','lightcurve.hmjd.list.element','lightcurve.mag.list.element','lightcurve.catflags.list.element']
@nb.njit(nogil=True,fastmath=False)
def med(a):
    return np.median(a)
@nb.njit(nogil=True)
def stage1(off,t,m,fl,flt,out):
    # out: nnight, med, scat, runlen, runsnr, peakamp, t1, t2, frac_out, outchi
    n=len(off)-1
    for i in range(n):
        a,b=off[i],off[i+1]
        if flt[i]!=2 or b-a<40: continue
        T=np.empty(b-a);M=np.empty(b-a);k=0
        for j in range(a,b):
            if fl[j]<32768 and m[j]>0 : T[k]=t[j];M[k]=m[j];k+=1
        if k<40: continue
        T=T[:k];M=M[:k];o=np.argsort(T);T=T[o];M=M[o]
        q=np.median(M);s=1.4826*np.median(np.abs(M-q))
        s=max(s,.008)
        # nightly means
        nt=np.empty(k);nz=np.empty(k);nd=np.empty(k);N=0;j=0
        while j<k:
            j2=j;w=0.;x=0.
            while j2<k and T[j2]-T[j]<.5:
                x+=q-M[j2];w+=1;j2+=1
            nt[N]=T[j];nd[N]=x/w;nz[N]=x/w/s*np.sqrt(min(w,4.));N+=1;j=j2
        if N<30: continue
        # best run of nights with z>2 allowing isolated single misses
        best=0.;bi=-1;bj=-1;bl=0;st=-1;sm=0.;L=0;miss=0;last=-1
        for j in range(N):
            if nz[j]>2 and (last<0 or nt[j]-nt[last]<120):
                if st<0: st=j;sm=0.;L=0
                sm+=nz[j]**2;L+=1;miss=0;last=j
            else:
                if st>=0:
                    miss+=1
                    if nz[j]>2 or miss>1+L//8:
                        if sm>best: best=sm;bi=st;bj=last;bl=L
                        st=-1;last=-1
                        if nz[j]>2: st=j;sm=nz[j]**2;L=1;last=j;miss=0
        if st>=0 and sm>best: best=sm;bi=st;bj=last;bl=L
        if bl<5 or best<150: continue
        pk=0.
        for j in range(bi+1,bj):
            v=min(nd[j],max(nd[j-1],nd[j+1]))
            if v>pk: pk=v
        if pk<.12 or pk<4*s: continue
        d=nt[bj]-nt[bi]
        if d<4 or d>900: continue
        lo=nt[bi]-1.*d-5;hi=nt[bj]+1.*d+5;c=0;bad=0;ch=0.
        for j in range(N):
            if nt[j]<lo or nt[j]>hi:
                c+=1;ch+=min(nz[j]**2,25.)
                if abs(nz[j])>4.5: bad+=1
        if c<20: continue
        out[i,0]=N;out[i,1]=q;out[i,2]=s;out[i,3]=bl;out[i,4]=np.sqrt(best);out[i,5]=pk;out[i,6]=nt[bi];out[i,7]=nt[bj];out[i,8]=bad/c;out[i,9]=ch/c
def load(o,p,ex):
    f=RF(path(o,p),ex);P=pq.ParquetFile(f);md=P.metadata;rs=[]
    names=[md.schema.column(i).path for i in range(md.num_columns)]
    ix=[i for i,nm in enumerate(names) if nm in COL]
    for g in range(md.num_row_groups):
        for i in ix:
            c=md.row_group(g).column(i);a=c.dictionary_page_offset or c.data_page_offset;a=min(a,c.data_page_offset);rs.append((a,a+c.total_compressed_size))
    f.fetch(rs)
    return P,f.nb
def scan(o,p,ex,inject=None):
    T0=time.time();P,nbv=load(o,p,ex);T1=time.time()
    for rb in P.iter_batches(batch_size=12000,columns=COL,use_threads=False):
        lc=rb.column('lightcurve');H=[lc.field(k) for k in ('hmjd','mag','catflags')]
        off=np.asarray(H[0].offsets).astype(np.int64);v=[np.asarray(h.values) for h in H]
        oid,flt,ra,de=[np.asarray(rb.column(c)) for c in ('objectid','filterid','objra','objdec')]
        if inject is not None: v[1]=inject(off,v[0],v[1].copy(),flt,oid,ra,de)
        out=np.zeros((len(oid),10));stage1(off,*v,flt,out)
        yield dict(off=off,v=v,oid=oid,flt=flt,ra=ra,de=de,out=out,mb=nbv/1e6,tl=T1-T0)
@nb.njit(nogil=True)
def grid(T,F,sg,t1,t2,t0s,tes,u0s):
    bc=1e99;r0=0.;r1=0.;r2=0.;w=1/sg**2;n=len(T)
    for t0 in t0s:
        for te in tes:
            for u0 in u0s:
                sw=sa=sf=saa=saf=0.
                for i in range(n):
                    u=((T[i]-t0)/te)**2+u0*u0;A=(u+2)/np.sqrt(u*(u+4))-1
                    sw+=w[i];sa+=w[i]*A;sf+=w[i]*F[i];saa+=w[i]*A*A;saf+=w[i]*A*F[i]
                D=sw*saa-sa*sa
                if D<=0: continue
                b=(sw*saf-sa*sf)/D;a=(sf-b*sa)/sw
                if b<=0 or b>1.15*a: continue
                c=0.
                for i in range(n):
                    u=((T[i]-t0)/te)**2+u0*u0;A=(u+2)/np.sqrt(u*(u+4))-1
                    c+=min(((F[i]-a-b*A)/sg[i])**2,25.)
                if c<bc: bc=c;r0=t0;r1=te;r2=u0
    return bc,r0,r1,r2
from scipy.optimize import least_squares
def Am(T,t0,te,u0):
    u=((T-t0)/te)**2+u0*u0+1e-9;return (u+2)/np.sqrt(u*(u+4))-1
def lin(A,F,sg):
    w=1/sg**2;M=np.c_[np.ones(len(A)),A];c=np.linalg.lstsq(M*np.sqrt(w)[:,None],F*np.sqrt(w),rcond=None)[0]
    if c[1]>1.05*c[0] or c[1]<0:
        x=1+1.05*A if c[1]>0 else np.ones(len(A));a=(x*F*w).sum()/(x*x*w).sum();c=np.array([a,1.05*a if c[1]>0 else 0.])
    return c,(F-c[0]-c[1]*A)/sg
def prep(t,m,fl):
    k=(fl<32768)&(m>0);t=t[k];m=m[k];o=np.argsort(t);t=t[o];m=m[o].astype(float);return t,m
def flux(m,q,s):
    F=10**(-.4*(m-q));return F,np.maximum(.921*s,.012)*np.sqrt(np.maximum(F,.5))
def stage2(t,m,o):
    q,s,t1,t2=o[1],o[2],o[6],o[7];F,sg=flux(m,q,s);D=max(t2-t1,6.)
    bc,t0,te,u0=grid(t,F,sg,t1,t2,np.linspace(t1,t2,9),D*np.array([.12,.25,.4,.7,1.1,1.8,3.]),np.array([.03,.15,.4,.9]))
    if bc>1e98: return None
    c,z=lin(Am(t,t0,te,u0),F,sg)
    f=lambda p:lin(Am(t,p[0],np.exp(p[1]),p[2]),F,sg)[1]
    if np.median(np.abs(z))>1.5: return None
    try: r=least_squares(f,[t0,np.log(te),u0],loss='soft_l1',f_scale=2,x_scale=[2,.2,.1],bounds=([t1-D,0,0],[t2+D,7,1.8]),max_nfev=60)
    except Exception: return None
    t0,te,u0=r.x[0],np.exp(r.x[1]),r.x[2];A=Am(t,t0,te,u0);c,z=lin(A,F,sg)
    mod=(c[0]+c[1]*A)/c[0];w=mod>1.05
    if w.sum()<6 or c[1]<=0: return None
    z0=(F-np.median(F))/sg
    hi=mod>1+.3*(mod.max()-1)
    nt=np.unique(np.round(t[w])).size
    return dict(t0=t0,te=te,u0=u0,fs=c[1]/c[0],amp=2.5*np.log10(1+c[1]/c[0]*Am(np.array([t0]),t0,te,u0)[0]),ampobs=2.5*np.log10(mod.max()),cw=np.mean(np.minimum(z[w]**2,36)),co=np.mean(np.minimum(z[~w]**2,36)) if (~w).sum()>5 else 99,c0w=np.mean(z0[w]**2),dchi=(np.minimum(z0**2,400)-np.minimum(z**2,400)).sum(),nw=int(w.sum()),nn=nt,nl=int(np.unique(np.round(t[w&(t<t0)])).size),nr=int(np.unique(np.round(t[w&(t>t0)])).size),ztl=float(np.mean(z[w&(t<t0)])) if (w&(t<t0)).any() else 0.,ztr=float(np.mean(z[w&(t>t0)])) if (w&(t>t0)).any() else 0.,n=len(t),nhi=int(hi.sum()))
def process(o,p,ex,inject=None):
    T=time.time();R=[];I=dict(o=o,p=p,nr=0,ngood=0,n1=0)
    for d in scan(o,p,ex,inject):
        r,i=batch(d,o,p);R+=r
        for k in ('nr','ngood','n1'): I[k]+=i[k]
        I['mb']=d['mb'];I['tl']=d['tl']
    I['n2']=len(R);I['T']=time.time()-T;return R,I
def batch(d,o,p):
    O=d['out'];off=d['off'];v=d['v']
    ix=np.where((O[:,4]>0)&(O[:,8]<.05)&(O[:,9]<3))[0];R=[]
    for i in ix:
        a,b=off[i],off[i+1];t,m=prep(v[0][a:b],v[1][a:b],v[2][a:b]);r=stage2(t,m,O[i])
        if r is None: continue
        if r['cw']>5 or r['co']>3 or r['dchi']<150 or r['nl']<2 or r['nr']<2 or r['amp']<.1 or r['ampobs']<.15 or r['amp']>r['ampobs']+1.2 or r['te']>500 or r['u0']>1.45 or r['nn']<5: continue
        if r['cw']>.25*r['c0w']: continue
        r.update(oid=int(d['oid'][i]),ra=float(d['ra'][i]),dec=float(d['de'][i]),med=O[i,1],scat=O[i,2],run=O[i,3],t1=O[i,6],t2=O[i,7],o=o,p=p)
        # neighbours: same star in every filter/field
        cd=np.cos(np.radians(r['dec']));j=np.where((np.abs(d['de']-r['dec'])<1.2/3600)&(np.abs(d['ra']-r['ra'])*cd<1.2/3600))[0]
        L=[]
        for x in j:
            tt,mm=prep(v[0][off[x]:off[x+1]],v[1][off[x]:off[x+1]],v[2][off[x]:off[x+1]])
            if len(tt)<8: continue
            L.append((int(d['oid'][x]),int(d['flt'][x]),tt,mm))
        # achromatic test: same lens shape in every other curve
        for fl,nm in ((1,'g'),(2,'r'),(3,'i')):
            num=[];
            for q,fz,tt,mm in L:
                if fz!=fl or q==r['oid']: continue
                A=Am(tt,r['t0'],r['te'],r['u0']);w=A*r['fs']>.05
                if w.sum()<3 or (~w).sum()<8: continue
                q0=np.median(mm[~w]);s0=max(1.4826*np.median(np.abs(mm[~w]-q0)),.012);F,sg=flux(mm,q0,s0);c,z=lin(A,F,sg)
                num.append((2.5*np.log10(1+c[1]/c[0]*Am(np.array([r['t0']]),r['t0'],r['te'],r['u0'])[0]),w.sum(),np.mean(np.minimum(z[w]**2,36)),s0))
            if num:
                N=np.array(num);r['amp_'+nm]=np.average(N[:,0],weights=N[:,1]);r['nw_'+nm]=int(N[:,1].sum());r['cw_'+nm]=np.average(N[:,2],weights=N[:,1])
        ag=[r[k] for k,n in (('amp_g','nw_g'),('amp_r','nw_r'),('amp_i','nw_i')) if k in r and r[n]>=4]
        r['agree']=sum(abs(x-r['amp'])<.3*r['amp']+.05 for x in ag);r['nother']=len(ag)
        if len(ag) and r['agree']==0: r['lc']=None
        elif not len(ag) and (r['cw']>2.5 or r['nn']<8): r['lc']=None
        else: r['lc']=L
        R.append(r)
    return R,dict(o=o,p=p,nr=int((d['flt']==2).sum()),ngood=int(((d['flt']==2)&(np.diff(off)>=40)).sum()),n1=len(ix))
