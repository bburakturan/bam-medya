"""Çizgi film stili: konturlu, mimikli karakterler. Örnek: f09_duo_cizgi.py"""
from motor import *
CK=(.07,.08,.10)          # kontur
DUVAR=(.16,.33,.38);AHSAP=(.72,.47,.29);BEYAZ=(.99,.98,.95);YESIL=(.42,.74,.52);TEN=(.93,.72,.56);SAC=(.20,.13,.11);AGIZ=(.45,.10,.12);DIL=(.93,.45,.43)
def fs(c,col,lw=8):
    c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*CK);c.set_line_width(lw);c.set_line_join(1);c.stroke()
def yol(c,x,y,w,h,r):
    c.new_sub_path()
    for cx,cy,s in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):c.arc(cx,cy,r,math.radians(s),math.radians(s+90))
    c.close_path()
def kutu(c,x,y,w,h,r,col,lw=8):yol(c,x,y,w,h,r);fs(c,col,lw)
def elips(c,x,y,a,b,col,lw=8):
    c.save();c.translate(x,y);c.scale(a,b);c.new_sub_path();c.arc(0,0,1,0,7);c.restore();fs(c,col,lw)
def uzuv(c,p,q,r,w,col):
    """p'den r'ye, q üzerinden kıvrılan kol/bacak"""
    for ww,k in((w+14,CK),(w,col)):
        c.move_to(*p);c.curve_to(p[0]+(q[0]-p[0])*.66,p[1]+(q[1]-p[1])*.66,r[0]+(q[0]-r[0])*.66,r[1]+(q[1]-r[1])*.66,*r)
        c.set_line_cap(1);c.set_line_width(ww);c.set_source_rgb(*k);c.stroke()
def goz(c,x,y,r,bx,by,kapak=0,kas=0,kc=CK):
    """bx,by: bakış -1..1; kapak 0 açık 1 kapalı; kas: + üzgün, - kızgın (açı), None yok"""
    if kapak>.9:
        c.new_sub_path();c.arc(x,y-r*.2,r*.8,.35,math.pi-.35);c.set_source_rgb(*CK);c.set_line_width(9);c.set_line_cap(1);c.stroke()
    else:
        elips(c,x,y,r,r*1.18*(1-kapak*.6),BEYAZ,6);circ(c,x+bx*r*.42,y+by*r*.5,r*.46,CK);circ(c,x+bx*r*.42-r*.14,y+by*r*.5-r*.17,r*.15,BEYAZ)
def kas(c,x,y,w,aci,yan,col=CK):
    c.save();c.translate(x,y);c.rotate(aci*yan);cizgi(c,[(-w,0),(w,0)],13,col);c.restore()
def agiz(c,x,y,w,tur,t=0):
    c.set_line_cap(1);c.set_line_join(1)
    if tur=="gul":
        c.new_sub_path();c.arc(x,y-w*.15,w,.0,math.pi);c.close_path();fs(c,AGIZ,7)
        c.save();c.new_sub_path();c.arc(x,y-w*.15,w-4,0,math.pi);c.close_path();c.clip();circ(c,x,y+w*.95,w*.62,DIL);c.restore()
    elif tur=="tebessum":c.new_sub_path();c.arc(x,y-w*.6,w,.5,math.pi-.5);c.set_source_rgb(*CK);c.set_line_width(9);c.stroke()
    elif tur=="o":elips(c,x,y+w*.2,w*.5,w*.68,AGIZ,7)
    elif tur=="zik":
        cizgi(c,[(x-w+i*w/3,y+(-1)**i*w*.16) for i in range(7)],9,CK)
    elif tur=="dis":
        yol(c,x-w*.8,y-w*.3,w*1.6,w*.62,w*.28);fs(c,BEYAZ,7)
        for i in(-1,0,1):cizgi(c,[(x+i*w*.4,y-w*.27),(x+i*w*.4,y+w*.3)],4,CK)
def ez(c,x,y,sx,sy,rot,f,*a):
    """ayak noktasından ez/uzat"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(sx,sy);f(c,*a);c.restore()
def zarf(c,t,yuz,bak=(0,0),kol=0,sis=0,yuru=0):
    """zarf karakteri: ayaklar 0,0. kol -1 aşağı..1 yukarı"""
    a=math.sin(yuru)*22
    for s in(-1,1):uzuv(c,(s*38,-62),(s*44,-34),(s*42+a*s,-12),13,INK);elips(c,s*52+a*s,-9,25,13,KR,7)
    h=150+sis*26;w=108+sis*12
    for s in(-1,1):uzuv(c,(s*(w-6),-h*.62),(s*(w+44),-h*.62+20-40*kol),(s*(w+46),-h*.62+46-120*kol),13,INK);circ(c,s*(w+46),-h*.62+46-120*kol,15,CK);circ(c,s*(w+46),-h*.62+46-120*kol,10,INK)
    kutu(c,-w,-60-h,2*w,h,18,INK)
    cizgi(c,[(-w+8,-54-h),(0,-60-h*.80),(w-8,-54-h)],8,CK)
    yy=-60-h*.5
    if yuz=="mutlu":ga,ta,k=1,"gul",0
    elif yuz=="kizgin":ga,ta,k=0,"dis",-.4
    elif yuz=="ezik":ga,ta,k=0,"zik",.4
    elif yuz=="saskin":ga,ta,k=0,"o",None
    else:ga,ta,k=0,"gul",None
    for s in(-1,1):
        goz(c,s*36,yy,23,*bak,kapak=ga)
        if k is not None and not ga:kas(c,s*38,yy-34,20,k,s)
    agiz(c,0,yy+42,24,ta)
    for s in(-1,1):c.set_source_rgba(*KR,.45);c.arc(s*72,yy+34,13,0,7);c.fill()
def tablo(c,t,yuz,bak=(0,0),kol=0,yuru=0,verdi=0):
    a=math.sin(yuru)*22
    for s in(-1,1):uzuv(c,(s*38,-62),(s*44,-34),(s*42+a*s,-12),13,YESIL);elips(c,s*52+a*s,-9,25,13,AM,7)
    w,h=92,206
    for s in(-1,1):uzuv(c,(s*(w-6),-160),(s*(w+44),-140-40*kol),(s*(w+44),-112-120*kol),13,YESIL);circ(c,s*(w+44),-112-120*kol,15,CK);circ(c,s*(w+44),-112-120*kol,10,YESIL)
    kutu(c,-w,-60-h,2*w,h,18,YESIL)
    kutu(c,-w+16,-60-h+122,2*w-32,68,8,BEYAZ,5)
    for i,(v,k) in enumerate(((26,KR),(46,AM),(36,(.36,.6,.85)))):
        if i>=verdi:rr(c,-w+34+i*42,-60-h+184-v,30,v,4,k)
    yy=-60-h+48
    if yuz=="mutlu":ga,ta,k=1,"gul",None
    elif yuz=="kizgin":ga,ta,k=0,"dis",-.4
    elif yuz=="ezik":ga,ta,k=0,"zik",.4
    elif yuz=="saskin":ga,ta,k=0,"o",None
    else:ga,ta,k=0,"tebessum",None
    for s in(-1,1):
        goz(c,s*34,yy,22,*bak,kapak=ga)
        if k is not None and not ga:kas(c,s*36,yy-36,18,k,s)
    agiz(c,0,yy+46,22,ta)
def insan(c,t,yuz,bak=(0,0),el=0,yay=0):
    """masa arkasındaki kişi; kafa merkezi 0,0. el 0 masada..1 havada; yay: saç zıplaması"""
    kutu(c,-52,70,104,110,24,TEN)
    c.move_to(-250,640);c.curve_to(-250,230,-190,150,-60,142);c.line_to(60,142);c.curve_to(190,150,250,230,250,640);c.close_path();fs(c,KR,9)
    c.move_to(-60,140);c.line_to(0,214);c.line_to(60,140);fs(c,BEYAZ,7)
    for s in(-1,1):elips(c,s*112,6,25,33,TEN,8)
    c.new_sub_path();c.move_to(-108,-40);c.curve_to(-116,70,-70,118,0,118);c.curve_to(70,118,116,70,108,-40);c.curve_to(100,-130,-100,-130,-108,-40);c.close_path();fs(c,TEN,9)
    y=-yay*26
    c.move_to(-118,-22);c.curve_to(-140,-120+y,-90,-172+y,-20,-160+y);c.curve_to(0,-200+y,60,-190+y,50,-158+y);c.curve_to(120,-150+y,136,-90+y,116,-22);c.curve_to(96,-60,70,-78,20,-70);c.curve_to(-30,-62,-80,-74,-118,-22);c.close_path();fs(c,SAC,9)
    k={"yorgun":(.4,.3,"zik"),"saskin":(0,.12,"o"),"mutlu":(1,.12,"gul"),"merak":(0,.0,"tebessum"),"kizgin":(.2,-.35,"dis"),"sinsi":(.4,-.35,"gul")}[yuz]
    for s in(-1,1):
        goz(c,s*44,4,29,*bak,kapak=k[0]);kas(c,s*46,-44-(14 if yuz in('saskin','mutlu') else 0),25,k[1],s,SAC)
    c.new_sub_path();c.arc(0,34,13,.3,math.pi-.3);c.set_source_rgb(*CK);c.set_line_width(8);c.stroke()
    agiz(c,0,72,34 if yuz!="yorgun" else 30,k[2])
def ofis(c,t):
    """duvar, karlı pencere, masa hariç arka plan"""
    c.set_source_rgb(*DUVAR);c.paint()
    kutu(c,710,690,290,330,14,(.10,.17,.30),12)
    c.save();c.rectangle(716,696,278,318);c.clip()
    for i,(x,h) in enumerate(((716,130),(780,190),(850,110),(910,170))):
        c.rectangle(x,1016-h,64,h);c.set_source_rgb(.17,.25,.40);c.fill()
        for k in range(6):
            if (i*7+k*3)%4:rr(c,x+12+(k%2)*24,1032-h+(k//2)*36,14,18,2,AM,.8)
    for i in range(34):
        x=716+(i*83+22*math.sin(t*1.3+i))%278;y=696+(i*57+t*(60+i%5*14))%318;circ(c,x,y,3+i%3,BEYAZ)
    c.restore();cizgi(c,[(855,696),(855,1014)],10,CK)
    # ışık zinciri
    c.move_to(0,650);c.curve_to(300,730,700,730,1080,650);c.set_source_rgb(*CK);c.set_line_width(5);c.stroke()
    for i in range(13):
        u=(i+.5)/13;x=1080*u;y=650+240*u*(1-u)*1.0+6
        on=(int(t*2)+i)%3==0;k=(KR,AM,YESIL)[i%3];elips(c,x,y+14,10,15,k if on else tuple(v*.55 for v in k),4)
    kutu(c,70,760,170,170,85,BEYAZ,12);cizgi(c,[(155,845),(155+48*math.sin(t*2.4),845-48*math.cos(t*2.4))],9,CK);cizgi(c,[(155,845),(155+30*math.sin(t*.2),845-30*math.cos(t*.2))],11,CK)
def masa(c,y=1420):
    c.rectangle(-20,y,1120,600);fs(c,AHSAP,10);c.rectangle(-20,y,1120,42);fs(c,(.84,.59,.38),10)
    for k in range(4):cizgi(c,[(60+k*270,y+130+k%2*90),(230+k*270,y+130+k%2*90)],6,(.62,.39,.23))
def yildiz(c,x,y,r,col,rot=0):
    c.save();c.translate(x,y);c.rotate(rot)
    for i in range(10):
        a=math.pi*i/5;q=r if i%2==0 else r*.45;(c.move_to if i==0 else c.line_to)(q*math.sin(a),-q*math.cos(a))
    c.close_path();fs(c,col,6);c.restore()
def duman(c,x,y,r,a=1):
    if a<=0:return
    c.push_group()
    for dx,dy,k in((-.6,.1,.7),(.6,.1,.7),(0,-.35,.85)):elips(c,x+dx*r,y+dy*r,r*k,r*k,BEYAZ,6)
    for dx,dy,k in((-.6,.1,.7),(.6,.1,.7),(0,-.35,.85)):circ(c,x+dx*r,y+dy*r,r*k-3,BEYAZ)
    c.pop_group_to_source();c.paint_with_alpha(a)

# ---------- genel karakter sistemi: her nesneye yüz, kol, bacak ----------
MOR=(.55,.40,.75);GOK=(.36,.62,.88);GRI=(.66,.70,.75);KOYUG=(.27,.31,.37);TURUNCU=(.95,.56,.25)
def yuz(c,x,y,o,tur,bak=(0,0),t=0):
    """tur: normal mutlu kizgin ezik saskin uykulu sinsi rahat"""
    c.save();c.translate(x,y);c.scale(o,o)
    kap,k,ag={"normal":(0,None,"gul"),"mutlu":(1,None,"gul"),"kizgin":(0,-.4,"dis"),"ezik":(0,.4,"zik"),"saskin":(0,None,"o"),"uykulu":(.75,.15,"tebessum"),"sinsi":(.45,-.45,"gul"),"rahat":(0,None,"tebessum")}[tur]
    if (t*.37)%1>.965 and kap==0:kap=1
    for s in(-1,1):
        goz(c,s*36,0,23,*bak,kapak=kap)
        if k is not None:kas(c,s*38,-37,21,k,s)
    agiz(c,0,46,25,ag);c.restore()
def el(c,x,y,r=16,col=BEYAZ):circ(c,x,y,r+5,CK);circ(c,x,y,r,col)
def karakter(c,t,govde,w,h,renk,tur,bak=(0,0),kol=(0,0),yuru=0,ayak=KR,fy=.55,o=1,fx=0,bacak=1,ust=None):
    """ayak noktası 0,0. govde(c,w,h): y -h..0 arası gövdeyi çizer. kol: (sol,sağ) -1 aşağı .. 1 yukarı, None: kol yok"""
    b=60 if bacak else 0
    if bacak:
        for s in(-1,1):
            a=math.sin(yuru+(0 if s<0 else math.pi));d=a*20;q=max(0,math.cos(yuru+(0 if s<0 else math.pi)))*16 if yuru else 0
            uzuv(c,(s*w*.4,-64),(s*w*.46,-36),(s*w*.44+d,-12-q),14,renk);elips(c,s*w*.44+d+s*9,-10-q,27,14,ayak,7)
    for s,k in((-1,kol[0]),(1,kol[1])):
        if k is None:continue
        y=-b-h*.5;hx=s*(w+46-6*abs(k));hy=y+52-122*k
        uzuv(c,(s*(w-8),y),(s*(w+44),y+22-44*k),(hx,hy),14,renk);el(c,hx,hy,14)
    c.save();c.translate(0,-b);govde(c,w,h);c.restore()
    yuz(c,fx,-b-h*fy,o,tur,bak,t)
    if ust:c.save();c.translate(0,-b-h);ust(c);c.restore()
def g_kutu(renk,r=20):return lambda c,w,h:kutu(c,-w,-h,2*w,h,r,renk)
def g_laptop(ek=GOK):
    def f(c,w,h):kutu(c,-w,-h,2*w,h-14,18,KOYUG);kutu(c,-w+16,-h+16,2*w-32,h-46,10,ek,5);kutu(c,-w-26,-24,2*w+52,26,12,GRI)
    return f
def g_monitor(ek=GOK):
    def f(c,w,h):kutu(c,-20,-50,40,46,4,GRI);kutu(c,-70,-16,140,18,8,GRI);kutu(c,-w,-h,2*w,h-44,18,KOYUG);kutu(c,-w+15,-h+15,2*w-30,h-74,10,ek,5)
    return f
def g_telefon(ek=YESIL):
    def f(c,w,h):kutu(c,-w,-h,2*w,h,26,KOYUG);kutu(c,-w+13,-h+16,2*w-26,h-32,16,ek,5)
    return f
def g_sunucu(renk,t,canli=1,ad=""):
    def f(c,w,h):
        kutu(c,-w,-h,2*w,h,16,renk)
        for i in range(3):
            y=-h*.36+i*h*.11;kutu(c,-w+18,y,2*w-36,h*.085,6,KOYUG,5)
            for j in range(3):circ(c,w-40-j*22,y+h*.042,6,AM if canli and math.sin(t*(6+i)+j*2)>0 else MID)
        if ad:kutu(c,-52,-h+14,104,38,10,BEYAZ,5);orta(c,ad,0,-h+43,28,CK)
    return f
def g_bulut(renk=BEYAZ):
    def f(c,w,h):
        P=[(-w*.62,-h*.34,h*.33),(w*.62,-h*.34,h*.33),(-w*.2,-h*.62,h*.40),(w*.32,-h*.56,h*.34),(0,-h*.3,h*.33)]
        for x,y,r in P:circ(c,x,y,r+8,CK)
        for x,y,r in P:circ(c,x,y,r,renk)
    return f
def g_virus(renk,t,n=11):
    def f(c,w,h):
        for i in range(n):
            a=i*2*math.pi/n+.12*math.sin(t*6+i);x,y=math.cos(a)*w*1.22,-h/2+math.sin(a)*h*.61
            cizgi(c,[(math.cos(a)*w*.8,-h/2+math.sin(a)*h*.4),(x,y)],20,CK);cizgi(c,[(math.cos(a)*w*.8,-h/2+math.sin(a)*h*.4),(x,y)],9,renk);circ(c,x,y,15,CK);circ(c,x,y,9,renk)
        elips(c,0,-h/2,w,h/2,renk,8)
    return f
def g_disk():
    def f(c,w,h):kutu(c,-w,-h,2*w,h,22,GRI);circ(c,w-26,-22,9,AM)
    return f
def biyik(c,x,y,o,col=SAC):
    c.save();c.translate(x,y);c.scale(o,o)
    for s in(-1,1):
        c.move_to(0,-6);c.curve_to(s*20,-26,s*52,-14,s*64,-22);c.curve_to(s*58,14,s*18,20,0,6);c.close_path();fs(c,col,5)
    c.restore()
def gozluk(c,x,y,o,cam=(.12,.14,.18)):
    c.save();c.translate(x,y);c.scale(o,o);cizgi(c,[(-74,-4),(74,-4)],9,CK)
    for s in(-1,1):kutu(c,s*37-32,-22,64,46,18,cam,7);cizgi(c,[(s*37-12,-8),(s*37+2,-14)],6,BEYAZ)
    c.restore()
def parti(c,x=0,y=0,k=AM):
    c.save();c.translate(x,y);c.move_to(-38,6);c.line_to(0,-88);c.line_to(38,6);c.close_path();fs(c,k,7);cizgi(c,[(-24,-26),(18,-40)],8,KR);circ(c,0,-90,17,CK);circ(c,0,-90,12,BEYAZ);c.restore()
def zipla(t,t0,sure=.45,yuk=700):
    """yukarıdan düşer, ezilir, toparlanır -> (dy, sx, sy); t0 yere değme anı"""
    u=t-t0
    if u<0:v=min(1,-u/sure);return -yuk*v*v,.92,1.1
    e=math.exp(-7*u)*math.cos(20*u);return 0,1+.32*e,1-.30*e
def konfeti(c,t,t0,n=46):
    for i in range(n):
        q=t-t0-(i%6)*.05
        if q>0:
            x=(i*197)%1080+30*math.sin(q*5+i);y=1330-1400*q+650*q*q+(i*53)%200
            if y<520 and x<930 or y>1960:continue
            c.save();c.translate(x,y);c.rotate(q*6+i);rr(c,-11,-6,22,12,3,(AM,KR,YESIL,BEYAZ)[i%4]);c.restore()
def patla(c,t,t0,x,y,R=300,n=10):
    v=(t-t0)/.5
    if 0<v<1:
        for i in range(n):
            a=i*2*math.pi/n+.2;q=R*.45+R*.7*eo(v);yildiz(c,x+q*math.cos(a),y+q*.8*math.sin(a),30*(1-v)+6,(AM,KR,YESIL)[i%3],a+v*4)
def yazilar(c,t,L,e):
    """L: [(an,[satır1,satır2],punto?)]; ilk satır beyaz, son satır sarı"""
    for i,x in enumerate(L):
        b=L[i+1][0]-.1 if i+1<len(L) else e+3;s=x[1]
        block(c,t,x[0],b,[(z,AM if j==len(s)-1 else BEYAZ) for j,z in enumerate(s)],x[2] if len(x)>2 else 112,y=350)
def sunucu_odasi(c,t):
    c.set_source_rgb(.15,.22,.36);c.paint()
    for x in(40,250,640,850):
        kutu(c,x,700,190,720,10,(.11,.16,.27),9)
        for i in range(9):
            rr(c,x+20,724+i*76,150,50,6,(.17,.24,.38));circ(c,x+140,749+i*76,6,YESIL if math.sin(t*(3+i%3)+x+i)>0 else MID)
    c.rectangle(-20,1420,1120,600);fs(c,(.32,.40,.54),10)
    for k in range(5):cizgi(c,[(540+(k-2)*180,1425),(540+(k-2)*420,1920)],6,(.25,.32,.45))
def sokak(c,t):
    """gece, bina önü"""
    c.set_source_rgb(.13,.17,.33);c.paint();circ(c,900,740,70,(.98,.93,.75));circ(c,875,722,60,(.13,.17,.33))
    for i in range(26):circ(c,(i*173)%1080,560+(i*97)%420,2+i%3*(.6+.4*math.sin(t*3+i)),BEYAZ)
    c.rectangle(-20,1420,1120,600);fs(c,(.27,.30,.42),10);c.rectangle(-20,1500,1120,20);c.set_source_rgb(.22,.25,.36);c.fill()
def insan2(c,t,tur,bak=(0,0),el_=0,yay=0,gomlek=GOK,sac=(.42,.20,.10),kiz=1):
    """ikinci kişi (uzun saçlı, renk değişir)"""
    if kiz:
        c.move_to(-122,-20);c.curve_to(-170,120,-150,200,-118,214);c.line_to(118,214);c.curve_to(150,200,170,120,122,-20);c.close_path();fs(c,sac,9)
    g=globals();eski=(g["KR"],g["SAC"]);g["KR"],g["SAC"]=gomlek,sac
    try:insan(c,t,tur,bak,el_,yay)
    finally:g["KR"],g["SAC"]=eski

# ---------- uzun film: hikâye + tahta sahnesi (yaklaşık 30 sn) ----------
import motor as _m
def iris(c,r,x=540,y=1150):
    """çizgi film geçişi: siyah perdede r yarıçaplı delik"""
    if r>1900:return
    c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.rectangle(0,0,W,H)
    if r>1:c.new_sub_path();c.arc(x,y,r,0,2*math.pi)
    c.set_source_rgb(*CK);c.fill();c.restore()
IA=[1.6,4.2,6.8];IS=10.6      # maddelerin çıkış anları, sahne süresi
def tahta(c,t,ip):
    """ip: dict(baslik=[s1,s2], madde=[3 satır], anlatan=(govde(t),w,h,renk,fy,o), dinleyen=aynı, renk=duvar)"""
    c.set_source_rgb(*ip.get("renk",DUVAR));c.paint()
    c.rectangle(-20,1440,1120,600);fs(c,AHSAP,10)
    for k in range(4):cizgi(c,[(60+k*270,1560+k%2*90),(230+k*270,1560+k%2*90)],6,(.62,.39,.23))
    kutu(c,70,580,940,480,18,(.72,.47,.29),10);kutu(c,98,608,884,424,10,(.13,.27,.23),7)
    n=sum(t>a for a in IA)
    for i,(a,s) in enumerate(zip(IA,ip["madde"])):
        u=(t-a)/.3
        if u<=0:continue
        y=690+i*132;q=max(back(u),.01)
        c.save();c.translate(172,y);c.scale(.62*q,.62*q);onay(c);c.restore()
        # tebeşir gibi soldan sağa yazılır
        z=50
        font(c,z)
        while c.text_extents(s)[4]>700:z-=2;font(c,z)
        c.save();c.rectangle(230,y-60,740*cl((t-a-.1)/.7),120);c.clip();c.move_to(238,y+17);c.set_source_rgb(*BEYAZ);c.show_text(s);c.new_path();c.restore()
    son=t>IA[2]+1.6
    yaz=any(0<t-a<.9 for a in IA)
    for j,(kim,x) in enumerate(((ip["anlatan"],300),(ip["dinleyen"],800))):
        g,w,h,renk,fy,o=kim
        dy,sx,sy=zipla(t,.45+j*.25,yuk=900)
        vur=max([0]+[math.exp(-6*(t-a))*abs(math.sin(9*(t-a))) for a in IA if t>a])
        z=(abs(math.sin((t-IA[2]-1.6)*7+j))*46 if son else vur*34)
        if j==0:
            tur="mutlu" if son else "normal";bak=(.6,-.8) if yaz else (.8,0);kol=(-.1,1) if yaz or son else (.0,.35+.25*math.sin(t*5))
            if son:kol=(1,1)
        else:
            tur="mutlu" if son else "saskin" if any(0<t-a<.8 for a in IA) else "normal";bak=(-.3,-.9);kol=(1,1) if son else (0,0)
        ez(c,x,1500+dy-z,sx,sy,0,karakter,t,g(t),w,h,renk,tur,bak,kol,0,(KR,AM)[j],fy,o)
    block(c,t,.1,60,[(ip["baslik"][0],BEYAZ),(ip["baslik"][1],AM)],112,y=350)
def calistir(sahne,e,vurus,ritim=5,efekt=(),anlar=None,ipucu=None,k=None):
    """ipucu verilirse: hikâye k kat yavaşlar, ardından tahta sahnesi gelir"""
    if not ipucu:return _m.calistir(sahne,e,vurus,ritim,efekt,anlar)
    k=k or 1.2;A=e*k;B=A+.5;E=B+IS
    def hepsi(c,t):
        if t<B:
            c.save();sahne(c,t/k);c.restore()
            if t>A:iris(c,1500*(1-io((t-A)/.42)))
        else:
            tahta(c,t-B,ipucu)
            if t-B<.5:iris(c,1500*io((t-B)/.45))
    v=[x*k for x in vurus]+[B+.45,B+.7]
    f=[(x*k,s) for x,s in efekt]+[(A,"vin"),(B+.45,"boing"),(B+.7,"boing")]+[z for a in IA for z in ((B+a,"pop"),(B+a+.35,"tik"))]+[(B+IA[2]+1.6,"boing")]
    _m.calistir(hepsi,E,v,ritim*k,f,[A*.35,A*.8,A+.2,B+.2,B+.9,B+2.2,B+4.7,B+7.3,B+9.4,E+2.5])
