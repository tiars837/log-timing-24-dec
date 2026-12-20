import os,re,glob
g=os.environ.get
f=glob.glob(g('MAKEFUN_INPUT_DIR','/input')+'/*.in')[0]
os.makedirs(o:=g('MAKEFUN_OUTPUT_DIR','/output'),exist_ok=1)
open(o+'/'+f.split('/')[-1][:-3]+'.out','w').write(str(sum(map(int,re.findall(rb'took=(\d+)ms',open(f,'rb').read())))))
