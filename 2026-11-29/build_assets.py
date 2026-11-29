from pathlib import Path
from PIL import Image, ImageEnhance, ImageDraw, ImageFont, ImageFilter
import html, zipfile

DATE='2026-11-29'; DOTTED='2026.11.29'; REF='마가복음서 9:23–24'; VID='pWXee2_Pf4s'
TITLE='믿음 없는 나를 도와주십시오'
DESC='믿는 사람에게는 모든 일이 가능하다. 내가 믿습니다. 믿음 없는 나를 도와주십시오. — 마가복음서 9:23–24'
SRC=Path(__file__).resolve().parent/'assets'/'background-source.jpg'
ROOT=Path(__file__).resolve().parent
AS=ROOT/'assets'; AS.mkdir(parents=True,exist_ok=True)
photo=Image.open(SRC).convert('RGB')

def cover(im,w,h):
 s=max(w/im.width,h/im.height);nw=round(im.width*s);nh=round(im.height*s)
 t=im.resize((nw,nh),Image.Resampling.LANCZOS)
 return t.crop(((nw-w)//2,(nh-h)//2,(nw+w)//2,(nh+h)//2))

bg=cover(photo,1920,1080)
for out,q in [(ROOT/'bg.jpg',90),(AS/'background.jpg',88),(AS/'background-v1.jpg',84)]:
 bg.save(out,'JPEG',quality=q,optimize=True,subsampling=0)
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
assert Path(SANS).exists() and Path(SERIF).exists()

def font(px,serif=True):return ImageFont.truetype(SERIF if serif else SANS,px)

def fit(draw,s,px,maxw,serif=True):
 f=font(px,serif)
 while draw.textbbox((0,0),s,font=f)[2]>maxw and px>20:
  px-=1;f=font(px,serif)
 return f

lines=[
 ('‘할 수 있으면’이 무슨 말이냐?',False),
 ('믿는 사람에게는',True),
 ('모든 일이 가능하다.',True),
 ('내가 믿습니다. 믿음 없는 나를 도와주십시오.',False),
]
for v in (1,2):
 im=cover(bg,1200,630).filter(ImageFilter.GaussianBlur(3 if v==1 else 5))
 im=ImageEnhance.Brightness(im).enhance(.77 if v==1 else .7).convert('RGBA')
 im=Image.alpha_composite(im,Image.new('RGBA',(1200,630),(4,12,30,156 if v==1 else 174)))
 d=ImageDraw.Draw(im)
 d.rounded_rectangle((42,50,1158,582),radius=27,outline=(255,225,157,230),width=3)
 # Elegantly separated upper/lower border lines
 d.line((326,50,874,50),fill=(7,18,34,255),width=9)
 d.line((465,582,735,582),fill=(6,16,33,255),width=8)
 d.rounded_rectangle((330,21,870,80),radius=29,fill=(242,201,124,255),outline=(255,238,184,255),width=2)
 d.text((600,51),"TODAY'S BIBLE VERSE  ·  2026.11.29",font=font(22,False),fill=(22,34,51),anchor='mm')
 for idx, (phrase,em) in enumerate(lines):
  y=(168,265,362,461)[idx]
  maxsize=(42,58,62,37)[idx] if v==2 else (40,54,57,36)[idx]
  ft=fit(d,phrase,maxsize,1040)
  d.text((604,y+5),phrase,font=ft,anchor='mm',fill=(0,0,0,230),stroke_width=5,stroke_fill=(0,0,0,225))
  d.text((600,y),phrase,font=ft,anchor='mm',fill=(255,232,163) if em else (255,255,255))
 d.rounded_rectangle((410,555,790,601),radius=22,fill=(4,17,36,240))
 d.text((600,579),'— 마가복음서 9:23–24 —',font=font(25,False),fill=(255,232,163),anchor='mm')
 out=im.convert('RGB')
 out.save(AS/f'thumbnail-v{v}.jpg','JPEG',quality=91,optimize=True,subsampling=0)
 out.save(AS/f'thumbnail-v{v}.png','PNG',optimize=True)
(AS/'thumbnail-kakao-20261129.jpg').write_bytes((AS/'thumbnail-v2.jpg').read_bytes())
