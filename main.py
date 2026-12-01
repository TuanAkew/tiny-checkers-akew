import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
R=[i//4 for i in range(32)]
F=[(i%4)*2+i//4%2 for i in range(32)]
AV=[0,0,2,4,7,11,16,0]
PM=tuple(AV[R[i]]+(3 if 1<R[i]<6 and 1<F[i]<6 else 0)-(F[i]%7==0)+(8 if R[i]==0 and F[i] in(2,6) else 4 if R[i]==0 and F[i]==4 else 0) for i in range(32))
PK=tuple(3*(min(F[i],7-F[i])+min(R[i],7-R[i]))-6 for i in range(32))
SQ=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
ST=[];JM=[]
for s in range(32):
 r,c=R[s],F[s];a=[];b=[]
 for dr,dc in((1,-1),(1,1),(-1,-1),(-1,1)):
  x,y=r+dr,c+dc
  a.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else -1)
  x,y=r+2*dr,c+2*dc
  b.append((x*4+y//2,(r+dr)*4+(c+dc)//2) if 0<=x<8 and 0<=y<8 else ())
 ST.append(tuple(a));JM.append(tuple(b))
def gen(a,b,k,blk):
 cp=[]
 m=a
 while m:
  l=m&-m;m^=l;s=l.bit_length()-1
  K=k>>s&1
  st=[(s,a,b,(s,),0)]
  while st:
   cur,me,op,pa,ca=st.pop()
   ex=0
   for d in range(4):
    if not K and (d<2)!=blk:continue
    j=JM[cur][d]
    if j and op>>j[1]&1 and not(me|op)>>j[0]&1:
     ex=1
     nm=me^(1<<cur)|(1<<j[0]);no=op^(1<<j[1]);np=pa+(j[0],);nc=ca|(1<<j[1])
     if not K and R[j[0]]==(7 if blk else 0):cp.append((np,nc))
     else:st.append((j[0],nm,no,np,nc))
   if not ex and len(pa)>1:cp.append((pa,ca))
 if cp:return cp,1
 q=[]
 m=a
 while m:
  l=m&-m;m^=l;s=l.bit_length()-1
  K=k>>s&1
  for d in range(4):
   if not K and (d<2)!=blk:continue
   t=ST[s][d]
   if t>=0 and not(a|b)>>t&1:q.append(((s,t),0))
 return q,0
def ap(a,b,k,blk,pa,ca):
 s0=pa[0];s1=pa[-1]
 na=a^(1<<s0)|(1<<s1)
 nk=k
 if k>>s0&1:nk^=(1<<s0)|(1<<s1)
 elif R[s1]==(7 if blk else 0):nk|=1<<s1
 return b^ca,na,nk,not blk
def S(p,k,f):
 s=0
 while p:
  l=p&-p;p^=l;i=l.bit_length()-1
  j=31-i if f else i
  s+=PK[j] if k>>i&1 else PM[j]
 return s
def MV(p,k):
 return 100*p.bit_count()+30*(p&k).bit_count()
def ev(a,b,k,blk):
 x,y=(a,b) if blk else (b,a)
 m=MV(x,k)-MV(y,k)
 v=m+S(x,k,0)-S(y,k,1)+m*(24-(a|b).bit_count())//96
 return v if blk else -v
TT={}
ND=[0]
KI=[0]*128
HI=[0]*1024
LIM=20000
class AB(Exception):pass
def sr(a,b,k,blk,d,al,be,pl):
 ND[0]+=1
 if ND[0]>LIM:raise AB
 key=(a,b,k,blk)
 e=TT.get(key)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 mv,cp=gen(a,b,k,blk)
 if not mv:return -99999+pl
 if d<=0 and not cp:
  v=ev(a,b,k,blk)
  TT[key]=(0,v,0,0)
  return v
 q=pl*2 if pl<64 else 126
 t=e[3] if e else 0
 mv.sort(key=lambda m:(0 if m==t else 1 if m[0][0]*32+m[0][-1] in(KI[q],KI[q+1]) else 2,-m[1].bit_count(),-HI[m[0][0]*32+m[0][-1]]))
 bs=-10**9;bm=0;ao=al;fl=2
 for m in mv:
  na,nb,nk,nbl=ap(a,b,k,blk,m[0],m[1])
  v=-sr(na,nb,nk,nbl,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=be:
   if not m[1]:
    i=m[0][0]*32+m[0][-1];KI[q+1]=KI[q];KI[q]=i;HI[i]+=d*d
   fl=1;break
 if fl!=1:fl=0 if bs>ao else 2
 TT[key]=(d,bs,fl,bm)
 return bs
def ch(a,b,k,blk):
 mv,cp=gen(a,b,k,blk)
 if len(mv)==1:return mv[0]
 mv.sort(key=lambda m:(-m[1].bit_count(),-HI[m[0][0]*32+m[0][-1]]))
 ND[0]=0;best=mv[0]
 try:
  for d in range(1,12):
   al=-10**9;bv=-10**9;bm=mv[0]
   for m in mv:
    na,nb,nk,nbl=ap(a,b,k,blk,m[0],m[1])
    v=-sr(na,nb,nk,nbl,d-1,-10**9,-al,1)
    if v>bv:bv=v;bm=m
    if v>al:al=v
   best=bm
   mv.remove(bm);mv.insert(0,bm)
 except AB:pass
 return best
def post(p,body):
 q=u.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except Exception as x:sys.exit(f"{p}: {x}")
def parse(t):
 s=t.split();a=b=k=0
 for i,ch in enumerate(s[0]):
  if ch=='b':a|=1<<i
  elif ch=='B':a|=1<<i;k|=1<<i
  elif ch=='w':b|=1<<i
  elif ch=='W':b|=1<<i;k|=1<<i
 return a,b,k,s[1]=='b'
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  a,b,k,blk=parse(g["position"])
  if not blk:a,b=b,a
  mv=ch(a,b,k,blk)
  g=post("/move",{"game":g["game"],"move":''.join(SQ[i] for i in mv[0])})
