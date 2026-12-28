from motor import *
def disk(c):
    rr(c,-130,-150,260,150,18,(.72,.74,.76));rr(c,-110,-132,220,86,10,(.62,.65,.68));orta(c,"YEDEK",0,-74,42,DK);circ(c,96,-24,8,AM)
def bulut(c):
    for x,y,r in((-90,0,62),(-10,-44,88),(88,-6,68)):circ(c,x,y,r,INK)
    rr(c,-152,0,308,62,31,INK);onay_y=c.save();c.translate(0,-10);c.scale(.8,.8);onay(c);c.restore()
def sahne(c,t):
    y=1420;zemin(c)
    kop=eo((t-8.7)/.6);dx=790+20*kop
    L=[(450,y-120),(560,y-60),(660,y-60)]
    kc=KR if t>5.4 else GR
    u=cl((t-5.7)/.8)
    if kop<=0:
        cizgi(c,L,14,GR)
        if t>5.5:
            def ara(u):
                return (450+110*u*2,y-120+60*u*2) if u<.5 else (560+100*(u-.5)*2,y-60)
            cizgi(c,[ara(i/20*u) for i in range(21)],14,KR)
        elif True:
            for i in range(4):
                v=(t*.7+i/4)%1;px=450+220*v;py=y-120+60*min(1,v*2)
                rr(c,px-15,py-15,30,30,6,AM)
    else:
        cizgi(c,[(450,y-120),(500,y-40-10*kop),(530,y-10)],14,GR)
    at(c,280,y,sunucu,t,"SUNUCU",1-.9*cl((t-5.4)/.2))
    at(c,dx,y,disk)
    buyu(c,280,y-590,(t-5.4)/.4,kilit)
    buyu(c,790,y-190,(t-6.5)/.4,kilit)
    if t>8.9:
        c.save();c.translate(790,y-480+8*math.sin(t*2)+fall(t,9.05,1100));c.scale(1.05,1.05);bulut(c);c.restore()
    block(c,t,.15,2.7,[("Her gece",INK),("yedek alınıyor.",AM)])
    block(c,t,2.9,5.2,[("Disk sunucuya",INK),("hep bağlı.",AM)])
    block(c,t,5.4,8.5,[("Fidye yazılımı",INK),("ikisini de kilitler.",AM)],106)
    block(c,t,8.7,20,[("Bir kopya",INK),("dışarıda dursun.",AM)],112)
calistir(sahne,11.8,[5.4,6.5,9.05],anlar=[1,2.2,3.8,5.6,6.1,7.2,8.9,9.6,11,15])
