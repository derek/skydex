
# Whole-sky search of Gaia DR4 for stars whose 2014-2020 mean is brighter than their 2014-2017 mean (DR3), or that only show up late
import os,sys; sys.path.insert(0,'.')
import numpy as np,pandas as pd
from concurrent.futures import ThreadPoolExecutor
from gq import q
N=192; W=12*4**12//N; os.makedirs('ris',exist_ok=True)
V="v.num_selected_g_fov as nv,v.mean_obs_time_g_fov as tm,v.time_duration_g_fov as dur,v.min_mag_g_fov as gmin,v.max_mag_g_fov as gmax,v.trimmed_range_mag_g_fov as tr,v.abbe_mag_g_fov as abbe,v.skewness_mag_g_fov as skew,v.in_vari_long_period_variable as lpv,v.in_vari_agn as agn,v.in_vari_yso as yso"
G="g.ra,g.dec,g.phot_g_mean_mag as g,g.phot_bp_mean_mag as bp,g.phot_rp_mean_mag as rp,g.parallax,g.parallax_error,g.phot_g_n_obs as nobs,g.phot_g_mean_flux_over_error as snr,g.phot_variable_best_class as cls"
def f(k):
    a=k*W*2**35; b=(k+1)*W*2**35-1
    Q={'r':f"select n.source_id,n.dr3_source_id,n.magnitude_difference as dm,{G} from gaiadr4.dr3_neighbourhood n join gaiadr4.gaia_source g on g.source_id=n.source_id where n.source_id between {a} and {b} and n.magnitude_difference<-0.1 and n.angular_distance<100 and g.phot_g_mean_mag<19.5 and sqrt(g.phot_g_n_obs)/g.phot_g_mean_flux_over_error>0.22",
       'v':f"select v.source_id,{V} from gaiadr4.vari_summary v join gaiadr4.dr3_neighbourhood n on n.source_id=v.source_id where v.source_id between {a} and {b} and n.magnitude_difference<-0.1 and n.angular_distance<100 and v.trimmed_range_mag_g_fov>0.7",
       'n':f"select v.source_id,{G},{V} from gaiadr4.vari_summary v join gaiadr4.gaia_source g on g.source_id=v.source_id where v.source_id between {a} and {b} and v.num_selected_g_fov>=8 and v.time_duration_g_fov<1300 and v.mean_obs_time_g_fov>2950 and v.min_mag_g_fov<18.5"}
    for c,s in Q.items():
        p=f'ris/{c}{k}.csv'
        if os.path.exists(p): continue
        d=q(s,to=280,maxrec=300000)
        if d is None: print(k,c,'FAIL',flush=True); continue
        d.to_csv(p,index=False); print(k,c,len(d),flush=True)
with ThreadPoolExecutor(12) as ex: list(ex.map(f,[86, 118, 5, 165, 112, 95, 162, 14, 153, 57, 12, 163, 119, 84, 148, 55, 60, 147, 56, 155, 92, 115, 145, 61, 164, 7, 113, 93, 50, 158, 168, 11, 54, 150, 81, 125, 166, 6, 51, 156, 94, 114, 161, 13, 167, 4, 87, 116, 83, 124, 186, 26, 160, 15, 149, 53, 169, 9, 117, 85, 154, 58, 144, 63, 152, 59, 24, 187, 62, 146, 170, 10, 89, 121, 184, 27, 48, 159, 80, 127, 151, 52, 49, 157, 172, 3, 91, 120, 190, 18, 1, 173, 30, 178, 82, 126, 96, 79, 171, 8, 185, 25, 176, 31, 191, 16, 133, 37, 88, 123, 128, 47, 74, 106, 39, 132, 78, 98, 129, 45, 2, 174, 188, 19, 104, 75, 179, 28, 90, 122, 0, 175, 135, 36, 97, 77, 177, 29, 189, 17, 182, 22, 33, 141, 46, 130, 99, 76, 134, 38, 71, 100, 107, 72, 131, 44, 73, 105, 143, 32, 180, 23, 69, 101, 20, 183, 140, 35, 136, 43, 102, 70, 181, 21, 66, 110, 137, 41, 108, 67, 34, 142, 68, 103, 138, 42, 111, 64, 139, 40, 109, 65]))
print('END',flush=True)
