import sys,glob,json,re,numpy as np,soundfile as sf,sherpa_onnx as s,librosa,difflib
S=json.load(open(sys.argv[1]));out=sys.argv[2];B="../tts/"
b=glob.glob(B+"sherpa-onnx-supertonic-3*/")[0]
T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=b+"duration_predictor.int8.onnx",text_encoder=b+"text_encoder.int8.onnx",vector_estimator=b+"vector_estimator.int8.onnx",vocoder=b+"vocoder.int8.onnx",tts_json=b+"tts.json",unicode_indexer=b+"unicode_indexer.bin",voice_style=b+"voice.bin"),num_threads=4)))
w=glob.glob(B+"sherpa-onnx-whisper-small.en/")[0]+"small.en-"
R=s.OfflineRecognizer.from_whisper(encoder=w+"encoder.int8.onnx",decoder=w+"decoder.int8.onnx",tokens=w+"tokens.txt",language="en",num_threads=4)
def oye(x,sr):
    y=librosa.resample(x,orig_sr=sr,target_sr=16000);st=R.create_stream();st.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),y,np.zeros(8000,np.float32)]));R.decode_stream(st);return st.result.text
nz=lambda t:re.sub(r"[^a-z' ]","",t.lower().replace("’","'")).split()
au=[];pos=0;J=[]
for q in S["lines"]:
    best=None
    for tr in range(3):
        g=s.GenerationConfig();g.sid=S.get("sid",9);g.speed=q.get("v",1.0);g.num_steps=24;g.silence_scale=.2;g.extra={"lang":"en"}
        a=T.generate(q["t"],g);x=np.array(a.samples,dtype=np.float32);SR=a.sample_rate;h=oye(x,SR)
        r=difflib.SequenceMatcher(None,nz(q["t"]),nz(h)).ratio()
        if best is None or r>best[0]:best=(r,x,h)
        if r==1:break
    r,x,h=best;print(q["k"],round(r,2),"|",h);i=np.flatnonzero(np.abs(x)>.01);x=x[max(0,i[0]-900):i[-1]+2500];x*=.0+.1/np.sqrt(np.mean(x**2));n=len(x);x[-900:]*=np.linspace(1,0,900)
    if not au:au.append(np.zeros(int(.12*SR),np.float32));pos=len(au[0])
    ws=q["t"].split();ln=np.array([len(re.sub(r"\W","",c))+1.2+(1.5 if c[-1] in",." else 0) for c in ws],float);u=np.concatenate([[0],np.cumsum(ln)/ln.sum()])
    J.append(dict(k=q["k"],t=round(pos/SR,3),d=round(n/SR,3),w=[[c,round((pos+u[j]*n)/SR,3)] for j,c in enumerate(ws)]))
    gp=int(q.get("g",.25)*SR);au+=[x,np.zeros(gp,np.float32)];pos+=n+gp
sf.write(out+".wav",np.concatenate(au),SR);json.dump(dict(dur=pos/SR,s=J),open(out+".json","w"));print(pos/SR,[(q["k"],q["t"],q["d"]) for q in J])
