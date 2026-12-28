from cizgi import *
Y=1420
def sahne(c,t):
    ofis(c,t)
    m=t>5.0
    ruh="merak" if t<1.6 else "yorgun" if t<4.6 else "saskin" if t<5.6 else "merak" if t<9.6 else "mutlu"
    bak=(0,.9) if t<4.6 else (-.9,.7) if t<6 else (.9,.7) if t<7.2 else (0,.9)
    if 2.2<t<4.3:bak=(.9,.1)
    hop=abs(math.sin((t-9.7)*6))*26 if t>9.7 else 0
    k=io((t-9.6)/.35)
    c.save();c.translate(540,830-hop+4*math.sin(t*2.5));insan2(c,t,ruh,bak,0,max(0,1-abs(t-5.05)/.3)+hop/40);c.restore()
    for s in(-1,1):uzuv(c,(540+s*205,1070-hop),(540+s*(330 if k<.5 else 400),1250-200*k),(540+s*(250+170*k),1402-680*k-hop),50,GOK)
    masa(c,Y)
    # örümcek
    if t<5:
        y=700+520*eo((t-1.7)/1.2)-(900*io((t-4.5)/.4));
        if t>1.7:
            cizgi(c,[(985,-10),(985,y)],4,BEYAZ)
            c.save();c.translate(985,y+44)
            for s in(-1,1):
                for i in range(3):uzuv(c,(s*30,-8+i*12),(s*62,-34+i*20+6*math.sin(t*9+i)),(s*70,6+i*22),6,CK)
            elips(c,0,0,46,40,MOR,7);yuz(c,0,-6,.5,"rahat",(-.7,.1),t);c.restore()
    for s in(-1,1):elips(c,540+s*(250+170*k),1402-680*k-hop,37,30,TEN,8)
    th=abs(math.sin((t-9.7)*7))*50 if t>9.7 else 0
    def nesne(x,t0,f,w,h,renk,o,fy,ust=None,ay=KR):
        if t>t0-.45:
            dy,sx,sy=zipla(t,t0,yuk=1100);tur="saskin" if t<t0+.35 else "mutlu" if t>9.6 or t<t0+1.1 else "normal"
            ez(c,x,Y+20+dy-th*(1+.2*math.sin(x)),sx,sy,0,karakter,t,f,w,h,renk,tur,(.5 if x<540 else -.5,-.3),(1,1) if t>9.6 or t<t0+.6 else (0,0),0,ay,fy,o,0,1,ust)
    nesne(220,5.0,g_laptop(),118,190,GRI,.95,.60)
    nesne(850,6.2,g_monitor(),130,250,GRI,1.05,.62)
    nesne(540,7.2,g_telefon(),62,170,GRI,.68,.58)
    # erişim noktası
    if t>7.8:
        y=640+(-600)*(1-back((t-7.8)/.5));c.save();c.translate(190,y+60);
        if t>8.3:
            for i in range(3):
                a=cl((t-8.3)*4-i)*(.5+.5*math.sin(t*7-i*1.2));c.new_sub_path();c.arc(0,0,86+i*34,.85,2.3);c.set_source_rgba(*AM,a);c.set_line_width(12);c.set_line_cap(1);c.stroke()
        kutu(c,-100,-46,200,92,40,BEYAZ);yuz(c,0,-14,.62,"mutlu" if t>9.6 else "normal",(.6,.5),t);c.restore()
    if t>9.7:konfeti(c,t,9.7)
    yazilar(c,t,[(.15,["Yeni çalışanın","ilk günü."]),(2.4,["Masada bir tek","örümcek var."]),(4.7,["Bilgisayar, ekran,","telefon, internet."],104),(9.4,["Masa","ilk güne hazır."])],12)
calistir(sahne,12,[5.0,6.2,7.2],efekt=[(1.7,"dus"),(4.5,"vin"),(5.0,"boing"),(6.2,"boing"),(7.2,"boing"),(7.9,"pop"),(9.7,"pop"),(9.9,"pop")],anlar=[1,3,3.9,5.1,6,6.35,7.5,8.7,10.4,15],
    ipucu=dict(baslik=["İşe başlamadan","üç hazırlık."],madde=["Cihazı bir hafta önce isteyin","E-posta ve lisansı açın","Kurulumu önceden bitirin"],anlatan=(lambda t:g_monitor(),130,240,GRI,.62,1.0),dinleyen=(lambda t:g_telefon(),78,210,GRI,.58,1.0),renk=(.16,.33,.38)))
