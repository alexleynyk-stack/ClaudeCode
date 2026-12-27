import json,numpy as np,soundfile as sf,subprocess
src=open("audio.py").read().split("def ev(o)")[0];exec(src)
J=json.load(open("voz2.json"));Q={q["k"]:q for q in J["s"]};D=J["dur"];N=int(D*SR);fx=np.zeros(N+SR*8);T=lambda k,f=0:Q[k]["t"]+f*Q[k]["d"];nn=lambda d:(int(d*SR),np.arange(int(d*SR))/SR)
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
sn=T("h2",.55);sn2=W("s10",12)+.12;GO=T("s13",1)+.22;OFF=W("s14",3)+.05;R1=W("s14",10)+.12;R2=W("s15",1)+.1
# gancho
M(0,T("h2")-.1,52,54,.6);add(0,golpe(),.4);add(sn,snap(),1.1);add(sn,clunk(),1.5);add(sn,golpe(),.8);add(sn,metal(.8,170),.5)
add(T("h3")-.15,clunk(),1);[add(T("h3")-.15+x,zumb(.3)[:4800],1.6) for x in(.12,.34,.44)]
u=T("h4")-.1;add(u,whoosh(.7),1);add(u,golpe(),.9);M(u,T("h5")-.1,60,150,1);add(u,viento(T("h5")-u),.9)
add(T("h5",.72),golpe(),1.2);add(T("h5",.72),metal(1,58),.9);add(T("h6")-.1,metal(2.3,44),1.1);add(T("h6",.76),golpe(),.8);add(T("h6",.78),metal(.5,240),.3)
# portal
a=T("s1")-.25;add(a,zumb(2.6),.35);[add(a+.12+i*.436,paso(),.7) for i in range(4)];b=T("s1",.52);add(b+.1,ding(),.9);add(b+.25,puerta(.8),1.1)
add(W("s2",2)+.06,clunk(),.5);add(W("s2",2)+.08,tick(),1.6);c=T("s2",.52);add(c+.1,puerta(.95),1.1);add(c+1.02,clunk(),.9)
M(T("s3")-.2,T("s4")-.1,52,58,.6);[add(W("s3",i),ding(660),.5) for i in range(3)]
add(T("s4")-.05,golpe(),.8);M(T("s4"),T("s6"),58,86,.75);[add(T("s5")-.1+i*.13,tick(),1.7) for i in range(10)]
M(T("s6"),T("s7"),80,84,.35);add(T("s6",.25),cruj(2.0,42),1.3);[add(T("s6",.5)+i*.52,golpe(),.7) for i in range(3)]
M(T("s7")-.1,T("s8"),84,95,.6);add(T("s7"),cruj(2.6,60),.8);add(T("s7",.56)-.1,whoosh(1),1.2);add(T("s7",.56)+.3,metal(1.3,50),.6)
add(T("s8")-.1,golpe(),.6);add(T("s8",.38),metal(1.9,75),.45);M(T("s8",.38),T("s9"),46,48,.5)
add(T("s9",.5)+.4,cruj(1.2,48),1);add(T("s9",.5)+.45,golpe(),.8)
add(T("s10")-.1,zumb(T("s10",.52)-T("s10")),.8);add(sn2,snap(),.8);add(sn2,clunk(),1.6);add(sn2,golpe(),.8);add(sn2,metal(.8,170),.5)
M(sn2,T("s12")-.1,70,125,1);add(T("s11"),viento(T("s11",1)-T("s11")),.6)
m=T("s12")+.63;M(T("s12")-.1,m,60,60,.45);add(m,clunk(),1.6);add(m,golpe(),.7);add(T("s12",.52),whoosh(.6),.7);M(T("s12",.52),T("s13")-.1,110,130,.45)
M(T("s13")-.15,GO,125,190,1);add(T("s13")-.1,riser(GO-T("s13")+.1),1.4);[add(W("s13",i),ding(660),.6) for i in(0,1)]
add(GO,golpe(),2);add(GO,clunk(),1.9);add(GO,snap(),.5);add(GO+.05,metal(1.0,60),.8);add(OFF,apag(),.9);add(OFF,clunk(),.8);add(OFF+.35,zumb(R1-OFF),.5)
for r in(R1,R2):
    [add(r-.55+i*.1,tick(),.9) for i in range(5)];add(r,snap(),1.7);add(r,golpe(),1.2);add(r+.05,cruj(.8,110),.7)
[add(T("q")-.1+i*.95,lat(),.75) for i in range(7)];add(T("A")-.12,whoosh(.5),1);add(T("B")-.12,whoosh(.5),1)
add(T("z")+.3,cruj(1.8,45),1);add(T("z")+.35,golpe(),.8);add(D-.55,golpe(),1.3)
t=np.arange(N)/SR;dr=sum(a*np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*.11*t+f)) for f,a in((41.2,.5),(61.7,.3),(82.8,.22),(87.3,.18),(123.6,.1)))+lpf(rng.normal(size=N),200)*.5
dr*=np.interp(t,[0,T("h4"),T("h6",1),T("s1")-.2,T("s4"),T("s7"),T("s10"),GO-.05,GO+.05,GO+.8,R1,T("q"),T("B"),D-.4,D],[.6,1.2,1.4,.4,.8,1.0,1.1,1.9,.1,.35,.8,1.2,1.7,1.6,0])
u=T("s4")
while u<GO-.15:
    n,tt=nn(.35);a=int(u*SR);k=(u-T("s4"))/(GO-T("s4"));dr[a:a+n]+=np.sin(2*np.pi*(55*tt-3*np.exp(-tt*25)))*np.exp(-tt*11)*(.6+1.1*k);u+=.9-.48*k
sf.write("fx.wav",(fx[:N]*.5).astype(np.float32),SR);sf.write("mu.wav",(dr*.085).astype(np.float32),SR)
fc="[0]aresample=48000,highpass=f=65,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,apad,asplit[v][k];[1][2]amix=inputs=2:normalize=0[b];[b][k]sidechaincompress=threshold=0.035:ratio=4:attack=8:release=200[b2];[v][b2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.2,aresample=48000[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","voz2.wav","-i","mu.wav","-i","fx.wav","-filter_complex",fc,"-map","[o]","-ac","2","-t",str(D),"mix2.wav"],check=True)
