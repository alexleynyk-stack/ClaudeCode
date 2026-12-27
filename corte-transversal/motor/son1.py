import json,numpy as np,soundfile as sf,subprocess
src=open("audio.py").read().split("def ev(o)")[0];exec(src)
J=json.load(open("voz.json"));Q={q["k"]:q for q in J["s"]};D=J["dur"];N=int(D*SR);fx=np.zeros(N+SR*8);T=lambda k,f=0:Q[k]["t"]+f*Q[k]["d"];nn=lambda d:(int(d*SR),np.arange(int(d*SR))/SR)
def add(t,x,g):a=max(0,int(t*SR));fx[a:a+len(x)]+=x*g
def golpe():n,t=nn(1.8);return np.sin(2*np.pi*(40*t-5*np.exp(-t*9)))*np.exp(-t*2.4)*1.2+lpf(rng.normal(size=n),450)*np.exp(-t*11)
def metal(d,f0):
    n,t=nn(d);f=f0*(1+.35*np.sin(2*np.pi*.7*t)+.1*np.sin(2*np.pi*3.3*t));x=np.tanh(5*np.sin(2*np.pi*np.cumsum(f)/SR))*(.5+.5*np.sin(2*np.pi*9*t));y=lpf(x,1100)*env(n,.12,.3)*.4
    for q in(311,523,787,1240):y+=.03*np.sin(2*np.pi*q*t+2*np.sin(2*np.pi*4*t))*env(n,.2,.5)
    return y
def motor(d,a,b,g=1):n,t=nn(d);f=np.linspace(a,b,n);p=2*np.pi*np.cumsum(f)/SR;return (.45*np.sin(p)+.25*np.sin(2.01*p)+.12*np.sin(4*p)+lpf(rng.normal(size=n),500)*.9)*env(n,.1,.12)*.4*g
def viento(d):n,t=nn(d);u=t/d;return lpf(rng.normal(size=n),1800)*(.2+u**1.6)*env(n,.1,.08)*.8
def riser(d):n,t=nn(d);u=t/d;return sum(np.sin(2*np.pi*np.cumsum(f*(1+.9*u**2))/SR) for f in(110,116.5,164,174))*u**2*.12*env(n,.05,.02)
c2=T("b")-.12;snapt=T("b",.55);c3=T("c")-.18;c4=T("d")-.12;c5=T("e")-.35;c6=T("f")-.12;c7=T("f",.62);c8=T("f",1)+.28
add(0,motor(c2+.05,52,54),.55);add(0,zumb(c2),.35);add(.02,golpe(),.35)
add(c2-.05,motor(.8,70,70),.6);add(snapt,snap(),1.1);add(snapt,clunk(),1.5);add(snapt+.02,golpe(),.8);add(snapt,metal(.8,170),.5)
add(c3,clunk(),1.1);add(c3,golpe(),.6);[add(c3+x,zumb(.3)[:4800],1.6) for x in(.12,.34,.44)];add(c3+.5,motor(c4-c3-.4,48,62),.5)
add(c4-.1,whoosh(.7),1.0);add(c4,golpe(),.9);add(c4,motor(c5-c4,60,175,1.2),.9);add(c4,viento(c5-c4),1.0)
[add(c4+.1+q,clunk(),.35) for q in np.sqrt(np.linspace(.12,(c5-c4-.2)**2,7))]
add(c5,golpe(),.35);add(c5,zumb(c6-c5),.45);add(T("e",.72),golpe(),1.2);add(T("e",.72),metal(1.0,58),.9)
add(c6,metal(2.6,44),1.1);add(c6,motor(c8-c6,34,30),.6);add(c7,golpe(),.5);add(T("f",.76),metal(.5,240),.3)
add(c8,golpe(),.7)
for i in range(3):add(c8+.15+i*.42,np.concatenate([golpe()[:int(.2*SR)]*np.linspace(1,0,int(.2*SR)),np.zeros(int(.06*SR))]),.6)
add(c8+.5,metal(1.4,92),1.3);add(c8+.3,riser(1.65),1.6);add(c8+1.95,golpe(),1.5)
t=np.arange(N)/SR;dr=sum(a*np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*.11*t+f)) for f,a in((41.2,.5),(61.7,.3),(82.8,.22),(87.3,.18),(123.6,.1)))+lpf(rng.normal(size=N),200)*.5
dr*=np.interp(t,[0,c2,c3,c4,c5,c6,c8,c8+1.9,c8+1.98,D],[.5,.7,.9,1.3,.5,1.0,1.4,2.0,.1,0]);sf.write("fx.wav",(fx[:N]*.5).astype(np.float32),SR);sf.write("mu.wav",(dr*.085).astype(np.float32),SR)
fc="[0]aresample=48000,highpass=f=65,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,apad,asplit[v][k];[1][2]amix=inputs=2:normalize=0[b];[b][k]sidechaincompress=threshold=0.035:ratio=4:attack=8:release=200[b2];[v][b2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.2,aresample=48000[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","voz.wav","-i","mu.wav","-i","fx.wav","-filter_complex",fc,"-map","[o]","-ac","2","-t",str(D),"mix.wav"],check=True)
