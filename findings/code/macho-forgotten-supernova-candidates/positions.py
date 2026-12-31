"""final.py key... : corrected position of the new light, from the peak photograph tied to Gaia DR4"""
import sys,os,json,io,glob;exec(open(os.environ['CS_WORKDIR']+'/.cache/vet.py').read().split("def coords")[0])
import requests
def gaia(ra,de,r=27):
    f=CUT+f'g4_{ra:.4f}_{de:.4f}.csv'
    if not os.path.exists(f):
        t=requests.post('https://dc.g-vo.org/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT source_id,ra,dec,phot_g_mean_mag g FROM gaia.dr4lite WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{de},{r/3600}))"),timeout=80).text;open(f,'w').write(t)
    return pd.read_csv(f,dtype={"source_id":str})
def off(name,ra,de,obs,bd,G):
    z=np.load(CUT+f'{name}_{obs}.npz')[bd];im=np.nan_to_num(z,nan=np.nanmedian(z));im=im-np.median(im);s=ndi.gaussian_filter(im,1.2);mx=(s==ndi.maximum_filter(s,7))&(s>6*1.48*np.median(abs(s)));y,x=np.where(mx)
    c=[ndi.center_of_mass(np.clip(im[max(j-2,0):j+3,max(i-2,0):i+3],0,None)) for j,i in zip(y,x)];x=np.array([max(i-2,0)+q[1] for i,q in zip(x,c)]);y=np.array([max(j-2,0)+q[0] for j,q in zip(y,c)])
    e=-(x-40)*.628;n=(y-40)*.628;b=G.g<20.2;gx=(G.ra-ra)*np.cos(np.radians(de))*3600;gy=(G.dec-de)*3600;dx=(e[:,None]-gx[b].values).ravel();dn=(n[:,None]-gy[b].values).ravel()
    g=np.arange(-4,4.01,.2);H=np.array([[(np.hypot(dx-a,dn-c)<.7).sum() for c in g] for a in g]);i=np.unravel_index(H.argmax(),H.shape);w=np.hypot(dx-g[i[0]],dn-g[i[1]])<.8;return np.median(dx[w]),np.median(dn[w]),int(w.sum())
out={}
for name in sys.argv[1:]:
    u=json.load(open(CUT+f'vet_{name}.json'));G=gaia(u['ra'],u['de']);P=[]
    for bd in 'RB':
        c=u.get(bd)
        if not c or not np.isfinite(c['snr']) or c['snr']<4.3 or np.hypot(c['E'],c['N'])>4.6:continue
        try:o=off(name,u['ra'],u['de'],c['peak'],bd,G)
        except Exception as e:print(name,bd,repr(e)[:80]);continue
        if o[2]<2:continue
        P.append((c['E']-o[0],c['N']-o[1],c['snr'],bd,o[2],round(o[0],2),round(o[1],2)))
    if not P:print(name,'no position',u.get('R'),u.get('B'));continue
    w=np.array([min(p[2],30)**2 for p in P]);e=(w*[p[0] for p in P]).sum()/w.sum();n=(w*[p[1] for p in P]).sum()/w.sum()
    ra=u['ra']+e/3600/np.cos(np.radians(u['de']));de=u['de']+n/3600;G['d']=np.hypot((G.ra-ra)*np.cos(np.radians(de)),G.dec-de)*3600;g=G.sort_values('d').iloc[0]
    out[name]=dict(ra=ra,de=de,E=e,N=n,spread=float(np.hypot(P[0][0]-P[-1][0],P[0][1]-P[-1][1])) if len(P)>1 else None,snr=max(p[2] for p in P),gaia=g.source_id,gsep=float(g.d),gG=float(g.g));print(name,round(ra,5),round(de,5),[tuple(np.round(p[:3],2).tolist())+p[3:5] for p in P],'Gaia',g.source_id,round(g.d,2),round(g.g,1),flush=True)
json.dump(out,open(W+'/.cache/finalpos.json','w'),default=float)
