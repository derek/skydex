import sys,os; sys.path.insert(0,os.getcwd())
from gonepic import *
from concurrent.futures import ThreadPoolExecutor as T2
RA,DE=23.45780,30.87818; V=pd.read_csv('m33_wise.csv'); W={1:3,3:8,5:11,7:15,9:20,11:24}
def f(y): d=frames(RA,DE,y); m=V.mjd[W[y]]; d=d[(d.mjd-m).abs()<12]; return d.assign(ep=y)
with T2(6) as ex: F=pd.concat(ex.map(f,W))
F.to_pickle('look/frames_m33.pkl'); print(F.groupby('ep').mjd.agg(['size','min','max']))
