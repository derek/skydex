import numpy as np,pandas as pd
D=49590*3.0857e18; h,k,c=6.626e-27,1.381e-16,2.998e10; AU=1.496e13; L=2850*3.828e33; sg=5.67e-5
B=lambda l,T:2*h*(c/(l*1e-4))**3/c**2/(np.exp(14388/l/T)-1)
print('R* AU',np.sqrt(L/(4*np.pi*sg*3300**4))/AU)
for T in (1200,1600): print('visible hot gas area as disc radius AU',T,round(D*np.sqrt(.65e-26/np.pi/B(3.1,T))/AU,2))
# full shell reprocessing all light: which T allowed by <=0.95 mJy at 4.96 and 0.13 at 4.1um
for T in np.arange(180,420,20):
    R=np.sqrt(L/(4*np.pi*sg*T**4)); f=[np.pi*B(l,T)*(R/D)**2/1e-26 for l in (4.1,4.96)]; print(T,'R',round(R/AU),'AU','mJy 4.1/4.96',np.round(f,3),'speed km/s if thrown off Jan 2022, seen by Apr2024:',round(R/1e5/(2.25*3.156e7)))
for r in (3,5,10,20): Tg=278.3*2850**.25/np.sqrt(r); f=np.pi*B(4.96,Tg)*(np.sqrt(L/(4*np.pi*sg*Tg**4))/D)**2/1e-26; print('dust at',r,'AU T',round(Tg),'full cover 4.96um mJy',round(f,1),'max cover %',round(95/f,1))
from math import pi
for q,n in ((1,'equal mass'),(.5,'half'),(.25,'quarter')):
    rl=.49*q**(2/3)/(.6*q**(2/3)+np.log(1+q**(1/3))); print(n,'Roche/a',round(rl,3),'min period yr if dark 4.8 yr so far',round(2*pi*4.8/(2*rl)))
