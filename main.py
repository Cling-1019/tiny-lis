from bisect import*
import os
f=os.listdir('/input')[0]
*a,=map(int,open('/input/'+f).read().split());o=''
a.pop(0)
while a:
 n=a.pop(0);d=[]
 for x in a[:n]:d[(j:=bisect_left(d,x)):j+1]=[x]
 del a[:n];o+=f'{len(d)}\n'
os.makedirs('/output',exist_ok=1)
open(f'/output/{f[:-3]}.out','w').write(o)
