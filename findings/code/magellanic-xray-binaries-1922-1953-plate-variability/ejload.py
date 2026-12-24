
import pandas as pd,numpy as np,os
from ejdet import BAD
def load1(p):
    try:x,c0,d=pd.read_pickle(p)
    except Exception:return None
    d=d[d.magcal_magdep.notna()&d.limiting_mag_local.notna()]
    d=d[((d.aflags.fillna(0).astype('int64')&BAD)==0)&(d.magcal_magdep<d.limiting_mag_local-0.2)&(d.magcal_local_rms<0.6)&(d.time_accuracy_days.fillna(0)<5)]
    if len(d)<100:return None
    i=int(os.path.basename(p)[:-4])
    return pd.DataFrame(dict(i=np.int32(i),jd=d.date_jd.values,ser=d.series.values,pl=d.plate_number.values.astype('int32'),ex=(d.solution_number.fillna(0).values).astype('int8'),m=d.magcal_magdep.values.astype('f4'),lim=d.limiting_mag_local.values.astype('f4')))
