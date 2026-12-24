import sp2,numpy as np,pandas as pd; from sp2 import *
off=[(-25.2,-12.5),(-4.0,-24.8),(-13.3,22.3),(-27.7,9.5),(26.8,6.6)]; c=np.cos(np.radians(de)); SP=[(ra+x/3600/c,de+y/3600) for x,y in off]; PP=P+SP
def job(q):
    try:
        ox,oy=q['oxy']; lam=float(II[q['det']]([(oy+1,ox+1)])[0][0]); w=WCS(fits.Header.fromstring(q['hdr'])); im=q['img']-q['zodi']; ny,nx=im.shape; yy,xx=np.mgrid[:ny,:nx]; p=DT[q['det']]['psf'][q['j']]; p=p/p.sum()*25; n=(p.shape[0]-1)/2
        X,Y=w.all_world2pix([a for a,b in PP],[b for a,b in PP],0); T=[map_coordinates(p,[(yy-y)*5+n,(xx-x)*5+n],order=1,cval=0) for x,y in zip(X,Y)]
        e=.5/3600; s=w.all_world2pix(ra+e/c,de,0); m=w.all_world2pix(ra,de+e,0); om=e*e*3600**2/abs((s[0]-X[0])*(m[1]-Y[0])-(s[1]-Y[0])*(m[0]-X[0]))*2.350443e-11*1e9
        ok=~(((q['fl']&h3.BADB)!=0)|~np.isfinite(im)|~(q['var']>0))
        if (T[0]*~ok).sum()>.1*T[0].sum() or T[0].sum()<.9: return
        A=np.array(T+[np.ones_like(im),(xx-X[0])/8,(yy-Y[0])/8]); k=[0]+[i for i in range(2,len(A)) if i>=len(PP) or T[i][ok].sum()>.8]; S=np.sqrt(q['var'])[ok]
        co,*_=np.linalg.lstsq((A[k][:,ok]/S).T,(im[ok]-T[1][ok]*nbf(lam)/om)/S,rcond=None); d=dict(zip(k,co*om)); return dict(lam=lam,mjd=float(q['t0']),star=d[0],**{f'blank{i}':d.get(len(P)+i,np.nan) for i in range(5)})
    except Exception: return
if __name__=='__main__':
    with Pool(4) as po: F=[x for x in po.map(job,[r for r in R if 'err' not in r],chunksize=20) if x]
    d=pd.DataFrame(F); d['year']=2000+(d.mjd-51544.5)/365.25; d.to_csv('spherex_star_and_blanks.csv',index=False); print(len(d))
    q=lambda v:(round(v.median(),3),round(1.25*1.48*(v-v.median()).abs().median()/max(v.notna().sum(),1)**.5,3))
    for a,b in [(.75,.9),(.9,1.1),(1.1,1.3),(1.3,1.5),(1.5,1.7),(1.7,1.9),(1.9,2.1),(2.1,2.4),(2.4,2.6),(2.6,2.8),(2.8,3.),(3.,3.2),(3.2,3.4),(3.4,3.6),(3.6,3.82),(3.82,4),(4,4.2),(4.2,4.4),(4.4,4.5),(4.5,4.6),(4.6,4.7),(4.7,4.8),(4.8,4.9),(4.9,5.02)]:
        s=d[d.lam.between(a,b)]; print(f'{(a+b)/2:.2f} n{len(s)}',q(s.star),'25',q(s[s.year<2026.1].star),'26',q(s[s.year>2026.1].star),'blank',[q(s[f'blank{i}'])[0] for i in range(5)])
