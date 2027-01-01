"""Download TESS full-frame light curves (QLP, then TESS-SPOC) and look for single dips."""
import io,os,time,warnings,numpy as np,requests
from astropy.io import fits
warnings.filterwarnings('ignore')
S=requests.Session();S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=24,max_retries=2))
H='https://archive.stsci.edu/hlsps/'
def urls(tic,s):
    T=f'{int(tic):016d}';p='/'.join(T[i:i+4] for i in (0,4,8,12))
    return [f'{H}qlp/s{s:04d}/{p}/hlsp_qlp_tess_ffi_s{s:04d}-{T}_tess_v01_llc.fits',f'{H}tess-spoc/s{s:04d}/target/{p}/hlsp_tess-spoc_tess_phot_{T}-s{s:04d}_tess_v1_lc.fits']
def fetch(tic,s):
    st='none'
    for n,u in zip(('QLP','TSPOC'),urls(tic,s)):
        for i in range(3):
            try:
                r=S.get(u,timeout=40)
                if r.status_code==200: return n,r.content
                if r.status_code==404: break
                st=str(r.status_code)
            except Exception as e: st='fail'
            time.sleep(.5+i)
    return st,None
def parse(n,raw,keepflag=False):
    with fits.open(io.BytesIO(raw),memmap=False) as h:
        d=h[1].data; c='SAP_FLUX' if n=='QLP' else 'PDCSAP_FLUX'; t=np.asarray(d['TIME'],float); f=np.asarray(d[c],float); q=np.asarray(d['QUALITY']).astype(int)
        b=np.asarray(d['SAP_BKG'],float) if 'SAP_BKG' in d.names else np.zeros(len(t))
    ok=np.isfinite(t)&np.isfinite(f)&((q&~4096)==0 if not keepflag else True)&(f>0)
    return t[ok],f[ok]/np.median(f[ok]),b[ok]
BIN=1/48.
def binned(t,f,b):
    t0=t[0];i=((t-t0)/BIN).astype(int);n=i.max()+1;c=np.bincount(i,minlength=n)
    with np.errstate(all='ignore'): y=np.bincount(i,f,minlength=n)/c;bb=np.bincount(i,b,minlength=n)/c
    return t0+(np.arange(n)+.5)*BIN,y,bb
DUR=[2,3,4.5,6,8,12,16]
def scan(t,y,sign=1):
    n=len(y);g=np.isfinite(y);ig=np.flatnonzero(g);br=np.flatnonzero(np.diff(ig)>12);ed=np.zeros(n,bool)
    for a,b in zip(np.r_[ig[0],ig[br+1]],np.r_[ig[br],ig[-1]]): ed[a:a+10]=1;ed[max(0,b-9):b+1]=1
    use=g&~ed;cs=np.r_[0,np.cumsum(np.where(use,y,0))];cn=np.r_[0,np.cumsum(use)];wn=1.4826*np.nanmedian(np.abs(np.diff(y)))/2**.5;out=[]
    for h in DUR:
        w=int(round(h*2));side=max(12,w);gu=2;s=np.arange(side+gu,n-w-side-gu)
        if len(s)<50: continue
        def m(a,b): k=cn[b]-cn[a]; return (cs[b]-cs[a])/np.maximum(k,1),k
        i_,ni=m(s,s+w);l,nl=m(s-gu-side,s-gu);r,nr=m(s+w+gu,s+w+gu+side);ok=(ni>.7*w)&(nl>.4*side)&(nr>.4*side)
        if ok.sum()<50: continue
        dep=np.where(ok,sign*((l+r)/2-i_),np.nan);sd=max(1.4826*np.nanmedian(np.abs(dep-np.nanmedian(dep))),1.3*wn/w**.5,5e-5);sn=dep/sd
        for _ in range(3):
            if not np.isfinite(sn).any(): break
            k=np.nanargmax(sn);out.append((sn[k],dep[k],h,t[0]+(s[k]+w/2-.5)*BIN,abs(l[k]-r[k])/max(dep[k],1e-9)));sn[max(0,k-2*w):k+2*w]=np.nan
    out.sort(reverse=True);keep=[]
    for x in out:
        if all(abs(x[3]-z[3])>.5 for z in keep): keep.append(x)
    return keep[:3],wn
def job(a):
    tic,s=a
    try:
        n,raw=fetch(tic,s)
        if raw is None: return dict(tic=tic,s=s,src=n,ev=[])
        os.makedirs('lc',exist_ok=True)
        t,f,b=parse(n,raw)
        if len(t)<300: return dict(tic=tic,s=s,src='few',ev=[])
        np.savez_compressed(f'lc/{tic}_{s}.npz',t=t,f=f.astype('f4'),b=b.astype('f4'))
        tt,y,bb=binned(t,f,b);ev,wn=scan(tt,y);fl,_=scan(tt,y,-1)
        return dict(tic=tic,s=s,src=n,ev=ev,flip=fl[0][0] if fl else np.nan,wn=wn,t0=t[0],t1=t[-1])
    except Exception as e: return dict(tic=tic,s=s,src='err '+repr(e)[:60],ev=[])
