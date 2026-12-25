"""Draws every illustration on the site as SVG. No photos or external files needed."""
import random
PAL={ # light, mid, dark, gap, glaze
"gold":("#ffd98a","#f0ab3f","#c97a1e","#7a3d0c","#fff1c9"),
"deep":("#f7bf62","#d98a2b","#a75a16","#5e2a08","#ffe3a6"),
"gud":("#dc9a4e","#b56a28","#80420f","#451f06","#f6c583"),
"kesar":("#ffcf5c","#f59a1f","#cf6410","#7d2f07","#fff0b0"),
"pale":("#ffeab8","#efc777","#c9953f","#83551a","#fff8e0")}
f=lambda v:("%.1f"%v).rstrip("0").rstrip(".")
def P(*a): return " ".join(x if isinstance(x,str) else f(x) for x in a)

def piece(x,y,w,h,pal="gold",seed=1,n=12,rot=0):
    """One khaja: layered front edge, puffed top, shaded side. (x,y) is front bottom-left."""
    r=random.Random(seed); L,M,D,G,Z=PAL[pal]; j=lambda a:r.uniform(-a,a)
    dx,dy=w*.2,h*.62; o=[]
    top=-h*.82; crown=-h*1.32
    # right side
    o.append('<path fill="%s" d="%s"/>'%(D,P("M",w*.97,0,"L",w+dx,-dy*.75,"C",w+dx*1.12,-dy-h*.4,w+dx,-dy-h*.7,w+dx*.95,top-dy*.8,"L",w,top,"Z")))
    for i in range(1,n,2):
        t=i/n; o.append('<path fill="none" stroke="%s" stroke-width="%s" stroke-linecap="round" d="%s"/>'%(G if i%4==1 else M,f(h*.022),P("M",w,top*t,"Q",w+dx*.6,top*t-dy*.5+j(2),w+dx*.98,top*t-dy*.78)))
    # top
    o.append('<path fill="%s" d="%s"/>'%(L,P("M",0,top,"C",w*.02,top-dy*.5,dx*.5,top-dy*.9,dx,top-dy,"C",w*.4,crown-dy*1.1,w*.85,crown-dy*.95,w+dx*.95,top-dy*.8,"C",w+dx*.7,top-dy*.4,w+dx*.2,top-dy*.1,w,top,"C",w*.7,crown,w*.3,crown,0,top,"Z")))
    for _ in range(7):
        u,v=r.uniform(.14,.86),r.uniform(.25,.8); cx=u*w+dx*v; cy=top-dy*v-(h*.36)*4*u*(1-u)*.85
        rx=w*r.uniform(.025,.07)
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity=".55"/>'%(f(cx),f(cy),f(rx),f(rx*.36),M))
        o.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>'%(f(cx-rx*.15),f(cy-rx*.14),f(rx*.7),f(rx*.18),Z))
    # front: dark gap then sheets
    o.append('<path fill="%s" d="%s"/>'%(G,P("M",0,0,"L",0,top,"C",w*.3,crown,w*.7,crown,w,top,"L",w*.98,0,"Q",w*.5,h*.07,0,0,"Z")))
    for i in range(n):
        t=i/(n-1); y0=top*t; m=y0-(h*.67)*t*t+h*.05*(1-t); th=h*.056*r.uniform(.8,1.15)
        a,b=j(w*.018),w+j(w*.018); c1,c2=m+j(h*.05),m+j(h*.05)
        col=(M,L,M,Z)[i%4] if i<n-1 else L
        o.append('<path fill="%s" d="%s"/>'%(col,P("M",a,y0,"C",w*.3,c1,w*.7,c2,b,y0+j(2),"L",b-w*.01,y0+th,"C",w*.7,c2+th*1.25,w*.3,c1+th*1.25,a+w*.01,y0+th,"Z")))
    # shadow plane on right of front
    o.append('<path fill="%s" opacity=".28" d="%s"/>'%(G,P("M",w*.74,top-h*.3,"Q",w*.9,top-h*.16,w,top,"L",w*.98,0,"L",w*.8,h*.03,"Q",w*.7,-h*.5,w*.74,top-h*.3,"Z")))
    return '<g transform="translate(%s %s) rotate(%s)">%s</g>'%(f(x),f(y),f(rot),"".join(o))

def sh(cx,cy,rx,ry,c="#3a0920",o=.22): return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity="%s"/>'%(f(cx),f(cy),f(rx),f(ry),c,o)
def thali(cx,cy,rx):
    ry=rx*.27
    return (sh(cx+rx*.05,cy+ry*.55,rx*1.02,ry)+'<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#a8661a"/>'%(f(cx),f(cy+rx*.05),f(rx),f(ry))
     +'<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#f3c14b"/>'%(f(cx),f(cy),f(rx),f(ry))+'<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#c98a28"/>'%(f(cx),f(cy),f(rx*.9),f(ry*.86))
     +'<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#e3a93a"/>'%(f(cx),f(cy+ry*.06),f(rx*.87),f(ry*.8)))
def marigold(x,y,s,c="#ff9d1c"):
    o='<g transform="translate(%s %s) scale(%s)">'%(f(x),f(y),f(s))
    for R,n,rr,col in((8,9,5,"#e2700c"),(5,7,4.6,c),(1.5,5,3.6,"#ffc02e")):
        import math
        for i in range(n):
            a=6.283*i/n+R; o+='<circle cx="%s" cy="%s" r="%s" fill="%s"/>'%(f(R*math.cos(a)),f(R*math.sin(a)),rr,col)
    return o+"</g>"
def pile(cx,by,w,pal,seed=3):
    h=w*.3
    return piece(cx-w*1.04,by,w,h,pal,seed)+piece(cx+w*.02,by+h*.12,w,h,pal,seed+1)+piece(cx-w*.56,by-h*1.12,w,h,pal,seed+2,rot=-3)

def svg(w,h,body,title=""): return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d">%s</svg>'%(w,h,w,h,body)

def product(scene,pal,bg):
    b='<rect width="800" height="800" fill="%s"/><rect y="560" width="800" height="240" fill="#3a0920" opacity=".1"/>'%bg
    if scene=="stack":
        b+=sh(420,650,300,46)
        for i,(x,r) in enumerate(((165,0),(190,-1.5),(172,1.5))): b+=piece(x,640-i*138,400,120,pal,11+i*3,rot=r)
        b+=marigold(655,652,2.6)+marigold(705,680,1.9,"#ffb01f")
    elif scene=="thali": b+=thali(400,600,345)+pile(385,602,270,pal,21)
    elif scene=="leaf":
        b+='<path d="M30 640C190 500 560 490 780 590C640 730 230 760 30 640Z" fill="#2c7a4b"/><path d="M30 640C190 500 560 490 780 590C560 600 260 610 30 640Z" fill="#4b9c5e"/>'
        for i in range(9): b+='<path d="M%d %dq50 -30 90 -64M%d %dq60 20 80 58" stroke="#8ccf86" stroke-width="3" fill="none"/>'%(130+i*62,628-i*4,130+i*62,630-i*4)
        b+=pile(400,615,270,pal,31)
    elif scene=="jar":
        b+=sh(415,690,215,36)+'<rect x="215" y="220" width="370" height="470" rx="46" fill="#fff" opacity=".55"/>'
        for r_ in range(4):
            for c in range(3): b+=piece(232+c*108+(r_%2)*8,668-r_*92,98,46,pal,40+r_*3+c,n=8,rot=(-4,3,-2)[c])
        b+='<rect x="215" y="220" width="370" height="470" rx="46" fill="none" stroke="#fff" stroke-width="10"/><path d="M250 280v340" stroke="#fff" stroke-width="16" stroke-linecap="round" opacity=".8"/><rect x="235" y="140" width="330" height="92" rx="16" fill="#b80f52"/><rect x="235" y="200" width="330" height="32" rx="10" fill="#8a0a3d"/><path d="M255 160h200" stroke="#e85b92" stroke-width="8" stroke-linecap="round"/>'
    elif scene=="box":
        b+=sh(420,690,350,44)+'<path d="M90 420L170 210H630L710 420Z" fill="#8a0a3d"/><path d="M118 405L186 228H614L682 405Z" fill="#b80f52"/>'
        for i in range(5): b+=marigold(230+i*85,315,2.1)
        b+='<path d="M90 420H710V470H90Z" fill="#5c0629"/>'
        for i,p in enumerate(("gold","deep","kesar")): b+=piece(112+i*200,500,162,66,p,60+i,n=10)
        b+='<path d="M80 462H720V690H80Z" fill="#c4155c"/><path d="M560 462H720V690H560Z" fill="#8a0a3d" opacity=".35"/><path d="M80 462H720V476H80Z" fill="#ef6b9f"/><path d="M300 520H500V640H300Z" fill="#ffc83d"/><path d="M312 532H488V628H312Z" fill="none" stroke="#b80f52" stroke-width="4"/>'+piece(345,612,95,36,"deep",77,n=7)
    return svg(800,800,b)

def garland(w,y,drop,step=26):
    o='';n=int(w/step); span=6
    for i in range(n+1):
        u=(i/n*span)%1; o+=marigold(i*step,y+drop*4*u*(1-u),1.05,"#ff9d1c" if i%3 else "#ffd23f")
    return o
def stupa(x,by,w,c1,c2):
    o='';h=w*.13
    for i in range(5):
        k=w*(1-i*.17); X=x+(w-k)/2; Y=by-(i+1)*h
        o+='<path d="M%s %sh%sv%sh-%sZ" fill="%s"/><path d="M%s %sh%sv%sh-%sZ" fill="%s"/>'%(f(X),f(Y),f(k),f(h+1),f(k),c1,f(X+k*.62),f(Y),f(k*.38),f(h+1),f(k*.38),c2)
        for q in range(int(k/34)): o+='<path d="M%s %sv-%sq7 -10 14 0v%sZ" fill="%s"/>'%(f(X+12+q*34),f(Y+h*.85),f(h*.4),f(h*.4),c2)
    return o
def hero(wide=False):
    b='<g>'
    b+='<circle cx="560" cy="430" r="372" fill="#d62a6d"/><circle cx="560" cy="430" r="300" fill="#ffc83d"/>'
    b+=stupa(40,600,330,"#d9527f","#c23a6b")+stupa(700,600,380,"#d9527f","#c23a6b")
    b+='<path d="M-900 640Q200 540 1000 596V900H-900Z" fill="#8a0a3d"/><path d="M-900 720Q200 590 1000 640V900H-900Z" fill="#780733"/>'
    b+=thali(520,715,430)+pile(500,722,345,"gold",5)
    b+=piece(105,800,200,64,"kesar",91,n=10,rot=-8)
    for x,y,s in((850,770,2.6),(905,800,2),(800,812,1.8),(330,842,2)): b+=marigold(x,y,s)
    for i in range(16):
        r=random.Random(i); b+='<path d="M%d %dl%d %dl%d %dZ" fill="%s"/>'%(r.randint(120,900),r.randint(800,870),r.randint(8,22),r.randint(-6,3),r.randint(-6,4),r.randint(5,10),r.choice(["#ffd98a","#f0ab3f"]))
    b+="</g>"
    if not wide: return svg(1000,900,b)
    return svg(1800,900,'<rect width="1800" height="900" fill="#b80f52"/><g transform="translate(800 0)">'+b+"</g>")
def exploded():
    r=random.Random(4);b=''
    for i in range(12):
        y=640-i*46; c=("#f0ab3f","#ffd98a","#e79a30","#ffe7ae")[i%4]
        if i%3==1: b+='<path d="M150 %dL330 %dL650 %dL470 %dZ" fill="#fff" opacity=".28"/>'%(y+24,y-46,y-20,y+54)
        a=[r.randint(-9,9) for _ in range(6)]
        d="M100 %dC180 %d 240 %d 320 %dC440 %d 560 %d 700 %dC640 %d 560 %d 470 %dC350 %d 220 %d 100 %dZ"%(y,y-40+a[0],y-60+a[1],y-84,y-70+a[2],y-60+a[3],y-40,y-4+a[4],y+18,y+50,y+44+a[5],y+20,y)
        b+='<path transform="translate(0 9)" d="%s" fill="#a75a16"/><path d="%s" fill="%s"/>'%(d,d,c)
        for k in range(4): b+='<ellipse cx="%d" cy="%d" rx="%d" ry="4" fill="#c97a1e" opacity=".35"/>'%(r.randint(260,540),y-r.randint(0,45),r.randint(8,22))
    return svg(800,720,sh(410,680,300,30)+b)
def article(pal,seed): 
    bg={"gold":"#ffc83d","kesar":"#b80f52","deep":"#f7a6b8","pale":"#8ed0c6","gud":"#bfe0b4"}[pal]
    b='<rect width="1200" height="675" fill="%s"/>'%bg
    k=seed%3
    if k==0: b+='<circle cx="830" cy="330" r="250" fill="#fff" opacity=".25"/>'+sh(640,575,430,50)+piece(200,560,720,215,pal,seed+7,n=14)
    elif k==1: b+=stupa(60,560,430,"#fff5","#3a092022")+stupa(720,560,460,"#fff5","#3a092022")+'<rect y="558" width="1200" height="120" fill="#3a0920" opacity=".16"/>'+thali(600,570,400)+pile(590,575,310,pal,seed)
    else:
        b+='<rect y="520" width="1200" height="155" fill="#3a0920" opacity=".12"/>'+sh(600,590,500,45)
        for i in range(3): b+=piece(110+i*325,580+(i%2)*14,270,90,pal,seed+i,rot=(-3,2,-1)[i])
        b+=garland(1200,24,90)
    return svg(1200,675,b)
