
"""Forecast of the two line-up times from a Gaia DR4 orbit. Gaia DR4 t_periastron counts from J2017.5, so BTJD = t + 936.875."""
import numpy as np
def conj(P,Tp,e,w,ang):
    nu=np.radians(ang)-np.radians(w);E=2*np.arctan2(np.sqrt(1-e)*np.sin(nu/2),np.sqrt(1+e)*np.cos(nu/2));M=E-e*np.sin(E);return Tp+936.875+P*M/(2*np.pi)
def draws(r,n=1000,seed=1):
    g=np.random.default_rng(seed);z=lambda m,s:m+(0 if not(s==s) or s>1e5 else s)*g.standard_normal(n)
    return z(r.period,r.period_error),z(r.t_periastron,r.t_periastron_error),np.clip(z(r.eccentricity,r.eccentricity_error),0,.95),z(r.arg_periastron if r.arg_periastron==r.arg_periastron else 0,min(r.arg_periastron_error if r.arg_periastron_error==r.arg_periastron_error else 0,180))
def near(r,t,ang):
    """nearest forecast to time t, and forecast error there: Gaia phase error (from the draws, near mid-mission) plus period drift"""
    P,Tp,e,w=draws(r);w0=r.arg_periastron if r.arg_periastron==r.arg_periastron else 0
    c0=conj(r.period,r.t_periastron,min(r.eccentricity,.95),w0,ang);k=np.round((t-c0)/r.period);c=c0+k*r.period
    d=conj(P,Tp,e,w,ang);d=d-P*np.round((d-c0)/P)+k*P
    lo,hi=np.percentile(d,[16,84]);return c,lo,hi
