from cizgi import *
Y=1420
KB=[KR,AM,GOK,YESIL,MOR,BEYAZ,TURUNCU]
def fis(c,x,y,r,k):
    c.save();c.translate(x,y);c.rotate(r);kutu(c,-20,-18,40,48,7,(.85,.90,.94),6)
    for i in(-10,0,10):cizgi(c,[(i,16),(i,28)],4,AM)
    c.restore()
def g_kablo(t,n):
    def f(c,w,h):
        c.save();c.translate(0,-h/2);elips(c,0,0,w*.90,h*.45,(.16,.17,.22),10)
        for i in range(n):
            a,b=2+i%3,3+(i*2)%4;ph=i*1.3;dr=.10*math.sin(t*2.2+i)
            a,b=2+i%2,3+(i*2)%5;P=[]
            for k in range(121):
                u=k*2*math.pi/120;r=.74+.24*math.sin(b*u+ph+dr*3);P.append((w*r*math.cos(a*u+ph+dr),h*.5*r*math.sin(a*u+ph+dr)))
            for lw,k in((30,CK),(18,KB[i%7])):cizgi(c,P,lw,k)
        # yüzün okunması için koyu leke
        elips(c,0,-h*.06,w*.60,h*.30,(.16,.17,.22),8);c.restore()
    return f
def g_switch(t,isik=1):
    def f(c,w,h):
        kutu(c,-w,-h,2*w,h,18,(.22,.45,.62))
        for i in range(8):
            x=-w+30+i*(2*w-60)/7;kutu(c,x-17,-46,34,28,5,(.10,.14,.20),5);circ(c,x,-60,6,YESIL if isik and math.sin(t*9+i*2)>-.4 else (.15,.3,.3))
    return f
def duzkablo(c,P,k,v):
    if v<=0:return
    L=[math.dist(P[i],P[i+1]) for i in range(len(P)-1)];kal=sum(L)*v;Q=[P[0]]
    for i,l in enumerate(L):
        if kal<=0:break
        u=min(1,kal/l);Q.append((P[i][0]+(P[i+1][0]-P[i][0])*u,P[i][1]+(P[i+1][1]-P[i][1])*u));kal-=l
    cizgi(c,Q,30,CK);cizgi(c,Q,17,k)
def etiket(c,x,y,s,k):
    def g(c):kutu(c,-52,-26,104,52,10,BEYAZ,6);orta(c,s,0,12,32,CK)
    buyu(c,x,y,k,g)
def sahne(c,t):
    ofis(c,t);masa(c,Y)
    SW=8.3;son=t>10.2
    n=1+sum(t>a for a in(.7,1.2,1.7,2.1,2.5,2.8));R=66+20*n+ (30*back(cl((t-3.2)/.4)) if t>3.2 else 0)
    yok=cl((t-SW)/1.0)
    # kurulan düzgün kablolar
    v=lambda a:io(cl((t-a)/.6))
    if t>SW:
        duzkablo(c,[(470,Y),(470,Y+110),(190,Y+110),(190,Y+20)],GOK,v(9.0))
        duzkablo(c,[(610,Y),(610,Y+110),(890,Y+110),(890,Y+20)],YESIL,v(9.3))
        duzkablo(c,[(540,Y),(540,Y+260)],AM,v(9.6))
    # cihazlar
    kork=5.2<t<SW
    tl="normal" if t<3.2 else "saskin" if t<5.2 else "ezik" if t<SW else "saskin" if t<9.1 else "mutlu"
    ziplama=abs(math.sin((t-10.2)*7))*50 if son else 0
    # sol laptop: canavar tutup sallar
    if kork:
        q=io(cl((t-5.2)/.4))*(1-io(cl((t-7.9)/.35)));lx=175+30*math.sin(t*13)*q;ly=Y+26-250*q;lr=.35*math.sin(t*13)*q
    else:lx,ly,lr=175,Y+26-ziplama,0
    mt="normal" if t<3.2 else "saskin" if t<SW+.8 else "mutlu"
    ez(c,905,Y+26-ziplama*.8,1,1,.03*math.sin(t*40)*(3.2<t<SW),karakter,t,g_monitor(GOK if t<5.6 or t>9.4 else (.35,.38,.45)),112,250,GRI,mt,(-.8,0) if t<10 else (0,0),(1,1) if son or 3.2<t<5 else (-.2,-.2),0,YESIL,.62,.95)
    # canavar
    if yok<1:
        dn=yok*yok*14;kk=1-io(yok);x=540+ (6*math.sin(t*45) if 2.9<t<3.2 else 0)
        nab=1+.05*math.sin(t*7)*(t>3.2)
        c.save();c.translate(x,Y+30);c.scale(max(kk,.02)*nab,max(kk,.02)/nab);c.translate(0,-R);c.rotate(dn);c.translate(0,R)
        if t<3.2:g_kablo(t*.4,n)(c,R,2*R)
        else:
            for i,(px,py,qx,qy) in enumerate(((-R*.8,-R*1.1,-R*1.35,-R*1.9),(R*.8,-R*1.1,R*1.45,-R*1.5),(-R*.7,-R*.5,-R*1.4,-R*.5),(R*.7,-R*.5,R*1.5,-R*.4))):
                s=math.sin(t*5+i*1.7)*24;a=back(cl((t-3.2-i*.1)/.4));ex,ey=px+(qx-px)*a+s,py+(qy-py)*a+s*.6
                if i==2 and kork and t<8.1:ex,ey=lx-x+60,ly-(Y+30)-60
                uzuv(c,(px,py),((px+ex)/2,(py+ey)/2-50),(ex,ey),20,KB[(i*2+1)%7]);fis(c,ex,ey,(1.2 if ex<0 else -1.2)+s*.01,0)
            g_kablo(t,n)(c,R,2*R)
            tur="saskin" if t<3.7 or t>SW-.1 else "sinsi" if t<5.2 else "mutlu" if 6.0<t<6.6 or 7.0<t<7.5 else "kizgin"
            yuz(c,0,-R*1.08,1.25,tur,(-.7,.1) if kork else (.5,0),t)
        c.restore()
    c.save();c.translate(lx,ly);c.rotate(lr);karakter(c,t,g_laptop(GOK if t<5.6 or t>9.1 else (.80,.40,.38)),110,180,GRI,tl,(.8,-.2) if t<10 else (0,0),(1,1) if kork or son else (.1,-.2),t*16 if kork else 0,KR,.60,.95);c.restore()
    # ilk gelen kablolar düşer
    for i,a in enumerate((.7,1.2,1.7,2.1,2.5,2.8)):
        u=(t-a+.35)/.35
        if 0<u<1:
            c.save();c.translate(540+(-1)**i*160*(1-u),700+(Y-150-700)*u*u);c.rotate(u*4);cizgi(c,[(-90,-20),(-30,26),(30,-26),(80,10)],30,CK);cizgi(c,[(-90,-20),(-30,26),(30,-26),(80,10)],17,KB[(i+1)%7]);fis(c,88,12,-1.4,0);c.restore()
    # switch
    if t>SW-.5:
        dy,sx,sy=zipla(t,SW+.35,yuk=1300);ez(c,540,Y+26+dy-ziplama*.6,sx,sy,0,karakter,t,g_switch(t),215,200,(.22,.45,.62),"kizgin" if t<8.9 else "normal" if t<9.8 else "mutlu",(0,.6) if t<9 else (0,0),(1,1) if son else (.2,.2),0,AM,.68,1.0)
    patla(c,t,SW+.35,540,1230,330,14)
    etiket(c,330,Y+110,"PC 1",cl((t-9.7)/.3));etiket(c,750,Y+110,"PC 2",cl((t-9.95)/.3));etiket(c,540,Y+215,"Wi-Fi",cl((t-10.2)/.3))
    yazilar(c,t,[(.15,["Her yeni cihaza","bir kablo daha."]),(3.2,["Sonunda kablolar","canlandı."]),(5.4,["Hangisi nereye,","kimse bilmiyor."]),(8.5,["Ağınızı baştan","düzenleyelim."])],12)
calistir(sahne,12,[3.2,8.65],efekt=[(.7,"pop"),(1.2,"pop"),(1.7,"pop"),(2.1,"pop"),(2.5,"pop"),(2.8,"pop"),(3.2,"boing"),(5.25,"boing"),(5.8,"tik"),(6.3,"boing"),(7.1,"boing"),(8.0,"dus"),(8.65,"boing"),(9.7,"tik"),(9.95,"tik"),(10.2,"tik"),(10.4,"pop")],anlar=[.9,2.4,3.6,4.6,5.8,7,8.5,9.3,10.8,15],
    ipucu=dict(baslik=["Ağ altyapınızı","biz kuralım."],madde=["Yapısal kablolama","Switch ve kablosuz ağ","Proje kurulumu"],anlatan=(lambda t:g_switch(t),150,190,(.22,.45,.62),.68,1.0),dinleyen=(lambda t:g_laptop(),118,190,GRI,.60,1.0),renk=(.16,.33,.38)))
