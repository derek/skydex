"""Fit supernova templates to a MACHO two-colour flare. usage: snfit.py name F T s ra dec"""
import sys,os,io,warnings;warnings.filterwarnings('ignore')
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS'):os.environ[k]='1'
W=os.environ['CS_WORKDIR']+'/.cache/';os.environ['SNCOSMO_DATA_DIR']=W+'snc'
import numpy as np,pandas as pd,requests,json,sncosmo
from scipy.spatial import cKDTree as KD
from astropy.table import Table
nm,F,T,s=sys.argv[1],*map(int,sys.argv[2:5]);ra,de=float(sys.argv[5]),float(sys.argv[6])
out0={}
def calib():
    m=pd.read_csv(W+f'tm_{F}_{T}.txt',sep=' ',names=['s','r','b','n']).set_index('s')
    fn=W+f'macho/stars/ds{F}.gz';fn=fn if os.path.exists(fn) else W+f'macho/stars/DS{F}.gz'
    a=pd.read_csv(fn,sep=';',header=None,usecols=[1,2,3,4]);a.columns=['T','s','ra','de'];a=a[a['T']==T];h=lambda c:a[c].str.split(':',expand=True).astype(float).abs()
    r,d=h('ra'),h('de');a['RA']=15*(r[0]+r[1]/60+r[2]/3600);a['DE']=-(d[0]+d[1]/60+d[2]/3600);m=m.join(a.set_index('s')[['RA','DE']],how='inner');m=m[(m.r<-4.8)&(m.r>-9)]
    fg=W+f'gaia_{F}_{T}.csv'
    if not os.path.exists(fg):
        c=(m.RA.mean(),m.DE.mean());rad=min(np.hypot((m.RA-c[0])*np.cos(np.radians(c[1])),m.DE-c[1]).max()+.002,.08)
        t=requests.post('https://dc.g-vo.org/tap/sync',data=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',MAXREC=40000,QUERY=f"SELECT ra,dec,phot_g_mean_mag g,phot_bp_mean_mag bp,phot_rp_mean_mag rp FROM gaia.dr4lite WHERE 1=CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{c[0]},{c[1]},{rad})) AND phot_g_mean_mag<19.3 AND phot_bp_mean_mag IS NOT NULL"),timeout=80).text;open(fg,'w').write(t)
    x=pd.read_csv(fg);cd=np.cos(np.radians(m.DE.mean()));kd=KD(np.c_[x.ra*cd,x.dec]);P_=np.c_[m.RA*cd,m.DE];bs=(0,0,0)
    for a_ in np.arange(-3,3.1,.3):
        for b_ in np.arange(-3,3.1,.3):
            n_=np.isfinite(kd.query(P_+np.array([a_,b_])/3600,distance_upper_bound=.35/3600)[0]).sum()
            if n_>bs[0]:bs=(n_,a_,b_)
    out0['shift']=bs;dd,i=kd.query(P_+np.array(bs[1:])/3600,distance_upper_bound=.7/3600);ok=np.isfinite(dd);m=m[ok];x=x.iloc[i[ok]]
    c=(x.bp-x.rp).values;g=x.g.values;V=g+.02704-.01424*c+.2156*c**2-.01426*c**3;R=g+.02275-.3961*c+.1243*c**2+.01396*c**3-.003775*c**4;ok=(c>-.3)&(c<2);col=(m.b-m.r).values;o=[]
    for Y,z in ((V,m.b.values),(R,m.r.values)):
        w=ok.copy()
        for _ in range(6):p=np.polyfit(col[w],(Y-z)[w],1);res=Y-z-np.polyval(p,col);sd=1.48*np.median(abs(res[w]));w=ok&(abs(res)<2.5*sd)
        o.append((p[1],p[0],sd,int(w.sum())))
    return o
cal=calib()
from fitlib import bands
sys.path.insert(0,W)
from lib import readbin,C
x=[v for v in readbin(C+f'/out/F{F}.{T}.bin') if not v['plant'] and v['s']==s][0]
for n,lo,hi in (('mb',4500,5900),('mr',5900,7800)):   # MACHO blue and red passbands, drawn as smooth-edged boxes
    w=np.arange(lo-100,hi+101,10.);t=np.clip((w-lo+100)/200,0,1)*np.clip((hi+100-w)/200,0,1);sncosmo.register(sncosmo.Bandpass(w,t,name=n),force=True)
D=bands(x);rb,bb=float(x['rb']),float(x['bb']);R0=rb+cal[1][0]+cal[1][1]*(bb-rb);V0=bb+cal[0][0]+cal[0][1]*(bb-rb)
# excess colour is close to 0.2, so tie each band to a star of that colour
kr=cal[1][0]+cal[1][1]*.2;kb=cal[0][0]+cal[0][1]*.2
rows=[]
pk=float(json.loads(sys.argv[7])) if len(sys.argv)>7 else None
for (t,f,e),n,m0 in zip(D,('mr','mb'),(rb+kr,bb+kb)):
    w=(t>pk-70)&(t<pk+140)&(e<1.5);far=(abs(t-pk)>200)&(e<1);base=np.average(f[far],weights=1/e[far]**2);sc=max(1,1.48*np.median(abs((f[far]-base)/e[far])))
    a=10**(-.4*(m0-25))
    for T_,f_,e_ in zip(t[w],f[w],e[w]):rows.append((T_,n,(f_-base)*a,np.hypot(e_*sc,.05*abs(f_-base))*a,25.,'vega'))
q=pd.DataFrame(rows,columns=['t','n','f','e','z','s']);q['k']=(q.t/ (2. if len(q)>60 else 1.)).round();o=[]
for (k_,n_),g_ in q.groupby(['k','n']):
    w_=1/g_.e**2;o.append((float((g_.t*w_).sum()/w_.sum()),n_,float((g_.f*w_).sum()/w_.sum()),float(max(w_.sum()**-.5,.03*abs(g_.f).max())),25.,'vega'))
rows=o
d=Table(rows=rows,names=('time','band','flux','fluxerr','zp','zpsys'))
out=dict(name=nm,R0=R0,V0=V0,cal=cal,n=len(d),shift=out0['shift'])

from scipy.stats import norm
flat=float(np.sum((d['flux']/d['fluxerr'])**2));out['flat']=flat
def scan(src,extra=()):
    r=[]
    for z in (.02,.05,.08,.11,.14,.17,.2,.24,.28,.33):
        m=sncosmo.Model(source=src,effects=[sncosmo.F99Dust()],effect_names=['mw'],effect_frames=['obs']);m.set(mwebv=.06 if F>200 else .1,z=z,t0=pk)
        b=None
        for dt in (-5,):
            m.set(t0=pk+dt)
            try:f,fm=sncosmo.fit_lc(d,m,['t0',m.param_names[2]]+list(extra),bounds={k_:v_ for k_,v_ in dict(t0=(pk-45,pk+25),x1=(-4,4),c=(-.4,.8)).items() if k_=='t0' or k_ in extra},guess_t0=False,warn=False,minsnr=2.5)
            except Exception:continue
            if b is None or f.chisq<b[0]:b=(f.chisq,z,fm['t0'],float(fm.source_peakabsmag('bessellb','ab')),*(fm[q] for q in extra))
        if b:r.append(b)
    return r
for src,ex in (('salt2',('x1','c')),('nugent-sn91bg',()),('nugent-sn1bc',()),('nugent-sn2p',()),('nugent-sn2l',()),('nugent-sn2n',())):
    try:out[src]=scan(src,ex)
    except Exception as e:out[src]=repr(e)[:150]
g=[(t_,n_,f_,e_) for t_,n_,f_,e_ in zip(d['time'],d['band'],d['flux'],d['fluxerr'])];out['data']=g
json.dump(out,open(W+f'sn_{nm}.json','w'),default=float)
print(nm,'R0 %.2f V0 %.2f'%(R0,V0),'n',len(d),'flat',round(flat))
for q in ('salt2','nugent-sn91bg','nugent-sn1bc','nugent-sn2p','nugent-sn2l','nugent-sn2n'):
    v=out[q]
    if isinstance(v,str) or not v:print(q,v);continue
    print(q,' | '.join('z%.2f %.0f M%.1f'%(a[1],a[0],a[3])+(' x%.1f c%.2f'%(a[4],a[5]) if len(a)>4 else '') for a in sorted(v)[:4]))
