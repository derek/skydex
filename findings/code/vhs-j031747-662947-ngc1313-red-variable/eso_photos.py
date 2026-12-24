
import sys; sys.path.insert(0,'.cache'); import scene16; from scene16 import *; import subprocess
from astropy.wcs.utils import fit_wcs_from_points; from astropy.coordinates import SkyCoord; from scipy.ndimage import maximum_filter,gaussian_filter,median_filter,uniform_filter
O='.cache/eso/'; os.makedirs(O,exist_ok=True); BG={'R#608':'r','R_SPECIAL':'r','R_BESS':'r','V_BESS':'V','V#606':'V','I_BESS':'i','z_GUNN':'z','r_SDSS':'r','i_SDSS':'i','g_SDSS':'g'}
cat['V']=cat.g-.59*cat.gr-.01; cat.loc[cat.hst.notna(),'V']=22.95
def solve(im,w):
    ny,nx=im.shape; px=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; g=np.nan_to_num(im,nan=np.nanmedian(im)); s=gaussian_filter(g,1.2); s=s-uniform_filter(s,int(12/px)); sd=1.4826*np.median(abs(s-np.median(s))); pk=(s==maximum_filter(s,int(2/px)*2+1))&(s>8*sd); y,x=np.where(pk); f=s[y,x]; k=np.argsort(-f)[:900]; x,y=x[k],y[k]
    c=cat[(cat.mr<20.8)]; cx,cy=w.all_world2pix(c.ra.values,c.dec.values,0); ok=(cx>-60/px)&(cy>-60/px)&(cx<nx+60/px)&(cy<ny+60/px); c=c[ok]; cx,cy=cx[ok],cy[ok]
    dx=(x[:,None]-cx[None]).ravel()*px; dy=(y[:,None]-cy[None]).ravel()*px; m=(abs(dx)<60)&(abs(dy)<60); H,xe,ye=np.histogram2d(dx[m],dy[m],bins=np.arange(-60,60.1,1.)); H=uniform_filter(H,3)*9; i,j=np.unravel_index(H.argmax(),H.shape); sx,sy=(xe[i]+.5)/px,(ye[j]+.5)/px; best=H.max(); H[max(i-3,0):i+4,max(j-3,0):j+4]=0; second=H.max()
    T=cKDTree(np.c_[x,y]); P=np.c_[cx+sx,cy+sy]
    for r in (3,2,1,.6,.5):
        d,q=T.query(P,distance_upper_bound=r/px); a=np.isfinite(d)
        if a.sum()<8: return None,(int(a.sum()),best,second)
        A=np.c_[np.ones(a.sum()),cx[a],cy[a]]; X,*_=np.linalg.lstsq(A,np.c_[x[q[a]],y[q[a]]],rcond=None); P=np.c_[np.ones(len(cx)),cx,cy]@X
    xs,ys=x[q[a]].astype(float),y[q[a]].astype(float); ww=fit_wcs_from_points((xs,ys),SkyCoord(c.ra.values[a],c.dec.values[a],unit='deg'),projection='TAN',sip_degree=None); return ww,(int(a.sum()),float(best),float(second),round(float(np.median(d[a])*px),2))
def run(a):
    dp,flt=a; b=BG[flt]; p=O+dp.replace(':','')+'.npz'; t=time.time()
    try:
        if os.path.exists(p): z=np.load(p,allow_pickle=True); im=z['im']; w=WCS(fits.Header.fromstring(str(z['h']))); info='cached'
        else:
            f=O+dp.replace(':','')+'.fits.Z'
            if os.path.exists(f[:-2]): f=f[:-2]
            elif subprocess.run(['curl','-sS','-m','420','-o',f,f'https://dataportal.eso.org/dataPortal/file/{dp}']).returncode: return dp,flt,'download failed'
            if f.endswith('.Z') and open(f,'rb').read(2)==b'\x1f\x9d' or open(f,'rb').read(2)==b'\x1f\x8b': subprocess.run(['gzip','-dfq',f]); f=f[:-2]
            got=None
            with fits.open(f,memmap=False,ignore_missing_simple=True) as H:
                for q in H:
                    if q.header.get('NAXIS')!=2 or 'CRVAL1' not in q.header: got=got or ('hdr',q.header.get('NAXIS'),len(H)); continue
                    w=WCS(q.header); x,y=w.wcs_world2pix(RA,DE,0); px=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; ny,nx=q.shape
                    if -40/px<x<nx+40/px and -40/px<y<ny+40/px:
                        im=np.array(q.data,float); 
                        ww,info=solve(im,w)
                        if ww is None: got=got or ('nosolve',info); continue
                        x,y=ww.all_world2pix(RA,DE,0)
                        if 25<x<nx-25 and 25<y<ny-25 and np.std(im[int(y)-20:int(y)+20,int(x)-20:int(x)+20])>0: got=(im,ww,info,float(q.header.get('EXPTIME',H[0].header.get('EXPTIME',0)))); break
                        got=got or ('off chip',float(x),float(y),nx,ny,info)
            os.remove(f)
            if got is None or isinstance(got[0],str): return dp,flt,str(got)
            im,w,info,_=got; np.savez_compressed(p,im=im.astype('f4'),h=w.to_header_string())
        lco16.ISO=20.0; s=psfphot(im,w,cat,T,b)
        return dp,flt,info,s,round(time.time()-t)
    except Exception as x: return dp,flt,repr(x)[:300]
def show(r):
    if len(r)<4 or r[3] is None: return str(r)
    v={a:(x,s) for a,x,s in r[3][0]}; m=r[3][1]; c=[v[k][0]/10**(-.4*(cat[BG[r[1]]][int(k[3:])]-22.5)) for k in v if k[:3]=='ctl']
    return f"{r[0]} {r[1]} star {v['star'][0]:.2f}+-{v['star'][1]:.2f} nbr {v['nbr'][0]:.2f}+-{v['nbr'][1]:.2f} ctl {np.nanmedian(c):.2f} sd {1.4826*np.nanmedian(abs(np.array(c)-np.nanmedian(c))):.2f} n{len(c)} fw {m['fwhm']:.2f} sc {m['scat']:.2f} {r[2]} {r[4]}s" if 'star' in v else str((r[0],r[1],r[2],'no star value',m))
if __name__=='__main__':
    e=pd.read_pickle('.cache/esoraw1313.pkl'); W=[(d,f) for d,f in [x.split('|') for x in sys.argv[2:]]] ; J=[]
    for d,f in W: J+=[(r,f) for r in sorted(e[(e.dp_id.str.contains(d))&(e.filter_path==f)&e.dp_tech.fillna('').str.contains('IMAGE')].dp_id)[:int(sys.argv[1])]]
    print(J,flush=True)
    with ThreadPoolExecutor(2) as ex:
        R=[]
        for r in ex.map(run,J): R.append(r); print(show(r),flush=True)
    pickle.dump(R,open('.cache/eso/res_'+W[0][0].replace('.','_')+'.pkl','wb'))
