import glob
f,=glob.glob('/input/*');a=open(f).read().split()[1:];o=open(f.replace('in','out'),'w')
while a:
 n=int(a[0])+2;r=a[2:n];a=a[n:];w=len(r[0])+2;g='#'*w+'##'.join(r)+'#'*w
 v={g.find('S'):0};q=[*v]
 for p in q:
  for d in p-1,p+1,p-w,p+w:
   if g[d]>'#'and d not in v:v[d]=v[p]+1;q+=[d]
 print(v.get(g.find('E'),-1),file=o)
