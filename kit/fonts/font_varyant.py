import sys,re,subprocess
key,fam,pk,w,adj=sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],sys.argv[5]
X='/home/claude/fonttest/x'
s=open('/home/claude/pd_work/karusel/gen_hafta.py').read()
s=s.replace("OUT = '/home/claude/pd_work/karusel/h22'",f"OUT = '/home/claude/pd_work/karusel/h22_{key}'")
for old in ["font-family:'Anton',sans-serif","font-family:'Archivo Black',sans-serif"]:
    s=s.replace(old,f"font-family:'{fam}',sans-serif;font-weight:{w};font-size-adjust:cap-height {adj}")
s=s.replace("font-family:'Inter',sans-serif","font-family:'Instrument Sans',sans-serif")
links=''.join("<link rel=stylesheet href='file://%s/fontsource-%s/package/%s.css'>"%(X,p,ww) for p,ww in [(pk,w),('instrument-sans','400'),('instrument-sans','500'),('instrument-sans','600'),('instrument-sans','700')])
s=s.replace("<html><head><meta charset='utf-8'>",f"<html lang='tr'><head><meta charset='utf-8'>{links}")
s=s.replace("await pg.set_content(","await pg.set_content(") 
open(f'/home/claude/fontscripts/gen_{key}.py','w').write(s)
