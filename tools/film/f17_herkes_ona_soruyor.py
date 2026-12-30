from cizgi import *
Y=1420
def g_yazici(t,kagit):
    def f(c,w,h):
        kutu(c,-w*.62,-h-44,w*1.24,60,8,BEYAZ,7)
        kutu(c,-w,-h,2*w,h,22,GRI);kutu(c,-w+22,-34,2*w-44,18,8,KOYUG,5);circ(c,w-28,-h+26,8,KR if kagit and t%.4<.2 else YESIL)
    return f
def g_destek(c,w,h):
    kutu(c,-w,-h,2*w,h,46,GOK);kutu(c,-w+24,-66,2*w-48,42,10,BEYAZ,5);orta(c,"DESTEK",0,-34,30,CK)
    c.new_sub_path();c.arc(0,-h*.70,w+8,math.pi*1.06,math.pi*1.94);c.set_line_width(24);c.set_source_rgb(*CK);c.stroke_preserve();c.set_line_width(10);c.set_source_rgb(*AM);c.stroke()
    for s in(-1,1):elips(c,s*(w+4),-h*.62,20,32,AM,7)
    cizgi(c,[(w+4,-h*.5),(w-8,-h*.36),(w-46,-h*.33)],9,CK);circ(c,w-48,-h*.33,10,CK)
def balon(c,x,y,k,s,yan=1):
    if k<=0:return
    k=max(back(k),.01);c.save();c.translate(x,y);c.scale(k,k)
    font(c,40);w=c.text_extents(s)[4]/2+30
    c.move_to(yan*18,30);c.line_to(yan*30,74);c.line_to(yan*58,30);c.close_path();fs(c,BEYAZ,7);kutu(c,-w,-42,2*w,80,30,BEYAZ,7);rr(c,min(yan*20,yan*56),20,36,14,2,BEYAZ);orta(c,s,0,14,40,CK);c.restore()
def sahne(c,t):
    ofis(c,t);son=t>9.4
    hop=abs(math.sin((t-9.5)*6))*22 if t>9.5 else 0
    ruh="merak" if t<1.9 else "yorgun" if t<7.3 else "saskin" if t<8.2 else "merak" if t<9.4 else "mutlu"
    # bakış: kim seslenirse ona
    bak=(0,.9)
    for a,b in((1.9,(-.9,.6)),(3.0,(.9,.6)),(4.1,(-.8,-.5)),(5.0,(math.sin(t*11)*.9,.2)),(7.3,(0,.9))):
        if t>a:bak=b
    bas=math.sin(t*22)*9 if 5.0<t<7.2 else 0
    c.save();c.translate(540+bas,815-hop+4*math.sin(t*2.5));insan(c,t,ruh,bak,0,max(0,1-abs(t-7.4)/.3)+hop/40)
    if 2.2<t<7.3:
        for i in range(2):
            u=(t*1.5+i*.5)%1;c.save();c.translate(-134+i*268,-60+u*90);c.move_to(0,-20);c.curve_to(20,8,14,24,0,24);c.curve_to(-14,24,-20,8,0,-20);fs(c,(.55,.8,.95),6);c.restore()
    c.restore()
    for s in(-1,1):uzuv(c,(540+s*205,1055-hop),(540+s*335,1250),(540+s*225,1402),50,KR)
    masa(c,Y)
    for s in(-1,1):elips(c,540+s*225,1402,37,30,TEN,8)
    bag=1 if 5.0<t<7.2 else 0;zz=abs(math.sin(t*15))*26*bag
    th=abs(math.sin((t-9.5)*7))*44 if t>9.5 else 0
    tur=lambda a:"mutlu" if t>9.0 else "saskin" if t>a and t<5.0 else "kizgin" if 5.0<t<7.3 else "normal"
    # yazıcı ve fırlayan kâğıtlar
    ez(c,175,Y+22-zz-th,1+.05*math.sin(t*30)*bag,1,0,karakter,t,g_yazici(t,1.9<t<8.8),112,150,GRI,tur(1.9),(.7,-.4),(1,1) if t>9.4 or bag else (.1,.1),0,KR,.55,1.0)
    for i in range(14):
        t0=2.0+i*.4;u=t-t0
        if 0<u<1.5 and t0<7.4:
            x=175+(90+(i*67)%190)*u*(1 if i%2 else -.55);y=1150-560*u+640*u*u
            c.save();c.translate(x,y);c.rotate(u*(3+i%3));kutu(c,-30,-38,60,76,5,BEYAZ,6)
            for k in range(3):rr(c,-18,-20+k*16,36 if k<2 else 22,6,3,GRI)
            c.restore()
    ez(c,905,Y+22-zz-th*.8,1,1,0,karakter,t,g_laptop(GOK if t<3.0 or t>8.9 else (.80,.40,.38)),108,180,GRI,tur(3.0),(-.7,-.4),(1,1) if t>9.4 or bag else (.1,.1),0,AM,.60,1.0)
    # duvardaki kablosuz cihaz
    c.save();c.translate(160,715+math.sin(t*34)*6*bag);kutu(c,-100,-46,200,92,40,BEYAZ);yuz(c,0,-14,.62,tur(4.1),(.6,.5),t);c.restore()
    f=1-cl((t-7.3)/.25)
    balon(c,190,1050,cl((t-2.0)/.3)*f,"Kâğıt?",1);balon(c,890,1060,cl((t-3.1)/.3)*f,"Şifre?",-1);balon(c,330,640,cl((t-4.2)/.3)*f,"İnternet?",-1)
    # destek karakteri
    if t>7.0:
        dy,sx,sy=zipla(t,7.45,yuk=1300);ez(c,540,Y+40+dy-th*1.2,sx,sy,0,karakter,t,g_destek,104,250,GOK,"mutlu" if t>9.4 or t<8.2 else "normal",(-.8,0) if 8.2<t<8.6 else (.8,0) if t<9.0 else (0,0),(1,1) if t>9.4 else (.7,.1) if t<8.6 else (.1,.7),0,KR,.62,1.0)
    for i,(x,y,a) in enumerate(((175,1090,8.3),(905,1075,8.6),(160,600,8.9))):
        buyu(c,x,y,cl((t-a)/.35),onay)
    patla(c,t,7.45,540,1240,300)
    yazilar(c,t,[(.15,["Aslında işi","muhasebeydi."]),(2.0,["Ofiste herkes","ona soruyor."]),(5.0,["Kendi işi","yarım kaldı."]),(7.4,["IT işini","ekibimiz alsın."])],12)
calistir(sahne,12,[7.45],efekt=[(2.0,"pop"),(2.4,"dus"),(3.1,"pop"),(4.2,"pop"),(5.0,"boing"),(5.5,"boing"),(6.0,"boing"),(6.5,"boing"),(7.1,"dus"),(7.5,"boing"),(8.3,"tik"),(8.6,"tik"),(8.9,"tik"),(9.5,"pop")],anlar=[1,2.5,3.6,4.6,5.8,6.8,7.5,8.7,10.4,15],
    ipucu=dict(baslik=["IT bakımını","biz üstlenelim."],madde=["Aylık sabit bedel","Uzaktan ve yerinde destek","Yedek ve lisans takibi"],anlatan=(lambda t:g_destek,104,250,GOK,.62,1.0),dinleyen=(lambda t:g_yazici(t,0),112,150,GRI,.55,1.0),renk=(.16,.33,.38)))
