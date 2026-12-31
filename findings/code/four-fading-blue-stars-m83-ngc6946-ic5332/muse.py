
import urllib.request,numpy as np,pickle,time,sys
from astropy.io import fits
from astropy.wcs import WCS
import warnings; warnings.filterwarnings('ignore')
r=urllib.request.urlopen('https://dataportal.eso.org/dataPortal/file/ADP.2017-05-24T19:54:10.563',timeout=120)
def rd(n):
    b=bytearray()
    while len(b)<n:
        c=r.read(min(n-len(b),1<<22))
        if not c: raise EOFError(len(b))
        b+=c
    return bytes(b)
def hd():
    s=b''
    while True:
        s+=rd(2880)
        if any(s[i:i+80].rstrip()==b'END' for i in range(len(s)-2880,len(s),80)): return fits.Header.fromstring(s.decode('latin1'))
h0=hd(); h=hd(); pickle.dump((h0,h),open('.cache/muse_h.pkl','wb')); nx,ny,nz=h['NAXIS1'],h['NAXIS2'],h['NAXIS3']; print(nx,ny,nz,h.get('CTYPE3'),h.get('CRVAL3'),h.get('CD3_3'),h.get('BUNIT'),h0.get('DATE-OBS'),flush=True)
w=WCS(h).celestial; T={'M83a':(204.283603,-29.909865),'M83b':(204.264081,-29.910516)}; P={k:tuple(int(round(float(v))) for v in w.all_world2pix(*p,0)) for k,p in T.items()}; print(P,flush=True)
box={k:np.zeros((nz,60,60),'f4') for k in T}; white=np.zeros((ny,nx)); t=time.time()
for z in range(nz):
    a=np.frombuffer(rd(nx*ny*4),'>f4').reshape(ny,nx)
    for k,(x,y) in P.items():
        s=a[max(y-30,0):y+30,max(x-30,0):x+30]; box[k][z,:s.shape[0],:s.shape[1]]=s
    if z%20==0: white+=np.nan_to_num(a)
    if z%200==0: print(z,round(time.time()-t),flush=True); 
    if z%400==399: pickle.dump((h,P,box,white,z),open('.cache/muse_box.pkl','wb'))
pickle.dump((h,P,box,white,nz),open('.cache/muse_box.pkl','wb')); print('MUSEDONE')
