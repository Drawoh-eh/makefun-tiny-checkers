import os,json,urllib.request as U,urllib.error as E
Q=[(i%4*2+i//4%2,i//4) for i in range(32)]
S=['abcdefgh'[x]+str(y+1) for x,y in Q]
D=[]
for x,y in Q:
 D.append([tuple(Q.index(p) if p in Q else -1 for p in ((x+dx,y+dy),(x+2*dx,y+2*dy))) for dx,dy in ((-1,1),(1,1),(-1,-1),(1,-1))])
def parse(s):
 b,t,c=s.split();return tuple(sum(1<<i for i,v in enumerate(b) if v==p) for p in ('wWbB' if t=='w' else 'bBwW'))+(t=='w',int(c))
T=[[[[(j,z) for j,z in (D[i] if kg else D[i][2*t:2*t+2]) if j>=0] for i in range(32)] for kg in range(2)] for t in range(2)]
P=[[[((7-y if t else y)*3+min(x,7-x)*2+(8 if (y==7 if t else y==0) and E else 0)) for x,y in Q] for E in range(2)] for t in range(2)]
K=[4*(min(x,7-x)+min(y,7-y)) for x,y in Q]
def gen(b):
 m,k,e,f,t,c=b;o=m|k|e|f;O=[]
 def jp(i,m,k,e,f,pa,v):
  hit=0
  for j,z in T[t][bool(k>>i&1)][i]:
   if z<0 or not (e|f)>>j&1 or (m|k|e|f)>>z&1:continue
   hit=1;a=1<<i;h=1<<j;n=1<<z;kg=k&a;nm=m^a if not kg else m;nk=k^a if kg else k
   cr=z//4==(0 if t else 7);nm|=n if not kg and not cr else 0;nk|=n if kg or cr else 0
   ne=e&~h;nf=f&~h;p=pa+(z,);w=v+(190 if f&h else 100)
   if cr and not kg:O.append(((ne,nf,nm,nk,not t,0),p,w))
   else:jp(z,nm,nk,ne,nf,p,w)
  if not hit and v:O.append(((e,f,m,k,not t,0),pa,v))
 bb=m|k
 while bb:
  a=bb&-bb;bb-=a;i=a.bit_length()-1;jp(i,m,k,e,f,(i,),0)
 if O:return O
 bb=m|k
 while bb:
  a=bb&-bb;bb-=a;i=a.bit_length()-1
  for j,z in T[t][bool(k&a)][i]:
   if not o>>j&1:
    n=1<<j;kg=k&a or j//4==(0 if t else 7)
    O.append(((e,f,(m&~a)|(0 if kg else n),(k&~a)|(n if kg else 0),not t,c+1),(i,j),0))
 return O
A=0x0e0e0e0e;C=0x70707070
def mob(x,t):
 return x>>4|(x&A)>>5|(x&C)>>3 if t else x<<4|(x&A)<<3|(x&C)<<5
def val(b):
 m,k,e,f,t,c=b;n=(m|k|e|f).bit_count();v=0;o=4294967295^(m|k|e|f)
 for a,h,sg in ((m,k,1),(e,f,-1)):
  u=t if sg==1 else not t;v+=sg*2*((mob(a|h,u)|mob(h,not u))&o).bit_count()
  v+=sg*(100*a.bit_count()+(205+(24-n)*2)*h.bit_count());ps=P[t if sg==1 else not t][n>14]
  while a:
   z=a&-a;a-=z;v+=sg*ps[z.bit_length()-1]
  while h:
   z=h&-h;h-=z;v+=sg*K[z.bit_length()-1]
 return v+v*(24-n)//100
N=12000

def choose(b,rep=(),ply=0):
 global nodes
 M=gen(b)
 if len(M)==1:return M[0][1]
 nodes=0;tt={};L={};H={};bst=M[0][1]
 def sr(b,d,a,z,p):
  global nodes
  nodes+=1
  if nodes>N:raise OverflowError
  if b[5]>=40 or ply+p>=400:return 0
  q=tt.get(b);old=a
  if q and q[0]>=d:
   _,v,fl,_=q;v=v-p if v>29000 else v+p if v<-29000 else v
   if fl==0 or fl==1 and v>=z or fl==2 and v<=a:return v
  ms=gen(b)
  if not ms:return p-30000
  cap=ms[0][2]
  if d<=0 and not cap:return val(b)+6
  h=q[3] if q else None
  ms.sort(key=lambda m:(m[1]==h,m[2],m[1] in L.get(p,()),H.get(m[1],0)),reverse=True)
  v=-40000;mv=ms[0][1]
  for nb,pa,c in ms:
   s=-sr(nb,d-1,-z,-a,p+1)
   if p==0 and nb[:5] in rep and val(b)>50:s-=45
   if s>v:v=s;mv=pa
   if v>a:a=v
   if a>=z:
    if not c:L[p]=(pa,)+L.get(p,())[:1];H[pa]=H.get(pa,0)+max(d,1)**2
    break
  tt[b]=(d,v+p if v>29000 else v-p if v<-29000 else v,1 if v>=z else 2 if v<=old else 0,mv)
  return v
 for d in range(1,9 if sum(map(int.bit_count,b[:4]))<9 else 60):
  try:
   v=sr(b,d,-40000,40000,0);bst=tt[b][3]
   if abs(v)>29000:break
  except OverflowError:break
 return bst
def run():
 def post(u,data):
  r=U.Request(os.environ['MAKEFUN_ENV_URL']+u,json.dumps(data).encode(),{'Content-Type':'application/json'})
  return json.load(U.urlopen(r))
 while True:
  g=post('/game',{})
  if g['status']=='done':return
  while g['status']=='your_move':
   b=parse(g['position']);seen={}
   s=parse(g.get('start_position',g['position']))
   for text in g.get('moves',[]):
    seen[s[:5]]=seen.get(s[:5],0)+1
    for nb,p,c in gen(s):
     if ''.join(S[i] for i in p)==text:s=nb;break
   h=[p for p in seen if seen[p]>=2]
   p=choose(b,h,g.get('plies',0));m=''.join(S[i] for i in p)
   try:g=post('/move',{'game':g['game'],'move':m})
   except E.HTTPError as e:
    if e.code!=400:raise
    g=post('/move',{'game':g['game'],'move':g['legal_moves'][0]})
if __name__=='__main__':run()
