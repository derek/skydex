"""HD 18955: one model for the published speeds, the published star-to-star positions and the five TESS eclipses."""
import numpy as np, pandas as pd, os
GM=1.32712440018e20; RS=6.957e8; AU=1.495978707e11; C=299792458.
here=os.path.dirname(os.path.abspath(__file__))
_r=(np.arange(200)+.5)/200
def hidden(d,r1,r2,u1,u2):
    """Share of a star's light (radius r1, quadratic limb darkening) hidden by a star of radius r2 at distance d."""
    out=np.zeros(len(d)); k=d<r1+r2
    if k.any():
        R=_r*r1; mu=np.sqrt(1-_r**2); I=(1-u1*(1-mu)-u2*(1-mu)**2)*_r; x=np.maximum(d[k],1e-9)[:,None]
        out[k]=(I*np.arccos(np.clip((x**2+R**2-r2**2)/(2*x*R),-1,1))/np.pi).sum(1)/I.sum()
    return out
def true_anomaly(t,P,T,e):
    M=2*np.pi*((np.asarray(t,float)-T)/P); n=np.round(M/2/np.pi); M=M-2*np.pi*n; x=M+.85*e*np.sign(np.sin(M))
    for _ in range(40): x=x-(x-e*np.sin(x)-M)/(1-e*np.cos(x))
    return 2*np.arctan2(np.sqrt(1+e)*np.sin(x/2),np.sqrt(1-e)*np.cos(x/2)),1-e*np.cos(x),n
# times in BJD-2450000; T = closest approach near the TESS years; n = orbits since then
NAMES='P T e w inc K1 K2 g1p g2p g1n g2n a_mas Om r1 r2 L2L1 ua1 ub1 ua2 ub2'.split()
def unpack(p): return dict(zip(NAMES,p))
def GRrate(q):                                   # turning of the long axis from general relativity, rad per orbit
    a=(q['K1']+q['K2'])*1e3*q['P']*86400*np.sqrt(1-q['e']**2)/2/np.pi; Mt=(2*np.pi/q['P']/86400)**2*a**3
    return 6*np.pi*Mt/C**2/a/(1-q['e']**2)
def sky(t,q,dw=None):
    nu,r,n=true_anomaly(t,q['P'],q['T'],q['e']); w=np.radians(q['w'])+(GRrate(q) if dw is None else dw)*n; return nu+w,r,w
def light(t,q,dw=None):
    f,r,_=sky(t,q,dw); i=np.radians(q['inc']); d=r*np.sqrt(np.clip(1-(np.sin(f)*np.sin(i))**2,0,None)); z=np.sin(f)
    L1=1/(1+q['L2L1']); y=np.ones(len(d)); a=z>0; b=~a
    y[a]-=L1*hidden(d[a],q['r1'],q['r2'],q['ua1'],q['ub1']); y[b]-=(1-L1)*hidden(d[b],q['r2'],q['r1'],q['ua2'],q['ub2']); return y
def speeds(t,q,new,dw=None):
    f,r,w=sky(t,q,dw); g1=np.where(new,q['g1n'],q['g1p']); g2=np.where(new,q['g2n'],q['g2p']); c=np.cos(f)+q['e']*np.cos(w)
    return g1+q['K1']*c,g2-q['K2']*c
def place(t,q,dw=None):                          # star 2 from star 1: north, east (mas)
    f,r,w=sky(t,q,dw); f=f+np.pi; r=r*q['a_mas']; O=np.radians(q['Om']); ci=np.cos(np.radians(q['inc']))
    return r*(np.cos(O)*np.cos(f)-np.sin(O)*np.sin(f)*ci),r*(np.sin(O)*np.cos(f)+np.cos(O)*np.sin(f)*ci)
