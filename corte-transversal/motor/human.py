import numpy as np,json,gzip,base64,sys,collections
D="../mh/mpfb2/src/mpfb/data/"
V=[];F=[];FT=[];UV=[];G=collections.defaultdict(set);FG=[];g=None
for l in open(D+"3dobjs/base.obj"):
    p=l.split()
    if not p:continue
    if p[0]=="v":V.append([float(x) for x in p[1:4]])
    elif p[0]=="vt":UV.append([float(x) for x in p[1:3]])
    elif p[0]=="g":g=p[1]
    elif p[0]=="f":
        q=[x.split("/") for x in p[1:]];a=[int(x[0])-1 for x in q];F.append(a);FT.append([int(x[1])-1 for x in q]);FG.append(g);G[g].update(a)
V=np.array(V);UV=np.array(UV);N=len(V)
def tg(n):
    d=np.zeros((N,3))
    for l in gzip.open(D+"targets/"+n+".target.gz","rt"):
        p=l.split()
        if len(p)==4 and p[0][0]!="#":d[int(p[0])]=[float(x) for x in p[1:]]
    return d
cfg=json.load(open(sys.argv[1]))
for n,w in cfg["targets"].items():V=V+w*tg(n)
MO={k:sum(w*tg("expression/units/caucasian/"+n) for n,w in v.items()) for k,v in dict(open={"mouth-open":1},blink={"eye-left-closure":1,"eye-right-closure":1},wide={"eye-left-opened-up":1,"eye-right-opened-up":1},browup={"eyebrows-left-up":.6,"eyebrows-right-up":.6,"eyebrows-left-inner-up":1,"eyebrows-right-inner-up":1},browdn={"eyebrows-left-down":1,"eyebrows-right-down":1},sad={"mouth-depression":1},back={"mouth-retraction":1},part={"mouth-parling":1}).items()}
s=.1;V=V*s;MO={k:m*s for k,m in MO.items()}
y0=V[:13380,1].min();V[:,1]-=y0
R=json.load(open(D+"rigs/standard/rig.default.json"));R=R.get("bones",R);WT=json.load(open(D+"rigs/standard/weights.default.json"))["weights"]
def jt(e):
    if e["strategy"]=="CUBE":return V[list(G[e["cube_name"]])].mean(0)
    if e["strategy"]=="VERTEX":return V[e["vertex_index"]]
    return V[e["vertex_indices"]].mean(0)
order=[];
def vis(b):
    if b in order:return
    if R[b]["parent"]:vis(R[b]["parent"])
    order.append(b)
for b in R:vis(b)
BI={b:i for i,b in enumerate(order)};W=np.zeros((N,len(order)))
for b,l in WT.items():
    for i,w in l:W[i,BI[b]]=w
dom=np.array(order)[W.argmax(1)]
F4=[(f,t,g) for f,t,g in zip(F,FT,FG)]
nb=collections.defaultdict(set)
for f,_,g in F4:
    if g=="body":
        for i in range(len(f)):nb[f[i]].add(f[i-1]);nb[f[i-1]].add(f[i])
def nrm(P,fs):
    n=np.zeros_like(P)
    for f in fs:
        a=P[f];c=np.cross(a[2]-a[0],a[-1]-a[1] if len(f)==4 else a[1]-a[0]);
        if len(f)==4:c=np.cross(a[2]-a[0],a[3]-a[1])
        else:c=np.cross(a[1]-a[0],a[2]-a[0])
        n[f]+=c
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
BF=[f for f,_,g in F4 if g=="body"];NB=nrm(V,BF)
def pre(*p):return np.array([d.startswith(p) for d in dom])&(np.arange(N)<13380)
wr=pre("wrist","metacarpal","finger");neckY=V[dom=="neck02",1]
up=pre("spine","clavicle","shoulder","upperarm","lowerarm","breast","neck01","neck02","pelvis","root")|(pre("upperleg01")&(V[:,1]>jt(R["upperleg01.L"]["head"])[1]-.045))
leg=pre("upperleg","lowerleg","pelvis","root","spine05");foot=pre("foot","toe")|(pre("lowerleg02")&(V[:,1]<.1))
def smooth(P,mask,k,l=.6):
    I=np.flatnonzero(mask);nn=[list(nb[i]) for i in I]
    for _ in range(k):
        Q=P.copy()
        for i,n in zip(I,nn):Q[i]=P[i]*(1-l)+l*P[n].mean(0)
        P=Q
    return P
OUT=dict(bones=[dict(n=b,p=BI[R[b]["parent"]] if R[b]["parent"] else -1,h=[round(float(x),5) for x in jt(R[b]["head"])]) for b in order],meshes={})
top=np.argsort(-W,1)[:,:4];tw=np.take_along_axis(W,top,1);tw/=np.maximum(tw.sum(1,keepdims=True),1e-9)
b64=lambda a,t:base64.b64encode(np.asarray(a,t).tobytes()).decode()
def emit(name,P,n,faces,ft=None,col=None,morph=None,src=None,sk=None):
    key={};vi=[];ti=[];idx=[]
    for k,f in enumerate(faces):
        r=[]
        for j,i in enumerate(f):
            t=ft[k][j] if ft else -1
            if (i,t) not in key:key[(i,t)]=len(vi);vi.append(i);ti.append(t)
            r.append(key[(i,t)])
        idx+=[r[0],r[1],r[2]]
        if len(r)==4:idx+=[r[0],r[2],r[3]]
    vi=np.array(vi);q=src[vi] if src is not None else vi
    m=dict(p=b64(P[vi],"f4"),n=b64(n[vi],"f4"),i=b64(idx,"u4"),si=b64(top[q] if sk is None else sk[0][vi],"u2"),sw=b64(tw[q] if sk is None else sk[1][vi],"f4"))
    if ft:m["uv"]=b64(UV[ti],"f4")
    if col is not None:m["c"]=b64(col[vi],"f4")
    if morph:m["m"]={k:[b64(d[vi],"f4"),b64(e[vi],"f4")] for k,(d,e) in morph.items()}
    OUT["meshes"][name]=m
# ropa
TI=[f for f,_,g in F4 if g=="helper-tights"];TV=np.zeros(N,bool);TV[[i for f in TI for i in f]]=True
for f in TI:
    for i in range(len(f)):nb[f[i]].add(f[i-1]);nb[f[i-1]].add(f[i])
def ropa(name,mask,k,off,hem=None):
    P=smooth(V.copy(),mask,k)
    if name=="sweater":P=smooth(P,mask&(np.abs(V[:,0])<.155)&(V[:,1]>hipY)&(V[:,1]<jt(R["neck01"]["head"])[1]-.045),8)
    fs=[f for f in (BF if name=="shoes" else TI) if mask[f].all()];n=nrm(P,fs);n=smooth(n,mask,25 if name=="sweater" else 4);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
    o=off(P) if callable(off) else np.full(N,off);P=P+n*o[:,None]
    ed=collections.Counter()
    for f in fs:
        for i in range(len(f)):ed[tuple(sorted((f[i-1],f[i])))]+=1
    bd=[e for e,c in ed.items() if c==1]
    if hem is not None:
        for e in bd:
            for i in e:
                if P[i,1]<hem+.09 and abs(P[i,0])<.25:P[i,1]=hem
    if name=="sweater":P=smooth(P,mask&(P[:,1]>hem+.02)&~np.isin(dom,["neck01","neck02"])&~tpre("lowerarm02"),2)
    bn_=collections.defaultdict(set)
    for a,b in bd:bn_[a].add(b);bn_[b].add(a)
    for _ in range(12):
        q=P.copy()
        for i,m in bn_.items():
            if name!="sweater" or P[i,1]>hem+.02 or abs(P[i,0])>.25:q[i]=P[i]*.5+.5*P[list(m)].mean(0)
        P=q
    if name=="sweater":
        # delantero: tela que cuelga del pecho, sin marcar el cuerpo
        ntop=jt(R["neck01"]["head"])[1];nf=nrm(P,fs);fr=np.flatnonzero(mask&(np.abs(P[:,0])<.19)&(nf[:,2]>.05)&(P[:,1]<ntop-.02)&(P[:,2]>-.02))
        xs=np.linspace(-.2,.2,41);ys=np.arange(P[fr,1].min()-.01,P[fr,1].max()+.02,.01);Z=np.zeros((len(ys),41))
        for a,y in enumerate(ys):
            for b,x in enumerate(xs):
                w_=np.exp(-((P[fr,0]-x)**2/(2*.030**2)+(P[fr,1]-y)**2/(2*.022**2)))+1e-9;Z[a,b]=(w_*P[fr,2]).sum()/w_.sum()
        for a in range(len(ys)-2,-1,-1):Z[a]=np.maximum(Z[a],Z[a+1]-.0016)
        import scipy.ndimage as nd;Z=nd.gaussian_filter(Z,(3,3),mode="nearest")
        zi=nd.map_coordinates(Z,[(P[fr,1]-ys[0])/.01,(P[fr,0]+.2)/.01],order=1,mode="nearest")
        k=np.clip((nf[fr,2]-.05)/.45,0,1)*np.clip((ntop-.02-P[fr,1])/.05,0,1)*np.clip((.19-np.abs(P[fr,0]))/.05,0,1);P[fr,2]=P[fr,2]*(1-k)+zi*k
    # dobladillo hacia dentro
    ftm={tuple(f):t for f,t,g in F4 if g in("body","helper-tights")}
    P2=np.vstack([P,P-n*(o[:,None]+.004)]);src=np.concatenate([np.arange(N),np.arange(N)]);ff=list(fs);uvh={}
    eset=set(bd)
    for f in fs:
        for i in range(len(f)):
            a,b=f[i-1],f[i]
            if tuple(sorted((a,b))) in eset:ff.append([b,a,a+N,b+N]);k_=ftm[tuple(f)];uvh[(b,a,a+N,b+N)]=[k_[i],k_[i-1],k_[(i+1)%len(f)],k_[(i+2)%len(f)]]
    n2=np.vstack([nrm(P,fs)]*2)
    ft=[ftm.get(tuple(f)) or uvh[tuple(f)] for f in ff]
    emit(name,P2,n2,ff,ft,src=src);return P,n
hipY=jt(R["upperleg01.L"]["head"])[1]
def offsw(P):
    o=np.full(N,.019);nk=np.isin(dom,["neck01","neck02"]);o[nk]=.017;lo=np.clip((hipY+.12-P[:,1])/.2,0,1);tor=np.array([d.startswith(("breast","spine","pelvis","root","upperleg")) for d in dom]);o=np.where(tor,.026,o)+lo*.006;I=np.flatnonzero(up|TV)
    for _ in range(12):
        q=o.copy()
        for i in I:q[i]=np.mean([o[j] for j in nb[i] if up[j] or TV[j]] or [o[i]])
        o=q
    o=np.where(nk,.016,o);return o
tpre=lambda *p:np.array([d.startswith(p) for d in dom])&TV
wx=jt(R["wrist.L"]["head"])[0]
tup=TV&(V[:,1]>hipY-.065)&~(tpre("wrist","finger","metacarpal"));tleg=TV&(V[:,1]<hipY-.0)&~tpre("wrist","finger","metacarpal","lowerarm","upperarm")&(np.abs(V[:,0])<.25)&(V[:,1]>.06)
tup&=~((V[:,1]<hipY+.0)&(np.abs(V[:,0])>.25)&~tpre("lowerarm"))
ropa("sweater",tup,5,offsw,hem=hipY-.06)
ropa("pants",tleg,4,.004);ropa("shoes",foot,60,.014)
ymx=V[TV,1].max()-.012;cov=(up&(V[:,1]<ymx)&~(pre("lowerarm02")&(np.abs(V[:,0])>wx-.05)))|leg|foot
sf=[(f,t) for f,t,g in F4 if g=="body" and not all(cov[i] and all(cov[j] for j in nb[i]) for i in f)]
# color piel
eyeL,eyeR=jt(R["eye.L"]["head"]),jt(R["eye.R"]["head"]);sc=cfg["skin"];col=np.tile(np.array(sc["base"],float),(N,1))
def mancha(c,r,k,a):
    d=np.linalg.norm((V-c)/np.array(r),axis=1);x=np.clip(1-d,0,1);x=(x*x*(3-2*x)*a)[:,None];col[:]=col*(1-x)+np.array(k)*x
lipv=np.array(sorted(set(np.flatnonzero(np.char.startswith(dom.astype(str),"oris"))&0x7fffffff)));lipv=lipv[lipv<13380]
hd=jt(R["head"]["head"]);mz=V[lipv][:,2].max();mc=np.array([0,V[lipv,1].mean(),mz-.012])
nose=V[:13380][np.argmax(np.where((V[:13380,1]>mc[1]+.012)&(np.abs(V[:13380,0])<.02),V[:13380,2],-9))]
for e in(eyeL,eyeR):
    sx=np.sign(e[0]);mancha(e+[0,.004,.012],[.03,.02,.04],sc["lid"],.55);mancha(e+[sx*.012,-.045,.02],[.034,.026,.05],sc["blush"],.5)
mancha(nose,[.018,.016,.025],sc["blush"],.55)
lipm=np.zeros(N)
# labios: por UV/region = vertices con mayor peso oris cerca de la boca
for i in range(13380):
    x,y,z=V[i]-mc
    if abs(x)<.03 and abs(y)<.02 and z>-.035 and False:pass
cz_=(eyeL+eyeR)/2;Hc=cfg["hair"]
for i in range(13380):
    p=V[i];zf=p[2]-cz_[2];h=p[1]-cz_[1]
    if p[1]<cz_[1]-.05:continue
    lim=Hc["front"]-.35*max(0,abs(p[0])-.03) if zf>-.035 else .03 if zf>-.07 else .022 if zf>-.105 else -.06
    a=np.clip((h-lim+.004)/.007,0,1);col[i]=col[i]*(1-a)+np.array([.022,.008,.004])*a
info=dict(eyeL=eyeL.tolist(),eyeR=eyeR.tolist(),mouth=mc.tolist(),nose=nose.tolist(),head=hd.tolist(),lipn=int(len(lipv)))
from PIL import Image
LI=np.asarray(Image.open(D+"textures/mpfb_lips.jpg").convert("L"),float)/255;hL=LI.shape[0]
print("labios",LI.mean(),LI[0,0])
if LI[0,0]>.5:LI=1-LI
for f,t in sf:
    for i,k in zip(f,t):
        u,v=UV[k];m=LI[min(hL-1,int((1-v)*hL)),min(LI.shape[1]-1,int(u*LI.shape[1]))]
        if m>.3:lipm[i]=m
col=col*(1-.75*lipm[:,None])+np.array(sc["lip"])*.75*lipm[:,None]
allf=[f for f,_ in sf];nb0=nrm(V,BF)
def mor(fs,mask=None):
    r={}
    for k,d in MO.items():
        r[k]=(d,nrm(V+d,fs)-nrm(V,fs))
    return r
Mb=mor(BF)
emit("skin",V,nb0,allf,[t for _,t in sf],col,Mb)
def helper(name,groups):
    fs=[(f,t) for f,t,g in F4 if g in groups]
    ff=[f for f,_ in fs];n=nrm(V,ff);emit(name,V,n,ff,[t for _,t in fs],None,{k:(d,d*0) for k,d in MO.items()})
helper("teeth",("helper-upper-teeth","helper-lower-teeth"));helper("tongue",("helper-tongue",))
lp_=[];lm={k:[] for k in MO};ls=[]
rg=np.random.default_rng(2)
for a,ec in(("l",eyeL),("r",eyeR)):
    for f,t,g in F4:
        if not g.startswith("helper-%s-eyelashes"%a):continue
        c=ec.copy();dd=np.linalg.norm(V[f]-c,axis=1);o=np.argsort(dd);
        m=V[f].mean(0);upq=m[1]>ec[1]
        best=min(range(4),key=lambda j:dd[j]+dd[(j+1)%4]);i0,i1,o1,o0=f[best],f[(best+1)%4],f[(best+2)%4],f[(best+3)%4]
        for s_ in range(7 if upq else 3):
            u=(s_+rg.uniform(.2,.8))/(7 if upq else 3);L=(.85 if upq else .4)*rg.uniform(.75,1.1);w=.05 if upq else .035
            def P_(X,uu,vv):return (X[i0]*(1-uu)+X[i1]*uu)*(1-vv)+(X[o0]*(1-uu)+X[o1]*uu)*vv
            for uu,vv in((u-w,0),(u+w,0),(u,L)):
                lp_.append(P_(V,uu,vv));ls.append(i0)
                for k in MO:lm[k].append(P_(MO[k],uu,vv))
lp_=np.array(lp_);nn_=np.tile([0,0,1.],(len(lp_),1));emit("lashes",lp_,nn_,[[i,i+1,i+2] for i in range(0,len(lp_),3)],None,None,{k:(np.array(d),np.zeros((len(lp_),3))) for k,d in lm.items()},src=np.array(ls))
for a in"lr":
    q=V[list(G["helper-%s-eye"%a])];info["er"+a]=float((q.max(0)-q.min(0))[0]/2);info["ec"+a]=q.mean(0).tolist() if 0 else ((q.max(0)+q.min(0))/2).tolist()
# pelo sobre craneo
rng=np.random.default_rng(5);hf=[f for f in BF if all(dom[i].startswith(("head","temporalis","oculi","levator","special","jaw")) for i in f)]
HV=np.array(sorted({i for f in hf for i in f}));HP=V[HV];HN=nb0[HV]
from math import cos,sin,pi
import scipy.spatial as sp;T=sp.cKDTree(HP)
FTV=np.array(sorted({i for f in BF for i in f if (up[i] or HP[:,1].min()<=V[i,1])}));PP=smooth(V.copy(),up,6);BT=sp.cKDTree(PP[FTV]);BNn=nrm(PP,BF)[FTV]
crown=HP[HP[:,1].argmax()];cen=(eyeL+eyeR)/2;c0=np.array([0,cen[1]+.012,cen[2]-.085])
info["crown"]=crown.tolist();H=cfg["hair"]
def raiz(p):
    d=p-c0;zf=p[2]-cen[2];h=p[1]-cen[1]
    if zf>-.035:return h>H["front"]-.35*max(0,abs(p[0])-.03)
    if zf>-.07:return h>.03
    if zf>-.105:return h>.022
    return h>-.06
fa=[];ar=[]
for f in hf:
    if raiz(V[f].mean(0)):fa.append(f);ar.append(np.linalg.norm(np.cross(V[f[2]]-V[f[0]],V[f[-1]]-V[f[1]])))
ar=np.array(ar)/sum(ar);SP=[];SW=[]
px=H.get("part",.022)
nS=H["n"];pick=rng.choice(len(fa),nS,p=ar)
for s_ in range(nS):
    f=fa[pick[s_]];w=rng.dirichlet([1]*len(f));p=(V[f]*w[:,None]).sum(0);n=(nb0[f]*w[:,None]).sum(0);n/=np.linalg.norm(n)
    clump=int(p[0]*90)*7+int(p[2]*90);cr=np.random.default_rng(abs(clump)+3);cj=cr.normal(size=3)
    side=1 if p[0]>px else -1;fr=p[2]>cen[2]-.075
    d=np.array([side*1.,.1,-.12 if fr else -.35])+.2*cj*[1,.3,1];L=H["len"]*(1+.08*rng.normal()+.05*cj[0]);yend=mc[1]+H["end"]+.008*rng.normal()+.006*cj[1]
    st=.012;pts=[p.copy()];q=p.copy();lift=H["lift"]*rng.uniform(.25,1)
    for k in range(40):
        g=np.array([0,-1.,0]);d=d*.72+g*(.34 if k>3 else .16);
        dd,j=T.query(q);nn=HN[j];h=(q-HP[j])@nn;tl=lift*min(1,k/4)
        d/=np.linalg.norm(d);d=d-nn*min(0,d@nn)*(1 if h<tl+.01 else 0);d/=max(np.linalg.norm(d),1e-6)
        q=q+d*st;dd,j=T.query(q);nn=HN[j];h=(q-HP[j])@nn
        if h<tl and dd<.05:q=q+nn*(tl-h)
        dd,j=BT.query(q);nn=BNn[j];h=(q-PP[FTV[j]])@nn
        if h<.02 and dd<.06:q=q+nn*(.02-h)
        # cara despejada
        if q[1]<cen[1]+.04 and q[2]>cen[2]-.045:q[2]=q[2]*.4+.6*(cen[2]-.045);q[0]=side*max(abs(q[0]),.072)
        if q[1]<cen[1]-.03:q[0]*=(1-.006*H.get("curl",1))
        pts.append(q.copy())
        if q[1]<yend or k*st>L:break
    pts=np.array(pts);[pts.__setitem__(slice(1,-1),pts[1:-1]*.5+.25*(pts[:-2]+pts[2:])) for _ in range(4)];t=np.linspace(0,len(pts)-1,9);pts=np.array([np.interp(t,range(len(pts)),pts[:,a]) for a in range(3)]).T
    SP.append(pts);SW.append((rng.uniform(.6,1.3),rng.uniform(.75,1.2)))
OUT["hair"]=dict(p=b64(np.array(SP),"f4"),w=b64(np.array(SW),"f4"),n=nS,k=9)
# cejas
BR=[]
for e in(eyeL,eyeR):
    sx=np.sign(e[0])
    for s_ in range(150):
        u=rng.uniform();x=e[0]+sx*(-.018+u*.042);y=e[1]+.0235+.0065*sin(min(1,u*1.35)*pi*.62)+rng.uniform(-1,1)*.0028*(1.15-u*.9)
        c=HP[(np.abs(HP[:,0]-x)<.012)&(np.abs(HP[:,1]-y)<.012)&(HP[:,2]>cen[2]-.03)]
        d=np.linalg.norm(c[:,:2]-[x,y],axis=1);w=1/(d+1e-4)**2;z=(c[:,2]*w).sum()/w.sum()+.0012
        i=int(HV[T.query([x,y,z])[1]]);l=.0075
        BR.append([x,y,z,sx*l*(.35+.65*u),l*(.75-1.0*u),-.0015-.35*l*u, i])
br=np.array(BR);OUT["brow"]=b64(br[:,:6],"f4");bi=br[:,6].astype(int)
OUT["browm"]={k:b64(MO[k][bi],"f4") for k in MO}
OUT["info"]=info;json.dump(OUT,open(sys.argv[2],"w"));print(info);print({k:len(m["i"])//16 for k,m in OUT["meshes"].items()})
