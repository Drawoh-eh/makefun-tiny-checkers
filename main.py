import os,json,urllib.request as U
from functools import lru_cache as F
Q=[(s%4*2+s//4%2,s//4) for s in range(32)]
S=['abcdefgh'[x]+str(y+1) for x,y in Q]
J=[]
for x,y in Q:
 J.append([tuple(Q.index(v) if v in Q else -1 for v in ((x+dx,y+dy),(x+2*dx,y+2*dy))) for dx,dy in ((-1,1),(1,1),(-1,-1),(1,-1))])
def parse(s):
 b,t,c=s.split();return tuple(sum(1<<i for i,v in enumerate(b) if v==p) for p in ('wWbB' if t=='w' else 'bBwW'))+(t=='w',int(c))
T=[[[[(j,z,1<<j,1<<z if z>=0 else 0) for j,z in (J[i] if g else J[i][2*t:2*t+2]) if j>=0] for i in range(32)] for g in range(2)] for t in range(2)]
P=[[[((7-y if t else y)*3+min(x,7-x)*2+(8 if (y==7 if t else y==0) and h else 0)) for x,y in Q] for h in range(2)] for t in range(2)]
K=[4*(min(x,7-x)+min(y,7-y)) for x,y in Q]
B=[[[sum(p[j+i*8] for j in range(8) if v>>j&1) for v in range(256)] for i in range(4)] for p in (*P[0],*P[1],K)]
def ps(x,p):return x and p[0][x&255]+p[1][x>>8&255]+p[2][x>>16&255]+p[3][x>>24]
@F(16384)
def g(b):
 m,k,e,f,t,c=b;o=m|k|e|f;R=[]
 def jp(i,m,k,e,f,p,v):
  hit=0
  for j,z,h,n in T[t][bool(k>>i&1)][i]:
   if not n or not (e|f)&h or (m|k|e|f)&n:continue
   hit=1;a=1<<i;kg=k&a;cr=z//4==(0 if t else 7)
   mm=(m&~a)|(0 if kg or cr else n);kk=(k&~a)|(n if kg or cr else 0)
   ee=e&~h;ff=f&~h;pp=p+(z,);vv=v+(190 if f&h else 100)
   if cr and not kg:R.append(((ee,ff,mm,kk,not t,0),pp,vv))
   else:jp(z,mm,kk,ee,ff,pp,vv)
  if not hit and v:R.append(((e,f,m,k,not t,0),p,v))
 bb=(m|k)&mob(e|f,not t)|k&mob(e|f,t)
 while bb:
  a=bb&-bb;bb-=a;i=a.bit_length()-1;jp(i,m,k,e,f,(i,),0)
 if R:return tuple(R)
 bb=m|k
 while bb:
  a=bb&-bb;bb-=a;i=a.bit_length()-1
  for j,z,n,_ in T[t][bool(k&a)][i]:
   if not o&n:
    kg=k&a or j//4==(0 if t else 7)
    R.append(((e,f,(m&~a)|(0 if kg else n),(k&~a)|(n if kg else 0),not t,c+1),(i,j),0))
 return tuple(R)
def gen(b):return list(g(b))
A=0x0e0e0e0e;C=0x70707070
def mob(x,t):
 return x>>4|(x&A)>>5|(x&C)>>3 if t else x<<4|(x&A)<<3|(x&C)<<5
@F(16384)
def val(b):
 m,k,e,f,t,c=b;n=(m|k|e|f).bit_count();v=0;o=0xffffffff^(m|k|e|f)
 for a,h,s in ((m,k,1),(e,f,-1)):
  u=t if s==1 else not t
  v+=s*(2*((mob(a|h,u)|mob(h,not u))&o).bit_count()+100*a.bit_count()+(205+(24-n)*2)*h.bit_count()+ps(a,B[2*u+(n>14)])+ps(h,B[4]))
 return v+v*(24-n)//100
N=28000
def choose(b,rep=(),ply=0):
 global nodes
 nodes=0;ms=gen(b)
 if len(ms)==1:return ms[0][1]
 tt={};L={};H={};bst=ms[0][1];n=N//(3 if sum(map(int.bit_count,b[:4]))<9 else 1)
 def go(b,d,a,z,p):
  global nodes
  nodes+=1
  if nodes>n:raise OverflowError
  if b[5]>=40 or ply+p>=400:return 0
  q=tt.get(b);old=a
  if q and d<=q[0]:
   _,v,fg,_=q;v=v-p if v>29000 else v+p if v<-29000 else v
   if fg==0 or fg==1 and v>=z or fg==2 and v<=a:return v
  xs=gen(b)
  if not xs:return p-30000
  if d<=0 and not xs[0][2]:return val(b)+6
  r=q and q[3]
  xs.sort(key=lambda m:(m[1]==r,m[2],m[1] in L.get(p,()),H.get(m[1],0)),reverse=True)
  v=-40000;bm=xs[0][1]
  for i,(nb,pt,c) in enumerate(xs):
   s=-go(nb,d-1-(d>2 and i>2 and not c and p>0),-z if not i else -a-1,-a,p+1)
   if i and s>a:s=-go(nb,d-1,-z,-a,p+1)
   if p==0 and nb[:5] in rep and val(b)>50:s-=45
   if s>v:v=s;bm=pt
   if v>a:a=v
   if a>=z:
    if not c:L[p]=(pt,)+L.get(p,())[:1];H[pt]=H.get(pt,0)+d*d
    break
  tt[b]=(d,v+p if v>29000 else v-p if v<-29000 else v,1 if v>=z else 2 if v<=old else 0,bm)
  return v
 for d in range(1,61):
  try:
   s=go(b,d,-40000,40000,0);bst=tt[b][3]
   if abs(s)>29000:break
  except OverflowError:break
 return bst
def run():
 f=lambda u,d:json.load(U.urlopen(U.Request(os.getenv('MAKEFUN_ENV_URL')+u,json.dumps(d).encode(),{'Content-Type':'application/json'})))
 j=''.join
 while(b:=f('/game',{}))['status']!='done':
  while b['status']=='your_move':
   h={};s=parse(b['start_position'])
   for x in b['moves']:
    h[s[:5]]=s[:5]in h;s=next((n for n,p,c in gen(s) if j(S[i]for i in p)==x),s)
   d={'game':b['game'],'move':j(S[i]for i in choose(parse(b['position']),[k for k in h if h[k]],b['plies']))}
   try:b=f('/move',d)
   except U.HTTPError:d['move']=b['legal_moves'][0];b=f('/move',d)
if'__main__'==__name__:run()
