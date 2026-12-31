
import os,requests,io,numpy as np,pandas as pd
W=os.environ['CS_WORKDIR'];C=W+'/.cache/macho'
def readbin(fn):
    b=open(fn,'rb').read();p=0;L=[]
    while p<len(b):
        F,TL,s,N,pl,_=[int(v) for v in np.frombuffer(b,'i4',6,p)];p+=24;te,u0,tt=np.frombuffer(b,'f4',3,p);p+=12
        r=np.frombuffer(b,'f4',12,p);p+=60
        T=np.frombuffer(b,'f8',N,p);p+=8*N;a=[]
        for k in range(4):a.append(np.frombuffer(b,'f4',N,p));p+=4*N
        Q=np.frombuffer(b,'i2',4*N,p).reshape(N,4);p+=8*N
        L.append(dict(F=F,TL=TL,s=s,plant=pl,te=te,u0=u0,t0=tt,rb=r[0],bb=r[1],scr=r[2],scb=r[3],S1=r[4],S2=r[5],Sb=r[6],Sr=r[7],ta=r[8],tb=r[9],outr=r[10],outb=r[11],T=T,mr=a[0],er=a[1],mb=a[2],eb=a[3],Q=Q))
    return L
def gq(q,timeout=170):
    r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data={'REQUEST':'doQuery','LANG':'ADQL','FORMAT':'csv','QUERY':q},timeout=timeout)
    if r.status_code!=200: raise RuntimeError(r.status_code,r.text[:300])
    return pd.read_csv(io.StringIO(r.text),dtype={'source_id':str})
