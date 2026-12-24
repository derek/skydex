import h5py,numpy as np,pickle
W=np.arange(2.75,5.05,.01); Rs=lambda l:np.where(l<3.82,35,np.where(l<4.42,110,130)); h,c,k=6.626e-27,2.998e10,1.381e-16; R={}
for n,f in (('C2H2','12C2-1H2__aCeTY'),('HCN','1H-12C-14N__Harris'),('CO','12C-16O__Li2015'),('C3','12C3__AtLast')):
    d=h5py.File(f'exo/{f}.h5'); 
    if n=='C2H2': print({q:getattr(d[q],'shape',None) for q in d})
    be=d['bin_edges'][:]; nu=d['bin_centers'][:] if 'bin_centers' in d else (be[1:]+be[:-1])/2; T=d['t'][:]; g=d['weights'][:]; m=(nu>1850)&(nu<3800); i=np.where(m)[0]; ks=d['kcoeff'] if 'kcoeff' in d else d['kcoeffs']; lam=1e4/nu[m]
    for t in (300,500,800,1200,1600):
        j=np.argmin(abs(T-t)); K=ks[0,j,i[0]:i[-1]+1,:]; v=nu[m]; B=2*h*c**2*v**3/(np.exp(h*c*v/k/T[j])-1)/c
        for N in (1e15,1e17,1e18,1e19,1e20):
            e=((1-np.exp(-K*N))*g).sum(1)*B; F=[]
            for w in W: s=w/Rs(w)/2.355; q=np.exp(-.5*((lam-w)/s)**2); F.append((e*q).sum()/q.sum())
            R[n,t,N]=np.array(F)
        f0=R[n,t,1e18]; g2=(W<3.7) if n in('C2H2','HCN') else (W>4); a=W[g2]; b=f0[g2]; print(n,t,'T used',T[j],'peak',round(a[b.argmax()],2),'half range',round(a[b>b.max()/2].min(),2),round(a[b>b.max()/2].max(),2))
pickle.dump((W,R),open('mol.pkl','wb'))
