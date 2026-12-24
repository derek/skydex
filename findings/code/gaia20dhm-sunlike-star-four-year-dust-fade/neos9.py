import sys; from erupt import *; from concurrent.futures import ThreadPoolExecutor
ra,de=map(float,sys.argv[1:3]); pix=int(hp.ang2pix(32,ra,de,nest=True,lonlat=True))
def y1(y):
    try:
        f=pq.ParquetFile(Web(S3+f"year{y}/neowiser-healpix_k5-year{y}.parquet/healpix_k0={pix>>10}/healpix_k5={pix}/part0.snappy.parquet")); md=f.metadata; nm=[md.row_group(0).column(j).path_in_schema for j in range(md.num_columns)]; R=[]
        jr,jd=nm.index('ra'),nm.index('dec')
        g=[k for k in range(md.num_row_groups) if md.row_group(k).column(jr).statistics.min-.004<=ra<=md.row_group(k).column(jr).statistics.max+.002 and md.row_group(k).column(jd).statistics.min-.001<=de<=md.row_group(k).column(jd).statistics.max+.001]
        for k in g:
            d=f.read_row_group(k,columns=['ra','dec','mjd','w1mpro','w1sigmpro','w2mpro','w2sigmpro','qual_frame','cc_flags'],use_threads=False).to_pandas()
            R.append(d[(abs(d.dec-de)<9/3600)&(np.hypot((d.ra-ra)*np.cos(np.radians(de)),d.dec-de)*3600<9)])
        x=pd.concat(R); print(y,md.num_row_groups,len(g),md.num_rows,len(x),flush=True); return x
    except Exception as e: print(y,repr(e)[:150],flush=True)
with ThreadPoolExecutor(4) as ex: X=[x for x in ex.map(y1,range(1,12)) if x is not None]
d=pd.concat(X); d.to_csv(sys.argv[3],index=False); d=d[d.qual_frame>0]; d['h']=((d.mjd-56650)/182.6).round(); d['yr']=2000+(d.mjd-51544)/365.25
print(d.groupby('h').agg(yr=('yr','median'),n=('mjd','size'),w1=('w1mpro','median'),s1=('w1mpro','std'),w2=('w2mpro','median'),s2=('w2mpro','std')).round(3).to_string())
