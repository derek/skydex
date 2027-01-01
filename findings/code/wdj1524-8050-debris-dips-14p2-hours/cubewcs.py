import requests,re,io,json,numpy as np,pickle,time
from astropy.io import fits
from concurrent.futures import ThreadPoolExecutor
D='./data/'; S=requests.Session(); S.mount('https://',requests.adapters.HTTPAdapter(pool_maxsize=40)); B='https://stpubdata.s3.amazonaws.com/tess/public/mast/'
def rng(u,a,b):
    for i in range(4):
        try:
            r=S.get(u,headers={'Range':f'bytes={a}-{b-1}'},timeout=40)
            if r.status_code==206: return r.content
            if r.status_code in(403,404): return None
        except Exception: pass
        time.sleep(.5)
def hdr(u,o):
    b=b''
    while True:
        c=rng(u,o+len(b),o+len(b)+14400)
        if c is None: return None,0
        b+=c; 
        for i in range(0,len(b)//2880):
            k=b[i*2880:(i+1)*2880]
            if any(k[j:j+80]==b'END'+b' '*77 for j in range(0,2880,80)): return fits.Header.fromstring(b[:(i+1)*2880].decode('ascii','replace')),(i+1)*2880
def one(a):
    s,c,k=a; u=B+f'tess-s{s:04d}-{c}-{k}-cube.fits'; h0,n0=hdr(u,0)
    if h0 is None: return a,None
    h1,n1=hdr(u,n0); nf,nx,ny=h1['NAXIS2'],h1['NAXIS3'],h1['NAXIS4']; off=n0+n1; sz=8*nf*nx*ny; to=off+(sz+2879)//2880*2880
    h2,n2=hdr(u,to); w=h2['NAXIS1']; nr=h2['NAXIS2']; r=rng(u,to+n2+w*(nr//2),to+n2+w*(nr//2+1))
    return a,dict(nf=nf,nx=nx,ny=ny,off=off,toff=to+n2,w=w,nr=nr,h2=h2.tostring() if k==1 and c==1 else None,cols=[(h2[f'TTYPE{i}'],h2[f'TFORM{i}']) for i in range(1,h2['TFIELDS']+1)],row=r)
if __name__=='__main__':
    t=time.time(); J=[(s,c,k) for s in range(1,112) for c in(1,2,3,4) for k in(1,2,3,4)]; out={}
    with ThreadPoolExecutor(24) as e:
        for a,d in e.map(one,J): out[a]=d
    pickle.dump(out,open(D+'cubes.pkl','wb')); print(sum(v is not None for v in out.values()),len(J),round(time.time()-t))
