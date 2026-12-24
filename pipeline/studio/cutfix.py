import json,re,difflib,os,numpy as np,soundfile as sf
F=json.load(open('lines/fix.json'));RM='/home/claude/rm7'
a,sr=sf.read(f'{RM}/media/gtts/fix_numbers.wav');a=a.mean(1) if a.ndim>1 else a
W=json.load(open(f'{RM}/transcripts/gtts/fix_numbers.wav.json'));E={'L':[('c',f[2],f[3]) for f in F]}
src=open('build_ep.py').read();exec(src[src.index("def N(s)"):src.index("for _k,_v in")]);cuts.append(len(a)/sr)
os.makedirs('fix',exist_ok=True)
for i,(n,k,t,e) in enumerate(F):
    x=a[int(cuts[i]*sr):int(cuts[i+1]*sr)];nz=np.where(np.abs(x)>.012)[0];x=x[max(0,nz[0]-int(.05*sr)):nz[-1]+int(.12*sr)].copy();m=int(.008*sr);x[:m]*=np.linspace(0,1,m);x[-m:]*=np.linspace(1,0,m)
    ref=sf.read(f"{RM}/media/gtts/e{n}_dialog.wav")[0];ref=ref.mean(1) if ref.ndim>1 else ref;g=lambda v:np.sqrt(np.mean(v[np.abs(v)>.03]**2));x*=g(ref)/g(x)
    sf.write(f'fix/{n}_{k}.wav',x,sr);hs=' '.join(w for w,s,e_,p in W if cuts[i]<=(s+e_)/2<cuts[i+1]);print(n,k,round(len(x)/sr,2),round(difflib.SequenceMatcher(None,N(t),N(hs),False).ratio(),2),hs)
