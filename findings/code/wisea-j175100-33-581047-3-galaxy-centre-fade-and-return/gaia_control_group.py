exec(open('./g4.py').read().split("r=getp")[0])
# all sources in the same row group within 0.35 deg, G 18.5-20.5 at start
sid=5918199436194572544
pf,g,i,c=find(sid); t=pf.read_row_group(g,columns=PC).to_pandas()
t.to_pickle('g4_group.pkl'); print(t.source_id.nunique(),len(t)); print(pf.schema_arrow.names)
