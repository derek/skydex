import pandas as pd,numpy as np
ok,T=pd.read_pickle('ser17.pkl'); T=T[T.nan==0].copy(); T['v']=(T.tm/90).round(); R=[]
for i,g in T.groupby('i'):
    h=g.groupby('v').agg(t=('tm','median'),f=('f','median'),n=('f','size')); h=h[h.n>=2]
    if not len(h): continue
    lo=max(h.f.min(),ok.old[i]*.7,1.); R.append(dict(i=i,rat=h.f.max()/lo,inc=h.f.iloc[-1]/max(h.f.iloc[0],1.),mx=h.f.max(),s=' '.join(f"{2000+(a.t-51544)/365.25:.2f}:{a.f:.1f}({int(a.n)})" for a in h.itertuples())))
R=pd.DataFrame(R).set_index('i').join(ok); R.to_pickle('R17.pkl')
if __name__=='__main__':
    pd.set_option('display.width',300); pd.set_option('display.max_colwidth',150)
    v=R[R.rat>1.7].sort_values('rat',ascending=False); print(len(R),len(v)); print(v[['cra','cde','reg','old','aww2','baw2','rat','inc','s']].round(4).head(70).to_string())
