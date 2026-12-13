import glob,re;f=glob.glob('/input/*')[0];o=open(f.replace('in','out'),'w')
for g in re.split(r' \d+',open(f).read())[1:]:
 w=g.find('\n',1);g+='#'*w;d={g.find('S'):0};q=[*d]
 for i in q:
  for j in i-1,i+1,i-w,i+w:
   if(g[j]in'.E')>(j in d):d[j]=d[i]+1;q+=[j]
 print(d.get(g.find('E'),-1),file=o)
