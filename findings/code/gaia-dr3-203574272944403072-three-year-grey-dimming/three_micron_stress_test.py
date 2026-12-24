"""Stress test of the 3 micron dip: refit every SPHEREx image six other ways.
variants: base; n1x0.6, n1x1.4 (close neighbours' assumed light scaled); none (neighbours left in); far (flat, not sloping, background); wide/shift: star's assumed place moved 1.5 arcsec N,S,E,W.
Also adds a known fake star (2 mJy, flat) at the first empty spot and measures it back."""
import pickle,sys,os,numpy as np,pandas as pd; sys.path.insert(0,os.getcwd())
from spherex_fit import *
def one(q,off=(0,0),sc=1.,flat=False,fake=0):
    ox,oy=q['oxy']; lam,bw=[float(v) for v in II[q['det']]([(oy+1,ox+1)])[0]]; w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2
    Q=list(PP); r0,d0=Q[0]; Q[0]=(ra+off[0]/3600/c,de+off[1]/3600)
    X,Y=w.all_world2pix([a for a,b in Q],[b for a,b in Q],0); T=[map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0) for x,y in zip(X,Y)]
    e=.5/3600; s=w.all_world2pix(ra+e/c,de,0); m=w.all_world2pix(ra,de+e,0); x0,y0=w.all_world2pix(ra,de,0); om=e*e*3600**2/abs((s[0]-x0)*(m[1]-y0)-(s[1]-y0)*(m[0]-x0))*2.350443e-11*1e9
    ok=~(((q['fl']&h3.BADB)!=0)|~np.isfinite(im)|~(q['var']>0))
    if (T[0]*~ok).sum()>.1*T[0].sum() or T[0].sum()<.9: return None
    if fake: im=im+T[len(P)]*fake/om
    A=np.array(T+([np.ones_like(im)] if flat else [np.ones_like(im),(xx-X[0])/8,(yy-Y[0])/8])); k=[0]+[i for i in range(4,len(A)) if i>=len(PP) or T[i][ok].sum()>.6]; sg=np.sqrt(q['var'])[ok]; M=(A[k][:,ok]/sg).T
    Yv=(im[ok]-sc*(T[1][ok]*mod(lam,f1)+T[2][ok]*mod(lam,f2)+T[3][ok]*mod(lam,f3))/om)/sg; co,*_=np.linalg.lstsq(M,Yv,rcond=None); r=Yv-M@co; dd=dict(zip(k,co*om)); return lam,dd[0],(r**2).sum(),dd.get(len(P),np.nan)
def jj(q):
    try:
        o={}
        for nm,kw in dict(base={},n06=dict(sc=.6),n14=dict(sc=1.4),none=dict(sc=0),flat=dict(flat=True),fake=dict(fake=2.),N=dict(off=(0,1.5)),S=dict(off=(0,-1.5)),E=dict(off=(1.5,0)),W=dict(off=(-1.5,0))).items():
            r=one(q,**kw)
            if r is None: return
            o['lam']=r[0]; o[nm]=r[1]; o['chi_'+nm]=r[2]; o['spot_'+nm]=r[3]
        o['mjd']=float(q['t0']); return o
    except Exception as ex: return
if __name__=='__main__':
    R=pickle.load(open(SX+'cut_aur21.pkl','rb'))
    with Pool(4) as po: F=[x for x in po.map(jj,[r for r in R if 'err' not in r],chunksize=10) if x]
    d=pd.DataFrame(F); d['year']=2000+(d.mjd-51544.5)/365.25; d.to_csv('three_micron_stress_test.csv',index=False); print(len(d))
