import json,numpy as np,soundfile as sf,subprocess
src=open("audio.py").read().split("def ev(o)")[0];exec(src)
J=json.load(open("voz3.json"));Q={q["k"]:q for q in J["s"]};D=J["dur"];N=int(D*SR);fx=np.zeros(N+SR*8);T=lambda k,f=0:Q[k]["t"]+f*Q[k]["d"];nn=lambda d:(int(d*SR),np.arange(int(d*SR))/SR)
def add(t,x,g):a=max(0,int(t*SR));fx[a:a+len(x)]+=x*g
def golpe():n,t=nn(1.8);return np.sin(2*np.pi*(40*t-5*np.exp(-t*9)))*np.exp(-t*2.4)*1.2+lpf(rng.normal(size=n),450)*np.exp(-t*11)
def metal(d,f0):
    n,t=nn(d);f=f0*(1+.35*np.sin(2*np.pi*.7*t)+.1*np.sin(2*np.pi*3.3*t));x=np.tanh(5*np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*9*t));y=lpf(x,1100)*env(n,.12,.3)*.4
    for q in(311,523,787,1240):y+=.03*np.sin(2*np.pi*q*t+2*np.sin(2*np.pi*4*t))*env(n,.2,.5)
    return y
def motor(d,a,b,g=1):n,t=nn(d);f=np.linspace(a,b,n);p=2*np.pi*np.cumsum(f)/SR;return (.45*np.sin(p)+.25*np.sin(2.01*p)+.12*np.sin(4*p)+lpf(rng.normal(size=n),500)*.9)*env(n,.1,.12)*.4*g
def viento(d):n,t=nn(d);u=t/d;return lpf(rng.normal(size=n),1800)*(.2+u**1.6)*env(n,.1,.08)*.8
def riser(d):n,t=nn(d);u=t/d;return sum(np.sin(2*np.pi*np.cumsum(f*(1+.9*u**2))/SR) for f in(110,116.5,164,174))*u**2*.12*env(n,.05,.02)

W=lambda k,i:Q[k]["w"][i][1]
def cruj(d,f0=70):n,t=nn(d);f=f0*(1+.5*np.sin(2*np.pi*.9*t)+.15*np.sin(2*np.pi*3.1*t));return lpf(np.tanh(6*np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*11*t)),1200)*env(n,.1,.2)*.35
def ding(f=880):n,t=nn(1.1);return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2.01*f*t))*np.exp(-t*5)*.22
def apag():n,t=nn(1.3);f=190*np.exp(-t*2.2)+28;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2)*.9
def lat():g=golpe();x=g[:int(.22*SR)]*np.linspace(1,0,int(.22*SR));return np.concatenate([x,np.zeros(int(.07*SR)),x*.6])
def paso():n,t=nn(.2);return lpf(rng.normal(size=n),1500)*np.exp(-t*38)*1.3+np.sin(2*np.pi*95*t)*np.exp(-t*40)*.4
def puerta(d):n,t=nn(d);return lpf(rng.normal(size=n),900)*env(n,.1,.1)*.35+.06*np.sin(2*np.pi*210*t)*env(n,.1,.1)
def M(t0,t1,a,b,g):add(t0,motor(t1-t0,a,b),g)

BITE=T("a5",1)+.62;DROP=T("a5",1)+.18;CORTE=T("f3",1)+.35;LOCK=W("e4",11)+.05;PARA=W("e5",2)+.05;SLAM=W("e5",9)+.1;HIT=W("g4",5)-.05
def chirr(d):  # chirrido de acero contra acero
    n,t=nn(d);f=900*(1-.45*t/d)*(1+.03*np.sin(2*np.pi*23*t));x=np.sin(2*np.pi*np.cumsum(f)/SR)*.3+np.sin(2*np.pi*np.cumsum(f*1.51)/SR)*.2+lpf(rng.normal(size=n),5000)*.55;return x*np.exp(-t*2.2/d)*env(n,.01,.1)*.6
def bronca(d):n,t=nn(d);return (np.sin(2*np.pi*84*t)*.4+np.sin(2*np.pi*87.5*t)*.4+np.sin(2*np.pi*168*t)*.25+np.sin(2*np.pi*253*t)*.12+lpf(rng.normal(size=n),700)*.5)*(.8+.2*np.sin(2*np.pi*14*t))*env(n,.4,.05)*.5
def alarma():n,t=nn(1.1);return np.sign(np.sin(2*np.pi*620*t))*.05*(np.sin(2*np.pi*9*t)>0)*env(n,.01,.1)+np.sin(2*np.pi*620*t)*.1*env(n,.01,.1)
def murmullo(d):
    n,t=nn(d);y=np.zeros(n)
    for f in(260,420,610,880):y+=(lpf(rng.normal(size=n),f*1.15)-lpf(rng.normal(size=n),f*.85))*(.6+.4*np.sin(2*np.pi*(1.7+f/400)*t+f))
    return y*env(n,.3,.4)*.22
def grito():n,t=nn(.9);return (lpf(rng.normal(size=n),1700)-lpf(rng.normal(size=n),500))*np.sin(np.pi*np.minimum(1,t/.9))**1.5*.55
def corte(t,g=1.6):add(t,snap(),g);add(t,golpe(),.7*g);add(t+.05,cruj(.7,110),.45*g)
def muerde(t,g=1):add(t,clunk(),1.9*g);add(t,golpe(),1.6*g);add(t,chirr(.9),1.1*g);add(t+.05,metal(1,70),.6*g)
# 1 apertura
[add(i*.1,tick(),.9) for i in range(4)]
for i,x in enumerate((.42,.5,.62,.78,.9)):add(x,snap(),1.1+.1*i)
add(.42,golpe(),1.5);add(.95,cruj(1.2,90),.9)
[add(T("a2")+i*1.0,lat(),.7) for i in range(int(DROP-T("a2")))]
add(T("a3")-.15,whoosh(.6),1);add(T("a4")-.15,whoosh(.6),1)
add(DROP,whoosh(.6),2);add(DROP,viento(.5),1.3);muerde(BITE,1.25);add(BITE+.4,cruj(1.3,60),1)
add(T("b1")-.1,ding(660),.9);add(T("b1")-.1,golpe(),.6)
add(T("b2"),cruj(1.6,48),.8);add(T("b2",.5),clunk(),.7);add(T("b3"),cruj(1.3,75),.7);add(T("b4"),cruj(1.6,42),.9)
add(T("c1"),whoosh(1.2),.8);add(T("c1")+1.6,golpe(),1);add(T("c1")+1.65,metal(1.4,44),.8)
M(T("c2"),T("c2",.5),84,95,.5);add(T("c2"),cruj(2.6,60),.7);add(T("c2",.5),golpe(),1.2);add(T("c2",.5)+.3,metal(1.6,50),.6)
add(T("c3")+.3,cruj(1.5,46),1.1);add(T("c3")+.35,golpe(),.9)
# 2 mordazas
add(T("d1",.42),clunk(),1);add(T("d1",.42),cruj(1.6,55),.7);M(T("d2")-.1,T("d3"),52,54,.6);M(T("d2")-.1,T("d3"),180,182,.12)
B=W("d3",4)+.1;add(T("d3")-.1,riser(B-T("d3")+.1),1.4);M(T("d3")-.1,B,60,170,1);muerde(B,1.2)
add(T("d4"),cruj(2.0,50),.9);add(T("d4",.62),clunk(),.9);add(T("d4",.62)+.1,cruj(1.4,64),.8)
add(T("d5")-.1,apag(),.9)
# 3 limitador
add(T("e1")-.05,golpe(),.5);u=T("e2")-.1
while u<LOCK:
    k=max(0,(u-T("e4",.42))/(LOCK-T("e4",.42)));add(u,tick(),1.0+.6*k);u+=.34*(1-.82*k)
M(T("e2")-.1,T("e4",.42),70,72,.4);M(T("e4",.42),LOCK,72,260,.9);add(T("e4",.42),riser(LOCK-T("e4",.42)),1.2)
add(LOCK,clunk(),2);add(LOCK,snap(),.6);add(LOCK,golpe(),1);add(PARA-.02,cruj(.7,120),.8);muerde(SLAM,1.25)
add(T("e6",.8)-.1,whoosh(.8),1.3)
# 4 Otis
add(T("f1")-.2,murmullo(CORTE-T("f1")+.1),1);[add(T("f2")+i*.42,tick(),1) for i in range(12)];add(T("f2"),cruj(4.5,38),.5)
add(T("f3"),riser(CORTE-T("f3")),1.3);add(CORTE-.32,whoosh(.4),2);add(CORTE,clunk(),1.6);add(CORTE,snap(),1);add(CORTE,golpe(),1.2);add(CORTE+.08,grito(),1.8)
q=T("f4")-.2;add(q,clunk(),2);add(q,golpe(),1.2);add(q+.1,cruj(1,55),.7);add(T("f5",.9),murmullo(1.6),1.5)
# 5 avion
add(T("g2")-.1,bronca(T("g3")-T("g2")+.3),1.1);add(T("g3"),bronca(HIT-T("g3")),.35);add(T("g3",.52),bronca(HIT-T("g3",.52)),1.0);add(T("g4")-.1,riser(HIT-T("g4")+.1),1.8)
add(HIT,golpe(),2.6);add(HIT,clunk(),2);n,t=nn(2.2);add(HIT,lpf(rng.normal(size=n),600)*np.exp(-t*2)*1.6,1)
[corte(HIT+.18+x,.9) for x in(.42,.55,.7,.82)]
g=T("g4",.72)+.75;add(g,snap(),1.6);add(g,whoosh(.9),1.4)
add(T("g5",.42),chirr(.8),.3);M(T("g5",.42),T("g6",1),70,190,.7);add(T("g6"),viento(T("g6",1)-T("g6")+.2),1.7);add(T("g6",1)+.18,golpe(),2.2);add(T("g6",1)+.18,clunk(),1.6);add(T("g7"),cruj(1.6,40),.5)
# 6 entre plantas
add(T("h1",.72),clunk(),1.1);[add(T("h1",.72)+x,zumb(.35),1.4) for x in(0,.25,.5)]
add(T("h2")+.3,puerta(1.2),1.3);add(T("h3"),cruj(1.6,45),.7);a=T("h4",1)+.1;[(add(a+i*.9,tick(),2.4),add(a+i*.9,golpe(),.7)) for i in range(3)];add(a+2.7,ding(660),1)
add(T("h5",.26),whoosh(1.4),1.2);add(T("h5",.72),golpe(),1.3);add(T("h5",.72),metal(1.3,42),1);x=W("h6",4)+.08;add(x,clunk(),.6);add(x+.05,alarma(),1.5);add(x+1.3,alarma(),.7)
# 7 el otro ascensor
[add(T("i1")-.1+i*.5,tick(),1.5) for i in range(3)];add(T("i1",.48),puerta(.6),1);add(T("i1",.48),ding(880),.8);[add(T("i2")+i*.7,lat(),.5) for i in range(6)]
[add(T("i3")-.05+i*.436,paso(),.8) for i in range(4)];add(T("i3")+.5,puerta(.8),1);c=T("i4")-.05;add(c,puerta(.95),1.1);add(c+.9,clunk(),1);M(T("i4",.42),W("i5",0),52,58,.8)
add(T("i4",.72),cruj(1.6,95),1)
for i in(0,2,3,4):
    r=W("i5",i)+.08;corte(r,1.5);[add(r-.4+j*.1,tick(),.7) for j in range(4)]
add(T("i6"),cruj(1.8,130),.8)
[add(T("q")-.1+i*.95,lat(),.75) for i in range(6)];add(T("A")-.12,whoosh(.5),1);add(T("B")-.12,whoosh(.5),1)
add(T("z")+.5,cruj(1.8,45),1);add(T("z")+.6,golpe(),1);add(D-.5,golpe(),1.4)
t=np.arange(N)/SR
def pad(fs):return sum(a*np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*.11*t+f)) for f,a in fs)
osc=pad(((41.2,.5),(61.7,.3),(82.8,.22),(87.3,.18),(123.6,.1)))+lpf(rng.normal(size=N),200)*.5
cal=pad(((55,.4),(110,.25),(164.8,.18),(220,.12),(261.6,.09),(329.6,.06)))
nie=pad(((36.7,.5),(73.4,.3),(110,.2),(116.5,.18),(174.6,.1)))
I=lambda p,v:np.interp(t,p,v)
f1=T("f1")-.3;g1=T("g1")-.3;h1=T("h1")-.2;h6=T("h6");i4=T("i4",.6)
dr=osc*I([0,DROP,BITE,T("b1"),T("c3"),T("d1"),B,T("e1"),LOCK,SLAM,f1,f1+.8,h1,h1+1,T("h4"),T("h5",1),h6,h6+1,i4-.5,i4+.5,T("q"),T("B"),D-.4,D],[1.2,1.8,.2,.8,1.4,.8,1.3,.7,1.5,1.2,.7,0,0,.8,1.2,1.5,.6,0,0,1.0,1.3,1.8,1.6,0])
dr+=cal*I([0,f1,f1+1,CORTE-.1,CORTE,T("f5"),g1,g1+.6,h6,h6+1.2,i4-.5,i4+.4,D],[0,0,1.2,1.5,.2,1.1,.9,0,0,1.0,.9,0,0])
dr+=nie*I([0,g1,g1+1,HIT-.05,HIT,T("g5"),T("g6",1),T("g7"),h1,h1+1,D],[0,0,1.1,1.8,.3,1.1,1.8,.7,.5,0,0])
def pulso(a,b,p0,p1,g0,g1):
    u=a
    while u<b-.1:
        k=(u-a)/(b-a);n,tt=nn(.35);i=int(u*SR);dr[i:i+n]+=np.sin(2*np.pi*(55*tt-3*np.exp(-tt*25)))*np.exp(-tt*11)*(g0+(g1-g0)*k);u+=p0+(p1-p0)*k
pulso(T("d1"),B,.8,.5,.6,1.2);pulso(T("e2"),LOCK,.75,.36,.6,1.5);pulso(T("g2"),HIT,.7,.32,.7,1.7);pulso(T("h2"),T("h5",.7),.8,.5,.6,1.2);pulso(T("i5"),T("q"),.45,.4,1,1.4)
sf.write("fx.wav",(fx[:N]*.5).astype(np.float32),SR);sf.write("mu.wav",(dr*.085).astype(np.float32),SR)
fc="[0]aresample=48000,highpass=f=65,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,apad,asplit[v][k];[1][2]amix=inputs=2:normalize=0[b];[b][k]sidechaincompress=threshold=0.035:ratio=4:attack=8:release=200[b2];[v][b2]amix=inputs=2:normalize=0,aresample=48000[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","voz3.wav","-i","mu.wav","-i","fx.wav","-filter_complex",fc,"-map","[o]","-ac","2","-t",str(D),"mix3.wav"],check=True)

import re
i=float(re.findall(r"I:\s+(-[\d.]+) LUFS",subprocess.run("ffmpeg -hide_banner -i mix3.wav -af ebur128 -f null - 2>&1 | tail -12",shell=True,capture_output=True,text=True).stdout)[-1])
subprocess.run(["ffmpeg","-v","error","-y","-i","mix3.wav","-af",f"volume={-14.2-i}dB,alimiter=limit=0.68:level=0:attack=3:release=80","-ar","48000","mix3b.wav"],check=True);print("I",i)
