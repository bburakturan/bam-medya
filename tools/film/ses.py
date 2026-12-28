import numpy as np, wave
R=44100;rng=np.random.default_rng(4)
L=None
def add(t,s,g):i=int(t*R);L[i:i+len(s)]+=s[:len(L)-i]*g
T=lambda d:np.arange(int(R*d))/R
def pl(f,d=.9):t=T(d);return (np.sin(2*np.pi*f*t)*np.exp(-5*t)+.35*np.sin(8*np.pi*f*t)*np.exp(-16*t))*np.minimum(1,t/.003)
def bass(f,d=.45):t=T(d);return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*np.exp(-5*t)*np.minimum(1,t/.006)
def kick():t=T(.3);return np.sin(2*np.pi*(48*t+5*(1-np.exp(-28*t))))*np.exp(-13*t)
def nz(d,k,a):
    x=rng.standard_normal(int(R*d));x=np.convolve(x,np.ones(k)/k,'same')*np.sqrt(k);return x*np.exp(-a*T(d))
def thud():return kick()*1.1+np.pad(nz(.09,14,45),(0,int(R*.3)-int(R*.09)))*.35
m=lambda n:440*2**((n-69)/12)
ch=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)]
def efektler(l):
    """çizgi film sesleri: (an, 'boing'|'pop'|'vin'|'dus'|'tik')"""
    for t0,k in l:
        if k=="boing":t=T(.38);add(t0,np.sin(2*np.pi*(190*t+240*t*t+7*np.sin(2*np.pi*13*t)/13))*np.exp(-6*t)*np.minimum(1,t/.005),.3)
        elif k=="pop":t=T(.09);add(t0,np.sin(2*np.pi*(420*t+3800*t*t))*np.exp(-28*t),.4)
        elif k=="vin":t=T(1.0);w=np.sin(np.pi*t);add(t0,np.sin(2*np.pi*(260*t+420*t*t))*w,.13);n=nz(1.0,18,0);add(t0,n*w**2,.13)
        elif k=="dus":t=T(.35);add(t0,np.sin(2*np.pi*(900*t-900*t*t))*np.sin(np.pi*t/.35),.14)
        elif k=="tik":add(t0,pl(m(84),.15),.16)
def yaz(yol,D,e,vurus,ritim,efekt=()):
    """ritim: davulun girdiği an; vurus: ağır nesnelerin yere değdiği anlar"""
    global L
    N=int(R*D);L=np.zeros(N+R*4)
    for b in range(40):
        c=ch[b%4];t0=1+2*b
        if t0>e-.4:break
        full=t0>=ritim
        for i,k in enumerate([1,2,3,2,1,3,2,3]):
            if t0+i*.25<e and (full or i%4==0):add(t0+i*.25,pl(m(c[k]+12)),.15)
        if full:
            for i in(0,.75,1,1.5):
                if t0+i<e:add(t0+i,bass(m(c[0])),.24)
            for i in(0,.5,1,1.5):
                if t0+i<e:add(t0+i,kick(),.32);add(t0+i+.25,nz(.05,1,90),.035)
    for t in vurus:add(t,thud(),.6)
    efektler(efekt)
    s=nz(1.0,40,0);add(e-.05,s*np.sin(np.pi*np.arange(len(s))/len(s))**2,.22)
    for n in(45,57,64,69,72,76):add(e+.55,pl(m(n),3),.2)
    add(e+.55,thud(),.5)
    x=L[:N].copy();x[-R:]*=np.linspace(1,0,R);x=np.tanh(x*1.3);x*=.85/abs(x).max()
    w=wave.open(yol,"wb");w.setparams((1,2,R,N,"NONE",""));w.writeframes((x*32767).astype("<i2").tobytes())
