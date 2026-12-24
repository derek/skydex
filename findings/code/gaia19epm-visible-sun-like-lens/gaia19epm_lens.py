"""Is the bright star Gaia DR4 2054551245900212096 itself the lens of the flare Gaia19epm (2019)?
Standalone: needs numpy, scipy, pandas and the CSV files beside it. Runs in about a minute.
Lens star: Gaia position, parallax, motion. Far star: free parallax and motion with loose priors.
Einstein radius (mas) = sqrt(8.144 * weight in Suns * (parallax of lens - parallax of far star)).
Light of each colour = far*A(t) + near. Position = lens + W(t)*(image centre - lens), W = share of the G light."""
import numpy as np,pandas as pd,os
from scipy.optimize import least_squares
H=os.path.dirname(os.path.abspath(__file__));D=lambda f:os.path.join(H,f)
RA,DEC,TP=304.85030392730533,33.00672288410973,8753.555384854786   # TP: peak time, JD-2450000
def sun(t):   # Earth to Sun, au
    n=t+2450000-2451545.;g=np.radians(357.528+.9856003*n);L=np.radians(280.46+.9856474*n);l=L+np.radians(1.915*np.sin(g)+.02*np.sin(2*g))
    r=1.00014-.01671*np.cos(g)-.00014*np.cos(2*g);e=np.radians(23.4393);return np.array([r*np.cos(l),r*np.sin(l)*np.cos(e),r*np.sin(l)*np.sin(e)]).T
a,d=np.radians(RA),np.radians(DEC);E=np.array([-np.sin(a),np.cos(a),0]);N=np.array([-np.sin(d)*np.cos(a),-np.sin(d)*np.sin(a),np.cos(d)])
S0=sun(np.array([TP]))[0]
light=pd.read_csv(D('light_points.csv'));pos=pd.read_csv(D('gaia_position_points.csv'))
B=[(b,g.t.values,g.flux.values,g.err.values) for b,g in light.groupby('series',sort=False)]
def unpack(p):
    q=dict(zip('dE dN lnM piS muSE muSN piL muE muN'.split(),p));q['mE']=q['muE']-q['muSE'];q['mN']=q['muN']-q['muSN'];q['th']=np.sqrt(8.144*np.exp(q['lnM'])*max(q['piL']-q['piS'],1e-4));return q
def sep(t,q):   # near star minus far star, mas, east and north
    y=(t-TP)/365.25;s=sun(t)-S0;pr=q['piL']-q['piS'];return q['dE']+q['mE']*y+pr*(s@E),q['dN']+q['mN']*y+pr*(s@N)
def amp(u2):u2=u2+1e-9;return (u2+2)/np.sqrt(u2*(u2+4))
def model(p,lens=True):
    q=unpack(p);R=[];share={}
    for b,t,f,e in B:
        x,y=sep(t,q);A=amp((x*x+y*y)/q['th']**2) if lens else np.ones(len(t));M=np.c_[A-1,np.ones(len(t))]/e[:,None];c=np.linalg.lstsq(M,f/e,rcond=None)[0]
        if c[0]<0:c=np.array([0,np.sum(f/e**2)/np.sum(1/e**2)])
        R.append((f-c[0]*(A-1)-c[1])/e);share[b]=c[0]/c[1]
    fs=np.clip(share['Gaia G'],0,1);t,psi,pf,w,e=pos[['t','scan_angle_rad','parallax_factor','along_scan_mas','err_mas']].values.T
    x,y=sep(t,q);u2=(x*x+y*y)/q['th']**2;A=amp(u2);W=fs*A/(fs*A+1-fs);k=-(u2+3)/(u2+2)*W;yr=(t-TP)/365.25
    m=q['piL']*pf+q['muE']*yr*np.sin(psi)+q['muN']*yr*np.cos(psi)+k*(x*np.sin(psi)+y*np.cos(psi))
    X=np.c_[np.sin(psi),np.cos(psi)]/e[:,None];z=(w-m)/e;R.append(z-X@np.linalg.lstsq(X,z,rcond=None)[0]);return R,share,q
def fit(weight=None,start_M=1.):
    """weight=None: weight free. weight=(value, error in ln): held to the star's own light."""
    def fun(p):
        R,_,q=model(p);pr=[(q['muSE']+2.8)/2,(q['muSN']+4.8)/2,(q['piS']-.2)/.12]
        if weight:pr.append((p[2]-np.log(weight[0]))/weight[1])
        return np.nan_to_num(np.concatenate(R+[np.array(pr)]),nan=1e3)
    best=None
    for u in(.15,.4,.8):
        for x in np.arange(0,2*np.pi,np.pi/4):
            th=np.sqrt(8.144*start_M*1.4);r=least_squares(fun,[u*th*np.sin(x),u*th*np.cos(x),np.log(start_M),.2,-2.8,-4.8,1.535,-10.516,8.741],x_scale=[.3,.3,.1,.05,1,1,.05,.2,.2],max_nfev=50)
            if best is None or r.cost<best.cost:best=r
    best.sd=np.sqrt(np.diag(np.linalg.pinv(best.jac.T@best.jac)));return best
if __name__=='__main__':
    for name,w in(('Weight held to its light (1.05 Suns, 15%)',(1.05,.15)),('Weight free',None)):
        r=fit(w);R,share,q=model(r.x);mu=np.hypot(q['mE'],q['mN']);print('\n'+name);print(' chi2 %.1f for %d points'%(2*r.cost,sum(map(len,R))))
        print(' weight %.2f Suns (%.2f to %.2f), Einstein radius %.2f mas, crossing time %.1f d, relative motion %.1f mas/yr'%(np.exp(r.x[2]),np.exp(r.x[2]-r.sd[2]),np.exp(r.x[2]+r.sd[2]),q['th'],q['th']/mu*365.25,mu))
        print(' far star share of light:',{k:round(float(v),3) for k,v in share.items()})
        if w:
            nw=pd.read_csv(D('neowise_visits.csv'));x,y=sep(nw.mjd.values+.5-50000,q);A=amp((x*x+y*y)/q['th']**2)
            for m,s in(('w1','s1'),('w2','s2')):
                f=10**(-.4*(nw[m]-nw[m].median())).values;e=np.hypot(nw[s],.012).values*f/1.0857;M=np.c_[A-1,np.ones(len(f))]/e[:,None];c=np.linalg.lstsq(M,f/e,rcond=None)[0]
                print(' NEOWISE %s: far star share %.2f, chi2 %.1f, flat line %.1f, for %d visits'%(m.upper(),c[0]/c[1],np.sum((f/e-M@c)**2),np.sum(((f-np.average(f,weights=e**-2))/e)**2),len(f)))
            t=1544.5+365.25*27;x,y=sep(np.array([t]),q);print(' 1 Jan 2027: far star %.0f mas away at position angle %.0f deg'%(np.hypot(x,y)[0],np.degrees(np.arctan2(-x,-y))[0]%360))
