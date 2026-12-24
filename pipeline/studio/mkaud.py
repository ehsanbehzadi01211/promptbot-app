import numpy as np,soundfile as sf,soxr,json
SR=48000;rng=np.random.default_rng(3)
def L(p): a,s=sf.read(p);a=a.mean(1) if a.ndim>1 else a;a=soxr.resample(a,s,SR);return a/np.abs(a).max()
def add(b,s,t): i=int(t*SR);j=min(len(b),i+len(s));b[i:j]+=s[:j-i]
mid=lambda m:440*2**((m-69)/12)
G='/home/claude/rm7/media/gtts/'
# 18: narration + low strings/timpani
D=22.6;b=np.zeros(int(D*SR));add(b,L(G+'demo18_vo.wav')*.9,3.2);m=np.zeros_like(b)
def pad(ns,d,a=.03):
    x=np.arange(int(d*SR))/SR;e=np.minimum(1,x/.35)*np.minimum(1,(d-x)/.5);return sum(np.sin(2*np.pi*mid(n)*x)+.35*np.sin(4*np.pi*mid(n)*x+.6)+.3*np.sin(2*np.pi*mid(n)*1.004*x) for n in ns)*e*a
def drum(a=.35,f=70): x=np.arange(int(.9*SR))/SR;return np.sin(2*np.pi*(f*x+18*np.exp(-x*20)/20))*np.exp(-x*5)*a
def pluck(n,a=.1,r=.25): x=np.arange(int(.5*SR))/SR;return (np.sin(2*np.pi*mid(n)*x)+.4*np.sin(4*np.pi*mid(n)*x))*np.exp(-x/r)*a
for i in range(3): add(m,pluck([72,76,79][i],.16),.9+i*.65)
for t,c in [(3.0,[45,52,57]),(6.8,[43,50,55]),(10.4,[41,48,53]),(14.0,[43,50,55]),(16.7,[48,55,60,64])]: add(m,pad(c,3.9 if t<16 else 5.8),t);add(m,drum(),t)
for k in range(24): add(m,pluck([57,60,64,69][k%4],.05,.1),3.1+k*.15)      # running
for k in range(5): add(m,pluck([48,43][k%2],.12,.2),7.1+k*.62)               # tortoise steps
for k in range(4): add(m,pluck([48,43][k%2],.12,.2),14.1+k*.62)
for i,n in enumerate([72,76,79,84]): add(m,pluck(n,.16,.4),19.3+i*.13)
b=b+m;sf.write('d18.wav',b/np.abs(b).max()*.9,SR)
# 19
D=17.4;b=np.zeros(int(D*SR));n=int(3.9*SR);w=rng.standard_normal(n);W=np.fft.rfft(w);f=np.fft.rfftfreq(n,1/SR);W*=np.clip(f/900,0,1)*np.exp(-f/6500);r=np.fft.irfft(W,n);r/=np.abs(r).max();e=np.minimum(1,np.arange(n)/(.5*SR))*np.minimum(1,(n-np.arange(n))/(.6*SR));add(b,r*e*.42,1.2)
for _ in range(260): x=np.arange(500)/SR;add(b,np.sin(2*np.pi*rng.uniform(1800,4200)*x)*np.exp(-x*900)*rng.uniform(.02,.09),1.5+rng.uniform(0,3.1))
k=int(2.4*SR);t=rng.standard_normal(k);T=np.fft.rfft(t);f=np.fft.rfftfreq(k,1/SR);T*=np.exp(-f/130)*np.clip(f/30,0,1);t=np.fft.irfft(T,k);t/=np.abs(t).max();x=np.arange(k)/SR;add(b,t*np.minimum(1,x/.03)*np.exp(-x*1.5)*(1+.5*np.sin(x*21))*.75,2.35)
add(b,L(G+'demo19_vo.wav')*.85,6.0)
sq=lambda n,d,a: (lambda x:np.sign(np.sin(2*np.pi*mid(n)*x))*np.exp(-x*5)*np.minimum(1,x/.004)*a)(np.arange(int(d*SR))/SR)
B=60/150/2;mel=[72,76,79,84,79,76,81,79, 77,81,84,81,79,76,74,79, 72,76,79,84,88,84,79,84]
for i,q in enumerate(mel):
    t=12.6+i*B;add(b,sq(q,B*1.6,.13),t);add(b,sq([48,55][i%2],B,.09),t)
    if i%2==0:add(b,drum(.4,60)[:int(.18*SR)],t)
    else: add(b,rng.standard_normal(1400)*np.exp(-np.arange(1400)/260)*.09,t)
add(b,sq(84,.7,.16),12.6+24*B)
for i in (0,4.75,11.35): 
    for j in range(9): x=np.arange(500)/SR;add(b,rng.standard_normal(500)*np.exp(-x*700)*.035,i+.15+j*.09)
b=np.tanh(b*1.1);sf.write('d19.wav',b/np.abs(b).max()*.9,SR)
b/=np.abs(b).max();json.dump([round(float(np.abs(b[i:i+SR//60]).max()),3) for i in range(0,len(b),SR//60)],open('d19env.json','w'))
