import sys, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
BL=(0.30,0.62,1.0); DK=(0.06,0.08,0.12)
def card(c,x,y,w,h,col,k,fill=0.14):
    rrect(c,x,y,w,h,34); c.set_source_rgba(*col,fill*k); c.fill(); rrect(c,x,y,w,h,34); c.set_source_rgba(*col,k); c.set_line_width(6); c.stroke()
def pill(c,x,y,s,col,k,size=44,tc=DK):
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[2]+60; h=size*1.7
    c.save(); c.translate(x,y); c.scale(0.8+0.2*k,0.8+0.2*k); rrect(c,-w/2,-h/2,w,h,h/2); c.set_source_rgba(*col,k); c.fill(); txt(c,s,0,size*0.36,size,tc,alpha=k); c.restore()
def ilan(c,t):   # 3.2–9.3
    a=ease(t/0.3); txt(c,'BANKA İLANLARI',540,420,56,GR,alpha=a)
    card(c,110,500,860,330,R,a); txt(c,'İHTİYAÇ KREDİSİ',540,590,50,WH,alpha=a); txt(c,'%5,05',430,750,130,R,alpha=a)
    pill(c,770,715,'AYLIK',R,ease((t-1.8)/0.3),50,WH)
    k=ease((t-3.5)/0.3); card(c,110,880,860,330,G,k); txt(c,'VADELİ MEVDUAT',540,970,50,WH,alpha=k); txt(c,'%43,3',430,1130,130,G,alpha=k)
    pill(c,770,1095,'YILLIK',G,ease((t-4.4)/0.3),50,DK)
def boy(c,t):    # 9.3–15.5
    a=ease(t/0.3); txt(c,'GÖZE NASIL GÖRÜNÜYOR?',540,420,52,GR,alpha=a)
    k=ease((t-1.3)/0.4); txt(c,'%5',300,860,110*(0.6+0.4*k),R,alpha=k); txt(c,'kredi',300,950,44,GR,alpha=k,weight=False); txt(c,'küçük',300,1010,48,WH,alpha=ease((t-2.2)/0.3))
    k2=ease((t-4.0)/0.4); txt(c,'%43',740,900,250*(0.6+0.4*k2),G,alpha=k2); txt(c,'mevduat',740,990,44,GR,alpha=k2,weight=False); txt(c,'büyük',740,1050,48,WH,alpha=ease((t-5.0)/0.3))
def cevir(c,t):  # 18.2–26.6
    a=ease(t/0.3); txt(c,'İKİSİ DE YILLIK',540,420,62,Y,alpha=a); txt(c,'Merkez Bankası · 4 Aralık haftası ortalaması',540,480,34,GR,alpha=a,weight=False)
    k=ease((t-1.6)/0.3); card(c,110,560,860,330,R,k); txt(c,'İHTİYAÇ KREDİSİ',540,645,48,WH,alpha=k)
    u=ease((t-3.6)/1.0); v=5.05+(60.6-5.05)*u
    txt(c,('%'+f'{v:.1f}'.replace('.',',')),540,810,140,R,alpha=k)
    k2=ease((t-6.0)/0.3); card(c,110,940,860,330,G,k2); txt(c,'VADELİ MEVDUAT',540,1025,48,WH,alpha=k2); txt(c,'%43,3',540,1190,140,G,alpha=ease((t-7.3)/0.3))
def fark(c,t):   # 31.3–34.4
    a=ease(t/0.3); base=1230; sc=10.5
    for i,(n,v,col) in enumerate((('MEVDUAT',43.3,G),('KREDİ',60.6,R))):
        k=ease((t-0.1-i*0.25)/0.6); x=200+i*400; h=v*sc*k
        rrect(c,x,base-h,280,max(h,2),22); c.set_source_rgba(*col,a); c.fill(); txt(c,n,x+140,base+68,46,WH,alpha=a)
        txt(c,'%'+str(v).replace('.',','),x+140,(base-h+80) if i==0 else (base-h-26),58,WH,alpha=ease((t-0.6-i*0.25)/0.3))
    b=ease((t-1.2)/0.3)
    if b>0:
        y1=base-43.3*sc; y2=base-60.6*sc
        c.set_source_rgba(*Y,b); c.set_line_width(6); c.set_dash([16,12]); c.move_to(200,y1); c.line_to(880,y1); c.stroke(); c.set_dash([])
        pill(c,340,(y1+y2)/2,'17 PUAN',Y,b,60)
    txt(c,'ARADAKİ FARK',540,420,60,GR,alpha=a)
def vergi(c,t):  # 34.4–37.5
    a=ease(t/0.3); txt(c,'ÜSTELİK KREDİDE',540,520,56,GR,alpha=a)
    card(c,130,620,820,430,R,a); txt(c,'FAİZ',540,740,90,WH,alpha=a)
    k=ease((t-1.4)/0.3); txt(c,'+ KKDF',540,870,84,R,alpha=k); txt(c,'+ BSMV',540,980,84,R,alpha=ease((t-1.8)/0.3))
    txt(c,'faiz üzerinden alınan vergi ve fon',540,1120,36,GR,alpha=a,weight=False)
def carp(c,t):   # 37.5–44.2
    a=ease(t/0.3); txt(c,'KREDİ TEKLİFİ GÖRDÜĞÜNDE',540,430,52,GR,alpha=a)
    k=ease((t-1.7)/0.3); txt(c,'AYLIK ORAN',350,700,64,WH,alpha=k)
    k2=ease((t-2.6)/0.3); c.save(); c.translate(760,680); c.scale(0.7+0.3*k2,0.7+0.3*k2); txt(c,'× 12',0,30,130,Y,alpha=k2); c.restore()
    k3=ease((t-3.6)/0.3); card(c,130,820,820,330,Y,k3,0.12); txt(c,'%5,05  ×  12',540,930,70,WH,alpha=k3); txt(c,'≈ %60,6',540,1070,110,R,alpha=ease((t-4.5)/0.3))
    txt(c,'kaba hesap; vergiler hariç',540,1230,34,GR,alpha=k3,weight=False)
if __name__=='__main__':
    D='/home/claude/pd_work/kredi/'
    for nm,dur,fn in (('ilan',6.2,ilan),('boy',6.3,boy),('cevir',8.5,cevir),('fark',3.2,fark),('vergi',3.2,vergi),('carp',6.8,carp)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
