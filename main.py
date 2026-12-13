import glob as g;f=g.glob('/in*/*')[0];o=open(f.replace('in','out'),'w')
for g in g.re.findall(r'\n\D+',open(f).read()):
 h=g.find;w=h('\n',1);g+='#'*w;d={h('S'):0};q=[*d]
 for i in q:
  for j in i-1,i+1,i-w,i+w:
   if(g[j]in'.E')>(j in d):d[j]=d[i]+1;q+=[j]
 print(d.get(h('E'),-1),file=o)
