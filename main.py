import os;x,=os.listdir('/input');y=open('/input/'+x).read().split()[1:];s=open('/output/'+x[:-2]+'out','w')
while y:
 _=int(y[0])+2;k=len(y[2])+1;n='#'*k+'#'.join(y[2:_])+'#'*k;y=y[_:];r=[n.find('S')];o={r[0]:0}
 for a in r:
  for i in a-k,a+k,a-1,a+1:
   if n[i]!='#'and i not in o:o[i]=o[a]+1;r+=i,
 print(o.get(n.find('E'),-1),file=s)