import os;f=os.listdir('/input')[0]
t=open('/input/'+f).read().split()[1:];o=''
while t:
 r,c=map(int,t[:2]);w=c+1;g='#'*w+'#'.join(t[2:r+2])+'#'*w;t=t[r+2:]
 d={g.find('S'):0};q=[*d]
 for x in q:
  for y in x+1,x-1,x+w,x-w:
   if g[y]!='#'and y not in d:d[y]=d[x]+1;q+=y,
 o+=str(d.get(g.find('E'),-1))+'\n'
open('/output/'+f[:-2]+'out','w').write(o)
