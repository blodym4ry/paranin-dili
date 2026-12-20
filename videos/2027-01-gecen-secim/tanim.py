import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
BL=(0.30,0.62,1.0); DK=(0.06,0.08,0.12); GD=(0.98,0.80,0.25); OR=(1.0,0.55,0.15)
D='/home/claude/pd_work/secim/'
def seg(t,a,b,fi=0.25,fo=0.2):
    if t<a or t>b: return 0
    return min(ease((t-a)/fi), ease((b-t)/fo))
def poly(c,P,k,col,w=12):
    c.set_source_rgba(*col,1); c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND); c.move_to(*P[0])
    for i in range(1,len(P)):
        if i<=k: c.line_to(*P[i])
        elif i-1<k: u=k-(i-1); c.line_to(P[i-1][0]+(P[i][0]-P[i-1][0])*u,P[i-1][1]+(P[i][1]-P[i-1][1])*u)
    c.stroke()
def badge(c,x,y,s,col,b,size=64,tc=WH,pad=44):
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[2]+2*pad; h=size*1.7
    c.save(); c.translate(x,y); c.scale(0.8+0.2*b,0.8+0.2*b); rrect(c,-w/2,-h/2,w,h,h/3.2); c.set_source_rgba(*col,b); c.fill(); txt(c,s,0,size*0.36,size,tc,alpha=b); c.restore()
def cta(c,t,t0,l1,l2):
    k=ease((t-t0)/0.3)
    if k<=0: return
    txt(c,'BUNU',540,700,60,GR,alpha=k); txt(c,l1,540,820,84,WH,alpha=k); txt(c,l2,540,925,84,Y,alpha=k)
    k2=ease((t-t0-0.9)/0.3); badge(c,540,1100,'GÖNDER',Y,k2,70,DK)
# ---------- T1: Ocak'ta giren
def t1(c,t):
    x0,x1,yt,yb=130,950,560,1130; lo,hi=4300,7000
    Yv=lambda v: yb-(v-lo)/(hi-lo)*(yb-yt)
    a=seg(t,5.6,19.2)
    if a>0:
        txt(c,'BIST 100 · 2023',540,430,46,GR,alpha=a,weight=False)
        xs=x0+(x1-x0)*0.5
        # beklenti (kesikli)
        e=ease((t-6.7)/1.6)*a*(1-ease((t-10.0)/0.6))
        if e>0:
            c.set_source_rgba(*G,e); c.set_line_width(8); c.set_dash([22,16]); c.move_to(x0,Yv(5490)); c.line_to(x0+(xs-x0)*ease((t-6.7)/1.6),Yv(5490)-(Yv(5490)-Yv(6300))*ease((t-6.7)/1.6)); c.stroke(); c.set_dash([])
            txt(c,'BEKLENTİ',xs-250,Yv(6300)-40,44,G,align='l',alpha=e)
        pts=[5490,5300,5050,4500,4950,5200,5050,5350,5100,4850,4600,4796]
        P=[(x0+(xs-x0)*i/(len(pts)-1),Yv(v)) for i,v in enumerate(pts)]
        k=ease((t-9.7)/2.2)*(len(P)-1)
        if k>0: poly(c,P,k,R)
        txt(c,'OCAK',x0,yb+70,40,GR,align='l',alpha=a)
        b=ease((t-11.4)/0.3)*a*(1-ease((t-13.5)/0.4))
        if b>0: txt(c,'100.000  →'.replace('→','>'),x0,Yv(4300)+150,1,WH,alpha=0)
        if b>0: badge(c,540,1300,'100.000 TL  >  87.350 TL',R,b,54)
        s=ease((t-13.6)/0.3)*a
        if s>0:
            c.set_source_rgba(*Y,s); c.set_line_width(5); c.move_to(xs,yt-20); c.line_to(xs,yb+10); c.stroke(); badge(c,xs,yb+62,'SEÇİM',Y,s,38,DK,30)
        rise=[P[-1]]+[(xs+(x1-xs)*u,Yv(v)) for u,v in ((0.15,4950),(0.35,5500),(0.55,6100),(0.75,6500),(1.0,6856))]
        k2=ease((t-14.5)/2.6)*(len(rise)-1)
        if k2>0: poly(c,rise,k2,G)
        b2=ease((t-17.4)/0.3)*a
        if b2>0: badge(c,540,1300,'2 AYDA +%43',G,b2,70)
    a=seg(t,19.2,23.2)
    if a>0:
        for i,(l1,v,col,t0) in enumerate((('SEÇİMDEN ÖNCE ALAN','−%13',R,19.7),('SEÇİMDEN SONRA ALAN','+%43',G,21.5))):
            k=ease((t-t0)/0.3)*a; y=520+i*400
            rrect(c,120,y,840,330,36); c.set_source_rgba(*col,0.16*k); c.fill(); rrect(c,120,y,840,330,36); c.set_source_rgba(*col,k); c.set_line_width(6); c.stroke()
            txt(c,l1,540,y+100,52,WH,alpha=k); txt(c,v,540,y+255,130,col,alpha=k)
    a=seg(t,23.2,26.6)
    if a>0:
        p=1+0.05*math.sin((t-23.2)*6); c.save(); c.translate(540,760); c.scale(p,p); txt(c,'BU SEFER?',0,0,130,Y,alpha=a); c.restore()
        txt(c,'KİMSE BİLMİYOR',540,940,70,WH,alpha=ease((t-25.3)/0.3)*a)
    cta(c,t,26.7,'BORSAYA GİRMEYİ','DÜŞÜNEN ARKADAŞINA')
# ---------- T2: dolar
def t2(c,t):
    a=seg(t,3.8,12.6)
    if a>0:
        txt(c,'1 DOLAR',540,440,56,GR,alpha=a)
        steps=[(3.8,19.60,19.60),(6.2,19.60,20.08),(8.8,20.08,26.95),(11.2,26.95,29.54)]
        v=19.60
        for t0,a0,a1 in steps:
            if t>=t0: v=a0+(a1-a0)*ease((t-t0)/0.7)
        hot=min(1,(v-19.6)/9.94); col=tuple(WH[i]+(R[i]-WH[i])*hot for i in range(3))
        txt(c,f'{v:.2f}'.replace('.',',')+' TL',540,680,170,col,alpha=a)
        rows=[('12 MAYIS','seçimden önce','19,60',3.9),('30 MAYIS','seçimden 2 gün sonra','20,08',6.2),('27 TEMMUZ','2 ay sonra','26,95',8.8),('29 ARALIK','yıl sonu','29,54',11.2)]
        for i,(d,s,val,t0) in enumerate(rows):
            k=ease((t-t0)/0.3)*a; y=800+i*135
            if k<=0: continue
            rrect(c,110,y,860,112,24); c.set_source_rgba(1,1,1,0.09*k); c.fill()
            txt(c,d,150,y+52,46,WH,align='l',alpha=k); txt(c,s,150,y+92,30,GR,align='l',alpha=k,weight=False); txt(c,val,770,y+74,60,Y,align='l',alpha=k)
    a=seg(t,12.6,16.7)
    if a>0:
        txt(c,'100.000 TL\'LİK DOLAR',540,520,58,GR,alpha=a); txt(c,'yıl sonunda',540,585,38,GR,alpha=a,weight=False)
        k=ease((t-14.3)/1.3); n=100000+50700*k
        txt(c,fmt(round(n/100)*100)+' TL',540,860,150,tuple(WH[i]+(G[i]-WH[i])*k for i in range(3)),alpha=a)
        badge(c,540,1040,'+%51',G,ease((t-15.4)/0.3)*a,76)
    a=seg(t,16.7,21.8)
    if a>0:
        txt(c,'BUGÜN TABLO FARKLI',540,470,66,Y,alpha=a)
        for i,(lab,val,col,t0) in enumerate((('MAYIS 2023',8.5,GR,18.6),('BUGÜN',36,R,20.5))):
            k=ease((t-t0)/0.6)*a; y=640+i*290
            txt(c,lab,130,y,46,WH,align='l',alpha=ease((t-t0)/0.3)*a)
            rrect(c,130,y+30,820,110,24); c.set_source_rgba(1,1,1,0.08*a); c.fill()
            w=max(820*val/36*k,1); rrect(c,130,y+30,max(w,48),110,24); c.set_source_rgba(*col,k); c.fill()
            txt(c,'%'+('8,5' if i==0 else '36'),130+max(w,48)+24 if i==0 else 160,y+108,64,WH,align='l',alpha=k)
        txt(c,'POLİTİKA FAİZİ',540,1290,40,GR,alpha=a,weight=False)
    cta(c,t,22.0,'DOLAR BEKLEYEN','ARKADAŞINA')
# ---------- T3: hangisi (avatarsız)
def t3(c,t):
    a=seg(t,0,4.2,0.15)
    if a>0:
        txt(c,'GEÇEN SEÇİMDE',540,620,60,GR,alpha=a)
        for i,(n,t0,col) in enumerate((('BORSA?',0.7,BL),('DOLAR?',1.6,G),('ALTIN?',2.25,GD))):
            k=ease((t-t0)/0.25)*a; c.save(); c.translate(540,800+i*190); c.scale(0.7+0.3*k,0.7+0.3*k); txt(c,n,0,0,150,col,alpha=k); c.restore()
    a=seg(t,4.2,8.0)
    if a>0:
        txt(c,'12 MAYIS 2023',540,640,64,Y,alpha=a); txt(c,'seçimden 2 gün önce',540,700,38,GR,alpha=a,weight=False)
        k=ease((t-6.2)/0.3)*a; rrect(c,170,800,740,300,40); c.set_source_rgba(1,1,1,0.10*k); c.fill(); txt(c,'100.000 TL',540,990,120,WH,alpha=k)
    a=seg(t,8.0,19.2)
    if a>0:
        txt(c,'YIL SONU · 29 ARALIK 2023',540,600,46,GR,alpha=a)
        x0=130; full=780
        for i,(n,val,col,t0) in enumerate((('BORSA',155.8,BL,9.1),('ALTIN',153.1,GD,11.5),('DOLAR',150.7,G,14.1))):
            k=ease((t-t0)/1.0); y=700+i*230; al=ease((t-t0+0.3)/0.3)*a
            if al<=0: continue
            txt(c,n,x0,y,50,WH,align='l',alpha=al)
            v=100+(val-100)*k; w=full*v/160
            rrect(c,x0,y+24,full,96,22); c.set_source_rgba(1,1,1,0.07*al); c.fill()
            rrect(c,x0,y+24,w,96,22); c.set_source_rgba(*col,al); c.fill()
            txt(c,str(int(round(v)))+' BİN',x0+26,y+92,56,DK,align='l',alpha=al)
        m=ease((t-17.2)/0.3)*a
        if m>0: badge(c,540,1440,'NEREDEYSE AYNI',Y,m,60,DK)
    a=seg(t,19.2,22.1)
    if a>0:
        txt(c,'ASIL DEĞİŞEN',540,660,64,GR,alpha=a); txt(c,'LİRANIN DEĞERİ',540,790,104,Y,alpha=ease((t-20.5)/0.3)*a)
        k=ease((t-21.0)/0.3)*a; rrect(c,150,900,780,220,36); c.set_source_rgba(1,1,1,0.09*k); c.fill()
        txt(c,'1 DOLAR',540,975,40,GR,alpha=k,weight=False); txt(c,'19,60 TL  >  29,54 TL',540,1065,66,WH,alpha=k)
    cta(c,t,22.3,'"HANGİSİNİ ALSAM?"','DİYEN ARKADAŞINA')
PAL={'t1':((0.17,0.05,0.07),(0.05,0.01,0.02)),'t2':((0.03,0.13,0.09),(0.01,0.04,0.03)),'t3':((0.11,0.08,0.24),(0.03,0.02,0.09))}
if __name__=='__main__':
    for nm,dur,fn in (('t1',29.48,t1),('t2',24.63,t2),('t3',25.79,t3)):
        if len(sys.argv)<2 or nm in sys.argv:
            BG1,BG2=PAL[nm]; render(D+f'{nm}/anim.mp4',dur,fn); print(nm)
