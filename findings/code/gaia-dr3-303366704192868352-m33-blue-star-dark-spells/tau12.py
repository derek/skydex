"""Magnitude of the star on each Tautenburg plate cut-out, from LGGS stars of known blue magnitude on the same plate (method of hunts 13 and 15)."""
import os,sys,io,glob,warnings; warnings.filterwarnings('ignore')
import numpy as np,pandas as pd
from astropy.io import fits; from astropy.wcs import WCS; from scipy.spatial import cKDTree
from scipy.ndimage import median_filter,gaussian_filter,zoom
RA,DE=23.565429,30.575842
def lggs(rad=.1):
    L=[l for l in open('data/lg_J_AJ_131_2478_table5.tsv') if not l.startswith('#') and l.strip()]
    d=pd.read_csv(io.StringIO(L[0]+''.join(L[3:])),sep='\t',skipinitialspace=True,low_memory=False)
    for c in d.columns[1:]: d[c]=pd.to_numeric(d[c],errors='coerce').where(lambda s:abs(s)<90)
    d=d.dropna(subset=['_RAJ2000','Vmag']); d['B']=d.Vmag+d['B-V'].where(abs(d['B-V'])<3); d['V']=d.Vmag; d['U']=d.B+d['U-B'].where(abs(d['U-B'])<3)
    return d[(abs(d['_RAJ2000']-RA)*np.cos(np.radians(DE))<rad)&(abs(d['_DEJ2000']-DE)<rad)].copy()
src=open('/mnt/project-files/vanish-hunt-15/code/cfht15.py').read(); exec(src[src.index('def vote'):src.index('def phot')])
s=open('/mnt/project-files/vanish-hunt-13/code/tau13.py').read(); exec(s[s.index('def meas'):].replace('L=comps(.095,ra,de) if L is None else L','L=lggs() if L is None else L').replace("return dict(mag=mg","return dict(M=M,F=F,mag=mg"))
LL=lggs()
def one(f):
    try: r=meas(f,'B',L=LL)
    except Exception as e: return dict(plate=os.path.basename(f)[3:-5],why=repr(e)[:80])
    if r is None: return dict(plate=os.path.basename(f)[3:-5],why='no match')
    r.pop('M');r.pop('F'); return dict(plate=os.path.basename(f)[3:-5],**r)
