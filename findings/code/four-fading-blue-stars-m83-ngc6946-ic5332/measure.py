"""Hunt vanish:27, measuring code kept from the working notebook.
hst.py and verify.py (beside this file) download Hubble pictures and measure dots. This file lines pictures up, measures
one place in many pictures, corrects for light outside the small circle, compares neighbour stars, and subtracts
Pan-STARRS pictures. It is a record of the functions used, not a ready program: CT is the table of Hubble pictures
(verify.py: Cat), AC the correction for each picture, HH the raw measurements."""

def band(o,ra,de,half=6.):
    """rows around a position; returns picture, wcs shifted to it, pixel size"""
    v=head(o)
    if v is None: return None
    w=WCS(fits.Header(v['wcs'])); pix=float(np.sqrt(abs(np.linalg.det(w.wcs.cd)))*3600); x,y=w.all_world2pix(ra,de,0); x,y=float(x),float(y); k=int(half/pix)
    if not(10<x<v['nx']-10 and 10<y<v['ny']-10): return None
    y0,y1=max(int(y)-k,0),min(int(y)+k,v['ny']); x0,x1=max(int(x)-k,0),min(int(x)+k,v['nx'])
    q=f'{BD}{o}_{y0}_{y1}_{x0}.npy'
    if os.path.exists(q): im=np.load(q)
    else:
        b=rb(o,v['off']+y0*v['nx']*4,v['off']+y1*v['nx']*4-1,v['suf'])
        if b is None: return None
        im=np.nan_to_num(np.frombuffer(b,'>f4').astype(np.float32).reshape(y1-y0,v['nx'])[:,x0:x1]*v['f']); np.save(q,im)
    w.wcs.crpix=w.wcs.crpix-np.array([x0,y0]); return im,w,pix

def plist(B,ra,de):
    im,w,pix=B; q=im[im!=0]; 
    if q.size<100: return None
    x,y,p=peaks(im,pix,0); 
    if len(x)<3: return None
    X,Y=cen(im,x,y); F,E,Bd,C=phot(im,X,Y,pix); k=(F>5*E)&(Bd<.05); r,d=w.all_pix2world(X[k],Y[k],0); return tan(r,d,ra,de),F[k]

def align(PA,PB,r=1.2):
    if PA is None or PB is None: return None
    A,B=[P[0][np.argsort(-P[1])[:120]] for P in (PA,PB)]
    if len(A)<3 or len(B)<3: return None
    D=(B[None]-A[:,None]).reshape(-1,2); D=D[np.hypot(*D.T)<r]
    if len(D)<3: return None
    n=(np.hypot(D[:,None,0]-D[None,:,0],D[:,None,1]-D[None,:,1])<.06).sum(1) if len(D)<4000 else None
    if n is None: return None
    i=n.argmax(); c=np.median(D[np.hypot(*(D-D[i]).T)<.06],0); return (c,int(n[i])) if n[i]>=4 else None

def stamp(im,w,ra,de,sh=(0,0),fov=3.,n=61):
    s=(np.arange(n)+.5)/n*fov-fov/2; X,Y=np.meshgrid(-s,s); x,y=w.all_world2pix(ra+(X+sh[0])/3600/np.cos(np.radians(de)),de+(Y+sh[1])/3600,0); return map_coordinates(im,[y,x],order=1,cval=np.nan).astype(np.float32)

def measure(o,ra,de,PA,self=False):
    B=band(o,ra,de)
    if B is None: return None
    im,w,pix=B
    if self: c,n=np.zeros(2),99
    else:
        s=align(PA,plist(B,ra,de)); 
        if s is None: c,n=np.zeros(2),0
        else: c,n=s
    x,y=w.all_world2pix([ra+c[0]/3600/np.cos(np.radians(de))],[de+c[1]/3600],0); ir=pix>.08
    F,E,Bd,C=phot(im,x,y,pix,*((.2,.4,.9) if ir else (.12,.25,.55)))
    # brightest in a 0.05" step
    return dict(o=o,F=float(F[0]),E=float(E[0]),bad=float(Bd[0]),C=float(C[0]),nal=n,dx=float(c[0]),dy=float(c[1]))

def nearpk(o,ra,de,c):
    B=band(o,ra,de); im,w,pix=B; x,y,p=peaks(im,pix,0); X,Y=cen(im,x,y); x0,y0=w.all_world2pix([ra+c[0]/3600/np.cos(np.radians(de))],[de+c[1]/3600],0); return float(np.min(np.hypot(X-x0,Y-y0))*pix) if len(X) else 9.

def hist(ra,de,ref,lim=60):
    c=CT.cover(ra,de); PA=plist(band(ref,ra,de),ra,de); R=[]
    def one(z):
        try:
            m=measure(z.obs_id,ra,de,PA)
            if m is None or m['bad']>.05: return None
            m.update(yr=z.yr,filt=z['filters'],te=z.t_exptime); 
            m['mag']=23.9-2.5*np.log10(m['F']) if m['F']>3*m['E'] else np.nan; m['lim']=23.9-2.5*np.log10(5*m['E']) if m['E']>0 else np.nan; m['pk']=nearpk(z.obs_id,ra,de,(m['dx'],m['dy'])); return m
        except Exception as e: return None
    with ThreadPoolExecutor(8) as ex: R=[r for r in ex.map(one,[z for _,z in c.iterrows()][:lim]) if r]
    return pd.DataFrame(R),c

def apcor(o,ra,de):
    B=band(o,ra,de,half=22.)
    if B is None: return np.nan,0
    im,w,pix=B; x,y,p=peaks(im,pix,0); k=np.argsort(-p)[:500]; X,Y=cen(im,x[k],y[k]); F,E,Bd,C_=phot(im,X,Y,pix); F4,E4,_,_=phot(im,X,Y,pix,.4,.55,.9)
    T_=cKDTree(np.c_[X,Y]); nb=np.array([sum(F[j]>.05*F[i] for j in T_.query_ball_point([X[i],Y[i]],.9/pix) if j!=i) for i in range(len(X))])
    s1,s2=shape(im,X,Y,pix); g_=(F>40*E)&(Bd<.02)&(nb==0)&(s1<.45)&(F4>25*E4)
    if g_.sum()<3: g_=(F>25*E)&(Bd<.05)&(nb<=1)&(s1<.6)
    r_=(F4/F)[g_]; r_=r_[(r_>1)&(r_<2.2)]; return (float(np.median(r_)),len(r_)) if len(r_)>=3 else (np.nan,len(r_))

def final(n):
    h=HH[n][1].copy(); R=[]
    for _,r in h.iterrows():
        inst='wfpc2' if 'wfpc2' in r.o else 'acs' if 'acs' in r.o else 'ir' if '_ir_' in r.o else 'uvis'; f=r.filt.lower(); ac,k=AC.get(r.o,(np.nan,0)); src='own'
        if not (k>=8 and ac==ac): ac=med.get((inst,f),imed.get(inst,np.nan)); src='median'
        sysm={'acs':.05,'uvis':.06,'wfpc2':.2,'ir':.15}[inst]; det=r.F>5*r.E
        R.append(dict(star=n,obs_id=r.o,instrument=inst,filter=r.filt,year=round(r.yr,3),exptime_s=r.te,flux_ujy=r.F*ac*1.09,flux_err_ujy=r.E*ac*1.09,mag_ab=r.mag-2.5*np.log10(ac*1.09) if det else np.nan,mag_err=round(np.hypot(1.0857*r.E/r.F,sysm),2) if det else np.nan,limit_5sig_ab=r.lim-2.5*np.log10(ac*1.09),aper_factor=round(ac,2),aper_src=src,pk=r.pk,C=r.C))
    return pd.DataFrame(R).sort_values('year')

def ctrl(n,half=20.):
    ra,de=CD[n]; o1,o2=prs[n]; A=band(o1,ra,de,half=half); B=band(o2,ra,de,half=half); PA=plist(A,ra,de); s=align(PA,plist(B,ra,de))
    ia,wa,pa=A; ib,wb,pb=B
    x,y,p=peaks(ia,pa,0); k=np.argsort(-p)[:900]; X,Y=cen(ia,x[k],y[k]); F,E,b1,_=phot(ia,X,Y,pa)
    r,d=wa.all_pix2world(X,Y,0); 
    return A,B,s,X,Y,F,E,r,d

def cmpn(n,half=20.):
    ra,de=CD[n]; A,B,s,X,Y,F,E,r,d=ctrl(n,half); im,w,pix=B
    sh,k=s
    # find sign by testing both
    best=None
    for sg in (1,-1):
        rr=r+sg*sh[0]/3600/np.cos(np.radians(de)); dd=d+sg*sh[1]/3600; xb,yb=w.all_world2pix(rr,dd,0)
        ok=(xb>5)&(yb>5)&(xb<im.shape[1]-5)&(yb<im.shape[0]-5)
        Xb,Yb=cen(im,xb[ok],yb[ok]); F2,E2,b2,_=phot(im,Xb,Yb,pix); m=np.hypot(Xb-xb[ok],Yb-yb[ok])*pix<.08
        q=pd.DataFrame(dict(ra=r[ok],dec=d[ok],f1=F[ok],e1=E[ok],f2=F2,e2=E2,m=m,sep=np.hypot((r[ok]-ra)*np.cos(np.radians(de)),d[ok]-de)*3600))
        if best is None or q.m.sum()>best.m.sum(): best=q
    q=best; q['ratio']=q.f2/q.f1; me=np.nanmedian(q.ratio[(q.f1>20*q.e1)&q.m]); q['rel']=q.ratio/me
    t=q[q.sep<.15].sort_values('f1').tail(1); f0=t.f1.iloc[0]; cmpq=q[(q.f1>30*q.e1)&(q.sep>.3)&(q.f1>f0/15)]
    print(n,'pair',prs[n],'shift',sh,'ncom',k,'med ratio',round(me,2),'star rel',round(t.rel.iloc[0],3),'| compare',len(cmpq),'below .5:',(cmpq.rel<.5).sum(),'below .25:',(cmpq.rel<.25).sum(),'16-84',np.round(np.nanpercentile(cmpq.rel,[16,50,84]),2)); return q

def warp(fn,half=300):
    with fits.open('.cache/ps1v1/'+fn) as f:
        H=f[1].header; v=None
        W=WCS(naxis=2); W.wcs.ctype=['RA---TAN','DEC--TAN']; W.wcs.crval=[H['CRVAL1'],H['CRVAL2']]; W.wcs.crpix=[H['CRPIX1'],H['CRPIX2']]; W.wcs.cdelt=[H['CDELT1'],H['CDELT2']]; W.wcs.pc=[[H['PC001001'],H['PC001002']],[H['PC002001'],H['PC002002']]]
        x,y=W.all_world2pix(ra,de,0); x,y=int(x),int(y); im=f[1].section[y-half:y+half,x-half:x+half].astype(float); W.wcs.crpix=W.wcs.crpix-np.array([x-half,y-half])
        if 'BOFFSET' in H: im=H['BOFFSET']+H['BSOFTEN']*2*np.sinh(im*.4*np.log(10))
        return im,W,H

def apf(im,x,y,r,r1,r2):
    out=[]
    for X_,Y_ in zip(np.atleast_1d(x),np.atleast_1d(y)):
        xi,yi=int(round(X_)),int(round(Y_)); R=int(r2)+2
        if xi<R or yi<R or xi>=im.shape[1]-R or yi>=im.shape[0]-R: out.append((np.nan,np.nan)); continue
        S=im[yi-R:yi+R+1,xi-R:xi+R+1]; dy,dx=np.mgrid[-R:R+1,-R:R+1]; d=np.hypot(dx-(X_-xi),dy-(Y_-yi)); w=np.clip(r-d+.5,0,1); an=(d>r1)&(d<r2)
        if np.isnan(S[d<r1]).any(): out.append((np.nan,np.nan)); continue
        b=np.nanmedian(S[an]); sd=1.4826*np.nanmedian(abs(S[an]-b)); out.append((np.nansum((S-b)*w),sd*np.sqrt(w.sum())))
    return np.array(out)

def fwhm(p):
    im,W=p[2],p[3]; x,y=W.all_world2pix(GS.ra.values,GS.dec.values,0); F=[]
    a1=apf(im,x,y,4,20,28)[:,0]; a2=apf(im,x,y,14,20,28)[:,0]; k=(a2>0)&np.isfinite(a1); return np.nanmedian((a1/a2)[k]) if k.sum()>3 else np.nan

def matched(i,target):
    p=PW[i]; lo,hi=0,8.
    if C1[i]<=target: return p[2],0
    for _ in range(8):
        s_=(lo+hi)/2; c=fwhm((0,0,conv(p,s_),p[3])); 
        if c>target: lo=s_
        else: hi=s_
    return conv(p,(lo+hi)/2),(lo+hi)/2

def cut(im,W,h=30):
    x,y=W.all_world2pix(ra,de,0); yy_,xx_=np.mgrid[-h:h+1,-h:h+1]; return map_coordinates(im,[y+yy_,x+xx_],order=1,cval=np.nan)

def diffs(fl,early,late,tg=None):
    E=[i for i,p in enumerate(PW) if p[1]==fl and early[0]<p[0]<early[1] and np.isfinite(C1[i])]; L=[i for i,p in enumerate(PW) if p[1]==fl and late[0]<p[0]<late[1] and np.isfinite(C1[i])]
    E=[i for i in E if np.isfinite(cut(PW[i][2],PW[i][3],5)).all()]; L=[i for i in L if np.isfinite(cut(PW[i][2],PW[i][3],25)).all()]
    if not E or not L: print(fl,early,'no data',len(E),len(L)); return
    for i in E:
        res=[]
        for j in L:
            tg=min(C1[i],C1[j]); A_,_=matched(i,tg); B_,_=matched(j,tg); xa,ya=PW[i][3].all_world2pix(GS.ra.values,GS.dec.values,0); xb,yb=PW[j][3].all_world2pix(GS.ra.values,GS.dec.values,0)
            fa,fb=apf(A_,xa,ya,12,20,28)[:,0],apf(B_,xb,yb,12,20,28)[:,0]; k=np.argsort(-np.nan_to_num(fb))[:8]; sc=np.nanmedian((fa/fb)[k]); zp=np.nanmedian(GS.phot_g_mean_mag.values[k]+2.5*np.log10(fb[k])) if fl in 'gr' else np.nanmedian(GS.phot_rp_mean_mag.values[k]+.37+2.5*np.log10(fb[k]))
            D=cut(A_,PW[i][3])/sc-cut(B_,PW[j][3]); w4=lambda x_,y_:np.nansum(np.where(np.hypot(xxc-x_,yyc-y_)<=4,D-np.nanmedian(D),0))
            ring=[w4(12*np.cos(t_),12*np.sin(t_)) for t_ in np.arange(8)*np.pi/4]; u_=10**(-.4*(zp-23.9)); fr=tg
            res.append((w4(0,0)*u_/fr,np.nanstd(ring)*u_/fr))
        res=np.array(res); print(fl,round(PW[i][0],3),'conc',round(C1[i],2),'minus late, uJy:',res[:,0].round(0),'ring sd',res[:,1].round(0))

def spec(k,r=3.0):
    b=box[k]; x,y=P[k]; oy=y-max(y-30,0); ox=x-max(x-30,0)
    yy,xx=np.mgrid[:60,:60]; im=np.nanmedian(b[600:900],0); im2=np.where((np.hypot(xx-ox,yy-oy)<5),im-np.nanmedian(im[im!=0]),0); j=np.unravel_index(np.nanargmax(im2),im2.shape); cy,cx=j
    d=np.hypot(xx-cx,yy-cy); a=d<=r; an=(d>7)&(d<11)&(b[1000]!=0); print(k,'peak',cx-ox,cy-oy,im[cy,cx],np.median(im[an]))
    bg=np.nanmedian(b[:,an],1); return np.nansum(b[:,a],1)-bg*a.sum(), bg*a.sum(), im
