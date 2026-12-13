import os;t,=os.listdir('/input');j=iter(open('/input/'+t).read().split());s=open('/output/'+t[:-2]+'out','w')
for w in range(int(next(j))):
 T=int(next(j));k=int(next(j))+1;n='#'*k+'#'.join(map(next,[j]*T))+'#'*k;r=[n.find('S')];o={r[0]:0}
 for a in r:
  for i in a-k,a+k,a+1,a-1:
   if n[i]!='#'and i not in o:o[i]=o[a]+1;r+=i,
 print(o.get(n.find('E'),-1),file=s)