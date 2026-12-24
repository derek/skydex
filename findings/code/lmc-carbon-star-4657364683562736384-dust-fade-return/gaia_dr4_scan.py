import sys,os,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from gq import q
C="source_id,num_selected_g_fov,mean_obs_time_g_fov,time_duration_g_fov,median_mag_g_fov,mean_mag_g_fov,min_mag_g_fov,max_mag_g_fov,range_mag_g_fov,trimmed_range_mag_g_fov,abbe_mag_g_fov,skewness_mag_g_fov,iqr_mag_g_fov,median_mag_bp,median_mag_rp,in_vari_long_period_variable,in_vari_agn,in_vari_yso"
N=192; W=12*4**12//N
def f(k):
    p=f'out/s{k}.csv'
    if os.path.exists(p): return 0
    a=k*W*2**35; b=(k+1)*W*2**35-1
    d=q(f"select {C} from gaiadr4.vari_summary where source_id between {a} and {b} and num_selected_g_fov>=10 and ((min_mag_g_fov<17 and time_duration_g_fov<1500 and mean_obs_time_g_fov<2600) or (min_mag_g_fov<16.5 and trimmed_range_mag_g_fov>2 and abbe_mag_g_fov<0.15))",to=200)
    if d is not None: d.to_csv(p,index=False); print(k,len(d),flush=True)
    else: print(k,'FAIL',flush=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(f,range(N)))
print('done')
