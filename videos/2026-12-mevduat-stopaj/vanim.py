import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
BL=(0.30,0.62,1.0); DK=(0.06,0.08,0.12)
def card(c,x,y,w,h,col,k,fill=0.14):
    if k<=0: return
    rrect(c,x,y,w,h,34); c.set_source_rgba(*col,fill*k); c.fill(); rrect(c,x,y,w,h,34); c.set_source_rgba(*col,k); c.set_line_width(6); c.stroke()
def pill(c,x,y,s,col,k,size=44,tc=DK):
    if k<=0: return
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[2]+60; h=size*1.7
    c.save(); c.translate(x,y); c.scale(0.8+0.2*k,0.8+0.2*k); rrect(c,-w/2,-h/2,w,h,h/2); c.set_source_rgba(*col,k); c.fill(); txt(c,s,0,size*0.36,size,tc,alpha=k); c.restore()
def bar(c,x,y,w,h,col,a):
    if w<=1 or a<=0: return
    rrect(c,x,y,w,h,min(22,w/2)); c.set_source_rgba(*col,a); c.fill()

def iki(c,t):    # 4.1–8.0
    a=ease(t/0.3); base=1230
    txt(c,'AYNI FAİZ, İKİ FARKLI RAKAM',540,420,50,GR,alpha=a)
    h1=620*ease(t/0.6); bar(c,180,base-h1,300,h1,G,a); txt(c,'EKRANDA',330,base+66,44,WH,alpha=a); txt(c,'gördüğün',330,base+118,36,GR,alpha=a,weight=False)
    k=ease((t-1.0)/0.6); h2=512*k; bar(c,600,base-h2,300,h2,BL,k); txt(c,'HESABINDA',750,base+66,44,WH,alpha=k); txt(c,'eline geçen',750,base+118,36,GR,alpha=k,weight=False)
    b=ease((t-1.5)/0.3)
    if b>0:
        c.set_source_rgba(*R,b); c.set_line_width(6); c.set_dash([16,12]); c.move_to(480,base-620); c.line_to(900,base-620); c.stroke(); c.set_dash([])
        pill(c,750,base-566,'FARK',R,b,50,WH)
def brut(c,t):   # 8.0–11.5
    a=ease(t/0.3); txt(c,'BANKANIN SÖYLEDİĞİ FAİZ',540,470,52,GR,alpha=a)
    card(c,130,560,820,470,G,a); txt(c,'%40',540,830,230,G,alpha=a)
    pill(c,540,960,'VERGİ KESİLMEDEN ÖNCE',Y,ease((t-1.2)/0.3),44)
    txt(c,'örnek oran',540,1100,34,GR,alpha=a,weight=False)
def stopaj(c,t): # 11.5–18.7
    a=ease(t/0.3); txt(c,'DEVLET FAİZDEN VERGİ ALIR',540,420,52,GR,alpha=a)
    k=ease((t-1.2)/0.35); c.save(); c.translate(540,640); c.scale(0.7+0.3*k,0.7+0.3*k); txt(c,'STOPAJ',0,0,150,Y,alpha=k); c.restore()
    txt(c,'faizden kesilen verginin adı',540,720,40,WH,alpha=ease((t-1.9)/0.3),weight=False)
    b=ease((t-3.0)/0.4)
    if b>0:
        x,y,w,h=140,900,800,150; cut=w*0.175; kk=ease((t-4.3)/0.5); hide=ease((t-5.4)/0.5)
        txt(c,'FAİZİN',x,y-30,40,GR,align='l',alpha=b)
        bar(c,x,y,(w-cut*kk)*b,h,G,b)
        if kk>0:
            bar(c,x+w-cut+10*kk,y,cut,h,R,kk*(1-0.72*hide)); txt(c,'VERGİ',x+w-cut/2+10,y+h+52,38,R,alpha=kk*(1-0.6*hide))
            txt(c,'SANA KALAN',x+(w-cut)/2,y+h/2+16,48,WH,alpha=kk)
        txt(c,'banka senin yerine keser',540,y+h+130,40,WH,alpha=kk,weight=False)
        txt(c,'kesintiyi sen görmezsin',540,y+h+195,44,Y,alpha=hide)
def oran(c,t):   # 18.7–23.1
    a=ease(t/0.3); txt(c,'VADELİ HESAP',540,470,60,WH,alpha=a); pill(c,540,570,'6 AYA KADAR',BL,ease((t-0.2)/0.3),48,WH)
    k=ease((t-2.8)/0.35); card(c,130,680,820,430,R,k); c.save(); c.translate(540,950); c.scale(0.7+0.3*k,0.7+0.3*k); txt(c,'%17,5',0,0,210,R,alpha=k); c.restore()
    txt(c,'faizden kesilen vergi (stopaj)',540,1190,38,GR,alpha=ease((t-2.2)/0.3),weight=False)
def ornek(c,t):  # 23.1–36.0
    a=ease(t/0.3); pill(c,540,400,'ÖRNEK HESAP',Y,a,46)
    for i,(s,t0) in enumerate((('100.000 TL',0.1),('32 GÜN',1.1),('%40 FAİZ',2.2))):
        k=ease((t-t0)/0.3); x=200+i*340
        if k>0: rrect(c,x-150,490,300,110,26); c.set_source_rgba(1,1,1,0.09*k); c.fill(); txt(c,s,x,562,44,WH,alpha=k)
    rows=(('FAİZİN',3507,4.2,4.8,WH,''),('VERGİ',614,6.9,7.3,R,'− '),('ELİNE GEÇEN',2893,9.9,10.4,G,''))
    for i,(lab,v,t0,t1,col,pre) in enumerate(rows):
        k=ease((t-t0)/0.3); y=700+i*215
        if k<=0: continue
        card(c,110,y,860,180,col if i else GR,k,0.12 if i<2 else 0.2)
        txt(c,lab,160,y+112,46,WH,align='l',alpha=k)
        u=ease((t-t1)/0.7); n=v*u if u<0.999 else v
        c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(84); s=pre+fmt(n)+' TL'; e=c.text_extents(s)
        txt(c,s,920-e[2]-e[0],y+122,84,col,align='l',alpha=ease((t-t1)/0.2))
    txt(c,'vergi oranı %17,5 · faiz oranı örnektir',540,662,30,GR,alpha=ease((t-4.2)/0.3),weight=False)
def vade(c,t):   # 40.6–44.1
    a=ease(t/0.3); txt(c,'VADE UZADIKÇA KESİNTİ AZALIR',540,430,48,GR,alpha=a)
    rows=(('6 AYA KADAR','%17,5',0.0,R),('1 YILA KADAR','%15',0.25,Y),('1 YILDAN UZUN','%10',2.2,G))
    for i,(lab,v,t0,col) in enumerate(rows):
        k=ease((t-t0)/0.35); y=540+i*230
        if k<=0: continue
        card(c,110,y,860,190,col,k,0.22 if i==2 else 0.1); txt(c,lab,160,y+118,48,WH,align='l',alpha=k)
        c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(96); e=c.text_extents(v); txt(c,v,920-e[2]-e[0],y+130,96,col,align='l',alpha=k)
def takvim(c,t): # 46.4–56.4
    a=ease(t/0.3); out=ease((t-5.7)/0.4)
    al=a*(1-out)
    if al>0.01:
        txt(c,'BU ORANLARIN SÜRESİ',540,430,50,GR,alpha=al)
        rrect(c,290,500,500,430,36); c.set_source_rgba(1,1,1,0.95*al); c.fill(); rrect(c,290,500,500,120,36); c.set_source_rgba(*R,al); c.fill()
        c.rectangle(290,580,500,40); c.set_source_rgba(*R,al); c.fill(); txt(c,'ARALIK',540,590,56,WH,alpha=al)
        k=ease((t-1.5)/0.3); txt(c,'31',540,850,220,DK,alpha=al*k)
        txt(c,'DOLUYOR',540,1020,64,R,alpha=al*ease((t-2.5)/0.3))
        k2=ease((t-3.5)/0.35)*(1-out); txt(c,'2027 İÇİN',540,1170,48,WH,alpha=k2); txt(c,'YENİ KARAR BEKLENİYOR',540,1245,54,Y,alpha=k2)
    b=ease((t-6.0)/0.35)
    if b>0:
        txt(c,'ORAN DEĞİŞİRSE',540,470,60,Y,alpha=b)
        k=ease((t-6.9)/0.35); card(c,110,580,860,250,BL,k); txt(c,'VADESİ YENİLENEN',540,680,54,WH,alpha=k); txt(c,'HESABIN',540,760,54,WH,alpha=k)
        k2=ease((t-8.6)/0.35)
        if k2>0:
            c.set_source_rgba(*Y,k2); c.set_line_width(10); c.move_to(540,860); c.line_to(540,940); c.stroke(); c.move_to(505,910); c.line_to(540,950); c.line_to(575,910); c.stroke()
        card(c,110,980,860,220,Y,k2,0.16); txt(c,'YENİ ORANI ALIR',540,1115,64,Y,alpha=k2)
if __name__=='__main__':
    D='/home/claude/pd_work/stopaj/'
    for nm,dur,fn in (('iki',3.9,iki),('brut',3.5,brut),('stopaj',7.2,stopaj),('oran',4.4,oran),('ornek',12.9,ornek),('vade',3.5,vade),('takvim',10.0,takvim)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
