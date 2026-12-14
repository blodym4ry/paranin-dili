import cairocffi as cairo, subprocess, sys, math
W,H,FPS=1080,1920,30
BG1=(0.055,0.10,0.17); BG2=(0.02,0.04,0.08)
Y=(0.96,0.78,0.20); R=(0.88,0.19,0.19); G=(0.19,0.63,0.19); WH=(1,1,1); GR=(0.55,0.60,0.68)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def bg(c):
    g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*BG1); g.add_color_stop_rgb(1,*BG2)
    c.set_source(g); c.paint()
def txt(c,s,x,y,size,col,align='c',alpha=1,weight=True):
    c.select_font_face('Poppins',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD if weight else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size); e=c.text_extents(s)
    xx=x-e[2]/2-e[0] if align=='c' else x
    c.move_to(xx,y); c.set_source_rgba(*col,alpha); c.show_text(s); return e
def rrect(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2)
    c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def fmt(n): return f"{int(round(n)):,}".replace(',','.')
def render(name,dur,draw):
    p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgra','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
        '-c:v','libx264','-crf','16','-preset','veryfast','-pix_fmt','yuv420p',name],stdin=subprocess.PIPE)
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,W,H)
    for f in range(int(round(dur*FPS))):
        c=cairo.Context(s); bg(c); draw(c,f/FPS); s.flush(); p.stdin.write(bytes(s.get_data()))
    p.stdin.close(); p.wait()

def counter(c,t):
    a=ease(t/0.35); txt(c,'YURT DIŞI TELEFON',540,470,62,GR,alpha=a); txt(c,'KAYIT HARCI',540,550,62,GR,alpha=a)
    k=ease((t-0.4)/2.0); n=54258+(69358-54258)*k
    if k>=0.999: n=69358
    col=tuple(WH[i]+(R[i]-WH[i])*k for i in range(3))
    txt(c,fmt(n)+' TL',540,820,150,col)
    txt(c,'2026: 54.258 TL',540,950,52,GR,alpha=ease((t-0.4)/0.3))
    if t>2.5:
        b=ease((t-2.5)/0.3); c.save(); c.translate(540,1080); c.scale(0.8+0.2*b,0.8+0.2*b)
        rrect(c,-260,-70,520,110,22); c.set_source_rgba(*R,b); c.fill(); txt(c,'+15.100 TL',0,10,78,WH,alpha=b); c.restore()

def check(c,t):
    a=ease(t/0.35); txt(c,"31 ARALIK",540,450,110,Y,alpha=a); txt(c,'GECE YARISINA KADAR',540,540,56,WH,alpha=a)
    items=[('HARCI YATIR',0.9),('ONAYI TAMAMLA',2.6)]
    for i,(s,t0) in enumerate(items):
        b=ease((t-t0)/0.35); y=720+i*190
        if b<=0: continue
        rrect(c,120,y-90,840,150,26); c.set_source_rgba(1,1,1,0.08*b); c.fill()
        c.arc(215,y-15,48,0,2*math.pi); c.set_source_rgba(*G,b); c.fill()
        ck=ease((t-t0-0.35)/0.3)
        if ck>0:
            c.set_source_rgba(*WH,b); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND)
            pts=[(192,-15),(210,5),(242,-35)]; c.move_to(pts[0][0],y+pts[0][1])
            for (px,py) in pts[1:]: c.line_to(px,y+py)
            c.stroke()
        txt(c,f'{i+1}. {s}',300,y+10,64,WH,align='l',alpha=b)
    if t>4.2:
        b=ease((t-4.2)/0.3); pulse=0.85+0.15*math.sin((t-4.2)*7)
        txt(c,'23.59',540,1180,140,R,alpha=b*pulse)

def bars(c,t):
    a=ease(t/0.35); txt(c,'EHLİYET TOPLAM MASRAF',540,420,64,GR,alpha=a)
    base=1100; maxh=380
    for i,(lab,val,col,t0) in enumerate([('2026',8800,GR,0.3),('2027',11300,R,1.0)]):
        k=ease((t-t0)/1.0); h=maxh*val/11300*k; x=260+i*320
        rrect(c,x,base-h,240,max(h,1),18); c.set_source_rgb(*col); c.fill()
        txt(c,lab,x+120,base+80,58,WH,alpha=ease((t-t0)/0.3))
        if k>0.05: txt(c,('~' if i else '')+fmt(val*min(1,k/0.999)),x+120,base-h-30,56,WH)
    if t>2.4:
        b=ease((t-2.4)/0.3); rrect(c,330,480,420,100,22); c.set_source_rgba(*R,b); c.fill(); txt(c,'+2.500 TL',540,552,70,WH,alpha=b)

if __name__=='__main__':
    which=sys.argv[1:] or ['counter','check','bars']
    D={'counter':(counter,3.9),'check':(check,6.5),'bars':(bars,3.9)}
    for w in which: render(f'/home/claude/pd_work/hz/an_{w}.mp4',D[w][1],D[w][0]); print(w)
