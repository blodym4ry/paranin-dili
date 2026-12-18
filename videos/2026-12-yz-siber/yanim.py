import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
BL=(0.30,0.62,1.0)
def kilit(c,t):
    a=ease(t/0.3)
    txt(c,'GEMINI TITANIUM',540,470,58,GR,alpha=a,weight=False)
    # kilit gövdesi
    k=ease((t-0.2)/0.4); c.save(); c.translate(540,880); c.scale(0.85+0.15*k,0.85+0.15*k)
    c.set_line_width(34); c.set_source_rgba(1,1,1,k); c.new_sub_path(); c.arc(0,-110,105,math.pi,0); c.stroke()
    c.move_to(-105,-110); c.line_to(-105,-20); c.stroke(); c.move_to(105,-110); c.line_to(105,-20); c.stroke()
    rrect(c,-190,-30,380,300,40); c.set_source_rgba(*Y,k); c.fill()
    c.arc(0,90,34,0,6.3); c.set_source_rgba(0.06,0.08,0.12,k); c.fill(); c.rectangle(-13,100,26,80); c.fill()
    c.restore()
    b=ease((t-1.0)/0.3); rrect(c,250,1230,580,100,50); c.set_source_rgba(*R,b); c.fill(); txt(c,'SATILIK DEĞİL',540,1300,58,WH,alpha=b)
def ikiyuz(c,t):
    a=ease(t/0.3); txt(c,'AYNI ARAÇ',540,470,64,GR,alpha=a)
    for x,lab,col,t0,sub in ((290,'SAVUNMA',G,0.3,'açığı kapatır'),(790,'SALDIRI',R,2.1,'açığı kullanır')):
        k=ease((t-t0)/0.35); c.save(); c.translate(x,900); c.scale(0.8+0.2*k,0.8+0.2*k)
        rrect(c,-215,-215,430,430,44); c.set_source_rgba(*col,0.16*k); c.fill()
        rrect(c,-215,-215,430,430,44); c.set_source_rgba(*col,k); c.set_line_width(8); c.stroke()
        txt(c,lab,0,10,76,col,alpha=k); txt(c,sub,0,90,40,WH,alpha=k,weight=False); c.restore()
    p=ease((t-1.3)/0.6)
    if p>0:
        c.set_source_rgba(1,1,1,p); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(520,900); c.line_to(560,900); c.stroke()
        for sx in (-1,1):
            c.move_to(540+sx*18,878); c.line_to(540+sx*34,900); c.line_to(540+sx*18,922); c.stroke()
def kural(c,t):
    a=ease(t/0.3)
    c.save(); c.translate(540,900); s=0.9+0.1*a; c.scale(s,s)
    rrect(c,-430,-360,860,720,40); c.set_source_rgba(1,1,1,a); c.fill()
    rrect(c,-430,-360,860,130,40); c.set_source_rgba(*BL,a); c.fill(); c.rectangle(-430,-290,860,60); c.fill()
    txt(c,'ÖDEME HİZMETLERİ YÖNETMELİĞİ',0,-275,42,WH,alpha=a)
    k=ease((t-0.6)/0.3); D=(0.06,0.08,0.12)
    txt(c,'MADDE 54',0,-120,60,BL,alpha=k)
    k2=ease((t-2.0)/0.3); txt(c,'Hesaptan izinsiz para çıkarsa',0,0,48,D,alpha=k2,weight=False)
    k3=ease((t-3.6)/0.35); txt(c,'İSPAT YÜKÜ',0,140,96,R,alpha=k3); txt(c,'BANKADA',0,260,110,D,alpha=ease((t-5.0)/0.3))
    c.restore()
def bildirim(c,t):
    a=ease(t/0.3)
    # telefon
    c.save(); c.translate(540,880)
    rrect(c,-270,-420,540,840,70); c.set_source_rgba(0.10,0.12,0.17,a); c.fill()
    rrect(c,-270,-420,540,840,70); c.set_source_rgba(1,1,1,0.5*a); c.set_line_width(6); c.stroke()
    txt(c,'Banka uygulaması',0,-310,40,GR,alpha=a,weight=False); txt(c,'AYARLAR',0,-240,56,WH,alpha=a)
    k=ease((t-0.8)/0.3)
    rrect(c,-220,-150,440,150,30); c.set_source_rgba(1,1,1,0.10*k); c.fill()
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(32); c.set_source_rgba(1,1,1,k); c.move_to(-195,-64); c.show_text('İşlem bildirimi')
    p=ease((t-2.0)/0.4)
    rrect(c,90,-108,120,66,33); c.set_source_rgba(*(G if p>0.5 else (0.4,0.42,0.48)),k); c.fill()
    c.arc(123+54*p,-75,26,0,6.3); c.set_source_rgba(1,1,1,k); c.fill()
    n=ease((t-2.6)/0.35)
    rrect(c,-220,60,440,170,30); c.set_source_rgba(*G,0.22*n); c.fill()
    c.set_font_size(29); c.set_source_rgba(1,1,1,n); c.move_to(-195,125); c.show_text('Hesabından işlem yapıldı')
    c.set_font_size(26); c.set_source_rgba(0.8,0.85,0.9,n); c.move_to(-195,180); c.show_text('Sen değilsen hemen bildir')
    c.restore()
    txt(c,'BİLDİRİM: AÇIK',540,400,64,G,alpha=ease((t-2.4)/0.3))
if __name__=='__main__':
    D='/home/claude/pd_work/yz/'
    for nm,dur,fn in (('kilit',5.3,kilit),('ikiyuz',4.2,ikiyuz),('kural',6.8,kural),('bildirim',5.1,bildirim)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
