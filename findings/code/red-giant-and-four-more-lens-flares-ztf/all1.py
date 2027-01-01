import ctl,pandas as pd,pickle
from multiprocessing import Pool
Z=pd.read_pickle('fit1.pkl');S=pd.read_pickle('sel1.pkl');ctl.K=Z.drop_duplicates('oid')
if __name__=='__main__':
    done=[];ids=list(S.oid)+[o for o in Z.oid if o not in set(S.oid)]
    with Pool(8) as p:
        for i,r in enumerate(p.imap_unordered(ctl.g,ids,chunksize=4)):
            done.append(r)
            if i%200==199:pickle.dump(done,open('all1.pkl','wb'));print(i+1,flush=True)
    pickle.dump(done,open('all1.pkl','wb'));print('done',len(done))
