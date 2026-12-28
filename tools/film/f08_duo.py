from motor import *
PW,PH=430,605   # bir yarının ölçüsü (genel katlanır telefon çizimi)
SAT=[("Ocak-Mart",.55),("Nisan-Haz.",.72),("Tem.-Eylül",.48),("Ekim-Aralık",.9)]
KOYU=(.35,.37,.40);ACIK=(.86,.85,.81)
def mail(c,dolu,bas):
    c.rectangle(0,0,PW,PH);c.set_source_rgb(*INK);c.fill()
    font(c,40);c.move_to(34,78);c.set_source_rgb(*DK);c.show_text("Yeni e-posta")
    font(c,28,False);c.move_to(34,136);c.set_source_rgb(*KOYU);c.show_text("Konu: Yıl sonu raporu")
    c.rectangle(34,158,PW-68,3);c.set_source_rgb(*ACIK);c.fill()
    for i,w in enumerate((330,290)):rr(c,34,188+i*34,w,14,7,ACIK)
    for i in range(4):
        k=cl(dolu-i)
        rr(c,34,276+i*52,362,40,8,ACIK)
        if k>0:rr(c,34,276+i*52,362*SAT[i][1]*eo(k),40,8,AM)
    s=1-.1*max(0,1-abs(bas)/.15)
    c.save();c.translate(PW-122,PH-62);c.scale(s,s);rr(c,-88,-34,176,68,34,DK if bas<0 else AM);orta(c,"Gönder" if bas<0 else "Gitti",0,12,34,INK if bas<0 else DK);c.restore()
def tablo(c,sec):
    c.rectangle(0,0,PW,PH);c.set_source_rgb(.98,.975,.955);c.fill()
    font(c,40);c.move_to(34,78);c.set_source_rgb(*DK);c.show_text("Satış tablosu")
    for i,(a,v) in enumerate(SAT):
        y=112+i*112
        if i==sec:rr(c,20,y,PW-40,100,12,(.98,.88,.66))
        font(c,30,False);c.move_to(36,y+38);c.set_source_rgb(*KOYU);c.show_text(a)
        rr(c,36,y+56,358,24,12,ACIK);rr(c,36,y+56,358*v,24,12,AM if i==sec else (.62,.65,.68))
def panel(c,x,w,f,*a):
    """yarım gövde: x'ten başlar, w görünen genişlik (katlanırken daralır)"""
    if w<3:return
    c.save();c.translate(x,0);c.scale(w/PW,1);rr(c,-13,-13,PW+26,PH+26,40,DK)
    c.new_sub_path()
    for cx,cy,s in((PW-28,28,-90),(PW-28,PH-28,0),(28,PH-28,90),(28,28,180)):c.arc(cx,cy,28,math.radians(s),math.radians(s+90))
    c.close_path();c.clip();f(c,*a);c.restore()
def sahne(c,t):
    y=1420;zemin(c)
    k=io((t-3.5)/1.0);aci=math.pi*k;co=math.cos(aci)
    mx=325+215*k
    dolu=(t-6.1)/.42;bas=t-8.0
    c.save();c.translate(0,y-PH-13)
    sec=int(dolu) if 0<=dolu<4 else -1
    if k>0:panel(c,mx,PW,tablo,sec)
    if co>0:
        # kapalı ekran: uygulamalar arasında gidip gelme
        n=int(t/.62) if t<3.3 else 5
        f=(lambda c:mail(c,0,-9)) if n%2==0 else (lambda c:tablo(c,-1))
        panel(c,mx,PW*co,f)
        u=(t%.62)/.18
        if t<3.3 and u<1 and n>0:
            c.save();c.rectangle(mx,0,PW,PH);c.clip();rr(c,mx-20,PH*eo(u),PW+40,PH,0,DK,.55);c.restore()
    else:panel(c,mx+PW*co,-PW*co,mail,dolu,bas)
    if k>=1:c.rectangle(mx-1.5,0,3,PH);c.set_source_rgb(*DK);c.fill()
    # tablodan maile geçen satır
    for i in range(4):
        u=dolu-i+.55
        if 0<u<1:
            e=io(u);x=mx+36+(34-PW-36)*e;yy=168+i*112+(276+i*52-168-i*112)*e-50*math.sin(math.pi*e)
            rr(c,x,yy,362*SAT[i][1],34,10,AM)
    c.restore()
    if bas>0:buyu(c,mx-PW/2,y-PH-88,bas/.4,onay)
    block(c,t,.15,3.2,[("Yıl sonu raporu:",INK),("mail, tablo,",INK),("mail, tablo.",AM)],112,y=350)
    block(c,t,3.5,5.7,[("iPhone Duo'da",INK),("ekran açılıyor.",AM)],116)
    block(c,t,5.9,8.7,[("İki uygulama",INK),("yan yana.",AM)])
    block(c,t,8.9,20,[("Şirket alımı için",INK),("bize yazın.",AM)],116)
calistir(sahne,11.5,[4.45,8.0],anlar=[.4,1.0,3.75,4.1,5,6.6,7.4,8.3,10.5,15])
