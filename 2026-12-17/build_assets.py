#!/usr/bin/env python3
"""Create 2026-12-17 Romans 4:20-22 assets with Korean typography."""
from pathlib import Path
from shutil import copyfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / 'assets'
ASSETS.mkdir(parents=True, exist_ok=True)
# Preserve morning Psalm 23:4 devotional imagery, if not already archived.
for previous, preserved in (
    ('thumbnail-kakao-20261217.jpg','thumbnail-kakao-20261217-psalm23.jpg'),
    ('background.jpg','background-psalm23.jpg'),
):
    old_image=ASSETS / previous
    archive=ASSETS / preserved
    if not archive.exists():
        if not old_image.exists():
            raise FileNotFoundError(str(old_image))
        copyfile(old_image,archive)
SOURCE = ROOT.parent / '2026-12-16' / 'bg.jpg'
if not SOURCE.exists(): raise FileNotFoundError(str(SOURCE))
photo = Image.open(SOURCE).convert('RGB')
def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    nw, nh = round(im.width * s), round(im.height * s)
    a = im.resize((nw, nh), Image.Resampling.LANCZOS)
    return a.crop(((nw-w)//2, (nh-h)//2, (nw+w)//2, (nh+h)//2))
bg = cover(photo, 1920, 1080)
bg = ImageEnhance.Color(bg).enhance(1.09)
bg = ImageEnhance.Contrast(bg).enhance(1.10)
warm = Image.new('RGBA', bg.size, (255,187,86,0))
glow=ImageDraw.Draw(warm)
for i in range(28,0,-1):
    r=48+i*22
    opacity=max(0,round(5.5*(1-i/29)))
    glow.ellipse((1360-r,230-r,1360+r,230+r),fill=(255,215,135,opacity))
bg = Image.alpha_composite(bg.convert('RGBA'),warm).convert('RGB')
for dest,q in [(ROOT/'bg.jpg',89),(ASSETS/'background.jpg',86),(ASSETS/'background-v1.jpg',83)]:
    bg.save(dest,'JPEG',quality=q,optimize=True,subsampling=0)
SERIF='/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
SANS='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
def font(size,serif=True):
    return ImageFont.truetype(SERIF if serif else SANS,size)
def fit(d,line,size,width):
    while size>28 and d.textbbox((0,0),line,font=font(size))[2]>width: size-=1
    return font(size)
lines=[
    ('하나님의 약속을 믿고 의심하지 않았습니다.',True),
    ('믿음이 굳세어져서 하나님께 영광을 돌렸습니다.',False),
    ('약속하신 바를 능히 이루실 것이라고',False),
    ('그를 의롭다고 여겨 주셨습니다.',True),
]
for variant in (1,2):
    im=cover(bg,1200,630).filter(ImageFilter.GaussianBlur(3.8 if variant==1 else 5.8))
    im=ImageEnhance.Brightness(im).enhance(.67 if variant==1 else .61).convert('RGBA')
    im=Image.alpha_composite(im,Image.new('RGBA',(1200,630),(2,11,27,142 if variant==1 else 165)))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((43,47,1157,583),radius=27,outline=(255,229,169,215),width=3)
    d.line((350,48,850,48),fill=(8,18,36,210),width=8)
    d.line((461,582,739,582),fill=(8,18,36,215),width=8)
    d.rounded_rectangle((340,21,860,80),radius=29,fill=(247,213,145,255),outline=(255,240,184,255),width=2)
    d.text((600,50),"TODAY'S BIBLE VERSE  ·  2026.12.17",font=font(22,False),fill=(22,34,49),anchor='mm')
    for (line,emphasized),y in zip(lines,[171,265,363,460]):
        ft=fit(d,line,54 if emphasized else 47,1035)
        d.text((603,y+4),line,font=ft,anchor='mm',fill=(0,0,0,237),stroke_width=4,stroke_fill=(0,0,0,224))
        d.text((600,y),line,font=ft,anchor='mm',fill=(255,232,163) if emphasized else (255,255,255))
    ref='— 로마서 4:20–22 —'
    ref_font=font(26,False)
    ref_width=d.textbbox((0,0),ref,font=ref_font)[2]
    d.rounded_rectangle((600-ref_width//2-23,547,600+ref_width//2+23,606),radius=19,fill=(7,20,40,245))
    d.text((600,577),ref,font=ref_font,fill=(255,232,163),anchor='mm')
    out=im.convert('RGB')
    out.save(ASSETS / ('thumbnail-v%d.jpg'%variant),'JPEG',quality=91,optimize=True,subsampling=0)
    out.save(ASSETS / ('thumbnail-v%d.png'%variant),'PNG',optimize=True)
(ASSETS/'thumbnail-kakao-20261217.jpg').write_bytes((ASSETS/'thumbnail-v2.jpg').read_bytes())
(ASSETS/'thumbnail-kakao-20261217-romans4.jpg').write_bytes((ASSETS/'thumbnail-v2.jpg').read_bytes())
for p in [ROOT/'bg.jpg', *sorted(ASSETS.iterdir())]:
    assert p.is_file() and p.stat().st_size>10000,p
    print('OK',p.name,p.stat().st_size)
