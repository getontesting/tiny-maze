for _ in' '*int(input()):
 r,c=map(int,input().split());w=c+2;g='#'*w+''.join('#'+input()+'#'for _ in' '*r)+'#'*w
 d={g.index('S'):0};q=[*d]
 for p in q:
  for n in p-1,p+1,p-w,p+w:
   if g[n]>'#'and n not in d:d[n]=d[p]+1;q+=n,
 print(d.get(g.index('E'),-1))
