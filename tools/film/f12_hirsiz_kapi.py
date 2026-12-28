from cizgi import *
Y=1440
def g_kapi(c,w,h):
    kutu(c,-w,-h,2*w,h,14,(.62,.36,.26),10);kutu(c,-w+28,-h+30,2*w-56,h*.44,10,(.72,.45,.32),7);kutu(c,-w+28,-h*.44,2*w-56,h*.36,10,(.72,.45,.32),7)
def anahtar(c):
    for w,k in((34,CK),(18,AM)):
        c.set_line_width(w);c.set_line_cap(1);c.set_source_rgb(*k);c.new_sub_path();c.arc(86,0,34,0,7);c.stroke();cizgi(c,[(52,0),(-70,0)],w,k);cizgi(c,[(-60,0),(-60,30)],w-4,k);cizgi(c,[(-26,0),(-26,24)],w-4,k)
def hirsiz(c,t,tur,kol,yu,bak):
    def g(c,w,h):
        kutu(c,-w,-h,2*w,h,80,(.30,.31,.38))
        c.save();yol(c,-w+4,-h+4,2*w-8,h-8,76);c.clip()
        for i in range(3):c.rectangle(-w,-h*.38+i*50,2*w,24);c.set_source_rgb(*BEYAZ);c.fill()
        c.rectangle(-w,-h*.83,2*w,h*.25);c.set_source_rgb(*CK);c.fill();c.restore()
        elips(c,0,-h-4,w*.72,30,(.20,.21,.27),8)
    karakter(c,t,g,112,330,(.30,.31,.38),tur,bak,kol,yu,(.2,.2,.25),.71,1.0)
def telefon(c,t,red):
    def g(c,w,h):
        kutu(c,-w,-h,2*w,h,36,KOYUG,10);kutu(c,-w+16,-h+20,2*w-32,h-40,22,BEYAZ,5)
        orta(c,"Siz misiniz?",0,-h+68,36,CK)
        k=1-.12*max(0,1-abs(t-7.5)/.15);c.save();c.translate(0,-94);c.scale(k,k);kutu(c,-92,-40,184,72,34,KR if red else KOYUG,6);orta(c,"Hayır",0,9,40,BEYAZ);c.restore()
    karakter(c,t,g,140,380,YESIL,"kizgin" if red else "normal",(-.7,0),(1 if red else .2,.2),0,AM,.60,.86)
def sahne(c,t):
    sokak(c,t);kutu(c,600,760,560,680,4,(.36,.30,.42),10)
    for i in range(8):
        for j in range(3):cizgi(c,[(640+j*170+(i%2)*60,800+i*80),(700+j*170+(i%2)*60,800+i*80)],6,(.29,.24,.35))
    kx=780
    # kapı
    sars=math.sin(t*48)*8 if 3.0<t<3.7 else 0
    kt="uykulu" if t<2.9 else "saskin" if t<3.4 else "kizgin" if t<8.8 else "mutlu"
    it=math.sin(math.pi*cl((t-7.75)/.35))
    ez(c,kx+sars-60*it,Y,1+.08*it,1,-.10*it,karakter,t,g_kapi,150,560,(.62,.36,.26),kt,(-.9,.2) if t>2.9 else (0,.6),(None,None),0,CK,.72,1.35,0,0)
    if t<2.9:
        for i in range(3):
            u=(t*.6+i/3)%1;orta(c,"z",kx+130+60*u+i*8,960-130*u,30+44*u,BEYAZ)
    circ(c,kx-112,Y-250,24,CK);circ(c,kx-112,Y-250,16,AM);circ(c,kx-112,Y-250,6,CK)
    # hırsız
    if t<7.9:
        x=-160+530*min(1,t/2.1) if t<2.1 else 370-150*io((t-5.35)/.4)
        yu=t*7 if t<2.1 else 0;ruh="sinsi" if t<3.3 else "saskin" if t<4.2 else "ezik"
        dy=-26*abs(math.sin(t*7)) if t<2.1 else 0
        c.save();c.translate(x,Y+dy);hirsiz(c,t,ruh,(0,.1 if t>2 else .5),yu,(.8,0) if t<5.6 else (.9,-.3));c.restore()
        ax,ay=(x+205,Y-240+dy) if t<2.1 else (x+155,Y-250)
        c.save();c.translate(ax+(18 if t>2.5 else 0)+sars,ay);c.scale(-1,1);c.rotate(.5*math.sin(max(0,min(1,(t-2.6)/.3))*math.pi));c.scale(.85,.85);
        c.scale(-1,1);c.rotate(math.pi);anahtar(c);c.restore()
    else:
        u=(t-7.9)/.9
        if u<1:c.save();c.translate(220-560*u,Y-230-560*math.sin(math.pi*min(1,u*.8)));c.rotate(-9*u);c.scale(1-.35*u,1-.35*u);c.translate(0,200);hirsiz(c,t,"saskin",(1,1),0,(0,0));c.restore()
    # telefon karakteri
    if t>5.3:
        dy,sx,sy=zipla(t,5.75,yuk=1200);b=t>8.8;ez(c,(560 if t<7.9 else 560-250*io((t-8.2)/.6)),Y+60+dy-(abs(math.sin((t-8.8)*7))*40 if b else 0),sx,sy,0,telefon,t,t>7.5)
    patla(c,t,7.8,300,1180,330)
    yazilar(c,t,[(.15,["Hırsızda","parola var."]),(2.9,["Ama kapı","onay istiyor."]),(5.6,["Telefon soruyor:","siz misiniz?"]),(7.7,["Değilse","giremez."]),(9.7,["MFA açık mı,","kontrol edin."])],12.2)
calistir(sahne,12.2,[5.75,7.85],efekt=[(.4,"pop"),(1.0,"pop"),(1.6,"pop"),(2.7,"tik"),(3.0,"boing"),(5.75,"boing"),(7.5,"tik"),(7.85,"boing"),(7.95,"vin"),(8.9,"pop")],anlar=[1.2,2.6,3.2,4.8,6.3,7.4,7.85,8.2,10.5,15],
    ipucu=dict(baslik=["MFA için","üç kontrol."],madde=["Yönetici hesaplarında açın","Ortak hesapları gözden geçirin","Beklemediğiniz onayı reddedin"],anlatan=(lambda t:g_telefon(),92,260,YESIL,.58,1.0),dinleyen=(lambda t:g_laptop(),118,190,GRI,.60,1.0),renk=(.20,.18,.38)))
