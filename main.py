import glob,bisect
p=glob.glob('/input/*')[0]
d=[*map(int,open(p).read().split())]
i=1
b=bisect.bisect_left
f=open('/output/'+p[7:-3]+'.out','w')
for _ in range(d[0]):
 n=d[i];i+=1
 t=[]
 for x in d[i:i+n]:
  j=b(t,x)
  t[j:j+1]=x,
 print(len(t),file=f)
 i+=n
