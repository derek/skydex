
import pickle,numpy as np,pandas as pd,glob
def lab(v,col='w2'):
    w=v[col].values
    if len(w)<6: return 'too few'
    if np.ptp(w)<.35: return 'flat'
    return 'climbed' if min(w[:2])-max(w[-3:])>=.5 else 'up and down'
def table():
    H=pickle.load(open('hist.pkl','rb')); R=[]
    for k,v in H.items():
        w=v.w2.values
        if len(v)<4: R.append((k,len(v),'too few',0,0,0,9)); continue
        st=np.median(np.abs(np.diff(w))); R.append((k,len(v),lab(v),np.ptp(w),w[0]-np.median(w[-3:]),st,v.s.median()))
    return pd.DataFrame(R,columns=['key','nv','label','range','gain','step','scat']),H
def line(v,every=1): return ' '.join(f"{a.yr-2000:.1f}:{a.w1 if a.l1<.6 else 99:.1f}/{a.w2:.2f}" for a in v.iloc[::every].itertuples()).replace('99.0','--')
