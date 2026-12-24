# Star diameters on 28 red plates (series dsr) turned into magnitudes with 12 comparison stars. Argument: threshold, .4 or .55. Needs the DASCH cut-outs in data/.
import numpy as np,pandas as pd,glob,os,warnings;warnings.filterwarnings('ignore')
from astropy.io import fits;from astropy.wcs import WCS;from scipy.ndimage import label
C=pd.read_csv('data/dig/calib.csv').reset_index(drop=True)
def size(s,med,thr):
    lab,n=label(s-med>thr);cy,cx=np.array(s.shape)//2;L=lab[cy-3:cy+4,cx-3:cx+4];L=L[L>0]
    return np.sqrt((lab==np.bincount(L).argmax()).sum()) if len(L) else np.nan
S=[]
for p in sorted(glob.glob('data/cud/dsr*.fits')):
    n=os.path.basename(p)[:8];yr=float(os.path.basename(p)[9:-5]);h=fits.open(p)[0];im=h.data.astype(float);x,y=WCS(h.header).all_world2pix(191.067241,-61.93922,0);x,y=int(round(float(x))),int(round(float(y)));med=np.median(im);top=np.percentile(im,99.99)-med
    for fr in(.25,.4,.55):
        S.append((n,yr,fr,'T',size(im[y-60:y+61,x-60:x+61],med,fr*top)))
        for i in range(len(C)):
            f=f'data/cudx/{n}_{i}.npz'
            if os.path.exists(f):
                z=np.load(f);s=z['s'].astype(float)
                if s.shape==(121,121):S.append((n,yr,fr,i,size(s,float(z['med']),fr*top)))
S=pd.DataFrame(S,columns='plate yr fr star d'.split());S.to_pickle('data/dig/redmag'+__import__('sys').argv[1]+'.pkl')
def solve(fr,tgt):
    X=S[S.fr==fr].pivot_table(index='plate',columns='star',values='d');Y=S.groupby('plate').yr.first().reindex(X.index)
    comp=[c for c in X if c not in('T',tgt)];R=C.R.reindex(comp).astype(float).copy()
    for it in range(15):
        O={}
        for p in X.index:
            v=X.loc[p,comp].astype(float);k=v.notna()&(v>4)
            if k.sum()<6:continue
            w=np.ones(k.sum())
            for _ in range(5):b,a=np.polyfit(v[k],R[k],1,w=np.sqrt(w));e=R[k]-(a+b*v[k]);sc=max(1.48*np.median(abs(e)),.04);w=1/(1+(e/(2*sc))**2)
            O[p]=(a+b*X.loc[p].astype(float)).rename(p),sc
        M=pd.DataFrame([o[0] for o in O.values()]);R=.0*R+M[comp].median();R=(R-R.mean())*(C.R.reindex(comp).std()/R.std())+C.R.reindex(comp).mean()
    return M[tgt],Y.reindex(M.index),pd.Series({p:o[1] for p,o in O.items()})
inn=lambda y:(y>1982.2)&(y<1984.08)
import sys
for fr in[float(sys.argv[1])]:
    out=[]
    for t in['T']+list(range(len(C))):
        try:m,y,sc=solve(fr,t)
        except Exception as e:print(t,repr(e)[:80]);continue
        g=sc<.35;i=m[inn(y)&g].dropna();pre=m[(y<1981.9)&g].dropna();post=m[(y>1984.13)&g].dropna();o=pd.concat([pre,post])
        out.append((t,round(C.R[t],2) if t!='T' else 7.83,round(i.median()-o.median(),2),round(1.25*np.hypot(i.std()/len(i)**.5,o.std()/len(o)**.5),2),len(i),len(pre),len(post),round(i.median()-post.median(),2) if len(post) else None,round(i.median()-pre.median(),2)))
        if t=='T' and fr==.4:print(pd.DataFrame(dict(y=y.round(2),m=m.round(2),sc=sc.round(2))).sort_values('y').T.to_string())
    out=pd.DataFrame(out,columns='star R in-out err nin npre npost in-post in-pre'.split());print('thr',fr);print(out.to_string());print('calib sd',out['in-out'][1:].std().round(2))
