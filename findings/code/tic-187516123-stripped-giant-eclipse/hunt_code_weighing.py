#!/usr/bin/env python3
# Claude Science — the python cells of one conversation, exported 2026-12-22 23:43 UTC
# assembled by Claude Science from its record of each cell (the cell's code as read back after it ran) — the code that RAN, nothing re-derived but for ACCOUNT-ID-REMOVED, which stands for an account's folder in a path, and for a cell marked kept, which stands indented inside try/except and ends with the statement that failed; run it top to bottom in one interpreter

# ── cell 1 · run_brrb0cyq3dj3xsbz4gd0hkcwtq · succeeded ─────────────────────────────────────────────

import io,re,json,time,os,threading,urllib.parse,requests,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
pd.set_option('display.width',250,'display.max_columns',50,'display.max_rows',300)
C=os.environ['CS_WORKDIR']+'/.cache/f3';os.makedirs(C,exist_ok=True)
P2='/mnt/project-files/fade-hunt-2/all_171_stars_checked.csv';P1='/mnt/project-files/fade-hunt/all_391_stars_checked.csv'
k2=pd.read_csv(P2);k1=pd.read_csv(P1)
L=[3058138794907540480,2917199000712697088,4066630930346466176]
print(k2[k2.source_id.isin(L)].T.to_string())
print(k2.sort_values('ztf_deepest',ascending=False).head(45)[['source_id','ra','dec','g','cls','n','rng','skew','abbe','vsx','ztf_nights','ztf_deepest','ztf_nights_fainter_0p3']].to_string())
A='https://gea.esac.esa.int/tap-server/tap/async'
def asub(q):
    for i in range(4):
        try:
            r=requests.post(A,data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',PHASE='RUN',QUERY=q),timeout=30,allow_redirects=False)
            if r.headers.get('location'): return r.headers['location']
            e=(r.status_code,r.text[-200:])
        except Exception as x: e=repr(x)[:100]
        time.sleep(4)
    return e
V="v.source_id,v.num_selected_g_fov as n,v.range_mag_g_fov as rng,v.trimmed_range_mag_g_fov as trng,v.skewness_mag_g_fov as skew,v.std_dev_mag_g_fov as sd,v.iqr_mag_g_fov as iqr,v.median_mag_g_fov as med,v.median_mag_bp as mbp,v.median_mag_rp as mrp,v.max_mag_g_fov as mx,v.abbe_mag_g_fov as abbe,v.pearson_mag_g_rp as pgr,v.in_vari_eclipsing_binary as eb,v.in_vari_rrlyrae as rr,v.in_vari_yso as yso,v.in_vari_agn as agn,v.in_vari_microlensing as ml"
S=6917529027641081856//8
with ThreadPoolExecutor(8) as ex: jobs=list(ex.map(asub,[f"select {V} from gaiadr4.vari_summary v where v.source_id between {i*S} and {(i+1)*S-1} and v.range_mag_g_fov>0.25 and v.skewness_mag_g_fov>0.5 and v.median_mag_g_fov between 13 and 16.2 and v.median_mag_bp-v.median_mag_rp between 0.65 and 1.05" for i in range(8)]))
print(jobs)

# ── cell 2 · run_7nx4xbd1jg5dakwf9q5c5ppmpf · succeeded ─────────────────────────────────────────────

def fetch(u):
    for k in range(8):
        try:
            r=requests.get(u+'/results/result',timeout=25)
            if r.status_code==200: return pd.read_csv(io.StringIO(r.text))
            e=r.status_code
        except Exception as x: e=type(x).__name__
        time.sleep(4)
    return e
def snad(sid,ra,de):
    f=f'{C}/snad_{sid}.json'
    if not os.path.exists(f):
        for i in range(3):
            try:
                r=requests.get(f'https://db.ztf.snad.space/api/v3/data/latest/circle/full/json?ra={ra}&dec={de}&radius_arcsec=2',timeout=30)
                if r.status_code==200: open(f,'w').write(r.text);return True
            except Exception as e: pass
            time.sleep(1)
        return False
    return True
def load(sid):
    j=json.load(open(f'{C}/snad_{sid}.json'));o=[]
    for oid,q in j.items():
        x=pd.DataFrame(q['lc'])
        if len(x)<10: continue
        if 'catflags' in x: x=x[x.catflags==0]
        o.append(x.assign(oid=oid,filt=q['meta']['filter'],d=x.mag-x.mag.median()))
    return pd.concat(o).sort_values('mjd') if o else None
def ep(sid):
    f=f'{C}/ep_{sid}.csv'
    if not os.path.exists(f):
        r=requests.get('https://gea.esac.esa.int/data-server/data?'+urllib.parse.urlencode(dict(RETRIEVAL_TYPE='EPOCH_PHOTOMETRY',ID=f'Gaia DR4 {sid}',RELEASE='Gaia DR4',FORMAT='csv',VALID_DATA='false')),timeout=45)
        if r.status_code!=200: return None
        open(f,'wb').write(r.content)
    x=pd.read_csv(f);x['mjd']=x.g_obs_time+2455197.5-2400000.5;return x.sort_values('mjd')
ex=ThreadPoolExecutor(12)
F=[ex.submit(fetch,j) for j in jobs]
Lk=k2[k2.source_id.isin(L)]
S_=[ex.submit(snad,r.source_id,r.ra,r.dec) for r in Lk.itertuples()]
E_=[ex.submit(ep,s) for s in L]
[f.result() for f in S_]
def tryr(f):
    try:return f.result()
    except Exception as e:return repr(e)[:100]
E_=[tryr(f) for f in E_]
for s,e in zip(L,E_):
    x=load(s);n=x.groupby([np.floor(x.mjd),'filt']).d.median().reset_index()
    print('\n',s,'ZTF deep:',' '.join(f"{a:.0f}{b[-1]}:{c:.2f}" for a,b,c in n[n.d>.2].values))
    if isinstance(e,pd.DataFrame): 
        m=e.g_mag.median();q=e[(e.g_mag-m>.1)];print('Gaia deep:',' '.join(f"{a:.2f}:{c:.2f}" for a,c in zip(q.mjd,q.g_mag-m)), 'span',e.mjd.min(),e.mjd.max())
    else: print(e)
P=[f.result() for f in F];print([len(p) if isinstance(p,pd.DataFrame) else p for p in P])

# ── cell 3 · run_c6ead39jbr1sbwsypm2be9tesv · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    T=L[0];x=load(T);g_=ep(T)
    print(x.groupby('filt').agg(n=('mjd','size'),med=('mag','median'),a=('mjd','min'),b=('mjd','max'),sd=('d',lambda d:1.48*(d-d.median()).abs().median())))
    tz=x.mjd.values; dz=x.d.values; fz=x.filt.values
    gg=g_.dropna(subset=['g_mag']); tg=gg.mjd.values; dg=(gg.g_mag-gg.g_mag.median()).values
    t=np.r_[tz,tg]; deep=np.r_[np.where(fz=='zg',dz>.3,dz>.25),dg>.3]; ok=np.r_[np.abs(dz)<.1,np.abs(dg)<.05]
    P=np.arange(5,400,0.0);
except Exception:
    __import__("builtins").print("cell 3 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 4 · run_7kxr5ndtnwaf1v575swjsjwepb · succeeded ─────────────────────────────────────────────

f=np.arange(1/400,1/5,1/4000/60); best=[]
td=t[deep]; tn=t[ok]
for fr in f:
    ph=(td*fr)%1; s=np.sort(ph); gap=np.diff(np.r_[s,s[0]+1]); i=gap.argmax(); w=1-gap[i]
    if w>.15: continue
    st=s[(i+1)%len(s)]; c=((((tn*fr)-st)%1)<w).sum(); best.append((c,w/fr,1/fr,st))
best.sort(key=lambda q:(q[0],q[1])); print(len(f),len(best)); print([tuple(np.round(b,4)) for b in best[:12]])
P0=best[0][2]; 
def fold(P0,st): return ((t/P0-st+.5)%1-.5)*P0
u=fold(P0,best[0][3]); fl=np.r_[fz,['G']*len(tg)]; dd=np.r_[dz,dg]
q=np.abs(u-1)<4; o=np.argsort(u[q]); print(' '.join(f"{a:.2f}/{b}/{c:.2f}" for a,b,c in zip(u[q][o],fl[q][o],dd[q][o])))
W={'w':"wise"}
print(k2.columns.tolist())

# ── cell 5 · run_gjj6aa528qzjcxknr34ddmq5a5 · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    def fetch2(i):
        q=f"select {V} from gaiadr4.vari_summary v where v.source_id between {i*S} and {(i+1)*S-1}"
        return fetch(jobs[i])
    P=list(ex.map(fetch2,range(8)))
    v4=pd.concat([p for p in P if isinstance(p,pd.DataFrame)]); print([len(p) if isinstance(p,pd.DataFrame) else p for p in P],len(v4)); v4.to_csv(C+'/v4.csv',index=False)
    b=lambda s:s.astype(str).str.lower()=='true'
    seen=set(k1.gaia_dr3)|set(k2.source_id)
    w=v4[~b(v4.eb)&~b(v4.agn)&~b(v4.rr)&~v4.source_id.isin(seen)&(v4.pgr>.8)&(v4.n>=15)]
    print(len(w)); A_=w[(w.abbe<.35)&(w.trng>.2)]; B_=w[(w.skew>2.5)&(w.rng>.4)&(w.abbe<.6)]; print(len(A_),len(B_))
except Exception:
    __import__("builtins").print("cell 5 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 6 · run_pc9bn3dnc09cpsfsc98s0qmh23 · succeeded ─────────────────────────────────────────────

A_=w[(w['abbe']<.35)&(w.trng>.25)]; B_=w[(w['skew']>2.5)&(w.rng>.4)&(w['abbe']<.6)]; print(len(A_),len(B_))
cand=pd.concat([A_.assign(why='slow'),B_.assign(why='rare deep')]).drop_duplicates('source_id'); print(len(cand))
RA,DE=110.53038,-6.069539
def viz(src='',rs=3,extra=''):
    return requests.get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source={src}&-c={RA:.6f}{DE:+.6f}&-c.rs={rs}&-out.max=60{extra}',timeout=70).text
def esa(q):
    for i in range(3):
        try:
            r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=40)
            if r.status_code==200: return pd.read_csv(io.StringIO(r.text))
            e=r.text[-200:]
        except Exception as x:e=repr(x)[:100]
        time.sleep(3)
    return e
gx=lambda u,t=60:requests.get(u,timeout=t).text
idc=cand.sort_values('rng',ascending=False).source_id.tolist()
H={'pos':ex.submit(esa,"select source_id,ra,dec,l,b,phot_g_mean_mag as g,bp_rp,parallax,parallax_over_error as plx_snr,ruwe,phot_variable_best_class as cls from gaiadr4.gaia_source where source_id in (%s)"%','.join(map(str,idc[:700]))),
'vizall':ex.submit(viz,'',2),
**{k_:ex.submit(esa,f'select * from {t_} where source_id={T}') for k_,t_ in dict(dr4='gaiadr4.gaia_source',dr3='gaiadr3.gaia_source',nss='gaiadr4.nss_two_body_orbit',rvsorb='gaiadr4.rvs_two_body_orbit',ap3='gaiadr3.astrophysical_parameters').items()},
'nb':ex.submit(esa,f"select source_id,ra,dec,phot_g_mean_mag as g,bp_rp from gaiadr4.gaia_source where 1=contains(point('ICRS',ra,dec),circle('ICRS',{RA},{DE},0.008))"),
'simbad':ex.submit(gx,f'https://simbad.cds.unistra.fr/simbad/sim-coo?Coord={RA}+{DE}&Radius=5&Radius.unit=arcsec&output.format=ASCII',20),
'neo':ex.submit(gx,f'https://irsa.ipac.caltech.edu/cgi-bin/Gator/nph-query?catalog=neowiser_p1bs_psd&spatial=Cone&radius=3&radunits=arcsec&objstr={RA}+{DE}&outfmt=1&selcols=mjd,w1mpro,w1sigmpro,w2mpro,w2sigmpro,qual_frame,cc_flags',45),
'ps1':ex.submit(gx,f'https://catalogs.mast.stsci.edu/api/v0.1/panstarrs/dr2/detection.csv?ra={RA}&dec={DE}&radius=0.0006&columns=[obsTime,filterID,psfFlux,psfFluxErr,psfQfPerfect]',45),
'tess':ex.submit(gx,f'https://mast.stsci.edu/tesscut/api/v0.1/sector?ra={RA}&dec={DE}',45)}
O={k_:tryr(q) for k_,q in H.items()}
def show():
    for k_ in ('nss','rvsorb','nb','simbad','tess'): print(k_,'>>',str(O[k_])[:700])
    for k_ in ('neo','ps1'): print(k_,len(str(O[k_])),str(O[k_])[-150:])
    for k_ in ('dr4','ap3','dr3'):
        q=O[k_]
        if isinstance(q,pd.DataFrame) and len(q): print(k_,{a:(round(z,4) if isinstance(z,float) else z) for a,z in q.iloc[0].dropna().to_dict().items() if not re.search('corr$|_n_obs|scan|matched|solution_id|random|designation|ref_epoch|astrometric_n|ecl_|pseudo|_id$|_lower|_upper',a)})
        else: print(k_,q)
    vt=str(O['vizall']); print(len(vt),re.findall(r'#(?:RESOURCE|Name)[=: ]+(\S+)',vt)[:150], vt[:300])
show(); print('pos',O['pos'] if not isinstance(O['pos'],pd.DataFrame) else len(O['pos']))

# ── cell 7 · run_mj8qk5dxpv5fn4mdy1tq0tkbyw · succeeded ─────────────────────────────────────────────

import pickle; pickle.dump({k_:v_ for k_,v_ in O.items()},open(C+'/O.pkl','wb'))
vt=O['vizall']; nm=re.findall(r'^#Table\s+(\S+)|^#Name: (\S+)',vt,re.M); print(sorted({(a or b_).strip(':') for a,b_ in nm if not (a or b_).startswith('I/')}))
print(re.findall(r'^#Title: (.*(?:[Vv]ariab|[Ee]clips|[Bb]inar|ATLAS|ASAS|LAMOST).*)$',vt,re.M))
pos=O['pos'].merge(cand,on='source_id'); pos=pos[pos.dec>-28]; print(len(pos))
t0=time.time()
def sjob():
    with ThreadPoolExecutor(5) as e4: return list(e4.map(lambda r:snad(*r),pos[['source_id','ra','dec']].itertuples(index=False,name=None)))
bgth=ex.submit(sjob)
def nxt(a): 
    k_=np.arange(0,80); E=T0+k_*Pp; return E
T0=np.median(td[np.abs(fold(P0,best[0][3])[deep]-.9)<.6]%P0)
hd=[f"{s}" for s in (7,87,111)]
import datetime
t0c=best[0][3]*P0+0.90
def mj(s): return (datetime.date.fromisoformat(s)-datetime.date(1858,11,17)).days
for s,a,b_ in ((7,'2019-01-07','2019-02-02'),(87,'2024-12-18','2025-01-14'),(111,'2026-10-01','2026-11-30')):
    ks=np.arange(np.ceil((mj(a)-t0c)/P0),(mj(b_)-t0c)/P0+.001); print(s,mj(a),mj(b_),'primary mids',t0c+ks*P0,'half', t0c+(np.arange(np.ceil((mj(a)-t0c)/P0-.5),(mj(b_)-t0c)/P0-.5+.001)+.5)*P0)
# rough scan for secondary: binned folded residual out of eclipse
ph=((t/P0-best[0][3]-0.9/P0)%1); o=(np.abs(dd)<.12)
for flt in ('zg','zr','G'):
    m=o&(fl==flt); bn=np.floor(ph[m]*60); q=pd.DataFrame(dict(b=bn,d=dd[m],n=np.floor(t[m]))).groupby('b').agg(d=('d','median'),n=('d','size'),nn=('n','nunique')); sg=1.48*np.median(np.abs(dd[m]-np.median(dd[m])))
    print(flt,sg,[(int(i),round(r.d,3),int(r.n),int(r.nn)) for i,r in q.iterrows() if r.d>.012])

# ── cell 8 · run_yem55hnxdzaqv0ae2esm9ydvzz · succeeded ─────────────────────────────────────────────

import importlib.util; print('astropy',importlib.util.find_spec('astropy'))
# rows per VizieR table
blk=re.split(r'^#Table\s+',vt,flags=re.M)[1:]
for b_ in blk:
    n_=b_.split('\n',1)[0].split(':')[0].strip(); rows=[l for l in b_.split('\n') if l and not l.startswith('#')]
    if len(rows)>3 and re.match(r'B/|II/366|J_|J/|V/|V_|II_366|B_|II_374|I_345_varres|IV_39|II_387|II_365|II_246',n_): print(n_,len(rows)-3,'|',re.sub(r'\s+',' ',rows[0])[:150],'|',re.sub(r'\s+',' ',rows[3])[:260])
def cut(s):
    r=requests.get(f'https://mast.stsci.edu/tesscut/api/v0.1/astrocut?ra={RA}&dec={DE}&y=15&x=15&sector={s}',timeout=85)
    open(f'{C}/s{s}.zip','wb').write(r.content); return s,r.status_code,len(r.content)
tj=[ex.submit(cut,s) for s in (7,87,111)]
print(len([1 for s in pos.source_id if os.path.exists(f'{C}/snad_{s}.json')]),round(time.time()-t0))
time.sleep(10); print([tryr(j) if j.done() else 'run' for j in tj])

# ── cell 9 · run_d4ft3vwed0kev6azy1nyvaqnw7 · succeeded ─────────────────────────────────────────────

import zipfile
from astropy.io import fits
TS={}
for s in (7,87,111):
    z=zipfile.ZipFile(f'{C}/s{s}.zip'); n_=z.namelist()[0]; h=fits.open(io.BytesIO(z.read(n_))); d=h[1].data
    fx=np.array(d['FLUX'],float); tt=np.array(d['TIME'],float)+56999.5; ql=np.array(d['QUALITY']); from astropy.wcs import WCS
    wc=WCS(h[2].header); px=wc.all_world2pix([[RA,DE]],0)[0]
    m=(ql==0)&np.isfinite(tt)&np.isfinite(fx[:,7,7]); TS[s]=(tt[m],fx[m],px); print(s,fx.shape,m.sum(),tt[m].min(),tt[m].max(),px,np.round(np.nanmedian(fx[m],0)[5:10,5:10],0).tolist())
def lc(s,r=1.6):
    tt,fx,px=TS[s]; yy,xx=np.mgrid[:15,:15]; R=np.hypot(xx-px[0],yy-px[1]); ap=R<=r
    med=np.median(fx,0); bk=med<np.percentile(med,25); f_=np.nansum(fx[:,ap],1)-np.nanmedian(fx[:,bk],1)*ap.sum(); return tt,f_
for s in TS:
    tt,f_=lc(s); b_=np.floor(tt/0.25); q=pd.DataFrame(dict(b=b_,t=tt,f=f_)).groupby('b').median(); print(s,'pred',[c for c in (58499.39,60678.478)][:]); print(' '.join(f"{a-0:.1f}:{v:.0f}" for a,v in q.values))
print('snad',len([1 for s in pos.source_id if os.path.exists(f'{C}/snad_{s}.json')]))

# ── cell 10 · run_vtzvs3aq2731zqhvj4bs1mg3b8 · succeeded ────────────────────────────────────────────

from scipy.optimize import least_squares
def overlap(z,a,c):  # area of overlap of circles radius a and c at separation z
    z=np.maximum(z,1e-9); out=np.zeros_like(z); full=z<=abs(a-c); out[full]=np.pi*min(a,c)**2
    m=(z<a+c)&~full; zz=z[m]
    A1=np.arccos(np.clip((zz**2+a*a-c*c)/(2*zz*a),-1,1)); A2=np.arccos(np.clip((zz**2+c*c-a*a)/(2*zz*c),-1,1))
    out[m]=a*a*A1+c*c*A2-.5*np.sqrt(np.maximum((-zz+a+c)*(zz+a-c)*(zz-a+c)*(zz+a+c),0)); return out
rg=np.linspace(0,1,60)[1:]; 
def ld_blocked(z,rs,ro,u): # fraction of limb-darkened disc rs blocked by opaque ro
    tot=np.pi*rs*rs*(1-u/3); o=np.zeros_like(z); prev=np.zeros_like(z); r0=0
    for q in rg:
        a=overlap(z,rs*q,ro); mid=(q+r0)/2; o+=(a-prev)*(1-u*(1-np.sqrt(1-mid*mid))); prev=a; r0=q
    return o/tot
UH={'zg':.35,'zr':.3,'G':.3,'T':.22}; UC={'zg':.8,'zr':.68,'G':.66,'T':.55}
def model(tt,b_,p,ex_=0.):
    P_,T_,rs_,k_,ci,fc,dph=p; rc=rs_/(1+k_); rh=rs_-rc
    ph=((tt-T_)/P_+.5)%1-.5; th=2*np.pi*ph
    z=np.sqrt(np.sin(th)**2+(ci*np.cos(th))**2); f_=np.ones_like(tt)
    m=(np.abs(ph)<.03); 
    if m.any(): f_[m]-= (1-fc)*ld_blocked(z[m],rh,rc,UH[b_])
    ph2=((tt-T_)/P_-dph)%1-.5; ph2=((ph2+.5)%1)-.5; ph2=((tt-T_)/P_-dph+.5)%1-.5
    z2=np.sqrt(np.sin(2*np.pi*ph2)**2+(ci*np.cos(2*np.pi*ph2))**2); m=np.abs(ph2)<.03
    if m.any(): f_[m]-= fc*ld_blocked(z2[m],rc,rh,UC[b_])
    return f_
D=[]
for b_ in ('zg','zr'):
    q=x[x.filt==b_]; tt=q.mjd.values+.0008
    ph=((tt-t0c)/P0+.5)%1-.5; oo=(np.abs(ph)>.025)&(np.abs(ph)<.475); base=np.median(q.mag.values[oo]); 
    fl_=10**(-.4*(q.mag.values-base)); s_=np.hypot(1.48*np.median(np.abs(fl_[oo]-1)),0); D.append((b_,tt,fl_,np.full(len(tt),s_)))
q=gg; base=np.median(q.g_mag); D.append(('G',q.mjd.values,10**(-.4*(q.g_mag.values-base)),np.full(len(q),.004)))
def binl(tt,f_,w_=1/48):
    b_=np.floor(tt/w_); g=pd.DataFrame(dict(b=b_,t=tt,f=f_)).groupby('b'); z=g.agg(t=('t','mean'),f=('f','median'),n=('f','size')); return z.t.values,z.f.values
Tt=[]
for s,a,c in ((7,58496.8,58502.4),(87,60678.75,60682.),(111,61377.4,61383.2)):
    tt,f_=binl(*lc(s)); m=(tt>a)&(tt<c); Tt.append((s,tt[m],f_[m]/np.median(f_[m][(tt[m]>a+ (0 if s!=87 else 1.2))&((tt[m]<a+1)|(tt[m]>c-1.5))])))
def res(p,full=False):
    P_,T_,rs_,k_,ci,fg,fr,fG,fT,d7,d87,d111,dph,zg0,zr0,zG0=p; R=[];M=[]
    for (b_,tt,f_,s_),fc,z0 in zip(D,(fg,fr,fG),(zg0,zr0,zG0)):
        m=model(tt,b_,(P_,T_,rs_,k_,ci,fc,dph))*z0; r=(f_-m)/s_; R.append(np.sign(r)*np.minimum(np.abs(r),6)); M.append(m)
    for (s,tt,f_),dl in zip(Tt,(d7,d87,d111)):
        m=1-dl*(1-model(tt,'T',(P_,T_,rs_,k_,ci,fT,dph))); sg={7:.0007,87:.004,111:.0012}[s]
        X=np.c_[m,m*(tt-tt.mean())]; c_=np.linalg.lstsq(X,f_,rcond=None)[0]; mm=X@c_; R.append((f_-mm)/sg); M.append(mm/ (c_[0]+c_[1]*(tt-tt.mean())))
    return M if full else np.concatenate(R)
p0=[P0,t0c+.03,.112,.25,.01,.18,.405,.365,.45,.6,.6,.45,.5,1,1,1]
best_=None
for k0 in (.2,.3):
  for c0 in (.005,.04):
    p=list(p0);p[3]=k0;p[4]=c0
    r=least_squares(res,p,x_scale=[1e-3,.01,.005,.03,.02,.01,.01,.01,.03,.05,.05,.05,.0005,.001,.001,.001],bounds=([50,0,.05,.05,0]+[.01]*7+[.45]+[.9]*3,[50.2,1e6,.3,.9,.12]+[.99]*4+[2]*3+[.55]+[1.1]*3)); print(k0,c0,r.cost*2,np.round(r.x,5))
    if best_ is None or r.cost<best_.cost: best_=r
r=best_; N=len(r.fun); cov=np.linalg.pinv(r.jac.T@r.jac)*max(1,2*r.cost/N); e_=np.sqrt(np.diag(cov))
nm_='P T0 rsum k cosi f_g f_r f_G f_T d7 d87 d111 dph zg zr zG'.split()
for a,b_,c in zip(nm_,r.x,e_): print(a,round(b_,6),'+-',round(c,6))
print('chi2',2*r.cost,N); i=0
for lab,q in [(d[0],len(d[1])) for d in D]+[(s,len(tt)) for s,tt,_ in Tt]: print(lab,q,round((r.fun[i:i+q]**2).mean(),2)); i+=q
print('snad',len([1 for s in pos.source_id if os.path.exists(f'{C}/snad_{s}.json')]))

# ── cell 11 · run_5btdb09n5wrxv2ph3eag413jez · succeeded ────────────────────────────────────────────

W_=[]
for q in pos.itertuples():
    try: y=load(q.source_id)
    except Exception: y=None
    if y is None or len(y)<30: W_.append((q.source_id,0 if y is None else len(y))+(np.nan,)*5);continue
    y=y[y.magerr<.1]; n_=y.groupby(np.floor(y.mjd)).d.median(); dp=n_[n_>.3]
    # longest run of consecutive observed nights >0.3
    v_=(n_>.3).values; run=mx_=0; st_=0; span=0
    for i,a in enumerate(v_):
        if a:
            if run==0: st_=i
            run+=1
            if run>=mx_: mx_=run; span=max(span,n_.index[i]-n_.index[st_])
        else: run=0
    W_.append((q.source_id,len(y),len(n_),round(n_.max(),2),len(dp),mx_,span))
sc=pd.DataFrame(W_,columns='source_id ztf_points ztf_nights ztf_deepest nights_below_0p3 longest_run span_d'.split())
pos2=pos.merge(sc,on='source_id'); print((pos2.ztf_nights>=30).sum(),'with ZTF'); 
top=pos2[pos2.nights_below_0p3>=3].copy(); print(len(top))
def vx(q):
    for h_ in range(2):
        try:
            t_=requests.get(f'https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=B/vsx/vsx&-c={q.ra:.6f}{q.dec:+.6f}&-c.rs=4&-out=Name&-out=Type&-out=max&-out=min&-out=Period',timeout=25).text
            l_=[a for a in t_.split('\n') if a and not a.startswith('#')]; return l_[3].replace('\t','|') if len(l_)>3 else 'none'
        except Exception: pass
    return "couldn't check"
top=top.sort_values(['longest_run','ztf_deepest'],ascending=False)
with ThreadPoolExecutor(6) as e4: top['vsx']=list(e4.map(vx,top.itertuples()))
print(top[['source_id','g','bp_rp','b','plx_snr','cls','why','rng','skew','abbe','ztf_nights','ztf_deepest','nights_below_0p3','longest_run','span_d','vsx']].round(2).to_string())
class Q: ra=344.4;dec=0
print(vx(type('q',(),dict(ra=84.1557,dec=33.0011))), '| target:',vx(type('q',(),dict(ra=RA,dec=DE))))

# ── cell 12 · run_zamsrna8h00atn5gxz48kdkcqc · succeeded ────────────────────────────────────────────

z_=top[(top.plx_snr>5)&(top.longest_run>=2)]; print(z_[['source_id','ra','dec','g','bp_rp','cls','rng','ztf_deepest','nights_below_0p3','longest_run','span_d']].assign(v=z_.vsx.str[:50].str.replace(' +',' ',regex=True)).round(2).to_string())

# ── cell 13 · run_yh0kkj8vs3ezy8pa06vetm0e2p · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    from astropy.time import Time
    x0=r.x.copy(); K0=1218; x0[1]+=K0*x0[0]
    r2=least_squares(res,x0,x_scale=[1e-4,.001,.005,.02,.01,.01,.01,.01,.03,.05,.05,.05,.0002,.001,.001,.001],bounds=([50,0,.05,.05,0]+[.01]*7+[.45]+[.9]*3,[50.2,1e6,.3,.9,.12]+[.99]*4+[2]*3+[.55]+[1.1]*3))
    def boot(seed):
        rs_=np.random.default_rng(seed); 
        # residual-block weights: exponential weights per night/block
        keys=np.concatenate([np.floor(d[1]*4)+1e6*i for i,d in enumerate(D)]+[np.floor(tt*4)+1e7*(i+1) for i,(s,tt,_) in enumerate(Tt)]); u_,inv=np.unique(keys,return_inverse=True); w_=np.sqrt(rs_.exponential(1,len(u_)))[inv]
        return least_squares(lambda p:res(p)*w_,r2.x,x_scale=[1e-4,.001,.005,.02,.01,.01,.01,.01,.03,.05,.05,.05,.0002,.001,.001,.001],bounds=([50,0,.05,.05,0]+[.01]*7+[.45]+[.9]*3,[50.2,1e6,.3,.9,.12]+[.99]*4+[2]*3+[.55]+[1.1]*3),max_nfev=12).x
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    t1=time.time()
    with ProcessPoolExecutor(min(6,os.cpu_count() or 2),mp_context=mp.get_context('fork')) as pe: BB=np.array(list(pe.map(boot,range(40))))
except Exception:
    __import__("builtins").print("cell 13 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 14 · run_9bw9eesp20b78bxgd4pbdczg4p · succeeded ────────────────────────────────────────────

t1=time.time()
import multiprocessing as mp
def wk(ids,qu): 
    for i in ids: qu.put(boot(i))
cx=mp.get_context('fork'); qu=cx.Queue(); nc=min(4,os.cpu_count() or 2); ps=[cx.Process(target=wk,args=(range(j,40,nc),qu)) for j in range(nc)]
[p.start() for p in ps]; BB=np.array([qu.get(timeout=100) for _ in range(40)]); [p.join() for p in ps]
np.save(C+'/boot.npy',BB); print('boot s',time.time()-t1)
for a,b_,c in zip(nm_,r2.x,BB.std(0)): print(a,round(b_,6),'+-',round(c,6))
def der(p):
    P_,T_,rs_,k_,ci=p[:5]; rc=rs_/(1+k_); rh=rs_-rc; T14=P_/np.pi*np.arcsin(np.sqrt(rs_**2-ci**2)/np.sqrt(1-ci**2)); T23=P_/np.pi*np.arcsin(np.sqrt((rc-rh)**2-ci**2)/np.sqrt(1-ci**2)); aa=lambda M:(M*(P_/365.25)**2)**(1/3)*215.03
    S_={}
    for b__,lam,f_ in (('g',.4746,p[5]),('r',.6366,p[6]),('G',.60,p[7])):
        for Th in (11000,13000,15000):
            c2=14387.77; q_=f_/(1-f_)*k_**2; S_[(b__,Th)]=c2/lam/np.log(1+np.expm1(c2/lam/Th)/q_)
    return dict(T14=T14*24,T23=T23*24,inc=np.degrees(np.arccos(ci)),rc=rc,rh=rh,ratio=1/k_,Rc3=rc*aa(3),Rc6=rc*aa(6),Rh3=rh*aa(3),Rh6=rh*aa(6),a3=aa(3),a6=aa(6),**{f'Tc_{a}_{b}':v for (a,b),v in S_.items()},ecosw=np.pi/2*(p[12]-.5))
d0=der(r2.x); db=pd.DataFrame([der(p) for p in BB]).std(); print({k_:(round(float(v),4),round(float(db[k_]),4)) for k_,v in d0.items()})
e2=g_; eo=e2[(e2.g_mag-e2.g_mag.median()).abs()<.03]; ei=e2[e2.g_mag-e2.g_mag.median()>1.0]
print('in-eclipse',len(ei),ei[['g_mag','bp_mag','rp_mag']].median().round(3).to_dict(),'out',eo[['g_mag','bp_mag','rp_mag']].median().round(3).to_dict())
nx=r2.x[1]+np.arange(0,400)*r2.x[0]; print([Time(m,format='mjd').isot[:16] for m in nx[nx>61396][:6]])
ph=((t-r2.x[1])/r2.x[0]+.5)%1-.5; cyc=np.round((t-r2.x[1])/r2.x[0]); inn=np.abs(ph*r2.x[0])<.5; print('eclipses with totality data',len(set(cyc[inn])), 'all deep',np.all(dd[inn]>.8), inn.sum(), sorted(set(cyc[inn])))
print('T0 mjd',r2.x[1], 'chi2/N',2*r2.cost/len(r2.fun))

# ── cell 15 · run_68te1jahsqddfdfw7v76cwsyak · succeeded ────────────────────────────────────────────

import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib.pyplot as plt
os.makedirs('fade3',exist_ok=True)
apply_figure_style(sizes=(13,11.5,11))
pb=r2.x; Pf,Tf=pb[0],pb[1]; cg,cr,cG,cT='#1b7f79','#c2410c','#555555','#3b5bdb'
dt=lambda m,o=0:(((m-Tf)/Pf-o+.5)%1-.5)*Pf*24
yr=lambda m:2000+(np.asarray(m)-51544.5)/365.25
# Shows: 1_light_curve.png: Light curve: scatter, year across, brightness percent up, ZTF green and red and Gaia. Every point in totality sits at the same floor in 11 eclipses.
# Methods: 1_light_curve.png
# 1. ZTF green and red photometry (SNAD copy, flagged points removed) and Gaia DR4 epoch photometry
# 2. Each band divided by its median brightness outside eclipse
# 3. Ticks mark every eclipse predicted by the fitted 50.09-day period
fig,ax=plt.subplots(figsize=(9,4.6),layout='constrained')
for (b_,tt,f_,s_),c_,m_,l_ in zip(D,(cg,cr,cG),('o','s','^'),('ZTF green','ZTF red','Gaia')): ax.plot(yr(tt),100*f_,m_,ms=4.5,color=c_,alpha=.75,label=l_,mec='none')
ks=np.arange(-90,2); ax.plot(yr(Tf+ks*Pf),np.full(len(ks),7),'|',color='k',ms=9,label='predicted eclipse')
ax.set_ylim(0,125);ax.set_xlabel('Year');ax.set_ylabel('Brightness (% of normal)');ax.set_title('Steady for weeks, then most of the light vanishes');ax.legend(ncols=4,loc='upper center',fontsize=11.5)
fig.savefig('fade3/1_light_curve.png');check_figure(fig,'fade3/1_light_curve.png',9,8,pictures=False);plt.close(fig)
# Shows: 2_folded.png: Folded eclipses: hours from mid-eclipse across, brightness up. Left, small star hidden (green, red, TESS); right, small star crossing the giant (TESS, ZTF red).
# Methods: 2_folded.png
# 1. All data folded on the fitted 50.0931-day period
# 2. Lines are one model of two round stars on a circular orbit, fitted to every band together
# 3. TESS points are half-hour medians, corrected for light of neighbouring stars with a fitted blend share
fig,axs=plt.subplots(1,2,figsize=(10.5,5),layout='constrained'); a,b2=axs
g=np.linspace(-45,45,900); 
def md(b_,fc,o): return model(Tf+o*Pf+g/24,b_,(Pf,Tf,pb[2],pb[3],pb[4],fc,pb[12]))
M=res(pb,True)
tess={s:(tt,1-(1-f_/ (f_*0+1))) for s,tt,f_ in Tt}
TC=[]
for (s,tt,f_),mm,dl in zip(Tt,M[3:],pb[9:12]):
    m0=1-dl*(1-model(tt,'T',(Pf,Tf,pb[2],pb[3],pb[4],pb[8],pb[12]))); X=np.c_[m0,m0*(tt-tt.mean())]; c_=np.linalg.lstsq(X,f_,rcond=None)[0]; n_=f_/(c_[0]+c_[1]*(tt-tt.mean())); TC.append((s,tt,1-(1-n_)/dl))
for (b_,tt,f_,s_),c_,m_,l_,fc in zip(D[:2],(cg,cr),('o','s'),('ZTF green','ZTF red'),(pb[5],pb[6])):
    a.plot(dt(tt),100*f_,m_,ms=5,color=c_,label=l_,mec='none',alpha=.8); a.plot(g,100*md(b_,fc,0),color=c_,lw=1.2)
for s,tt,n_ in TC:
    if s!=7: a.plot(dt(tt),100*n_,'^' if s==111 else 'v',ms=3.5,color=cT,label='TESS (far red)' if s==111 else None,mec='none',alpha=.6)
a.plot(g,100*md('T',pb[8],0),color=cT,lw=1.2); a.set_xlim(-45,45);a.set_ylim(0,112);a.set_title('Small hot star hidden by the giant')
s,tt,n_=TC[0]; b2.plot(dt(tt,.5),100*n_,'^',ms=4,color=cT,mec='none',alpha=.7,label='TESS, Jan 2019')
q=D[1];hh=dt(q[1],.5);m=np.abs(hh)<45; nb_=pd.DataFrame(dict(n=np.floor(q[1][m]),h=hh[m],f=q[2][m])).groupby('n').mean(); b2.plot(nb_.h,100*nb_.f,'s',ms=5,color=cr,mec='none',alpha=.8,label='ZTF red (nightly)')
b2.plot(g,100*md('T',pb[8],pb[12]),color=cT,lw=1.4);b2.plot(g,100*md('zr',pb[6],pb[12]),color=cr,lw=1.4);b2.set_xlim(-45,45);b2.set_ylim(92,104);b2.set_title('Half an orbit later: it crosses in front')
for z_ in axs: z_.set_xlabel('Hours from mid-eclipse');z_.legend(loc='lower left' if z_ is a else 'upper right',fontsize=11.5)
a.legend(loc='lower center',bbox_to_anchor=(.5,.0),ncols=3,fontsize=11.5,columnspacing=.8,handletextpad=.2);a.set_ylabel('Brightness (% of normal)')
fig.savefig('fade3/2_folded.png');check_figure(fig,'fade3/2_folded.png',10.5,8,pictures=False);plt.close(fig)
# Shows: 3_orbit_to_scale.png: Schematic to scale of the orbit seen from above and from Earth, giant and hot star, with the Sun for size.
# Methods: 3_orbit_to_scale.png
# 1. Radii in units of the orbit size come from the eclipse fit
# 2. Sizes in Suns assume the two stars weigh 3 to 6 Suns together; the weight is not measured
fig,axs=plt.subplots(1,2,figsize=(10.5,5.2),layout='constrained'); a,b2=axs
rc,rh=d0['rc'],d0['rh']; aS=(4.5*(Pf/365.25)**2)**(1/3)*215.03; O_,Bc='#e8813a','#4c7dff'
from matplotlib.patches import Circle
a.add_patch(Circle((0,0),1,fill=False,ls='--',color='#888'));a.add_patch(Circle((0,0),rc,color=O_));a.add_patch(Circle((0,1),rh,color=Bc));a.set_xlim(-1.25,1.25);a.set_ylim(-1.45,1.25)
a.text(0,-.2,'Orange giant',ha='center',va='top');a.text(.09,1.09,'Small hot star',ha='left',va='bottom');a.annotate('',(0,-1.42),(0,-1.1),arrowprops=dict(arrowstyle='->',color='k'));a.text(.06,-1.3,'to Earth',va='center');a.set_title('From above, to scale: one lap in 50.09 days')
ci=pb[4];b2.add_patch(Circle((0,0),rc,color=O_));
for x_ in np.linspace(-.24,.24,7): b2.add_patch(Circle((x_,ci),rh,fill=abs(x_)>rc+.02,ec=Bc,fc=Bc,ls='-' if abs(x_)>rc+.02 else '--',lw=1.2))
sr=1/aS;b2.add_patch(Circle((.22,-.15),sr,color='#f4c430',ec='k'));b2.text(.22,-.175,'Sun',ha='center',va='top');b2.set_xlim(-.3,.3);b2.set_ylim(-.27,.25);b2.set_title('From Earth: it slips fully behind the giant')
b2.text(0,-.14,'about 9 to 12 Suns wide',ha='center',va='top');b2.text(-.29,.09,'about 2 to 2.6 Suns wide',ha='left')
for z_ in axs: z_.set_aspect('equal');z_.axis('off')
fig.savefig('fade3/3_orbit_to_scale.png');check_figure(fig,'fade3/3_orbit_to_scale.png',10.5,8,pictures=False);plt.close(fig)
# Shows: 4_two_stars_light.png: Stacked bars: share of light from hot star and giant in four colours. The hot star gives 82 % of green light and 46 % of far-red light.
# Methods: 4_two_stars_light.png
# 1. The light left while the hot star is fully hidden is the giant's; the rest is the hot star's
# 2. Shares and their errors come from the joint eclipse fit and 40 reweighted refits
fig,ax=plt.subplots(figsize=(7.5,4.6),layout='constrained')
lb=['Green\n(ZTF g)','White light\n(Gaia G)','Red\n(ZTF r)','Far red\n(TESS)'];fc=100*pb[[5,7,6,8]];ee=100*BB.std(0)[[5,7,6,8]]
ax.bar(lb,fc,.6,color=O_,yerr=ee,ecolor='k',label='Orange giant');ax.bar(lb,100-fc,.6,bottom=fc,color='#a9c1ff',hatch='//',ec='white',label='Small hot star')
for i,v in enumerate(fc): ax.text(i,v/2,f'{v:.0f}%',ha='center',va='center',color='k');ax.text(i,v+(100-v)/2,f'{100-v:.0f}%',ha='center',va='center',color='k',bbox=dict(fc='#a9c1ff',ec='none',pad=2))
ax.set_ylim(0,100);ax.set_ylabel('Share of the light (%)');ax.set_title('The hidden star is blue, the one in front is orange',pad=30);ax.legend(loc='lower center',bbox_to_anchor=(.5,1.0),ncols=2)
fig.savefig('fade3/4_two_stars_light.png');check_figure(fig,'fade3/4_two_stars_light.png',7.5,8,pictures=False);plt.close(fig)
print(os.getcwd())

# ── cell 16 · run_deha38qt2b0416xayg6jv1057t · succeeded ────────────────────────────────────────────

from PIL import Image,ImageDraw,ImageFont,ImageFilter
import matplotlib.font_manager as fm
FT=lambda n,b=False:ImageFont.truetype(fm.findfont(fm.FontProperties(family='DejaVu Sans',weight='bold' if b else 'normal')),n)
# Shows: 3_orbit_to_scale.png: Schematic to scale of the orbit seen from above and from Earth, giant and hot star, with the Sun for size.
# Methods: 3_orbit_to_scale.png
# 1. Radii in units of the orbit size come from the eclipse fit
# 2. Sizes in Suns assume the two stars weigh 3 to 6 Suns together; the weight is not measured
fig,axs=plt.subplots(1,2,figsize=(10.5,5.2),layout='constrained'); a,b2=axs
a.add_patch(Circle((0,0),1,fill=False,ls='--',color='#888'));a.add_patch(Circle((0,0),rc,color=O_));a.add_patch(Circle((0,1),rh,color=Bc));a.set_xlim(-1.25,1.25);a.set_ylim(-1.45,1.25)
a.text(0,-.2,'Orange giant',ha='center',va='top');a.text(.09,1.09,'Small hot star',ha='left',va='bottom');a.annotate('',(0,-1.42),(0,-1.1),arrowprops=dict(arrowstyle='->',color='k'));a.text(.06,-1.3,'to Earth',va='center');a.set_title('From above, to scale: one lap in 50.09 days')
b2.add_patch(Circle((0,0),rc,color=O_))
for x_ in np.linspace(-.24,.24,7): b2.add_patch(Circle((x_,ci),rh,fill=abs(x_)>rc+.02,ec=Bc if abs(x_)>rc+.02 else 'k',fc=Bc,ls='-' if abs(x_)>rc+.02 else '--',lw=1.2))
b2.add_patch(Circle((.22,-.15),sr,color='#f4c430',ec='k'));b2.text(.22,-.175,'Sun',ha='center',va='top');b2.set_xlim(-.3,.3);b2.set_ylim(-.27,.25);b2.set_title('From Earth: it slips fully behind the giant')
b2.text(0,-.14,'about 9 to 12 Suns wide',ha='center',va='top');b2.annotate('about 2 to 2.6 Suns wide',(-.16,ci+rh),(-.28,.15),arrowprops=dict(arrowstyle='-',color='k'),ha='left')
for z_ in axs: z_.set_aspect('equal');z_.axis('off')
fig.savefig('fade3/3_orbit_to_scale.png');check_figure(fig,'fade3/3_orbit_to_scale.png',10.5,8,pictures=False);plt.close(fig)
# sky photos
def sky(h_,fov,w): 
    q=requests.get(f'https://alasky.cds.unistra.fr/hips-image-services/hips2fits?hips={h_}&ra={RA}&dec={DE}&fov={fov}&width={w}&height={w}&projection=TAN&format=jpg',timeout=60); q.raise_for_status(); return Image.open(io.BytesIO(q.content)).convert('RGB'),q.content
s1,raw=sky('CDS%2FP%2FDSS2%2Fcolor',.3,600); open('fade3/0_sky_photo_dss.jpg','wb').write(raw)
s1b,_=sky('CDS%2FP%2FDSS2%2Fcolor',.3,800); s2,_=sky('CDS%2FP%2FPanSTARRS%2FDR1%2Fcolor-i-r-g',.02,800)
Wd=Image.new('RGB',(1640,900),'#0b0f1a');Wd.paste(s1b,(10,90));Wd.paste(s2,(830,90));d=ImageDraw.Draw(Wd)
d.text((14,30),'Wide view (0.3° across, DSS)',font=FT(28,True),fill='white');d.text((834,30),'Close-up (72" across, Pan-STARRS)',font=FT(28,True),fill='white')
d.ellipse((410-22,490-22,410+22,490+22),outline='#ffd34d',width=3);d.ellipse((1230-45,490-45,1230+45,490+45),outline='#ffd34d',width=4);d.text((1230,555),'our star',font=FT(26,True),fill='#ffd34d',anchor='ma',stroke_width=3,stroke_fill='black');d.text((440,500),'our star',font=FT(24,True),fill='#ffd34d',stroke_width=3,stroke_fill='black');Wd.save('fade3/0_sky_photo_labelled.png')
# imagined rendering: orange giant, small blue-white star peeking from behind the limb
W0,H0=1200,630; rn=np.random.default_rng(3)
def limb(im,cx,cy,R,col,u,tex=None):
    y0,y1,x0_,x1=max(0,int(cy-R-2)),min(im.shape[0],int(cy+R+3)),max(0,int(cx-R-2)),min(im.shape[1],int(cx+R+3))
    yy,xx=np.mgrid[y0:y1,x0_:x1]; rr=np.hypot(xx-cx,yy-cy)/R; mu=np.sqrt(np.clip(1-rr**2,0,1)); al=np.clip((1-rr)*R/1.5,0,1)[...,None]
    sh=(1-u*(1-mu)); 
    if tex is not None: sh=sh*(1+tex[y0:y1,x0_:x1])
    c_=np.array(col)[None,None]*sh[...,None]**np.array([.8,1.3,1.8]); im[y0:y1,x0_:x1]=np.clip(im[y0:y1,x0_:x1]*(1-al)+c_*al,0,255)
A3=np.zeros((H0,W0,3),np.float32)+np.array([5,7,16],np.float32)
for _ in range(260):
    y_,x_=rn.integers(0,H0),rn.integers(0,W0);A3[y_,x_]=rn.uniform(60,220)
def glow(cx,cy,s_,col,k_):
    yy,xx=np.mgrid[0:H0:4,0:W0:4]; g_l=np.exp(-np.hypot(xx-cx,yy-cy)/s_)*k_; gl=np.array(Image.fromarray(g_l.astype(np.float32)).resize((W0,H0),Image.BILINEAR)); return gl[...,None]*np.array(col,np.float32)
R0=300;gx0,gy0=960,390
sx=gx0-R0*1.02;sy=gy0-R0*pb[4]/rc
A3+=glow(gx0,gy0,150,(255,130,50),.9); A3=np.clip(A3,0,255);limb(A3,sx,sy,R0*pb[3],(225,235,255),.15);A3=np.clip(A3+glow(sx,sy,42,(120,160,255),1.0),0,255)
tx=np.array(Image.fromarray((rn.random((H0//10,W0//10))*255).astype('uint8')).resize((W0,H0),Image.BICUBIC).filter(ImageFilter.GaussianBlur(4)),np.float32)/255-.5
limb(A3,gx0,gy0,R0,(255,170,85),.62,tx*.35); A3=np.clip(A3+glow(sx,sy,20,(130,160,255),.45),0,255)
art=Image.fromarray(A3.astype('uint8')); q=art.copy();d=ImageDraw.Draw(q);d.text((40,575),'Imagined, not a photo: a small hot star slips behind an orange giant',font=FT(22),fill='white',stroke_width=2,stroke_fill='black');q.save('fade3/imagined_rendering.jpg',quality=92)
sh=art.copy();d=ImageDraw.Draw(sh)
for i,l in enumerate(['This star hides','behind a giant','every 50 days']): d.text((56,60+i*78),l,font=FT(56,True),fill='white',stroke_width=3,stroke_fill='#05070f')
d.text((56,320),'Two thirds of the light vanishes',font=FT(25),fill='#ffb454',stroke_width=2,stroke_fill='#05070f');d.text((56,356),'for more than a day.',font=FT(25),fill='#ffb454',stroke_width=2,stroke_fill='#05070f')
d.text((56,528),'Gaia DR3 3058138794907540480',font=FT(24,True),fill='#cfd8ea',stroke_width=2,stroke_fill='#05070f');d.text((56,562),'Artwork is imagined, not a photo',font=FT(18),fill='#cfd8ea');d.text((1144,562),'Star Hunter · starhunter.fun',font=FT(20),fill='white',anchor='ra',stroke_width=3,stroke_fill='#05070f');sh.save('fade3/share-card.png')
# summary card
S1=Image.new('RGB',(1500,1500),'#0b0f1a');d=ImageDraw.Draw(S1);d.text((60,46),'Fade hunt: a star that hides every 50 days',font=FT(46,True),fill='white');d.text((60,112),'Gaia DR3 3058138794907540480 · in Monoceros',font=FT(28),fill='#cfd8ea')
S1.paste(s1b.resize((560,560)),(60,180));d.ellipse((340-20,460-20,340+20,460+20),outline='#ffd34d',width=3)
for i,(h1,t1_) in enumerate([('50.09 days','from one disappearance to the next'),('28.6 hours','fully hidden; the whole event lasts 50 hours'),('63% of the light','gone in white light, 82% in green light'),('24 January 2027','next one, middle at 19:44 UTC')]):
    d.text((670,190+i*138),h1,font=FT(44,True),fill='#ffb454');d.text((670,246+i*138),t1_,font=FT(25),fill='white')
f2=Image.open('fade3/2_folded.png').convert('RGB');f2=f2.resize((1380,int(1380*f2.height/f2.width)));S1.paste(f2,(60,765))
d.text((60,1442),'Unconfirmed signal: not in the variable-star lists that answered',font=FT(24),fill='white');d.text((1440,1444),'Star Hunter · starhunter.fun',font=FT(20),fill='#aab',anchor='ra');S1.save('fade3/5_hunt_summary_card.png')

# ── cell 17 · run_wr4hbjr24614vndx1rj62jmykd · succeeded ────────────────────────────────────────────

import shutil
vm=dict(zip(top.source_id,top.vsx.str.replace(r'\s+',' ',regex=True)))
pos2['vsx']=[vm.get(s,'not queried') for s in pos2.source_id]
pos2.drop(columns=[c for c in ('pick',) if c in pos2]).round(6).to_csv('fade3/all_174_stars_checked.csv',index=False)
rows=[(b_,round(a,5),round(f_,5)) for (b_,tt,ff,_) in D for a,f_ in zip(tt,ff)]+[(f'TESS_S{s}_blend_corrected',round(a,5),round(f_,5)) for s,tt,n_ in TC for a,f_ in zip(tt,n_)]
o_=pd.DataFrame(rows,columns=['band','mjd','relative_brightness']);o_['phase']=(((o_.mjd-Tf)/Pf)%1).round(5);o_.to_csv('fade3/star_light_curve.csv',index=False)
fit={a:dict(value=float(b_),error=float(c)) for a,b_,c in zip(nm_,r2.x,BB.std(0))};fit['derived']={k_:dict(value=float(v),error=float(db[k_])) for k_,v in d0.items()}
fit['notes']='P days; T0 = mid-eclipse MJD (barycentric/heliocentric, about 1 min accuracy). Circular two-sphere model, limb darkening fixed. Rc3/Rc6 = giant radius in Suns if total mass is 3/6 Suns; Tc_x_T = giant blackbody temperature if hot star is T K. chi2/N = %.2f'%(2*r2.cost/len(r2.fun))
json.dump(fit,open('fade3/eclipse_fit.json','w'),indent=1)
pd.DataFrame([(Time(Tf+i*Pf,format='mjd').isot[:16],round(Tf+i*Pf,4)) for i in range(7,20)],columns=['mid_eclipse_utc_approx','mjd']).to_csv('fade3/next_eclipses.csv',index=False)
dst='/mnt/project-files/fade-hunt-3/';os.makedirs(dst,exist_ok=True)
for f_ in sorted(os.listdir('fade3')): shutil.copyfile('fade3/'+f_,dst+f_)
print(os.listdir(dst),os.path.getsize('fade3/star_light_curve.csv'));print(open('fade3/next_eclipses.csv').read()[:200])

# ── added by Claude Science, not run in the chat ──
# These cells ran in separate Python sessions. Each __variables__ call simulates a session switch by saving, clearing or restoring variables (keep and back are cell numbers).
# If you re-run this file, the working directory, global random seeds, open figures and library settings will still carry over between cells.
def __variables__(keep, names, back, saved={}):
    now = __import__("sys")._getframe(1).f_locals
    if keep:
        saved[keep] = {**now}
    for n in names.split():
        now.pop(n, None)
    now.update({**saved.pop(back, {}), **now})

# ── A separate Python from here: the variables above aren't in it ──
__variables__(keep=0, names="A A_ Bc C DE Exception M N O_ P Pf RA S T Tf W _ a apply_figure_style ax axs b b_ base best boot c c_ check_figure cov d dg dl e e4 ep esa ex f f_ fc fig fit g gg goodness_arrow h i k_ l lc m m0 md n n_ o ok p panel_crops panel_letter ph q r render_check rows s s2 s_ sc set_frame sg sx t t0 t1 tg top tryr v w x x0 x_ y z", back=0)

# ── cell 18 · run_wg3vkth1pq5m7mtmczrbq93vdp · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    def dl(rt,rel='Gaia DR4',extra={}):
        f_=f'{C}/{rt}_{rel[-1]}.bin'
        if os.path.exists(f_): return rt,rel,'have',os.path.getsize(f_)
        for i in range(3):
            try:
                q=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE=rt,ID=f'{rel} {T}',RELEASE=rel,FORMAT='CSV',DATA_STRUCTURE='DATAMODEL_STANDARD',VALID_DATA='false'),timeout=50)
                if q.status_code==200 and len(q.content)>50: open(f_,'wb').write(q.content);return rt,rel,200,len(q.content),q.content[:80]
                e=(q.status_code,re.sub(r'<[^>]+>|\s+',' ',q.text)[-200:])
            except Exception as x_: e=repr(x_)[:100]
            time.sleep(2)
        return rt,rel,e
    J=[ex.submit(dl,a) for a in ('EPOCH_SPECTRUM_RVS','EPOCH_ASTROMETRY','EPOCH_RV','XP_SAMPLED','MEAN_SPECTRUM_RVS','EPOCH_SPECTRUM_XP_SSO','EPOCH_SPECTRUM_XP')]+[ex.submit(dl,'XP_SAMPLED','Gaia DR3')]
except Exception:
    __import__("builtins").print("cell 18 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 19 · run_63wnzjen3xcp5w67fgzw76w01a · succeeded ────────────────────────────────────────────

import io,re,json,time,os,csv,zipfile,requests,pickle,pandas as pd,numpy as np
from concurrent.futures import ThreadPoolExecutor
C=os.environ['CS_WORKDIR']+'/.cache/f3';T=3058138794907540480;RA,DE=110.53038,-6.069539
ex=ThreadPoolExecutor(10)
def tryr(f):
    try:return f.result()
    except Exception as e:return repr(e)[:100]
def dl(rt,rel='Gaia DR4'):
    f_=f'{C}/{rt}_{rel[-1]}.bin'
    if os.path.exists(f_): return rt,rel,'have',os.path.getsize(f_)
    for i in range(3):
        try:
            q=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE=rt,ID=f'{rel} {T}',RELEASE=rel,FORMAT='CSV',DATA_STRUCTURE='DATAMODEL_STANDARD'),timeout=50)
            if q.status_code==200 and len(q.content)>50: open(f_,'wb').write(q.content);return rt,rel,200,len(q.content),q.content[:80]
            e=(q.status_code,re.sub(r'<[^>]+>|\s+',' ',q.text)[-250:])
        except Exception as x_: e=repr(x_)[:100]
        time.sleep(2)
    return rt,rel,e
J=[ex.submit(dl,a) for a in ('EPOCH_SPECTRUM_RVS','EPOCH_ASTROMETRY','EPOCH_RV','XP_SAMPLED','MEAN_SPECTRUM_RVS')]+[ex.submit(dl,'XP_SAMPLED','Gaia DR3')]
J.append(ex.submit(lambda:[requests.get(f'https://simbad.{h}/simbad/sim-coo?Coord={RA}+{DE}&Radius=5&Radius.unit=arcsec&output.format=ASCII',timeout=20).status_code for h in ('cds.unistra.fr','cfa.harvard.edu')]))
for j in J: print(tryr(j))

# ── cell 20 · run_41fs8j2ay2tnswvq8w3awenr7p · failed — kept as far as the statement that failed in the chat, since later cells may use what it set before that; a re-run prints its error and goes on ──
try:

    Cc=299792.458; Pf,Tf=50.093118,61029.077384
    a=pd.read_csv(f'{C}/EPOCH_ASTROMETRY_4.bin'); print(a.shape,list(a.columns)[:40]); print(a.obs_time_tcb.iloc[0], a.get('obs_time_bary_corr',pd.Series([None])).iloc[0])
    TT={}
    for tid,g in a.groupby('transit_id'):
        try:
            v=[float(q) for q in re.findall(r'\d{12,}',str(g.obs_time_tcb.iloc[0]))]; bc=str(g.obs_time_bary_corr.iloc[0]); b=float(re.findall(r'-?[\d.eE+]+',bc)[0]); TT[int(tid)]=(np.median(v)+b)/1e9/86400+55197
        except Exception as e: err=repr(e)
    ids=np.array(sorted(TT),float); tv=np.array([TT[int(i)] for i in ids]); print(len(ids),tv.min(),tv.max())
except Exception:
    __import__("builtins").print("cell 20 failed; going on:", __import__("builtins").ascii(__import__("sys").exc_info()[1]))

# ── cell 21 · run_7zgrwxm84et4ky2k0qd469s722 · succeeded ────────────────────────────────────────────

idl=sorted(TT); ids=np.array(idl,float); tv=np.array([TT[i] for i in idl]); print(len(ids),tv.min(),tv.max())
z=zipfile.ZipFile(f'{C}/EPOCH_SPECTRUM_RVS_4.bin'); n=z.namelist(); print(len(n)); print(z.read(n[0])[:400].decode())
ep=pd.read_csv(f'{C}/ep_{T}.csv'); tp={int(i):t_+55197 for i,t_ in zip(ep.transit_id,ep.g_obs_time) if np.isfinite(t_)}
S=[]
for q in n:
    d=pd.read_csv(io.BytesIO(z.read(q))); tid=int(d.transit_id.iloc[0]); t_=tp.get(tid,TT.get(tid,np.interp(tid,ids,tv))); S.append((t_,tid,d.wavelength.values*10,d.flux.values,d.flux_error.values,tid in tp,tid in TT))
S.sort(key=lambda r:r[0])
for s in S: 
    ph=((s[0]-Tf)/Pf)%1; print(round(s[0],3),round(ph,4),'sin %.2f'%np.sin(2*np.pi*ph),len(s[2]),round(np.nanmedian(s[3]),3),'SN',round(np.nanmedian(s[3]/s[4]),1),s[5],s[6])
m=pd.read_csv(f'{C}/MEAN_SPECTRUM_RVS_4.bin'); print(m.iloc[0].to_dict())

# ── cell 22 · run_x4y0jp39nj1shmqbg2x56m374z · succeeded ────────────────────────────────────────────

def esa(q,n_=3):
    for i in range(n_):
        try:
            r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=q),timeout=22)
            if r.status_code==200: return pd.read_csv(io.StringIO(r.text))
            e=re.sub(r'<[^>]+>|\s+',' ',r.text)[-200:]
        except Exception as x:e=repr(x)[:100]
        time.sleep(3)
    return e
sel="select top 6 source_id,phot_g_mean_mag as g,bp_rp,teff_gspspec as teff,logg_gspspec as logg,mh_gspspec as mh,radial_velocity as rv,vbroad from gaiadr3.gaia_source join gaiadr3.astrophysical_parameters using (source_id) where random_index_ph and "
def qk(t1,t2,m1,m2): return f"select top 5 a.source_id,a.teff_gspspec as teff,a.logg_gspspec as logg,a.mh_gspspec as mh,g.phot_g_mean_mag as g,g.radial_velocity as rv,g.vbroad from gaiadr3.astrophysical_parameters a join gaiadr3.gaia_source g on g.source_id=a.source_id where g.phot_g_mean_mag between 6.5 and 8 and a.teff_gspspec between {t1} and {t2} and a.logg_gspspec between 2 and 2.8 and a.mh_gspspec between {m1} and {m2} and g.has_rvs='true' and g.vbroad<9"
qh=lambda a_,b_:f"select top 6 a.source_id,a.teff_esphs as teff,a.logg_esphs as logg,a.vsini_esphs as vs,g.phot_g_mean_mag as g,g.radial_velocity as rv from gaiadr3.astrophysical_parameters a join gaiadr3.gaia_source g on g.source_id=a.source_id where g.phot_g_mean_mag between 5.5 and 8 and a.teff_esphs between {a_} and {b_} and a.logg_esphs between 3.8 and 4.4 and g.has_rvs='true'"
QQ={'k45':qk(4450,4600,-.1,.1),'k48':qk(4750,4900,-.1,.1),'k45p':qk(4450,4650,-.5,-.35),'k42':qk(4150,4300,-.1,.1),'b13':qh(12500,13500),'b10':qh(10000,11000)}
J={k_:ex.submit(esa,v) for k_,v in QQ.items()}
for k_,j in J.items(): J[k_]=tryr(j); print(k_,J[k_])

# ── cell 23 · run_q9s6h4r7pnyvj5n8hkcdard823 · succeeded ────────────────────────────────────────────

tm_ids={'K1':1087280733444272000,'K2':842419597018577408,'K48':5473660120508671360,'Kp':5115520596038558976,'Bv48':3361474644052207360,'Bv0':3099595129214927488,'Bv211':5229450685246177792,'A104':129788418422803968}
def dm(k_,s):
    f_=f'{C}/tm_{k_}.csv'
    if os.path.exists(f_): return pd.read_csv(f_)
    q=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE='RVS',ID=f'Gaia DR3 {s}',RELEASE='Gaia DR3',FORMAT='CSV',DATA_STRUCTURE='INDIVIDUAL'),timeout=40)
    if q.status_code!=200: 
        q=requests.get('https://gea.esac.esa.int/data-server/data',params=dict(RETRIEVAL_TYPE='MEAN_SPECTRUM_RVS',ID=f'Gaia DR4 {s}',RELEASE='Gaia DR4',FORMAT='CSV',DATA_STRUCTURE='DATAMODEL_STANDARD'),timeout=40)
    b=q.content
    if b[:2]==b'PK': zz=zipfile.ZipFile(io.BytesIO(b)); b=zz.read(zz.namelist()[0])
    if q.status_code!=200: return (q.status_code,b[-200:])
    open(f_,'wb').write(b); return pd.read_csv(f_)
with ThreadPoolExecutor(4) as e4: R=dict(zip(tm_ids,e4.map(lambda kv:tryr(ex.submit(dm,*kv)),tm_ids.items())))
TM={}
for k_,d in R.items():
    if isinstance(d,pd.DataFrame):
        w=d.wavelength.values*10; f=d.flux.values; g=np.isfinite(f); TM[k_]=(w[g],f[g]); cs=f[g]; print(k_,len(w),'cont',round(np.nanpercentile(cs,90),3),[round((w[g][(w[g]>l-12)&(w[g]<l+12)][np.argmin(cs[(w[g]>l-12)&(w[g]<l+12)])]/l-1)*Cc,1) for l in (8500.35,8544.44,8664.52)],round(cs.min(),2))
    else: print(k_,d)

# ── cell 24 · run_khnzk05fr1sa5tsrven3c5mqew · succeeded ────────────────────────────────────────────

print({k_:(len(v[0]),round(float(np.percentile(v[1],90)),3)) for k_,v in TM.items()}, {k_:R[k_] for k_ in R if not isinstance(R[k_],pd.DataFrame)})
from scipy.optimize import least_squares,minimize
from scipy.ndimage import gaussian_filter1d
# eclipse light share of giant at each epoch from G photometry of same transit
gm=dict(zip(ep.transit_id.astype('int64'),ep.g_mag)); g0=np.nanmedian(ep.g_mag)
E=[]
for t_,tid,w,f,e,*_ in S:
    k_=np.isfinite(f)&np.isfinite(e)&(e>0)&(w>8475)&(w<8690); md=np.median(f[k_]); hot=np.clip(1-(1-10**(-.4*(gm.get(tid,g0)-g0)))/.6327,0,1); hot=1. if hot>.93 else (0. if hot<.05 else hot)
    E.append(dict(t=t_,s=np.sin(2*np.pi*(t_-Tf)/Pf),hot=hot,w=w[k_],f=f[k_]/md,e=e[k_]/md))
print('hot fraction',[round(q['hot'],2) for q in E if q['hot']<1])
def shift(tm_,v,w): return np.interp(w/(1+v/Cc),*tm_)
def chi(p,tg,th,sub=None,full=False):
    ga,K1,K2,fg=p; o=[]
    for q in (E if sub is None else [E[i] for i in sub]):
        a_=fg*shift(TM[tg],ga+K1*q['s'],q['w']); b_=(1-fg)*q['hot']*shift(TM[th],ga-K2*q['s'],q['w']); M=(a_+b_)/(fg+(1-fg)*q['hot']); x=(q['w']-8580)/100
        A=np.c_[M,M*x]/q['e'][:,None]; y=q['f']/q['e']; c=np.linalg.lstsq(A,y,rcond=None)[0]; o.append(np.sum((y-A@c)**2))
    return np.array(o) if full else sum(o)
nd=sum(len(q['w']) for q in E); print('pixels',nd)
# eclipse-only gamma: giant alone
tot=[i for i,q in enumerate(E) if q['hot']==0]; print('totality epochs',len(tot))
vs=np.arange(-150,200,4.)
for tg in ('K1','K2','K48','Kp'):
    if tg in TM:
        c=[chi((v,0,0,1.),tg,'K1',tot) for v in vs]; i=int(np.argmin(c)); print(tg,'gamma from totality',vs[i],'dchi2 vs flat-ish max',round(max(c)-min(c),1),'2nd best',round(sorted(c)[3]-min(c),1))

# ── cell 25 · run_ssfj2m2ezkyptfhevzsjn13ekd · succeeded ────────────────────────────────────────────

# are templates at rest?
for k_,(w,f) in TM.items(): print(k_,[round((np.average(w[(abs(w-l)<3)],weights=1.05-f[(abs(w-l)<3)])/l-1)*Cc,1) for l in (8500.35,8544.44,8664.52)],round(f.min(),2))
base=chi((0,0,0,1.),'K1','K1'); 
hs=['Bv48','Bv0','Bv211','A104']; best=[]
for tg in ('K1','K48','Kp'):
    for th in hs:
        bb=None
        for K10 in (30,60):
            r=minimize(chi,(20,K10,50,.58),args=(tg,th),method='Nelder-Mead',options=dict(maxiter=260,initial_simplex=[(20,K10,50,.58),(60,K10,50,.58),(20,K10+25,50,.58),(20,K10,20,.58),(20,K10,50,.75)],xatol=.3,fatol=.05))
            if bb is None or r.fun<bb.fun: bb=r
        best.append((bb.fun,tg,th,*np.round(bb.x,2))); print(best[-1],flush=True)

# ── cell 26 · run_3vyqz7wsjj52ae8zktd9s29g1a · succeeded ────────────────────────────────────────────

def chi5(p,tg,th,W=None,sg=None,full=False):
    ga,K1,K2,fg,dg=p; o=np.zeros(len(E)); pen=(dg/10)**2+ (1e4*(max(0,fg-.95)+max(0,.1-fg)))
    for i,q in enumerate(E):
        if W is not None and W[i]==0: continue
        s_=q['s'] if sg is None else sg[i]
        a_=fg*shift(TM[tg],ga+K1*s_,q['w']); b_=(1-fg)*q['hot']*shift(TM[th],ga+dg-K2*s_,q['w']); M=(a_+b_)/(fg+(1-fg)*q['hot']); x=(q['w']-8580)/100
        A=np.c_[M,M*x]/q['e'][:,None]; y=q['f']/q['e']; G=A.T@A; c=np.linalg.solve(G,A.T@y); o[i]=y@y-c@(A.T@y)
    return o if full else (o if W is None else o*W).sum()+pen
def fit5(tg,th,W=None,sg=None,x0=(59,78,15,.5,0)):
    x0=np.array(x0,float); sx=[x0]+[x0+np.eye(5)[i]*[8,8,15,.08,8][i] for i in range(5)]
    return minimize(chi5,x0,args=(tg,th,W,sg),method='Nelder-Mead',options=dict(maxiter=450,initial_simplex=sx,xatol=.1,fatol=.02))
t0=time.time()
for tg,th in (('Kp','Bv48'),('Kp','Bv0'),('Kp','Bv211'),('K1','Bv48'),('K1','A104')):
    r=fit5(tg,th); print(tg,th,round(r.fun,1),np.round(r.x,2),round(time.time()-t0,1))
x_=fit5('Kp','Bv48').x; dof=nd-2*len(E); s2=chi5(x_,'Kp','Bv48')/dof; print('chi2/dof',round(s2,3))
for K1 in (60,68,74,78,82,88,96): 
    r=minimize(lambda p:chi5((p[0],K1,*p[1:]),'Kp','Bv48'),np.delete(x_,1),method='Nelder-Mead',options=dict(maxiter=250,xatol=.2,fatol=.05)); print('K1',K1,round(r.fun-s2*dof,1))
for K2 in (0,5,10,15,20,25,30,40,60,80):
    r=minimize(lambda p:chi5((p[0],p[1],K2,*p[2:]),'Kp','Bv48'),np.delete(x_,2),method='Nelder-Mead',options=dict(maxiter=250,xatol=.2,fatol=.05)); r2_=minimize(lambda p:chi5((p[0],p[1],K2,*p[2:]),'Kp','Bv211'),np.delete(x_,2),method='Nelder-Mead',options=dict(maxiter=250,xatol=.2,fatol=.05)); print('K2',K2,round(r.fun-s2*dof,1),round(r2_.fun-s2*dof,1),np.round(r2_.x,2))
print(time.time()-t0)

# ── cell 27 · run_rkexm6zxdz5ph33mnmycqa813w · succeeded ────────────────────────────────────────────

t0=time.time()
# 1. bootstrap over spectra, and scrambled-orbit null test
rs=np.random.default_rng(1); BS=[]
for i in range(150):
    W=np.bincount(rs.integers(0,len(E),len(E)),minlength=len(E)); th=('Bv48','Bv0','Bv211')[i%3]; BS.append(fit5(('Kp','K1','K48')[(i//3)%3],th,W).x)
BS=np.array(BS); print('boot K1 K2 gamma',np.median(BS,0).round(2),np.percentile(BS,[16,84],0).round(2).tolist(),round(time.time()-t0,1))
sv=np.array([q['s'] for q in E]); L0=fit5('Kp','Bv48',x0=(59,0,0,.5,0)); 
nul=minimize(lambda p:chi5((p[0],0,0,p[1],p[2]),'Kp','Bv48'),(59,.5,0),method='Nelder-Mead').fun; real=fit5('Kp','Bv48').fun; print('no-motion chi2 - best',nul-real)
sc=[nul-fit5('Kp','Bv48',sg=rs.permutation(sv),x0=(59,30,10,.5,0)).fun for _ in range(40)]; print('scrambled max gain',round(max(sc),1),round(time.time()-t0,1))
# free phase
cv=np.array([np.cos(2*np.pi*(q['t']-Tf)/Pf) for q in E])
r=minimize(lambda p:chi5((p[0],1,0,.5,-6),'Kp','Bv48',sg=p[1]*sv+p[2]*cv),(59,78,0),method='Nelder-Mead'); print('sin,cos amp',r.x)
# 2. ellipsoidal variation
j=json.load(open(f'{C}/snad_{T}.json')); 
rows=[]
for oid,q in j.items():
    x=pd.DataFrame(q['lc']); 
    if len(x)<25: continue
    if 'catflags' in x: x=x[x.catflags==0]
    rows.append(x.assign(oid=oid,b=q['meta']['filter']))
gz=pd.concat(rows); gz['t']=gz.mjd+.0008
gg=ep.dropna(subset=['g_mag']); allb=[('zg',gz[gz.b=='zg'][['t','mag','oid']]),('zr',gz[gz.b=='zr'][['t','mag','oid']]),('G',pd.DataFrame(dict(t=gg.g_obs_time+55197,mag=gg.g_mag,oid='G')))]
for c_ in ('bp_mag','rp_mag'):
    q=ep.dropna(subset=[c_]); allb.append((c_,pd.DataFrame(dict(t=q.g_obs_time+55197,mag=q[c_],oid=c_))))
EL={}
for b,x in allb:
    ph=((x.t-Tf)/Pf+.5)%1-.5; x=x[(np.abs(ph)>.025)&(np.abs(ph)<.475)&np.isfinite(x.t)].copy(); 
    x['n']=np.floor(x.t); x=x.groupby(['oid','n']).median().reset_index(); med=x.groupby('oid').mag.transform('median'); x=x[np.abs(x.mag-med)<.04]
    ph=2*np.pi*(x.t.values-Tf)/Pf; D_=pd.get_dummies(x.oid).values.astype(float); A=np.c_[np.sin(ph),np.cos(ph),np.sin(2*ph),np.cos(2*ph),D_]; y=x.mag.values
    c,*_=np.linalg.lstsq(A,y,rcond=None); sd=np.std(y-A@c); cov=np.linalg.inv(A.T@A)*sd**2
    EL[b]=(c[:4],np.sqrt(np.diag(cov))[:4],len(y),sd); print(b,len(y),'sd',round(sd,4),'sin,cos,sin2,cos2 (mmag)',(1000*c[:4]).round(2),'+-',(1000*np.sqrt(np.diag(cov))[:4]).round(2))
print(time.time()-t0)

# ── cell 28 · run_mq9xsdxz5ksdqdwzbpypb4114a · succeeded ────────────────────────────────────────────

import os
try:  # load Claude Science's figure helpers
    exec(open(os.environ["CS_PLUGINS"] + "/claude-science/skills/sci-core-figure-style/kernel.py", "rb").read())
except (KeyError, OSError):
    print("figure helpers not loaded")
    apply_figure_style = set_frame = panel_letter = goodness_arrow = check_figure = render_check = panel_crops = lambda *a, **k: {}
import matplotlib.pyplot as plt
rs=np.random.default_rng(2);N=40000
fc={'zg':.1814,'zr':.4086,'G':.3673,'bp_mag':10**(-.4*(15.342-13.776)),'rp_mag':10**(-.4*(13.815-13.12))}
al={'zg':1.65,'zr':1.46,'G':1.46,'bp_mag':1.6,'rp_mag':1.38}
r3=.112**3
est={b:(EL[b][0][3]/(1.0857*fc[b]*al[b]*r3),EL[b][1][3]/(1.0857*fc[b]*al[b]*r3)) for b in EL}; print({k:(round(v[0],2),round(v[1],2)) for k,v in est.items()})
def comb(L_): w=np.array([1/est[b][1]**2 for b in L_]);v=np.array([est[b][0] for b in L_]);m=(w*v).sum()/w.sum();return m,w.sum()**-.5,((v-m)**2*w).sum()
print('ZTF',comb(['zg','zr']),'Gaia BP+RP',comb(['bp_mag','rp_mag']),'G',est['G'],'ZTF+G',comb(['zg','zr','G']),'ZTF+BP+RP',comb(['zg','zr','bp_mag','rp_mag']))
m,s,c=comb(['zg','zr','G']); s=np.hypot(s,.2*m)   # 20% systematics (limb/gravity darkening, R/a)
iq=rs.normal(m,s,N); K1=rs.normal(78.7,3.9,N); K2=rs.normal(16.4,17,N); 
ok=iq>1; q_=1/np.where(ok,iq,np.nan)
wt=np.where(ok,np.exp(-.5*((q_*K1-16.4)/17)**2),0); idx=rs.choice(N,N,p=wt/wt.sum()); q_,K1=q_[idx],K1[idx]
fm_=1.03615e-7*K1**3*Pf; si=np.sin(np.radians(rs.normal(87.4,.4,N))); Mh=fm_*(1+q_)**2/si**3; Mg=q_*Mh; aR=(Mh+Mg)**(1/3)*(Pf/365.25)**(2/3)*215.03; Rg=aR*rs.normal(.112,.004,N); Rh=aR*rs.normal(.0251,.001,N)
P_=lambda x:np.percentile(x,[16,50,84]).round(2).tolist()
Th=rs.normal(13000,1200,N); Lh=Rh**2*(Th/5772)**4; BC=-(0.93+ (Th-13000)*1.9e-4); AG=np.clip(rs.normal(.4,.15,N),0,None); Gh=13.539-2.5*np.log10(1-.3673); d=10**((Gh-AG-(4.74-2.5*np.log10(Lh)-BC)+5)/5)
Tc=4550*(1+rs.normal(0,.035,N)); Lg=Rg**2*(Tc/5772)**4; rl=.49*q_**(2/3)/(.6*q_**(2/3)+np.log(1+q_**(1/3)))
OUT={'q':P_(q_),'M_hot':P_(Mh),'M_giant':P_(Mg),'R_giant':P_(Rg),'R_hot':P_(Rh),'a_Rsun':P_(aR),'L_hot':P_(Lh),'L_giant':P_(Lg),'distance_pc':P_(d),'logg_giant':P_(4.438+np.log10(Mg/Rg**2)),'logg_hot':P_(4.438+np.log10(Mh/Rh**2)),'giant_fill_of_Roche_lobe':P_(Rg/aR/rl),'K1':P_(K1),'P(giant heavier)':float((q_>1).mean()),'M_giant_95pct_max':float(np.percentile(Mg,95))}
for k_,v in OUT.items(): print(k_,v)
print('parallax dist',1000/.1927,1000/(.1927+.035),'q=1 needs cos2 G amp mmag',1000*1.0857*fc['G']*al['G']*r3)
json.dump(OUT,open('fade3/masses.json','w'),indent=1)
# binned giant speeds
ph=np.array([((q['t']-Tf)/Pf)%1 for q in E]); edges=[-.03,.03,.115,.16,.24,.33,.6,.665,.75,.87,.97]; ph2=np.where(ph>.97,ph-1,ph); ph2=np.where(ph2>.97,ph2-1,ph2)
rv=[]
for a_,b_ in zip(edges[:-1],edges[1:]):
    sel=np.where((ph2>=a_)&(ph2<b_))[0]
    if len(sel)<2: continue
    W=np.zeros(len(E));W[sel]=1; g=np.arange(-80,200,2.); sm=np.zeros(len(E))
    def cc(v):
        o=0
        for i in sel:
            q=E[i]; A_=.5*shift(TM['Kp'],v,q['w'])+.5*q['hot']*shift(TM['Bv48'],52-16*q['s'],q['w']); M_=A_/(.5+.5*q['hot']); x=(q['w']-8580)/100; A=np.c_[M_,M_*x]/q['e'][:,None]; y=q['f']/q['e']; c=np.linalg.lstsq(A,y,rcond=None)[0]; o+=np.sum((y-A@c)**2)
        return o
    c_=np.array([cc(v) for v in g]); i=int(np.clip(c_.argmin(),2,len(g)-3)); p=np.polyfit(g[i-2:i+3],c_[i-2:i+3],2); rv.append((ph2[sel].mean(),-p[1]/2/p[0],max(1/np.sqrt(p[0]),2) if p[0]>0 else 30,len(sel),np.sort(c_)[len(c_)//2]-c_.min()))
rv=pd.DataFrame(rv,columns=['phase','giant_speed_kms','err','n_spectra','dchi2']);print(rv.round(3).to_string());rv.to_csv('fade3/giant_speeds.csv',index=False)

# ── cell 29 · run_64t69qpakwkhy3pga1fy8h0q30 · succeeded ────────────────────────────────────────────

apply_figure_style(sizes=(13,11.5,11)); O_,Bc='#d9661f','#3b5bdb'
# Shows: 6_weighing_the_stars.png: Speed curve: orbit phase across, speed along our line of sight up. The giant swings by 79 km/s each way; the model for the hot star moves far less.
# Methods: 6_weighing_the_stars.png
# 1. 47 separate Gaia DR4 spectra, grouped by orbit phase; each group matched to the spectrum of a normal orange giant
# 2. The orbit clock comes from the eclipses alone; lines are the best circular orbit fitted to all spectra together
# 3. Error bars are one sigma; the blue band is the one-sigma range of the hot star's fitted speed
fig,ax=plt.subplots(figsize=(8.5,5),layout='constrained'); p=np.linspace(-.05,1.05,400); s_=np.sin(2*np.pi*p)
ax.fill_between(p,59.4-0*s_,59.4-32*s_,color=Bc,alpha=.18,lw=0);ax.plot(p,59.4-16.4*s_,color=Bc,ls='--',label='small hot star (fit to all spectra)');ax.plot(p,59.4+78.7*s_,color=O_,label='giant (fit to all spectra)')
ax.errorbar(rv.phase,rv.giant_speed_kms,rv.err,fmt='o',color=O_,mec='k',ms=8,capsize=3,label='giant (groups of 3 to 8 spectra)')
ax.set_xlim(-.05,1.05);ax.set_ylim(-60,215);ax.set_xlabel('Fraction of the 50-day orbit (0 = small star hidden)');ax.set_ylabel('Speed away from us (km/s)');ax.set_title('The giant does nearly all the moving, so it is the lighter star');ax.legend(loc='upper right')
fig.savefig('fade3/6_weighing_the_stars.png');check_figure(fig,'fade3/6_weighing_the_stars.png',8.5,8,pictures=False);plt.close(fig)
# Shows: 7_stretched_giant.png: Brightness outside eclipse against orbit phase, Gaia and ZTF red. The light rises twice per orbit, as a tidally stretched giant would show.
# Methods: 7_stretched_giant.png
# 1. Nightly medians outside both eclipses, from Gaia DR4 (white light) and ZTF (red), averaged in ten phase bins
# 2. Lines are the fitted once-per-orbit and twice-per-orbit waves
# 3. Error bars are the standard error in each bin
fig,axs=plt.subplots(1,2,figsize=(10,4.4),sharey=True,layout='constrained')
for a_,(b,ttl) in zip(axs,(('G','Gaia, white light'),('zr','ZTF, red light'))):
    x=dict(allb)[b].copy(); q=((x.t-Tf)/Pf+.5)%1-.5; x=x[(np.abs(q)>.025)&(np.abs(q)<.475)].copy(); x['n']=np.floor(x.t); x=x.groupby(['oid','n']).median().reset_index(); m0=x.groupby('oid').mag.transform('median'); x=x[np.abs(x.mag-m0)<.04]; 
    q=((x.t.values-Tf)/Pf)%1; D_=pd.get_dummies(x.oid).values.astype(float); w_=2*np.pi*q; A=np.c_[np.sin(w_),np.cos(w_),np.sin(2*w_),np.cos(2*w_),D_]; c=np.linalg.lstsq(A,x.mag.values,rcond=None)[0]; y=-(x.mag.values-D_@c[4:])*1000/1.0857/10
    g=pd.DataFrame(dict(b=np.floor(q*10),q=q,y=y)).groupby('b').agg(q=('q','mean'),y=('y','mean'),s=('y','sem'),n=('y','size')); a_.errorbar(g.q,g.y,g.s,fmt='o',color='k',capsize=3,ms=6); f_=lambda p:-(c[0]*np.sin(2*np.pi*p)+c[1]*np.cos(2*np.pi*p)+c[2]*np.sin(4*np.pi*p)+c[3]*np.cos(4*np.pi*p))*100/1.0857
    p=np.linspace(0,1,300); a_.plot(p,f_(p),color=O_); a_.set_title(ttl); a_.set_xlabel('Fraction of the 50-day orbit'); a_.set_xlim(0,1); print(b,g.n.tolist())
axs[0].set_ylabel('Brightness change (%)')
fig.savefig('fade3/7_stretched_giant.png');check_figure(fig,'fade3/7_stretched_giant.png',10,8,pictures=False);plt.close(fig)

