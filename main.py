import re,sys
t=sum(map(float,re.findall(r'took=\s*([\d.]+)\s*ms',sys.stdin.read())))
print(int(t) if t==int(t) else round(t,10))
