import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
T=open('/home/claude/paranin-dili/videos/2026-12-togg-t6x/tanim.py').read().split('\ndef fiyat')[0].split('exec(src)')[1]
exec(T)   # card, pill, stamp, BL, DK
def rtxt(c,s,x,y,size,col,alpha=1):
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[2]
    txt(c,s,x-w,y,size,col,align='l',alpha=alpha)
def fmt(v): return f'{int(round(v)):,}'.replace(',','.')

def tanim(c,t):   # 12.22-16.30
    pill(c,540,430,'DEVALÜASYON',Y,ease(t/0.3),46)
    k=ease((t-0.9)/0.4)
    txt(c,'Liranın kısa sürede',540,600,52,WH,alpha=k)
    txt(c,'dövize karşı',540,670,52,WH,alpha=k)
    k2=ease((t-2.5)/0.4)
    if k2>0:
        txt(c,'SERT DEĞER',540,820,96,R,alpha=k2); txt(c,'KAYBETMESİ',540,920,96,R,alpha=k2)
        # düşen ok
        y0=980+60*ease((t-2.6)/0.8)
        c.set_source_rgba(*R,k2); c.set_line_width(14); c.move_to(540,1000); c.line_to(540,y0+80); c.stroke()
        c.move_to(500,y0+60); c.line_to(540,y0+110); c.line_to(580,y0+60); c.close_path(); c.fill()

def hesap(c,t):   # 20.36-31.58 (1M 0.42, 51 2.0, 19.600 3.78, %20 6.0, yine 1M 7.7, 16.300 9.6)
    k=ease((t-0.3)/0.35)
    card(c,140,420,800,180,(0.55,0.60,0.68),k,0.08)
    txt(c,'Faizdeki paran',540,480,36,GR,alpha=k,weight=False)
    txt(c,'1.000.000 TL',540,565,76,WH,alpha=k)
    kd=ease((t-1.9)/0.35)
    if kd>0:
        kur=51+10.2*ease((t-6.0)/1.0)
        col=R if t>6.0 else WH
        txt(c,'Dolar kuru',540,680,36,GR,alpha=kd,weight=False)
        txt(c,f'{kur:.1f}'.replace('.',',')+' TL',540,760,70,col,alpha=kd)
        if t>6.0: pill(c,840,700,'+%20',R,ease((t-6.0)/0.3),40,WH)
    ku=ease((t-3.6)/0.4)
    if ku>0:
        usd=19600-(19600-16340)*ease((t-9.4)/1.0)
        col=R if t>9.4 else Y
        card(c,140,830,800,220,col,ku,0.12)
        txt(c,'Dolar karşılığı',540,890,36,GR,alpha=ku,weight=False)
        txt(c,'≈ '+fmt(round(usd/100)*100)+' $',540,1000,96,col,alpha=ku)
    if t>10.4: stamp(c,540,1150,'-3.300 $',R,ease((t-10.4)/0.3),54)

def faiz(c,t):    # 31.58-37.40 (%36 0.72, %3 2.74, kapatamaz 4.76)
    txt(c,'Faiz kaybı kapatır mı?',540,450,50,WH,alpha=ease(t/0.3))
    X0=170; H=420; base=1150
    k1=ease((t-0.6)/0.4); k2=ease((t-2.6)/0.4); k3=ease((t-3.6)/0.4)
    def bar(x,v,col,k,lab,val):
        if k<=0: return
        h=H*v/20*k; rrect(c,x,base-h,200,h,18); c.set_source_rgba(*col,1); c.fill()
        txt(c,val,x+100,base-h-25,54,col,alpha=k); txt(c,lab,x+100,base+60,34,GR,alpha=k,weight=False)
    if k1>0: txt(c,'Yıllık faiz %36',540,560,44,Y,alpha=k1)
    bar(X0,3,G,k2,'1 ayda faiz','+%3')
    bar(X0+480,17,R,k3,'1 gecede kur','-%17')
    stamp(c,540,1290,'AYLAR SÜRER',R,ease((t-4.6)/0.3),46)

def borc(c,t):    # 37.40-44.85 (TL borç 0.06, erir 3.88, döviz 4.92, büyür 6.74)
    k1=ease(t/0.35)
    card(c,110,430,410,620,G,k1,0.10); card(c,560,430,410,620,R,ease((t-4.8)/0.35),0.10)
    txt(c,'TL BORÇ',315,520,48,G,alpha=k1)
    txt(c,'Rakam aynı',315,620,36,WH,alpha=ease((t-1.8)/0.3),weight=False)
    if t>3.7:
        s=1-0.35*ease((t-3.8)/1.2); c.save(); c.translate(315,800); c.scale(s,s); txt(c,'100',0,30,120,G,alpha=1); c.restore()
        txt(c,'enflasyonla erir',315,990,34,G,alpha=ease((t-3.8)/0.3),weight=False)
    k2=ease((t-4.8)/0.35)
    if k2>0:
        txt(c,'DÖVİZ BORÇ',765,520,48,R,alpha=k2)
        txt(c,'TL karşılığı',765,620,36,WH,alpha=k2,weight=False)
        s=1+0.35*ease((t-6.6)/0.8); c.save(); c.translate(765,800); c.scale(s,s); txt(c,'100',0,30,120,R,alpha=1); c.restore()
        txt(c,'aynı gece büyür',765,990,34,R,alpha=ease((t-6.6)/0.3),weight=False)

def y2018(c,t):   # 48.36-54.0 (Ağustos 2018 1.08, %37 3.84)
    pill(c,540,420,'AĞUSTOS 2018',Y,ease((t-0.9)/0.3),44)
    pts=[(0,4.75),(0.25,4.85),(0.5,5.0),(0.7,5.5),(0.85,6.45),(1.0,7.24)]
    X0,X1,Yb,Yt=150,930,1150,560; lo,hi=4.5,7.5
    k=min(1,max(0,(t-1.4)/2.4))
    c.set_source_rgba(1,1,1,0.15); c.set_line_width(2)
    for v in (5,6,7):
        y=Yb-(v-lo)/(hi-lo)*(Yb-Yt); c.move_to(X0,y); c.line_to(X1,y); c.stroke(); txt(c,str(v),X0-40,y+12,30,GR,alpha=0.8,weight=False)
    if k>0:
        c.set_source_rgba(*R,1); c.set_line_width(10); first=True
        for i in range(len(pts)-1):
            (a,va),(b,vb)=pts[i],pts[i+1]
            if a>k: break
            bb=min(b,k); vv=va+(vb-va)*(bb-a)/(b-a)
            x1=X0+a*(X1-X0); y1=Yb-(va-lo)/(hi-lo)*(Yb-Yt); x2=X0+bb*(X1-X0); y2=Yb-(vv-lo)/(hi-lo)*(Yb-Yt)
            if first: c.move_to(x1,y1); first=False
            c.line_to(x2,y2)
        c.stroke()
    txt(c,'Temmuz',X0+40,Yb+50,30,GR,alpha=ease((t-1.4)/0.3),weight=False); txt(c,'Ağustos',X1-60,Yb+50,30,GR,alpha=ease((t-1.4)/0.3),weight=False)
    if t>3.7:
        pill(c,780,500,'1 AYDA +%37',R,ease((t-3.7)/0.3),44,WH)
        txt(c,'zirve 7,24 TL',780,600,36,WH,alpha=ease((t-4.0)/0.3),weight=False)

def kkm(c,t):     # 54.0-60.2 (2021 0.08, KKM 1.14, üstlenmişti 2.92, kapandı 5.66)
    k=ease(t/0.3)
    card(c,140,430,800,330,BL,k,0.10)
    txt(c,'2021',540,510,44,GR,alpha=k)
    txt(c,'KUR KORUMALI',540,610,66,WH,alpha=ease((t-1.0)/0.3)); txt(c,'MEVDUAT',540,690,66,WH,alpha=ease((t-1.0)/0.3))
    k2=ease((t-2.8)/0.35)
    txt(c,'Kur farkını devlet ödüyordu',540,840,40,Y,alpha=k2,weight=False)
    k3=ease((t-4.0)/0.35)
    if k3>0:
        card(c,140,920,800,200,R,k3,0.12)
        txt(c,'Ağustos 2026',540,990,40,GR,alpha=k3,weight=False)
        txt(c,'Bakiye: 0 TL',540,1080,64,R,alpha=k3)
    stamp(c,540,1250,'KAPANDI',R,ease((t-5.5)/0.3),56)

if __name__=='__main__':
    D='/home/claude/pd_work/deval/an/'
    import os; os.makedirs(D,exist_ok=True)
    for nm,dur,fn in (('tanim',4.2,tanim),('hesap',11.4,hesap),('faiz',6.0,faiz),('borc',7.6,borc),('y2018',5.8,y2018),('kkm',6.4,kkm)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
