import json,os,sys,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def P(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with R.urlopen(q)as r:return json.load(r)
F="abcdefgh"
Q=[F[(i%4)*2+(i//4)%2]+str(i//4+1)for i in range(32)]
N=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for s in range(32):
 r,f=s//4,(s%4)*2+(s//4)%2
 for d,(a,c)in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+c
  if 0<=x<8 and 0<=y<8:N[s][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*c
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+(y>>1)
A=[8,4,6,10,16,26,40,0]
K=[int(10-abs((s%4)*2+(s//4)%2-3.5)-abs(s//4-3.5))for s in range(32)]
V=[[0]*32 for _ in range(5)]
for s in range(32):
 V[1][s]=100+A[s//4];V[2][s]=300+K[s];V[3][s]=-100-A[7-s//4];V[4][s]=-300-K[s]
M=100000;B=60000;C=0;TOT=0;S=0;PC=24;T={}
class X(Exception):pass
def E(b,s,p,o,h,c,u):
 d=(0,1)if p==1 else(2,3)if p==3 else(0,1,2,3)
 f=0
 for k in d:
  m,t=N[s][k],J[s][k]
  if m>=0 and t>=0 and b[m]and(b[m]-1)//2!=o and not b[t]:
   f=1;q=b[m];b[m]=0;b[s]=0;b[t]=p
   if(p==1 and t>=28)or(p==3 and t<4):u.append((tuple(h+[t]),tuple(c+[m])))
   else:E(b,t,p,o,h+[t],c+[m],u)
   b[m]=q;b[s]=p;b[t]=0
 if not f and len(h)>1:u.append((tuple(h),tuple(c)))
def G(b,o,c=0):
 u=[]
 for s,p in enumerate(b):
  if p and(p-1)//2==o:E(b,s,p,o,[s],[],u)
 if u or c:return u
 for s,p in enumerate(b):
  if p and(p-1)//2==o:
   d=(0,1)if p==1 else(2,3)if p==3 else(0,1,2,3)
   for k in d:
    t=N[s][k]
    if t>=0 and not b[t]:u.append(((s,t),()))
 return u
def D(b,m):
 global S,PC
 w,x=m;p=b[w[0]];s=S;v=[];S-=V[p][w[0]]
 for c in x:v.append(b[c]);S-=V[b[c]][c];b[c]=0
 PC-=len(x)
 b[w[0]]=0;z=w[-1];n=p+1 if(p==1 and z>=28)or(p==3 and z<4)else p;b[z]=n;S+=V[n][z]
 return(p,s,tuple(v),PC+len(x))
def O(b,m,i):
 global S,PC
 w,x=m;p,s,v,pc=i;S=s;PC=pc;b[w[-1]]=0;b[w[0]]=p
 for c,q in zip(x,v):b[c]=q
def Y(b,o,a,e,y):
 global C
 C+=1
 if C>B:raise X
 t=(S*(72-PC))//48
 t=t if o==0 else-t
 if t>=e:return e
 if t>a:a=t
 if y>12:return a
 for m in G(b,o,1):
  i=D(b,m);v=-Y(b,1-o,-e,-a,y+1);O(b,m,i)
  if v>=e:return e
  if v>a:a=v
 return a
def W(b,o,d,a,e,y):
 global C
 C+=1
 if C>B:raise X
 k=(bytes(b),o);z=T.get(k);t=None
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>a:a=z[1]
  if z[2]==2 and z[1]<e:e=z[1]
  if a>=e:return z[1]
  t=z[3]
 m=G(b,o)
 if not m:return-M+y
 if d<=0:return Y(b,o,a,e,0)
 o0=a
 m.sort(key=lambda m:(0 if m==t else 1,-sum(300 if b[c]in(2,4)else 100 for c in m[1]),not((b[m[0][0]]==1 and m[0][-1]>=28)or(b[m[0][0]]==3 and m[0][-1]<4))))
 w=-M;q=m[0]
 for x in m:
  i=D(b,x);v=-W(b,1-o,d-1,-e,-a,y+1);O(b,x,i)
  if v>w:w=v;q=x
  if w>a:a=w
  if a>=e:break
 if len(T)>300000:T.clear()
 T[k]=(d,w,2 if w<=o0 else(1 if a>=e else 0),q)
 return w
def H(b,o):
 global C,B,TOT
 m=G(b,o)
 if len(m)==1:return m[0]
 n=sum(1 for p in b if p)
 t=8 if n<=11 else 7 if n<=18 else 6
 if TOT>12000000:t=min(t,6)
 C=0;B=8000 if TOT>12000000 else 60000
 w=m[0]
 for d in range(2,t+1):
  try:
   a=-M;q=m[0];u=-M
   for x in m:
    i=D(b,x);v=-W(b,1-o,d-1,-M,-a,1);O(b,x,i)
    if v>u:u=v;q=x
    if u>a:a=u
   w=q
  except X:break
 TOT+=C
 return w
D_={".":0,"b":1,"B":2,"w":3,"W":4}
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 o=0 if g["colour"]=="black" else 1
 while g["status"]=="your_move":
  b=[D_[c]for c in g["position"].split()[0]]
  S=sum(V[p][s]for s,p in enumerate(b)if p)
  PC=sum(1 for p in b if p)
  mv="".join(Q[s]for s in H(b,o)[0])
  if mv not in g["legal_moves"]:
   print("WARN",mv,g["legal_moves"],file=sys.stderr);mv=g["legal_moves"][0]
  g=P("/move",{"game":g["game"],"move":mv})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
