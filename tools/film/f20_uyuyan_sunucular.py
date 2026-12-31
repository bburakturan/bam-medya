from cizgi import *
Y=1440
RK=[GOK,YESIL,MOR,TURUNCU,KR]
def g_sayac(t,hiz):
    def f(c,w,h):
        kutu(c,-w,-h,2*w,h,30,(.93,.92,.86));kutu(c,-w+22,-h+20,2*w-44,54,8,(.12,.14,.18),5)
        orta(c,"%05d"%(int(4000+hiz)%100000),0,-h+62,42,AM)
    return f
def g_buyuk(t,dolu):
    def f(c,w,h):
        kutu(c,-w,-h,2*w,h,24,(.20,.24,.32),10)
        for i in range(5):
            y=-h+215+i*76;kutu(c,-w+24,y,2*w-48,64,10,(.10,.13,.19),5)
            if dolu>i:kutu(c,-w+30,y+6,2*w-60,52,8,RK[i],4);yuz(c,-w+88,y+30,.42,"mutlu",(0,0),t);[circ(c,w-50-k*28,y+32,8,YESIL if math.sin(t*10+k*2+i)>-.3 else BEYAZ) for k in range(3)]
    return f
def sahne(c,t):
    sunucu_odasi(c,t);B=6.2
    J=[7.0,7.5,8.0,8.5,9.0];dolu=sum(t>a+.5 for a in J);son=t>9.7
    # sayaç: duvarda, hızla döner, fatura basar
    yor=3.0<t<B+3.2
    hz=t*30 if t<3 else 90+(t-3)*900 if t<9.2 else 5670+(t-9.2)*30
    c.save();c.translate(540-355*io(cl((t-B+.4)/.45))+(8*math.sin(t*48) if yor else 0),900);
    if t<B-.1 or 1:
        c.scale(.92,.92);karakter(c,t,g_sayac(t,hz),130,250,GRI,"normal" if t<3 else "saskin" if t<4.4 else "ezik" if t<9.2 else "rahat",(0,.6) if t<9.2 else (0,0),(1,1) if yor else (-.3,-.3),0,KR,.42,1.0,0,0)
    c.restore()
    if yor:
        for i in range(12):
            t0=3.2+i*.42;u=t-t0
            if 0<u<1.5 and t0<8.8:
                x=540-355*io(cl((t0-B+.4)/.45))+(120+(i*71)%200)*u*(1 if i%2 else -1)*1.3;y=780-240*u+520*u*u
                c.save();c.translate(x,y);c.rotate(.5*math.sin(u*5+i));kutu(c,-36,-46,72,92,5,BEYAZ,6);cizgi(c,[(-20,-24),(20,-24)],7,KR)
                for k in range(3):cizgi(c,[(-20,-4+k*16),(20 if k<2 else 6,-4+k*16)],5,GRI)
                c.restore()
    # büyük sunucu
    if t>B-.5:
        dy,sx,sy=zipla(t,B,yuk=1500);yut=max([0]+[math.sin(math.pi*cl((t-a-.45)/.3)) for a in J])
        th=abs(math.sin((t-9.7)*7))*36 if son else 0
        ez(c,540,Y+dy-th,sx*(1+.05*yut),sy*(1-.04*yut),0,karakter,t,g_buyuk(t,dolu),190,610,(.20,.24,.32),"normal" if t<7 else "mutlu" if yut>.1 or son else "normal",(math.sin(t*3)*.6,0),(1,1) if son else (.3,.3),0,AM,.84,.82)
    # küçük sunucular
    X=[110,325,540,755,970];S=[85,215,None,865,995]
    for i in range(5):
        a=J[[0,3,1,4,2].index(i)] if 0 else J[i]
        sars=math.sin(math.pi*cl((t-B)/.45))*120*(t>B)
        sx=1;x=X[i]
        if i==2:
            tx=300
        else:tx=S[i]
        kay=io(cl((t-B+.45)/.4));x=X[i]+(tx-X[i])*kay
        if i==1:x=X[i]+(170-X[i])*kay
        if i==0:x=X[i]+(50-X[i])*kay
        if i==2:x=X[i]+(300-X[i])*kay
        if i==3:x=X[i]+(800-X[i])*kay
        if i==4:x=X[i]+(960-X[i])*kay
        o=1-.27*kay;y=Y-sars+(30 if i%2 and kay>0 else 0)
        u=cl((t-a)/.5)
        if u>=1:continue
        nef=1+.03*math.sin(t*2.6+i)
        tur="uykulu" if t<B-.4 else "saskin" if t<a else "mutlu"
        if u>0:
            hx,hy=540,Y-430+i*62;x0=x;x=x0+(hx-x0)*u;y=y+(hy-y)*u-420*math.sin(math.pi*u);o*=1-.65*u
        c.save();c.translate(x,y);c.rotate(u*6.28*(1 if i<3 else -1)+(.05*math.sin(t*1.6+i) if t<B-.4 else 0));c.scale(nef*o,o/nef)
        karakter(c,t,g_sunucu(RK[i],t),82,300,RK[i],tur,(0,0) if t<B else (.8 if x<540 else -.8,0),(-.7,-.7) if t<B-.4 else (.8,.8),0,(.3,.25,.35),.66,1.0)
        if t<B-.4:   # uyku takkesi
            c.save();c.translate(0,-352);c.move_to(-60,0);c.curve_to(-40,-80,20,-100,86,-44);c.curve_to(40,-60,50,-20,60,0);c.close_path();fs(c,(.55,.65,.90),7);kutu(c,-68,-14,136,28,13,BEYAZ,6);circ(c,88,-42,18,CK);circ(c,88,-42,13,BEYAZ);c.restore()
        c.restore()
        if t<B-.4:
            for k in range(2):
                v=(t*.55+k/2+i*.17)%1;orta(c,"z",x+62+36*v,1060-90*v,30+30*v,BEYAZ)
    patla(c,t,B,540,1200,360,14)
    if son:konfeti(c,t,9.7,34)
    yazilar(c,t,[(.15,["Beş sunucu var,","beşi de uyuyor."]),(3.0,["Elektrik sayacı","hiç uyumuyor."]),(6.2,["Tek sunucuda","toplayalım."]),(9.4,["Aynı işler,","tek sunucu."])],12)
calistir(sahne,12,[3.0,6.2],efekt=[(3.0,"tik"),(3.4,"tik"),(3.8,"tik"),(4.2,"tik"),(4.6,"tik"),(5.0,"tik"),(5.4,"tik"),(6.2,"boing"),(7.0,"pop"),(7.45,"boing"),(7.95,"boing"),(8.45,"boing"),(8.95,"boing"),(9.45,"boing"),(9.7,"pop"),(9.9,"pop")],anlar=[.9,2.4,3.8,5.3,6.3,6.8,7.7,8.7,10.6,15],
    ipucu=dict(baslik=["Sanallaştırmayı","biz kuralım."],madde=["Lenovo, Dell, HP sunucu","Sanallaştırma kurulumu","Windows Server lisansı"],anlatan=(lambda t:g_sunucu(GOK,t),112,310,GOK,.66,1.0),dinleyen=(lambda t:g_sayac(t,t*30),105,230,GRI,.42,1.0),renk=(.15,.22,.36)))
