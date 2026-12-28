from motor import *
def tumble(c,t):
    u=(t-2.7)/2.1
    if not 0<u<1:return
    x=-760+1520*u;hop=abs(math.sin(u*math.pi*4))*70
    c.save();c.translate(x,330-52-hop);c.rotate(x/60);c.set_line_width(4.5);c.set_source_rgb(.70,.57,.38)
    for i in range(9):
        c.save();c.rotate(i*.7);c.scale(1,.35+.07*i);c.new_sub_path();c.arc(3*(i%3)-3,0,50,0,5.6);c.restore();c.stroke()
    c.restore()
def world(c,t):
    z=io((t-11.2)/1.5);s=1.08*(.235/1.08)**z
    s*=1+.03*cl(t/9)*(1-z)
    c.save();c.translate(540,1185+(1010-1185)*z);c.scale(s,s)
    for r in range(-1,4):
        if r==0 or z>0:
            c.save();c.translate(0,r*900);floor(c);c.restore()
    if z>0:
        for r in range(-1,4):
            for q in range(-3,4):
                if r==q==0:continue
                k=t-11.55-.13*math.hypot(q,r)-(.75 if r<0 else 0)
                if k<=0:continue
                n=(q*3+r*5)%20
                c.save();c.translate(q*1010,r*900+330);g=back(k/.45);c.scale(g,g);c.translate(0,-330)
                desk(c);at(c,0,0,monitor,cl((k-.35)/.7));at(c,-292,0,laptop,1);at(c,325,0,phone);person(c,n,t);c.restore()
    if t<5:tumble(c,t)
    desk(c)
    if t>5.7:at(c,0,fall(t,6),monitor,cl((t-7)/.7))
    if t>4.7:at(c,-292,fall(t,5),laptop,back((t-5.2)/.4) if t>5.2 else 0)
    if t>7.7 and z<1:
        c.save();c.translate(270,-560+fall(t,8,900)*.9);a=1-z
        c.scale(max(a,.01),max(a,.01));ap(c,t,cl((t-8.2)/.8));c.restore()
    if t>8.2:at(c,325,fall(t,8.5),phone)
    if t>9:
        u=eo((t-9)/.95);at(c,900*(1-u),0,person,0,t)
    c.restore()
def sahne(c,t):
    world(c,t)
    block(c,t,.15,2.6,[("Pazartesi",AM),("yeni biri",INK),("başlıyor.",INK)])
    block(c,t,2.7,4.8,[("Masası",INK),("hâlâ boş.",INK)])
    for s,a,b in(("Bilgisayar.",4.9,5.95),("Monitör.",5.95,6.95),("Lisans.",6.95,7.95),("Ağ.",7.95,9.0)):
        block(c,t,a,b,[(s,INK)],150)
    block(c,t,9.15,11.3,[("Pazartesi",AM),("hazır.",INK)])
    block(c,t,11.7,16,[("Bir masa da,",INK),("bütün ofis de.",AM)])

calistir(sahne,14.5,[5,6,8,8.5])
