import numpy as np,pandas as pd,pickle; from scipy.optimize import nnls; from itertools import product
W,R=pickle.load(open('mol.pkl','rb')); s=pd.read_csv('spherex_star_and_blanks.csv'); s=s[s.lam.between(2.75,5.02)]; x=s.lam.values; y=s.star.values
bb=lambda T:(5/x)**3*(np.exp(14388./5/T)-1)/(np.exp(14388./x/T)-1)
def run(keys,Td=400,ret=0):
    A=np.array([np.interp(x,W,R[k]/R[k].max()) for k in keys]+[np.ones_like(x),bb(Td)]).T; w=np.ones(len(x))
    for _ in range(12): c,_r=nnls(A*w[:,None],y*w); r=y-A@c; w=1/np.sqrt(1+(r/.2)**2)
    X=np.sum(np.minimum((r/.1)**2,16)); return (X,c,A) if ret else X
print('n',len(x),'constant + dust only',round(min(run([],T) for T in (250,350,450,600,900))))
b=[]
for T1,N1,T2,N2,Td in product((300,500,800,1200,1600),(1e17,1e18,1e19,1e20),(500,800,1200,1600),(1e18,1e19,1e20),(300,450)): b.append((run([('HCN',T1,N1),('C2H2',T1,N1),('CO',T2,N2),('C3',T2,1e17)],Td),T1,N1,T2,N2,Td))
b.sort(); print(*b[:6],sep='\n'); 
for T in (300,500,800,1200,1600): print('best with gas at',T,round(min(q[0] for q in b if q[1]==T)))
x0,T1,N1,T2,N2,Td=b[0]; K=[('HCN',T1,N1),('C2H2',T1,N1),('CO',T2,N2),('C3',T2,1e17)]; X,c,A=run(K,Td,1); print('coef HCN C2H2 CO C3 const dust',np.round(c,2)); 
for i in range(4): print('without',K[i][0],round(run([k for j,k in enumerate(K) if j!=i],Td)))
print('without HCN and C2H2',round(run(K[2:],Td)),'without CO,C3',round(run(K[:2],Td)))
m=A@c; e=[2.75,2.95,3,3.05,3.1,3.15,3.2,3.3,3.4,3.8,4.2,4.35,4.45,4.55,4.65,4.75,4.85,4.95,5.02]
for a,z in zip(e[:-1],e[1:]): q=(x>=a)&(x<z); print(f'{a}-{z} obs {np.median(y[q]):.2f} model {np.median(m[q]):.2f}')
pickle.dump((K,Td,c),open('bestmol.pkl','wb'))
