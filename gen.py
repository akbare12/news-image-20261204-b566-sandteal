#!/usr/bin/env python3
"""Render Friday 4 December 2026 world-news image, 1024x1024. Build-time only (PIL)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
SAND=(14,64,72); PAPER=(255,250,238); INK=(30,25,21); MUT=(92,80,68)
TEAL=(10,84,98); TEAL2=(17,138,138); BRICK=(203,128,92); BRICKD=(168,96,66)
PURPLE=(38,16,64); GOLD=(238,183,80); RED=(190,42,38); BLUE=(52,96,164)
SKY=(178,216,224); SEA=(64,140,168); GREEN=(74,138,84); ORANGE=(232,122,48)
FB="/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FR="/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
FS="/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
def F(s,b=True): return ImageFont.truetype(FB if b else FR,int(s))
def wrap(d,t,f,mw):
    words=t.split(); lines=[]; cur=""
    for w in words:
        x=(cur+" "+w).strip()
        if d.textlength(x,font=f)<=mw or not cur: cur=x
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
def block(d,x,y,t,f,mw,fill=INK,lh=None,maxl=9):
    lh=lh or int(f.size*1.16); ls=wrap(d,t,f,mw)[:maxl]
    for i,l in enumerate(ls): d.text((x,y+i*lh),l,font=f,fill=fill)
    return y+len(ls)*lh
def pill(d,x,y,t,bg,fg=(255,255,255),s=10.5):
    f=F(s); w=d.textlength(t,font=f)+14
    d.rounded_rectangle([x,y,x+w,y+s+8],7,fill=bg); d.text((x+7,y+3),t,font=f,fill=fg)
    return x+w
def sun(d,cx,cy,r,c=GOLD):
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c)
    for a in range(0,360,45):
        x1=cx+math.cos(math.radians(a))*(r+3); y1=cy+math.sin(math.radians(a))*(r+3)
        x2=cx+math.cos(math.radians(a))*(r+9); y2=cy+math.sin(math.radians(a))*(r+9)
        d.line([x1,y1,x2,y2],fill=c,width=3)
def flame(d,cx,cy,s=1.0):
    d.polygon([(cx-12*s,cy),(cx,cy-34*s),(cx+12*s,cy)],fill=ORANGE)
    d.polygon([(cx-6*s,cy),(cx,cy-20*s),(cx+6*s,cy)],fill=GOLD)
def ship(d,x,y,w,c=(40,52,66)):
    d.polygon([(x,y),(x+w,y),(x+w-18,y+16),(x+16,y+16)],fill=c)
    d.rectangle([x+w*0.62,y-20,x+w*0.62+26,y],fill=(240,240,235))
    d.rectangle([x+14,y-9,x+w*0.55,y],fill=(150,64,52))
def drone(d,cx,cy,s=1.0,c=INK):
    d.ellipse([cx-13*s,cy-6*s,cx+13*s,cy+6*s],fill=c)
    for dx,dy in [(-20,-11),(20,-11),(-20,11),(20,11)]:
        d.line([cx,cy,cx+dx*s,cy+dy*s],fill=c,width=max(2,int(3*s)))
        d.ellipse([cx+dx*s-8*s,cy+dy*s-3*s,cx+dx*s+8*s,cy+dy*s+3*s],outline=c,width=2)
def scene(d,x,y,w,h,kind):
    d.rounded_rectangle([x,y,x+w,y+h],8,fill=SKY)
    cx,cy=x+w/2,y+h/2
    if kind=="papua":
        sun(d,x+w-42,y+24,13)
        d.polygon([(x,y+h),(x+w*0.34,y+16),(x+w*0.58,y+h)],fill=(66,112,76))
        d.polygon([(x+w*0.36,y+h),(x+w*0.68,y+8),(x+w,y+h)],fill=(88,140,88))
        d.polygon([(x+w*0.62,y+20),(x+w*0.68,y+8),(x+w*0.75,y+21)],fill=(255,255,255))
        for i,hx in enumerate([x+34,x+92,x+w-118,x+w-62]):
            d.rectangle([hx,y+h-26,hx+34,y+h-6],fill=(245,228,196))
            d.polygon([(hx-4,y+h-26),(hx+17,y+h-42),(hx+38,y+h-26)],fill=BRICK)
        d.rectangle([x,y+h-7,x+w,y+h],fill=(52,92,60))
    elif kind=="hormuz":
        d.rectangle([x,y+h*0.58,x+w,y+h],fill=SEA)
        for i in range(6): d.arc([x+14+i*48,y+h*0.66,x+52+i*48,y+h*0.66+14],0,180,fill=(220,245,250),width=2)
        ship(d,x+22,y+h*0.52,w*0.42); flame(d,x+w*0.30,y+h*0.50,1.0)
        ship(d,x+w*0.58,y+h*0.50,w*0.36); flame(d,x+w*0.74,y+h*0.48,0.8)
        for mx in [x+w*0.48,x+w*0.90]:
            d.ellipse([mx-8,y+h*0.72-8,mx+8,y+h*0.72+8],fill=INK)
            for a in range(0,360,60): d.line([mx,y+h*0.72,mx+math.cos(math.radians(a))*14,y+h*0.72+math.sin(math.radians(a))*14],fill=INK,width=3)
        d.text((x+42,y+7),"KHASAB · MUSANDAM",font=F(11),fill=TEAL)
    elif kind=="sarov":
        d.rectangle([x,y+h-12,x+w,y+h],fill=(96,110,96))
        d.rectangle([cx-92,y+h-52,cx+92,y+h-12],fill=(228,222,208))
        d.polygon([(cx-100,y+h-52),(cx,y+h-74),(cx+100,y+h-52)],fill=(84,92,104))
        for i in range(5): d.rectangle([cx-76+i*34,y+h-42,cx-58+i*34,y+h-24],fill=BLUE)
        flame(d,cx-48,y+h-52,1.15); flame(d,cx+6,y+h-54,0.9)
        d.ellipse([cx+38,y+6,cx+104,y+44],fill=(120,120,122))
        d.ellipse([cx+58,y+2,cx+112,y+34],fill=(150,150,152))
        d.rounded_rectangle([x+w-118,y+7,x+w-8,y+29],7,fill=GREEN)
        d.text((x+w-110,y+11),"RADIATION NORMAL",font=F(10),fill=(255,255,255))
    elif kind=="factory":
        d.rectangle([x,y+h-10,x+w,y+h],fill=(100,104,96))
        d.rectangle([cx-86,y+h-40,cx+86,y+h-10],fill=(216,204,184))
        d.rectangle([cx+42,y+4,cx+60,y+h-40],fill=(130,130,134))
        for i in range(4): d.rectangle([cx-70+i*38,y+h-32,cx-48+i*38,y+h-18],fill=ORANGE)
        drone(d,x+52,y+16,0.75); drone(d,x+w-56,y+14,0.62)
        flame(d,cx-28,y+h-40,0.75)
    elif kind=="tents":
        d.rectangle([x,y+h*0.62,x+w,y+h],fill=(96,158,190))
        for i,tx in enumerate([x+26,x+104,x+182,x+252]):
            if tx+64>x+w: continue
            d.polygon([(tx,y+h*0.66),(tx+32,y+h*0.30),(tx+64,y+h*0.66)],fill=(246,240,222) if i%2 else (214,226,232))
            d.polygon([(tx+24,y+h*0.66),(tx+32,y+h*0.44),(tx+40,y+h*0.66)],fill=TEAL)
        for i in range(5): d.arc([x+16+i*62,y+h*0.74,x+62+i*62,y+h*0.74+13],0,180,fill=(235,250,255),width=2)
        d.text((x+44,y+6),"HIGHER GROUND",font=F(11),fill=TEAL)
    elif kind=="papers":
        d.rectangle([cx-104,y+8,cx-18,y+h-8],fill=(255,255,250)); d.rectangle([cx+18,y+8,cx+104,y+h-8],fill=(255,255,250))
        for i in range(4):
            d.line([cx-92,y+20+i*11,cx-32,y+20+i*11],fill=(150,150,150),width=3)
            d.line([cx+30,y+20+i*11,cx+90,y+20+i*11],fill=(150,150,150),width=3)
        d.line([cx-92,y+16,cx-32,y+h-18],fill=RED,width=5); d.line([cx-32,y+16,cx-92,y+h-18],fill=RED,width=5)
        d.text((cx+34,y+h-24),"FAKE?",font=F(15),fill=RED)
    elif kind=="jobs":
        d.line([x+34,y+10,x+34,y+h-14],fill=INK,width=3); d.line([x+34,y+h-14,x+w-22,y+h-14],fill=INK,width=3)
        pts=[(x+48,y+24),(x+110,y+30),(x+172,y+26),(x+w-96,y+h-16),(x+w-44,y+h-10)]
        d.line(pts,fill=RED,width=5)
        for px,py in pts: d.ellipse([px-5,py-5,px+5,py+5],fill=RED)
        d.text((x+w-104,y+2),"-6,000",font=F(19),fill=RED)
        d.text((x+48,y+6),"NOV PAYROLL",font=F(10.5),fill=MUT)
    elif kind=="rates":
        d.arc([cx-62,y+6,cx+62,y+2*h-14],180,360,fill=TEAL,width=10)
        a=math.radians(215); d.line([cx,y+h-14,cx+math.cos(a)*52,y+h-14+math.sin(a)*52],fill=RED,width=6)
        d.ellipse([cx-7,y+h-21,cx+7,y+h-7],fill=INK)
        d.text((x+44,y+h-28),"5.50%",font=F(13),fill=MUT); d.text((x+w-76,y+h-30),"6.00%",font=F(16),fill=RED)
        d.text((cx-42,y+h-27),"REPO +50bp",font=F(12),fill=TEAL)
    elif kind=="btc":
        d.ellipse([x+30,y+8,x+30+h-16,y+h-8],fill=GOLD,outline=ORANGE,width=4)
        d.text((x+30+(h-16)/2-11,y+h/2-19),"B",font=F(34),fill=(120,72,10))
        pts=[(x+128,y+18),(x+188,y+26),(x+238,y+16),(x+w-58,y+h-26),(x+w-24,y+h-18)]
        d.line(pts,fill=RED,width=5)
        d.text((x+150,y+6),"$50k TEST",font=F(14),fill=RED)
    elif kind=="chip":
        d.rounded_rectangle([cx-42,y+10,cx+42,y+h-10],8,fill=(38,48,66))
        d.rounded_rectangle([cx-24,y+20,cx+24,y+h-20],6,fill=TEAL2)
        d.text((cx-19,cy-11),"AI",font=F(22),fill=(255,255,255))
        for i in range(5):
            px=cx-34+i*17; d.line([px,y+10,px,y+2],fill=INK,width=3); d.line([px,y+h-10,px,y+h-2],fill=INK,width=3)
        d.text((x+46,y+12),"$50bn",font=F(17),fill=TEAL); d.text((x+w-86,y+h-30),"FLAT ~2 MO",font=F(11),fill=RED)
    elif kind=="court":
        d.polygon([(cx-96,y+22),(cx,y+4),(cx+96,y+22)],fill=(228,220,200))
        for i in range(5): d.rectangle([cx-82+i*38,y+24,cx-64+i*38,y+h-18],fill=(245,240,226),outline=(150,138,112),width=2)
        d.rectangle([cx-100,y+h-16,cx+100,y+h-8],fill=(180,168,146))
        d.line([x+w-70,y+14,x+w-38,y+38],fill=(120,76,40),width=8)
        d.rounded_rectangle([x+w-88,y+6,x+w-52,y+24],5,fill=(150,96,52))
        d.text((x+46,y+h-32),"30 → 23 YRS",font=F(15),fill=RED)
    elif kind=="sub":
        d.rectangle([x,y+h*0.34,x+w,y+h],fill=(42,104,148))
        d.rounded_rectangle([x+36,y+h*0.52,x+w-52,y+h*0.52+30],15,fill=(34,42,54))
        d.polygon([(x+w-52,y+h*0.52+4),(x+w-24,y+h*0.52-12),(x+w-24,y+h*0.52+42),(x+w-52,y+h*0.52+26)],fill=(34,42,54))
        d.rectangle([cx-16,y+h*0.52-20,cx+26,y+h*0.52+4],fill=(34,42,54))
        for i in range(6): d.ellipse([x+62+i*36,y+h*0.52+10,x+74+i*36,y+h*0.52+22],fill=GOLD)
        d.text((x+44,y+7),"8,700t",font=F(12),fill=TEAL)
    elif kind=="missile":
        d.rectangle([x,y+h-14,x+w,y+h],fill=(214,188,146))
        for bx in [x+30,x+78,x+w-96,x+w-52]: d.rectangle([bx,y+h-46,bx+34,y+h-14],fill=(238,228,204))
        d.line([x+30,y+h-16,cx+30,y+18],fill=RED,width=4)
        d.polygon([(cx+30,y+10),(cx+52,y+24),(cx+24,y+30)],fill=RED)
        sun(d,cx+78,y+20,14,ORANGE)
        d.line([x+w-34,y+h-16,cx+40,y+26],fill=TEAL,width=4)
        d.text((x+44,y+7),"INTERCEPTED · 2ND NIGHT",font=F(11.5),fill=TEAL)

HEROES=[
 (1,"INDONESIA · PAPUA","papua","62 dead in Papua, 2 in Kendari","Police said Friday: 64 dead in the series, 69 injured, 11,111 displaced; Wamena 39 dead. Main unrest was 1–2 Dec.","Reuters · AP","OFFICIAL",TEAL),
 (2,"IRAN · HORMUZ","hormuz","CLAIM: 3 tankers hit mines, burned","IRGC claimed Friday 3 tankers struck mines overnight — 2 north of Khasab, 1 near Musandam. No names or casualties; unverified.","AP · Arab News","CLAIM — UNVERIFIED",RED),
 (3,"RUSSIA · SAROV","sarov","5 dead at nuclear-weapons centre","Disclosed Friday: Thursday-night powder-charge blast at a conventional, non-nuclear ammo site. Fire out; radiation normal.","Reuters · AP","OFFICIAL",TEAL),
]
CARDS=[
 (4,"UKRAINE · WAR","factory","Explosives plant struck overnight","Kyiv: Sverdlov plant, Dzerzhinsk, hit into Friday; governor says 2 industrial sites damaged.","Reuters · Ukraine General Staff","REPORTED"),
 (5,"GAZA · AID","tents","Displacement sites 'disaster zones'","Committee urged Friday move to higher ground; 22,500 tents flooded/damaged announced Thu.","Anadolu · ANTARA","REPORTED"),
 (6,"RUSSIA · UK/FRANCE","papers","Transcript row: envoy says 'fake'","UK envoy Casey told Russia MFA Friday transcript is fake; France summoned Russian official.","Reuters · AP","CONFIRMED"),
 (7,"UNITED STATES · JOBS","jobs","Payrolls fall 6,000 in November","Friday release vs +90,000 expected; jobless 4.1%→4.0%, October revised +144,000.","Reuters · BLS","OFFICIAL"),
 (8,"INDIA · RATES","rates","RBI hikes repo rate to 6.00%","Friday +50bp from 5.50%, MPC 5–1; October inflation 6.09%, above 6% cap.","RBI · Reuters","OFFICIAL"),
 (9,"MARKETS · CRYPTO","btc","Bitcoin tests $50,000 Friday","~$51,100 Friday snapshot, lowest since Aug 2024; US spot BTC ETFs lost $715.6m Thu.","CoinDesk · Reuters","FRI SNAPSHOT"),
 (10,"TECH · OPENAI","chip","OpenAI revenue flat near $50bn","WSJ: annualised to Nov ~$50bn, flat ~2 months, ~20% under Q4 target; Nvidia ~-4%.","WSJ · Investopedia","REPORTED"),
 (11,"SOUTH KOREA · COURTS","court","Yoon sentence cut 30 → 23 years","Seoul appeals court Friday, drone case; Kim Yong-hyun 23 years, Yeo In-hyung 10.","Reuters · Yonhap","CONFIRMED"),
 (12,"NORTH KOREA · SUBMARINE","sub","Nuclear sub exterior nearing done","S. Korean intel Friday: first nuclear sub, said 8,700t, final stage; reactor unclear.","Reuters · Yonhap","REPORTED"),
 (13,"SAUDI ARABIA · HOUTHI","missile","Houthi missile intercepted Friday","Cruise missile toward Riyadh stopped, 2nd night; debris injuring 4 was Thursday.","Al Jazeera · Gulf News/SPA","REPORTED"),
]
ALSO=[
 "OECD lifts 2026 world growth to 3.2% — OECD·Reuters",
 "EU duties tyres 23.89–24.01%, paper 28.8–70.5% — Reuters",
 "Mercosur meets Montevideo; Milei–Lula tension — Reuters",
 "Abby Choi ex-husband + 2 jailed for life, HK — AP·BBC",
 "Ethiopia: amended constitution effective 8 Dec — Fana",
 "Paris: ~40 states, Russia 'shadow fleet' — Reuters",
 "Estonia: could close Baltic to Russia — DW",
 "Kyiv mourning; power 700MW of 1,600MW — Reuters",
 "Trump: Putin not expected at G20 Florida — AP",
 "Bolton sentencing Fri; 5 yrs sought — Reuters·AP",
 "Japan weighs ¥70tn ($439bn) defence — Reuters",
 "France backs Tesla EU approval — Reuters",
 "6 EU banks plan ≥€500m defence funds — Reuters",
 "Kioxia US listing; ¥2.2tn buyback — Reuters",
 "Sensex +0.52% to 83,796.94 — BusinessLine",
 "Verstappen fastest FP1 1:26.381 — BBC·F1i",
]
PINS=[(1,272,72),(2,198,40),(3,216,20),(4,182,27),(5,178,46),(6,164,19),(7,56,28),(8,222,50),(9,118,64),(10,34,36),(11,260,37),(12,268,27),(13,192,54)]
def world_map(d,x,y,w,h):
    d.rounded_rectangle([x,y,x+w,y+h],9,fill=(214,232,226))
    d.text((x+10,y+6),"WORLD MAP · PINS 1–13",font=F(12),fill=TEAL)
    oy=y+24; sx=w/300.0; sy=(h-30)/92.0
    land=[[(14,26),(44,12),(86,14),(104,28),(92,44),(70,46),(58,56),(44,50),(30,58),(18,44)],
          [(52,62),(78,58),(88,72),(72,90),(58,88),(48,74)],
          [(132,22),(158,14),(176,22),(170,36),(150,38),(136,34)],
          [(138,42),(172,40),(186,56),(172,86),(156,88),(142,64)],
          [(178,18),(238,10),(286,20),(282,42),(258,48),(246,64),(228,58),(214,44),(192,40),(180,30)],
          [(242,72),(278,68),(290,82),(262,90),(244,84)]]
    for poly in land:
        d.polygon([(x+px*sx,oy+py*sy) for px,py in poly],fill=(74,138,110),outline=TEAL)
    for n,px,py in PINS:
        cx,cy=x+px*sx,oy+py*sy
        d.ellipse([cx-8,cy-8,cx+8,cy+8],fill=RED,outline=(255,255,255),width=2)
        t=str(n); d.text((cx-d.textlength(t,font=F(9.5))/2,cy-6),t,font=F(9.5),fill=(255,255,255))
def main():
    im=Image.new("RGB",(W,H),SAND); d=ImageDraw.Draw(im)
    d.rectangle([0,0,W,34],fill=GOLD)
    d.text((12,9),"TICKER · FRI SNAPSHOT",font=F(12.5),fill=PURPLE)
    d.text((196,9),"BTC ~$51,100  ·  BRENT ~$93  ·  GOLD ~$3,735/OZ  ·  SENSEX +0.52%  ·  STOXX -0.25%  ·  NVIDIA ~-4% EARLY",font=F(12.5),fill=TEAL)
    d.rectangle([0,34,318,934],fill=BRICK)
    for yy in range(52,934,44): d.line([0,yy,318,yy],fill=BRICKD,width=2)
    d.text((12,42),"TOP 3 · FRIDAY",font=F(16),fill=PURPLE)
    d.text((196,44),"checked dates",font=F(11.5,False),fill=(70,40,30))
    y=66
    for n,tag,kind,head,deck,src,status,sc in HEROES:
        d.rounded_rectangle([10,y,308,y+202],10,fill=PAPER)
        scene(d,16,y+6,286,76,kind)
        d.ellipse([20,y+10,48,y+38],fill=RED,outline=(255,255,255),width=2)
        d.text((29,y+15),str(n),font=F(15),fill=(255,255,255))
        xx=pill(d,16,y+88,tag,TEAL,s=10.5); pill(d,xx+6,y+88,status,sc,s=10.5)
        yy=block(d,16,y+112,head,F(17.5),286,lh=20,maxl=2)
        yy=block(d,16,yy+2,deck,F(12.3,False),286,fill=(52,44,38),lh=15,maxl=3)
        d.text((16,y+184),src,font=F(10.5),fill=MUT)
        y+=210
    world_map(d,10,696,298,128)
    d.rounded_rectangle([10,832,308,926],9,fill=(255,243,214),outline=RED,width=2)
    d.text((18,838),"DATE CHECK — THU 3 DEC, NOT FRIDAY",font=F(12.5),fill=RED)
    block(d,18,858,"Excluded: González back in Venezuela · Carney Canada emissions · Kyiv mall attack · Nepal 3,915 declared dead · WMO El Niño warning · Kim Jong Un home from China. All Thursday 3 Dec.",F(11,False),282,lh=14,maxl=4)
    gx,gy=326,42; cw,ch=341,139
    for i,(n,tag,kind,head,deck,src,status) in enumerate(CARDS):
        x=gx+(i%2)*(cw+8); yy=gy+(i//2)*(ch+7)
        card_fill=PAPER if (i//2+i%2)%2==0 else (184,219,221)
        d.rounded_rectangle([x,yy,x+cw,yy+ch],9,fill=card_fill,outline=(216,198,164),width=1)
        scene(d,x+6,yy+5,cw-12,44,kind)
        d.ellipse([x+10,yy+8,x+34,yy+32],fill=TEAL,outline=(255,255,255),width=2)
        t=str(n); d.text((x+22-d.textlength(t,font=F(12))/2,yy+12),t,font=F(12),fill=(255,255,255))
        xx=pill(d,x+8,yy+53,tag,TEAL,s=9.8); pill(d,xx+5,yy+53,status,RED if "CLAIM" in status else (96,84,70),s=9.8)
        y2=block(d,x+8,yy+74,head,F(15.2),cw-16,lh=17,maxl=1)
        y2=block(d,x+8,y2+1,deck,F(11.4,False),cw-16,fill=(52,44,38),lh=13.5,maxl=3)
        d.text((x+8,yy+ch-15),src,font=F(9.8),fill=MUT)
    ay=773
    d.rounded_rectangle([326,ay,1016,926],9,fill=(22,62,72))
    d.text((338,ay+7),"ALSO FRIDAY · 16 MORE  (14–29)",font=F(13.5),fill=GOLD)
    d.text((760,ay+8),"each with source",font=F(11,False),fill=(205,235,235))
    for i,t in enumerate(ALSO):
        col=i//8; row=i%8; x=338+col*344; yy=ay+30+row*15.5
        d.text((x,yy),str(14+i),font=F(11),fill=GOLD)
        d.text((x+24,yy),t,font=F(10.9,False),fill=(255,252,242))
    d.rectangle([0,934,W,H],fill=PURPLE)
    d.rectangle([0,934,W,940],fill=GOLD)
    d.text((16,946),"WORLD NEWS IN ONE IMAGE · 29 STORIES · 13 SCENES",font=F(13),fill=GOLD)
    d.text((14,964),"FRIDAY 4 DECEMBER 2026",font=ImageFont.truetype(FS,42),fill=(255,255,255))
    d.text((742,952),"ONE DAY,",font=F(19),fill=(255,255,255))
    d.text((742,976),"DATE-CHECKED",font=F(19),fill=GOLD)
    d.text((742,1000),"sources on every story",font=F(11,False),fill=(230,218,248))
    out=os.environ.get("GEN_OUT","entry.png"); im.save(out,optimize=True)
    print(out,im.size,os.path.getsize(out))
if __name__=="__main__": main()
