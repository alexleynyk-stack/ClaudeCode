import numpy as np,json,soundfile as sf,subprocess,sys
SR=48000;rng=np.random.default_rng(3)
def env(n,a,r):e=np.ones(n);A=int(a*SR);R=int(r*SR);e[:A]=np.linspace(0,1,A);e[-R:]*=np.linspace(1,0,R);return e
def lpf(x,fc):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);return np.fft.irfft(X/(1+(f/fc)**4)**.5,len(x))
def snap():
    n=int(.7*SR);t=np.arange(n)/SR;x=rng.normal(size=n)*np.exp(-t*45)*.6
    for f in(410,667,1130,1870):x+=.22*np.sin(2*np.pi*f*t*(1-.05*t))*np.exp(-t*9)
    return x
def clunk():
    n=int(.6*SR);t=np.arange(n)/SR;return .9*np.sin(2*np.pi*(62+50*np.exp(-t*30))*t)*np.exp(-t*11)+lpf(rng.normal(size=n),900)*np.exp(-t*40)*1.2
def whoosh(d=.7):
    n=int(d*SR);t=np.linspace(0,1,n);return lpf(rng.normal(size=n),1500)*np.sin(np.pi*t)**3*.55
def caida(d):
    n=int(d*SR);t=np.linspace(0,1,n);x=lpf(rng.normal(size=n),700)*t**2*.9*env(n,.05,.05);return x
def tick():
    n=int(.12*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*1250*t)*np.exp(-t*60)*.35
def zumb(d):
    n=int(d*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*t)*a for f,a in((100,.12),(200,.07),(300,.03)))*env(n,.15,.1)
def musica(D):
    n=int(D*SR);out=np.zeros(n);ch=[(110,220,261.6,329.6),(87.3,220,261.6,349.2),(130.8,196,261.6,329.6),(98,196,246.9,293.7)];L=8.0
    i=0
    while i*L<D:
        m=int((L+2)*SR);t=np.arange(m)/SR;x=np.zeros(m)
        for f in ch[i%4]:
            for dt in(-.18,.18):x+=np.sin(2*np.pi*(f+dt)*t)+.25*np.sin(4*np.pi*(f+dt)*t)
        x*=env(m,2,2)*.05;a=int(i*L*SR);e=min(n,a+m);out[a:e]+=x[:e-a]
        for j in range(16):
            f=ch[i%4][1+(j*2+j//3)%3]*2;a=int((i*L+j*.5)*SR);m2=int(.45*SR);tt=np.arange(m2)/SR
            if a+m2<n:out[a:a+m2]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*9)*(.055 if j%4==0 else .03)
        i+=1
    return out*env(n,1,3 if D>60 else .6)
def ev(o):
    class N(float):pass
    k={q["k"]:q for q in o["s"]};T=lambda a,f=0:k[a]["t"]+f*k[a]["d"] if a in k else 1e6;n=o["name"];E=[]
    sh="z" in k
    if o["start"]>0:E.append((-.25,whoosh(),.5))
    if n=="hook":E+=[(T("a",.3),caida(T("a",.98)-T("a",.3)),1),(T("a",.98),clunk(),1),(T("f",.1),whoosh(2.4),1.1)]
    if n=="pregunta":E+=[(T("b")+.4+i*.55,tick(),1) for i in range(4)]
    if n=="cables":E+=[(T("d",.45),snap(),.8),(T("e",.3),snap(),.8)]
    if n=="chicago":E+=[(T("b",.8),snap(),.6),(T("d",.62),clunk(),.8)]
    if n=="freno":
        if sh:E+=[(0,zumb(1.1),1),(1.15,clunk(),1),(T("c",.52),zumb(T("e",.35)-T("c",.52)),1),(T("e",.38),clunk(),1.1)]
        else:E+=[(0,zumb(T("c",.1)),.7),(T("c",.13),clunk(),1),(T("c",.72),zumb(T("e",.35)-T("c",.72)),1),(T("e",.38),clunk(),1.1)]
    if n=="contrapeso":
        E+=[(T("a",.45 if sh else .05),snap(),.6),(T("g",.1 if sh else .62),whoosh(1.7),1)]
        if sh:E.append((T("g0")-.1,whoosh(1.4),1))
        E.append((T("h",.45),clunk(),.7))
    if n=="limitador":
        d=k["j"]["d"];E+=[(T("a",.75),snap(),1),(T("e",.2),caida(T("f",.5)-T("e",.2)),.6),(T("f",.5),clunk(),.8),(T("h",.35),clunk(),1.1),(T("j",.34),clunk(),.7),(T("j",.45),clunk(),1)]
    if n=="e1945":E+=[(T("b",.35),whoosh(2.5),1),(T("b",.82),clunk(),1.1)]+[(T("d",.42)+i*.28,snap(),.55) for i in range(6)]+[(T("e",.35),snap(),.9),(T("e",.93),whoosh(1),1)]
    if n=="salto":
        E+=[(T("b",.12),caida(T("b",.8)-T("b",.12)),.9),(T("b",.8),clunk(),1),(T("c",.1),tick(),1)]
        if sh:E.append((T("z",.5),clunk(),1))
    if n=="amotor":E+=[(T("a",.72),clunk(),1.3),(T("a",.72)+.05,caida(1.6),.8),(T("b",.3),tick(),1),(T("b",.8),tick(),1),(T("c",.25),clunk(),1)]
    if n=="amito":E+=[(T("a",.45),whoosh(2),.7),(T("b",.2),clunk(),.9),(T("c",.72),clunk(),.7)]
    if n=="aboton":E+=[(T("a",.75),tick(),1.2),(T("b",.45),whoosh(1.2),.7),(T("d"),whoosh(1.4),1.1)]
    if n=="apresion":E+=[(T("d",.18)-.05,clunk(),1),(T("d",.18),whoosh(2.4),2.2),(T("f"),whoosh(1.6),1.8)]
    if n=="asuelo":E+=[(T("b",.05),zumb(T("b",.6)-T("b",.05)),1)]
    if n=="atubo":E+=[(T("b",.6),clunk(),1.1)]+[(T("c",.3)+i*.14,tick(),1) for i in range(4)]+[(T("d",.5),clunk(),.7)]
    if n=="ahielo":E+=[(T("b",.45)+i*1.1,tick(),.7) for i in range(3)]+[(T("d",.12),whoosh(1.2),1),(T("d",.88),snap(),1.1),(T("e",.72),clunk(),1.4),(T("e",.72)+.05,caida(1.5),.8)]
    if n=="acierre":E+=[(T("b"),whoosh(1.8),1.2)]
    if n=="cierre":E+=[(T("a",.35)+.4*i,tick(),1) for i in range(4)]+[(T("b"),whoosh(1.5),.9)]
    return E
for v in sys.argv[1:]:
    J=json.load(open(v+".json"));N=int(J["dur"]*SR);fx=np.zeros(N+SR*4)
    for o in J["sc"]:
        for t,x,g in ev(o):
            if t is None:continue
            a=max(0,int((o["start"]+t)*SR))
            if a>N:continue
            fx[a:a+len(x)]+=x*g
    fx=fx[:N]*.36;mu=musica(J["dur"])[:N]
    sf.write(f"{v}_fx.wav",fx.astype(np.float32),SR);sf.write(f"{v}_mu.wav",np.pad(mu,(0,N-len(mu))).astype(np.float32),SR)
    fc="[0]aresample=48000,highpass=f=75,equalizer=f=220:t=q:w=1:g=-1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2,loudnorm=I=-15:TP=-2,aresample=48000,asplit[v][k];[1]volume=0.17[m];[m][k]sidechaincompress=threshold=0.03:ratio=3:attack=30:release=400[md];[v][md][2]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.2,aresample=48000[o]"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{v}_voz.wav","-i",f"{v}_mu.wav","-i",f"{v}_fx.wav","-filter_complex",fc,"-map","[o]","-ac","2","-t",str(J["dur"]),f"{v}_mix.wav"],check=True)
    print(v,subprocess.run(f"ffmpeg -hide_banner -i {v}_mix.wav -af ebur128 -f null - 2>&1 | grep -E 'I:|LRA:' | tail -2; for f in voz mu fx; do ffmpeg -hide_banner -i {v}_$f.wav -af volumedetect -f null - 2>&1 | grep mean_volume; done",shell=True,capture_output=True,text=True).stdout)
