from cizgi import *
Y=1420
def karis(a,b,u):return tuple(p+(q-p)*u for p,q in zip(a,b))
def oda(c,t):
    n=io((t-1.0)/6.0)                    # sabahtan akşama
    c.set_source_rgb(*karis((.40,.36,.58),(.17,.19,.36),n));c.paint()
    kutu(c,640,640,370,400,14,karis((.62,.85,.96),(.08,.12,.27),n),12)
    c.save();c.rectangle(647,647,356,386);c.clip()
    a=math.pi*(1.05+.95*cl((t-.2)/5.6));circ(c,825+190*math.cos(a),990+270*math.sin(a),44,(1,.85,.35))
    if n>.7:
        g=cl((n-.7)/.3);c.push_group();circ(c,900,730,38,(.97,.94,.80));circ(c,884,720,33,(.08,.12,.27))
        for i in range(12):circ(c,660+(i*89)%330,660+(i*53)%220,3+i%2,BEYAZ)
        c.pop_group_to_source();c.paint_with_alpha(g)
    for i,(x,h) in enumerate(((640,120),(720,190),(800,100),(870,160),(940,130))):
        c.rectangle(x,1040-h,78,h);c.set_source_rgb(*karis((.55,.60,.75),(.16,.20,.38),n));c.fill()
        if n>.6:
            for k in range(4):
                if (i+k)%3:rr(c,x+14+(k%2)*30,1056-h+(k//2)*36,14,18,2,AM,(n-.6)*2.4)
    c.restore();cizgi(c,[(825,646),(825,1034)],10,CK);cizgi(c,[(646,840),(1004,840)],10,CK)
    kutu(c,70,650,180,180,90,BEYAZ,12);s=t*(5 if t<7.2 else .6)+(0 if t<7.2 else 31.7)
    cizgi(c,[(160,740),(160+56*math.sin(s),740-56*math.cos(s))],9,CK);cizgi(c,[(160,740),(160+36*math.sin(s/6),740-36*math.cos(s/6))],12,CK)
def salyangoz(c,t,tur):
    e=1+.10*math.sin(t*6)
    c.save();c.scale(e,1/e)
    c.move_to(-110,0);c.curve_to(-120,-34,-70,-40,-20,-40);c.curve_to(50,-40,60,-60,64,-120);c.curve_to(70,-160,130,-160,130,-110);c.curve_to(130,-40,120,0,90,0);c.close_path();fs(c,(.98,.82,.50),8)
    elips(c,-30,-88,78,74,KR,9)
    c.set_line_width(9);c.set_source_rgb(*CK);c.new_sub_path()
    for i in range(40):
        a=i*.36;r=58*(1-i/42);(c.move_to if i==0 else c.line_to)(-30+r*math.cos(a),-88+r*math.sin(a))
    c.stroke()
    for x in(78,116):cizgi(c,[(x,-146),(x+4,-196)],14,CK);cizgi(c,[(x,-146),(x+4,-196)],6,(.98,.82,.50));goz(c,x+4,-206,19,.7,.1,0)
    agiz(c,104,-104,15,"gul" if tur else "tebessum");c.restore()
def g_eski(c,w,h):
    kutu(c,-w,-h,2*w,h-14,14,(.72,.68,.55));kutu(c,-w+18,-h+18,2*w-36,h-50,8,(.42,.50,.46),5);kutu(c,-w-22,-28,2*w+44,30,8,(.80,.76,.63))
    c.save();c.translate(w-34,-h+22);c.rotate(.7);kutu(c,-34,-11,68,22,8,(.95,.80,.62),5);c.restore()   # yara bandı
def yukleme(c,x,y,p,k):
    if k<=0:return
    c.save();c.translate(x,y);c.scale(max(back(k),.01),max(back(k),.01))
    kutu(c,-170,-58,340,112,20,BEYAZ,8);orta(c,"Açılıyor  %"+str(p),0,-12,38,CK);rr(c,-140,8,280,24,12,(.82,.82,.79));rr(c,-140,8,max(24,280*p/100),24,12,AM);c.restore()
def sahne(c,t):
    oda(c,t);masa(c,Y)
    p=1+sum(t>a for a in(2.2,4.4))
    uyku=t>7.6
    son=t>9.3
    x0=300 if not uyku else 300-70*io((t-7.6)/.5)
    dy,sx,sy=zipla(t,.5,yuk=900)
    tur="normal" if t<1.4 else "uykulu" if t<3.4 or t>8.2 else "saskin" if t<4.6 else "ezik" if t<7.5 else "rahat"
    ez(c,x0,Y+26+dy,sx*(1+.015*math.sin(t*3)),sy*(1-.015*math.sin(t*3)),0,karakter,t,g_eski,150,250,(.72,.68,.55),tur,(.8,.3) if 3.2<t<7 else (0,0),(-.3,-.3) if t<7.5 else (0,0),0,(.45,.30,.20),.60,1.08)
    biyik(c,x0,Y+26+dy-(60+250*.60)*1.08+42,.8,(.93,.93,.90))
    if t<7.6:yukleme(c,x0,1000,p,cl((t-1.0)/.35)*(1-cl((t-7.3)/.25)))
    # çay bardağı: buharı söner
    c.save();c.translate(560,Y+10);b=1-io((t-1.5)/4)
    for i in range(3):
        if b>.05:
            u=(t*.7+i/3)%1;c.set_source_rgba(*BEYAZ,.7*b*(1-u));c.set_line_width(9);c.set_line_cap(1);x=-20+i*20;c.move_to(x,-120-80*u);c.curve_to(x+16,-140-80*u,x-16,-160-80*u,x,-180-80*u);c.stroke()
    c.move_to(-36,-112);c.curve_to(-30,-70,-20,-70,-32,-8);c.line_to(32,-8);c.curve_to(20,-70,30,-70,36,-112);c.close_path();fs(c,(.75,.25,.12),8);elips(c,0,-4,56,12,BEYAZ,7);c.restore()
    # salyangoz: soldan sağa, laptopu geçer
    if t>2.3:
        sxx=-160+165*(t-2.3)
        if t>7.3:sxx=-160+165*5.0+30*min(t-7.3,1.2)
        if sxx<1300:
            z=abs(math.sin((t-9.3)*6))*30 if son else 0
            c.save();c.translate(sxx,1650-z);salyangoz(c,t,t>4.2)
            if t>5.2:cizgi(c,[(-118,-60),(-118,-220)],9,CK);c.move_to(-118,-220);c.line_to(-30,-196+6*math.sin(t*8));c.line_to(-118,-164);c.close_path();fs(c,AM,7)
            c.restore()
    # yeni laptop
    if t>7.1:
        dy,sx,sy=zipla(t,7.6,yuk=1300);th=abs(math.sin((t-9.3)*7))*60 if son else 0
        ez(c,790,Y+26+dy-th,sx,sy,0,karakter,t,g_laptop(GOK),140,235,GRI,"mutlu" if son or t<8.3 else "normal",(-.8,.2) if t<9 else (0,0),(1,1) if son else (.2,.8),0,AM,.60,1.08)
        for i in range(3):
            a=(t-8.0-i*.12)/.5
            if 0<a<1:cizgi(c,[(620-60*a,1220+i*60),(560-60*a,1220+i*60)],12,AM,1-a)
        buyu(c,790,995,cl((t-8.1)/.35),onay)
    if t>8.3:
        for i in range(3):
            u=(t*.6+i/3)%1;orta(c,"z",x0+150+50*u+i*8,1080-110*u,34+44*u,BEYAZ)
    patla(c,t,7.6,790,1260,300)
    if son:konfeti(c,t,9.3,34)
    yazilar(c,t,[(.15,["Eski laptop","açılıyor."]),(3.0,["Salyangoz bile","onu geçti."]),(5.4,["Akşam oldu,","yüzde üçte kaldı."]),(7.6,["Yenisi","çoktan hazır."])],12)
calistir(sahne,12,[.5,7.6],efekt=[(.5,"boing"),(1.0,"pop"),(2.2,"tik"),(3.0,"dus"),(4.4,"tik"),(5.2,"pop"),(6.4,"tik"),(7.2,"dus"),(7.65,"boing"),(8.1,"tik"),(9.3,"pop"),(9.5,"pop")],anlar=[.9,2,3.4,4.5,5.6,7,7.7,8.6,10.4,15],
    ipucu=dict(baslik=["Notebook","teklifi alın."],madde=["Lenovo, Dell, HP notebook","Eski cihazdan veri aktarımı","Kuruluma hazır teslimat"],anlatan=(lambda t:g_laptop(GOK),128,215,GRI,.60,1.0),dinleyen=(lambda t:g_telefon(),78,210,GRI,.58,1.0),renk=(.30,.28,.48)))
