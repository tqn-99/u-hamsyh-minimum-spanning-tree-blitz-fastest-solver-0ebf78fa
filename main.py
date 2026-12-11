import os
def main():
 f=os.listdir('/input')[0]
 d=list(map(int,open('/input/'+f,'rb').read().split()))
 n=d[0]
 us=d[2::3];vs=d[3::3];ws=d[4::3]
 p=list(range(n));s=[1]*n;t=0;c=0;m=n-1
 for i in sorted(range(len(ws)),key=ws.__getitem__):
  a=us[i]
  while p[a]!=a:
   p[a]=p[p[a]];a=p[a]
  b=vs[i]
  while p[b]!=b:
   p[b]=p[p[b]];b=p[b]
  if a!=b:
   if s[a]<s[b]:a,b=b,a
   p[b]=a;s[a]+=s[b];t+=ws[i];c+=1
   if c==m:break
 open('/output/'+f[:-2]+'out','w').write(str(t if c==m else -1)+'\n')
main()
