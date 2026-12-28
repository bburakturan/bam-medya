from motor import *
import random
R={'2':["01110","10001","00001","00110","01000","10000","11111"],'0':["01110","10001","10001","10001","10001","10001","01110"],'7':["11111","00001","00010","00100","01000","01000","01000"]}
K,S=25,13
def rakam(r,k):
    y,x=r-3,k-1
    if not 0<=y<7 or not 0<=x<23:return None
    d,o=divmod(x,6);return d if o<5 and R["2027"[d]][y][o]=='1' else None
rn=random.Random(3);SON={(r,k):rn.uniform(.8,3.6) for r in range(S) for k in range(K) if rn.random()<.45}
def sahne(c,t):
    y=1420;zemin(c)
    x0,y0,h,v=115,850,34.0,42
    rr(c,60,y0-50,960,y-y0+50,10,DK);rr(c,150,y0-90,130,44,6,DK);rr(c,740,y0-120,20,74,4,DK);circ(c,750,y0-124,9,AM if t%1<.5 else MID)
    for r in range(S):
        for k in range(K):
            a=0;s=SON.get((r,k))
            if s:a=1-cl((t-s)/.12)
            d=rakam(r,k)
            if d is not None:a=max(a,back((t-4.0-.5*d-.02*r)/.25) if t>4+.5*d+.02*r else 0)
            a=cl(a);col=tuple(p+(q-p)*a for p,q in zip((.17,.185,.205),AM))
            rr(c,x0+k*h,y0+r*v-10,25,30,3,col)
    block(c,t,.15,3.6,[("Ofiste son",INK),("ışıklar kapanıyor.",AM)],108)
    block(c,t,4,20,[("Yeni yılınız",INK),("kutlu olsun.",AM)])
calistir(sahne,8.5,[4,4.5,5,5.5],ritim=4,anlar=[.8,1.8,2.8,3.5,4.2,4.7,5.3,6.5,8.8,12])
