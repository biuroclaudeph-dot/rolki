import cv2,numpy as np,subprocess,glob,sys
from PIL import Image,ImageDraw,ImageFont
FONT=[f for f in glob.glob('/usr/share/fonts/truetype/google-fonts/**/Anton*.ttf',recursive=True)][0]
W,H,FPS=1080,1920,25
HOOK=(145.92,149.48); MAIN=(122.56,149.48)
C=[(122.58,"MOŻEMY SIĘ W 80–90%"),(124.6,"SPRAW NAPARZAĆ"),(125.7,"ALE 17–18 GRUDNIA"),(128.4,"DECYDUJĄ SIĘ SPRAWY POLSKIE"),(129.72,"JEŻELI POLSKA BĘDZIE MÓWIŁA"),(131.1,"JEDNYM GŁOSEM"),(131.86,"NIE DLA EU ETS"),(133.24,"NIE DLA WARUNKOWOŚCI"),(134.2,"NIE DLA KAMIENI MILOWYCH"),(135.28,"TAK DLA ROLNICTWA"),(136.38,"TAK DLA TEGO"),(137.28,"ŻEBYŚMY UTRZYMALI TEN POZIOM"),(138.66,"KTÓRY BYŁ"),(139.2,"NIE DLA TEGO"),(140.14,"ŻEBYŚMY MIELI"),(141.02,"1,5 MILIARDA EURO"),(142.12,"ROCZNIE MNIEJ"),(143.04,"CZYLI PRAWIE 7 MILIARDÓW"),(144.5,"ZŁOTYCH DLA ROLNIKÓW"),(145.88,"CZY POTRAFIMY"),(146.5,"JAKO POLITYCY"),(147.7,"OD PRAWA DO LEWA MÓWIĆ?")]
# cięcia obrazu: (czas źródła, zoom)
CUTS=[(122.56,1.0),(125.12,1.0),(128.4,1.28),(131.1,1.0),(133.24,1.28),(135.28,1.0),(137.28,1.25),(139.2,1.0),(141.02,1.3),(143.04,1.0),(145.92,1.28),(147.7,1.0)]
HC=[(145.92,1.35),(147.7,1.05)]
hooklen=HOOK[1]-HOOK[0]; TOTAL=hooklen+MAIN[1]-MAIN[0]
BARS=[(0.5,3.4,"NAPISZ KOMENTARZ 💬 I UDOSTĘPNIJ 🔄"),(12.0,14.6,"ZGADZASZ SIĘ? ZOSTAW LAJKA ❤️"),(20.5,23.0,"PODAJ DALEJ 🔄"),(TOTAL-3.2,TOTAL,"A TY CO MYŚLISZ? KOMENTUJ 💬")]
def F(s): return ImageFont.truetype(FONT,s)
def box(lines,size,pad,bg,fg,r):
    f=F(size); w=[f.getlength(l) for l in lines]; lh=int(size*1.28)
    im=Image.new('RGBA',(int(max(w))+2*pad,lh*len(lines)+int(pad*1.1)),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=bg)
    for i,l in enumerate(lines): d.text((im.width/2,pad*.55+lh*(i+.5)),l,font=f,fill=fg,anchor='mm')
    return np.array(im)
EM=ImageFont.truetype(glob.glob('/usr/share/fonts/**/NotoColorEmoji.ttf',recursive=True)[0],109)
def bar(t):
    f=F(50); parts=[]; sz=56
    for p in __import__('re').split('(💬|🔄|❤️)',t):
        if p in('💬','🔄','❤️'):
            e=Image.new('RGBA',(136,128),(0,0,0,0)); ImageDraw.Draw(e).text((0,0),p,font=EM,embedded_color=True)
            parts.append(e.crop(e.getbbox()).resize((sz,sz),Image.LANCZOS))
        elif p.strip(): parts.append(p.strip())
    g=14; w=sum(sz if not isinstance(p,str) else f.getlength(p) for p in parts)+g*(len(parts)-1)
    im=Image.new('RGBA',(int(w)+60,96),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,im.width-1,95),12,fill=(200,16,46,240)); x=30
    for p in parts:
        if isinstance(p,str): d.text((x,48),p,font=f,fill='white',anchor='lm'); x+=f.getlength(p)+g
        else: im.alpha_composite(p,(int(x),20)); x+=sz+g
    return np.array(im)
def cap(t):
    ws=t.split(); best=[t]
    if F(118).getlength(t)>760:
        k=min(range(1,len(ws)),key=lambda k:max(F(118).getlength(' '.join(ws[:k])),F(118).getlength(' '.join(ws[k:]))))
        best=[' '.join(ws[:k]),' '.join(ws[k:])]
    s=118
    while max(F(s).getlength(l) for l in best)>800: s-=4
    return box(best,s,34,(12,14,18,205),'white',14)
CAP=[(t,cap(x)) for t,x in C]; BAR=[(a,b,bar(x)) for a,b,x in BARS]
SRC=box(["źródło: Sejm"],20,1,(0,0,0,0),(255,255,255,215),0)
def paste(im,ov,cx,cy,s=1.0):
    if s!=1: ov=cv2.resize(ov,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    h,w=ov.shape[:2]; x=int(cx-w/2); y=int(cy-h/2); x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    o=ov[y0-y:y1-y,x0-x:x1-x]; a=o[...,3:].astype(np.float32)/255; r=im[y0:y1,x0:x1]
    r[:]=(r*(1-a)+o[...,:3]*a).astype(np.uint8)
cap_=cv2.VideoCapture('src/raw.mp4'); cap_.set(cv2.CAP_PROP_POS_MSEC,122000); fr={}
while True:
    n=round(cap_.get(cv2.CAP_PROP_POS_MSEC)/40); ok,f=cap_.read()
    if not ok or n>149.6*25: break
    fr[n]=cv2.cvtColor(f,cv2.COLOR_BGR2RGB)
def tie(n):
    f=fr[n][200:430,450:950]; h=cv2.cvtColor(f,cv2.COLOR_RGB2HSV)
    m=((h[...,0]>168)|(h[...,0]<3))&(h[...,1]>150)&(h[...,2]>70); xs=np.where(m)[1]
    return 450+np.median(xs) if len(xs)>60 else None
def center(a,b):
    if a<125.1: return 600.
    v=[x for x in (tie(n) for n in range(round(a*25),round(b*25))) if x]; return float(np.median(v))+8 if v else 640.
def segs(cuts,end): 
    return [(t,(cuts[i+1][0] if i+1<len(cuts) else end),z,center(t,cuts[i+1][0] if i+1<len(cuts) else end)) for i,(t,z) in enumerate(cuts)]
N=sorted(n for n in fr if n>=round(125.12*25)); TX=[(n,x) for n,x in ((n,tie(n)) for n in N) if x]
_a=np.array([a for a,_ in TX],float); _b=np.array([b for _,b in TX],float)
def track(t):
    w=np.exp(-.5*((_a-t*25)/14)**2); return float((w*_b).sum()/w.sum())+8
SH,SM=segs(HC,HOOK[1]),segs(CUTS,MAIN[1])
def render(T):
    hook=T<hooklen; t=HOOK[0]+T if hook else MAIN[0]+T-hooklen
    s=[s for s in (SH if hook else SM) if s[0]-.001<=t][-1]
    n=min(round(t*25),max(fr)); z=s[2]*(1+.035*(t-s[0])/(s[1]-s[0])); 
    ch=720/z; cw=ch*9/16; aud=t<125.1
    x0=min(max((600. if aud else track(t))-cw/2,0),1280-cw); y0=min(max((250 if aud else 185)-ch*(.42 if aud else .33),0),720-ch)
    k=H/ch; M=np.float32([[k,0,-x0*k],[0,k,-y0*k]])
    im=cv2.warpAffine(fr[n],M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    im=cv2.addWeighted(im,1.5,cv2.GaussianBlur(im,(0,0),4),-.5,3)
    q=[c for c in CAP if c[0]<=t+.02]
    if q: paste(im,q[-1][1],W/2-20,1200,min(1,.88+.04*((t-q[-1][0])*25)))
    for a,b,o in BAR:
        if a<=T<b:
            p=min(1,(T-a)/.2,(b-T)/.16) if b<TOTAL else min(1,(T-a)/.2); p=1-(1-max(p,0))**3
            paste(im,o,W/2-20-(1-p)*1000,1450)
    paste(im,SRC,105,1880)
    j=(T-hooklen)*25
    if 0<=j<3: im=cv2.addWeighted(im,1-.2*(3-j),np.full_like(im,255),.2*(3-j),0)
    return im
if __name__=='__main__':
    if sys.argv[1]=='s':
        ts=[0.0,0.8,2.2,6.2,8.0,11.0,14.5,18.5,22.5,26.7,27.3,28.2]
        o=np.vstack([np.hstack([cv2.resize(render(t),(405,720),interpolation=cv2.INTER_AREA) for t in ts[i:i+6]]) for i in(0,6)]); Image.fromarray(o).save('work/still.jpg',quality=88)
    else:
        a=f"[1:a]atrim={HOOK[0]}:{HOOK[1]},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={hooklen-.03}:d=0.03[a];[1:a]atrim={MAIN[0]}:{MAIN[1]},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={MAIN[1]-MAIN[0]-.03}:d=0.03[b];[a][b]concat=n=2:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]"
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','25','-i','-','-i','src/raw.mp4','-filter_complex',a,'-map','0:v','-map','[o]','-vf','scale=out_color_matrix=bt709:out_range=tv','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart','rolka_01.mp4'],stdin=subprocess.PIPE)
        for i in range(round(TOTAL*25)): p.stdin.write(render(i/25).tobytes())
        p.stdin.close(); p.wait()
