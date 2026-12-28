from cizgi import *
Y=1440
def paket(c):kutu(c,-46,-80,92,80,8,(.85,.62,.38),7);cizgi(c,[(0,-76),(0,-46)],12,(.65,.44,.25));kutu(c,-24,-38,48,24,5,BEYAZ,4)
def takvim(c,t):
    def g(c,w,h):
        kutu(c,-w,-h,2*w,h,18,BEYAZ);yol(c,-w,-h,2*w,64,18);fs(c,KR,8);orta(c,"OCAK",0,-h+48,44,BEYAZ);orta(c,"12",0,-h+166,112,CK);orta(c,"2027",0,-16,34,(.4,.42,.46))
    karakter(c,t,g,112,330,KR,"rahat",(-.7,0),(1,.2),0,AM,.30,.5)
def eski(c,t,tur,bak,kol,plaj=0,canli=1):
    def u(c):
        for s in(-1,1):pass
    karakter(c,t,g_sunucu((.62,.60,.52),t,canli,"2016"),128,430,GRI,tur,bak,kol,0,(.45,.30,.20),.70,1.15,0,1,u)
    biyik(c,0,-60-430*.70+36,.95,(.93,.93,.90))
    if plaj:gozluk(c,0,-60-430*.70,1.22)
def yeni(c,t,tur,kol,yu=0):karakter(c,t,g_sunucu(YESIL,t,1,"YENİ"),118,400,YESIL,tur,(-.3,0),kol,yu,AM,.70,1.1)
def plaj(c,t):
    c.set_source_rgb(.13,.42,.58);c.paint();circ(c,860,760,100,CK);circ(c,860,760,92,(1,.86,.35))
    c.rectangle(-20,1130,1120,300);fs(c,(.20,.55,.75),9)
    for i in range(9):c.new_sub_path();c.arc((i*150+t*40)%1250-60,1190+(i%3)*50,30,math.pi,0);c.set_source_rgb(*BEYAZ);c.set_line_width(7);c.stroke()
    c.rectangle(-20,1340,1120,700);fs(c,(.96,.84,.60),9)
def sahne(c,t):
    if t<10.3:
        sunucu_odasi(c,t)
        g=io((t-8.6)/1.1)
        tur="mutlu" if t<3.2 else "saskin" if t<4.2 else "ezik" if t<7.4 else "rahat"
        # paketler gelir, 12 Ocak'tan sonra gelmez
        for i in range(5):
            t0=.5+i*.75;v=(t-t0)/.6
            if t0<3.2 and 0<v<1.0:c.save();c.translate(1120-(1120-470)*v,880-190*math.sin(math.pi*v)+60*v);c.rotate(-v*3);paket(c);c.restore()
        ye=sum(math.exp(-9*(t-a))*math.cos(20*(t-a)) for a in (1.1,1.85,2.6,3.35) if t>a and a<3.8)
        yur=t*13 if 0<g<1 else 0
        ez(c,340-700*g,Y,1+.10*ye,1-.10*ye,0,eski,t,tur,(.8,0) if t<7.4 else (.5,0),(.2,.9 if t<3.2 else -.2 if t<7.4 else .9),0,t<5.5)
        if t>3.25 and g<1:
            dy,sx,sy=zipla(t,3.7,yuk=1300);ez(c,790+500*io((t-7.2)/.5),Y+10+dy,sx,sy,0,takvim,t)
        if t>4.4 and t<7.4:
            for i in range(2):
                u=(t*1.3+i*.5)%1;c.save();c.translate(200+i*290,960+u*90);c.move_to(0,-20);c.curve_to(20,8,14,24,0,24);c.curve_to(-14,24,-20,8,0,-20);fs(c,(.55,.8,.95),6);c.restore()
        if t>7.5:
            n=eo((t-7.5)/.8);x=1300-520*n-200*io((t-9)/.7);ez(c,x,Y,1,1,0,yeni,t,"mutlu" if t>8.2 else "normal",(1 if 8.2<t<9.2 else 0,.3),t*13 if t<8.1 or 9<t<9.6 else 0)
    else:
        plaj(c,t)
        # şemsiye
        c.save();c.translate(250,1440);c.rotate(-.12);cizgi(c,[(0,0),(0,-640)],22,CK);cizgi(c,[(0,0),(0,-640)],10,BEYAZ)
        for i in range(4):
            c.move_to(0,-740);c.curve_to(-250+i*125,-700,-250+i*125,-600,-250+i*125,-560);c.line_to(-125+i*125,-560);c.curve_to(-125+i*125,-600,-125+i*125,-700,0,-740);c.close_path();fs(c,(KR,BEYAZ)[i%2],7)
        c.restore()
        e=1+.02*math.sin(t*4)
        ez(c,560,1500,1/e,e,.05*math.sin(t*2),eski,t,"rahat",(0,0),(.3,.75),1)
        c.save();c.translate(742,1130);kutu(c,-30,-10,60,86,12,TURUNCU,7);cizgi(c,[(8,-10),(26,-60)],9,KR);c.restore()
    yazilar(c,t,[(.15,["Windows Server","2016 iş başında."],108),(3.6,["12 Ocak'ta","desteği bitiyor."]),(5.6,["Ücretsiz güvenlik","güncellemesi yok."],104),(7.6,["Yerine","yenisi geçsin."]),(10.4,["O da","emekli olsun."])],13)
calistir(sahne,13,[3.7],efekt=[(.55,"dus"),(1.1,"boing"),(1.3,"dus"),(1.85,"boing"),(2.6,"boing"),(3.7,"boing"),(7.5,"vin"),(8.3,"pop"),(10.3,"pop")],anlar=[.8,1.95,3.75,5,6.6,8.4,9.3,10.8,12,16],
    ipucu=dict(baslik=["Geçişten önce","üç adım."],madde=["Sunucudaki işleri listeleyin","Uygulama uyumunu sorun","Yedeği alın ve deneyin"],anlatan=(lambda t:g_sunucu(YESIL,t,1,""),104,290,YESIL,.70,1.0),dinleyen=(lambda t:g_laptop(),118,190,GRI,.60,1.0),renk=(.15,.22,.36)))
