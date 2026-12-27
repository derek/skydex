import sys,os; W=os.environ['CS_WORKDIR']+'/.cache/'; exec(open(W+'code/h6.py').read()); exec(open(W+'code/cc6.py').read())
import pickle
n=sys.argv[1]; r,c,D,E,N=full(n); p=patch(n); L=[f'===== {n} {p} {get_constellation(SkyCoord(*p,unit="deg"))}']+[str(x) for x in c]
nt=np.floor(E.mjd-.67); L.append(f'box photos {len(E)} nights {nt.nunique()} seasons {len(set(season(E.mjd)))}')
def pl(k,seed):
    F,I=plant(E,D,p,k,seed); F2=F.groupby('objectid').filter(lambda g:np.ptp(g.mjd)<120); 
    try: a=full(n,F2,E,N)[0]; I['found']=I.id.isin(a.id)
    except AttributeError: I['found']=False   # no fake was photographed twice
    return I
I=pl(30,SEED); J=pl(1000,7); k=int(I.found.sum()); k2=int(J.found.sum()); I.to_csv(W+f'planted30_{n}.csv',index=False); J.to_csv(W+f'planted1000_{n}.csv',index=False); r.to_csv(W+f'ranked_{n}.csv',index=False)
L.append(f'planted 30 -> {k} {wil(k,30)} | 1000 -> {k2} {wil(k2,1000)} | on 2+ nights at all: {int((J.nights>=2).sum())}')
pickle.dump((c,k,k2,len(E),int(nt.nunique())),open(W+f'sum_{n}.pkl','wb')); open(W+f'run6_{n}.txt','w').write('\n'.join(L)); print('\n'.join(L))
