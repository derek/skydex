# second telescope: CFHT photos of the star, same filter against same filter, tied to neighbours in the same photo
exec(open('v8lib.py').read()); import pickle,sys
R0,D0=11.255133,41.755671
IDS=dict(CaHK=[1942229,1942230,2006116,2006117,2007084,2007085,2237003,2237004,2514931,2514932,2539176,2539177,2541284,2541285,2772100,2772101,3253810,3253811],g=[2007428,2007429,2772107,2772108],u=[2166087,2176384,2772106,2772105],i=[2772110,2772111])
def cut_(o):
    u=f'https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync?ID=cadc:CFHT/{o}p.fits.fz&CIRCLE={R0}%20{D0}%200.022'
    return o,get(u,f'cf_{o}.fits',timeout=80,check=isfits)
def aper(a,x,y,r):
    # local version: only the small box round the star
    x0,y0=int(round(x)),int(round(y)); h=int(5*r)+2
    if x0-h<0 or y0-h<0 or x0+h>=a.shape[1] or y0+h>=a.shape[0]: return np.nan,np.nan
    s=a[y0-h:y0+h+1,x0-h:x0+h+1]; yy,xx=np.mgrid[y0-h:y0+h+1,x0-h:x0+h+1]; q=np.hypot(xx-x,yy-y); an=s[(q>2.5*r)&(q<4.5*r)]; bg=np.median(an); sd=1.4826*np.median(abs(an-bg)); w=q<r
    return (s[w]-bg).sum(), sd*np.sqrt(w.sum())
cs=pd.read_csv(CACHE+'/fstars_c2.csv')
def ap_(b,o):
    for h in fits.open(io.BytesIO(b)):
        if h.data is None or np.ndim(h.data)!=2: continue
        w=WCS(h.header); a=np.array(h.data,float); x0,y0=[float(v) for v in w.all_world2pix(R0,D0,0)]
        if not(15<x0<a.shape[1]-15 and 15<y0<a.shape[0]-15): continue
        a=np.where(np.isfinite(a),a,np.nanmedian(a)); X,Y=w.all_world2pix(cs.raMean.values,cs.decMean.values,0); pix=.187
        # small pointing offset from bright stars
        dx=[];dy=[]
        for i in np.where((cs.rMeanPSFMag>15.5)&(cs.rMeanPSFMag<20))[0]:
            xi,yi=int(round(X[i])),int(round(Y[i]))
            if not(12<xi<a.shape[1]-12 and 12<yi<a.shape[0]-12): continue
            s=gaussian_filter(a[yi-8:yi+9,xi-8:xi+9],1.2); s=s-np.median(s); k=np.unravel_index(s.argmax(),s.shape)
            if s.max()>8*1.48*np.median(abs(s-np.median(s)))+1e-9 and 1<k[0]<15 and 1<k[1]<15: dx.append(k[1]-8+xi-X[i]); dy.append(k[0]-8+yi-Y[i])
        ox,oy=(np.median(dx),np.median(dy)) if len(dx)>3 else (0,0); F=[]
        for i in range(len(cs)):
            f,e=aper(a,X[i]+ox,Y[i]+oy,1.0/pix); F.append((f,e))
        t=aper(a,x0+ox,y0+oy,1.0/pix); hd=h.header; g=np.linspace(-10,10,121); GX,GY=np.meshgrid(-g,g); xx,yy=w.all_world2pix(R0+GX/3600/math.cos(math.radians(D0)),D0+GY/3600,0)
        return dict(o=o,mjd=hd.get('MJD-OBS'),filt=hd.get('FILTER'),exp=hd.get('EXPTIME'),t=t,F=np.array(F),off=(round(float(ox),1),round(float(oy),1),len(dx)),tile=map_coordinates(a,[yy+oy,xx+ox],order=1))
    return None
if __name__=='__main__':
    with ThreadPoolExecutor(6) as ex: C=dict(ex.map(cut_,[o for v in IDS.values() for o in v]))
    OUT={}
    for f,v in IDS.items():
        L=[]
        for o in v:
            if C[o] is None: continue
            q=ap_(C[o],o)
            if q is None: print(o,'star not on a chip'); continue
            L.append(q)
        OUT[f]=L
    pickle.dump(OUT,open(CACHE+'/cfht_c2.pkl','wb'))
    for f,L in OUT.items():
        for q in L: print(f,q['o'],q['filt'],q['exp'],round(2000+(q['mjd']-51544.5)/365.25,2) if q['mjd'] else None,'raw %.0f +- %.0f'%q['t'],q['off'])
