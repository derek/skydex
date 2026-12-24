
import sys; sys.path.insert(0,'.cache'); from cfht15 import *; from multiprocessing import Pool
S=pd.read_csv('.cache/cfht_sel.csv'); T={'a':(11.09125,41.8571389),'b':(10.97317,41.88979)}; LL={k:comps(.07,*v) for k,v in T.items()}
J=[(k,i) for k in T for i in range(len(S))]
def one(a):
    k,i=a; r=S.iloc[i]; f=f'.cache/cf{k}/{r.oid}.fits'; out=[]
    if not os.path.exists(f): return out
    b={'u':'U','g':'B','r':'R','i':'I'}[r.band[0]]
    for h in fits.open(f):
        if h.data is None or h.data.ndim!=2: continue
        w=WCS(h.header); x,y=w.all_world2pix(*T[k],0)
        if not(20<x<h.data.shape[1]-20 and 20<y<h.data.shape[0]-20): continue
        try: q=phot(h.data.astype(float),w,LL[k],b,targets=(T[k],))
        except Exception as e: q=None
        if q is None: continue
        F,E,P,s,n=q[0][0]; M=mag(F,E,P,.2); M2=mag(F,E,P,.8); out.append((k,r.band,round(r.yr,2),r.oid,b,*[round(float(z),3) for z in (M[0],M2[0],M[1],M[2])],n,round(s,3)))
    return out
if __name__=='__main__':
    with Pool(4) as p: R=[a for q in p.map(one,J) for a in q]
    pd.DataFrame(R,columns='star filter yr obs band mag02 mag08 err lim n scat'.split()).to_csv('.cache/cf_phot.csv',index=False)
