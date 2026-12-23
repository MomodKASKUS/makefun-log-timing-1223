import sys,re
s=sum(map(float,re.findall(r'took=([\d.]+)ms',sys.stdin.read())))
print(int(s) if s==int(s) else s)
