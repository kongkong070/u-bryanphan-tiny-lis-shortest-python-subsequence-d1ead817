from bisect import*
import os
g=os.getenv
p=g('MAKEFUN_INPUT_DIR','/input')
f=os.listdir(p)[0]
a=map(int,open(p+'/'+f).read().split())
r=''
for _ in[0]*next(a):
 d=[]
 for x in[next(a)for _ in[0]*next(a)]:i=bisect_left(d,x);d[i:i+1]=x,
 r+=f'{len(d)}\n'
open(g('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-3]+'.out','w').write(r)
