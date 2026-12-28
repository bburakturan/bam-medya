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
    elif yuz=="kizgin":ga,ta,k=0,"dis",.4
    elif yuz=="ezik":ga,ta,k=0,"zik",-.4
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
    elif yuz=="kizgin":ga,ta,k=0,"dis",.4
    elif yuz=="ezik":ga,ta,k=0,"zik",-.4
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
    k={"yorgun":(.4,-.3,"zik"),"saskin":(0,-.12,"o"),"mutlu":(1,-.22,"gul"),"merak":(0,.0,"tebessum")}[yuz]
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
