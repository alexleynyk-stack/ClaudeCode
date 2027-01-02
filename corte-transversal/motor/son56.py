import json,numpy as np,soundfile as sf,subprocess
src=open("audio.py").read().split("def ev(o)")[0];exec(src)
import sys;n_=sys.argv[1];J=json.load(open(f"voz{n_}.json"));Q={q["k"]:q for q in J["s"]};D=J["dur"];N=int(D*SR);fx=np.zeros(N+SR*8);T=lambda k,f=0:Q[k]["t"]+f*Q[k]["d"];nn=lambda d:(int(d*SR),np.arange(int(d*SR))/SR)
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

R=lambda g=1:0
def zap(d):n,t=nn(d);return np.tanh(4*np.sin(2*np.pi*100*t)+2.5*np.sin(2*np.pi*200*t))*(.5+.5*(lpf(rng.normal(size=n),40)*9>0))*env(n,.05,.1)*.16+(rng.normal(size=n)-lpf(rng.normal(size=n),3000))*(rng.random(n)>.993)*.5
def helice(d):n,t=nn(d);u=t/d;f=88+16*u;p=2*np.pi*np.cumsum(f)/SR;return (np.tanh(2*np.sin(p))+.6*np.sin(1.03*p)+.4*np.sin(2*p))*(.2+u**1.5)*env(n,.1,.03)*.45
def boton():n,t=nn(.12);return np.sin(2*np.pi*520*t)*np.exp(-t*70)*.8+lpf(rng.normal(size=n),2500)*np.exp(-t*90)*1.2
if n_=="5":
    HIT=W("s3",7)+.10;SN=W("s4",2)+.02;PU=T("s8",1)-.12;OUT=W("t1",7)+.12
    a1=T("a1")-.12;add(0,viento(a1),1.2);add(0,riser(a1),1.4);add(0,golpe(),1.2);add(.0,metal(1.2,70),.6);add(T("h2")-.14,whoosh(.6),.9);add(W("h2",2)-.1,cruj(1.0,80),.8);add(W("h2",4),cruj(.7,60),.7);[add(T("h3")+i*.36,lat(),.7) for i in range(4)]
    add(a1,golpe(),1.7);[add(a1+.05+i*.17,cruj(.4,95+7*i),.5) for i in range(7)];[add(a1+.1+i*.15,clunk(),.45) for i in range(8)];add(W("a1",3)-.02,whoosh(.4),.8);add(W("a1",4),ding(),.7)
    add(T("s1")-.12,viento(2.4),.35);add(W("s1",4)-.1,puerta(.7),1);add(W("s1",4)-.05,ding(),.5);add(W("s2",4)+.08,boton(),1);M(W("s2",4)+.2,T("s3")-.1,46,58,.5)
    add(T("s3")-.12,helice(HIT-T("s3")+.12),1.5);add(HIT,golpe(),2.6);add(HIT,ladr(1.3),1.7);add(HIT+.05,metal(1.4,55),1);add(HIT+.45,cruj(1.0,60),.9)
    for x in(-.30,-.17,-.05,.06,.2):add(SN+x,snap(),1.4);add(SN+x,golpe(),.7)
    q=W("s4",3)+.18;add(q,viento(T("s6")-q),1.0);add(q,cruj(1.0,75),.6);[add(T("s5")-.1+i*.45,lat(),.7) for i in range(3)]
    add(T("s6")-.1,viento(1.0),1.0);[add(W("s6",3)+i*.16,cruj(.35,90+rng.random()*60),.5) for i in range(12)];[add(W("s6",3)+.05+i*.19,clunk(),.4) for i in range(10)];add(W("s6",11)-.1,cruj(1.3,42),.9);add(W("s6",13),metal(.8,140),.35)
    add(T("s7")-.1,viento(W("s7",11)-T("s7")),1.1);add(W("s7",11)-.12,viento(PU-W("s7",11)+.1),1.7);add(W("s7",11)-.12,riser(PU-W("s7",11)+.1),1.8);add(W("s8",3)-.1,cruj(.8,52),1)
    add(PU,golpe(),3);add(PU,ladr(1.6),2);add(PU+.02,metal(1.6,46),1.2);add(PU+.05,clunk(),1.6);[add(PU+.9+i*.23,clunk(),.3) for i in range(3)]
    add(T("s9")+.1,cruj(2.0,40),.6);[add(T("s9")+1.0+i*.8,lat(),.8) for i in range(4)];add(W("s9",11),ding(660),.5)
    [add(T("s10")+i*.52,paso(),1.1) for i in range(5)];M(W("s10",9)-.1,W("s10",15)+.4,52,96,.7);add(W("s10",15)+.1,ding(990),.7)
    add(T("t1")-.14,whoosh(.5),.8);[add(OUT-.33+i*.09,tick(),1.4) for i in range(4)];add(OUT,apag(),1.5);add(OUT,clunk(),1.3);[add(T("q")-.1+i*.95,lat(),.8) for i in range(6)]
    P=[0,a1-.03,a1+.03,T("s1"),T("s3"),HIT-.02,HIT+.6,SN,T("s5"),T("s6"),T("s7"),W("s7",11),PU-.03,PU+.03,T("s9"),W("s9",11),T("s10"),W("s10",15)+.3,T("t1"),OUT,OUT+.05,T("q"),T("B"),D-.4,D];V=[1.7,2.1,.6,.6,.8,1.9,1.0,1.2,1.4,1.1,1.0,1.5,2.4,.1,.7,.8,.6,.8,.6,.9,.3,1.1,1.6,1.5,0];PUL=((0,a1),(q,PU))
elif n_=="7":
    def zumb(d):n,t=nn(d);return np.tanh(3*np.sin(2*np.pi*415*t))*(np.sin(2*np.pi*2.5*t)>0)*env(n,.02,.05)*.22
    def rasca(d=.7):n,t=nn(d);y=rng.normal(size=n);return (lpf(y,5200)-lpf(y,2300))*(.4+.6*np.abs(np.sin(2*np.pi*13*t)))*env(n,.05,.2)*1.1+.05*np.sin(2*np.pi*(1500+300*np.sin(9*t))*t)*env(n,.1,.2)
    GR=W("s3",6)-.05;AB=W("a1",1)-.05;RO=W("s4",9)-.05;ME=W("s5",3)-.05;A2=W("s5",5)-.05;ZU=T("s7");FU=W("s8",2)-.02;CA=W("t1",1)+.06;JR=W("t2",7)+.05;C1=T("t2")+.12
    add(0,golpe(),1.6);add(0,cruj(1.6,40),1.1);[add(.1+i*.38,golpe(),.7+.15*i) for i in range(4)];add(0,riser(W("h1",3)),1.3);[add(W("h1",i),boton(),1.6) for i in(3,4,5,6)];add(T("h2")-.14,whoosh(.4),.8);add(W("h2",3),ding(),.6)
    M(T("s1")-.1,T("s2")-.2,48,50,.4);[add(W("s1",9)-.15+i*.42,tick(),1.8) for i in range(3)];add(T("s2")-.14,golpe(),1.7);add(T("s2")-.1,cruj(1.3,44),1.2)
    add(T("s3")-.1,puerta(GR-T("s3")+.1),1.4);add(GR,rasca(),1.3);add(GR+.05,metal(1.1,85),.9);add(GR+.1,clunk(),1.6)
    add(T("q1")-.05,whoosh(.4),.9);u=np.ceil((T("q1")-.1)*2.4)/2.4
    while u<T("a1")-.2:add(u,clunk(),1.1);u+=1/2.4
    [add(T("q1")+.1+i*.24,tick(),1.7) for i in range(int((T("a1")-T("q1")-.2)/.24))];add(AB,puerta(.7),1.6);add(AB,ding(),.7);add(AB+.1,cruj(1.2,42),1)
    [add(T("s4")-.12+i*.047,ding(700+45*i)[:int(.16*SR)],.35) for i in range(17)];add(RO-.1,rasca(.5),.9);add(RO,ding(1400),.6);add(RO+.02,clunk(),1.1);add(W("s4",13),puerta(.6),1.2);add(W("s4",15)-.1,golpe(),1.6);add(W("s4",15)-.1,cruj(1.1,40),1)
    add(T("s5")-.1,puerta(ME-T("s5")+.1),1.5);add(ME,rasca(.5),1.2);add(ME,clunk(),1.5);add(A2,puerta(.5),1.5);add(A2,ding(),.6)
    q=(ZU-T("s6"))/20;[add(T("s6")+i*q,tick(),1.2+.05*i) for i in range(20)];[add(T("s6")+i*.75,puerta(.6),.8) for i in range(int((ZU-T("s6"))/.75))];add(T("s6"),riser(ZU-T("s6")),1.6)
    add(ZU-.05,zumb(FU-ZU),1.6);add(ZU+.3,puerta(FU-ZU-.3),1.2);add(ZU+.8,rasca(1.2),.8);add(FU,rasca(.4),1.2);add(FU+.28,clunk(),2.0);add(FU+.28,golpe(),1.5)
    add(CA,golpe(),2.9);add(CA,ladr(1.1),1.3);add(CA+.02,metal(1.4,52),1.2);[add(W("t1",4)+i*.4545,lat(),.9) for i in range(4)];add(W("t1",4)+.2,cruj(1.2,48),.9)
    for x in(0,.22,.42,.62,.85):add(C1+x,snap(),1.4);add(C1+x,golpe(),.7)
    add(W("t2",5)-.1,metal(max(.5,JR-W("t2",5)+.1),130),1);add(JR,golpe(),2.4);add(JR,clunk(),2.2);add(JR+.02,metal(1.2,75),1.1);v=T("z")-W("t2",9);add(W("t2",9)-.12,viento(v),1.3);add(W("t2",9)-.1,cruj(1.2,75),.8);[add(T("q")-.1+i*.62,lat(),.8) for i in range(int((T("z")-T("q"))/.62))]
    P=[0,T("h2")-.05,T("h2")+.05,T("s1"),T("s2")-.1,T("s2"),T("s3"),GR,T("q1"),AB-.05,AB+.1,T("s4"),RO,T("s5"),T("s6"),ZU-.05,ZU+.1,FU+.25,FU+.35,CA-.05,CA+.05,T("t2"),JR,JR+.2,T("q"),T("B"),D-.4,D];V=[1.5,1.6,.7,.6,.9,1.6,.8,1.4,1.5,2.0,.8,.6,1.2,1.1,1.0,2.1,1.2,1.5,.15,.35,1.9,1.3,2.0,1.2,1.3,1.7,1.5,0];PUL=((T("s3"),AB),(T("s6"),FU))
elif n_=="8":
    MA=W("s1",7);SA=W("s2",2);DE=W("t2",3)-.05;GO=W("s6",13)+.75;OJ=W("s7",1)-.05
    def mot(d,f=92):n,t=nn(d);y=lpf(rng.normal(size=n),900)*1.1+.16*np.sin(2*np.pi*f*t)+.07*np.sin(2*np.pi*f*7.03*t);return y*env(n,.15,.2)*.5
    def alarma(d):n,t=nn(d);return (np.sin(2*np.pi*880*t)*((t%.5)<.18)+np.sin(2*np.pi*660*t)*(((t+.25)%.5)<.18))*env(n,.02,.05)*.16
    add(0,golpe(),1.5);add(0,cruj(1.5,60),1.1);add(0,viento(T("s5")+3.6),.9);[add(W("h1",2)+i*.4,lat(),.9) for i in range(3)];add(T("h2")-.12,whoosh(.4),.8);add(W("h2",4),ding(),.6)
    add(T("s1")-.1,riser(MA-T("s1")+.4),1.7);[add(T("s1")+i*.2,tick(),.7+.05*i) for i in range(int((MA+.4-T("s1"))/.2))];add(MA+.3,golpe(),1.2);add(SA,whoosh(.5),1.0);add(SA+.8,clunk(),1.3);add(W("s2",4),whoosh(.4),.7)
    M(T("s3")-.1,T("s4")-.1,55,58,.35);add(W("s3",4)-.1,whoosh(1.1),.6);add(T("s4")-.1,whoosh(.5),.9);add(T("s4")+.4,golpe(),1.3);add(T("s4")+1.2,cruj(1.6,52),.8)
    [add(T("s5")+i*.6,tick(),2.0) for i in range(6)];add(T("s5"),riser(T("q1")-T("s5")),1.7);add(W("s5",3),cruj(1.4,40),1)
    add(T("q1")-.1,golpe(),1.2);[add(T("q1")+.1+i*.24,tick(),1.7) for i in range(int((T("a1")-T("q1")-.2)/.24))];[add(T("q1")+i*.5,lat(),.9) for i in range(6)]
    add(T("a1")-.1,metal(1.6,140),1.3);add(T("a1"),ding(),.7);add(W("a1",5)-.1,cruj(1.6,48),1.2);add(T("s6")-.1,viento(GO-T("s6")+.1),1.3);[add(T("s6")+i*.55,lat(),.9) for i in range(int((GO-T("s6")-.2)/.55))];add(GO-1.9,riser(1.9),2.1)
    add(GO,golpe(),3.0);add(GO,metal(1.8,58),2.0);add(GO+.03,ladr(1.1),1.6);add(GO+.05,clunk(),2.2)
    add(OJ,whoosh(.5),.5);add(OJ+.4,lat(),.8);add(W("s7",4)-.1,cruj(1.6,42),.8);add(W("s7",11)+.35,golpe(),1.2);add(W("s7",11)+.36,metal(.7,95),.6)
    [add(T("s8")+.05+i*.45,clunk(),.8) for i in range(3)];add(W("s8",4)-.12,mot(T("t1")-W("s8",4)+.05),1.3);add(T("t1")-.12,mot(T("t2")-T("t1")+.02,74),.6);add(T("t1")-.05,ding(),.8)
    add(T("t2")-.16,mot(DE-T("t2")+.2,128),1.5);add(DE,golpe(),2.8);add(DE,metal(1.6,68),1.8);add(DE+.02,ladr(.9),1.3);add(DE+.1,viento(D-DE-.5),1.0);add(DE+.45,whoosh(.8),1.2)
    add(T("q")-.1,alarma(T("z")-T("q")),1.0);add(T("q"),cruj(1.4,60),.8);[add(T("q")+i*.62,lat(),.8) for i in range(int((T("z")-T("q"))/.62))];add(T("z")-.1,mot(D-T("z")-.3,60),.9)
    P=[0,W("h1",2),T("h2")-.05,T("h2")+.05,T("s1"),MA+.3,SA,T("s3"),T("s4"),T("s5"),T("q1"),T("a1")-.05,T("a1")+.1,T("s6"),GO-.05,GO+.05,GO+.35,GO+.45,T("s7"),T("s8"),T("t1"),T("t2"),DE,DE+.4,T("q"),T("B"),D-.4,D];V=[1.5,1.2,1.6,.8,.9,1.9,1.0,.5,.8,1.2,1.5,2.0,.7,1.1,2.1,2.0,1.0,.05,.15,.4,.25,.9,2.0,1.3,1.3,1.7,1.4,0];PUL=((T("s5"),T("a1")),(T("s6"),GO))
elif n_=="9":
    ROT=W("s4",5)+.05;CA=W("s4",7)-.10;Q1=T("q1");A1=T("a1");TO=T("s6")+.36;LE=W("s6",4)-.12
    def mot(d,f=92):n,t=nn(d);y=lpf(rng.normal(size=n),900)*1.1+.16*np.sin(2*np.pi*f*t)+.07*np.sin(2*np.pi*f*7.03*t);return y*env(n,.15,.2)*.5
    def alarma(d):n,t=nn(d);return (np.sin(2*np.pi*880*t)*((t%.5)<.18)+np.sin(2*np.pi*660*t)*(((t+.25)%.5)<.18))*env(n,.02,.05)*.16
    def pajaros(d):
        n=int(d*SR);x=np.zeros(n)
        for i in range(int(d*2.2)):
            m,t=nn(.12);j=int(rng.random()*(n-m));x[j:j+m]+=np.sin(2*np.pi*(2600+900*rng.random()+500*np.sin(40*t))*t)*np.hanning(m)*.12
        return x+lpf(rng.normal(size=n),500)*.25*env(n,.2,.2)
    add(0,golpe(),2.4);add(0,metal(1.5,66),1.5);add(.02,ladr(.8),1.1);add(.1,viento(T("h2")-.1),1.0);add(W("h1",5)-.1,alarma(T("h2")-W("h1",5)),1.0);[add(W("h1",5)+i*.5,lat(),.9) for i in range(2)]
    add(T("h2")-.12,whoosh(.4),.8);add(W("h2",4)-.05,ding(),.7);add(T("s1")-.12,cruj(1.5,58),1.2);[add(T("s1")+i*.3,lat(),.7) for i in range(4)];add(W("s1",8)-.12,mot(T("s3")-W("s1",8),84),1.0)
    add(T("s2")-.12,whoosh(.5),.7);add(W("s3",3),golpe(),1.1);add(T("s3")-.12,mot(ROT-T("s3")+.1,104),.9);add(T("s4")-.14,riser(ROT-T("s4")+.14),1.9)
    add(ROT,golpe(),3.0);add(ROT,metal(1.7,58),2.0);add(ROT+.02,ladr(1.2),1.7);add(ROT+.05,clunk(),2.0);add(CA,viento(Q1-CA-.05),1.9);[add(CA+i*.22,whoosh(.3),.5) for i in range(int((Q1-CA-.3)/.22))]
    add(Q1-.12,golpe(),1.2);add(Q1-.05,alarma(A1-Q1-.1),1.3);[add(Q1+.1+i*.24,tick(),1.7) for i in range(int((A1-Q1-.2)/.24))]
    add(A1-.1,whoosh(.4),.9);add(A1,ding(),.8);add(W("a1",1)-.1,alarma(T("s5")-W("a1",1)-.3),.8);add(T("s5")-.14,mot(T("s6")-T("s5")+.1,88),.9);add(W("s5",9)-.1,metal(1.0,120),.8)
    add(T("s6")-.14,mot(LE-T("s6")+.14,70),.9);add(TO,zap(.15),.4);add(TO,lpf(rng.normal(size=int(.35*SR)),3500)*env(int(.35*SR),.02,.2),.9);add(TO,golpe(),1.4);[add(LE+.1+i*.4,paso(),1.0) for i in range(2)];add(W("s6",6),metal(.7,150),.7)
    add(T("s7")-.14,pajaros(T("s8")-T("s7")+1.4),1.4);add(W("s7",6),golpe(),1.0);add(W("s8",7)-.1,riser(1.2),1.0);[add(W("s8",8)+.1+i*.21,ding(1300+170*(i%3))[:int(.13*SR)],.5) for i in range(7)]
    add(T("q")-.14,golpe(),1.1);[add(T("q")+i*.62,lat(),.9) for i in range(int((T("z")-T("q"))/.62))];add(T("z")-.1,puerta(1.5),1.2);add(T("z")+.3,cruj(1.6,120),.7)
    P=[0,T("h2")-.05,T("h2")+.05,T("s1"),W("s1",8),T("s2"),T("s3"),T("s4"),ROT-.05,ROT+.1,CA,Q1-.1,Q1,A1-.1,A1+.05,T("s5"),T("s6"),LE,T("s7"),T("s8"),W("s8",7),T("q"),T("B"),D-.4,D];V=[1.9,1.6,.8,1.5,.6,.6,.7,1.0,2.1,1.2,1.6,1.8,1.3,2.0,.5,.9,.7,1.0,.4,.8,1.5,1.2,1.7,1.5,0];PUL=((T("s4"),ROT),(Q1,A1))
elif n_=="10":
    CAE=W("s4",2)+.05;Q1=T("q1");A1=T("a1");HIT=W("s5",1)+.02;RIP=W("s5",9)+.02;FLU=W("t1",13)+.02;TO=T("s7")+.58;CE=W("t1",5)+.16
    def mot(d,f=92):n,t=nn(d);y=lpf(rng.normal(size=n),900)*1.1+.16*np.sin(2*np.pi*f*t)+.07*np.sin(2*np.pi*f*7.03*t);return y*env(n,.15,.2)*.5
    def gota():n,t=nn(.16);return np.sin(2*np.pi*(900*t+2600*t*t))*np.exp(-t*26)*.55
    def hielo(d=.5):
        n=int(d*SR);x=np.zeros(n+SR//4)
        for i in range(int(d*34)):
            m,t=nn(.07);j=int(rng.random()*n);x[j:j+m]+=(np.sin(2*np.pi*(1700+2600*rng.random())*t)*.35+(rng.normal(size=m)-lpf(rng.normal(size=m),2500))*.25)*np.exp(-t*70)
        return x
    def vacio(d):n,t=nn(d);f=300+900*(1-np.exp(-t*7));return ((rng.normal(size=n)-lpf(rng.normal(size=n),900))*.55+.22*np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))+lpf(rng.normal(size=n),700)*.8)*np.minimum(1,t*9)*env(n,.02,.25)*.8
    add(0,golpe(),2.6);add(0,metal(1.5,60),1.7);add(.02,ladr(.9),1.3);add(.1,viento(1.4),1.0);add(T("h2")-.12,puerta(.9),1.2);add(W("h2",3),ding(),.8);add(W("h2",4)-.1,mot(T("s1")-W("h2",4),96),.8);[add(W("h2",7)-.05+i*.16,golpe(),1.0) for i in range(3)]
    add(T("s1")-.12,mot(T("s4")-T("s1"),104),.75);add(W("s1",4)-.1,whoosh(.4),.8);add(W("s2",2)-.02,clunk(),1.5);add(W("s2",2),cruj(.5,110),.8);[add(W("s2",5)+i*.36,gota(),1.3) for i in range(7)]
    add(W("s3",3)-.05,golpe(),1.1);add(W("s3",3),viento(1.2),.7);add(W("s3",6)-.1,hielo(T("s4")-W("s3",6)),1.3);add(W("s3",6)-.1,riser(CAE-W("s3",6)+.1),1.6);add(CAE,snap(),1.6);add(CAE,hielo(.5),1.8);add(CAE,golpe(),1.6);add(CAE+.05,whoosh(.6),1.0)
    add(Q1-.1,viento(A1-Q1),1.1);[add(Q1+.1+i*.24,tick(),1.7) for i in range(int((A1-Q1-.2)/.24))];add(A1-.1,mot(HIT-A1+.1,150),1.2);add(A1,ding(),.7);add(A1+.2,riser(HIT-A1-.2),1.7)
    add(HIT,golpe(),2.8);add(HIT,ladr(1.0),1.6);add(HIT,hielo(.7),2.0);add(HIT+.03,metal(.9,130),1.5);[add(HIT+.3+i*.13,clunk(),1.1) for i in range(int((RIP-HIT-.5)/.13))];add(W("s5",3)-.1,apag(),1.5);add(W("s5",5),metal(max(.6,RIP-W("s5",5)),95),1.5)
    add(RIP,golpe(),3.0);add(RIP,metal(1.6,55),2.0);add(RIP+.02,ladr(1.2),1.6);add(RIP+.1,viento(T("s6")-RIP-.1),1.3)
    for k_ in(0,2,4):add(W("s6",k_)-.05,golpe(),1.7);add(W("s6",k_)-.05,clunk(),1.2)
    add(T("s6")-.1,mot(T("s7")-T("s6"),88),.6);add(T("s7")-.12,mot(1.9,70),.9);add(TO,lpf(rng.normal(size=int(.35*SR)),3500)*env(int(.35*SR),.02,.2),.9);add(TO,golpe(),1.4);add(W("s7",4)+.1,ding(990),.7)
    add(T("t1")-.12,mot(FLU-T("t1"),64),.35);add(CE-.14,puerta(.2),1.2);add(CE,clunk(),2.0);add(CE+.02,ding(660),.5);add(W("t1",9),cruj(.5,90),.5);add(W("t1",11),riser(FLU-W("t1",11)),1.3);add(FLU-.06,boton(),1.8);add(FLU,golpe(),1.5);add(FLU+.02,vacio(T("z")-FLU+.2),1.0);add(T("z")+.2,vacio(D-T("z")-.5),.8)
    P=[0,T("h2")-.05,T("h2")+.05,W("h2",7),T("s1"),W("s2",5),T("s3"),W("s3",6),CAE-.05,CAE+.1,Q1,A1-.1,A1+.05,HIT-.05,HIT+.1,RIP-.05,RIP+.1,T("s6"),T("s7"),T("t1"),CE,FLU-.05,FLU+.05,T("q"),T("B"),D-.4,D];V=[1.9,1.6,.8,1.2,.5,.7,.9,1.1,2.0,.8,1.3,2.0,.8,2.0,1.1,2.1,1.0,1.4,.6,.5,.6,1.4,.8,1.1,1.6,1.4,0];PUL=((W("s3",6),CAE),(Q1,A1))
elif n_=="11":
    CAI=T("a1")+.10;Q1=T("q1");A1=T("a1");S7=T("s7")-.12;S8=T("s8")-.10
    def vacio(d):n,t=nn(d);f=300+900*(1-np.exp(-t*7));return ((rng.normal(size=n)-lpf(rng.normal(size=n),900))*.55+.22*np.tanh(3*np.sin(2*np.pi*np.cumsum(f)/SR))+lpf(rng.normal(size=n),700)*.8)*np.minimum(1,t*9)*env(n,.02,.25)*.8
    def aro(f=2300,d=.9):n,t=nn(d);return (np.sin(2*np.pi*f*t)+.6*np.sin(2*np.pi*f*1.52*t)+.35*np.sin(2*np.pi*f*2.41*t))*np.exp(-t*7)*.4
    add(0,golpe(),2.0);add(0,vacio(T("h2")-.1),1.35);add(W("h1",4)-.1,riser(T("h2")-W("h1",4)),1.3);add(T("h2")-.05,ding(),.8);add(W("h2",4),golpe(),1.4);add(W("h2",6)-.1,vacio(.9),1.5)
    add(T("s1")-.1,vacio(T("s2")-T("s1")),1.0);add(W("s1",4)-.05,whoosh(.7),1.4);add(W("s2",2),clunk(),1.3);add(W("s2",6)-.1,cruj(.4,120),.7);add(W("s2",8),whoosh(.5),1.0);add(T("s3")-.05,ding(),.6);add(W("s3",5),clunk(),1.0)
    add(T("s4")-.12,golpe(),1.8);add(T("s4")-.1,vacio(T("s5")-T("s4")+.2),.9);add(W("s4",3),aro(2500),1.3);add(T("s5")-.1,vacio(Q1-T("s5")),.75);x=W("s4",3)+.35;g=.34
    while x<CAI-.05:
        add(x,aro(2100+300*rng.random(),.25),.9);g=.34-.24*max(0,(x-T("s5"))/(CAI-T("s5")));x+=g
    add(Q1-.1,vacio(A1-Q1+.1),1.0);[add(Q1+.1+i*.24,tick(),1.7) for i in range(int((A1-Q1-.2)/.24))];add(Q1,riser(CAI-Q1),1.8);add(CAI,golpe(),2.5);add(CAI,aro(2900,.7),1.5);add(CAI+.02,whoosh(.6),1.5);add(A1+.6,golpe(),.9)
    add(S7,golpe(),2.0);add(S7,vacio(S8-S7),1.5);add(S7,viento(S8-S7),1.3);[add(S7+.15+i*.19,whoosh(.25),.9) for i in range(int((S8-S7-.3)/.19))];[add(S7+.3+i*.43,aro(1900+500*rng.random(),.3),1.0) for i in range(int((S8-S7-.4)/.43))];add(W("s7",8),riser(S8-W("s7",8)),1.6)
    add(S8,clunk(),1.8);add(S8+.02,golpe(),1.9);[add(S8+a,aro(2300+i*120,.8-.1*i),1.5-.25*i) for i,a in enumerate((.02,.30,.50,.62,.70))]
    add(T("z")-.1,viento(1.8),.9)
    P=[0,W("h1",4),T("h2")-.05,T("h2")+.05,T("s1"),W("s1",5),T("s2"),T("s3"),T("s4")-.1,W("s4",3),T("s5"),Q1,CAI-.05,CAI+.1,S7-.05,S7+.1,S8-.05,S8+.05,T("q")-.1,T("q")+.1,T("B"),D-.4,D];V=[1.7,1.2,1.9,.8,1.1,1.5,.9,.4,1.3,1.6,.9,1.3,2.1,.8,.9,1.6,2.1,.1,.2,1.0,1.6,1.4,0];PUL=((T("s5"),Q1),(Q1,CAI))
else:
    ZE=W("h1",4);LK=W("h4",2)-.02;DI=W("s4",4)-.05;WN=W("s4",7)-.02;AB=W("t1",6)-.15;OJ=W("t2",8)-.05;P2=W("t3",8)+.05;PR=[W("t3",3),P2,P2+.4,W("t3",10)+.05];JO=T("h3",1)+.12
    M(0,ZE,60,56,.6);add(0,golpe(),.6);[add(ZE-.42+i*.1,tick(),1.4) for i in range(5)];add(ZE,apag(),1.9);add(ZE,clunk(),1.7);add(ZE+.05,cruj(1.2,46),.8)
    add(T("h2")-.1,viento(2.0),.4);add(W("h2",4)-.12,zap(.5),.8);add(W("h2",7),cruj(1.0,50),.7);[add(T("h3")-.1+i*.5,lat(),.9) for i in range(2)];add(JO,clunk(),1.9);add(JO,golpe(),1.7);add(JO+.03,cruj(.7,85),1);add(T("h3")-.1,riser(JO-T("h3")+.1),1.4)
    add(T("h3")-.05,whoosh(.4),.9);[add(T("h3")+.1+i*.19,tick(),1.7) for i in range(7)];add(LK,clunk(),2);add(LK,golpe(),1.8);add(LK+.03,metal(.9,120),.9);add(W("h4",3)-.02,whoosh(.4),.8);add(W("h4",6),ding(),.7)
    M(T("s1")-.1,DI,48,52,.7);add(T("s1")-.1,zap(T("s2")-T("s1")),.7);[add(T("s2")+i*1.142,cruj(.35,130),.6) for i in range(3)];add(T("s2"),zap(T("s3")-T("s2")),.45);add(T("s3")-.1,zap(DI-T("s3")+.1),1.0);add(DI,apag(),1.6);add(DI,riser(max(.3,WN-DI)),1.3);add(WN,clunk(),2.1);add(WN,golpe(),1.9);add(WN+.03,metal(1.0,120),1)
    a=W("s5",7)-.1;add(T("s5")-.14,viento(3.6),.4);[add(a+x,apag(),1.0-.1*i) for i,x in enumerate((0,.2,.45,.7,.95))];[add(a+x,clunk(),1) for x in(0,.2,.45,.7,.95)]
    add(T("s6")+.15,puerta(1.0),1.3);add(T("s6")+.15,metal(.9,90),.5);[add(T("s6")+1.1+i*.55,paso(),1) for i in range(4)];add(T("s7")-.1,cruj(2.2,42),.9);add(W("s7",5)-.12,clunk(),1.3)
    [add(T("t1",.45)+i*.08,tick(),1.4) for i in range(5)];add(T("t1",.62),clunk(),1.2);add(T("t1",.62),ding(),.5);add(AB,puerta(.8),1.2)
    add(T("t2")-.1,riser(OJ-T("t2")+.1),1.8);add(OJ,golpe(),2.0);add(OJ,metal(1.3,48),1);add(OJ+.1,cruj(1.6,38),1)
    for x in PR:add(x,boton(),1.5)
    for i in range(3):add(W("t3",5)-.1+i*.42,golpe(),1.0+.3*i)
    add(W("t3",5)-.1,cruj(1.3,42),1);add(W("t3",3),riser(T("q")-W("t3",3)-.2),1.4);[add(T("q")-.1+i*.8,lat(),.9) for i in range(7)]
    P=[0,ZE-.02,ZE+.03,T("h3"),JO,LK-.02,LK+.05,T("s1"),T("s3"),DI,WN,WN+.1,T("s5"),T("s6"),T("s7"),T("t1"),T("t2"),OJ-.03,OJ+.03,T("t3"),T("q")-.15,T("q"),T("B"),D-.4,D];V=[.8,1.0,.3,1.3,1.7,1.6,.6,.7,1.0,1.2,1.7,.6,.9,.8,.8,.6,.9,1.9,.6,1.3,2.0,1.1,1.6,1.5,0];PUL=((T("h2"),LK),(OJ,T("q")))
add(T("A")-.12,whoosh(.5),1);add(T("B")-.12,whoosh(.5),1);add(T("z")+.3,cruj(1.8,45),1);add(T("z")+.35,golpe(),.8);add(D-.55,golpe(),1.3)
t=np.arange(N)/SR;dr=sum(a*np.sin(2*np.pi*f*t+2*np.sin(2*np.pi*.11*t+f)) for f,a in((41.2,.5),(61.7,.3),(82.8,.22),(87.3,.18),(123.6,.1)))+lpf(rng.normal(size=N),200)*.5
assert all(x<y for x,y in zip(P,P[1:])),[(i,round(x,2)) for i,x in enumerate(P)]
dr*=np.interp(t,P,V)
for A_,B_ in PUL:
    u=A_
    while u<B_-.2:
        n,tt=nn(.35);a=int(u*SR);k=(u-A_)/(B_-A_);dr[a:a+n]+=np.sin(2*np.pi*(55*tt-3*np.exp(-tt*25)))*np.exp(-tt*11)*(.6+1.0*k);u+=.85-.4*k
sf.write(f"fx{n_}.wav",(fx[:N]*.5).astype(np.float32),SR);sf.write(f"mu{n_}.wav",(dr*.085).astype(np.float32),SR)
fc="[0]aresample=48000,highpass=f=65,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,apad,asplit[v][k];[1][2]amix=inputs=2:normalize=0[b];[b][k]sidechaincompress=threshold=0.035:ratio=4:attack=8:release=200[b2];[v][b2]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.2,aresample=48000[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i",f"voz{n_}.wav","-i",f"mu{n_}.wav","-i",f"fx{n_}.wav","-filter_complex",fc,"-map","[o]","-ac","2","-t",str(D),f"mix{n_}a.wav"],check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i",f"mix{n_}a.wav","-af","alimiter=limit=0.80:level=disabled",f"mix{n_}.wav"],check=True)
