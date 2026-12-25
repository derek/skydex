import pandas as pd,numpy as np,glob,sys
from astropy.coordinates import SkyCoord; import astropy.units as u
def load(d):
    t=pd.concat([pd.read_csv(f,dtype={'ab_flags':str,'cc_flags':str}) for f in glob.glob(f'/root/cold/{d}/*.csv')]).drop_duplicates('source_name')
    t['pm']=np.hypot(t.pmra,t.pmdec); t['e']=np.sqrt((t.pmra*t.sigpmra)**2+(t.pmdec*t.sigpmdec)**2)/t.pm; t['sn']=t.pm/t.e; t['c']=t.w1mpro-t.w2mpro
    return t
K='/root/cold/known/'
a=pd.read_csv(K+'sx_catalogue.csv'); b=pd.read_csv(K+'sx_known_dwarfs.csv'); c=pd.read_csv(K+'ucs_main.csv',low_memory=False)
c['ra_']=pd.to_numeric(c.ra_j2000_formula,errors='coerce');c['de_']=pd.to_numeric(c.dec_j2000_formula,errors='coerce');c=c[c.ra_.notna()&c.de_.notna()]
kn=pd.concat([pd.DataFrame(dict(n=a.designation+' '+a.status+' '+a.spt.astype(str),ra=a.ra_catwise,dec=a.dec_catwise)),pd.DataFrame(dict(n=b.name+' known '+b.lit_type.astype(str),ra=b.sx_ra,dec=b.sx_dec)),pd.DataFrame(dict(n=c.name+' UCS',ra=c.ra_,dec=c.de_))]) if False else pd.concat([pd.DataFrame(dict(n=a['designation']+' '+a['status']+' '+a['spt'].astype(str),ra=a.ra_catwise,dec=a.dec_catwise)),pd.DataFrame(dict(n=b['name']+' known '+b['lit_type'].astype(str),ra=b.sx_ra,dec=b.sx_dec)),pd.DataFrame(dict(n=c['name']+' UCS',ra=c.ra_,dec=c.de_))])
nm=pd.read_csv(K+'names_all.csv'); kn=pd.concat([kn,pd.DataFrame(dict(n=nm['n']+' in '+nm['src'].str.replace('src_','').str[:22],ra=nm.ra,dec=nm.dec))])
kc=SkyCoord(kn.ra.values*u.deg,kn.dec.values*u.deg)
def known(t,r=40):
    i,s,_=SkyCoord(t.ra.values*u.deg,t.dec.values*u.deg).match_to_catalog_sky(kc)
    t['known']=np.where(s.arcsec<r,kn.n.values[i],''); t['ksep']=s.arcsec; return t
def pre(t):
    # checks a true mover passes: motion fit is better than the still fit, brighter in the motion fit, position and motion agree
    dt=(57170-t.meanobsmjd)/365.25; cd=np.cos(np.radians(t.dec))
    off=np.hypot((t.ra_pm-t.ra)*cd*3600-t.pmra*dt,(t.dec_pm-t.dec)*3600-t.pmdec*dt)
    rs=t.w2snr/np.interp(t.w2mpro,[13,14,15,15.5,16,16.5],[50,45,32,23,16,11])
    return t[(t.ab_flags=='00')&(t.nb<=3)&(t.rchi2_pm<1.5)&(t.w2snr>9)&(t.sn>4.1)&(t.w2mpro_pm<=t.w2mpro)&(t.rchi2-t.rchi2_pm>.045)&((rs>.8)|(t.sn>20))&((off<.35)|(t.pm>.7))&(t.w2mpro>8)]
if __name__=='__main__':
    d,smin=sys.argv[1],float(sys.argv[2]); t=load(d); print(len(t),'rows')
    g=t[(t.sn>smin)&(t.ab_flags=='00')&(t.w2snr>8)&(t.rchi2_pm<2)&(t.w2mpro>8)]
    g=known(g.copy()); print(len(g),'pass',(g.known!='').sum(),'known')
    print(g.sort_values('sn',ascending=False)[['source_name','glat','w1mpro','w2mpro','c','pmra','pmdec','pm','sn','cc_flags','nb','w2rchi2','rchi2','rchi2_pm','w2snr','known']].head(60).to_string())
