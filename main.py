import json as j,os,urllib.request as u
T={};N=[0];B=[6000];E=Exception
def J(bm,bk,wm,wk,b,s,pa,ca,fr,out):
 r=s//8;f=s%8;e=(wm|wk) if b else (bm|bk);kg=((bk if b else wk)>>s)&1
 ds=((1,1),(1,-1),(-1,1),(-1,-1)) if kg else (((1,1),(1,-1)) if b else ((-1,1),(-1,-1)))
 z=False
 for dr,df in ds:
  mr=r+dr;mf=f+df;lr=r+2*dr;lf=f+2*df
  if 0<=lr<8 and 0<=lf<8:
   mi=mr*8+mf;li=lr*8+lf
   if (e>>mi)&1 and not ((bm|bk|wm|wk)>>li)&1:
    z=True;nb=[bm,bk,wm,wk]
    if b:nb[2]&=~(1<<mi);nb[3]&=~(1<<mi)
    else:nb[0]&=~(1<<mi);nb[1]&=~(1<<mi)
    cr=(not kg) and lr==(7 if b else 0)
    nb[(1 if b else 3) if kg else (0 if b else 2)]&=~(1<<s)
    if cr:
     nb[1 if b else 3]|=1<<li
     out.append((fr,li,ca|(1<<mi),True,pa+(li,)))
    else:
     nb[(1 if b else 3) if kg else (0 if b else 2)]|=1<<li
     J(nb[0],nb[1],nb[2],nb[3],b,li,pa+(li,),ca|(1<<mi),fr,out)
 if (not z) and ca:out.append((fr,s,ca,False,pa))
def G(bm,bk,wm,wk,b,P=0):
 out=[];own=(bm|bk) if b else (wm|wk);x=own
 while x:
  p=x&-x;s=p.bit_length()-1;x^=p;J(bm,bk,wm,wk,b,s,(s,),0,s,out)
 if out:return [(f,t,c,cr,pa if P else 0) for f,t,c,cr,pa in out]
 oc=bm|bk|wm|wk;x=own
 while x:
  p=x&-x;s=p.bit_length()-1;x^=p;r=s//8;f=s%8;kg=((bk if b else wk)>>s)&1
  ds=((1,1),(1,-1),(-1,1),(-1,-1)) if kg else (((1,1),(1,-1)) if b else ((-1,1),(-1,-1)))
  for dr,df in ds:
   nr=r+dr;nf=f+df
   if 0<=nr<8 and 0<=nf<8 and not (oc>>(nr*8+nf))&1:
    t=nr*8+nf;cr=(not kg) and nr==(7 if b else 0)
    out.append((s,t,0,cr,(s,t) if P else 0))
 return out
def Y(bm,bk,wm,wk,b,m):
 f,t,c,cr,_=m;kg=((bk if b else wk)>>f)&1
 if b:
  bm&=~(1<<f);bk&=~(1<<f);wm&=~c;wk&=~c
  if cr or kg:bk|=1<<t
  else:bm|=1<<t
 else:
  wm&=~(1<<f);wk&=~(1<<f);bm&=~c;bk&=~c
  if cr or kg:wk|=1<<t
  else:wm|=1<<t
 return bm,bk,wm,wk
def V(bm,bk,wm,wk,b):
 s=0
 for q in range(4):
  x=(bm,bk,wm,wk)[q];v=180 if q&1 else 100;g=1 if q<2 else -1
  while x:
   p=x&-x;i=p.bit_length()-1;x^=p;r=i//8;f=i%8
   a=5*(r if q<1 else 7-r if q==2 else 0)
   s+=g*(v+a+(f in (2,3,4,5))*4)
 return s if b else -s
def q(bm,bk,wm,wk,b,a,c,p):
 N[0]+=1
 if N[0]>B[0]:raise E
 s=V(bm,bk,wm,wk,b)
 if s>=c:return c
 if s>a:a=s
 if p>32:return a
 ms=[m for m in G(bm,bk,wm,wk,b) if m[2]]
 if not ms:return a
 for m in ms:
  nb=Y(bm,bk,wm,wk,b,m);v=-q(nb[0],nb[1],nb[2],nb[3],not b,-c,-a,p+1)
  if v>a:a=v
  if a>=c:return a
 return a
def s(bm,bk,wm,wk,b,d,a,c,p):
 N[0]+=1
 if N[0]>B[0]:raise E
 k=(bm,bk,wm,wk,b);e=T.get(k);a0=a;c0=c
 if e and e[0]>=d:
  _,F,v,_=e
  if F==0:return v
  if F==1 and v>a:a=v
  elif F==2 and v<c:c=v
  if a>=c:return v
 if d<=0:return q(bm,bk,wm,wk,b,a,c,p)
 ms=G(bm,bk,wm,wk,b)
 if not ms:return -100000+p
 if e:ms.sort(key=lambda m:m!=e[3])
 ms.sort(key=lambda m:(-m[2].bit_count(),-m[3]))
 bv=-10**9;w=ms[0]
 for m in ms:
  nb=Y(bm,bk,wm,wk,b,m);v=-s(nb[0],nb[1],nb[2],nb[3],not b,d-1,-c,-a,p+1)
  if v>bv:bv=v;w=m
  if v>a:a=v
  if a>=c:break
 F=0 if a0<bv<c0 else (1 if bv>=c0 else 2)
 T[k]=(d,F,bv,w)
 return bv
def H(bm,bk,wm,wk,b):
 pc=(bm|bk|wm|wk).bit_count();B[0]=min(2e4,6e3+max(0,20-pc)*8e2)
 ms=G(bm,bk,wm,wk,b,1)
 if len(ms)==1:return ms[0]
 ms.sort(key=lambda m:-m[2].bit_count());best=ms[0]
 for d in range(2,13):
  N[0]=0
  try:
   v=-10**9;cur=best;a=-10**9
   for m in ms:
    nb=Y(bm,bk,wm,wk,b,m);x=-s(nb[0],nb[1],nb[2],nb[3],not b,d-1,-10**9,-a,1)
    if x>v:v=x;cur=m
    if v>a:a=v
   best=cur;ms.remove(best);ms.insert(0,best)
  except Exception:break
 return best
E2=os.getenv("MAKEFUN_ENV_URL") or os._exit(1)
def D(p,o):
 r=u.Request(E2+p,data=j.dumps(o).encode(),headers={"content-type":"application/json"})
 with u.urlopen(r) as x:return j.load(x)
def Q(i):return "abcdefgh"[i%8]+str(i//8+1)
def P(po):
 t=po.split();s=t[0];bm=bk=wm=wk=0
 for k,ch in enumerate(s):
  r=k//4;f=(k%4)*2+r%2;x=[bm,bk,wm,wk];i="bBwW".find(ch);x[i]|=1<<(r*8+f) if i>=0 else 0;bm,bk,wm,wk=x
 return bm,bk,wm,wk,t[1]=="b"
while 1:
 g=D("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  bm,bk,wm,wk,bl=P(g["position"]);m=H(bm,bk,wm,wk,bl)
  g=D("/move",{"game":g["game"],"move":"".join(Q(x) for x in m[4])})
