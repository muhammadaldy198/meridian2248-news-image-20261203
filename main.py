#!/usr/bin/env python3
"""Meridian2248: Thursday 3 December 2026 world news front page, 1024x1024."""
import json, os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
NAVY=(10,42,67); CREAM=(250,246,235); INK=(24,24,24); RED=(178,34,34)
GOLD=(198,140,20); TEAL=(0,105,110); GREY=(90,90,90); LINE=(60,60,60)
SERIF="/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANSB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def F(p,s): return ImageFont.truetype(p,s)

img=Image.new("RGB",(W,H),CREAM); d=ImageDraw.Draw(img)

def wrap(text,font,maxw):
    words,lines,cur=text.split(),[],""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=maxw: cur=t
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines

def badge(x,y,text,color=RED):
    f=F(SANSB,13); w=d.textlength(text,font=f)+14
    d.rectangle([x-w,y,x,y+20],fill=color)
    d.text((x-w+7,y+3),text,font=f,fill="white")

def pin(x,y,n):
    d.ellipse([x,y,x+26,y+26],fill=NAVY,outline="white",width=2)
    f=F(SANSB,14); t=str(n)
    d.text((x+13-d.textlength(t,font=f)/2,y+4),t,font=f,fill="white")

# Masthead
d.rectangle([0,0,W,106],fill=NAVY)
d.text((18,8),"THE WORLD IN ONE DAY",font=F(SANSB,17),fill=(240,200,90))
d.text((1006,8),"40 STORIES · 16 SCENES · 24 IN BRIEF",font=F(SANSB,16),fill="white",anchor="ra")
d.text((16,34),"Thursday 3 December 2026",font=F(SERIF,52),fill="white")
d.text((1006,48),"6 CONTINENTS",font=F(SANSB,19),fill=(240,200,90),anchor="ra")
d.text((1006,74),"DATE-CHECKED",font=F(SANSB,14),fill="white",anchor="ra")

# Ticker
d.rectangle([0,106,W,142],fill=(242,234,214))
d.line([0,142,W,142],fill=LINE,width=2)
d.text((18,113),"Kyiv mall kills four · November past 2°C · India 850 seats · Kim home · Clipper flyby",
       font=F(SANSB,19),fill=NAVY)

SCENES=[
 ("UKRAINE · WAR","Drone strike kills four at Kyiv mall","Obolon Oasis mall hit; 30+ hurt, third day.","Guardian · Kyiv Independent","4 KILLED",(70,90,120)),
 ("GLOBAL · CLIMATE","November first past 2°C heat mark","Copernicus: +2.05°C pre-industrial.","AFP · Guardian","+2.05°C",(20,50,90)),
 ("INDIA · PARLIAMENT","India backs 850-seat parliament","Rajya Sabha 177–65; before 2029.","The Hindu · DD News","177–65",(240,225,190)),
 ("US · ECONOMY","Jobless claims hit 1969 low","Filings fall to 181,000.","US Labor","181,000",(220,235,225)),
 ("EUROPE · DIPLOMACY","EU curbs Russian visas","8 steps cut non-essential travel.","EU Council · Kyiv Ind.","8 STEPS",(20,50,110)),
 ("US · TECH","Senate grills Nvidia chief","Huang vows chip-diversion probe.","US Senate","CHINA CHIPS",(15,15,15)),
 ("GAZA · HUMANITARIAN","Gaza storm floods 67 camps","4,902 families hit by flooding.","Anadolu · Save Children","4,902 FAMILIES",(190,215,230)),
 ("NEPAL · DISASTER","Nepal declares 3,915 dead","August flood toll formally revised.","CNN · AP","3,915 DEAD",(200,215,235)),
 ("CHINA–N. KOREA","Kim heads home by train","Tianjin, factory, armored train.","AP · Korea Herald","VISIT ENDS",(225,235,215)),
 ("AFRICA · HUMANITARIAN","1,725 flee east DR Congo","South Kivu to Burundi in 72h.","IRC · ICRC","1,725 FLED",(240,230,200)),
 ("BRAZIL · POLITICS","Brazil enacts security law","Unified policing, tougher gang law.","Wash. Post · Prensa","ENACTED",(215,235,220)),
 ("AUSTRALIA · DISASTER","M5.3 shakes Queensland","Off Mackay; no tsunami threat.","Geosci. Aust.","M5.3 QUAKE",(245,225,210)),
 ("SPACE · SCIENCE","Clipper flies past Earth","3,200 km pass, 9 instruments.","NASA · Wash. Post","20:14 UTC",(10,25,60)),
 ("CLIMATE · PACIFIC","Strongest El Niño since 1950","WMO flags record Pacific warming.","WMO","SINCE 1950",(250,220,190)),
 ("SAUDI · SECURITY","Houthi debris hits Riyadh","01:59 UTC debris fall reported.","Al-Monitor","01:59 UTC",(240,225,205)),
 ("JAPAN · MARKETS","Yen breaches 161 per dollar","Currency slides past key level.","Treasury","161/$",(235,225,235)),
]

def scene_art(x,y,w,h,n,bg):
    d.rectangle([x,y,x+w,y+h],fill=bg)
    cx,cy=x+w//2,y+h//2
    if n==1:
        for i in range(5): d.rectangle([x+18+i*(w//5),y+22,x+52+i*(w//5),y+h-8],fill=(240,200,90),outline=INK)
        d.ellipse([cx-42,cy-16,cx+42,cy+30],fill=(230,90,20)); d.ellipse([cx-20,cy-6,cx+20,cy+20],fill=RED)
    elif n==2:
        for i in range(8):
            bh=14+i*((h-30)//8); d.rectangle([x+24+i*((w-70)//8),y+h-10-bh,x+48+i*((w-70)//8),y+h-10],fill=(240,160-i*12,40))
    elif n==3:
        d.pieslice([cx-70,y+8,cx+70,y+95],180,360,fill=(210,150,40),outline=INK)
        for r in range(3):
            for i in range(9-r): d.ellipse([x+w-120+i*13,y+34+r*16,x+w-111+i*13,y+43+r*16],fill=TEAL)
    elif n in (8,12):
        d.polygon([(x+8,y+h-8),(cx-40,y+14),(cx,y+h-8)],fill=(120,150,180),outline=INK)
        d.polygon([(cx-20,y+h-8),(cx+50,y+20),(x+w-8,y+h-8)],fill=(150,175,200),outline=INK)
        d.polygon([(cx-58,y+30),(cx-40,y+14),(cx-22,y+30)],fill="white")
    elif n==7:
        for i in range(4): d.line([x+16+i*30,y+8,x+4+i*30,y+h-18],fill=(40,110,180),width=4)
        d.rectangle([x+8,y+h-22,x+w-8,y+h-6],fill=(40,110,180))
    elif n==13:
        d.ellipse([cx-70,cy-26,cx+70,cy+26],fill=(70,140,220),outline="white",width=2)
        d.line([x+12,y+h-12,x+w-14,y+14],fill=(240,200,90),width=3)
        d.rectangle([x+w-58,y+12,x+w-34,y+26],fill=(200,200,200),outline=INK)
    elif n==6:
        d.text((cx,cy),"AI",font=F(SANSB,34),fill=(120,230,120),anchor="mm")
    elif n==5:
        d.ellipse([cx-34,cy-34,cx+34,cy+34],outline=RED,width=7)
        d.line([cx-24,cy+24,cx+24,cy-24],fill=RED,width=7)
    elif n==9:
        d.rectangle([x+14,cy-8,x+w-14,cy+16],fill=(60,90,60),outline=INK)
        for i in range(6): d.rectangle([x+24+i*((w-60)//6),cy-2,x+48+i*((w-60)//6),cy+10],fill=(240,240,200))
    elif n==11:
        d.polygon([(cx-36,y+10),(cx+36,y+10),(cx+36,cy+16),(cx,y+h-8),(cx-36,cy+16)],fill=TEAL,outline=INK)
        d.line([cx-20,cy,cx-6,cy+16],fill="white",width=6); d.line([cx-6,cy+16,cx+24,cy-18],fill="white",width=6)
    elif n==14:
        for i in range(3): d.arc([x+24,y+4+i*13,x+w-24,y+34+i*13],0,180,fill=RED,width=4)
    elif n==15:
        for i in range(4): d.rectangle([x+22+i*((w-60)//4),y+30,x+58+i*((w-60)//4),y+h-8],fill=(200,180,150),outline=INK)
        d.polygon([(x+w-70,y+8),(x+w-30,y+34),(x+w-78,y+40)],fill=INK)
    elif n==16:
        pts=[(x+16,y+18),(x+w//3,y+30),(x+w//2,y+22),(x+2*w//3,y+44),(x+w-16,y+h-14)]
        d.line(pts,fill=RED,width=5)
        d.text((x+16,y+h-30),"¥",font=F(SANSB,30),fill=NAVY)
    elif n==10:
        for i in range(4):
            px=x+34+i*((w-70)//4); d.ellipse([px-7,y+22,px+7,y+36],fill=INK)
            d.line([px,y+36,px-10,y+h-10],fill=INK,width=4); d.line([px,y+36,px+12,y+h-10],fill=INK,width=4)
    else:
        for i in range(5):
            bh=max(8,h-24-i*8); d.rectangle([x+20+i*((w-50)//5),y+h-8-bh,x+44+i*((w-50)//5),y+h-8],fill=TEAL)
        d.line([x+14,y+16,x+w-14,y+34],fill=RED,width=4)

def tile(x,y,w,h,n,hero=False):
    kicker,head,deck,src,tag,bg=SCENES[n-1]
    d.rectangle([x,y,x+w,y+h],fill="white",outline=LINE,width=2)
    ah=72 if hero else 58
    scene_art(x+4,y+4,w-8,ah,n,bg)
    pin(x+8,y+8,n); badge(x+w-6,y+8,tag)
    ty=y+ah+10
    d.text((x+10,ty),kicker,font=F(SANSB,12 if hero else 11),fill=RED); ty+=16
    hf=F(SERIF,25 if hero else 19)
    for ln in wrap(head,hf,w-20)[:2]:
        d.text((x+10,ty),ln,font=hf,fill=INK); ty+=28 if hero else 22
    if hero:
        for ln in wrap(deck,F(SANS,14),w-20)[:2]:
            d.text((x+10,ty),ln,font=F(SANS,14),fill=GREY); ty+=17
    d.text((x+10,y+h-20),src,font=F(SANSB,12),fill=INK)

# Hero row
for i in range(3): tile(14+i*336,150,324,216,i+1,hero=True)
# Rows of five
for r in range(2):
    for i in range(5): tile(14+i*201,374+r*160,193,152,4+r*5+i)
# Row: scenes 14-16 + map
for i in range(3): tile(14+i*201,694,193,152,14+i)

# Map panel with pins 1-16
mx,my,mw,mh=617,694,393,152
d.rectangle([mx,my,mx+mw,my+mh],fill=(238,242,238),outline=LINE,width=2)
d.rectangle([mx,my,mx+mw,my+24],fill=NAVY)
d.text((mx+10,my+4),"THE DAY ON THE MAP",font=F(SANSB,14),fill="white")
d.text((mx+mw-10,my+4),"PINS 1–16",font=F(SANSB,14),fill=(240,200,90),anchor="ra")
try:
    gj=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"world.geojson")))
    feats=gj.get("features",[])
    for ft in feats:
        geom=ft.get("geometry") or {}
        polys=[]
        if geom.get("type")=="Polygon": polys=[geom["coordinates"]]
        elif geom.get("type")=="MultiPolygon": polys=geom["coordinates"]
        for poly in polys:
            ring=poly[0]
            pts=[(mx+8+(lon+180)/360*(mw-16), my+30+(78-lat)/140*(mh-52)) for lon,lat in ring]
            if len(pts)>2: d.polygon(pts,fill=(205,190,155),outline=(150,140,110))
except Exception:
    pass
PINXY=[(30,51),(0,0),(78,21),( -98,39),(15,50),(-98,39),(34,31),(84,28),(127,40),(29,-3),(-52,-10),(149,-22),(-30,20),(-150,0),(47,25),(138,37)]
for i,(lon,lat) in enumerate(PINXY,1):
    px=mx+8+(lon+180)/360*(mw-16); py=my+30+(78-lat)/140*(mh-52)
    px=max(mx+12,min(mx+mw-12,px)); py=max(my+38,min(my+mh-24,py))
    d.ellipse([px-10,py-10,px+10,py+10],fill=RED,outline="white",width=1)
    f=F(SANSB,10); t=str(i)
    d.text((px-d.textlength(t,font=f)/2,py-6),t,font=f,fill="white")


# Brief: 24 items, 3 columns x 8
BRIEF=[
 ("S. KOREA","Kim Keon Hee 5 yrs, 9 total","Yonhap"),("EU–META","Meta faulted on AI-scam ads","EU Comm."),
 ("DENMARK","Joins French nuclear pact","Reuters"),("HAITI","Force retakes Carrefour plant","Wash. Post"),
 ("US POLICY","Trump signs energy law","Guardian"),("ARGENTINA","$8.7B copper-gold approved","BHP"),
 ("OIL","Brent falls 3rd day","Riozone"),("MARKETS","Nasdaq +0.3%, Dow −0.2%","Nasdaq"),
 ("ISRAEL","6 MPs back Eisenkot bid","Anadolu"),("LEBANON","Hezbollah clash, army in Beirut","Guardian"),
 ("IRAN","CLAIM: Hormuz mine unverified","CBS"),("MALAYSIA","Ex-PM Muhyiddin acquitted","The Star"),
 ("ETHIOPIA","Presidency overhaul ratified","Wash. Post"),("CHESS","Game 8 drawn; Sindarov 5–3","FIDE"),
 ("CRYPTO","Bitcoin 2-yr low near $52k","WSJ"),("TIMELINE","01:59 Riyadh · 15:00 Huang","UTC"),
 ("TIMELINE","20:14 Clipper flyby","NASA"),("REGIONS","Europe 2 · Asia 4 · Americas 3","Count"),
 ("REGIONS","Africa 1 · Oceania 1 · Global 1","Count"),("KYIV","Third straight day of strikes","Kyiv Ind."),
 ("CLIMATE","First month past 2°C mark","Copernicus"),("INDIA","550 → 850 seats before 2029","DD News"),
 ("GAZA","67 camps flooded","Save Children"),("SPACE","9 instruments calibrated","NASA"),
]
by=854
d.rectangle([14,by,1010,by+24],fill=NAVY)
d.text((24,by+4),"ALSO ON THURSDAY 3 DECEMBER",font=F(SANSB,15),fill="white")
d.text((1000,by+4),"24 IN BRIEF · ALL SOURCED",font=F(SANSB,14),fill=(240,200,90),anchor="ra")
for idx,(k,t,s) in enumerate(BRIEF):
    col,row=idx//8,idx%8
    x=18+col*334; y=by+30+row*14
    d.text((x,y),k,font=F(SANSB,11),fill=RED)
    d.text((x+80,y),t,font=F(SANS,11),fill=INK)
    d.text((x+328,y),s,font=F(SANS,9),fill=GREY,anchor="ra")

# Footer
d.rectangle([14,996,1010,1018],outline=RED,width=2)
d.text((22,1000),"EXCLUDED — NOT 3 DEC: 2 Dec Kyiv embassy blast · Mauritania boat 19/21 Nov · 1 Dec Estonia border · India lower-house vote",
       font=F(SANSB,12),fill=RED)

here=os.path.dirname(os.path.abspath(__file__))
out=os.path.join(here,"entry.png")
img.save(out,optimize=True)
if os.path.isdir("/output"):
    img.save("/output/entry.png",optimize=True)
print(out, os.path.getsize(out))
