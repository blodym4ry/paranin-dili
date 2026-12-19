import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
BL=(0.30,0.62,1.0); DK=(0.06,0.08,0.12)
def tick(c,x,y,ok,a,s=1.0):
    c.arc(x,y,34*s,0,6.3); c.set_source_rgba(*(G if ok else R),a); c.fill()
    c.set_source_rgba(1,1,1,a); c.set_line_width(9*s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if ok: c.move_to(x-15*s,y); c.line_to(x-3*s,y+13*s); c.line_to(x+17*s,y-13*s); c.stroke()
    else:
        c.move_to(x-13*s,y-13*s); c.line_to(x+13*s,y+13*s); c.stroke(); c.move_to(x+13*s,y-13*s); c.line_to(x-13*s,y+13*s); c.stroke()
def liste(c,t):
    a=ease(t/0.3); txt(c,'"AVRUPA MALI" LİSTESİ',540,430,60,Y,alpha=a)
    rows=[('AB ÜLKELERİ',True,0.3),('İNGİLTERE',True,0.7),('NORVEÇ',True,1.0),('İSVİÇRE',True,1.3),('TÜRKİYE',False,1.9)]
    for i,(n,ok,t0) in enumerate(rows):
        k=ease((t-t0)/0.3); y=560+i*150
        if k<=0: continue
        rrect(c,130,y-62,820,124,24); c.set_source_rgba(*((1,1,1) if ok else R),(0.08 if ok else 0.22)*k); c.fill()
        txt(c,n,180,y+22,62,WH,align='l',alpha=k); tick(c,880,y,ok,k)
def sayac(c,t):
    a=ease(t/0.3); txt(c,"TİCARET BAKANI'NIN HESABI",540,470,52,GR,alpha=a)
    k=ease((t-2.0)/1.6); n=330000*k
    txt(c,fmt(n),540,820,190,tuple(WH[i]+(R[i]-WH[i])*k for i in range(3)),alpha=ease((t-1.9)/0.2))
    txt(c,'KİŞİNİN İŞİ RİSKTE',540,950,64,WH,alpha=ease((t-3.4)/0.3))
    b=ease((t-4.0)/0.3); rrect(c,300,1040,480,84,42); c.set_source_rgba(1,1,1,0.10*b); c.fill(); txt(c,"2035'e kadar · senaryo",540,1097,38,GR,alpha=b,weight=False)
def kural(c,t):
    a=ease(t/0.3); txt(c,'KURAL',540,430,70,Y,alpha=a)
    for x,l1,l2,t0 in ((300,'DEVLET','İHALESİ',0.9),(780,'FİLO','DESTEĞİ',1.9)):
        k=ease((t-t0)/0.35); c.save(); c.translate(x,720); c.scale(0.85+0.15*k,0.85+0.15*k)
        rrect(c,-205,-170,410,340,40); c.set_source_rgba(*BL,0.18*k); c.fill(); rrect(c,-205,-170,410,340,40); c.set_source_rgba(*BL,k); c.set_line_width(7); c.stroke()
        txt(c,l1,0,-10,66,WH,alpha=k); txt(c,l2,0,70,66,WH,alpha=k); c.restore()
    k=ease((t-3.0)/0.35); txt(c,'SADECE',540,1010,54,GR,alpha=k)
    k2=ease((t-3.8)/0.35); rrect(c,110,1050,860,210,30); c.set_source_rgba(*Y,k2); c.fill()
    txt(c,'LİSTEDEKİ ÜLKEDE ÜRETİLEN',540,1130,52,DK,alpha=k2); txt(c,'ELEKTRİKLİ ARACA',540,1215,70,DK,alpha=k2)
def pasta(c,t):
    a=ease(t/0.3); txt(c,'OTOMOTİV İHRACATIMIZ',540,440,58,GR,alpha=a)
    k=ease((t-0.9)/1.4); cx,cy,r=540,820,270
    c.arc(cx,cy,r,0,6.2832); c.set_source_rgba(1,1,1,0.12*a); c.fill()
    c.move_to(cx,cy); c.arc(cx,cy,r,-math.pi/2,-math.pi/2+6.2832*0.736*k); c.close_path(); c.set_source_rgba(*Y,a); c.fill()
    c.arc(cx,cy,150,0,6.2832); c.set_source_rgba(0.04,0.07,0.12,1); c.fill()
    txt(c,'%'+str(int(round(74*k))),540,860,120,WH,alpha=a)
    b=ease((t-2.4)/0.3); txt(c,"AVRUPA BİRLİĞİ'NE",540,1200,66,Y,alpha=b); txt(c,'Ocak–Kasım 2026 · OİB',540,1265,34,GR,alpha=b,weight=False)
def harita(c,t):
    a=ease(t/0.3); txt(c,'B PLANI',540,430,70,Y,alpha=a)
    A=(760,1050); B=(330,640)
    for (x,y),n1,n2,t0,col in ((A,'KOCAELİ','Türkiye',0.3,WH),(B,'CRAIOVA','Romanya · AB üyesi',2.2,G)):
        k=ease((t-t0)/0.3); c.arc(x,y,26+10*math.sin(t*4),0,6.3); c.set_source_rgba(*col,0.25*k); c.fill(); c.arc(x,y,20,0,6.3); c.set_source_rgba(*col,k); c.fill()
        txt(c,n1,x,y+92,60,WH,alpha=k); txt(c,n2,x,y+142,36,GR,alpha=k,weight=False)
    p=ease((t-1.2)/1.3)
    if p>0:
        c.set_source_rgba(*Y,1); c.set_line_width(10); c.set_dash([26,18],-t*60)
        mx,my=420,1010; c.move_to(*A)
        n=40
        for i in range(1,int(n*p)+1):
            u=i/n; x=(1-u)**2*A[0]+2*(1-u)*u*mx+u*u*B[0]; y=(1-u)**2*A[1]+2*(1-u)*u*my+u*u*B[1]; c.line_to(x,y)
        c.stroke(); c.set_dash([])
    b=ease((t-3.4)/0.3); rrect(c,170,470,740,96,48); c.set_source_rgba(1,1,1,0.12*b); c.fill(); txt(c,'DEĞERLENDİRİLİYOR · KARAR YOK',540,532,40,WH,alpha=b)
def takvim(c,t):
    a=ease(t/0.3); c.save(); c.translate(540,820); s=0.9+0.1*a; c.scale(s,s)
    rrect(c,-290,-330,580,640,44); c.set_source_rgba(1,1,1,a); c.fill()
    rrect(c,-290,-330,580,170,44); c.set_source_rgba(*R,a); c.fill(); c.rectangle(-290,-230,580,70); c.fill()
    txt(c,'OCAK 2027',0,-215,68,WH,alpha=a); txt(c,'13',0,150,330,DK,alpha=ease((t-0.4)/0.3)); c.restore()
    txt(c,'YENİ GÖRÜŞME BEKLENİYOR',540,1260,50,GR,alpha=ease((t-1.2)/0.3))
if __name__=='__main__':
    D='/home/claude/pd_work/mie/'
    for nm,dur,fn in (('liste',3.9,liste),('sayac',5.5,sayac),('kural',6.8,kural),('pasta',4.4,pasta),('harita',5.5,harita),('takvim',2.9,takvim)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
