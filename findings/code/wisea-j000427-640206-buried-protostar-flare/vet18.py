
import sys,os; sys.path.insert(0,'.'); import sel18,gat,erupt,pandas as pd,numpy as np,time,re
from scipy.spatial import cKDTree
def visits(g):
    g=g[(g.qual_frame>0)&g.w2sigmpro.notna()&~g.cc_flags.astype(str).str[1:2].isin(list('DPHO'))].sort_values('mjd'); 
    v=(g.mjd.diff()>40).cumsum(); q=g.groupby(v); o=pd.DataFrame(dict(yr=2000+(q.mjd.median()-51544.5)/365.25,w1=q.w1mpro.median(),l1=q.w1sigmpro.apply(lambda x:x.isna().mean()),w2=q.w2mpro.median(),n=q.size(),s=q.w2mpro.std())); return o[o.n>=3].reset_index(drop=True)
def jk():
    t=open('jkas.txt').read().replace('−','-').replace('–','-'); C=[]
    for m in re.finditer(r'(\d\d):(\d\d):(\d\d\.?\d*) ([+-]?)(\d\d):(\d\d):(\d\d\.?\d*)',t):
        a=m.groups(); C.append((15*(int(a[0])+int(a[1])/60+float(a[2])/3600),(-1 if a[3]=='-' else 1)*(int(a[4])+int(a[5])/60+float(a[6])/3600)))
    return pd.DataFrame(C,columns=['ra','dec'])
def cands(lo=0.9):
    d,n,k=sel18.load(); p=sel18.pick(d,lo); a=p.w2_1;m=p[['w2_1','w2_6','w2_11']].min(axis=1); f=p[p[['w2_1','w2_6','w2_11']].notna().sum(axis=1).ge(2)|p.new1]
    f=f[(m.loc[f.index]>6.5)]
    # a middle gap or an odd coming and going beside a clean later reading is a blend, not a rise
    bad=(f.w2_1.notna()&f.w2_6.isna()&f.w2_11.notna()&(f.r11<0.7)); f=f[~bad]
    E=pd.read_pickle('earlier.pkl'); E=E[E.f.str.contains('erupt|vanish')]; T=cKDTree(erupt.sky(E)); q=T.query_ball_point(erupt.sky(f),5*erupt.ARC); fv=E.f.values
    f=f.copy(); f['seen']=[';'.join(sorted({fv[i].split('/')[0].replace('-hunt-',':')+'/'+fv[i].split('/')[-1][:14] for i in k}))[:60] for k in q]
    J=jk(); s,_=cKDTree(erupt.sky(J)).query(erupt.sky(f)); f['jkas']=s/erupt.ARC<8; return d,n,k,p,f
