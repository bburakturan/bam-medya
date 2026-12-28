from cizgi import *
Y=1440
def g_tugla(c,w,h):
    kutu(c,-w,-h,2*w,h,18,TURUNCU,10);c.save();yol(c,-w+5,-h+5,2*w-10,h-10,14);c.clip()
    for i in range(7):
        y=-h+i*h/7;cizgi(c,[(-w,y),(w,y)],6,(.75,.38,.16))
        for j in range(4):x=-w+(j+.5*(i%2))*w*.62;cizgi(c,[(x,y),(x,y+h/7)],6,(.75,.38,.16))
    c.restore();yol(c,-w+26,-h*.92,2*w-52,h*.52,30);c.set_source_rgb(*TURUNCU);c.fill()
def yaka(c,bitti,k):
    c.save();c.rotate(.9*io(k)+.1*math.sin(k*20)*(k>0));kutu(c,-72,0,144,66,12,AM if not bitti else GRI,7);orta(c,"LİSANS",0,44,34,CK);c.restore()
def laptop(c,t,tur):karakter(c,t,g_laptop(GOK if tur!="ezik" else (.75,.35,.35)),104,170,GRI,tur,(-.7,0),(.1,.1) if tur!="saskin" else (1,1),0,KR,.60,.92)
def vir(c,x,y,t,tur,k=MOR,b=0,o=.62,r=0,yu=1):
    c.save();c.translate(x,y);c.rotate(r);c.scale(o,o);karakter(c,t,g_virus(k,t),92,180,k,tur,(.7,0),(.2,.2),t*13 if yu else 0,(.3,.2,.4),.56)
    if b:biyik(c,0,-60-180*.56+32,1.0);kutu(c,-62,-60-180-46,124,30,8,CK,4);kutu(c,-40,-60-180-104,80,64,8,CK,4)
    c.restore()
def sahne(c,t):
    sunucu_odasi(c,t);B=4.6;ny=9.6
    bit=B<t<ny
    # sol taraf: kötüler
    for i,t0 in enumerate((.3,1.5,2.7)):
        g=t0+1.0;v=t-g
        if t<t0:continue
        if v<0:vir(c,-80+400*(t-t0),Y,t,"sinsi",(MOR,KR,YESIL)[i])
        elif v<.9:vir(c,320-560*v,Y-260-640*v+900*v*v,t,"saskin",(MOR,KR,YESIL)[i],0,.62,-9*v,0)
    # nöbetçi
    tek=max([0]+[math.sin(math.pi*cl((t-a+.1)/.35)) for a in (1.3,2.5,3.7,10.6,11.2)])
    nt="normal" if t<B-.6 else "saskin" if t<5.5 else "uykulu" if t<ny else "mutlu" if t<10.3 or t>11.8 else "kizgin"
    if t<3.9 and tek>.1:nt="kizgin"
    ko=(-.2+1.1*tek,.1) if t<B-.6 or t>ny else (-.5,-.5)
    ez(c,520-30*tek,Y,1+.05*tek,1+.012*math.sin(t*3),-.07*tek,karakter,t,g_tugla,150,440,TURUNCU,nt,(-.8,0) if t<B-.6 or t>ny else (0,1) if t<6 else (.2,.8),ko,0,(.35,.22,.16),.68,1.12)
    if t<ny or t>ny:
        c.save();c.translate(520-30*tek,Y-68-190);
        d=0
        if bit:d=0
        yaka(c,bit,cl((t-B)/.5) if bit else 0);c.restore()
    if t>ny:patla(c,t,ny,520,1240,260)
    # bıyıklı yeni tehdit geçer
    gir=0
    for i,t0 in enumerate((5.7,7.0)):
        u=t-t0
        if 0<u:
            x=-90+430*u
            if x<1130 and t<ny:
                yy=Y+50 if 260<x<800 else Y+50;vir(c,x,yy,t,"sinsi",(MOR,KR)[i],1,.66)
            if x>760:gir=1
    # yenilenince yakalar
    for i,t0 in enumerate((9.7,10.3)):
        g=t0+.95;v=t-g
        if t>t0:
            if v<0:vir(c,-80+400*(t-t0),Y,t,"sinsi",(MOR,KR)[i],1)
            elif v<.9:vir(c,300-560*v,Y-260-640*v+900*v*v,t,"saskin",(MOR,KR)[i],1,.62,-9*v,0)
    kt="normal" if t<5.7 else "saskin" if t<7.7 else "ezik" if t<ny else "mutlu"
    tit=math.sin(t*50)*5 if 7.7<t<ny else 0
    c.save();c.translate(890+tit,Y);laptop(c,t,kt);c.restore()
    yazilar(c,t,[(.15,["Firewall","kapıda nöbette."]),(4.6,["Lisansın","süresi doldu."]),(6.1,["Bıyıklı virüsü","tanımıyor."]),(9.3,["Yenileyin,","gözü açılsın."])],12.6)
calistir(sahne,12.6,[4.6,9.6],efekt=[(1.3,"boing"),(1.45,"dus"),(2.5,"boing"),(2.65,"dus"),(3.7,"boing"),(3.85,"dus"),(4.6,"tik"),(5.7,"pop"),(7.0,"pop"),(7.7,"tik"),(9.6,"boing"),(10.65,"boing"),(10.8,"dus"),(11.25,"boing"),(11.4,"dus")],anlar=[.9,1.5,2.2,4.9,6.5,7.6,8.6,9.8,10.9,12.2],
    ipucu=dict(baslik=["Lisans bitmeden","üç adım."],madde=["Bitiş tarihini takvime yazın","Teklifi bir ay önce isteyin","Güncellemeyi kontrol edin"],anlatan=(lambda t:g_tugla,112,300,TURUNCU,.68,1.0),dinleyen=(lambda t:g_laptop(),118,190,GRI,.60,1.0),renk=(.15,.22,.36)))
