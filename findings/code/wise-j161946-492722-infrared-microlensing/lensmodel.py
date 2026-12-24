
import numpy as np,pandas as pd
from scipy.optimize import least_squares
a0,d0=244.943737,-49.456186;TP=8178.
def sun(t):
    d=np.asarray(t,float)+2450000-2451545.0;g=np.radians((357.529+.98560028*d)%360);q=280.459+.98564736*d;L=np.radians(q+1.915*np.sin(g)+.02*np.sin(2*g));R=1.00014-.01671*np.cos(g)-.00014*np.cos(2*g);e=np.radians(23.439-3.6e-7*d)
    return np.c_[R*np.cos(L),R*np.cos(e)*np.sin(L),R*np.sin(e)*np.sin(L)]
_a,_d=np.radians(a0),np.radians(d0);E=np.array([-np.sin(_a),np.cos(_a),0]);N=np.array([-np.sin(_d)*np.cos(_a),-np.sin(_d)*np.sin(_a),np.cos(_d)])
_v=(sun([TP+1.])[0]-sun([TP-1.])[0])/2
def shift(t):
    x=sun(t)-sun([TP])[0]-np.outer(np.asarray(t)-TP,_v);return x@N,x@E
def A(u2):return (u2+2)/np.sqrt(u2*(u2+4))
def u2f(t,p,sh=None):
    ta=(t-p[0])/np.exp(p[1]);be=np.full(len(t),p[2])
    if sh is not None:ta=ta+p[3]*sh[0]+p[4]*sh[1];be=be+p[3]*sh[1]-p[4]*sh[0]
    return ta**2+be**2+1e-9
D=pd.read_csv('data/joined.csv');tt=D.t.values;y=D.mag.values;er=D.err.values;bd=D.band.values;I=[np.where(bd==b)[0] for b in('w1','w2','K')];SH=shift(tt)
def res(mu,g=0.):
    m=-2.5*np.log10((mu+g)/(1+g));o=np.empty(len(tt))
    for i in I:
        z=y[i]-m[i];w=1/er[i]**2;o[i]=(z-(z*w).sum()/w.sum())/er[i]
    return o
