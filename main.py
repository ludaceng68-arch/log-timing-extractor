import glob,os,re
def total(text):
 return sum(map(int,re.findall(r'took=(\d+)ms',text)))
paths=sorted(glob.glob('/input/*.in'))
if paths:os.makedirs('/output',exist_ok=True)
for path in paths:
 open('/output/'+path[7:-3]+'.out','w').write(str(total(open(path).read())))
else:print(total(open(0).read()))
