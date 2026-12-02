import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh";M=100000;KG=170;ND=[0];LM=[0];TT={}
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
MP=[0]*32;KP=[0]*32;AD=[0,0,2,4,7,11,16,0]
NM=[F[(i&3)*2+(i>>2&1)]+str(i//4+1) for i in range(32)];NI={n:i for i,n in enumerate(NM)}
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 for d in range(4):
  a=1 if d<2 else -1;b=1 if d&1 else -1;x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[i][d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[i][d]=x*4+(y>>1)
 v=AD[r]
 if 2<=r<=5 and 2<=f<=5:v+=3
 if f==0 or f==7:v-=1
 if r==0:v+=8 if f in(2,6) else 4 if f==4 else 0
 MP[i]=v;KP[i]=3*(min(f,7-f)+min(r,7-r))-6
KL=[0]*256;HI=[0]*2048;CR=(0xF0000000,15)
B=lambda m:(m&-m).bit_length()-1
class X(Exception):pass
def jp(st,cu,kg,tk,oc,th,sd,mv):
 a=0
 for d in range(4) if kg else range(2*sd,2+2*sd):
  ln=J[cu][d]
  if ln<0 or oc>>ln&1:continue
  md=S[cu][d]
  if not th>>md&1:continue
  a=1;t=tk|1<<md
  if not kg and CR[sd]>>ln&1:mv.append(st|ln<<5|t<<10|1<<42)
  else:jp(st,ln,kg,t,oc&~(1<<md),th&~(1<<md),sd,mv)
 if not a and tk:mv.append(st|cu<<5|tk<<10)
def gen(b,w,k,sd):
 us=(b,w)[sd];th=(w,b)[sd];oc=b|w;mv=[];m=us
 while m:
  i=B(m);m&=m-1;jp(i,i,k>>i&1,0,oc&~(1<<i),th,sd,mv)
 if mv:return mv
 m=us
 while m:
  i=B(m);m&=m-1;kg=k>>i&1
  for d in range(4) if kg else range(2*sd,2+2*sd):
   t=S[i][d]
   if t>=0 and not oc>>t&1:mv.append(i|t<<5|(1<<42 if not kg and CR[sd]>>t&1 else 0))
 return mv
def ev(b,w,k,sd):
 s=t=p=0;m=b
 while m:
  i=B(m);m&=m-1;p+=1
  if k>>i&1:s+=KG+KP[i];t+=KG
  else:s+=100+MP[i];t+=100
 m=w
 while m:
  i=B(m);m&=m-1;p+=1;j=31-i
  if k>>i&1:s-=KG+KP[j];t-=KG
  else:s-=100+MP[j];t-=100
 s+=t*(24-p)//96
 return s if sd==0 else -s
def ap(b,w,k,sd,m):
 f=m&31;t=m>>5&31;c=m>>10&0xFFFFFFFF
 if sd:b,w=b&~c,w^1<<f|1<<t
 else:b,w=b^1<<f|1<<t,w&~c
 n=k&~c
 if k>>f&1:n^=1<<f|1<<t
 elif m>>42&1:n|=1<<t
 return b,w,n
def sr(b,w,k,sd,q,g,d,a,be,pl):
 ND[0]+=1
 if LM[0] and ND[0]>=LM[0]:raise X
 if q>=40 or g>=400:return 0
 mv=gen(b,w,k,sd)
 if not mv:return -M+pl
 if pl>100 or d<=0 and not mv[0]>>10:return ev(b,w,k,sd)
 y=b|w<<32|k<<64|sd<<96|q<<97;e=TT.get(y);tm=-1
 if e:
  tm=e[3]
  if e[0]>=d and (e[2]==1 or e[2]==2 and e[1]>=be or e[2]==3 and e[1]<=a):return e[1]
 def ky(m):
  if m==tm:return 1<<30
  t=m>>10
  if t:return 1<<24|t.bit_count()*16+(t&k).bit_count()*8|(m>>42&1)
  if m>>42&1:return 1<<22
  if m==KL[pl*2] or m==KL[pl*2+1]:return 1<<20
  return HI[sd*1024+(m&1023)]
 mv.sort(key=ky,reverse=True)
 a0=a;bs=-M-1;bm=mv[0]
 for m in mv:
  nb,nw,nk=ap(b,w,k,sd,m)
  s=-sr(nb,nw,nk,1-sd,0 if m>>10 else q+1,g+1,d-1,-be,-a,pl+1)
  if s>bs:bs=s;bm=m
  if s>a:a=s
  if a>=be:
   if not m>>10 and not m>>42&1:
    if KL[pl*2]!=m:KL[pl*2+1]=KL[pl*2];KL[pl*2]=m
    HI[sd*1024+(m&1023)]+=d*d+1
   break
 TT[y]=(d,bs,3 if bs<=a0 else 2 if bs>=be else 1,bm)
 return bs
def root(b,w,k,sd,q,g):
 ND[0]=0;mv=gen(b,w,k,sd)
 if len(mv)==1:return mv[0]
 sc={m:0 for m in mv};best=mv[0]
 for d in range(1,33):
  LM[0]=0 if d==1 else 20000;bb=best;AB=-M-1
  try:
   for m in mv:
    nb,nw,nk=ap(b,w,k,sd,m)
    s=-sr(nb,nw,nk,1-sd,0 if m>>10 else q+1,g+1,d-1,-M-1,-AB,1)
    sc[m]=s
    if s>AB:AB=s;bb=m
  except X:break
  mv.sort(key=lambda m:-sc[m]);best=bb
  if AB>90000:break
 return best
def post(p,body):
 r=u.Request(E+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as x:return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();s=p[0];b=w=k=0
  for i,ch in enumerate(s):
   if ch in"bB":b|=1<<i
   if ch in"wW":w|=1<<i
   if ch in"BW":k|=1<<i
  mv=root(b,w,k,0 if p[1]=="b" else 1,int(p[2]),g["plies"])
  fr=mv&31;to=mv>>5&31;tk=mv>>10&0xFFFFFFFF;pk=None
  for lm in g["legal_moves"]:
   q=[NI[lm[i:i+2]] for i in range(0,len(lm),2)]
   if q[0]!=fr or q[-1]!=to:continue
   c=0
   for a,z in zip(q,q[1:]):
    if abs(a-z)>5:c|=1<<(a+z)//2+(a>>2&1)
   if c==tk:pk=lm;break
  g=post("/move",{"game":g["game"],"move":pk or g["legal_moves"][0]})
