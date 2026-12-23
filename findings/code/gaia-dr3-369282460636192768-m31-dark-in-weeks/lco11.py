from phot11 import *
def one(a):
    r,RA,DE=a; p=CACHE+'/lco_'+r.basename+'.fits'
    if os.path.exists(p): return 1
    for k in range(3):
        try:
            b=requests.get(r.url,timeout=120).content; h=[x for x in fits.open(io.BytesIO(b)) if x.data is not None and x.data.ndim==2][0]; w=WCS(h.header); x,y=w.all_world2pix(RA,DE,0); pix=np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix)))*3600; n=int(200/pix)
            if not(20<x<h.data.shape[1]-20 and 20<y<h.data.shape[0]-20): return 0
            x0,x1,y0,y1=max(int(x)-n,0),int(x)+n,max(int(y)-n,0),int(y)+n
            c=np.array(h.data[y0:y1,x0:x1],np.float32); hd=w[y0:y1,x0:x1].to_header(relax=True); fits.writeto(p,c,hd,overwrite=True); return 1
        except Exception as e: err=repr(e)[:160]; time.sleep(1)
    return err
