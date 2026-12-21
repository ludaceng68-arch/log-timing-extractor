import re,glob,os
f=lambda s:str(sum(map(int,re.findall(r'took=(\d+)ms',s))))
g=sorted(glob.glob('/input/*.in'))
os.system('mkdir -p /output')if g else print(f(open(0).read()))
for p in g:open('/output/'+p[7:-3]+'.out','w').write(f(open(p).read()))
