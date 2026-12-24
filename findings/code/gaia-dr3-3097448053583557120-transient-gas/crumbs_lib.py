
import numpy as np
cK=299792.458
WL=np.concatenate([3600+0.8*np.arange(2751),5760+0.8*np.arange(2326),7520+0.8*np.arange(2881)])
ARM=np.concatenate([np.zeros(2751),np.ones(2326),2*np.ones(2881)])
IDX=dict(B=(0,2751),R=(2751,5077),Z=(5077,7958))
# vacuum wavelengths; (centre, window lo, hi, poly degree)
LINES={'CaK':(3934.777,3906,3959,3),'MgII4482':(4482.383,4430,4535,3),'CaI4227':(4227.918,4190,4262,3),'NaD':(5891.583,5850,5935,3),
 'CaT8544':(8544.438,8490,8600,3),'CaT8500':(8500.35,8470,8535,2),'CaT8664':(8664.52,8615,8710,3),'Mgb':(5185.048,5130,5230,3),'SiII6348':(6348.864,6300,6400,3),'OI7774':(7776.3,7700,7850,3)}
ARMOF={'CaK':'B','MgII4482':'B','CaI4227':'B','NaD':'R','CaT8544':'Z','CaT8500':'Z','CaT8664':'Z','Mgb':'B','SiII6348':'R','OI7774':'Z'}
VG=np.arange(-1800,1801,15.)
def scan(f,iv,name,sig=0.95,vg=VG,extra=None):
    """matched filter over velocity: returns EW(A, + = absorption), err, at each vg"""
    l0,lo,hi,deg=LINES[name]; a,b=IDX[ARMOF[name]]; w=WL[a:b]
    m=(w>=lo)&(w<=hi); w=w[m]; f=f[a:b][m].astype(float); iv=iv[a:b][m].astype(float)
    ok=np.isfinite(f)&np.isfinite(iv)&(iv>0)
    if ok.sum()<0.8*len(ok): return None
    s=np.sqrt(np.where(ok,iv,0)); f=np.where(ok,f,0)
    x=(w-0.5*(lo+hi))/(0.5*(hi-lo)); P=np.vander(x,deg+1)
    # continuum, robust: iterate clipping narrow lines for normalisation only
    c=np.linalg.lstsq(P*s[:,None],f*s,rcond=None)[0]
    for _ in range(3):
        r=(f-P@c)*s; k=np.abs(r)<2.5*max(1,1.48*np.median(np.abs(r[ok]))); c=np.linalg.lstsq(P[k]*s[k,None],f[k]*s[k],rcond=None)[0]
    cont=P@c
    if np.median(cont)<=0: return None
    cen=l0*(1+vg/cK); g=np.exp(-0.5*((w[:,None]-cen[None])/sig)**2)*cont[:,None]
    Q,_=np.linalg.qr(P*s[:,None]); y=f*s; T=g*s[:,None]
    y=y-Q@(Q.T@y); T=T-Q@(Q.T@T); tt=(T*T).sum(0)
    good=(cen>lo+3)&(cen<hi-3)&(tt>0)
    amp=np.where(good,(T.T@y)/np.where(tt>0,tt,1),np.nan); err=np.where(good,1/np.sqrt(np.where(tt>0,tt,1)),np.nan)
    k=np.sqrt(2*np.pi)*sig
    # scale errors by local scatter
    r=(f-cont)*s; q=max(1,1.48*np.median(np.abs(r[ok])))
    return -amp*k,err*k*q
def one(args):
    i,f,iv=args; o={'i':i}
    for a,(p,q) in IDX.items():
        ok=iv[p:q]>0; o['sn'+a]=float(np.median(f[p:q][ok]*np.sqrt(iv[p:q][ok]))) if ok.sum()>100 else np.nan
    for n in LINES:
        r=scan(f,iv,n)
        if r is None: continue
        ew,er=r; sn=ew/er; k=np.abs(VG)<=250
        j=np.nanargmax(np.where(k,sn,-99)); o[n+'_ew'],o[n+'_er'],o[n+'_v']=ew[j],er[j],VG[j]
        jm=np.nanargmin(np.where(k,sn,99)); o[n+'_emsn']=-sn[jm]; o[n+'_emv']=VG[jm]
        for t,c0 in (('fA',-1000),('fB',1000)):
            kk=np.abs(VG-c0)<=250; z=np.where(kk,sn,np.nan)
            if np.isfinite(z).any(): o[n+'_'+t]=np.nanmax(z)
    return o
