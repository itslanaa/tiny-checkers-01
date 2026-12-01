import os,json
from http.client import HTTPConnection as H
O=0x0F0F0F0F;V=O<<4;A=0xEEEEEEEE;C=A>>1;M=0xFFFFFFFF
def NE(b):return((b&O)<<4|(b&V&C)<<5)&M
def NW(b):return((b&O&A)<<3|(b&V)<<4)&M
def SE(b):return(b&O)>>4|(b&V&C)>>3
def SW(b):return(b&O&A)>>5|(b&V)>>4
F=[2*(s&3)+((s>>2)&1)for s in range(32)]
PM=[(s>>2)*3+((s&3)in(1,2))*2+(s>>2==6)*8 for s in range(32)]
PW=[PM[31-s]for s in range(32)]
PK=[max(0,12-int(abs(F[s]-3.5)+abs((s>>2)-3.5))*2)for s in range(32)]
B=int.bit_count
def S(b):return b.bit_length()-1
def P(x,T):
 s=0
 while x:
  b=x&-x;s+=T[S(b)];x^=b
 return s
def E(bm,bk,wm,wk):
 s=100*(B(bm)-B(wm))+140*(B(bk)-B(wk))
 s+=P(bm,PM)-P(wm,PW)+P(bk,PK)-P(wk,PK)
 t=B(bm|bk|wm|wk)
 if t<10:s+=s*(10-t)//20
 return s
def J(p,o,e,k,d,pa,c,u,r):
 a=0
 for D in d:
  if(m:=D(p))&e:
   if(l:=D(m))and not l&o:
    a=1;q=pa+(S(l),)
    if not k and l&r:u.append((q,c|m))
    else:J(l,(o^m)&~p|l,e^m,k,d,q,c|m,u,r)
 if not a and c:u.append((pa,c))
def G(bm,bk,wm,wk,t,q=0):
 if t:M,K,OM,OK=wm,wk,bm,bk;F2=(SE,SW);R2=15
 else:M,K,OM,OK=bm,bk,wm,wk;F2=(NE,NW);R2=0xF0000000
 E2=OM|OK;o=bm|bk|wm|wk;u=[]
 c=any(D(M)&E2 and D(D(M)&E2)&~o for D in F2)or any(D(K)&E2 and D(D(K)&E2)&~o for D in (NE,NW,SE,SW))
 if c:
  for X,Y,Z in((M,F2,0),(K,(NE,NW,SE,SW),1)):
   x=X
   while x:
    p=x&-x;x^=p;J(p,o,E2,Z,Y,(S(p),),0,u,R2)
  u.sort(key=lambda m:-B(m[1]));return u
 if q:return u
 v=[]
 for X,Y in((M,F2),(K,(NE,NW,SE,SW))):
  x=X
  while x:
   p=x&-x;x^=p
   for D in Y:
    z=D(p)
    if z and not z&o:v.append(((S(p),S(z)),0))
 v.sort(key=lambda m:(-(m[0][1]//28 if t==0 else m[0][1]//4==0),-Q[m[0][0]*32+m[0][1]]))
 return v
def ap(bm,bk,wm,wk,t,m):
 a,z=m[0][0],m[0][-1];c=m[1];X=[bm,bk,wm,wk];i=2*t
 if X[i]>>a&1:
  X[i]^=1<<a
  if z//4==7-7*t:X[i+1]|=1<<z
  else:X[i]|=1<<z
 else:X[i+1]^=1<<a;X[i+1]|=1<<z
 X[2-i]&=~c;X[3-i]&=~c
 return X
N=[0];TT={};BG=25000;MT=100000;Q=[0]*1024
class X(Exception):pass
def sr(bm,bk,wm,wk,t,nc,d,a,b,pl):
 N[0]+=1
 if N[0]>BG:raise X
 if nc>=40:return 0
 k=bm|bk<<32|wm<<64|wk<<96|t<<128|nc<<129
 e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  if e[2]==2:b=min(b,e[1])
  if a>=b:return e[1]
 if d==0:return qs(bm,bk,wm,wk,t,a,b,pl)
 mv=G(bm,bk,wm,wk,t)
 if not mv:return-(MT-pl)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 ao=a;bv=-MT;bmv=None
 for m in mv:
  v=-sr(*ap(bm,bk,wm,wk,t,m),t^1,0 if m[1] else nc+1,d-1,-b,-a,pl+1)
  if v>bv:bv=v;bmv=m
  if v>a:a=v
  if a>=b:
   if not m[1]:Q[m[0][0]*32+m[0][1]]+=d*d
   TT[k]=(d,bv,1,bmv);return bv
 TT[k]=(d,bv,0 if bv>ao else 2,bmv)
 return bv
def qs(bm,bk,wm,wk,t,a,b,pl):
 N[0]+=1
 if N[0]>BG:raise X
 v=E(bm,bk,wm,wk)
 if t:v=-v
 if v>=b:return b
 if v>a:a=v
 mv=G(bm,bk,wm,wk,t,1)
 if not mv:
  if t:M,K=wm,wk;F2=(SE,SW)
  else:M,K=bm,bk;F2=(NE,NW)
  o=bm|bk|wm|wk
  if not(any(D(M)&~o for D in F2)or any(D(K)&~o for D in (NE,NW,SE,SW))):return-(MT-pl)
  return a
 for m in mv:
  v=-qs(*ap(bm,bk,wm,wk,t,m),t^1,-b,-a,pl+1)
  if v>=b:return b
  if v>a:a=v
 return a
def ch(bm,bk,wm,wk,t,nc,mv):
 if len(mv)==1:return mv[0]
 N[0]=0;best=mv[0]
 for d in range(1,13):
  try:
   a=-MT;b=MT;bv=-MT;bb=None
   for m in mv:
    v=-sr(*ap(bm,bk,wm,wk,t,m),t^1,0 if m[1] else nc+1,d-1,-b,-a,1)
    if v>bv:bv=v;bb=m
    if v>a:a=v
   best=bb
   mv=[best]+[m for m in mv if m!=best]
  except X:
   break
 return best
def main():
 u=os.environ['MAKEFUN_ENV_URL'][7:].split(':')
 c=H(u[0],int(u[1]),120)
 def post(p,o):
  c.request('POST',p,json.dumps(o))
  return json.loads(c.getresponse().read())
 while 1:
  g=post('/game',{})
  if g['status']=='done':break
  while g['status']=='your_move':
   bs,sd,nc=g['position'].split(' ')
   B=[0,0,0,0]
   for i,ch2 in enumerate(bs):
    if ch2!='.':B['bBwW'.index(ch2)]|=1<<i
   bm,bk,wm,wk=B
   t=0 if sd=='b' else 1
   mv=G(bm,bk,wm,wk,t)
   if not mv:
    g=post('/resign',{'game':g['game']});break
   m=ch(bm,bk,wm,wk,t,int(nc),mv)
   s=''.join(chr(97+F[x])+str((x>>2)+1)for x in m[0])
   lm=g.get('legal_moves') or []
   if lm and s not in lm:s=lm[0]
   g=post('/move',{'game':g['game'],'move':s})
main()
