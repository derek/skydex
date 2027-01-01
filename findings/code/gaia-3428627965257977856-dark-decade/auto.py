
# keeps reading light curves for the smooth, strong risers as slices of the scan arrive
import sys,os,glob,time; sys.path.insert(0,'.')
import pandas as pd
src=open('ep.py').read().split("if __name__")[0]; exec(src)
os.makedirs('lc',exist_ok=True); t0=time.time(); tried=set()
def cand():
    I=[]
    for k in range(192):
        if not (os.path.exists(f'ris/r{k}.csv') and os.path.exists(f'ris/v{k}.csv')): continue
        try: m=pd.read_csv(f'ris/r{k}.csv').merge(pd.read_csv(f'ris/v{k}.csv'),on='source_id')
        except Exception: continue
        m=m[(m.abbe<.12)&(m.tr>1)&(~m.cls.isin(['AGN','GALAXY']))&((m.lpv!=True)|(m.abbe<.02))]; I+=list(m.source_id)
    return I
while time.time()-t0<5400:
    I=[s for s in cand() if s not in tried and not os.path.exists(f'lc/{s}.csv')]; tried|=set(I)
    if I:
        with TP(14) as ex: list(ex.map(run1,I))
    print(len(tried),len(glob.glob('lc/*.csv')),round(time.time()-t0),flush=True)
    if len(glob.glob('ris/*.csv'))>=576 and not I: break
    time.sleep(10)
print('END')
