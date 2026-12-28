from motor import *
def mid(c,s,x,y,z,col=INK,b=True):
    font(c,z,b);c.move_to(x-c.text_extents(s)[4]/2,y);c.set_source_rgb(*col);c.show_text(s)
def sunucu(c,t,yeni,canli):
    rr(c,-170,-560,340,560,16,DK if not yeni else (.86,.86,.83))
    for i in range(6):
        y=-530+i*76;rr(c,-146,y,292,60,8,(.23,.25,.275) if not yeni else (.24,.26,.29))
        for j in range(5):rr(c,-128+j*26,y+18,16,24,3,MID)
        on=.5+.5*math.sin(t*(5+i)+i*2)
        circ(c,92,y+30,8,tuple(b+(a-b)*on*canli for a,b in zip(AM,MID)));circ(c,120,y+30,8,tuple(b+(a-b)*(1-on)*canli for a,b in zip(AM,MID)))
    rr(c,-146,-62,292,40,6,MID);mid(c,"2016" if not yeni else "YENİ",0,-31,30)
def paket(c,x,y,a=1):         # inen güncelleme paketi
    c.save();c.translate(x,y);rr(c,-46,-46,92,92,16,AM,a);c.set_source_rgba(*DK,a);c.set_line_width(11);c.set_line_cap(1);c.set_line_join(1)
    c.move_to(0,-22);c.line_to(0,20);c.move_to(-19,2);c.line_to(0,22);c.line_to(19,2);c.stroke();c.restore()
AY=["EKİM","KASIM","ARALIK","OCAK"]
def takvim(c,t):
    rr(c,-150,-300,300,300,20,INK);rr(c,-150,-300,300,78,20,AM);c.rectangle(-150,-240,300,24);c.set_source_rgb(*AM);c.fill()
    for x in(-80,80):rr(c,x-8,-322,16,46,8,DK)
    u=max(0,min(3,(t-3.6)/.4));i=int(u);f=u-i
    def yap(k):mid(c,AY[k],0,-236,46,DK);mid(c,"12" if k==3 else "",0,-82,150,DK);mid(c,"2027" if k==3 else "2026",0,-26 if k==3 else -90,44 if k==3 else 80,(.35,.37,.40))
    yap(i)
    if f>0 and i<3:       # kopan sayfa
        c.save();c.translate(260*f,-120*math.sin(f*3)+300*f*f);c.rotate(.9*f);rr(c,-140,-210,280,200,14,(.99,.98,.95),1-f);c.restore()
def sahne(c,t):
    y=1420
    c.rectangle(0,y,W,12);c.set_source_rgb(*MID);c.fill()
    g=io((t-8.6)/.8);n=io((t-8.9)/.9)
    x0=540-190*io((t-2.9)/.6)
    # paketler: 5. saniyeye kadar gelir, sonra kesilir, yeni sunucuyla tekrar başlar
    canli=1-.75*io((t-5.2)/.6)
    c.save();c.rectangle(0,730,W,H);c.clip()
    for b in range(12):
        t0=.3+b*1.0
        if t0>4.4 and t0<9.9:continue
        u=(t-t0)/.75
        if 0<u<1:paket(c,x0 if t0<5 else 540,200+u*u*(y-560-200)+40,1)
    c.restore()
    c.save();c.rectangle(0,0,W,y+1);c.clip()
    if g<1:at(c,x0-900*g,y,sunucu,t,False,canli)
    if n>0:at(c,540+900*(1-n),y,sunucu,t,True,1)
    if t>2.8 and g<1:at(c,790-1100*g,y+fall(t,3.3),takvim,t)
    c.restore()
    block(c,t,.15,2.9,[("Windows Server",INK),("2016 hâlâ",INK),("çalışıyor.",INK)],116)
    block(c,t,3.0,5.5,[("Ama takvimde",INK),("bir tarih var.",AM)],116)
    block(c,t,5.6,8.6,[("Ücretsiz güvenlik",INK),("güncellemeleri",INK),("bitiyor.",AM)],108)
    block(c,t,8.8,20,[("Geçişi",INK),("önceden planlayın.",AM)],100)
calistir(sahne,12.0,[3.3,9.7],anlar=[.9,2.2,3.45,4.2,5.2,7,8.95,9.6,11,15])
