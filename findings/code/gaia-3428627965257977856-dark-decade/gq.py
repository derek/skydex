import requests,time,io,sys,pandas as pd
def q(sql,tries=12,to=300,maxrec=None):
    for k in range(tries):
        try:
            d=dict(REQUEST='doQuery',LANG='ADQL',FORMAT='csv',QUERY=sql)
            if maxrec: d['MAXREC']=maxrec
            r=requests.post('https://gea.esac.esa.int/tap-server/tap/sync',data=d,timeout=to)
            if r.ok and not r.text.lstrip().startswith('<'): return pd.read_csv(io.StringIO(r.text))
            e=r.text[:3000]
            if r.status_code==400 or 'Cannot parse' in e: print(e[-900:]); return None
        except Exception as x: e=repr(x)[:200]
        time.sleep(3+4*k)
    print('FAILED',e[-600:]); return None
