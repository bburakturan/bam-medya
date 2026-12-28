from cizgi import *
Y=1440
def halter(c,x,y,rot,k):
    c.save();c.translate(x,y);c.rotate(rot);cizgi(c,[(-190,0),(190,0)],26,CK);cizgi(c,[(-190,0),(190,0)],13,GRI)
    for s in(-1,1):kutu(c,s*170-22,-74,44,148,12,k,8);kutu(c,s*206-14,-50,28,100,10,k,8)
    c.restore()
def spor(c,t):
    c.set_source_rgb(.42,.24,.34);c.paint()
    for i in range(6):c.rectangle(i*216-20,660,108,780);c.set_source_rgb(.46,.27,.38);c.fill()
    kutu(c,-20,1420,1120,560,4,(.25,.32,.42),10);kutu(c,-20,1420,1120,30,4,(.32,.41,.53),8)
def etiket(c,y,s,k):kutu(c,-130,y-34,260,62,14,k,7);orta(c,s,0,y+11,36,CK)
def sahne(c,t):
    spor(c,t)
    for i,x in enumerate((285,795)):
        guc=i==0;t0=.5+i*.35
        if t<t0-.45:continue
        dy,sx,sy=zipla(t,t0,yuk=1300)
        kal=0;rot=0;tit=0
        if t>5.2:
            if guc:kal=back((t-5.4)/.45) if t>5.4 else 0;rot=.05*math.sin(t*4)*(t>6)
            else:
                kal=.17*io((t-5.5)/.9)+.03*math.sin(t*30) if t<8.2 else 0;tit=math.sin(t*55)*5 if 5.4<t<8.2 else 0;rot=.13*math.sin(t*9) if 5.6<t<8.2 else 0
        tur=("mutlu" if t<2.6 or 6<t<8 or t>9.6 else "normal") if guc else ("mutlu" if t<2.6 else "normal" if t<5.4 else "ezik" if t<8.2 else "saskin" if t<9.2 else "ezik")
        ko=(.1,.1) if t<5 else ((1.0,1.0) if kal>.6 else (-.2+1.6*kal,)*2)
        if not guc and t>8.3:ko=(-.4,-.4)
        if t>5.4 and (guc or t<8.2):ko=(None,None)
        ez2=1-.35*cl((t-8.3)/.15)*(1-.5*cl((t-9)/.5)) if not guc else 1
        c.save();c.translate(x+tit,Y+dy);c.scale(sx*(1+(1-ez2)*.6),sy*ez2)
        karakter(c,t,g_laptop((.40,.66,.92)),138,235,GRI,tur,((.6 if guc else -.6),0) if t<5 else (0,-.5),ko,0,(KR,AM)[i],.60,1.0,0,1)
        # aynı model adı etiketi
        kutu(c,-74,-60-50,148,34,8,BEYAZ,5);orta(c,"PRO 14",0,-84,26,CK);c.restore()
        if t>5.05:
            hy0=Y-76;hy=hy0-(385 if guc else 385)*kal
            hx=x
            if not guc and t>=8.2:
                hx=x;hy=Y-110-160*math.sin(math.pi*cl((t-8.2)/.22))-90*cl((t-8.2)/.22) if t<8.42 else Y-206 if t<8.95 else Y-206+196*cl((t-8.95)/.25)
            if 5.4<t and (guc or t<8.2):
                for s in(-1,1):uzuv(c,(x+tit+s*132,Y-175),(x+tit+s*(205 if kal>.3 else 190),Y-190-120*kal),(x+tit+s*118,hy+s*118*rot),14,GRI)
            u=cl((t-5.0)/.35);halter(c,hx+tit,hy-900*(1-u)**2,rot,(KR,AM)[i])
            if 5.4<t and (guc or t<8.2):
                for s in(-1,1):el(c,x+tit+s*118,hy+s*118*rot,16)
        if t>2.9:
            k=back((t-2.9-i*.25)/.35) if t>2.9+i*.25 else 0
            if k>0:
                for j,(s1,s2,ta) in enumerate((("RAM 16 GB","RAM 8 GB",2.9),("SSD 512 GB","SSD 256 GB",3.7))):
                    q=back((t-ta-i*.25)/.35) if t>ta+i*.25 else 0
                    if q>0:c.save();c.translate(x,1560+j*92);c.scale(q,q);etiket(c,0,s1 if guc else s2,YESIL if guc else (.95,.75,.45));c.restore()
        if not guc and 5.6<t<8.2:
            for d in range(2):
                u=(t*1.6+d*.5)%1;c.save();c.translate(x-170+d*340,1060+u*110);c.move_to(0,-20);c.curve_to(20,8,14,24,0,24);c.curve_to(-14,24,-20,8,0,-20);fs(c,(.55,.8,.95),6);c.restore()
    patla(c,t,8.32,795,1300,260)
    yazilar(c,t,[(.15,["İki teklif,","aynı model adı."]),(2.8,["Ama içleri","farklı."]),(5.0,["Aynı işi","kaldırabilir mi?"]),(8.3,["Teklifte parça","numarası isteyin."])],11.6)
calistir(sahne,11.6,[5.35,8.32],efekt=[(.5,"boing"),(.85,"boing"),(2.9,"pop"),(3.15,"pop"),(3.7,"pop"),(3.95,"pop"),(5.45,"boing"),(5.6,"dus"),(6.6,"dus"),(8.3,"boing"),(9.0,"tik")],anlar=[.6,1.8,3.3,4.6,5.3,6.2,7.6,8.5,10,15],
    ipucu=dict(baslik=["Doğru modeli", "birlikte seçelim."],madde=["Lenovo, Dell, HP notebook", "Toplu alım teklifi", "Garanti seçenekleri"],anlatan=(lambda t:g_laptop((.40,.66,.92)),128,215,GRI,.60,1.0),dinleyen=(lambda t:g_laptop((.40,.66,.92)),118,190,GRI,.60,1.0),renk=(.42,.24,.34)))
