import requests,json,time
from concurrent.futures import ThreadPoolExecutor
import pandas as pd
U='https://api-lsst.alerce.online/object_api/list_objects'
CL=["SNIa","SESN","SNII","SNIIn","SLSN","TDE","Microlensing","QSO","AGN","Blazar","YSO","CV/Nova","LPV","EA","EB/EW","Periodic-Other","RSCVn","CEP","RRLab","RRLc","DSCT"]
def f(a):
    c,lo,hi=a;p=1;O=[]
    while 1:
        j=None
        for k in range(4):
            try:
                j=requests.get(U,params=dict(survey='ztf',classifier='lc_classifier_BHRF_forced_phot',class_name=c,page_size=200,page=p,firstmjd=[lo,hi],n_det=6),timeout=60).json();j['items'];break
            except Exception as e:j=None;time.sleep(2)
        if j is None: print('fail',a,p);break
        O+=j['items']
        if not j.get('has_next'):break
        p+=1
    return O
J=[(c,lo,lo+60) for c in CL for lo in range(60900,61420,60)]
t=time.time()
with ThreadPoolExecutor(6) as ex: O=[o for x in ex.map(f,J) for o in x]
d=pd.DataFrame(O);d.to_pickle('zlist.pkl');print(len(d),d.oid.nunique(),round(time.time()-t))
print(d.groupby('class_name').agg(n=('oid','size'),st=('stellar','sum')).to_string());print(d.firstmjd.describe())
