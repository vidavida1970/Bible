#!/usr/bin/env python3
"""Render a peaceful background and Kakao image previews for John 3:16–17.
Existing repository background is intentionally reused; no third party downloader is required.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageEnhance,ImageFilter
ROOT=Path(__file__).resolve().parent
ASSETS=ROOT/'assets'
ASSETS.mkdir(exist_ok=True)
SOURCE=ROOT.parent/'2026-11-29'/'bg.jpg'
assert SOURCE.is_file(),SOURCE
photo=Image.open(SOURCE).convert('RGB')
def cover(im,w,h):
  s=max(w/im.width,h/im.height)
  nw,nh=round(im.width*s),round(im.height*s)
  a=im.resize((nw,nh),Image.Resampling.LANCZOS)
  return a.crop(((nw-w)//2,(nh-h)//2,(nw+w)//2,(nh+h)//2))
bg=cover(photo,1920,1080)
for path,q in [(ROOT/'bg.jpg',90),(ASSETS/'background.jpg',85),(ASSETS/'background-v1.jpg',83)]:
  bg.save(path,'JPEG',quality=q,subsampling=0,optimize=True)
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def f(size,serif=True):
  return ImageFont.truetype(SERIF if serif else SANS,size)
lines=[
 ('하나님께서 세상을 이처럼 사랑하셔서',True),
 ('외아들을 주셨으니,',False),
 ('이는 그를 믿는 사람마다 멸망하지 않고',False),
 ('영생을 얻게 하려는 것이다.',True),
]
for variant in (1,2):
  im=cover(bg,1200,630).filter(ImageFilter.GaussianBlur(4 if variant==1 else 6))
  im=ImageEnhance.Brightness(im).enhance(.65 if variant==1 else .57).convert('RGBA')
  im=Image.alpha_composite(im,Image.new('RGBA',(1200,630),(3,12,30,147 if variant==1 else 161)))
  d=ImageDraw.Draw(im)
  d.rounded_rectangle((43,45,1157,584),radius=26,outline=(250,220,150,235),width=3)
  d.rounded_rectangle((325,18,875,78),radius=30,fill=(250,216,153,255),outline=(255,242,201,255),width=2)
  d.text((600,48),"TODAY'S BIBLE VERSE  ·  2026.11.30",font=f(22,False),fill=(22,31,52),anchor='mm')
  for (txt,em),y in zip(lines,[170,270,365,472]):
    size=50 if em else 46
    while size>30 and d.textbbox((0,0),txt,font=f(size))[2]>1020:size-=1
    ft=f(size)
    d.text((603,y+5),txt,font=ft,anchor='mm',fill=(0,0,0,233),stroke_width=4,stroke_fill=(0,0,0,225))
    d.text((600,y),txt,font=ft,anchor='mm',fill=(255,232,163) if em else (255,255,255))
  d.rounded_rectangle((432,552,768,610),radius=20,fill=(5,19,40,246))
  d.text((600,580),'— 요한복음서 3:16–17 —',font=f(26,False),fill=(255,232,163),anchor='mm')
  out=im.convert('RGB')
  out.save(ASSETS/('thumbnail-v%d.jpg'%variant),'JPEG',quality=92,subsampling=0,optimize=True)
  out.save(ASSETS/('thumbnail-v%d.png'%variant),'PNG',optimize=True)
(ASSETS/'thumbnail-kakao-20261130.jpg').write_bytes((ASSETS/'thumbnail-v2.jpg').read_bytes())
for name in ['bg.jpg','assets/background.jpg','assets/background-v1.jpg','assets/thumbnail-v1.jpg','assets/thumbnail-v1.png','assets/thumbnail-v2.jpg','assets/thumbnail-v2.png','assets/thumbnail-kakao-20261130.jpg']:
  p=ROOT/name
  assert p.exists() and p.stat().st_size>10000,p
  print('OK',name,p.stat().st_size)
