import sys; sys.path.insert(0,'/home/claude/pd_work/hz')
import importlib.util, math
src=open('/home/claude/pd_work/hz/anim.py').read().split('\ndef counter')[0]
exec(src)
GOLD=(0.96,0.78,0.20)
def takvim(c,t):
    a=ease(t/0.3)
    c.save(); c.translate(540,900); s=0.85+0.15*a; c.scale(s,s)
    rrect(c,-330,-380,660,760,44); c.set_source_rgba(1,1,1,a); c.fill()
    rrect(c,-330,-380,660,190,44); c.set_source_rgba(*R,a); c.fill()
    c.rectangle(-330,-260,660,70); c.set_source_rgba(*R,a); c.fill()
    txt(c,'OCAK 2027',0,-255,92,WH,alpha=a)
    k=ease((t-0.5)/0.35)
    txt(c,'27',0,190,430,(0.06,0.08,0.12),alpha=k)
    txt(c,'ÇARŞAMBA',0,310,66,GR,alpha=k)
    c.restore()
    b=ease((t-1.2)/0.3); txt(c,'CEVAP BU GÜNE BAĞLI',540,1400,64,GOLD,alpha=b)
def ok(c,t):
    a=ease(t/0.3)
    txt(c,'FAİZ ARTINCA FONLAR',540,430,60,GR,alpha=a)
    # sol: altın, sağ: tahvil
    for x,lab,col,t0 in ((270,'ALTIN',GOLD,0.2),(810,'TAHVİL',G,1.6)):
        k=ease((t-t0)/0.35); c.save(); c.translate(x,900); c.scale(0.8+0.2*k,0.8+0.2*k)
        rrect(c,-200,-200,400,400,40); c.set_source_rgba(*col,0.18*k); c.fill()
        rrect(c,-200,-200,400,400,40); c.set_source_rgba(*col,k); c.set_line_width(8); c.stroke()
        txt(c,lab,0,28,84,col,alpha=k); c.restore()
    txt(c,'SATTI',270,1190,64,R,alpha=ease((t-0.7)/0.3)); txt(c,'ALDI',810,1190,64,G,alpha=ease((t-2.0)/0.3))
    # akan ok
    p=ease((t-0.9)/0.9)
    if p>0:
        x0,x1=440,440+(606-440)*p; c.set_source_rgba(1,1,1,1); c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0,900); c.line_to(x1,900); c.stroke()
        c.move_to(x1-46,852); c.line_to(x1+8,900); c.line_to(x1-46,948); c.stroke()
    # akan paralar
    for i in range(5):
        ph=((t*0.7+i*0.2)%1.0)
        if t>1.0:
            c.arc(440+200*ph,900-70*math.sin(ph*math.pi),13,0,6.3); c.set_source_rgba(*GOLD,0.9*(1-abs(ph-0.5)*1.2)); c.fill()
def senaryo(c,t):
    a=ease(t/0.3)
    rrect(c,190,300,700,96,48); c.set_source_rgba(*GOLD,a); c.fill(); txt(c,'TAHMİN DEĞİL, SENARYO',540,368,50,(0.06,0.08,0.12),alpha=a)
    txt(c,'Dünya Altın Konseyi · 2027',540,460,40,GR,alpha=a,weight=False)
    base=1010; c.set_source_rgba(1,1,1,0.5*a); c.set_line_width(4); c.move_to(120,base); c.line_to(960,base); c.stroke()
    # yeşil (0.4'ten), kırmızı (4.0'dan: 'Ama faiz yüksek kalırsa')
    k=ease((t-0.5)/1.2); h=300*k
    rrect(c,170,base-h,300,max(h,1),18) if h>36 else c.rectangle(170,base-h,300,h); c.set_source_rgba(*G,1); c.fill()
    txt(c,'FAİZ İNERSE',320,base+80,44,WH,alpha=ease((t-0.3)/0.3))
    if k>0.5: txt(c,'+%10–20',320,base-h-36,86,G,alpha=ease((k-0.5)*2))
    T2=4.4; k2=ease((t-T2-0.9)/1.0); h2=230*k2
    txt(c,'FAİZ YÜKSEK KALIRSA',760,base-70,38,WH,alpha=ease((t-T2)/0.3))
    if h2>0:
        (rrect(c,610,base,300,h2,18) if h2>36 else c.rectangle(610,base,300,h2)); c.set_source_rgba(*R,1); c.fill()
    if k2>0.5: txt(c,'−%10–15',760,base+h2+96,86,R,alpha=ease((k2-0.5)*2))
def sayac(c,t):
    a=ease(t/0.3); txt(c,'100 GRAM ALTININ İÇİN',540,520,60,GR,alpha=a); txt(c,'FAİZ YÜKSEK KALIRSA',540,600,46,GR,alpha=a,weight=False)
    k=ease((t-0.5)/1.3); n=60000*k
    txt(c,'−'+fmt(max(n,0))+' TL',540,860,150,R)
    b=ease((t-2.2)/0.5)
    if b>0:
        txt(c,'ila',540,960,56,WH,alpha=b); txt(c,'−90.000 TL',540,1110,150,R,alpha=b)
    txt(c,'Bugünkü kurla · yaklaşık',540,1260,40,GR,alpha=ease((t-0.6)/0.3),weight=False)
if __name__=='__main__':
    D='/home/claude/pd_work/altin/'
    for nm,dur,fn in (('takvim',2.7,takvim),('ok',4.3,ok),('senaryo',8.0,senaryo),('sayac',4.1,sayac)):
        if len(sys.argv)<2 or nm in sys.argv: render(D+f'an_{nm}.mp4',dur,(lambda f:(lambda c,t:(c.translate(0,-150),f(c,t))))(fn))
