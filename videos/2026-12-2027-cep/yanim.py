import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
BL=(0.30,0.62,1.0); DK=(0.06,0.08,0.12)
def card(c,x,y,w,h,col,k,fill=0.14,r=34):
    if k<=0: return
    rrect(c,x,y,w,h,r); c.set_source_rgba(*col,fill*k); c.fill(); rrect(c,x,y,w,h,r); c.set_source_rgba(*col,k); c.set_line_width(6); c.stroke()
def pill(c,x,y,s,col,k,size=44,tc=DK):
    if k<=0: return
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[2]+60; h=size*1.7
    c.save(); c.translate(x,y); c.scale(0.8+0.2*k,0.8+0.2*k); rrect(c,-w/2,-h/2,w,h,h/2); c.set_source_rgba(*col,k); c.fill(); txt(c,s,0,size*0.36,size,tc,alpha=k); c.restore()
def hbar(c,x,y,wmax,frac,col,k,label,val,lh=34):
    if k<=0: return
    txt(c,label,x,y-18,lh,WH,align='l',alpha=k,weight=False)
    rrect(c,x,y,wmax,70,18); c.set_source_rgba(1,1,1,0.07*k); c.fill()
    w=max(1,wmax*frac*k); rrect(c,x,y,w,70,18); c.set_source_rgba(*col,k); c.fill()
    txt(c,val,x+w+24,y+52,48,col,align='l',alpha=k)
def hedef(c,t):   # 7.3-15.3  (rel: 'Orta' 0.08, %21 3.3, 'Bir yıl' 4.26, %9 6.7)
    a=ease(t/0.3); pill(c,540,420,'ORTA VADELİ PROGRAM',Y,a,40)
    txt(c,'2027 enflasyon hedefi',540,560,48,WH,alpha=a)
    k1=ease((t-4.3)/0.4); k2=ease((t-0.6)/0.5)
    # eski
    if k1>0:
        txt(c,'Geçen yılki program',230,700,34,GR,align='l',alpha=k1,weight=False)
        rrect(c,230,730,620*9/30,110,22); c.set_source_rgba(*GR,k1); c.fill(); txt(c,'%9',230+620*9/30+30,810,70,GR,align='l',alpha=ease((t-6.6)/0.3))
    txt(c,'Bu yılki program',230,930,34,WH,align='l',alpha=k2,weight=False)
    w=620*21/30*ease((t-1.0)/0.9)
    if k2>0:
        rrect(c,230,960,max(1,w),110,22); c.set_source_rgba(*R,k2); c.fill()
    txt(c,'%21',230+620*21/30+30,1040,80,R,align='l',alpha=ease((t-3.2)/0.3))
    k3=ease((t-7.0)/0.3)
    if k3>0:
        c.save(); c.translate(540,1240); c.rotate(-0.06); c.scale(0.8+0.2*k3,0.8+0.2*k3)
        rrect(c,-330,-70,660,130,24); c.set_source_rgba(*Y,k3); c.fill(); txt(c,'HEDEF 2 KATINI AŞTI',0,22,48,DK,alpha=k3); c.restore()
def butce(c,t):   # 18.5-28.9 (rel faiz 0.04, harcama 1.8, vergi 4.24, yani 7.26)
    a=ease(t/0.3); pill(c,540,400,'2027 BÜTÇESİ',Y,a,44)
    txt(c,'2026\'ya göre artış',540,520,40,GR,alpha=a,weight=False)
    hbar(c,150,640,560,41/45,R,ease((t-0.4)/0.5),'Faiz ödemeleri','%41')
    hbar(c,150,820,560,39/45,R,ease((t-2.4)/0.5),'Toplam harcama','%39')
    hbar(c,150,1000,560,36/45,(0.96,0.55,0.20),ease((t-4.4)/0.5),'Vergi gelirleri','%36')
    k=ease((t-7.4)/0.35)
    if k>0:
        card(c,150,1140,780,190,Y,k,0.12)
        txt(c,'Bütçe büyüyor',540,1215,42,WH,alpha=k); txt(c,'≈ %40',540,1300,74,Y,alpha=k)
def deflator(c,t):  # 28.9-34.4
    a=ease(t/0.3); txt(c,'Aynı program, iki rakam',540,460,48,WH,alpha=a)
    hbar(c,150,640,560,21/35,BL,ease((t-0.2)/0.5),'Enflasyon hedefi','%21')
    hbar(c,150,860,560,30.6/35,R,ease((t-1.4)/0.6),'Milli gelirdeki fiyat artışı','%30,6')
    txt(c,'Kaynak: OVP 2027-2029',540,1100,32,GR,alpha=ease((t-3.0)/0.3),weight=False)
def memur(c,t):   # 37.2-46.1 (rel memur 0.1, ocak 3.0, temmuz 4.3, fark 5.6, 6 ay 7.7)
    a=ease(t/0.3); pill(c,540,400,'MEMUR 2027 ZAMMI',Y,a,44)
    k=ease((t-0.4)/0.5)
    if k>0:
        c.set_source_rgba(1,1,1,0.25*k); c.set_line_width(8); c.move_to(160,700); c.line_to(160+760*k,700); c.stroke()
    for x,lab,val,t0 in ((300,'OCAK','%5',3.0),(780,'TEMMUZ','%4',4.3)):
        kk=ease((t-t0)/0.3)
        if kk<=0: continue
        c.arc(x,700,22,0,2*math.pi); c.set_source_rgba(*Y,kk); c.fill()
        txt(c,lab,x,640,38,GR,alpha=kk); txt(c,val,x,820,96,WH,alpha=kk)
    k2=ease((t-5.6)/0.35)
    if k2>0:
        card(c,130,940,820,200,BL,k2,0.12); txt(c,'+ enflasyon farkı',540,1030,52,BL,alpha=k2)
        txt(c,'6 AY GERİDEN',540,1105,48,WH,alpha=ease((t-7.6)/0.3))
def harc(c,t):    # 46.1-51.5 (rel 1 Ocak 0.14, %27,83 2.84)
    a=ease(t/0.3)
    c.save(); c.translate(540,560); s=0.8+0.2*a; c.scale(s,s)
    rrect(c,-170,-150,340,300,30); c.set_source_rgba(1,1,1,a); c.fill()
    rrect(c,-170,-150,340,90,30); c.set_source_rgba(*R,a); c.fill(); c.rectangle(-170,-90,340,30); c.fill()
    txt(c,'OCAK',0,-85,40,WH,alpha=a); txt(c,'1',0,110,150,DK,alpha=a); c.restore()
    txt(c,'Harçlar · Cezalar · Vergi tutarları',540,820,40,WH,alpha=ease((t-1.0)/0.3),weight=False)
    k=ease((t-2.6)/0.8)
    if k>0: txt(c,f'+%{27.83*k:.2f}'.replace('.',','),540,1000,130,R,alpha=min(1,k*3))
    txt(c,'Bir anda, tek seferde',540,1120,40,GR,alpha=ease((t-3.8)/0.3),weight=False)
def loaf(c,x,y,k,col=(0.85,0.62,0.30)):
    c.save(); c.translate(x,y); rrect(c,-34,-26,68,52,20); c.set_source_rgba(*col,k); c.fill()
    c.set_source_rgba(1,1,1,0.35*k); c.set_line_width(4)
    for dx in (-14,0,14): c.move_to(dx-4,-14); c.line_to(dx+4,-2); c.stroke()
    c.restore()
def ekmek(c,t):   # 53.0-61.3 (rel maaş 0.04, ekmek 2.34, bu yıl 4.58, 8,5 6.78)
    a=ease(t/0.3)
    txt(c,'MAAŞ',300,440,40,GR,alpha=a); txt(c,'EKMEK',780,440,40,GR,alpha=ease((t-2.2)/0.3))
    m=10+2*ease((t-0.8)/0.8); txt(c,f'{m:.0f} TL',300,540,72,WH,alpha=a)
    k=ease((t-2.2)/0.3); e=1+0.4*ease((t-3.0)/0.8)
    txt(c,f'{e:.2f} TL'.replace('.',','),780,540,72,WH,alpha=k)
    txt(c,'+%20',300,610,40,G,alpha=ease((t-1.6)/0.3)); txt(c,'+%40',780,610,40,R,alpha=ease((t-3.8)/0.3))
    k3=ease((t-4.6)/0.3)
    if k3>0:
        txt(c,'Bu yıl: 10 ekmek',540,760,44,WH,alpha=k3)
        for i in range(10): loaf(c,180+80*i,840,k3)
    k4=ease((t-6.7)/0.4)
    if k4>0:
        txt(c,'Seneye: 8,5 ekmek',540,1000,44,Y,alpha=k4)
        for i in range(9):
            if i<8: loaf(c,180+80*i,1080,k4)
            else:
                c.save(); c.rectangle(180+80*i-34,1080-30,34,60); c.clip(); loaf(c,180+80*i,1080,k4); c.restore()
        c.set_source_rgba(*R,k4); c.set_line_width(6)
        for i in (8,9):
            x=180+80*i; c.move_to(x-30,1050); c.line_to(x+30,1110); c.stroke()
if __name__=='__main__':
    D='/home/claude/pd_work/y2027/an/'
    for nm,dur,fn in (('hedef',8.0,hedef),('butce',10.4,butce),('deflator',5.5,deflator),('memur',8.9,memur),('harc',5.4,harc),('ekmek',8.3,ekmek)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
