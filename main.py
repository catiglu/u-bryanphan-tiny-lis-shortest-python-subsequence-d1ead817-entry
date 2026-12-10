import glob,bisect,os
e=os.environ
p=glob.glob(e.get('MAKEFUN_INPUT_DIR','/input')+'/*')[0]
d=[*map(int,open(p).read().split())]
i=1
b=bisect.bisect_left
f=open(e.get('MAKEFUN_OUTPUT_DIR','/output')+'/'+os.path.basename(p)[:-3]+'.out','w')
for _ in range(d[0]):
 n=d[i];i+=1
 t=[]
 for x in d[i:i+n]:
  j=b(t,x)
  t[j:j+1]=x,
 print(len(t),file=f)
 i+=n
