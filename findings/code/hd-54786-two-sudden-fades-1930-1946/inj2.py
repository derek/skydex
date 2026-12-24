"""Plant fades into real plate histories and count how many the search gets back.
short: 0.85 mag, about 0.3 yr wide (the HD 54786 kind); mid: 1 mag, 0.47 yr (the 2019-20 Betelgeuse kind); slow: 1 mag, 4.3 yr (the IRAS 12515-6241 kind)."""
import sys;sys.path.insert(0,'code')
from scan import *
KIND=dict(short=(0.85,110,'short'),mid=(1.0,170,'short'),slow=(1.0,1570,'long'))
def g1(p):
    k=os.path.basename(p)[:-4]
    try:c=clean(pd.read_pickle(p)[2])
    except Exception:return []
    if c is None:return []
    d=c[0];g=c[1].sort_values('jd');rng=np.random.default_rng(int(k[2:]));o=[]
    for kd,(D,T,md) in KIND.items():
        C=rng.uniform(g.jd.min()+1000,g.jd.max()-1000);f=lambda t:D*np.exp(-.5*((t-C)/np.where(t<C,T*.6,T*.4)*1.1774)**2)
        h=g.copy();h['m']=h.m+f(h.jd);q=d.copy();q['m']=q.m+f(q.date_jd)
        e,_=events(win(h,**MODES[md]),1,z=4 if md=='short' else 3);hit=[x for x in e if abs(x['jd']-C)<max(200,T/2)]
        nb=max([series_ok(q,x,md,1)[1] for x in hit],default=0);o.append((k,kd,2000+(C-2451545)/365.25,bool(hit),nb))
    return o
if __name__=='__main__':
    P=sorted(glob.glob('work/lc/*.pkl'))[::3]
    with Pool(3) as p:R=[x for r in p.imap_unordered(g1,P,chunksize=6) for x in r]
    r=pd.DataFrame(R,columns='k kind yr found nser_agree'.split());r.to_csv('work/planted.csv',index=False)
    r['ok3']=r.nser_agree>=3;print(r.groupby('kind')[['found','ok3']].agg(['mean','size']).round(3));print(r.assign(dec=(r.yr//10)*10).pivot_table(index='dec',columns='kind',values='found').round(2))
