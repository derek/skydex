def patch(n): return tuple(map(float,open(W+f'P_{n}.txt').read().split()[1:]))

def chipcut(R,D,E,mg=25):
    """(g): a miss counts only if the spot was on a working chip; drop lights always on the same chip pixels (camera fault) or always on half-dead chip 31"""
    if not len(R): return R.assign(gm=0,gb=0,ga=0,px=0.)
    ex=E.set_index('exposure'); ex=ex[~ex.index.duplicated()]; G=D[D.objectid.isin(R.id)].groupby('objectid')
    era,ede,emj,ef,eq,enm=E.ra.values,E.dec.values,E.mjd.values,E['filter'].values,E.depth95.values,E.exposure.values; en=np.floor(emj-.67); out=[]
    for z in R.itertuples():
        g=G.get_group(z.id); band=g.groupby('filter').mag_auto.median(); nt=set(np.floor(g.mjd-.67)); cc=math.cos(math.radians(z.dec))
        c=(np.hypot((z.ra-era)*cc,z.dec-ede)<1.15)&~np.isin(enm,g.exposure.values)&(eq>np.array([band.get(f,99) for f in ef])+.5)&~np.isin(en,list(nt))
        k=[i for i in np.flatnonzero(c) if find(z.ra,z.dec,era[i],ede[i],emj[i],mg)]
        q=[find(z.ra,z.dec,ex.ra[e],ex.dec[e],ex.mjd[e],-40) for e in g.exposure if e in ex.index]; q=[t for t in q if t]
        one=len({t[1] for t in q})==1; sp=max(np.ptp([t[2] for t in q]),np.ptp([t[3] for t in q])) if one else 9999
        bad=one and (sp<5 or q[0][1]==31)
        out.append((len(k),len({en[i] for i in k if emj[i]<z.first}),len({en[i] for i in k if emj[i]>z.last}),0 if bad else sp))
    R=R.copy(); R[['gm','gb','ga','px']]=np.array(out,float); return R[(R.gm>=2)&(R.px>0)]
def full(n,D=None,E=None,N=None):
    p=patch(n)
    if D is None: r,c,D,E,N=boom.search(n,*p)
    else: r,c,*_=search_with(D,E,N,p)
    u=uonly(D,r); r=r[~u]; c=c+[('not seen in u light only',len(r))]; r=chipcut(r,D,E); c=c+[('(g) misses on working chips, not one camera spot',len(r))]
    return r.sort_values(['score','star'],ascending=False).reset_index(drop=True),c,D,E,N
