from cizgi import *
PW,PH=360,490;Y=1420
def oda(c,x,w,col,yan):
    if w<3:return
    c.save();c.translate(x,0);c.scale(w/PW,1)
    kutu(c,-14,-14,PW+28,PH+14,38,(.20,.22,.26),9)
    yol(c,0,0,PW,PH-14,26);c.clip();c.set_source_rgb(*col);c.paint()
    c.rectangle(0,PH-58,PW,60);c.set_source_rgb(*(v*.86 for v in col));c.fill()
    c.restore()
def ekran(c,x,w):yol(c,x,0,w,PH-14,26);c.clip()
MAVI=(.74,.87,.93);SEFT=(.98,.87,.72)
def lerp(t,k):
    """k: [(an,değer)...] yumuşak geçiş"""
    if t<=k[0][0]:return k[0][1]
    for (a,u),(b,v) in zip(k,k[1:]):
        if t<b:return u+(v-u)*io((t-a)/(b-a))
    return k[-1][1]
def kollar(c,t,hop,el,ust):
    """ust=0: telefonun arkasındaki kollar, ust=1: öndeki eller"""
    for s in(-1,1):
        if t<4.35:hx,hy=540+s*226,1402;q=(540+s*330,1290)
        elif t>10.0:hx=540+s*(430-30*math.sin(t*12)*(el>.9));hy=1402+(700-1402)*el-hop;q=(540+s*420,1080)
        else:k=eo((t-4.35)/.3);hx=540+s*(238+214*k);hy=1402;q=(540+s*(330+110*k),1200)
        if not ust:uzuv(c,(540+s*205,1010-hop),q,(hx,hy),50,KR)
        else:elips(c,hx,hy,37,30,TEN,8)
def sahne(c,t):
    ofis(c,t)
    ac=back((t-4.35)/.55) if t>4.35 else 0
    sars=math.sin(t*70)*7 if 3.5<t<4.35 else 0
    if t>=4.35:sars=math.sin(t*50)*12*max(0,1-(t-4.35)/.5)
    # insan
    sinir=t<4.2
    yz="merak" if t<1.3 else "yorgun" if t<4.3 else "saskin" if t<6.0 else "merak" if t<10.2 else "mutlu"
    zx=lerp(t,[(8.95,540),(9.3,540)])
    bak=(math.sin(t*7)*.9,.8) if 1.3<t<4.2 else (0,.9)
    ru=(t-9.2)/1.25                       # zarfın uçuşu
    if 0<ru<1:bak=(math.cos(-math.pi/2+ru*5.2)*.9,-.6)
    hop=abs(math.sin((t-10.2)*6))*26 if t>10.2 else 0
    zip_=max(0,1-abs(t-4.7)/.3)
    el=io((t-10.1)/.35)
    c.save();c.translate(540,768-hop-26*zip_+4*math.sin(t*2.5));insan(c,t,yz,bak,el,zip_+hop/40)
    if 1.6<t<4.3:
        u=(t*1.4)%1;c.save();c.translate(128+u*14,-60+u*90);c.move_to(0,-20);c.curve_to(20,8,14,24,0,24);c.curve_to(-14,24,-20,8,0,-20);fs(c,(.55,.8,.95),6);c.restore()
    c.restore()
    masa(c,Y)
    kollar(c,t,hop,el,0)
    # telefon
    sq=1
    if 4.0<t<4.35:sq=1-.13*io((t-4.0)/.3)
    elif t>=4.35:sq=1+.10*math.exp(-6*(t-4.35))*math.cos(22*(t-4.35))
    aci=math.pi*min(ac,1);co=math.cos(aci);mx=360+180*min(ac,1)+0
    c.save();c.translate(540+sars,Y);c.scale(2-sq,sq);c.translate(-540,-PH)
    if ac>0:oda(c,mx,PW,SEFT,1)
    if co>0:oda(c,mx,PW*co,MAVI,0)
    else:oda(c,mx+PW*co,-PW*co,MAVI,0)
    if t<4.35:
        c.save();ekran(c,360,PW);zem=PH-34
        # zarf ve tablo itişir
        if t<1.45:ex,es=540,1;ey=zem-abs(math.sin(t*6))*18
        else:ex=lerp(t,[(1.45,540),(1.6,428),(2.1,428),(2.35,486),(2.85,486),(3.05,420),(3.6,434)]);es=lerp(t,[(1.45,1),(1.6,.52),(2.1,.55),(2.35,1.05),(2.85,1.0),(3.05,.5),(3.6,.68)]);ey=zem
        zy="normal" if t<1.4 else "ezik" if t<2.1 or 2.95<t<3.5 else "kizgin"
        ez(c,ex,ey,es,2-es if es<1 and es>.8 else 1+(1-es)*.35,0,zarf,t,zy,(.7 if t>1.3 else 0,-.3 if 1.1<t<1.5 else 0),.6 if t<1.4 else 0)
        if t>1.25:
            u=(t-1.25)/.22;ty=zem-620*(1-u*u) if u<1 else zem
            ts=lerp(t,[(1.47,1.25),(1.75,1.0),(2.1,1.0),(2.35,.5),(2.85,.52),(3.05,1.05),(3.6,.72)]) if u>=1 else .85
            tx=lerp(t,[(1.25,600),(2.1,610),(2.35,664),(2.85,662),(3.05,612),(3.6,640)])
            ez(c,tx,ty,ts,1/ts if ts>1 else 1+(1-ts)*.3,0,tablo,t,"normal" if t<1.9 else "ezik" if 2.2<t<2.9 else "kizgin",(-.8,0),0)
        c.restore()
        if 3.5<t:
            for i in range(3):duman(c,390+i*150,-40-60*((t*2+i*.3)%1),26,1-((t*2+i*.3)%1))
    c.restore()
    # açıldıktan sonra karakterler
    if t>=4.35:
        zem=Y-34
        sx=lerp(t,[(4.4,470),(5.0,400),(5.6,400),(6.0,352)]);tx=lerp(t,[(4.4,620),(5.0,690),(5.6,690),(6.0,728)])
        yu=t*18 if 5.55<t<6.05 else 0
        ah=max(0,math.sin((t-4.4)*math.pi/.6))*70 if t<5.0 else abs(math.sin((t-6.1)*7))*30 if 6.1<t<7.0 else 0
        att=[7.1,7.75,8.4];renk=[KR,AM,(.36,.6,.85)]
        verdi=sum(t>a for a in att);yaka=sum(t>a+.45 for a in att)
        kolT=0
        for a in att:kolT=max(kolT,math.sin(math.pi*cl((t-a+.18)/.4)))
        ty="saskin" if t<5.5 else "mutlu" if t<7 or t>9.1 else "normal"
        th=abs(math.sin((t-10.2)*7))*60 if t>10.2 else 0
        ez(c,tx,zem-ah-th,1,1+.06*math.sin(t*9),0,tablo,t,ty,(-.8 if t>6 else .5*math.sin(t*9),0),max(kolT,1 if t>10.2 else 0),yu,verdi)
        for a,k in zip(att,renk):
            u=(t-a)/.45
            if 0<u<1:
                x=tx-130+(sx+20-tx+130)*u;yy=zem-230-230*math.sin(math.pi*u)+40*u
                c.save();c.translate(x,yy);c.rotate(u*9);kutu(c,-22,-26,44,52,8,k,7);c.restore()
        # zarf
        sis=0
        for a in att:
            v=t-a-.45
            if v>0:sis+=.33+.35*math.exp(-9*v)*math.cos(20*v)
        if t<9.2:
            cok=io((t-8.95)/.2)
            ez(c,sx,zem-ah,1+.25*cok,1-.3*cok,0,zarf,t,"saskin" if t<5.5 else "mutlu" if t<7 or t>8.85 else "normal",(.8 if t>6 else .5*math.sin(t*9),-.4 if 7<t<8.9 else 0),.8 if 6.1<t<8.9 else 0,sis,yu)
        elif ru<1.05:
            def yolu(u):
                an=math.pi*.75+u*5.4;R=250+60*u
                p=(540+R*math.cos(an)*1.15,800+R*math.sin(an)*.72)
                b=cl(u/.18);q=(sx+(p[0]-sx)*b,zem-140+(p[1]-zem+140)*b)
                e=cl((u-.72)/.28);return (q[0]+(1250-q[0])*e*e,q[1]+(-100-q[1])*e*e*.6)
            for i in range(9):
                v=ru-.045*(i+1)
                if v>0:x,yy=yolu(v);duman(c,x,yy,30-2*i,.95-i*.1)
            x,yy=yolu(ru);x2,y2=yolu(ru+.02);rot=math.atan2(y2-yy,x2-x)+math.pi/2
            c.save();c.translate(x,yy);c.rotate(rot);c.scale(.8,.95);c.translate(0,130);zarf(c,t,"mutlu",(0,0),-.2,.99);c.restore()
    # açılma patlaması
    v=(t-4.62)/.5
    if 0<v<1:
        for i in range(10):
            a=i*math.pi/5+.2;q=330+260*eo(v);yildiz(c,540+q*math.cos(a),1160+q*.8*math.sin(a),34*(1-v)+6,(AM,KR,YESIL)[i%3],a+v*4)
    kollar(c,t,hop,el,1)
    if t>10.2:
        for i in range(46):
            q=t-10.2-(i%6)*.05
            if q>0:
                x=(i*197)%1080+30*math.sin(q*5+i);yy=1330-1400*q+650*q*q+(i*53)%200
                if yy<520 and x<930:continue
                c.save();c.translate(x,yy);c.rotate(q*6+i);rr(c,-11,-6,22,12,3,(AM,KR,YESIL,BEYAZ)[i%4]);c.restore()
    # yazı
    block(c,t,.15,4.0,[("Mail ile tablo",BEYAZ),("ekrana sığmıyor.",AM)],112,y=350)
    block(c,t,4.4,6.0,[("iPhone Duo",BEYAZ),("açıldı.",AM)],y=350)
    block(c,t,6.1,8.8,[("Artık herkesin",BEYAZ),("yeri var.",AM)],y=350)
    block(c,t,8.95,10.2,[("Rapor",BEYAZ),("yolda.",AM)],y=350)
    block(c,t,10.3,20,[("Şirket alımı için",BEYAZ),("bize yazın.",AM)],112,y=350)
if __name__=="__main__":
    calistir(sahne,12.6,[1.47,4.62],efekt=[(.3,"pop"),(1.15,"dus"),(1.5,"boing"),(2.15,"boing"),(2.9,"boing"),(4.35,"boing"),(6.1,"pop"),(6.55,"pop"),(7.1,"dus"),(7.55,"tik"),(7.75,"dus"),(8.2,"tik"),(8.4,"dus"),(8.85,"tik"),(9.2,"vin"),(10.25,"pop"),(10.4,"pop")],anlar=[1.0,1.7,2.6,4.5,5.2,6.7,8.7,9.5,10.0,11.2])
