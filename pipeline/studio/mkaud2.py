import numpy as np,soundfile as sf
SR=48000;rng=np.random.default_rng(5);mid=lambda m:440*2**((m-69)/12)
def add(b,s,t): i=int(t*SR);s=s[:max(0,len(b)-i)];b[i:i+len(s)]+=s
X=lambda d:np.arange(int(d*SR))/SR
kick=lambda a=.6:(lambda x:np.sin(2*np.pi*(52*x+6*(1-np.exp(-x*32))))*np.exp(-x*9)*a)(X(.35))
def hat(a=.07,d=.05): n=rng.standard_normal(int(d*SR));return np.diff(n,prepend=0)*np.exp(-X(d)[:len(n)]*70)*a
def clap(a=.3): n=rng.standard_normal(int(.2*SR));n=n-np.convolve(n,np.ones(24)/24,'same');return n*np.exp(-X(.2)*24)*a
def saw(n,d,a,lp=.25): x=X(d);f=mid(n);w=sum(np.sin(2*np.pi*f*k*x)/k*np.exp(-k*lp*(1+x*4)) for k in range(1,9));return w*np.minimum(1,x/.005)*np.minimum(1,(d-x)/.02)*a
def pad(ns,d,a): x=X(d);return sum(np.sin(2*np.pi*mid(n)*x)+.4*np.sin(2*np.pi*mid(n)*2.003*x) for n in ns)*np.minimum(1,x/.3)*np.minimum(1,(d-x)/.4)*a
def bell(n,a=.2,d=1.6): x=X(d);return sum(np.sin(2*np.pi*mid(n)*r*x)*np.exp(-x*k)*g for r,k,g in((1,3,1),(2.76,5,.5),(5.4,9,.25)))*a
def whoosh(d=.6,a=.3): n=int(d*SR);w=rng.standard_normal(n);y=np.zeros(n);z=0.
    # moving average by blocks, brighter toward the middle
def whoosh(d=.6,a=.3):
    n=int(d*SR);w=rng.standard_normal(n);lo=np.convolve(w,np.ones(40)/40,'same')*4;hi=np.convolve(w,np.ones(6)/6,'same');k=np.sin(np.linspace(0,np.pi,n))**2;return (lo*(1-k)+hi*k)*k*a
def key(b,t0,n,dt): 
    for j in range(n): add(b,rng.standard_normal(500)*np.exp(-X(500/SR)*700)*.05,t0+j*dt)
def save(b,p): b=np.tanh(b*1.15);sf.write(p,b/np.abs(b).max()*.88,SR);print(p,len(b)/SR)
# 21: 120 bpm, film starts at 3.0
b=np.zeros(int(17.4*SR));key(b,.18,5,.1)
for i in range(3): add(b,saw([72,76,81][i],.14,.1),.95+i*.5)
add(b,whoosh(.7,.4),2.4)
for i in range(3): add(b,kick(.9),3+i*.5);add(b,clap(.35),3+i*.5);[add(b,saw(n,.3,.12),3+i*.5) for n in ([45,57],[44,56],[43,55,62])[i]]
for i,n in enumerate([62,61,60,59]): add(b,saw(n,.42 if i<3 else .7,.11,.5),4.5+i*.25)       # sad trombone
add(b,kick(1),5.5);add(b,clap(.4),5.5);[add(b,saw(n,.45,.1),5.5) for n in(48,55,60,64)];add(b,whoosh(.5,.35),6.1)
pr=[(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[59,62,67])]
def groove(t0,t1):
    n=int(round((t1-t0)/.25))
    for i in range(n):
        t=t0+i*.25;c=pr[int((t-6.5)//1)%4]
        if i%2==0: add(b,kick(.6),t)
        if i%4==2: add(b,clap(.22),t)
        add(b,hat(),t+.125);add(b,saw(c[0]-(0 if i%2 else 12),.2,.17,.35),t);add(b,saw(c[1][i%3]+12,.13,.07),t+(.125 if i%3 else 0))
        if i%2: [add(b,saw(n_,.12,.045),t) for n_ in c[1]]
groove(6.5,10.25)
for i in range(16): add(b,hat(.05+.012*i,.03),8.3+i*.12)                                  # ticking
add(b,saw(84,.08,.18),7.45);add(b,bell(88,.45),10.5);add(b,bell(91,.35),10.62);add(b,kick(1),10.5)
groove(10.75,12.5)
for i in range(3): add(b,kick(1),12.5+i*.5);add(b,clap(.4),12.5+i*.5);[add(b,saw(n,.45,.09),12.5+i*.5) for n in ([53,57,60,65],[55,59,62,67],[57,60,64,69])[i]]
add(b,saw(81,.09,.1),14.05);add(b,saw(79,.12,.1),14.17)
groove(15,16.5);[add(b,bell(n,.16),16+j*.09) for j,n in enumerate((72,76,79,84))];add(b,pad([48,55,64,72],1.4,.06),16);save(b,'d21.wav')
# 22: cinematic, cuts 2.8 6.9 11 14.6
b=np.zeros(int(17.4*SR))
for i in range(3): add(b,whoosh(.35,.3),.2+i*.45);add(b,kick(.5),.55+i*.45);add(b,saw([67,71,74][i],.18,.1),.55+i*.45)
for t in (2.8,6.9,11,14.6): add(b,whoosh(.8,.5),t-.5);add(b,kick(1.1),t)
for t,c in((2.8,[45,57,60,64]),(4.85,[41,53,57,60]),(6.9,[48,60,64,67]),(8.95,[43,55,59,62]),(11,[45,52,57]),(12.8,[41,53,57,64]),(14.6,[48,60,64,67,72])): add(b,pad(c,2.3 if t<14 else 2.7,.045),t)
B=.5125
for i in range(8): add(b,kick(.45),2.8+i*B);add(b,hat(.06),2.8+(i+.5)*B)
for i in range(16): add(b,saw([69,72,76,81][i%4],.16,.06,.4),2.8+i*B/2)
for i in range(8): add(b,saw([57,60,64,69,72,76,81,84][i],.2,.07),3.35+i*.13)              # layers rise
for i in range(8): add(b,kick(.5),6.9+i*B);add(b,clap(.18),6.9+(i+.5)*B) if i%2 else None;add(b,hat(.07),6.9+(i+.5)*B)
for i in range(9): add(b,whoosh(.3,.22),7.2+i*.13);add(b,saw([60,64,67,72,76,79,84,88,91][i],.12,.09),7.62+i*.13)
for i in range(12): add(b,saw([60,67,72,76][i%4]+(0 if i<6 else -1),.16,.05,.4),8.9+i*.17)
add(b,bell(84,.2),9.35);x=X(.3);add(b,np.sign(np.sin(2*np.pi*50*x))*.05*(rng.random(len(x))>.4),11.08);add(b,kick(.8),11.36)
for i in range(9): add(b,bell([76,72,69,81,76,72,84,81,76][i],.09,1.2),11.6+i*.32)
for i in range(5): add(b,bell([72,76,79,84,88][i],.13),14.95+i*.11)
save(b,'d22.wav')
# 20: narration + soft bed + chalk ticks
if __name__=='__main__':
    import json
    v,sr=sf.read('/home/claude/rm7/media/en_demo20.wav');v=v.mean(1) if v.ndim>1 else v
    import soxr;v=soxr.resample(v,sr,SR);b=np.zeros(int(17.0*SR));key(b,.12,11,.09)
    for i in range(3): add(b,bell(76+i*3,.13,.8),1.3+i*.38)
    m=np.zeros_like(b);pr=[(48,[60,64,67]),(45,[57,60,64]),(41,[57,60,65]),(43,[59,62,67])]
    for i in range(28): add(m,bell(pr[i//8%4][1][[0,1,2,1][i%4]]+12,.045,.7),3+i*.48)
    for w in json.load(open('w20.json')):                                                     # chalk scratches
        if w[0].lower().strip('.,') in ('sunlight','white','hides','color','air','blue','bounces','red','reaches','everywhere','and','sky'):
            n=rng.standard_normal(int(.28*SR));n=np.diff(np.convolve(n,np.ones(3)/3,'same'),prepend=0);add(m,n*(.5+.5*np.sign(np.sin(X(.28)*160)))*np.sin(np.linspace(0,np.pi,len(n)))*.03,3+w[1])
    add(m,bell(84,.12),16.0);add(m,bell(88,.1),16.12);b+=m;add(b,v/np.abs(v).max()*.85,3.0);save(b,'d20.wav')
