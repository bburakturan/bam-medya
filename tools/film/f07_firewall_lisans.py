from motor import *
def ucgen(c):
    c.move_to(0,-34);c.line_to(32,24);c.line_to(-32,24);c.close_path();c.set_source_rgb(*KR);c.set_line_join(1);c.set_line_width(12);c.fill_preserve();c.stroke();rr(c,-4,-18,8,24,4,INK);circ(c,0,16,5,INK)
def duvar(c,bitti,t):
    rr(c,-95,-420,190,420,18,DK)
    for i in range(5):
        for j in range(2):rr(c,-78+(j*80 if i%2==0 else j*80),-400+i*66,74,56,6,(.36,.40,.45) if (i+j)%2 else (.31,.345,.39))
    circ(c,-40,-34,11,AM);circ(c,0,-34,11,AM if not bitti else KR);circ(c,40,-34,11,AM if t%.4<.2 else MID)
def etiket(c,bitti):
    rr(c,-150,-46,300,92,46,AM if not bitti else MID);orta(c,"Lisans aktif" if not bitti else "Süresi doldu",0,14,42,DK if not bitti else INK)
def sahne(c,t):
    y=1420;zemin(c);B=4.0;yol=y-215
    n=0
    hit=0
    for i in range(24):
        t0=-1.6+i*.55;u=t-t0
        if u<0:continue
        kotu=i%3==1;x=-40+330*u;gecis=t0+(445+40)/330
        c.save()
        if kotu and gecis<B:              # lisans varken geri seker
            w=t-gecis
            if w>0:
                if w>1.1:c.restore();continue
                c.translate(445-300*w,yol-380*w+760*w*w);c.rotate(-5*w)
            else:c.translate(x,yol)
        else:
            if x>850:
                if kotu:hit=1
                c.restore();continue
            c.translate(x,yol+0)
        ucgen(c) if kotu else circ(c,0,0,24,INK);c.restore()
    at(c,540,y,duvar,t>B,t)
    c.save();c.translate(540,y-490);k=1+.18*math.sin(math.pi*cl((t-B)/.3));c.scale(k,k);etiket(c,t>B);c.restore()
    c.save();c.translate(915,y);c.scale(1.05,1.05);laptop(c,1)
    if hit:rr(c,-103,-154,206,136,4,KR)
    c.restore()
    if hit:buyu(c,915,y-215,1,lambda c:None)
    block(c,t,.15,2.6,[("Firewall",INK),("çalışıyor.",AM)])
    block(c,t,2.8,5.4,[("Lisansın",INK),("süresi doldu.",AM)])
    block(c,t,5.6,9.0,[("Cihaz kapanmaz,",INK),("yeni tehditleri",INK),("tanımaz.",AM)],108,y=350)
    block(c,t,9.2,20,[("Bitiş tarihini",INK),("takvime yazın.",AM)])
calistir(sahne,12,[4],anlar=[.6,1.6,2.2,3.4,4.15,5,6.2,8,10.5,15])
