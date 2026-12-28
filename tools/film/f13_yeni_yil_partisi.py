from cizgi import *
import motor;motor.CTA=None   # bayramda satış yok
Y=1420
def havai(c,t):
    for i,(x,y,t0,k) in enumerate(((250,800,5.0,AM),(800,760,5.45,KR),(530,700,5.95,YESIL),(180,900,6.7,MOR),(900,880,7.1,AM),(420,820,7.8,KR),(760,720,8.3,YESIL))):
        u=t-t0
        if -.5<u<0:cizgi(c,[(x,y+500*-u*2),(x,y+500*-u*2+50)],9,k)
        elif 0<=u<1.2:
            R=210*eo(u/.9);a=1-cl((u-.5)/.7)
            for j in range(14):
                q=j*math.pi/7;p=(x+R*math.cos(q),y+R*math.sin(q)+60*u*u);r=(x+R*.6*math.cos(q),y+R*.6*math.sin(q)+60*u*u)
                cizgi(c,[r,p],10,k,a);c.set_source_rgba(*BEYAZ,a);c.arc(*p,8,0,7);c.fill()
def sahne(c,t):
    c.set_source_rgb(.12,.15,.33);c.paint()
    for i in range(40):circ(c,(i*173)%1080,520+(i*97)%560,2+i%3,BEYAZ)
    havai(c,t)
    for i,(x,h) in enumerate(((0,260),(120,360),(250,220),(370,420),(520,300),(660,390),(800,240),(930,340))):
        c.rectangle(x,Y-h-60,140,h+80);c.set_source_rgb(.19,.23,.44);c.fill()
        for k in range(8):
            if (i*5+k*3)%4:rr(c,x+24+(k%2)*50,Y-h-30+(k//2)*56,26,34,3,AM,.75)
    masa(c,Y)
    p=t>5;L=[(150,g_laptop(),88,150,GRI,.78,.60,KR),(345,None,0,0,INK,1,0,AM),(545,g_sunucu(YESIL,t,1,""),84,290,YESIL,.9,.70,KR),(745,g_telefon(TURUNCU),66,180,GRI,.72,.58,GOK),(935,g_bulut(),112,170,BEYAZ,.78,.44,MOR)]
    for i,(x,f,w,h,renk,o,fy,k) in enumerate(L):
        t0=.35+i*.28
        if t<t0-.45:continue
        dy,sx,sy=zipla(t,t0,yuk=1200)
        z=abs(math.sin((t-5)*6+i*.7))*80 if p else (max(0,math.sin(math.pi*((t-2.9)%.7)/.35))*34 if 2.9<t<5 else 0)
        tur="mutlu" if p or t<1.8 else "saskin" if t>4.3 else "normal"
        c.save();c.translate(x,Y+22+dy-z);c.scale(sx,sy);ko=(1,1) if p else (.1,.1)
        if f is None:c.scale(.88,.88);zarf(c,t,tur,(0,-.6),1 if p else 0);parti(c,0,-206,k)
        else:karakter(c,t,f,w,h,renk,tur,(0,-.6),ko,0,KR,fy,o);parti(c,0,-60-h+(14 if i==4 else 0),k)
        c.restore()
    # geri sayım
    for n,s in enumerate("321"):
        u=(t-2.9-n*.7)/.7
        if 0<u<1:
            c.save();c.translate(540,840);q=back(u/.35)*(1-.3*cl((u-.7)/.3));q=max(q,.01);c.scale(q,q);circ(c,0,0,150,CK);circ(c,0,0,138,(KR,AM,YESIL)[n]);orta(c,s,0,74,210,BEYAZ);c.restore()
    if t>5:
        for i,s in enumerate("2027"):
            q=back((t-5.1-i*.13)/.4)
            if t>5.1+i*.13:
                c.save();c.translate(258+i*188,925-26*abs(math.sin(t*5+i)));c.rotate(.07*math.sin(t*4+i*2));c.scale(q,q)
                font(c,250);e=c.text_extents(s);c.move_to(-e[4]/2,0);c.text_path(s);c.set_source_rgb(*CK);c.set_line_width(34);c.set_line_join(1);c.stroke_preserve();c.set_source_rgb(*(AM,KR,YESIL,BEYAZ)[i]);c.fill();c.restore()
        konfeti(c,t,5.0,60)
    yazilar(c,t,[(.15,["Ofistekiler","hazır mı?"]),(2.8,["Üç, iki,","bir."]),(5.0,["Yeni yılınız","kutlu olsun."])],10)
calistir(sahne,10,[5.0],ritim=5,efekt=[(.35,"boing"),(.63,"boing"),(.91,"boing"),(1.19,"boing"),(1.47,"boing"),(2.9,"tik"),(3.6,"tik"),(4.3,"tik"),(4.6,"dus"),(5.0,"pop"),(5.45,"pop"),(5.95,"pop"),(6.7,"pop"),(7.1,"pop")],anlar=[.7,2,3.2,4.6,5.3,6,7.2,8.6,10.2,13],
    ipucu=dict(baslik=["2027'den","dileklerimiz."],madde=["Kesintisiz internet","Dolu piller","Az toplantı, bol kahve"],anlatan=(lambda t:g_sunucu(YESIL,t,1,""),104,290,YESIL,.70,1.0),dinleyen=(lambda t:g_bulut(),130,190,BEYAZ,.44,1.0),renk=(.12,.15,.33)))
