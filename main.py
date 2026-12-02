import os, json
from http.client import HTTPConnection as h
P=0x0F0F0F0F;Q=P<<4;R=0xEEEEEEEE;S=R>>1;T=0xFFFFFFFF
def UR(b):return((b&P)<<4|(b&Q&S)<<5)&T
def UL(b):return((b&P&R)<<3|(b&Q)<<4)&T
def DR(b):return(b&P)>>4|(b&Q&S)>>3
def DL(b):return(b&P&R)>>5|(b&Q)>>4
AD=(UR,UL,DR,DL)
f=[(s%4)*2+(s//4)%2 for s in range(32)]
PB=[3*(s//4)+2*(1<=s%4<=2)+8*(s//4==6) for s in range(32)]
PW=[PB[31-s] for s in range(32)]
PK=[max(0,12-2*int(abs(f[s]-3.5)+abs(s//4-3.5))) for s in range(32)]
C=int.bit_count
def I(b):return b.bit_length()-1
def g(x,U):
 r=0
 while x:
  b=x&-x;r+=U[I(b)];x^=b
 return r
def e(bm,bk,wm,wk):
 v=100*(C(bm)-C(wm))+140*(C(bk)-C(wk))
 v+=g(bm,PB)-g(wm,PW)+g(bk,PK)-g(wk,PK)
 t=C(bm|bk|wm|wk)
 if t<10:v+=v*(10-t)//20
 return v
def j(p,o,e,k,d,pa,c,u,r):
 n=0
 for V in d:
  if(m:=V(p))&e:
   if(l:=V(m))and not l&o:
    n=1;q=pa+(I(l),)
    if l&r and not k:u.append((q,c|m))
    else:j(l,(o^m)&~p|l,e^m,k,d,q,c|m,u,r)
 if not n and c:u.append((pa,c))
def w(bm,bk,wm,wk,t,q=0):
 if t:SM,SK,EM,EK=wm,wk,bm,bk;FD=(DR,DL);CR=15
 else:SM,SK,EM,EK=bm,bk,wm,wk;FD=(UR,UL);CR=0xF0000000
 EN=EM|EK;o=bm|bk|wm|wk;u=[]
 c=any(V(SM)&EN and V(V(SM)&EN)&~o for V in FD)or any(V(SK)&EN and V(V(SK)&EN)&~o for V in AD)
 if c:
  for X,Y,Z in((SM,FD,0),(SK,AD,1)):
   y=X
   while y:
    p=y&-y;y^=p;j(p,o,EN,Z,Y,(I(p),),0,u,CR)
  u.sort(key=lambda m:-C(m[1]));return u
 if q:return u
 v=[]
 for X,Y in((SM,FD),(SK,AD)):
  y=X
  while y:
   p=y&-y;y^=p
   for V in Y:
    z=V(p)
    if z and not z&o:v.append(((I(p),I(z)),0))
 v.sort(key=lambda m:(-(m[0][1]//28 if t==0 else m[0][1]//4==0),-H[m[0][0]*32+m[0][1]]))
 return v
def A(bm,bk,wm,wk,t,m):
 s,z=m[0][0],m[0][-1];c=m[1];X=[bm,bk,wm,wk];i=t*2
 if X[i]>>s&1:
  X[i]^=1<<s
  if 7-7*t==z//4:X[i+1]|=1<<z
  else:X[i]|=1<<z
 else:X[i+1]^=1<<s;X[i+1]|=1<<z
 X[2-i]&=~c;X[3-i]&=~c
 return X
K=[0];TT={};L=25000;W=100000;H=[0]*1024
class Z(Exception):...
def SR(bm,bk,wm,wk,t,nc,d,a,b,pl):
 K[0]+=1
 if K[0]>L:raise Z
 if nc>39:return 0
 k=bm|bk<<32|wm<<64|wk<<96|nc<<129|t<<128
 e=TT.get(k)
 if e and d<=e[0]:
  if not e[2]:return e[1]
  if e[2]==1:a=max(e[1],a)
  if e[2]==2:b=min(e[1],b)
  if b<=a:return e[1]
 if d==0:return QS(bm,bk,wm,wk,t,a,b,pl)
 mv=w(bm,bk,wm,wk,t)
 if not mv:return-(W-pl)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 ao=a;bv=-W;bmv=None
 for n in mv:
  v=-SR(*A(bm,bk,wm,wk,t,n),t^1,0 if n[1] else nc+1,d-1,-b,-a,pl+1)
  if v>bv:bv=v;bmv=n
  if a<v:a=v
  if a>=b:
   if not n[1]:H[n[0][0]*32+n[0][1]]+=d*d
   TT[k]=d,bv,1,bmv;return bv
 TT[k]=d,bv,2 if bv<=ao else 0,bmv
 return bv
def QS(bm,bk,wm,wk,t,lo,hi,pl):
 K[0]+=1
 if K[0]>L:raise Z
 v=e(bm,bk,wm,wk)
 if t:v=-v
 if hi<=v:return hi
 if v>lo:lo=v
 mv=w(bm,bk,wm,wk,t,1)
 if not mv:
  if t:SM,SK=wm,wk;FD=(DR,DL)
  else:SM,SK=bm,bk;FD=(UR,UL)
  occ=bm|bk|wm|wk
  if not(any(V(SM)&~occ for V in FD)or any(V(SK)&~occ for V in AD)):return-(W-pl)
  return lo
 for n in mv:
  v=-QS(*A(bm,bk,wm,wk,t,n),t^1,-hi,-lo,pl+1)
  if hi<=v:return hi
  if v>lo:lo=v
 return lo
def CH(bm,bk,wm,wk,t,nc,mv):
 if len(mv)==1:return mv[0]
 K[0]=0;best=mv[0]
 for d in range(1,13):
  try:
   a=-W;b=W;bv=-W;bb=None
   for n in mv:
    v=-SR(*A(bm,bk,wm,wk,t,n),t^1,0 if n[1] else nc+1,d-1,-b,-a,1)
    if v>bv:bv=v;bb=n
    if a<v:a=v
   best=bb;mv=[best]+[n for n in mv if n!=best]
  except Z:
   break
 return best
G=w;ap=A;F=f
def main():
 u=os.getenv('MAKEFUN_ENV_URL')[7:].split(':')
 c=h(u[0],int(u[1]),120)
 def post(q,o):
  c.request('POST',q,json.dumps(o))
  return json.loads(c.getresponse().read())
 while 1:
  g=post('/game',{})
  if 'done'==g['status']:break
  while g['status']=='your_move':
   bs,sd,nc=g['position'].split()
   B=[0]*4
   for i,ch2 in enumerate(bs):
    if ch2!='.':B['bBwW'.index(ch2)]|=1<<i
   bm,bk,wm,wk=B
   t=1 if sd=='w' else 0
   mv=w(bm,bk,wm,wk,t)
   if not mv:
    g=post('/resign',{'game':g['game']})
    break
   m=CH(bm,bk,wm,wk,t,int(nc),mv)
   s=''.join(chr(97+f[x])+str(x//4+1)for x in m[0])
   lm=g.get('legal_moves')or[]
   if s not in lm and lm:s=lm[0]
   g=post('/move',{'move':s,'game':g['game']})
main()
