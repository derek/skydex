
"""Star sizes and tilt of HD 87416 Aa,Ab from four TESS eclipses, with the orbit shape held at Tokovinin (2020)."""
import numpy as np, pandas as pd
G_=6.6743e-11; MS=1.98841e30; RS=6.957e8
K1,K2,E,W,P=65.400,80.300,.8294,90.74,44.51630982
A_SINI=(K1+K2)*1e3*P*86400*np.sqrt(1-E**2)/(2*np.pi)/RS       # solar radii
def orbit(t,inc,e=E,w=np.radians(W),p=P):
    """Separation on the sky in units of a; t in days from conjunction (eclipse middle)."""
    nu0=np.pi/2-w; EA=2*np.arctan(np.sqrt((1-e)/(1+e))*np.tan(nu0/2)); tc=(EA-e*np.sin(EA))*p/2/np.pi
    M=2*np.pi*((np.asarray(t)+tc)/p); M=(M+np.pi)%(2*np.pi)-np.pi; x=M+.85*e*np.sign(np.sin(M))
    for _ in range(60): x=x-(x-e*np.sin(x)-M)/(1-e*np.cos(x))
    nu=2*np.arctan2(np.sqrt(1+e)*np.sin(x/2),np.sqrt(1-e)*np.cos(x/2)); r=1-e*np.cos(x)
    return r*np.sqrt(np.clip(1-(np.sin(nu+w)*np.sin(inc))**2,0,None)),np.sin(nu+w)
_r=(np.arange(300)+.5)/300
def hidden(d,r1,r2,u1,u2):
    """Share of star 1's light hidden by star 2 (quadratic limb darkening, ring by ring)."""
    R=_r*r1; mu=np.sqrt(1-_r**2); I=(1-u1*(1-mu)-u2*(1-mu)**2)*_r
    d=np.maximum(np.asarray(d,float),1e-9)[:,None]; c=(d**2+R**2-r2**2)/(2*d*R)
    return (I*np.arccos(np.clip(c,-1,1))/np.pi).sum(1)/I.sum()
def model(t,r1,r2,inc,L1,u1,u2,e=E,w=np.radians(W)):
    d,_=orbit(t,inc,e,w); return 1-L1*hidden(d,r1,r2,u1,u2)
