import os,re;E=os.getenv
n=os.listdir(i:=E('MAKEFUN_INPUT_DIR'))[0];open(E('MAKEFUN_OUTPUT_DIR')+'/'+n[:-2]+'out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(i+'/'+n).read())))))