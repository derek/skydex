import numpy as np,glob,json,os
mb={int(r['ID']):r for r in json.load(open('work/mb.json'))}
def rd(p):
    a=np.genfromtxt(p,filling_values=np.nan);return a[:,0],a[:,1],a[:,2]
def ccm(lam,Rv=3.1):
    x=1e3/lam;y=x-1.82
    a=1+.17699*y-.50447*y**2-.02427*y**3+.72085*y**4+.01979*y**5-.77530*y**6+.32999*y**7
    b=1.41338*y+2.28305*y**2+1.07233*y**3-5.38434*y**4-.62251*y**5+5.30260*y**6-2.09002*y**7
    ir=x<1.1;a=np.where(ir,.574*x**1.61,a);b=np.where(ir,-.527*x**1.61,b);return a+b/Rv
T={int(os.path.basename(p)[:3]):rd(p) for p in glob.glob('work/xp/*.txt')}
if 444 not in T: T[444]=rd('work/xp/444.txt')
L=T[444][0];K=ccm(L)
fit=(L>=540)&(L<=960)&~((L>640)&(L<672))
bins=[(390,430),(430,470),(470,500),(500,530)]
def mean(F,b):q=(L>=b[0])&(L<b[1]);return F[q].mean()
def ex(k,n=8):
    F=T[k][1];o=[]
    for j,(l,f,e) in T.items():
        if j in(k,444):continue
        q=fit&(F>0)&(f>0);A=np.c_[np.ones(q.sum()),K[q]];y=np.log(F[q]/f[q]);c,*_=np.linalg.lstsq(A,y,rcond=None);r=y-A@c;P=f*np.exp(c[0]+c[1]*K)
        o.append((r.std(),j,-c[1]*1.086,[mean(P,b)/mean(F,b) for b in bins]))
    o.sort(key=lambda z:z[0]);o=o[:n]
    return [z[0] for z in o],[z[1] for z in o],np.array([z[3] for z in o]),[z[2] for z in o]
if __name__=='__main__':
    r,j,P,dA=ex(444);print('rms',np.round(r,3));print([ (mb[i]['Alias'],mb[i]['SpType']) for i in j]);print('cool-star share of light in bins',bins);print(np.round(P,2));med=np.median(P,0);print('median',med.round(3),'eclipse depth mag',(-2.5*np.log10(med)).round(2))
    N=[]
    for k in T:
        if k==444:continue
        r,_,P,_=ex(k);N.append((k,*np.median(P,0),np.median(r)))
    N=np.array(N);print('null pct (share) 5,16,50,84');print(np.nanpercentile(N[:,1:5],[5,16,50,84],axis=0).round(2))
    s=N[np.argsort(N[:,2])][:14];print([(mb[int(a[0])]['Alias'],mb[int(a[0])]['Sp-S'],*a[1:].round(2)) for a in s])
    F=T[444];print('SNR bins',[ (mean(F[1],b)/ (np.sqrt((F[2][(L>=b[0])&(L<b[1])]**2).sum())/((L>=b[0])&(L<b[1])).sum())).round(0) for b in bins])
