import posix as P
def _sw(W,X,Y,u):
 k=u.bit_length();b=k+1;o=((1<<W*b+b)-1)//((1<<b)-1);g=o<<k;d=0
 for w,v in zip(X,Y):c=(d+v*o)>>w*b;t=(d|g)-c;m=t&g;d=c+(t&(m-(m>>k)))
 return d%(1<<k)
def _hd(W,X,Y):
 if W<=128 and len(X)>4*W:
  K=[[]for _ in range(W+1)]
  for w,v in zip(X,Y):K[w].append(v)
  b1=sorted(K[1])[-W:]
  if len(b1)==W and max(Y)<=2*b1[0]:return sum(b1)
  X,Y=zip(*((w,v)for w in range(1,W+1)for v in sorted(K[w])[-(W//w):]))
 _,X,Y=zip(*sorted((-(v<<120)//w,w,v)for w,v in zip(X,Y)))
 if sum(X)<=W:return sum(Y)
 n=len(X);r=W;v=s=0
 while X[s]<=r:r-=X[s];v+=Y[s];s+=1
 w0,v0=X[s],Y[s];b,t=v,r
 for i in range(s+1,n):
  if X[i]<=t:t-=X[i];b+=Y[i]
 u2=v+max(r*Y[s+1]//X[s+1]if s+1<n else 0,v0+(r-w0)*Y[s-1]//X[s-1]if s else 0)
 if u2<=b:return b
 l=(v-b-1)*w0+r*v0;B,R,E,F,Q=0,W,[],[],[]
 for i in range(n):
  x,y=X[i],Y[i];d=y*w0-x*v0
  if d>l:B+=y;R-=x
  elif d>=-l and x<=R:E+=[x];F+=[y];Q+=[(d,-x,-y)if i<s else(-d,x,y)]
 m,S=len(E),sum(F)
 if sum(E)<=R:return max(b,B+S)
 H=R>1e5<S;im=m<=32 and m*R>2e5<m*S
 if m<=40 or H and not im:
  g,q,z=b-B,[(0,R,0)],50 if im else 1<<30 if H else 600
  while q:
   i,c,y=q.pop()
   if c*F[i]<(g+1-y)*E[i]:continue
   if(z:=z-1)<0:break
   j=i
   while j<m and E[j]<=c:c-=E[j];y+=F[j];j+=1
   if y>g:g=y
   for k in range(j,i-1,-1):
    if k<j:c+=E[k];y-=F[k]
    if k+1<m:q.append((k+1,c,y))
  else:return B+g
  b=B+g
 if im:
  l=(v-b-1)*w0+r*v0;ps=sorted(t for t in Q if t[0]<=l)
  def gn(a):
   e=[(0,0,0)]
   for p,w,y in a:e+=[(x+w,z+y,q+p)for x,z,q in e if q+p<=l]
   return sorted(e)
  def sc(A,C,b,u,t):
   j,z=0,-1<<99
   for x,y,_ in C[::-1]:
    while j<len(A)and A[j][0]<=r-u-x:z=max(z,A[j][1]);j+=1
    if j:b=max(b,v+t+y+z)
   return b
  A,C=gn(ps[:7]),gn(ps[7:14])
  for p,w,y in[(0,0,0)]+ps[14:]:
   if p>l:break
   b=sc(A,C,b,w,y);l=(v-b-1)*w0+r*v0
  sv=[x for x in ps if x[0]<=l][::-1]
  return sc(gn(sv[::2]),gn(sv[1::2]),b,0,0)
 if R<=S:return max(b,B+_sw(R,E,F,u2-B))
 D=[0]+[R+1]*S;u=0
 for w,y in zip(E,F):
  for x in range(u,-1,-1):D[x+y]=min(D[x+y],D[x]+w)
  u+=y
 return max(b,B+max(x for x in range(u+1)if D[x]<=R))
def _run():
 f=P.listdir("/input")[0];d=P.open(f"/input/{f}",0);r=b""
 while b:=P.read(d,1<<22):r+=b
 ns=list(map(int,r.split()));o=[];A=o.append;p=1
 for _ in range(ns[0]):
  n,W=ns[p:p+2];p+=2;e=p+2*n
  if n>16 and sum(ns[p:e:2])<=W:x=sum(ns[p+1:e:2])
  else:
   U,V,sw,sv,x=[],[],0,0,0
   for i in range(p,e,2):
    w=ns[i]
    if w<=W and(v:=ns[i+1]):
     if w:U.append(w);V.append(v);sw+=w;sv+=v
     else:x+=v
   x+=sv if sw<=W else _sw(W,U,V,sv)if W<=64 and len(U)<=16 else _hd(W,U,V)
  p=e;A(str(x))
 d=("\n".join(o)+"\n").encode()
 o=P.open(f"/output/{f.removesuffix('.in')}.out",P.O_CREAT|P.O_TRUNC|1,420)
 while d:d=d[P.write(o,d):]
 P._exit(0)
_run()
