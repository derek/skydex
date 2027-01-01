# Brightness of the star at 2.2 um on 21 December 2001, from nine raw UKIRT/UFTI frames (CADC), calibrated on 2MASS stars in the same frames
# needs 2mass.csv with columns ra,dec,K (VizieR II/246, 100 arcsec around the star)
import numpy as np,pandas as pd,requests
from scipy.ndimage import gaussian_filter
ra,de,px=86.703506,25.070009,.0909
BRIGHT=(86.714702,25.063217)   # IRAS 05437+2502, the brightest star in every frame, and its pixel in each frame
ORI={81:(391,483),82:(609,474),83:(622,267),84:(404,254),85:(174,239),86:(159,457),87:(145,698),88:(410,713),89:(628,726)}
F={i:np.frombuffer(requests.get(f'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/raven/files/cadc:UKIRT/f20011221_{i:05d}.sdf',timeout=60).content[2048:2048+4194304],'>f4').reshape(1024,1024).astype(float) for i in ORI}
flat=np.median(np.stack([f/np.median(f) for f in F.values()]),0); flat[(flat<.5)|(flat>1.5)|~np.isfinite(flat)]=np.nan
def flux(im,x,y,r=14,a=(22,34)):
    xi,yi=int(round(x)),int(round(y))
    if not(40<xi<983 and 40<yi<983): return np.nan
    s=im[yi-38:yi+39,xi-38:xi+39]; Y,X=np.mgrid[-38:39,-38:39]; g=gaussian_filter(np.nan_to_num(s),2); g[np.hypot(X,Y)>10]=-1e9; j,k=np.unravel_index(g.argmax(),g.shape); d=np.hypot(X-k+38,Y-j+38); return np.nansum(s[d<r]-np.nanmedian(s[(d>a[0])&(d<a[1])]))
M=pd.read_csv('2mass.csv'); off=lambda a,d:(-(a-BRIGHT[0])*np.cos(np.radians(25.07))*3600/px,(d-BRIGHT[1])*3600/px); R=[]
for i,(x0,y0) in ORI.items():
    im=(F[i]/np.median(F[i])/flat-1)*np.median(F[i]); z=[k+2.5*np.log10(flux(im,x0+off(a,d)[0],y0+off(a,d)[1])) for a,d,k in zip(M.ra,M.dec,M.K) if 11<k<14.3]; zp=np.nanmedian(z); f=flux(im,x0+off(ra,de)[0],y0+off(ra,de)[1])
    if f>0: R.append(zp-2.5*np.log10(f)); print(i,round(zp,2),round(R[-1],2))
print('K =',round(np.median(R),2),'+-',round(np.std(R),2),'from',len(R),'frames; 2MASS in December 1997: 12.98')
