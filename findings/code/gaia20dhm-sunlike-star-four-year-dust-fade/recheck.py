"""Recomputes the main numbers for Gaia20dhm from the tables beside this file. Needs numpy and pandas."""
import sys,pathlib,numpy as np,pandas as pd
H=pathlib.Path(__file__).resolve().parent; T=H if (H/'gaia_alerts_light_curve.csv').exists() else H.parent/'tables'; r=lambda n:pd.read_csv(T/n)
a=r('gaia_alerts_light_curve.csv'); i=a.percent.idxmin(); print('Gaia: lowest %.1f%% of normal at MJD %.1f'%(a.percent[i],a.mjd[i])); q=a[a.mjd.between(59047,59051)]; print('July 2020: %.0f%% to %.0f%%'%(q.percent.min(),q.percent.max()))
q=q.sort_values('mjd'); f=q.percent.values/100; t=q.mjd.values*86400; k=np.argmax(np.where(np.diff(t)<90000,abs(np.diff(f))/np.diff(t),0)); v=np.pi/2*0.996*6.957e5*abs(f[k+1]-f[k])/(t[k+1]-t[k]); print('slowest speed for an opaque straight edge: %.1f km/s, circular orbit no wider than %.0f AU'%(v,887/v**2))
n=r('neowise_visits.csv'); p=n[n.mjd<57700]; w0=np.average(p.w1,weights=p.n); j=n[n.mjd.between(59050,59100)].iloc[0]; print('NEOWISE 3.4 um: %.3f to %.3f, a drop of %.2f +- %.2f mag'%(w0,j.w1,j.w1-w0,j.e1))
s=r('spherex_by_image.csv'); s=s[s.lam.between(.75,1.7)]; print('SPHEREx, share of normal light:',s.groupby('ep').ratio.median().round(2).to_dict())
b=r('light_blocked_by_colour.csv'); x=np.log(b.wavelength_nm); w=(b.light_blocked/b.error)**2; m=np.average(x,weights=w); y=np.log(b.light_blocked); sl=lambda y:-(w*(x-m)*y).sum()/(w*(x-m)**2).sum(); print('steepness with colour, straight-line fit in logs: star %.2f, usual dust %.2f'%(sl(y),sl(np.log(b.usual_dust))))
u=r('allwise_similar_stars.csv'); c=u.W1mag-u.W2mag; print('similar stars as red as 0.146 in W1-W2: %d of %d'%((c>=.1459).sum(),len(c)))
