import json,numpy as np,soundfile as sf,subprocess
src=open("audio.py").read().split("def ev(o)")[0];exec(src)
J=json.load(open("voz4.json"));Q={q["k"]:q for q in J["s"]};D=J["dur"];N=int(D*SR);fx=np.zeros(N+SR*8);T=lambda k,f=0:Q[k]["t"]+f*Q[k]["d"];nn=lambda d:(int(d*SR),np.arange(int(d*SR))/SR)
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
def ladr(k=1):
    x=np.zeros(int(1.9*SR));g=golpe();x[:len(g)]+=g*1.1;n,t=nn(.5);x[:n]+=lpf(rng.normal(size=n),2600)*np.exp(-t*9)*1.5
    for i in range(int(16*k)):
        q=.08+rng.random()*1.1;m,tt=nn(.09);j=int(q*SR);x[j:j+m]+=(lpf(rng.normal(size=m),1900)*np.exp(-tt*60)*1.6+np.sin(2*np.pi*(240+rng.random()*260)*tt)*np.exp(-tt*70)*.35)*(1.1-q*.7)
    return x
def papel(d=.45):n,t=nn(d);y=rng.normal(size=n);return (y-lpf(y,2500))*np.abs(lpf(rng.normal(size=n),30))*env(n,.05,.2)*2.2
B7=W("s5",14)+.05;GO=[W("s8",3)-.1,W("s8",3)+.52,W("s8",3)+1.16];DIP=T("h4")-.02;PA=W("s9",2)+.08;S3=[W("s3",3)+x for x in(0,.32,.62,.95)]
# gancho
for r in(.10,.42):add(r,snap(),1.6);add(r,golpe(),1.1);add(r+.05,cruj(.6,110),.5)
add(.0,golpe(),.6);add(T("h2")-.15,cruj(2.0,46),1);add(T("h2")-.1,whoosh(.7),.7);[add(T("h2")+.2+i*.62,cruj(.5,80+9*i),.55) for i in range(3)]
add(T("h3")-.15,riser(DIP-T("h3")+.12),1.7);[add(T("h3")+.95+i*.13,tick(),1.4) for i in range(5)];[add(T("h3")-.1+i*.72,lat(),.8) for i in range(3)]
add(DIP,golpe(),1.7);add(DIP,clunk(),1.6);add(DIP+.05,metal(.9,62),.7);add(W("h4",3)-.02,whoosh(.4),.9);add(W("h4",5),ding(),.7)
M(T("s1")-.1,T("s2")-.15,50,52,.45);[add(T("s1",.42)+i*.15,paso(),1.2) for i in range(5)];add(T("s1",.42)+.7,cruj(1.4,44),.8)
add(T("s2")-.14,whoosh(.4),.6);M(T("s2")-.14,T("s3")-.1,46,48,.7)
for r in S3:add(r,snap(),1.5);add(r,golpe(),1.0);add(r+.04,cruj(.5,115),.45)
add(T("s3",.8),cruj(1.2,50),.9)
# Chicago
add(T("s4")-.18,golpe(),1.1);add(T("s4")-.18,viento(T("s5")-T("s4")),.35);add(W("s4",3)-.08,whoosh(.4),.8);add(T("s5")-.05,ding(),.5)
M(T("s5")-.1,B7,56,64,.6);[add(B7-.6+i*.1,tick(),1) for i in range(6)];add(B7,snap(),1.9);add(B7,golpe(),1.6);add(B7+.05,metal(1.0,150),.7)
u=W("s6",4)-.1;M(B7+.2,u,75,125,1);add(B7+.25,viento(u-B7-.25),.8);[add(T("s6")+i*.21,lat(),.5) for i in range(6)];M(u,T("s7"),70,48,.6);add(u,golpe(),.6);add(u+.1,cruj(1.6,48),.7)
add(W("s7",2),clunk(),1.7);add(W("s7",2),golpe(),1.2);add(T("s7")+.42,puerta(1.0),1.1);add(W("s7",8)-.02,golpe(),1.0)
for i,g in enumerate(GO):add(g,ladr(.7+.4*i),1.35+.15*i);add(g,clunk(),1.2)
# de vuelta
M(T("s9")-.15,PA,60,48,.5);add(PA,clunk(),1.8);add(PA,golpe(),1.4);add(PA+.05,cruj(.8,60),.8);add(W("s9",4),puerta(1.05),1.1);add(W("s9",6)+.3,clunk(),.8)
add(T("s10")-.05,golpe(),1.2);add(W("s10",1),papel(),.9);add(W("s10",4),papel(.5),.8);add(T("s11")-.1,papel(.3),.6)
a_=W("s11",2)-.1;z_=T("s12")-.18;M(a_,z_,80,190,.8);add(a_,golpe(),1);add(a_,viento(z_-a_),1.3);add(a_,riser(z_-a_),1.4);add(z_,golpe(),2);add(z_,metal(1.1,50),.8)
add(T("s12")+.3,papel(.3),.5);[add(T("q")-.1+i*.95,lat(),.8) for i in range(5)];add(T("A")-.12,whoosh(.5),1);add(T("B")-.12,whoosh(.5),1)
add(T("z")+.3,cruj(1.8,45),1);add(T("z")+.35,golpe(),.8);add(D-.55,golpe(),1.3)
t=np.arange(N)/SR;dr=sum(a*np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*.11*t+f)) for f,a in((41.2,.5),(61.7,.3),(82.8,.22),(87.3,.18),(123.6,.1)))+lpf(rng.normal(size=N),200)*.5
dr*=np.interp(t,[0,T("h3"),DIP-.03,DIP+.03,T("s1"),T("s3"),T("s4")-.2,T("s4"),B7,W("s6",4),T("s7"),GO[0],T("s9")-.2,PA,T("s10"),a_,z_-.03,z_+.03,T("q"),T("B"),D-.4,D],[1.0,1.4,1.9,.3,.6,.9,.5,.8,1.3,1.0,.8,1.3,.5,.8,.6,1.0,2.0,.25,1.2,1.7,1.6,0])
for A_,B_ in((T("s4"),T("s7")),(a_,z_)):
    u=A_
    while u<B_-.2:
        n,tt=nn(.35);a=int(u*SR);k=(u-A_)/(B_-A_);dr[a:a+n]+=np.sin(2*np.pi*(55*tt-3*np.exp(-tt*25)))*np.exp(-tt*11)*(.6+1.0*k);u+=.85-.4*k
sf.write("fx4.wav",(fx[:N]*.5).astype(np.float32),SR);sf.write("mu4.wav",(dr*.085).astype(np.float32),SR)
fc="[0]aresample=48000,highpass=f=65,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,apad,asplit[v][k];[1][2]amix=inputs=2:normalize=0[b];[b][k]sidechaincompress=threshold=0.035:ratio=4:attack=8:release=200[b2];[v][b2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.2,aresample=48000[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","voz4.wav","-i","mu4.wav","-i","fx4.wav","-filter_complex",fc,"-map","[o]","-ac","2","-t",str(D),"mix4a.wav"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","mix4a.wav","-af","alimiter=limit=0.80:level=disabled","mix4.wav"],check=True)
