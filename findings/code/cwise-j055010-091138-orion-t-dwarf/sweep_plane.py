# Search CatWISE2020 (Astro Data Lab copy) over the whole sky with |b|>20 deg, in overlapping 2-degree circles
import math,time,random,os,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
def gb(ra,dec):
    a,d=math.radians(ra),math.radians(dec); ag,dg=math.radians(192.85948),math.radians(27.12825)
    return math.degrees(math.asin(math.sin(d)*math.sin(dg)+math.cos(d)*math.cos(dg)*math.cos(a-ag)))
tiles=[];n=65
for i in range(n):
    dec=-90+(i+.5)*180/n
    m=max(3,math.ceil(360*math.cos(math.radians(max(0,abs(dec)-90/n)))/2.8))
    for j in range(m):
        ra=(j+.5*(i%2))*360/m
        if abs(gb(ra,dec))<11.5: tiles.append((round(ra,5),round(dec,5)))
random.Random(979014862).shuffle(tiles)
def gl(ra,dec):
    a,d=math.radians(ra),math.radians(dec); ag,dg=math.radians(192.85948),math.radians(27.12825)
    return (122.93192-math.degrees(math.atan2(math.cos(d)*math.sin(a-ag),math.sin(d)*math.cos(dg)-math.cos(d)*math.sin(dg)*math.cos(a-ag))))%360
# least crowded parts of the band first
tiles.sort(key=lambda t:(not(50<gl(*t)<310),abs(gb(*t))<3))
COL="source_name,ra,dec,w1mpro,w2mpro,w1sigmpro,w2sigmpro,pmra,pmdec,sigpmra,sigpmdec,ab_flags,cc_flags,w1snr,w2snr,nb,na,w2rchi2,rchi2,rchi2_pm,meanobsmjd,ra_pm,dec_pm,w1mpro_pm,w2mpro_pm,par_pm,par_pmsig,glat,w2k,km,q12,w1flg,w2flg,w2mag_1,w2mag"
def get(t,rad=2.0,to=110):
    f=f'work/ptiles/{t[0]}_{t[1]}.csv'
    if os.path.exists(f): return 1
    q=f"SELECT {COL} FROM catwise2020.main WHERE w2mpro<16.5 AND w1mpro-w2mpro>1.4 AND pmra*pmra+pmdec*pmdec>0.04 AND q3c_radial_query(ra,dec,{t[0]},{t[1]},{rad})"
    u='https://datalab.noirlab.edu/query/query?'+urllib.parse.urlencode({'sql':q,'ofmt':'csv','out':'','async':'False','drop':'False','profile':'default'})
    for k in range(3):
        try:
            r=urllib.request.urlopen(urllib.request.Request(u,headers={'X-DL-AuthToken':'anonymous.0.0.anon_access','X-DL-TimeoutRequest':str(to)}),timeout=to+10).read().decode()
            if r.startswith('source_name'): open(f+'.p','w').write(r); os.rename(f+'.p',f); return 1
            err=r[:200]
        except Exception as e: err=str(e)+str(getattr(e,'read',lambda:b'')()[:150])
        time.sleep(3*(k+1))
    print('FAIL',t,err,flush=True); return 0
if __name__=='__main__':
    print(len(tiles),flush=True);t0=time.time();ok=0
    with ThreadPoolExecutor(3) as ex:
        for i,x in enumerate(ex.map(get,tiles)):
            ok+=x
            if i%50==0: print(i,ok,round(time.time()-t0),flush=True)
    print('DONE',ok,len(tiles),flush=True)
