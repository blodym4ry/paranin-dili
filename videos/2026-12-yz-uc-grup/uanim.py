import sys, math
src=open('/home/claude/paranin-dili/videos/2027-01-gecen-secim/tanim.py').read().split('# ---------- T1')[0]
exec(src)
CY=(0.25,0.85,0.95); D='/home/claude/pd_work/ucgrup/'
def kisi(c,x,y,s,col,a=1):
    c.set_source_rgba(*col,a); c.arc(x,y-s*0.95,s*0.42,0,2*math.pi); c.fill()
    rrect(c,x-s*0.55,y-s*0.42,s*1.1,s*1.25,s*0.45); c.fill()
def etiket(c,t,t0,s):
    k=ease((t-t0)/0.25); rrect(c,390,400,300,70,35); c.set_source_rgba(*CY,0.18*k); c.fill(); txt(c,s,540,448,40,CY,alpha=k)
def sahne(c,t):
    a=seg(t,5.75,10.3)
    if a>0:
        txt(c,'ELAD GİL',540,560,120,WH,alpha=a); txt(c,'ABD\'li yatırımcı',540,640,48,GR,alpha=a,weight=False)
        k=ease((t-8.1)/0.3)*a
        if k>0:
            rrect(c,120,760,840,300,40); c.set_source_rgba(1,1,1,0.10*k); c.fill()
            txt(c,'ELON MUSK',540,850,54,CY,alpha=k); txt(c,'"Doğru görünüyor"',540,970,82,WH,alpha=ease((t-9.0)/0.3)*a)
        txt(c,'Not: Gil, yapay zekâ şirketlerine',540,1170,40,WH,alpha=a*0.8,weight=False); txt(c,'yatırım yapıyor',540,1222,40,WH,alpha=a*0.8,weight=False)
    a=seg(t,10.3,15.2)
    if a>0:
        etiket(c,t,10.4,'ÖRNEK 1 / 3')
        txt(c,'BİR YAPAY ZEKÂ ŞİRKETİ',540,600,54,GR,alpha=a)
        k=ease((t-12.1)/1.8); n=1000000000*k
        txt(c,(fmt(round(n/1e6))+' Mn $') if k<1 else '1 MİLYAR $',540,840,150,tuple(WH[i]+(G[i]-WH[i])*k for i in range(3)),alpha=a)
        badge(c,540,1020,'2 YILDA · SIFIRDAN',G,ease((t-12.2)/0.3)*a,56,DK)
        txt(c,'gelir',540,1130,40,GR,alpha=a,weight=False)
    a=seg(t,15.2,19.5)
    if a>0:
        etiket(c,t,15.3,'ÖRNEK 2 / 3')
        rrect(c,120,540,840,620,44); c.set_source_rgba(*G,0.13*a); c.fill(); rrect(c,120,540,840,620,44); c.set_source_rgba(*G,a); c.set_line_width(6); c.stroke()
        txt(c,'10 YIL İÇİNDE',540,690,84,WH,alpha=ease((t-15.9)/0.3)*a)
        txt(c,'BİRÇOK HASTALIK',540,850,80,G,alpha=ease((t-16.8)/0.3)*a)
        txt(c,'TEDAVİ EDİLEBİLİR',540,980,80,G,alpha=ease((t-17.7)/0.3)*a)
        txt(c,'yazarın tahmini',540,1090,38,GR,alpha=a,weight=False)
    a=seg(t,19.5,25.9)
    if a>0:
        etiket(c,t,19.6,'ÖRNEK 3 / 3')
        k1=ease((t-19.7)/0.3)*a; kisi(c,250,860,120,WH,k1); txt(c,'1 KİŞİ',250,1090,56,WH,alpha=k1)
        k2=ease((t-21.0)/0.3)*a; txt(c,'=',540,880,150,Y,alpha=k2)
        k3=ease((t-22.1)/0.3)*a
        if k3>0:
            c.set_source_rgba(*R,k3); c.move_to(690,790); c.line_to(830,700); c.line_to(970,790); c.close_path(); c.fill()
            for i in range(4): rrect(c,712+i*64,810,36,160,8); c.fill()
            rrect(c,690,985,280,30,8); c.fill()
            txt(c,'BİR DEVLET',830,1090,56,R,alpha=k3); txt(c,'birkaç yıl önce',830,1140,34,GR,alpha=k3,weight=False)
        badge(c,540,1280,'SİBER SALDIRI GÜCÜ',R,ease((t-23.3)/0.3)*a,60)
    a=seg(t,25.9,35.1)
    if a>0:
        g=ease((t-27.3)/1.0); yk=ease((t-31.1)/0.4)
        for i in range(100):
            r,cx=divmod(i,10); x=162+cx*84; y=575+r*78; one=(i==47)
            if one:
                p=1+0.7*yk+0.1*math.sin((t-31.1)*7)*(1 if yk>=1 else 0)
                col=tuple(WH[j]+(Y[j]-WH[j])*yk for j in range(3)); kisi(c,x,y,30*p,col,a)
            else:
                col=tuple(WH[j]+(0.45-WH[j])*g for j in range(3)); kisi(c,x,y,30,col,a)
        txt(c,'100 KİŞİ',540,440,60,WH,alpha=a*(1-ease((t-27.3)/0.3)))
        txt(c,'99\'U HÂLÂ ESKİ HALİYLE TANIYOR',540,440,48,GR,alpha=ease((t-27.5)/0.3)*a*(1-ease((t-31.1)/0.3)))
        txt(c,'1\'İ İŞİNİ ÇOK HIZLANDIRIYOR',540,440,52,Y,alpha=ease((t-31.3)/0.3)*a)
    a=seg(t,35.1,38.9)
    if a>0:
        txt(c,'YAZARIN BEKLENTİSİ',540,440,50,GR,alpha=a)
        x0,x1,yb,yt=160,920,1150,560
        c.set_source_rgba(1,1,1,0.25*a); c.set_line_width(3); c.move_to(x0,yb); c.line_to(x1,yb); c.stroke()
        xm=x0+(x1-x0)*0.5
        P=[(x0+(xm-x0)*i/6, yb-12*i) for i in range(7)]+[(xm+(x1-xm)*u, yb-72-(yb-72-yt)*u**1.6) for u in (0.2,0.4,0.6,0.8,1.0)]
        poly(c,P,ease((t-35.3)/2.2)*(len(P)-1),CY)
        txt(c,'2026',x0+120,yb+60,44,GR,alpha=a); txt(c,'2027',xm+200,yb+60,44,WH,alpha=a)
        badge(c,330,700,'10 KAT',Y,ease((t-37.4)/0.3)*a,84,DK)
    a=seg(t,38.9,41.9)
    if a>0:
        rrect(c,100,620,880,330,40); c.set_source_rgba(*Y,0.14*a); c.fill(); rrect(c,100,620,880,330,40); c.set_source_rgba(*Y,a); c.set_line_width(6); c.stroke()
        txt(c,'TAHMİN',540,770,110,Y,alpha=a); txt(c,'KESİN BİLGİ DEĞİL',540,880,62,WH,alpha=ease((t-40.6)/0.3)*a)
        txt(c,'Kaynak: Elad Gil, X, 17 Aralık 2026',540,1040,34,GR,alpha=a,weight=False)
    cta(c,t,42.0,'YAPAY ZEKÂYI','HİÇ DENEMEMİŞE')
if __name__=='__main__':
    BG1,BG2=(0.04,0.09,0.16),(0.01,0.02,0.05)
    render(D+'anim.mp4',45.42,sahne); print('ok')
