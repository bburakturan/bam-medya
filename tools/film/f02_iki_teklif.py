from motor import *
G=(.62,.65,.68)
def mid(c,s,x,y,z,col=INK,b=True):
    font(c,z,b);c.move_to(x-c.text_extents(s)[4]/2,y);c.set_source_rgb(*col);c.show_text(s)
def kutu(c,k,harf):           # k: kapak açılma 0..1
    for s in(-1,1):
        c.save();c.translate(s*200,-250);c.scale(s,1);c.rotate(math.radians(150*k))
        c.rectangle(0,-10,-95,14);c.set_source_rgb(.70,.52,.34);c.fill();c.restore()
    if k<=0:c.rectangle(-200,-260,400,14);c.set_source_rgb(.70,.52,.34);c.fill()
    rr(c,-200,-250,400,250,6,(.80,.61,.41));c.rectangle(-28,-250,56,90);c.set_source_rgb(.70,.52,.34);c.fill()
    rr(c,-150,-140,300,96,8,INK);mid(c,"Teklif "+harf,0,-78,46,DK)
def etiket(c,s,ucuz):
    c.save();c.rotate(.05*math.sin(s*5)*max(0,1-s))
    rr(c,-118,-44,236,88,44,AM if ucuz else MID);mid(c,"daha ucuz" if ucuz else "fiyat",0,14,40,DK if ucuz else INK);c.restore()
SP=[("RAM","16 GB","8 GB",1,.5,6),("SSD","512 GB","256 GB",1,.5,7),("Garanti","3 yıl","1 yıl",1,.33,8)]
def sahne(c,t):
    y=1420
    c.rectangle(0,y,W,12);c.set_source_rgb(*MID);c.fill()
    acik=back((t-4.5)/.45) if t>4.5 else 0
    yuk=eo((t-4.75)/.8)
    for i,x in enumerate((290,790)):
        c.save();c.translate(x,y+fall(t,.45+i*.3))
        if yuk>0:
            c.save();c.rectangle(-300,-1200,600,955);c.clip();c.translate(0,-250+120-155*yuk);c.scale(1.35,1.35);laptop(c,1);c.restore()
        kutu(c,acik,"AB"[i]);c.restore()
        if t>2.7 and t<4.9:
            c.save();c.translate(x,y-360+fall(t,3+.0*i,900));s=1-io((t-4.4)/.3);c.scale(max(s,.01),max(s,.01));etiket(c,t-3,i==1);c.restore()
        for j,(ad,a,b,fa,fb,t0) in enumerate(SP):
            p=eo((t-t0-.05)/.5)
            if p<=0:continue
            yy=y-838+j*106;v,f=((a,fa),(b,fb))[i]
            rr(c,x-205,yy+26,410,18,9,MID,p);rr(c,x-205,yy+26,max(18,410*f*p),18,9,AM if i==0 else G)
            c.push_group();font(c,42,False);c.move_to(x-205,yy+8);c.set_source_rgb(*G);c.show_text(ad)
            font(c,46);w=c.text_extents(v)[4];c.move_to(x+205-w,yy+8);c.set_source_rgb(*INK);c.show_text(v);c.pop_group_to_source();c.paint_with_alpha(p)
    block(c,t,.2,2.7,[("İki teklif,",INK),("aynı model adı.",AM)])
    block(c,t,2.8,4.6,[("Biri",INK),("daha ucuz.",AM)])
    block(c,t,4.7,9.2,[("Bir de",INK),("içine bakalım.",INK)],y=310)
    block(c,t,9.35,20,[("Aynı bilgisayar",INK),("değilmiş.",AM)],y=310)
calistir(sahne,11.5,[.45,.75,3,6.05,7.05,8.05],anlar=[1.6,3.6,4.8,5.6,6.4,7.6,8.8,10.6,11.9,14.5])
