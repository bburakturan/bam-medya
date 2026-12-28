"""BAM film motoru: ortak çizimler, yazı, kapanış kartı, müzik, kodlama. Örnekler: f0*.py"""
import cairocffi as C, math, subprocess, sys, os
W,H,F=1080,1920,30
BG=(.153,.165,.18);INK=(.94,.93,.90);MID=(.32,.345,.375);DK=(.095,.103,.115);AM=(.965,.72,.25);SKIN=(.80,.60,.47)
cl=lambda x:max(0,min(1,x))
def eo(x):return 1-(1-cl(x))**4
def io(x):
    x=cl(x);return x*x*x*(x*(6*x-15)+10)
def back(x):
    x=cl(x);return 1+2.2*(x-1)**3+1.2*(x-1)**2
def fall(t,t0,h=1500):   # hızlanarak düşer, bir kez hafif seker
    u=t-t0
    if u<0:return -h*min(1,(-u/.32))**2
    return -22*math.sin(math.pi*u/.2) if u<.2 else 0
def rr(c,x,y,w,h,r,col,a=1):
    c.new_sub_path()
    for cx,cy,s in((x+w-r,y+r,-90),(x+w-r,y+h-r,0),(x+r,y+h-r,90),(x+r,y+r,180)):
        c.arc(cx,cy,r,math.radians(s),math.radians(s+90))
    c.close_path();c.set_source_rgba(*col,a);c.fill()
def circ(c,x,y,r,col):c.new_sub_path();c.arc(x,y,r,0,7);c.set_source_rgb(*col);c.fill()
SH=[(.86,.45,.33),(.36,.55,.62),(.88,.86,.80),(.45,.52,.42),(.62,.45,.55)]
HR=[(.13,.10,.09),(.35,.22,.14),(.10,.10,.12),(.55,.38,.22)]
def monitor(c,on):
    rr(c,-70,-12,140,12,5,MID);rr(c,-14,-120,28,112,4,MID)
    rr(c,-215,-385,430,268,14,DK)
    rr(c,-203,-373,406,244,6,(.2,.215,.235))
    if on>0:
        rr(c,-203,-373,406,244,6,INK,cl(on*3))
        for i in range(8):
            k=back((on-.12-i*.05)/.25)
            if on-.12-i*.05<=0:continue
            x=-150+(i%4)*100;y=-312+(i//4)*96;s=62*k
            rr(c,x-s/2,y-s/2,s,s,12*k,AM if i in(0,6) else (.24,.26,.29) if i in(3,5) else (.62,.65,.68))
def laptop(c,op):
    if op>0:
        h=150*op;rr(c,-112,-h-12,224,h,8,DK);
        if h>24:rr(c,-103,-h-4,206,h-14,4,AM)
    rr(c,-130,-13,260,13,6,(.72,.74,.76))
def phone(c):
    c.move_to(-62,0);c.line_to(62,0);c.line_to(48,-74);c.line_to(-48,-74);c.close_path();c.set_source_rgb(*DK);c.fill()
    rr(c,-8,-64,46,24,3,AM)
    for i in range(6):rr(c,-6+(i%3)*16,-32+(i//3)*13,10,7,2,MID)
    rr(c,-60,-84,30,82,12,(.72,.74,.76))
def ap(c,t,p):
    rr(c,-62,-16,124,30,15,INK);circ(c,38,-1,4.5,AM)
    if p>0:
        c.set_line_width(9);c.set_line_cap(1)
        for i in range(3):
            a=cl(p*4-i)*(.55+.45*math.sin(t*6-i*1.1))
            c.new_sub_path();c.arc(0,-2,58+i*36,math.radians(52),math.radians(128));c.set_source_rgba(*AM,a);c.stroke()
def person(c,i,t):
    b=2.5*math.sin(t*2.2+i)
    sh,h=SH[i%5],HR[i%4]
    c.save();c.translate(0,b)
    rr(c,-26,-52,52,70,16,SKIN)
    if i%2:rr(c,-62,-150,124,150,54,h)
    circ(c,-55,-84,12,SKIN);circ(c,55,-84,12,SKIN);circ(c,0,-92,56,h)
    if i%4==2:circ(c,0,-160,24,h)
    rr(c,-118,-6,236,260,70,sh);c.restore()
    rr(c,-96,64,192,170,34,DK);rr(c,-84,76,168,146,26,(.17,.185,.205))
    rr(c,-120,238,240,24,12,DK);rr(c,-9,258,18,52,3,MID);rr(c,-84,302,168,12,6,MID)
    for x in(-76,0,76):circ(c,x,320,10,DK)
def desk(c):
    for x in(-385,365):rr(c,x,10,20,320,3,MID)
    rr(c,-430,0,860,24,6,INK);rr(c,-430,16,860,8,4,(.78,.77,.73))
def floor(c,x0=-3500,w=7000):
    c.rectangle(x0,330,w,12);c.set_source_rgb(*MID);c.fill()
def at(c,x,y,f,*a):
    c.save();c.translate(x,y);f(c,*a);c.restore()
def font(c,s,b=True):
    c.select_font_face("Inter Display" if b else "Inter Display Medium",0,1 if b else 0);c.set_font_size(s)
def line(c,txt,x,y,size,p,out=0,col=INK,b=True,center=False):
    """satır maskeden yükselir / yukarı çıkar"""
    if p<=0 or out>=1:return
    font(c,size,b);
    if center:x=540-c.text_extents(txt)[4]/2
    c.save();c.rectangle(0,y-size*1.08,W,size*1.38);c.clip()
    c.move_to(x,y+size*1.4*(1-eo(p))-size*1.5*io(out));c.set_source_rgb(*col);c.show_text(txt);c.restore()
def block(c,t,a,b,rows,size=124,x=90,y=420):
    for i,(s,col) in enumerate(rows):
        line(c,s,x,y+i*size*1.12,size,(t-a-i*.11)/.6,(t-b+.3-i*.04)/.28,col)
KR=(.88,.40,.30);GR=(.62,.65,.68)
def orta(c,s,x,y,z,col=INK,b=True):
    """x'e ortalı yazı"""
    font(c,z,b);c.move_to(x-c.text_extents(s)[4]/2,y);c.set_source_rgb(*col);c.show_text(s);c.new_path()
def zemin(c,y=1420):c.rectangle(0,y,W,12);c.set_source_rgb(*MID);c.fill()
def cizgi(c,pts,w,col,a=1):
    c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.set_source_rgba(*col,a);c.stroke()
def buyu(c,x,y,k,f,*a):
    """k: 0..1 yaylanarak belirir"""
    if k<=0:return
    k=max(back(k),.01);c.save();c.translate(x,y);c.scale(k,k);f(c,*a);c.restore()
def kilit(c,col=KR):
    circ(c,0,0,62,col);c.set_line_width(12);c.new_sub_path();c.arc(0,-14,17,math.pi,0);c.set_source_rgb(*INK);c.stroke();rr(c,-28,-14,56,42,8,INK)
def onay(c,col=AM):
    circ(c,0,0,62,col);cizgi(c,[(-25,2),(-6,22),(27,-20)],14,DK)
def sunucu(c,t,ad="",canli=1,g=DK):
    rr(c,-170,-560,340,560,16,g)
    for i in range(6):
        y=-530+i*76;rr(c,-146,y,292,60,8,(.23,.25,.275))
        for j in range(5):rr(c,-128+j*26,y+18,16,24,3,MID)
        on=.5+.5*math.sin(t*(5+i)+i*2)
        for x,o in((92,on),(120,1-on)):circ(c,x,y+30,8,tuple(b+(a-b)*o*canli for a,b in zip(AM,MID)))
    rr(c,-146,-62,292,40,6,MID);orta(c,ad,0,-31,30)
LOGO=C.ImageSurface.create_from_png(os.path.join(os.path.dirname(os.path.abspath(__file__)),"logo_beyaz.png"))
CTA='Teklif için arayın'   # bayram filmlerinde None
def bitis(c,t,e):
    """e anında başlayan kapanış kartı; filmin sonu e+4 sn"""
    k=io((t-e)/.75)
    if k>0:
        c.rectangle(0,H*(1-k),W,H+2);c.set_source_rgb(*DK);c.fill()
        c.rectangle(0,H*(1-k)-14*(1-k),W,14*(1-k));c.set_source_rgb(*AM);c.fill()
        p=eo((t-e-0.55)/.8)
        if p>0:
            lw,lh=LOGO.get_width(),LOGO.get_height();x,y=(W-lw)/2,560
            c.save();c.rectangle(0,y-10,W,(lh+20));c.clip()
            c.set_source_surface(LOGO,x,y+(lh+30)*(1-p));c.paint();c.restore()
        w=eo((t-e-0.85)/.8)*150
        if w>1:c.rectangle(540-w/2,1060,w,8);c.set_source_rgb(*AM);c.fill()
        line(c,"Şirketinizin teknoloji tedarikçisi",0,1140,50,(t-e-0.95)/.7,b=False,center=True)
        if CTA:
            q=(t-e-1.35)/.45
            if q>0:
                q=max(back(q),.01)*(1+.035*math.sin((t-e)*7)*(q>=1));c.save();c.translate(540,1268);c.scale(q,q)
                rr(c,-330,-60,660,120,60,AM);orta(c,CTA,0,21,60,DK);c.restore()
            line(c,"0212 993 14 67",0,1432,88,(t-e-1.6)/.6,center=True)
            line(c,"bamteknoloji.com",0,1520,54,(t-e-1.75)/.6,col=AM,center=True)
        else:
            line(c,"bamteknoloji.com",0,1300,60,(t-e-1.40)/.7,col=AM,center=True)
            line(c,"0212 993 14 67",0,1382,52,(t-e-1.52)/.7,b=False,center=True)
def surf():
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);return s,C.Context(s)
def kare(c,t,sahne,e):
    c.set_source_rgb(*BG);c.paint()
    if t<e+.9:c.save();sahne(c,t);c.restore()
    bitis(c,t,e)
def calistir(sahne,e,vurus,ritim=5,efekt=(),anlar=None):
    """python fXX.py still -> still.png | python fXX.py CIKTI.mp4 -> film. vurus: ses vuruşu anları"""
    D=e+4;hedef=sys.argv[1]
    if hedef=="still":
        ts=anlar or [D*i/10+.5 for i in range(10)]
        S=C.ImageSurface(C.FORMAT_RGB24,5*432,2*768);X=C.Context(S)
        for i,t in enumerate(ts[:10]):
            s,c=surf();kare(c,t,sahne,e);X.save();X.translate(i%5*432,i//5*768);X.scale(.4,.4);X.set_source_surface(s);X.paint();X.restore()
        S.write_to_png("still.png");return
    import ses;ses.yaz("/tmp/film.wav",D,e,vurus,ritim,efekt)
    p=subprocess.Popen(f"ffmpeg -y -v error -f rawvideo -pix_fmt bgr0 -s {W}x{H} -r {F} -i - -i /tmp/film.wav -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:v libx264 -crf 18 -preset veryfast -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 192k -movflags +faststart {hedef}".split(),stdin=subprocess.PIPE)
    s,c=surf()
    for n in range(int(D*F)):kare(c,n/F,sahne,e);s.flush();p.stdin.write(bytes(s.get_data()))
    p.stdin.close();sys.exit(p.wait())
