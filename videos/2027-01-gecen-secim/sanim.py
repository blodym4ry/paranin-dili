import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
BL=(0.30,0.62,1.0); DK=(0.06,0.08,0.12); GD=(0.98,0.80,0.25)
COL={'BORSA':BL,'DOLAR':G,'ALTIN':GD}
def card(c,x,y,w,h,col,k,fill=0.16):
    rrect(c,x,y,w,h,34); c.set_source_rgba(*col,fill*k); c.fill(); rrect(c,x,y,w,h,34); c.set_source_rgba(*col,k); c.set_line_width(6); c.stroke()
def uc(c,t):
    a=ease(t/0.3); txt(c,'12 MAYIS 2023',540,420,64,Y,alpha=a); txt(c,'seçimden önceki son işlem günü',540,480,36,GR,alpha=a,weight=False)
    for i,(n,t0) in enumerate((('BORSA',0.15),('DOLAR',2.0),('ALTIN',3.1))):
        k=ease((t-t0)/0.3); y=570+i*230
        if k<=0: continue
        c.save(); c.translate(540,y+95); s=0.9+0.1*k; c.scale(s,s); c.translate(-540,-(y+95))
        card(c,130,y,820,190,COL[n],k); txt(c,n,185,y+120,76,WH,align='l',alpha=k); txt(c,'100.000 TL',895-c.text_extents('100.000 TL')[2] if False else 560,y+118,62,COL[n],align='l',alpha=k); c.restore()
def zarar(c,t):
    a=ease(t/0.3); txt(c,'2 HAFTA SONRA',540,430,70,Y,alpha=a); txt(c,'26 Mayıs 2023',540,492,38,GR,alpha=a,weight=False)
    card(c,130,600,820,520,BL,a,0.12); txt(c,'BORSA',540,700,64,WH,alpha=a)
    k=ease((t-1.3)/1.2); n=100000-4480*k
    col=tuple(WH[i]+(R[i]-WH[i])*k for i in range(3))
    txt(c,fmt(n)+' TL',540,890,128,col,alpha=a)
    b=ease((t-1.9)/0.3); c.save(); c.translate(540,1020); c.scale(0.8+0.2*b,0.8+0.2*b); rrect(c,-190,-62,380,112,26); c.set_source_rgba(*R,b); c.fill(); txt(c,'−%4,5',0,22,76,WH,alpha=b); c.restore()
def yaris(c,t):
    a=ease(t/0.3); txt(c,'2 AY SONRA',540,400,70,Y,alpha=a); txt(c,'27 Temmuz 2023 · 100.000 TL ne oldu?',540,462,36,GR,alpha=a,weight=False)
    base=1240; sc=4.4
    c.set_source_rgba(1,1,1,0.25*a); c.set_line_width(3); c.set_dash([14,12]); c.move_to(135,base-100*sc); c.line_to(1000,base-100*sc); c.stroke(); c.set_dash([])
    txt(c,'100 bin',24,base-100*sc+10,28,GR,align='l',alpha=a,weight=False)
    for i,(n,val,t0) in enumerate((('BORSA',143,1.6),('DOLAR',137,3.9),('ALTIN',133.4,5.3))):
        k=ease((t-t0)/1.0); v=100+(val-100)*k; x=150+i*280; h=v*sc
        rrect(c,x,base-h,220,h,20); c.set_source_rgba(*COL[n],(0.45+0.55*ease((t-t0)/0.3))*a); c.fill()
        txt(c,n,x+110,base+70,50,WH,alpha=a)
        if t>=t0: txt(c,str(int(round(v)))+' BİN',x+110,base-h-28,58,WH)
def ocak(c,t):
    a=ease(t/0.3); txt(c,"OCAK'TA BORSAYA GİREN",540,420,58,Y,alpha=a); txt(c,'BIST 100 · 20 Ocak – 12 Mayıs 2023',540,480,36,GR,alpha=a,weight=False)
    pts=[5490,5300,5050,4500,4950,5200,5050,5350,5100,4850,4600,4796]
    x0,x1,yt,yb=150,930,640,1120; lo,hi=4400,5600
    P=[(x0+(x1-x0)*i/(len(pts)-1), yb-(v-lo)/(hi-lo)*(yb-yt)) for i,v in enumerate(pts)]
    k=ease((t-0.4)/2.0)*(len(P)-1)
    c.set_source_rgba(1,1,1,0.25*a); c.set_line_width(3); c.set_dash([14,12]); c.move_to(x0,P[0][1]); c.line_to(x1,P[0][1]); c.stroke(); c.set_dash([])
    c.set_source_rgba(*R,1); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*P[0])
    for i in range(1,len(P)):
        if i<=k: c.line_to(*P[i])
        elif i-1<k: u=k-(i-1); c.line_to(P[i-1][0]+(P[i][0]-P[i-1][0])*u,P[i-1][1]+(P[i][1]-P[i-1][1])*u)
    c.stroke()
    txt(c,'5.490',x0,P[0][1]-30,44,WH,align='l',alpha=a)
    e=ease((t-2.4)/0.3); txt(c,'4.796',x1-120,P[-1][1]-34,44,WH,align='l',alpha=e)
    b=ease((t-2.3)/0.3); c.save(); c.translate(540,1270); c.scale(0.8+0.2*b,0.8+0.2*b); rrect(c,-330,-70,660,128,28); c.set_source_rgba(*R,b); c.fill(); txt(c,'SEÇİME −%13 İLE GİRDİ',0,22,50,WH,alpha=b); c.restore()
def dolar(c,t):
    a=ease(t/0.3); txt(c,'DOLAR / TL',540,420,66,Y,alpha=a); txt(c,'2023',540,478,38,GR,alpha=a,weight=False)
    x0,x1,yt,yb=140,940,600,1180; lo,hi=17,28.5
    Yv=lambda v: yb-(v-lo)/(hi-lo)*(yb-yt)
    c.set_source_rgba(1,1,1,0.35*a); c.set_line_width(3); c.set_dash([14,12]); c.move_to(x0,Yv(20)); c.line_to(x1,Yv(20)); c.stroke(); c.set_dash([])
    txt(c,'20 TL',x0,Yv(20)-16,38,WH,align='l',alpha=a)
    xs=x0+(x1-x0)*0.55
    flat=[(x0+(xs-x0)*i/8, Yv(18.8+0.1*i)) for i in range(9)]
    rise=[(xs+(x1-xs)*u, Yv(v)) for u,v in ((0.12,20.1),(0.3,21.5),(0.45,23.4),(0.6,25.6),(0.8,26.3),(1.0,26.95))]
    k1=ease((t-0.4)/2.6)*(len(flat)-1); k2=ease((t-4.6)/1.6)*len(rise)
    c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.set_source_rgba(*G,1); c.move_to(*flat[0])
    for i in range(1,len(flat)):
        if i<=k1: c.line_to(*flat[i])
        elif i-1<k1: u=k1-(i-1); c.line_to(flat[i-1][0]+(flat[i][0]-flat[i-1][0])*u,flat[i-1][1]+(flat[i][1]-flat[i-1][1])*u)
    c.stroke()
    s=ease((t-3.8)/0.3)
    if s>0:
        c.set_source_rgba(*Y,s); c.set_line_width(5); c.move_to(xs,yt-10); c.line_to(xs,yb+10); c.stroke()
        rrect(c,xs-95,yb+24,190,64,32); c.set_source_rgba(*Y,s); c.fill(); txt(c,'SEÇİM',xs,yb+70,38,DK,alpha=s)
    if k2>0:
        c.set_source_rgba(*R,1); c.set_line_width(12); pr=[flat[-1]]+rise; c.move_to(*pr[0])
        for i in range(1,len(pr)):
            if i<=k2: c.line_to(*pr[i])
            elif i-1<k2: u=k2-(i-1); c.line_to(pr[i-1][0]+(pr[i][0]-pr[i-1][0])*u,pr[i-1][1]+(pr[i][1]-pr[i-1][1])*u)
        c.stroke()
    b=ease((t-5.6)/0.3); txt(c,'27 TL',x1-190,Yv(26.95)-40,84,R,align='l',alpha=b); txt(c,'2 AYDA',x1-200,yb+70,44,GR,align='l',alpha=b)
def faiz(c,t):
    a=ease(t/0.3); txt(c,'BU SEFER 2 ŞEY FARKLI',540,420,60,Y,alpha=a)
    k=ease((t-2.3)/0.3)
    if k>0:
        card(c,110,540,860,360,BL,k,0.12); txt(c,'1 · FAİZ',540,618,44,GR,alpha=k)
        txt(c,'%8,5',300,770,110,WH,alpha=k); txt(c,'Mayıs 2023',300,836,34,GR,alpha=k,weight=False)
        k2=ease((t-4.3)/0.3); c.set_source_rgba(*GR,k2); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(480,735); c.line_to(600,735); c.stroke(); c.move_to(570,705); c.line_to(600,735); c.line_to(570,765); c.stroke(); txt(c,'%36',780,770,124,R,alpha=k2); txt(c,'bugün',780,836,34,GR,alpha=k2,weight=False)
    k3=ease((t-5.7)/0.3)
    if k3>0:
        card(c,110,950,860,330,Y,k3,0.12); txt(c,'2 · TARİH',540,1028,44,GR,alpha=k3)
        txt(c,'RESMÎ SEÇİM TARİHİ',540,1120,60,WH,alpha=k3); k4=ease((t-7.6)/0.25); txt(c,'YOK',540,1225,84,R,alpha=k4)
if __name__=='__main__':
    D='/home/claude/pd_work/secim/'
    for nm,dur,fn in (('uc',4.3,uc),('zarar',3.9,zarar),('yaris',7.0,yaris),('ocak',4.7,ocak),('dolar',7.1,dolar),('faiz',8.7,faiz)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
