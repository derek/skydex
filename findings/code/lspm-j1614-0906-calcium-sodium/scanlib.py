
import numpy as np
GW_SV=10**(3.5570+1e-4*np.arange(4400)); GW_DE=np.concatenate([3600+.8*np.arange(2751),5760+.8*np.arange(2326),7520+.8*np.arange(2881)])
SIG=np.array([2.,4.,8.,14.]); cK=299792.458
LIN={'Li':[6709.7],'NaD':[5891.58,5897.56],'K':[7667.0,7701.1],'CaI':[4227.9],'CaK':[3934.8],'CaH':[3969.6],'Mgb':[5168.7,5174.1,5185.0],'Ha':[6564.6],'CaIR':[8500.35,8544.44,8664.52],'FeII':[5170.5],'OI':[7774.1,7776.3,7777.5]}
def lin(w,f,iv,cen,half=170,sig=SIG,dv=np.arange(-300,401,50.),off=(0,),order=3,mask=()):
    lo,hi=min(cen)-half+min(off),max(cen)+half+max(off); m=(w>lo)&(w<hi)&(iv>0)&np.isfinite(f)
    for a,b in mask: m&=~((w>a)&(w<b))
    if m.sum()<150: return None
    o=np.argsort(w[m]); x=w[m][o]; y=f[m][o]; s=np.sqrt(iv[m][o]); u=(x-x.mean())/(np.ptp(x)/2); P=np.vander(u,order+1); k=np.ones(len(x),bool)
    for _ in range(4):
        c=np.linalg.lstsq(P[k]*s[k,None],y[k]*s[k],rcond=None)[0]; r=(y-P@c)*s; q=max(1e-9,1.48*np.median(np.abs(r[k]))); k=np.abs(r)<2.5*q
    ct=P@c
    if np.min(ct)<=0: return None
    q=max(1,q); S=s*ct/q; Y=(y/ct-1)*S; Q,_=np.linalg.qr(P*S[:,None]); Y=Y-Q@(Q.T@Y); out=[]
    for of in off:
        b=(-99,0,0,0)
        for g in sig:
            T=np.exp(-.5*((x[:,None,None]-(np.array(cen)[None,None]*(1+dv/cK)[None,:,None]+of))/g)**2).sum(2)*S[:,None]; T=T-Q@(Q.T@T); t=(T*T).sum(0); ok=t>1e-9
            A=np.where(ok,-(T.T@Y)/np.where(ok,t,1),0); z=A*np.sqrt(t); j=np.argmax(z)
            if z[j]>b[0]: b=(z[j],g,dv[j],A[j])
        out.append(b)
    return out,np.median(s*ct)
