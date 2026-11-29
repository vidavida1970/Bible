#!/usr/bin/env python3
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import io, urllib.request
ROOT=Path(__file__).resolve().parent
ASSETS=ROOT/"assets"
ASSETS.mkdir(parents=True,exist_ok=True)
SOURCES=[
 "https://images.unsplash.com/photo-1470252649378-9c29740c9fa8?auto=format&fit=crop&w=2400&q=88",
 "https://images.unsplash.com/photo-1500534623283-312aade485b7?auto=format&fit=crop&w=2400&q=88"
]
photo=None
for url in SOURCES:
 try:
  req=urllib.request.Request(url,headers={"User-Agent":"Mozilla/5.0"})
  with urllib.request.urlopen(req,timeout=28) as resp:
   data=resp.read()
  photo=Image.open(io.BytesIO(data)).convert("RGB")
  if min(photo.size)<700:raise ValueError("Image too small")
  print("PHOTO",url,photo.size)
  break
 except Exception as e: print("PHOTO RETRY",type(e).__name__,str(e)[:140])
if photo is None:
 photo=Image.open(ROOT.parent/"bg.jpg").convert("RGB")
def cover(im,w,h):
 s=max(w/im.width,h/im.height)
 nw,nh=round(im.width*s),round(im.height*s)
 im=im.resize((nw,nh),Image.Resampling.LANCZOS)
 return im.crop(((nw-w)//2,(nh-h)//2,(nw+w)//2,(nh+h)//2))
bg=cover(photo,1920,1080)
for path,q in [(ROOT/"bg.jpg",90),(ASSETS/"background.jpg",88),(ASSETS/"background-v1.jpg",84)]:
 bg.save(path,"JPEG",quality=q,optimize=True,subsampling=0)
SERIF="/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
SANS="/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
def font(size,serif=True): return ImageFont.truetype(SERIF if serif else SANS,size)
lines=[
 ("도성 시온아, 크게 기뻐하여라.",False),
 ("네 왕이 네게로 오신다.",True),
 ("그는 공의로우신 왕,",False),
 ("구원을 베푸시는 왕이시다.",True)
]
for variant in (1,2):
 im=cover(bg,1200,630).filter(ImageFilter.GaussianBlur(3 if variant==1 else 5))
 im=ImageEnhance.Brightness(im).enhance(.62 if variant==1 else .56).convert("RGBA")
 im=Image.alpha_composite(im,Image.new("RGBA",im.size,(3,13,31,153 if variant==1 else 180)))
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((42,49,1158,582),radius=26,outline=(255,222,153,230),width=3)
 d.rounded_rectangle((330,22,870,81),radius=29,fill=(246,215,153),outline=(255,245,207),width=2)
 d.text((600,52),"TODAY'S BIBLE VERSE  ·  2026.11.29",font=font(22,False),fill=(24,34,52),anchor="mm")
 for (line,highlight),y in zip(lines,[175,273,368,463]):
  size=55 if highlight else 49
  while size>25 and d.textbbox((0,0),line,font=font(size))[2]>1020: size-=1
  d.text((604,y+5),line,font=font(size),anchor="mm",fill=(0,0,0,236),stroke_width=4,stroke_fill=(0,0,0,225))
  d.text((600,y),line,font=font(size),anchor="mm",fill=(255,232,163) if highlight else (255,255,255))
 d.rounded_rectangle((433,560,767,606),radius=22,fill=(6,18,37,255))
 d.text((600,580),"— 스가랴서 9:9–10 —",font=font(26,False),anchor="mm",fill=(255,232,163))
 result=im.convert("RGB")
 result.save(ASSETS/f"thumbnail-v{variant}.jpg","JPEG",quality=92,optimize=True,subsampling=0)
 result.save(ASSETS/f"thumbnail-v{variant}.png","PNG",optimize=True)
(ASSETS/"thumbnail-kakao-20261129-zechariah.jpg").write_bytes((ASSETS/"thumbnail-v2.jpg").read_bytes())
for path in [ROOT/"bg.jpg",*ASSETS.iterdir()]:
 assert path.stat().st_size>10000,str(path)
 print("ASSET OK",path.name,path.stat().st_size)
