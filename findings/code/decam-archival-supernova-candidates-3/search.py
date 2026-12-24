
import io,math,os,time,random,numpy as np,pandas as pd,requests
from scipy.spatial import cKDTree
from concurrent.futures import ThreadPoolExecutor
W=os.environ['CS_WORKDIR']+'/.cache/'
def tap(q,tries=400,to=280):
    err='';t0=time.time()
    for k in range(tries):
        if time.time()-t0>3000: break
        try:
            if k%3==2:
                r=requests.post("https://datalab.noirlab.edu/tap/sync",timeout=to,data=dict(REQUEST="doQuery",LANG="ADQL",FORMAT="csv",QUERY=q))
            else: r=requests.get("https://datalab.noirlab.edu/query/query",params={'sql':q,'ofmt':'csv','async':'False'},headers={'X-DL-AuthToken':'anonymous.0.0.anon_access','X-DL-TimeoutRequest':str(to)},timeout=to+15)
            if r.status_code==200 and not r.text.lstrip().startswith("<") and ',' in r.text[:200].split(chr(10))[0]: return r.text
            e=r.text.strip()[:160]
        except requests.RequestException as x: e=repr(x)[:160]
        if e[:60]!=err[:60]: print('  busy:',e,round(time.time()-t0),flush=True)
        err=e; time.sleep(4+k%4)
    raise RuntimeError("couldn't check: "+err)
def get(name,q):
    p=W+name
    if not os.path.exists(p):
        t=time.time(); x=tap(q); open(p+'.t','w').write(x); os.rename(p+'.t',p); print(name,round(time.time()-t),'s',flush=True)
    return pd.read_csv(p,dtype={'objectid':str,'id':str})
def box(ra,dec,p,h):
    c=math.cos(math.radians(dec)); return f"{p}ra BETWEEN {ra-h/c} AND {ra+h/c} AND {p}dec BETWEEN {dec-h} AND {dec+h}"
def expo(n,ra,dec): return get(f'expo_{n}.csv',f"SELECT exposure,ra,dec,mjd,filter,exptime,depth95 FROM nsc_dr2.exposure WHERE {box(ra,dec,'',1.4)}")
def dots(n,ra,dec,h=.5): return get(f'dots_{n}.csv',"SELECT m.objectid,m.ra,m.dec,m.mjd,m.mag_auto,m.magerr_auto,m.filter,m.exposure,m.fwhm,m.class_star FROM nsc_dr2.object AS o JOIN nsc_dr2.meas AS m ON m.objectid=o.id "+f"WHERE {box(ra,dec,'o.',h)} AND o.ndet>=2 AND o.deltamjd<120")
def near(n,ra,dec,h=.51): return get(f'near_{n}.csv',f"SELECT id,ra,dec,gmag,rmag,class_star FROM nsc_dr2.object WHERE {box(ra,dec,'',h)} AND ndet>=3")
def season(m): # 1 July = day 181/182
    from astropy.time import Time
    d=Time(np.asarray(m),format='mjd').to_datetime(); return np.array([x.year if x.month>=7 else x.year-1 for x in d])
SN=[(54.27,-27.11),(54.27,-29.09),(52.65,-28.10),(7.87,-43.01),(9.50,-44.00),(42.82,0.),(41.19,-.99),(34.48,-4.93),(35.66,-6.41),(36.45,-4.60)]
def search(n,RA0,DEC0,h=.5):
    COS=math.cos(math.radians(DEC0))
    with ThreadPoolExecutor(2) as ex: a=ex.submit(dots,n,RA0,DEC0,h); b=ex.submit(expo,n,RA0,DEC0); c=ex.submit(near,n,RA0,DEC0,h+.01); D,E,N=a.result(),b.result(),c.result()
    flat=lambda ra,dec:np.c_[(np.asarray(ra)-RA0)*COS*3600,(np.asarray(dec)-DEC0)*3600]
    nxy,nmag=flat(N.ra,N.dec),N[['gmag','rmag']].min(axis=1).values; tree=cKDTree(nxy); ncs=N.class_star.values; nid=N.id.values
    er,ed,ef,eq,ee=E.ra.values,E.dec.values,E['filter'].values,E.depth95.values,E.exposure.values; em=np.floor(E.mjd.values-.67); rows=[]
    c0=[('objects with 2+ detections within 120 days',D.objectid.nunique())]
    _x=D.assign(_x=(D.ra-RA0)*COS*3600,_y=(D.dec-DEC0)*3600).groupby('objectid').agg(a=('_x','min'),b=('_x','max'),c=('_y','min'),d=('_y','max'),e=('exposure','nunique')); _ok=_x.index[(_x.e>=2)&(_x.b-_x.a<=.45)&(_x.d-_x.c<=.45)]; D_=D; D=D[D.objectid.isin(_ok)]
    for oid,g in D.groupby('objectid'):
        if g.exposure.nunique()<2 or np.ptp(flat(g.ra,g.dec),axis=0).max()>.45: continue
        ra,dec,band=g.ra.mean(),g.dec.mean(),g.groupby('filter').mag_auto.median()
        bm=np.array([band.get(f,99) for f in ef]); inside=np.hypot((ra-er)*COS,dec-ed)<.9; nt=set(np.floor(g.mjd-.67))
        ms=inside&~np.isin(ee,g.exposure.values)&(eq>bm+.5)&~np.isin(em,list(nt))
        p=flat([ra],[dec])[0]; nb=[(math.hypot(*(nxy[j]-p)),nmag[j],ncs[j]) for j in tree.query_ball_point(p,20) if nid[j]!=oid]
        cap=int(np.minimum(g.groupby(np.floor(g.mjd-.67)).size(),3).sum())
        rows.append(dict(id=oid,ra=ra,dec=dec,photos=g.exposure.nunique(),cap=cap,nights=len(nt),first=g.mjd.min(),last=g.mjd.max(),days=np.ptp(g.mjd),miss=int(ms.sum()),before=int((ms&(E.mjd.values<g.mjd.min())).sum()),after=int((ms&(E.mjd.values>g.mjd.max())).sum()),
          mags=' '.join(f'{k}{v:.2f}' for k,v in band.items()),mag=band.min(),err=g.magerr_auto.median(),star=g.class_star.median(),sharp=g.fwhm.min(),blend=any(d<1.3 for d,_,_ in nb),bright=any(m<17 for _,m,_ in nb),gal=min([d for d,m,c in nb if c<.45 and m<22.5 and d<8],default=np.nan)))
    R=pd.DataFrame(rows); cuts=c0+[('(a) still, 2+ photos',len(R))]
    for nm,k in [('(b) 2+ deeper photos on other nights miss it',R.miss>=2),('(c) not a piece of a neighbour',~R.blend),('(d) no bright star within 20 arcsec',~R.bright),('(e) as wide as starlight',R.sharp.between(.6,2.4)),('(f) well measured and star-like',(R.err<.2)&R.mag.between(15,22.9)&(R.star>.5))]:
        R=R[k.reindex(R.index)]; cuts.append((nm,len(R)))
    R['score']=2*R.gal.notna()+2*(R.nights>=2)+(R.cap>=3)+(R.star>.8)+(R.miss>=10)+(R.mag<22)
    return R.sort_values(['score','star'],ascending=False).reset_index(drop=True),cuts,D_,E,N
