import json,os
from http.client import HTTPConnection
from urllib.parse import urlsplit
S=[i for i in range(64)if(i//8+i)%2==0]
F=sum(1<<i for i in S)
R=[F&255<<8*r for r in range(8)]
I=[1<<i for i in S]
N={i:chr(97+i%8)+str(1+i//8)for i in S}
D=[]
for a in(1,-1):
 for b in(1,-1):
  d=8*a+b
  D.append((d,sum(1<<i for i in S if 0<=i%8+b<8 and 0<=i//8+a<8),sum(1<<i for i in S if 0<=i%8+2*b<8 and 0<=i//8+2*a<8)))
def H(x,d):
 return x<<d if d>0 else x>>-d
def M(p,s,L=False,P=False):
 m,k,e,h=p[2*s:]+p[:2*s]
 o=e|h
 v=F^(m|k|o)
 w=R[7-7*s]
 u=[]
 def J(x,m,k,e,h,q,f,t=False):
  n=len(u)
  if not t:
   for j,(d,_,a) in enumerate(D):
    if x&a and(x&k or j//2==s):
     y=H(x,d);z=H(y,d)
     if y&(e|h)and z&f:W(x,z,y,m,k,e,h,q,f)
  if len(u)==n:
   Y=(m,k,e,h)
   u.append((Y[2:]+Y[:2]if s else Y,q))
 def W(x,z,y,m,k,e,h,q,f):
  c=bool(x&m and z&w)
  J(z,m if x&k else m^x^(0 if c else z),k^x^z if x&k else k|(z if c else 0),e&~y,h&~y,q+N[z.bit_length()-1]if P else'',f^x^z^y,c)
 for j,(d,_,a) in enumerate(D):
  l=(k|m)if j//2==s else k
  r=l&a&H(o&H(v,-d),-d)
  while r:
   x=r&-r;r^=x
   W(x,H(x,2*d),H(x,d),m,k,e,h,N[x.bit_length()-1]if P else'',v)
 if u:return u,True
 for j,(d,a,_) in enumerate(D):
  r=((k|m)if j//2==s else k)&a&H(v,-d)
  if r and L:return True,False
  while r:
   x=r&-r;r^=x
   z=H(x,d)
   q=(m,k^x^z,e,h)if x&k else(m^x,k|z,e,h)if z&w else(m^x^z,k,e,h)
   u.append((q[2:]+q[:2]if s else q,N[x.bit_length()-1]+N[z.bit_length()-1]if P else''))
 return u,False
C=F&0x003c3c3c3c3c0000
E=F&0xff818181818181ff
A=R[4]|R[5]|R[6]
B=R[1]|R[2]|R[3]
def V(p,s):
 a,b,c,d=p
 i=a.bit_count();j=b.bit_count();k=c.bit_count();l=d.bit_count()
 n=i-k;g=j-l
 return(1-2*s)*(n*100+g*173+(n+g)*(24-i-j-k-l)+5*((a&C).bit_count()-(c&C).bit_count())-8*((b&E).bit_count()-(d&E).bit_count())+4*((a&A).bit_count()-(c&B).bit_count()+(a&R[0]).bit_count()-(c&R[7]).bit_count()))
class L(Exception):pass
def G(g,T):
 p=tuple(sum(x for x,y in zip(I,g['position'])if y==c)for c in 'bBwW')
 s=int(g['position'].split()[1]=='w')
 n=g['no_capture_plies']
 l=g['max_plies']-g['plies']
 r,t=M(p,s,P=True)
 O={}
 d=0
 def Q(p,s,n,l,e,a,b):
  nonlocal d
  d+=1
  if d>T:raise L
  if n>=40:return 0
  k=(p,s,n,l)
  w=O.get(k)
  if w:
   y,v,f,q=w
   if y>=e and(f==0 or f==1 and v>=b or f==-1 and v<=a):return v
  z,c=M(p,s,e<=0 or l==0)
  if not z:return-10000-l
  if not l:return 0
  if z is True:return V(p,s)
  A=a
  X=0 if c else n+1
  if len(z)>1 and(w or e>1):
   z.sort(key=lambda i:20000 if w and i[0]==w[3]else V(i[0],s),reverse=True)
  v=-12000
  for q,_ in z:
   x=-Q(q,1-s,X,l-1,e-1,-b,-a)
   if x>v:v,Y=x,q
   if x>a:a=x
   if a>=b:break
  O[k]=e,v,1 if v>=b else-1 if v<=A else 0,Y
  return v
 r.sort(key=lambda i:V(i[0],s),reverse=True)
 B=r[0][1]
 try:
  for e in range(1,22):
   a=-12000
   for q,m in r:
    v=-Q(q,1-s,0 if t else n+1,l-1,e-1,-12000,-a)
    if v>a:a,Y=v,m
   B=Y
   if abs(a)>=10000:break
   r.sort(key=lambda i:i[1]!=B)
 except L:pass
 return B,d
def run():
 u=urlsplit(os.environ['MAKEFUN_ENV_URL'])
 c=HTTPConnection(u.netloc)
 def K(t,b):
  c.request('POST',u.path.rstrip('/')+t,json.dumps(b))
  return json.load(c.getresponse())
 while True:
  g=K('/game',{})
  if g['status']=='done':break
  R=640000
  while g['status']=='your_move':
   m,*n=g['legal_moves']
   if n and R>0:
    m,d=G(g,min(21000,R//18))
    R-=d
   g=K('/move',{'game':g['game'],'move':m})
if __name__=='__main__':run()
