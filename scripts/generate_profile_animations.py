from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, os, random

OUT = "assets"
N_HERO = 32
N_CARD = 24
random.seed(721642)
FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    try: return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError: return ImageFont.load_default()
FB = lambda n: font("DejaVuSans-Bold.ttf", n)
FR = lambda n: font("DejaVuSans.ttf", n)
FM = lambda n: font("DejaVuSansMono.ttf", n)

def canvas(w, h):
    im = Image.new("RGB", (w, h))
    p = im.load()
    for y in range(h):
        for x in range(w):
            p[x,y] = (4 + int(2*y/h), 10 + int(7*x/w), 25 + int(15*x/w))
    im = im.convert("RGBA")
    d = ImageDraw.Draw(im, "RGBA")
    for x in range(0,w,34): d.line((x,0,x,h), fill=(100,160,225,16))
    for y in range(0,h,34): d.line((0,y,w,y), fill=(100,160,225,16))
    return im

def save(frames, path, duration):
    q = [f.convert("RGB").quantize(colors=160, method=Image.Quantize.MEDIANCUT) for f in frames]
    q[0].save(path, save_all=True, append_images=q[1:], duration=duration, loop=0, optimize=True, disposal=2)
    print(path, os.path.getsize(path))

def hero():
    w,h=1200,360; frames=[]
    stars=[(random.randint(630,1180),random.randint(18,342),random.uniform(.5,1.5),random.random()*math.tau) for _ in range(75)]
    pts=[(830,115),(900,78),(980,105),(1055,85),(1100,145),(1060,235),(970,270),(880,245),(815,185)]
    links=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,7),(7,8),(8,0),(0,6),(1,7),(2,5),(3,8)]
    core=[(-16,-5),(-7,-19),(8,-10),(20,-20),(-5,12),(11,9),(22,19)]
    core_links=[(0,1),(1,2),(2,3),(0,4),(4,5),(5,6),(1,4),(2,5)]
    for f in range(N_HERO):
        t=f/N_HERO; im=canvas(w,h); d=ImageDraw.Draw(im,"RGBA")
        for x,y,r,p in stars:
            a=int(70+150*(.5+.5*math.sin(t*math.tau*2+p)))
            d.ellipse((x-r,y-r,x+r,y+r),fill=(105,220,255,a))
        cx,cy=940,180
        for rx,ry,ang,col in [(190,78,-.48,(45,205,245,115)),(154,120,.65,(125,120,255,105)),(116,154,1.25,(188,120,255,90))]:
            ring=[]
            for k in range(120):
                a=k*math.tau/120; xx=rx*math.cos(a); yy=ry*math.sin(a)
                ring.append((cx+xx*math.cos(ang)-yy*math.sin(ang),cy+xx*math.sin(ang)+yy*math.cos(ang)))
            d.line(ring+[ring[0]],fill=col,width=2)
            a=t*math.tau+ang; xx=rx*math.cos(a); yy=ry*math.sin(a)
            px=cx+xx*math.cos(ang)-yy*math.sin(ang); py=cy+xx*math.sin(ang)+yy*math.cos(ang)
            halo=Image.new("RGBA",(w,h),(0,0,0,0)); hd=ImageDraw.Draw(halo)
            hd.ellipse((px-18,py-18,px+18,py+18),fill=(40,205,255,110))
            im=Image.alpha_composite(im,halo.filter(ImageFilter.GaussianBlur(13))); d=ImageDraw.Draw(im,"RGBA")
            d.ellipse((px-5,py-5,px+5,py+5),fill=(195,245,255,255))
        for a,b in links: d.line((*pts[a],*pts[b]),fill=(47,177,229,105),width=2)
        for i,(x,y) in enumerate(pts):
            r=4+int(2*(.5+.5*math.sin(t*math.tau*2+i*.9)))
            d.ellipse((x-r-6,y-r-6,x+r+6,y+r+6),fill=(28,170,250,25))
            d.ellipse((x-r,y-r,x+r,y+r),fill=(104,225,255,240))
        d.ellipse((cx-44,cy-44,cx+44,cy+44),fill=(5,22,44,240),outline=(88,221,255,240),width=2)
        d.ellipse((cx-31,cy-31,cx+31,cy+31),outline=(157,127,255,210),width=2)
        for a,b in core_links: d.line((cx+core[a][0],cy+core[a][1],cx+core[b][0],cy+core[b][1]),fill=(116,231,255,220),width=2)
        for x,y in core: d.ellipse((cx+x-3,cy+y-3,cx+x+3,cy+y+3),fill=(138,242,255,255))
        d.rounded_rectangle((32,28,615,332),radius=22,fill=(5,15,32,238),outline=(82,139,211,125),width=2)
        d.rounded_rectangle((58,57,108,107),radius=13,fill=(14,43,74,255),outline=(50,210,246,220),width=2)
        d.text((83,81),"SG",font=FB(18),fill=(224,249,255),anchor="mm")
        d.text((126,66),"AI SYSTEMS  /  RESEARCH  /  ENGINEERING",font=FB(14),fill=(100,218,255))
        d.text((58,128),"SATYAM GUPTA",font=FB(55),fill=(235,247,255),stroke_width=1,stroke_fill=(60,125,192))
        ux=58+int(200*(.5+.5*math.sin(t*math.tau)))
        d.rounded_rectangle((58,198,ux,203),radius=2,fill=(44,211,245,245))
        d.rounded_rectangle((min(ux+5,310),198,min(ux+72,315),203),radius=2,fill=(167,130,255,220))
        d.text((60,224),"AI  •  MACHINE LEARNING  •  DEEP LEARNING",font=FB(19),fill=(208,227,246))
        d.text((60,264),"RGIPT  |  B.Tech CSE + M.Tech Artificial Intelligence",font=FR(15),fill=(151,180,211))
        d.text((60,299),"BUILDING INTELLIGENT SYSTEMS — RESEARCH TO REALITY",font=FM(10),fill=(83,207,246))
        d.rounded_rectangle((1,1,w-2,h-2),radius=22,outline=(119,183,255,115),width=2)
        frames.append(im.convert("RGB"))
    save(frames,os.path.join(OUT,"profile-hero.gif"),90)

def card(kind,title,subtitle,filename):
    w,h=640,180; frames=[]
    colors={"solver":(61,213,245),"pulse":(239,106,190),"ocean":(52,190,231),"radar":(114,151,255),"exo":(196,156,255)}
    ac=colors[kind]
    for f in range(N_CARD):
        t=f/N_CARD; im=canvas(w,h); d=ImageDraw.Draw(im,"RGBA")
        d.rounded_rectangle((18,18,365,162),radius=18,fill=(5,17,35,238),outline=(*ac,110),width=1)
        d.text((40,43),title,font=FB(27),fill=(232,244,255))
        d.text((41,84),subtitle,font=FR(14),fill=(150,182,215))
        d.text((41,127),"RESEARCH  •  ENGINEERING  •  VERIFIED WORK",font=FM(9),fill=ac)
        sx=382+int(220*t); d.line((sx,18,sx,162),fill=(*ac,120),width=2)
        if kind=="solver":
            nodes=[(410,50),(470,35),(540,50),(600,80),(570,137),(480,140),(420,112)]
            for a,b in [(0,1),(1,2),(2,3),(3,4),(4,5),(5,6),(6,0),(0,5),(2,5),(1,6)]: d.line((*nodes[a],*nodes[b]),fill=(*ac,115),width=2)
            for i,(x,y) in enumerate(nodes):
                r=5+int(2*(.5+.5*math.sin(t*math.tau+i)))
                d.ellipse((x-r-5,y-r-5,x+r+5,y+r+5),fill=(*ac,25)); d.ellipse((x-r,y-r,x+r,y+r),fill=(*ac,245))
            d.arc((430,30,610,155),start=int(t*360)%360,end=int(t*360+190)%360,fill=(178,146,255,220),width=3)
        elif kind=="pulse":
            pts=[]
            for k in range(220):
                x=388+k*.99; phase=k/220*math.tau*3-t*math.tau*2
                y=90+22*math.sin(phase)-44*math.exp(-((phase%math.tau-math.pi)/.17)**2)
                pts.append((x,y))
            d.line(pts,fill=(*ac,235),width=3)
            px=388+int(220*t); d.ellipse((px-7,82,px+7,98),fill=(255,225,245,245))
            d.ellipse((395,30,615,150),outline=(*ac,65),width=2)
        elif kind=="ocean":
            for layer in range(5):
                pts=[]
                for k in range(140):
                    x=382+k*1.7; y=55+layer*20+11*math.sin(k*.09+t*math.tau*(1+layer*.12)+layer*.7)
                    pts.append((x,y))
                d.line(pts,fill=(ac[0],ac[1],ac[2],190-layer*23),width=2)
            d.line((392,140,620,140),fill=(140,185,255,90),width=1)
            for i in range(8):
                x=400+i*28; y=40+i*12; r=2+int(2*(.5+.5*math.sin(t*math.tau+i)))
                d.ellipse((x-r,y-r,x+r,y+r),fill=(135,235,255,230))
        elif kind=="radar":
            cx,cy=510,90
            for r in [25,48,72]: d.ellipse((cx-r,cy-r,cx+r,cy+r),outline=(*ac,125),width=2)
            a=t*math.tau; d.line((cx,cy,cx+76*math.cos(a),cy+76*math.sin(a)),fill=(118,244,255,245),width=3)
            for i,(x,y) in enumerate([(454,64),(480,111),(540,46),(571,102),(510,133),(584,60)]):
                r=3+int(4*(.5+.5*math.sin(t*math.tau*2+i)))
                d.ellipse((x-r,y-r,x+r,y+r),fill=(*ac,230))
        else:
            cx,cy=516,90
            d.ellipse((cx-16,cy-16,cx+16,cy+16),fill=(255,220,151,255))
            d.ellipse((cx-95,cy-35,cx+95,cy+35),outline=(*ac,175),width=2)
            a=t*math.tau; px=cx+95*math.cos(a); py=cy+35*math.sin(a)
            d.ellipse((px-8,py-8,px+8,py+8),fill=(156,222,255,255))
            bx=cx+int(26*math.sin(t*math.tau)); d.ellipse((bx-4,cy-4,bx+4,cy+4),fill=(17,30,58,255))
            for i in range(16):
                a=i*math.tau/16; x=cx+120*math.cos(a); y=cy+66*math.sin(a)
                d.ellipse((x-1,y-1,x+1,y+1),fill=(207,224,255,155))
        d.rounded_rectangle((1,1,w-2,h-2),radius=18,outline=(*ac,115),width=2)
        frames.append(im.convert("RGB"))
    save(frames,os.path.join(OUT,filename),100)

os.makedirs(OUT,exist_ok=True)
hero()
card("solver","SOV-OPT","NUMERICAL TRUST • SOLVER INTELLIGENCE","sov-opt.gif")
card("pulse","HIPERPULSE","SIGNAL INTEGRITY • EVIDENCE FIRST","hiperpulse.gif")
card("ocean","OCEANEMBED","SATELLITE DATA • DEPTH RECONSTRUCTION","oceanembed.gif")
card("radar","UIDAI RISK INTELLIGENCE","SPATIOTEMPORAL ANOMALY SIGNALS","uidai-risk.gif")
card("exo","EXODETECT AI","KEPLER LIGHT CURVES • TRANSIT ANALYSIS","exodetect.gif")


def extra_card(kind, title, subtitle, filename):
    w,h=640,180; frames=[]
    colors={
        "health":(77,226,190),
        "orbit":(154,132,255),
        "guard":(255,174,92)
    }
    ac=colors[kind]
    for f in range(N_CARD):
        t=f/N_CARD; im=canvas(w,h); d=ImageDraw.Draw(im,"RGBA")
        d.rounded_rectangle((18,18,365,162),radius=18,fill=(5,17,35,238),outline=(*ac,110),width=1)
        d.text((40,43),title,font=FB(27),fill=(232,244,255))
        d.text((41,84),subtitle,font=FR(14),fill=(150,182,215))
        d.text((41,127),"RESEARCH  •  ENGINEERING  •  VERIFIED WORK",font=FM(9),fill=ac)
        if kind=="health":
            cx,cy=510,88
            # A non-clinical AI cognition / safety-gate motif
            d.ellipse((cx-78,cy-65,cx+78,cy+65),outline=(*ac,100),width=2)
            d.ellipse((cx-58,cy-47,cx+58,cy+47),outline=(111,160,255,130),width=2)
            d.rounded_rectangle((cx-23,cy-23,cx+23,cy+23),radius=10,fill=(9,35,55,240),outline=(*ac,235),width=3)
            d.line((cx-12,cy,cx+12,cy),fill=(*ac,255),width=4)
            d.line((cx,cy-12,cx,cy+12),fill=(*ac,255),width=4)
            for i,(x,y) in enumerate([(416,48),(453,135),(565,43),(600,116),(520,30)]):
                r=4+int(2*(.5+.5*math.sin(t*math.tau+i)))
                d.line((cx,cy,x,y),fill=(*ac,100),width=2)
                d.ellipse((x-r,y-r,x+r,y+r),fill=(*ac,230))
            # moving signal pulse around the safety ring
            a=t*math.tau; px=cx+78*math.cos(a); py=cy+65*math.sin(a)
            d.ellipse((px-7,py-7,px+7,py+7),fill=(220,255,247,255))
        elif kind=="orbit":
            cx,cy=510,90
            nodes=[(cx,cy),(cx-82,cy-42),(cx+82,cy-44),(cx-80,cy+48),(cx+82,cy+48)]
            for i in range(1,5):
                d.line((nodes[0][0],nodes[0][1],nodes[i][0],nodes[i][1]),fill=(*ac,130),width=2)
            for x,y in nodes[1:]:
                d.ellipse((x-20,y-20,x+20,y+20),fill=(11,27,52,255),outline=(*ac,230),width=2)
                d.ellipse((x-7,y-7,x+7,y+7),fill=(*ac,230))
            d.ellipse((cx-29,cy-29,cx+29,cy+29),fill=(9,31,58,255),outline=(95,232,255,245),width=3)
            d.text((cx,cy),"AI",font=FB(17),fill=(230,250,255),anchor="mm")
            a=t*math.tau
            px=cx+100*math.cos(a); py=cy+68*math.sin(a)
            d.ellipse((px-7,py-7,px+7,py+7),fill=(224,214,255,255))
            d.arc((cx-118,cy-78,cx+118,cy+78),start=int(t*360)%360,end=int(t*360+225)%360,fill=(*ac,210),width=3)
        else:
            cx,cy=510,88
            # Shield outline with a continuously sweeping radar
            shield=[(cx,cy-70),(cx+67,cy-48),(cx+56,cy+20),(cx,cy+75),(cx-56,cy+20),(cx-67,cy-48),(cx,cy-70)]
            d.line(shield,fill=(*ac,230),width=4,joint="curve")
            d.ellipse((cx-42,cy-42,cx+42,cy+42),outline=(125,192,255,135),width=2)
            a=t*math.tau
            d.line((cx,cy,cx+58*math.cos(a),cy+58*math.sin(a)),fill=(255,221,160,245),width=3)
            for i,(x,y) in enumerate([(cx-27,cy-18),(cx+25,cy-11),(cx+14,cy+28)]):
                r=4+int(2*(.5+.5*math.sin(t*math.tau*2+i)))
                d.ellipse((x-r,y-r,x+r,y+r),fill=(*ac,240))
            d.line((cx-18,cy+2,cx-3,cy+17,cx+25,cy-17),fill=(220,255,247,240),width=4)
        d.rounded_rectangle((1,1,w-2,h-2),radius=18,outline=(*ac,115),width=2)
        frames.append(im.convert("RGB"))
    save(frames,os.path.join(OUT,filename),100)

extra_card("health","NEWGEN HEALTH AI","SAFE INTAKE • PRIVACY • GUARDRAILS","newgenhealthai.gif")
extra_card("orbit","ORBIT AGENT COMMUNITY","MULTI-AGENT • HUMAN-IN-THE-LOOP","orbit.gif")
extra_card("guard","CONTEXTGUARD","IDENTITY TRUST • EXPLAINABLE RISK","contextguard.gif")
