from cizgi import *
Y=1440
def damla(c,x,y,u):
    c.save();c.translate(x,y+u*90);c.move_to(0,-20);c.curve_to(20,8,14,24,0,24);c.curve_to(-14,24,-20,8,0,-20);fs(c,(.55,.8,.95),6);c.restore()
def buyukkilit(c,k):
    if k<=0:return
    k=back(k);c.save();c.scale(k,k)
    for w,q in((34,CK),(18,GRI)):c.new_sub_path();c.arc(0,-44,38,math.pi,0);c.line_to(38,-10);c.move_to(-38,-44);c.line_to(-38,-10);c.set_line_width(w);c.set_source_rgb(*q);c.stroke()
    kutu(c,-66,-26,132,104,16,AM,9);circ(c,0,16,13,CK);cizgi(c,[(0,16),(0,46)],11,CK);c.restore()
def sahne(c,t):
    sunucu_odasi(c,t)
    s1,s2=4.35,5.75
    # kablo
    kab=KR if t>4.6 else GRI
    c.move_to(330,Y-120);c.curve_to(430,Y+40,560,Y+40,690,Y-50)
    c.set_line_width(28);c.set_source_rgb(*CK);c.stroke_preserve();c.set_line_width(14);c.set_source_rgb(*kab);c.stroke()
    if t<4:
        for i in range(3):
            u=(t*.55+i/3)%1;x=340+350*u;y=Y-110+4*u*(1-u)*100+60*u;kutu(c,x-20,y-20,40,40,8,AM,6)
    k1,k2=t>s1,t>s2;im=t>10.0
    e1=math.exp(-7*(t-s1))*math.cos(20*(t-s1)) if k1 else 0;e2=math.exp(-7*(t-s2))*math.cos(20*(t-s2)) if k2 else 0
    z=abs(math.sin((t-10)*7))*36 if im else 0
    ez(c,250,Y-z,1+.2*e1,1-.2*e1,0,karakter,t,g_sunucu(YESIL if im or not k1 else (.45,.55,.52),t,not k1 or im,""),118,400,YESIL,"mutlu" if im or t<2.6 else "saskin" if t<4.35 else "ezik",(.6,-.5) if t<4.4 else (.6,0),(1,1) if im else (.1,.1),0,AM,.72,1.08)
    ez(c,800,Y-z*.7,1+.2*e2,1-.2*e2,0,karakter,t,g_disk(),112,150,GRI,"mutlu" if im or t<2.6 else "saskin" if t<5.75 else "ezik",(-.7,-.3),(1,1) if im else (0,0),0,KR,.62,1.05)
    if not im or t<10.3:
        q=1-cl((t-10)/.3)
        c.save();c.translate(250,Y-190);buyukkilit(c,cl((t-s1)/.3)*q);c.restore()
        c.save();c.translate(800,Y-64);c.scale(.62,.62);buyukkilit(c,cl((t-s2)/.3)*q);c.restore()
    if t>10:patla(c,t,10,250,1190,220);patla(c,t,10.1,800,1330,200)
    # canavar: iner, sunucuya, kablodan diske, sonra küser
    if t>2.7:
        if t<4.35:u=cl((t-2.7)/1.0);x,y=540+260*(1-u),1000-760*(1-eo(u))
        if t<3.9:pass
        elif t<4.35:u=(t-3.9)/.45;x,y=540-250*u,1000-160*math.sin(math.pi*u)-120*u
        elif t<4.95:x,y=290,880
        elif t<5.75:u=(t-4.95)/.8;x,y=290+510*u,880-220*math.sin(math.pi*u)+280*u
        elif t<9.0:x,y=800-260*io((t-6.4)/.6),1160-abs(math.sin((t-6.4)*7))*50*(6.4<t<7.6)+240*io((t-6.4)/.6)
        else:x,y=540,1400
        kus=t>8.6;g=io((t-10.1)/.5)
        c.save();c.translate(x,y+520*g);c.scale(.92*(1+.05*math.sin(t*14)),.92)
        karakter(c,t,g_virus(MOR,t),104,200,MOR,"saskin" if 8.4<t<9.1 else "kizgin" if kus else "sinsi",(.8,-.8) if kus else (0,.4),(1,1) if t<8.4 else (-.3,-.3),t*12 if 6.4<t<7 else 0,(.35,.24,.5),.56);c.restore()
    if t>8.0:
        d=0;yy=880-900*(1-back((t-8.0)/.6))+10*math.sin(t*2.2)
        c.save();c.translate(800,yy+120);karakter(c,t,g_bulut(),150,220,BEYAZ,"mutlu" if t>9.2 else "normal",(-.7,.6),(.9,.9) if t>9 else (.2,.2),0,KR,.42,1,0,0);c.restore()
        for i in range(4):
            u=(t-9.1-i*.17)/.6
            if 0<u<1:kutu(c,700-400*u-20,940+180*u-150*math.sin(math.pi*u)-20,40,40,8,AM,6)
    yazilar(c,t,[(.15,["Sunucu her gece","yedek alıyor."]),(2.8,["Ama yedek diski","hep takılı."]),(4.5,["Fidye yazılımı","ikisini de kilitler."],104),(8.0,["Bir kopya","dışarıda dursun."],108)],12)
calistir(sahne,12,[4.35,5.75],efekt=[(2.75,"dus"),(3.9,"boing"),(4.35,"tik"),(4.95,"vin"),(5.75,"boing"),(6.6,"pop"),(8.0,"vin"),(9.1,"tik"),(9.3,"tik"),(9.5,"tik"),(10,"pop"),(10.15,"pop")],anlar=[1.2,3.3,4.2,4.6,5.4,6.0,7.2,8.7,9.4,10.7],
    ipucu=dict(baslik=["Yedeğinizi", "biz kuralım."],madde=["Sunucu ve depolama satışı", "Yedekleme kurulumu", "Ofis dışında ikinci kopya"],anlatan=(lambda t:g_bulut(),130,190,BEYAZ,.44,1.0),dinleyen=(lambda t:g_disk(),112,150,GRI,.62,1.0),renk=(.15,.22,.36)))
