import sys,os; sys.path.insert(0,os.getcwd())
from gone import *
RA,DE=267.75138,-58.17984; pix=int(hp.ang2pix(32,RA,DE,nest=True,lonlat=True))
def y(k):
    d=load(pix,k,["ra","dec","w1mpro","w2mpro","mjd"]); x=(d.ra-RA)*np.cos(np.radians(DE)); r=np.hypot(x,d.dec-DE)*60; return d[r<14].assign(year=k)
with ThreadPoolExecutor(3) as ex: D=pd.concat(ex.map(y,range(1,12)))
D.to_pickle('nbw.pkl'); print(len(D))
