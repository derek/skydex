import sys,os
sys.path.insert(0,os.getcwd())
from gone import *
def hist(RA,DE,rad=14/60,tag=None):
    pix=int(hp.ang2pix(32,RA,DE,nest=True,lonlat=True))
    def y(k):
        d=load(pix,k,["ra","dec","w1mpro","w2mpro","w1sigmpro","w2sigmpro","mjd","qual_frame","cc_flags","scan_id","frame_num"]); x=(d.ra-RA)*np.cos(np.radians(DE)); r=np.hypot(x,d.dec-DE); return d[r<rad].assign(year=k,s=r*3600)
    with ThreadPoolExecutor(6) as ex: D=pd.concat(ex.map(y,range(1,12)))
    if tag: D.to_pickle(f'nbw_{tag}.pkl')
    H=D[(D.s<3)&(D.qual_frame>0)].sort_values('mjd'); H=H.assign(visit=(H.mjd.diff()>30).cumsum()); return D,H.groupby('visit').agg(mjd=('mjd','median'),n=('mjd','size'),w1=('w1mpro','median'),w2=('w2mpro','median'),s=('s','median')).round(3)
if __name__=='__main__':
    D,h=hist(float(sys.argv[1]),float(sys.argv[2]),tag=sys.argv[3]); print(sys.argv[3]); print(h.to_string())
