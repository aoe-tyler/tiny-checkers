import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
ST=[[] for _ in range(32)];JP=[[] for _ in range(32)];NM=[]
for i in range(32):
 r,k=divmod(i,4);f=2*k+(r&1);NM.append("abcdefgh"[f]+str(r+1))
 for df,dr in((1,1),(-1,1),(1,-1),(-1,-1)):
  if 0<=f+df<8 and 0<=r+dr<8:
   ST[i].append((dr,(r+dr)*4+(f+df)//2))
   if 0<=f+2*df<8 and 0<=r+2*dr<8:JP[i].append((dr,(r+dr)*4+(f+df)//2,(r+2*dr)*4+(f+2*df)//2))
def caps(b,s):
 o=[]
 def dfs(bd,i,pt):
  p=bd[i];ex=0
  for dr,m,l in JP[i]:
   v=bd[m]
   if(abs(p)==1 and(dr>0)!=(s>0))or not v or(v>0)==(s>0)or bd[l]:continue
   nb=bd[:];nb[i]=0;nb[m]=0;cr=abs(p)==1 and(l>=28 if s>0 else l<4);nb[l]=2*s if cr else p;ex=1
   if cr:o.append((pt+(l,),nb))
   else:dfs(nb,l,pt+(l,))
  if not ex and len(pt)>1:o.append((pt,bd))
 for i in range(32):
  if b[i] and(b[i]>0)==(s>0):dfs(b,i,(i,))
 return o
def gen(b,s):
 c=caps(b,s)
 if c:return c
 o=[]
 for i in range(32):
  p=b[i]
  if not p or(p>0)!=(s>0):continue
  for dr,j in ST[i]:
   if(abs(p)==1 and(dr>0)!=(s>0))or b[j]:continue
   nb=b[:];nb[i]=0;nb[j]=2*s if abs(p)==1 and(j>=28 if s>0 else j<4)else p;o.append(((i,j),nb))
 return o
def ev(b):
 t=0
 for i,p in enumerate(b):
  if not p:continue
  r,k=divmod(i,4);f=2*k+(r&1)
  if abs(p)==2:v=290+int((3-abs(f-3.5)-abs(r-3.5))*3)
  else:
   v=100+7*(r if p>0 else 7-r)
   if 2<=f<=5 and 2<=r<=5:v+=5
   if r==(0 if p>0 else 7):v+=4
  t+=v if p>0 else-v
 return t
TT={};N=[0];BUD=20000
class TO(Exception):pass
def qs(b,s,a,be,nc):
 N[0]+=1
 if N[0]>BUD:raise TO
 if nc>=40:return 0
 c=caps(b,s)
 if not c:return s*ev(b)
 c.sort(key=lambda m:(sum(1 for i in range(32)if abs(b[i])==2 and(b[i]>0)!=(s>0)and not m[1][i]),len(m[0])),reverse=True)
 v=-999999
 for _,nb in c:
  x=-qs(nb,-s,-be,-a,0)
  if x>v:v=x
  if x>a:a=x
  if a>=be:break
 return v
def ab(b,s,d,a,be,nc,ply):
 if nc>=40:return 0
 if d==0:return qs(b,s,a,be,nc)
 N[0]+=1
 if N[0]>BUD:raise TO
 k=(tuple(b),s,d);e=TT.get(k);mv=gen(b,s)
 if not mv:return-100000+ply
 if e:mv.sort(key=lambda m:m[0]!=e[1])
 v=-999999;bm=mv[0][0]
 for pt,nb in mv:
  x=-ab(nb,-s,d-1,-be,-a,0 if abs(pt[1]//4-pt[0]//4)==2 else nc+1,ply+1)
  if x>v:v=x;bm=pt
  if x>a:a=x
  if a>=be:break
 TT[k]=(v,bm);return v
def choose(b,s,nc):
 mv=gen(b,s)
 if len(mv)==1:return mv[0][0]
 best=mv[0][0]
 for d in range(1,30):
  N[0]=0;a=-999999;v=-999999;cur=best
  try:
   mv.sort(key=lambda m:m[0]!=best)
   for pt,nb in mv:
    x=-ab(nb,-s,d-1,-999999,-a if a>-999999 else 999999,0 if abs(pt[1]//4-pt[0]//4)==2 else nc+1,1)
    if x>v:v=x;cur=pt
    if x>a:a=x
  except TO:break
  best=cur
  if v>99990:break
 return best
def post(p,d):
 q=urllib.request.Request(U+p,data=json.dumps(d).encode(),headers={"content-type":"application/json"})
 return json.loads(urllib.request.urlopen(q).read())
MP={".":0,"b":1,"B":2,"w":-1,"W":-2}
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 TT.clear()
 while g["status"]=="your_move":
  z=g["position"].split();b=[MP[c] for c in z[0]];s=1 if z[1]=="b" else-1
  mv="".join(NM[i] for i in choose(b,s,int(z[2])))
  if mv not in g["legal_moves"]:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
