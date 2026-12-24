"""Erupt hunt 16, step 2: replace the short Spitzer list by the full Spitzer archive list (all stars within 7 arcsec) and keep real risers."""
import pandas as pd,numpy as np
def weed():
    K,J,AR=pd.read_pickle('arc.pkl'); AA=pd.concat([AR[i].assign(tab=J[i][0]) for i in AR],ignore_index=True)
    for c in ['ra','dec','mag_ks','mag3_6','mag4_5','mag5_8','mag8_0']: AA[c]=pd.to_numeric(AA[c],errors='coerce')
    for c in ['mag_ks','mag3_6','mag4_5','mag5_8','mag8_0']: AA[c]=AA[c].where((AA[c]>0)&(AA[c]<30))
    AA['sep']=np.hypot((AA.ra.values-K.ra.reindex(AA.id).values.astype(float))*np.cos(np.radians(AA.dec.values)),AA.dec.values-K.dec.reindex(AA.id).values.astype(float))*3600
    fl=lambda s:np.nansum(10**(-.4*s.values)); S=AA.groupby(['id','tab']).agg(f4=('mag4_5',fl),f3=('mag3_6',fl),n=('ra','size')).reset_index().sort_values('f4').groupby('id').last()
    K['a45']=-2.5*np.log10(S.f4.reindex(K.index).where(lambda v:v>0)); K['a36']=-2.5*np.log10(S.f3.reindex(K.index).where(lambda v:v>0)); K['na']=S.n.reindex(K.index)
    K['r45']=K.a45.fillna(13.5)-K.w2mpro; K['r36']=K.a36-K.w1mpro
    near=AA[(AA.sep<2.2)&AA.mag4_5.notna()].sort_values('mag4_5').groupby('id').first()
    for a,b in [('near45','mag4_5'),('near36','mag3_6'),('near58','mag5_8'),('near80','mag8_0'),('nsep','sep')]: K[a]=near[b].reindex(K.index)
    K['done']=~K.index.isin([x for i in range(len(J)) if i not in AR for x in J[i][1].index]); base=K.done&(K.r45>=.9)&((K.r36>=.7)|K.a36.isna())
    return K,AA,K[base&K.near45.notna()&(K.w2mpro>7.6)],K[base&K.near45.isna()&(K.w2mpro>8.5)]
