import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
WG=(0.15,0.83,0.40); BUB=(0.13,0.20,0.27); DK=(0.06,0.08,0.12); BL=(0.30,0.62,1.0)
def card(c,x,y,w,h,col,k,fill=0.14,r=34):
    if k<=0: return
    rrect(c,x,y,w,h,r); c.set_source_rgba(*col,fill*k); c.fill(); rrect(c,x,y,w,h,r); c.set_source_rgba(*col,k); c.set_line_width(6); c.stroke()
def pill(c,x,y,s,col,k,size=44,tc=DK):
    if k<=0: return
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[2]+60; h=size*1.7
    c.save(); c.translate(x,y); c.scale(0.8+0.2*k,0.8+0.2*k); rrect(c,-w/2,-h/2,w,h,h/2); c.set_source_rgba(*col,k); c.fill(); txt(c,s,0,size*0.36,size,tc,alpha=k); c.restore()
def phone(c,x,y,w,h,k,title=''):
    if k<=0: return
    rrect(c,x,y,w,h,60); c.set_source_rgba(0.09,0.12,0.16,k); c.fill(); rrect(c,x,y,w,h,60); c.set_source_rgba(0.35,0.40,0.48,k); c.set_line_width(8); c.stroke()
    rrect(c,x+w/2-70,y+22,140,26,13); c.set_source_rgba(0,0,0,k); c.fill()
    if title:
        c.rectangle(x+8,y+70,w-16,90); c.set_source_rgba(0.12,0.17,0.22,k); c.fill(); txt(c,title,x+w/2,y+128,38,WH,alpha=k)
def bubble(c,x,y,lines,k,me=False,size=38):
    if k<=0: return
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_NORMAL); c.set_font_size(size)
    w=max(c.text_extents(l)[2] for l in lines)+56; h=len(lines)*size*1.35+36
    xx=x-w if me else x
    c.save(); c.translate(0,(1-k)*30)
    rrect(c,xx,y,w,h,24); c.set_source_rgba(*((0.0,0.36,0.29) if me else BUB),k); c.fill()
    for i,l in enumerate(lines): txt(c,l,xx+28,y+20+size*1.05+i*size*1.35,size,WH,align='l',alpha=k,weight=False)
    c.restore(); return h

def uyari(c,t):   # 3.75–7.55
    a=ease(t/0.3)
    card(c,110,430,860,560,R,a,0.10)
    c.save(); c.translate(540,600); s=0.7+0.3*ease(t/0.4); c.scale(s,s)
    c.set_source_rgba(*R,a); c.move_to(0,-90); c.line_to(95,75); c.line_to(-95,75); c.close_path(); c.fill()
    txt(c,'!',0,55,120,WH,alpha=a); c.restore()
    txt(c,'EMNİYET UYARISI',540,780,66,WH,alpha=ease((t-0.4)/0.3))
    k=ease((t-0.9)/0.3); pill(c,540,880,'15 ARALIK 2026',Y,k,44)
    txt(c,'Emniyet Genel Müdürlüğü',540,1080,40,GR,alpha=ease((t-1.6)/0.3),weight=False)
    txt(c,'WhatsApp dolandırıcılığı',540,1140,40,GR,alpha=ease((t-1.6)/0.3),weight=False)
def rehber(c,t):  # 7.55–12.75
    a=ease(t/0.3)
    phone(c,190,330,700,1060,a,'Oğlum ❤'.replace(' ❤',''))
    bubble(c,230,520,['Anne, başım dertte,','kimseye söyleme'],ease((t-0.4)/0.3))
    bubble(c,230,690,['Acil para lazım,','IBAN atıyorum'],ease((t-1.6)/0.3))
    bubble(c,230,860,['TR12 0006 …'],ease((t-2.6)/0.3))
    k=ease((t-3.4)/0.35)
    if k>0:
        c.save(); c.translate(540,1150); c.rotate(-0.08); c.scale(0.8+0.2*k,0.8+0.2*k)
        rrect(c,-330,-70,660,130,24); c.set_source_rgba(*R,k); c.fill(); txt(c,'BUNU SEN YAZMADIN',0,22,50,WH,alpha=k); c.restore()
def kod(c,t):     # 14.65–20.85
    a=ease(t/0.3)
    phone(c,70,420,430,760,a,'DOLANDIRICI')
    phone(c,580,420,430,760,ease((t-2.4)/0.3),'SENİN TELEFONUN')
    k=ease((t-0.6)/0.3)
    if k>0:
        rrect(c,110,640,350,110,20); c.set_source_rgba(1,1,1,0.08*k); c.fill()
        txt(c,'Numara:',130,680,30,GR,align='l',alpha=k,weight=False); txt(c,'SENİN NUMARAN',130,730,34,Y,align='l',alpha=k)
    k2=ease((t-2.9)/0.4)
    if k2>0:
        rrect(c,610,620,370,300,26); c.set_source_rgba(0.12,0.17,0.22,k2); c.fill()
        txt(c,'WhatsApp kodu',795,690,32,GR,alpha=k2,weight=False)
        txt(c,'483 •••',795,800,70,WG,alpha=k2)
        txt(c,'kimseyle paylaşma',795,870,28,GR,alpha=k2,weight=False)
    k3=ease((t-1.2)/0.3)
    if k3>0:
        c.set_source_rgba(*Y,k3); c.set_line_width(8); c.set_dash([18,12]); c.move_to(470,950); c.line_to(610,950); c.stroke(); c.set_dash([])
        c.move_to(585,930); c.line_to(615,950); c.line_to(585,970); c.stroke()
    txt(c,'Kod SANA gelir, ona değil',540,1290,48,WH,alpha=ease((t-4.2)/0.3))
def bahane(c,t):  # 20.85–23.9
    a=ease(t/0.3)
    phone(c,190,360,700,1000,a,'Tanımadığın numara')
    bubble(c,230,560,['Yanlışlıkla sana bir kod','gönderdim, atar mısın?'],ease((t-0.2)/0.3))
    bubble(c,230,740,['Çekilişi kazandın, onay','için gelen kodu yaz'],ease((t-1.0)/0.3))
    k=ease((t-1.9)/0.35); pill(c,540,1020,'KOD İSTEYEN = DOLANDIRICI',R,k,40,WH)
def ayar(c,t):    # 26.95–36.85
    a=ease(t/0.3); txt(c,'1. AYAR',540,400,56,Y,alpha=a)
    steps=(('Ayarlar',0.6),('Hesap',1.2),('İki adımlı doğrulama',3.4))
    for i,(s,t0) in enumerate(steps):
        k=ease((t-t0)/0.3); y=480+i*150
        if k<=0: continue
        rrect(c,150,y,780,110,26); c.set_source_rgba(1,1,1,(0.07 if i<2 else 0.16)*k); c.fill()
        if i==2: rrect(c,150,y,780,110,26); c.set_source_rgba(*WG,k); c.set_line_width(5); c.stroke()
        txt(c,s,200,y+72,46,WH if i<2 else WG,align='l',alpha=k)
        if i<2: txt(c,'›',880,y+74,56,GR,alpha=k)
    k=ease((t-5.0)/0.35)
    if k>0:
        sw=ease((t-5.4)/0.3); x0=800
        rrect(c,x0,786,150,74,37); c.set_source_rgba(*(WG if sw>0.5 else GR),k); c.fill()
        c.arc(x0+37+76*sw,823,30,0,2*math.pi); c.set_source_rgba(1,1,1,k); c.fill()
    k2=ease((t-6.4)/0.35)
    if k2>0:
        card(c,110,960,860,360,WG,k2,0.10)
        txt(c,'Kodu çalsalar bile',540,1060,46,WH,alpha=k2)
        txt(c,'SENİN PIN\'İN',540,1160,74,WG,alpha=k2)
        txt(c,'olmadan giremezler',540,1250,46,WH,alpha=k2)
def cihaz(c,t):   # 36.85–41.3
    a=ease(t/0.3); txt(c,'2. AYAR',540,400,56,Y,alpha=a); txt(c,'BAĞLI CİHAZLAR',540,480,62,WH,alpha=a)
    rows=(('Senin bilgisayarın','Bugün',WH,0.4),('Bilinmeyen tarayıcı','Az önce',R,1.6))
    for i,(n,d,col,t0) in enumerate(rows):
        k=ease((t-t0)/0.3); y=570+i*190
        if k<=0: continue
        rrect(c,130,y,820,160,28); c.set_source_rgba(1,1,1,0.07*k); c.fill()
        if i==1: rrect(c,130,y,820,160,28); c.set_source_rgba(*R,k); c.set_line_width(5); c.stroke()
        rrect(c,170,y+40,100,70,10); c.set_source_rgba(*col,0.8*k); c.set_line_width(5); c.stroke()
        txt(c,n,300,y+78,42,col,align='l',alpha=k); txt(c,d,300,y+126,32,GR,align='l',alpha=k,weight=False)
    k=ease((t-2.6)/0.35); pill(c,540,1030,'TANIMIYORSAN ÇIKIŞ YAP',R,k,42,WH)
def ara(c,t):     # 41.3–45.3
    a=ease(t/0.3)
    bubble(c,170,450,['Abi acil 5 bin lazım,','akşama veririm'],a,size=42)
    k=ease((t-1.0)/0.35)
    if k>0:
        c.save(); c.translate(540,820); c.scale(0.7+0.3*k,0.7+0.3*k)
        c.arc(0,0,130,0,2*math.pi); c.set_source_rgba(*WG,k); c.fill()
        c.set_source_rgba(1,1,1,k); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.arc(-10,10,55,math.pi*0.55,math.pi*1.25); c.stroke(); c.restore()
    txt(c,'GÖNDERMEDEN ÖNCE',540,1060,58,WH,alpha=ease((t-1.6)/0.3))
    txt(c,'ONU ARA',540,1160,96,WG,alpha=ease((t-2.0)/0.3))
if __name__=='__main__':
    D='/home/claude/pd_work/wa/'
    for nm,dur,fn in (('uyari',3.8,uyari),('rehber',5.2,rehber),('kod',6.2,kod),('bahane',3.05,bahane),('ayar',9.9,ayar),('cihaz',4.45,cihaz),('ara',4.0,ara)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
