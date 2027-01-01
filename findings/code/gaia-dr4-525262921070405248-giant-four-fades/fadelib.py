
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
def load(o,p,ex):
    f=RF(path(o,p),ex);P=pq.ParquetFile(f);md=P.metadata;rs=[]
    names=[md.schema.column(i).path for i in range(md.num_columns)]
    ix=[i for i,nm in enumerate(names) if nm in COL]
    for g in range(md.num_row_groups):
        for i in ix:
            c=md.row_group(g).column(i);a=c.dictionary_page_offset or c.data_page_offset;a=min(a,c.data_page_offset);rs.append((a,a+c.total_compressed_size))
    f.fetch(rs)
    return P,f.nb

@nb.njit(nogil=True)
def fade1(off,t,m,fl,flt,out):
    """steady star (bright level q, scatter s) with at least one lasting fade"""
    for i in range(len(off)-1):
        a,b=off[i],off[i+1]
        if flt[i]!=2 or b-a<60: continue
        T=np.empty(b-a);M=np.empty(b-a);k=0
        for j in range(a,b):
            if fl[j]<32768 and m[j]>0: T[k]=t[j];M[k]=m[j];k+=1
        if k<60: continue
        T=T[:k];M=M[:k];o=np.argsort(T);T=T[o];M=M[o]
        p5,p25=np.percentile(M,np.array([5.,25.]))
        s=max((p25-p5)/.971,.008);q=p25+.674*s
        if q>17.3 or q<12.6 or s>.05: continue
        nt=np.empty(k);nd=np.empty(k);N=0;j=0
        while j<k:
            j2=j
            while j2<k and T[j2]-T[j]<.5: j2+=1
            nt[N]=T[j];nd[N]=np.median(M[j:j2])-q;N+=1;j=j2
        if N<40: continue
        th=max(.15,5*s)
        nb_=0;bL=0;bt1=0.;bt2=0.;bdep=0.;inrun=0;lone=0;j=0;brt=0;best=0.
        while j<N:
            if nd[j]<-max(.12,5*s): brt+=1
            if nd[j]<=th: j+=1;continue
            e=j;L=1;jj=j+1;miss=0
            while jj<N and nt[jj]-nt[e]<200:
                if nd[jj]>.5*th: 
                    e=jj;L+=1;miss=0
                else:
                    miss+=1
                    if miss>1: break
                jj+=1
            if L>=5 and nt[e]-nt[j]>=8:
                x=np.sort(nd[j:e+1]);dep=x[-3]
                nb_+=1;inrun+=L
                sc=dep*np.sqrt(L)
                if dep>=.25 and sc>best: best=sc;bL=L;bt1=nt[j];bt2=nt[e];bdep=dep
            else: lone+=L
            j=e+1
        if best==0: continue
        out[i,0]=N;out[i,1]=q;out[i,2]=s;out[i,3]=bL;out[i,4]=bdep;out[i,5]=bt1;out[i,6]=bt2;out[i,7]=nb_;out[i,8]=inrun;out[i,9]=lone;out[i,10]=brt
def prep(t,m,fl):
    k=(fl<32768)&(m>0);t=t[k];m=m[k];o=np.argsort(t);return t[o],m[o].astype(float)
def process(o,p,ex):
    T0=time.time();P,nbv=load(o,p,ex);T1=time.time();R=[];I=dict(o=int(o),p=int(p),nr=0,nsteady=0)
    for rb in P.iter_batches(batch_size=12000,columns=COL,use_threads=False):
        lc=rb.column('lightcurve');H=[lc.field(k) for k in ('hmjd','mag','catflags')]
        off=np.asarray(H[0].offsets).astype(np.int64);v=[np.asarray(h.values) for h in H]
        oid,flt,ra,de=[np.asarray(rb.column(c)) for c in ('objectid','filterid','objra','objdec')]
        out=np.zeros((len(oid),11));fade1(off,*v,flt,out);I['nr']+=int(((flt==2)&(np.diff(off)>=60)).sum())
        for i in np.where((out[:,0]>0)&(out[:,9]<=.03*out[:,0]+1)&(out[:,10]<=.02*out[:,0]+1)&(out[:,7]<=12))[0]:
            cd=np.cos(np.radians(de[i]));j=np.where((np.abs(de-de[i])<1.2/3600)&(np.abs(ra-ra[i])*cd<1.2/3600))[0];L=[]
            for x in j:
                tt,mm=prep(v[0][off[x]:off[x+1]],v[1][off[x]:off[x+1]],v[2][off[x]:off[x+1]])
                if len(tt)>4: L.append((int(oid[x]),int(flt[x]),tt,mm))
            R.append(dict(zip('N q s L dep t1 t2 nruns inrun lone brt'.split(),out[i]))|dict(oid=int(oid[i]),ra=float(ra[i]),dec=float(de[i]),o=int(o),p=int(p),lc=L))
    I.update(mb=nbv/1e6,tl=T1-T0,T=time.time()-T0,n=len(R));return R,I
