# Recomputes the quoted numbers from history.csv and fade_by_colour.csv (same folder)
import pathlib,numpy as np,pandas as pd
H=pathlib.Path(__file__).parent; d=pd.read_csv(H/'history.csv'); B=pd.read_csv(H/'fade_by_colour.csv')
now=d[d.year>2018]; m=lambda q,b,t:q[(q.band==b)&(q.telescope==t)].mag.median()
r,i=m(now,'r','ZTF'),m(now,'i','ZTF'); print('bright level after 2018: r %.2f, i %.2f'%(r,i))
di=21.26-i; print('loss at i: %.2f mag = %.0f times'%(di,10**(.4*di)))
g=d[d.telescope=='Gaia']; print('Gaia G: %.2f in 2014.8, %.2f median after 2017.9'%(g.mag.iloc[0],g[g.year>2017.9].mag.median()))
w=d[d.telescope=='NEOWISE']
for b in('W1','W2'): print(b,'2014: %.2f, after 2018: %.2f'%(w[(w.band==b)&(w.year<2015)].mag.median(),w[(w.band==b)&(w.year>2018)].mag.median()))
s=.2; e=B.err**2+s**2
one=min((((B['drop']-a*B.k)**2/e).sum(),a) for a in np.arange(0,15,.01))
two=min((((B['drop']+2.5*np.log10(10**(-.4*a*B.k)+f))**2/e).sum(),a,f) for a in np.arange(10,60,.25) for f in np.arange(.005,.08,.0005))
print('thin dust only: A_V %.1f, chi2 %.1f for 5 degrees of freedom'%(one[1],one[0]))
print('thick dust (A_V %.0f) plus %.1f%% of the light round it: chi2 %.1f for 4 degrees of freedom'%(two[1],100*two[2],two[0]))
