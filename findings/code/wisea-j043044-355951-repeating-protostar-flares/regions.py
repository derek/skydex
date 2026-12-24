
import numpy as np,healpy as hp
from astropy.coordinates import SkyCoord
# name, RA, Dec, radius (deg): nurseries away from the Milky Way's mid-plane
C=[('Orion A',84,-6.5,3.5),('Orion A south',86,-9,3),('Orion B',86.3,0.5,3.5),('Lambda Ori',83.8,10,5),('Orion west',77.5,-5.5,3),('Mon R2',92.5,-6.3,3.5),('NGC 2264',100,9.8,2.5),('Taurus east',69,26,4.5),('Taurus west',64.5,27.5,3.5),('Taurus south',68.5,18,3),('Auriga clouds',74.5,30.5,3),('Perseus west',52.5,31,3.2),('Perseus east',56,32,2.5),('California',63,37.5,3.5),('California east',67.5,35.5,2.5),
('Cepheus Flare N',314,77.5,3),('Cepheus Flare W',313,68,3.5),('Cepheus Flare E',338,75,3.2),('Cepheus L1219',333.5,70,2.5),('Cepheus NW',323,67,2.5),('L1340',37.5,73,2),('IC 5146',328,47.3,2.5),('Lacerta',338.7,40.6,2.5),('Cygnus OB7',314.5,52.5,2.5),
('Ophiuchus',247,-24.3,3.5),('Ophiuchus east',250.5,-23.5,3),('Ophiuchus north',250,-14.5,3.5),('Upper Sco',242,-20,3),('Pipe',261,-26.5,3),('Lupus I',235.5,-34.2,2.5),('Lupus III',242.3,-39,2.8),('Lupus V VI',245.5,-38,2.8),('Lupus II IV',240,-41.8,2.2),('CrA',285.8,-37,2.5),('Serpens',277.7,1,3),('Aquila rift',279.5,-3,3.5),('Serpens south west',275,-4,3),('Aquila east',285.5,-4.5,3),('L483 L572',274.5,-8,3),
('Cham I',166.5,-76.8,2.5),('Cham II',195,-77.3,2.5),('Cham III',188,-79.8,2.5),('Musca',186.5,-71.5,2.2),('Circinus',225.5,-63.2,2.2),('CG30 Gum',122.3,-36,2.5),('CG4 Gum',113.5,-47,2),('CG12',209.4,-39.9,1.5),('Norma B228',235.5,-51.5,2),('L1251 far',345,72,2.5)]
def pats():
    P={}
    for n,r,d,q in C:
        for p in hp.query_disc(32,hp.ang2vec(r,d,lonlat=True),np.radians(q),inclusive=False,nest=True): P.setdefault(int(p),n)
    return P
