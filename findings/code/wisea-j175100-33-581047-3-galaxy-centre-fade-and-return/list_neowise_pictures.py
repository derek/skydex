import sys,os; sys.path.insert(0,os.getcwd())
from gonepic import *
RA,DE=267.75138,-58.17984; o=[]
for y,e in ((1,1),(6,6),(10,10),(11,11)): o.append(frames(RA,DE,y).assign(ep=e))
pd.concat(o).to_pickle('look/frames.pkl'); print(pd.concat(o).groupby('ep').mjd.agg(['size','min','max']))
