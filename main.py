import re,glob
f=glob.glob('/input/*')[0]
print(sum(map(int,re.findall('took=(\\d{1,30})ms',open(f).read()))),file=open('/output'+f[6:-2]+'out','w'))
