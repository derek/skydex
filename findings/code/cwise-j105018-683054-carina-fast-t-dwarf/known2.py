# Is a spot in any VizieR table (each table whose sky map covers it asked alone, CfA copy), SIMBAD, NED?
import sys,re,time,json,requests
from concurrent.futures import ThreadPoolExecutor
n,ra,dec,r=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),8
def g(u,**p):
    for k in range(4):
        try: x=requests.get(u,params=p,timeout=40); x.raise_for_status(); return x.text
        except Exception as e: er=e; time.sleep(2+k)
    raise er
for s in ('simbad.cds.unistra.fr','simbad.u-strasbg.fr','simbad.cfa.harvard.edu'):
    try: print('SIMBAD',s,requests.get(f'https://{s}/simbad/sim-tap/sync',params=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=f"SELECT main_id,otype,ra,dec FROM basic WHERE CONTAINS(POINT('ICRS',ra,dec),CIRCLE('ICRS',{ra},{dec},0.01))=1"),timeout=25).text[:300]); 
    except Exception as e: print('SIMBAD',s,'no answer',repr(e)[:60])
try: print('NED',g('https://ned.ipac.caltech.edu/cgi-bin/objsearch',search_type='Near Position Search',in_csys='Equatorial',in_equinox='J2000.0',lon=f'{ra}d',lat=f'{dec}d',radius=0.3,of='ascii_bar')[-900:])
except Exception as e: print('NED no answer',repr(e)[:80])
ids=g('https://alasky.cds.unistra.fr/MocServer/query',RA=ra,DEC=dec,SR=0.003,intersect='overlaps',get='id').splitlines()
T=sorted({x.strip().split('/',1)[1] for x in ids if x.startswith('CDS/') and not x.startswith(('CDS/P/','CDS/C/'))})
def one(s):
    for k in range(4):
        try:
            x=requests.get('https://vizier.cfa.harvard.edu/viz-bin/votable',params={'-source':s,'-c':f'{ra:.6f}{dec:+.6f}','-c.rs':r,'-out.max':20},timeout=45).text
            if '</VOTABLE>' in x: d=re.findall(r'<DESCRIPTION>\s*(.*?)\s*</DESCRIPTION>',x,re.S); return s,len(re.findall('<TR',x)),(d[1] if len(d)>1 else '')[:100]
        except Exception as e: pass
        time.sleep(1+k)
    return s,None,''
with ThreadPoolExecutor(8) as ex: R=list(ex.map(one,T))
json.dump(R,open(f'/root/cold/viz_{n}.json','w')); print(len(R),'tables; answered',sum(x[1] is not None for x in R),'; silent',[x[0] for x in R if x[1] is None])
for x in R:
    if x[1]: print(x)
