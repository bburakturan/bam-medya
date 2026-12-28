from motor import *
def anahtar(c):
    c.set_line_width(20);c.set_source_rgb(*AM);c.new_sub_path();c.arc(92,0,36,0,7);c.stroke()
    cizgi(c,[(56,0),(-70,0)],20,AM);cizgi(c,[(-60,0),(-60,34)],18,AM);cizgi(c,[(-24,0),(-24,28)],18,AM)
def telefon(c,t,red):
    rr(c,-140,-560,280,560,40,DK);rr(c,-124,-540,248,520,28,INK)
    orta(c,"Giriş isteği",0,-440,38,DK);circ(c,0,-335,50,GR);circ(c,0,-350,19,INK);c.arc(0,-292,34,math.pi,0);c.set_source_rgb(*INK);c.fill()
    orta(c,"Siz misiniz?",0,-236,34,(.35,.37,.4),False)
    b=1-.08*max(0,1-abs(t-7.3)/.15)
    c.save();c.translate(0,-160);c.scale(b,b);rr(c,-100,-38,200,76,38,KR if red else MID);orta(c,"Hayır",0,13,38);c.restore()
    rr(c,-100,-104,200,66,33,(.82,.82,.79));orta(c,"Evet",0,-59,36,(.35,.37,.4))
def sahne(c,t):
    y=1420;zemin(c)
    s=math.sin(t*46)*9*max(0,1-abs(t-3.35)/.5) if 2.85<t<3.85 else 0
    dx=540-215*io((t-5.6)/.6)
    c.save();c.translate(dx,0)
    rr(c,-205,y-660,410,660,10,MID);c.rectangle(-175,y-630,350,630);c.set_source_rgb(*DK);c.fill()
    c.save();c.translate(s,0);rr(c,-175,y-630,350,630,4,(.36,.40,.45))
    for k in(-590,-300):rr(c,-135,y+k,270,250,8,(.31,.345,.39))
    circ(c,128,y-330,26,INK);circ(c,128,y-330,9,DK);c.restore()
    p=0 if t<4 else back((t-4)/.4)
    buyu(c,0,y-700,(t-4)/.4,kilit,AM)
    if t<7.75 or t<8.6:
        u=eo((t-1.1)/1.4);f=max(0,t-7.55)
        c.save();c.translate(128+76+620*(1-u)+s,y-330+1500*f*f);c.rotate(-.5*math.sin(max(0,min(1,(t-2.75)/.25))*math.pi)-2*f)
        if t>1.1 and y-330+1500*f*f<y+30:anahtar(c)
        c.restore()
    c.restore()
    if t>5.6:at(c,850+500*(1-eo((t-5.6)/.7)),y,telefon,t,t>7.3)
    block(c,t,.15,2.7,[("Parola",INK),("çalındı.",AM)])
    block(c,t,2.9,5.4,[("Kapı yine de",INK),("açılmadı.",AM)])
    block(c,t,5.6,8.5,[("İkinci onay",INK),("sizde.",AM)])
    block(c,t,8.7,20,[("MFA açık mı,",INK),("kontrol edin.",AM)])
calistir(sahne,11.5,[2.6,3.1,8.05],anlar=[1.6,2.4,3.3,4.6,6,7.2,7.75,9.6,11.8,15])
