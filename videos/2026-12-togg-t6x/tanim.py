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
def stamp(c,x,y,s,col,k,size=48,rot=-0.06):
    if k<=0: return
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(size); w=c.text_extents(s)[2]+80
    c.save(); c.translate(x,y); c.rotate(rot); sc=1.25-0.25*k; c.scale(sc,sc)
    rrect(c,-w/2,-size*1.1,w,size*2.1,22); c.set_source_rgba(*col,k); c.fill(); txt(c,s,0,size*0.36,size,DK,alpha=k); c.restore()

def fiyat(c,t):   # 13.5-20.18 (rel hedef 0.34, 1,3 1.76, Bunu 3.44, Fuat 5.26)
    a=ease(t/0.3); pill(c,540,430,'TOGG T6X',Y,a,46)
    txt(c,'Hedef fiyat',540,580,52,WH,alpha=ease((t-0.3)/0.3))
    k=ease((t-1.6)/0.9)
    if k>0:
        txt(c,f'≈ {1.3*k:.1f}'.replace('.',','),540,780,170,Y,alpha=min(1,k*3))
        txt(c,'MİLYON TL',540,880,64,WH,alpha=ease((t-2.4)/0.3))
    k2=ease((t-3.4)/0.35)
    if k2>0:
        card(c,140,1010,800,230,BL,k2,0.10)
        txt(c,'Kaynak',540,1080,34,GR,alpha=k2,weight=False)
        txt(c,'Fuat Tosyalı',540,1150,56,WH,alpha=ease((t-5.1)/0.3))
        txt(c,'Togg Yönetim Kurulu Başkanı',540,1210,34,GR,alpha=ease((t-5.4)/0.3),weight=False)

def fark(c,t):    # 20.18-28.8 (rel T10X 1.42, 1.909 2.06, T6X 4.64, fark 7.26, 600 7.8)
    a=ease(t/0.3); txt(c,'Bugünkü en ucuz Togg vs. yeni model',540,420,40,GR,alpha=a,weight=False)
    X0=150; WM=600; MX=2.0
    k1=ease((t-1.3)/0.5)
    if k1>0:
        txt(c,'T10X (Aralık 2026 liste)',X0,560,36,WH,align='l',alpha=k1,weight=False)
        w=WM*1.909/MX*ease((t-1.5)/0.9); rrect(c,X0,590,max(1,w),120,24); c.set_source_rgba(*R,k1); c.fill()
        txt(c,'1.909.048 TL',X0,780,60,R,align='l',alpha=ease((t-2.4)/0.3))
    k2=ease((t-4.4)/0.5)
    if k2>0:
        txt(c,'T6X (hedef)',X0,880,36,WH,align='l',alpha=k2,weight=False)
        w2=WM*1.3/MX*ease((t-4.6)/0.9); rrect(c,X0,910,max(1,w2),120,24); c.set_source_rgba(*Y,k2); c.fill()
        txt(c,'≈ 1.300.000 TL',X0,1100,60,Y,align='l',alpha=ease((t-5.4)/0.3))
        # fark aralığı
        k3=ease((t-7.1)/0.4)
        if k3>0:
            xa=X0+WM*1.3/MX; xb=X0+WM*1.909/MX
            c.set_source_rgba(*G,k3); c.set_line_width(6); c.set_dash([14,10])
            c.move_to(xa,900); c.line_to(xa,1040); c.stroke(); c.move_to(xb,720); c.line_to(xb,1040); c.stroke(); c.set_dash([])
    k4=ease((t-7.6)/0.35)
    if k4>0:
        card(c,140,1180,800,170,G,k4,0.14)
        txt(c,'Fark ≈ 609 bin TL',540,1290,66,G,alpha=k4)

def takvim(c,t):  # 34.8-39.84 (rel Haziran 0.72, teslimat 2.66, sonunda 4.2)
    a=ease(t/0.3); pill(c,540,420,'TAKVİM',Y,a,44)
    k=ease((t-0.4)/0.4)
    if k>0:
        c.save(); c.translate(540,760); s=0.85+0.15*k; c.scale(s,s)
        rrect(c,-260,-230,520,460,36); c.set_source_rgba(1,1,1,0.95*k); c.fill()
        rrect(c,-260,-230,520,120,36); c.set_source_rgba(*R,k); c.fill(); c.rectangle(-260,-150,520,40); c.fill()
        txt(c,'HAZİRAN',0,-148,58,WH,alpha=k); txt(c,'2027',0,90,170,DK,alpha=ease((t-0.7)/0.3)); c.restore()
    k1=ease((t-0.9)/0.3); k2=ease((t-2.6)/0.3)
    if k1>0:
        c.arc(200,1120,20,0,2*math.pi); c.set_source_rgba(*Y,k1); c.fill()
        txt(c,'Siparişler açılıyor',250,1135,46,WH,align='l',alpha=k1)
    if k2>0:
        c.arc(200,1240,20,0,2*math.pi); c.set_source_rgba(*G,k2); c.fill()
        txt(c,'İlk teslimatlar: ay sonu',250,1255,46,WH,align='l',alpha=k2)

def acik(c,t):    # 48.18-51.06 (rel Menzili 0, donanımı 0.8, açıklanmadı 1.82)
    a=ease(t/0.25); txt(c,'Henüz belli olmayanlar',540,470,50,WH,alpha=a)
    rows=(('Kesin fiyat',0.0,'HEDEF'),('Menzil',0.1,'?'),('Donanım',0.8,'?'))
    for i,(lab,t0,v) in enumerate(rows):
        k=ease((t-t0)/0.3)
        if k<=0: continue
        y=600+i*170
        card(c,140,y,800,140,(0.55,0.60,0.68),k,0.08,26)
        txt(c,lab,190,y+90,50,WH,align='l',alpha=k)
        sz=58 if v=='?' else 44; c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); c.set_font_size(sz); tw=c.text_extents(v)[2]
        txt(c,v,890-tw,y+92,sz,Y if v!='?' else R,align='l',alpha=ease((t-t0-0.2)/0.3))
    stamp(c,540,1240,'AÇIKLANMADI',R,ease((t-1.8)/0.3),50)

if __name__=='__main__':
    D='/home/claude/pd_work/togg/an/'
    import os; os.makedirs(D,exist_ok=True)
    for nm,dur,fn in (('fiyat',6.8,fiyat),('fark',8.7,fark),('takvim',5.1,takvim),('acik',3.0,acik)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-90),f(c,t))))(fn))
