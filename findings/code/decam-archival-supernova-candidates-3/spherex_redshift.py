"""Rough galaxy distances from SPHEREx: spz.py tag ra dec [...]; same method, templates and pass rule as the DGB01 batch (spherex_distances_code.py)."""
import os,sys,re,io,time,pickle,requests,numpy as np,pandas as pd,warnings; warnings.filterwarnings('ignore')
from astropy.io import fits; from astropy.wcs import WCS; from scipy.ndimage import map_coordinates; from scipy.interpolate import RegularGridInterpolator; from concurrent.futures import ThreadPoolExecutor
CC=os.environ['CS_WORKDIR']+'/.cache/'; C2=CC+'spx/'; BD=CC+'brown/'
B_='https://archive.stsci.edu/hlsps/reference-atlases/cdbs/grid/brown/'
def g1(n):
    if os.path.exists(BD+n): return
    for k in range(6):
        try: r=requests.get(B_+n,timeout=40); assert r.content[:6]==b'SIMPLE'; open(BD+n+'.t%d'%os.getpid(),'wb').write(r.content); os.replace(BD+n+'.t%d'%os.getpid(),BD+n); return
        except Exception: time.sleep(1+k)
    print('template missing',n)
L=sorted(set(re.findall(r'href="([a-z0-9_\-+]+_spec\.fits)"',requests.get(B_,timeout=40).text)))
with ThreadPoolExecutor(5) as p: list(p.map(g1,L))
print('templates',len(os.listdir(BD)),flush=True)
def sepas(a,d,ra,dec): return np.hypot((np.asarray(ra)-a)*np.cos(np.radians(d)),np.asarray(dec)-d)*3600
def lscat(l,a,d):
    fn=C2+f'ls_{l}.csv'; e=.0135
    for k in range(4):
        try:
            h=requests.get('https://www.legacysurvey.org/viewer/ls-dr10/cat.json',params=dict(ralo=a-e/np.cos(np.radians(d)),rahi=a+e/np.cos(np.radians(d)),declo=d-e,dechi=d+e),timeout=60).text; Q={}
            for m in re.finditer(r'<th>([^<]+)</th>(.*?)</tr>',h,re.S): Q[m[1]]=re.findall(r'<td>\s*(.*?)\s*</td>',m[2],re.S)
            n=len(Q['release']); pd.DataFrame({k:v for k,v in Q.items() if len(v)==n}).to_csv(fn,index=False); return n
        except Exception as ex: er=repr(ex)[:100]; time.sleep(2)
    return er
src=open(CC+'code/spherex_spectrum_code.py').read(); s1=src.split("SRC='''")[1].split("'''")[0]; s2=src.split("SRC2='''")[1].split("'''")[0]
s1=s1.replace("I=RegularGridInterpolator((r['WY'],r['WX']),r['WV'],bounds_error=False,fill_value=None)","I=II[r['det']]").replace("psf=r['psf']/r['psf'].sum()*25","psf=DT[r['det']]['psf'][r['j']]; psf=psf/psf.sum()*25")
exec(s1); exec(s2)
def bins(D,step=.03):
    o=[]; edges=[D.lam.min()-1e-4]
    while edges[-1]<D.lam.max(): edges.append(edges[-1]*(1+step*.6))
    for a,b in zip(edges,edges[1:]):
        q=D[(D.lam>=a)&(D.lam<b)]
        if len(q)<2: continue
        w=1/(q.e**2+(.02*q.f.median())**2); z=(q.f-np.median(q.f))*np.sqrt(w); k=abs(z)<4
        if k.sum()<2: k=abs(z)<=np.sort(abs(z))[1]
        q=q[k]; w=w[k]; m=np.average(q.f,weights=w); ex=max(1,np.sqrt((((q.f-m)**2)*w).sum()/max(len(q)-1,1))); o.append((np.average(q.lam,weights=w),q.bw.mean(),m,ex/np.sqrt(w.sum()),len(q)))
    return pd.DataFrame(o,columns='lam bw f e n'.split())
ZS=np.arange(.01,1.2,.01); AV=(0,.3,.7); NT=list(TP); CU=[]
for n in NT:
    l,f=TP[n]
    for A in AV:
        g=f*10**(-.4*A*np.maximum(K(np.clip(l,.12,2.2))/4.05,0)) if A else f; CU.append((l,np.concatenate([[0],np.cumsum((g[1:]+g[:-1])/2*np.diff(l))])))
def grid(lam,bw):
    G=np.empty((len(ZS),len(CU),len(lam)),'f8')
    for i,z in enumerate(ZS):
        a,b=(lam-bw/2)/(1+z),(lam+bw/2)/(1+z)
        for j,(l,c) in enumerate(CU): G[i,j]=(np.interp(b,l,c)-np.interp(a,l,c))/(b-a)
    return G
def fit(f,e,G): w=1/e**2; mf=(G*(w*f)).sum(-1); mm=(G*G*w).sum(-1); return (w*f*f).sum()-np.maximum(mf,0)**2/mm
def summ2(X,n):
    c=X.min(1); i=c.argmin(); j=X[i].argmin(); sc=max(1,c.min()/max(n-3,1)); p=np.exp(-(c-c.min())/2/sc); cd=np.cumsum(p)/p.sum(); q=lambda v:ZS[min(np.searchsorted(cd,v),len(ZS)-1)]
    return dict(z=round(ZS[i],2),lo=round(q(.16),2),hi=round(q(.84),2),lo95=round(q(.025),2),hi95=round(q(.975),2),rchi=round(c.min()/max(n-3,1),2),n=n,tmpl=NT[j//3],Av=AV[j%3])
def dlv(z):
    u=np.linspace(0,z,600); return (1+z)*299792.458/70*np.trapezoid(1/np.sqrt(.3*(1+u)**3+.7),u)
DM=np.array([5*np.log10(dlv(z)*1e5) for z in ZS])
def var(h,D,oe=.10):
    q=bins(D); q=q[q.lam>.75]; op=opt(h); S=[q.lam.values,q.bw.values,q.f.values,np.hypot(q.e,.04*abs(q.f)).values]; B=[np.concatenate([a,b]) for a,b in zip((op[:,0],op[:,1],op[:,2],op[:,2]*oe),S)]; r={}; G=grid(B[0],B[1]); m=22.5-2.5*np.log10(op[1,2]); bad=(m-DM)<-23.8
    for nm,i in (('both',slice(None)),('spx',slice(len(op),None))): X=fit(B[2][i],B[3][i],G[:,:,i]).copy(); X[bad]=1e9; r[nm]=summ2(X,len(B[0][i]))
    r['sn']=float(np.median(q.f/q.e)); r['q']=q; r['op']=op; return r
sys.path.insert(0,CC+"code"); import sphx_get as g_
a=sys.argv[1:]
for tag,ra,de in zip(a[::3],map(float,a[1::3]),map(float,a[2::3])):
    t=time.time(); fd=C2+f'D_{tag}.csv'
    print(tag,'neighbours',lscat(tag,ra,de)); c=load_cat(tag,ra,de)
    if not os.path.exists(fd):
        R=g_.grab(tag,ra,de); DT=pickle.load(open(C2+'detector_tables.pkl','rb')); II={d:RegularGridInterpolator((t_['Y'],t_['X']),t_['V'],bounds_error=False,fill_value=None) for d,t_ in DT.items()}
        print(tag,len(R),'failed',sum('err' in r for r in R),round(time.time()-t),flush=True); extract(R,c,tag).to_csv(fd,index=False)
    D=pd.read_csv(fd); h=c.iloc[0]; V=var(h,D); H=[var(h,D.iloc[k::2].reset_index(drop=True))['both']['z'] for k in (0,1)]; b,s=V['both'],V['spx']; why=[]
    if b['rchi']>1.9: why.append('poor fit')
    if V['sn']<3: why.append('too faint')
    if abs(b['z']-s['z'])/(1+b['z'])>.06: why.append('two readings disagree')
    if (b['hi95']-b['lo95'])/2/(1+b['z'])>.08: why.append('range too wide')
    if abs(H[0]-H[1])/(1+b['z'])>.12: why.append('halves disagree')
    pickle.dump((V,H,why,h.to_dict()),open(C2+f'z_{tag}.pkl','wb'))
    print(tag,'r',round(22.5-2.5*np.log10(h.r),2),h.type,'| z',b,'| spx only',s['z'],s['lo95'],s['hi95'],'| sn',round(V['sn'],1),'halves',H,'n',len(D),'CLEAR' if not why else why,'| DM',round(5*np.log10(dlv(b['z'])*1e5),2),round(time.time()-t),flush=True)
