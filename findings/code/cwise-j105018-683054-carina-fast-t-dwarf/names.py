# every sky name of the form HHMMSS.s+DDMMSS in the downloaded papers' tables -> positions
import re,glob,os,pandas as pd
P=re.compile(r'(\d{2})(\d{2})(\d{2}(?:\.\d+)?)\s*(?:\$?\s*([+\-\u2212\u2013])\s*\$?)(\d{2})(\d{2})(\d{2}(?:\.\d+)?)?(?!\d)')
P2=re.compile(r'(?<!\d)(\d{2})(\d{2})(?:\$?([+\-])\$?)(\d{2})(\d{2})(?!\d)')
R=[]
for f in glob.glob('/root/cold/known/src_*/**/*',recursive=True)+glob.glob('/root/cold/known/*.csv'):
    if os.path.isdir(f) or f.endswith(('.pdf','.png','.tgz','.cls','.bst','.bib','.bbl','.jpg')): continue
    s=open(f,errors='ignore').read(); src=f.split('/known/')[1]; k=0
    for m in P.finditer(s):
        h,mi,se,sg,d,dm,ds=m.groups()
        ra=15*(int(h)+int(mi)/60+float(se)/3600); de=(int(d)+int(dm)/60+float(ds or 30)/3600)*(1 if sg=='+' else -1)
        if ra<360 and abs(de)<=90: R.append((m[0],ra,de,src));k+=1
    print(src[:70],k)
pd.DataFrame(R,columns=['n','ra','dec','src']).drop_duplicates(['n','src']).to_csv('/root/cold/known/names_all.csv',index=False)
