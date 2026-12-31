import sys,re
src=open('/mnt/project-files/lens-hunt-12/code/ep19r.py').read().split('import sys,functools')[0]
import os,requests
os.chdir('.')
if not os.path.exists('ep.txt'): open('ep.txt','w').write(requests.get('https://cdn.gea.esac.esa.int/Gaia/gdr4/Photometry/EpochPhotometry/_data_file_sizes.txt',timeout=60).text)
exec(src)
r=getp(('g267',5918199436194572544)); print(r[1] if isinstance(r[1],str) else r[1].to_string())
if not isinstance(r[1],str): r[1].to_pickle('g4_267.pkl')
