from PIL import Image, ImageDraw, ImageFont
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
for src,n,lab in [("7dc2298c-image.png","05","99 FILM STYLES"),("ccd96ccc-image.png","06","ONE TAKE")]:
    im=Image.open("/mnt/user-data/uploads/"+src).convert("RGB").resize((1280,720),Image.LANCZOS)
    d=ImageDraw.Draw(im); f=ImageFont.truetype(F,34)
    t=f"STUDIO AI · {n}"; w=d.textlength(t,font=f)
    d.rounded_rectangle((24,22,24+w+40,82),14,fill=(18,14,40)); d.text((44,52),t,font=f,fill=(255,214,10),anchor="lm")
    f=ImageFont.truetype(F,72); w=int(d.textlength(lab,font=f))
    L=Image.new("RGBA",(w+70,112),(0,0,0,0)); e=ImageDraw.Draw(L)
    e.rounded_rectangle((0,0,w+69,111),18,fill="white",outline=(18,14,40),width=6); e.text(((w+70)/2,56),lab,font=f,fill=(18,14,40),anchor="mm")
    L=L.rotate(3,expand=True,resample=Image.BICUBIC)
    im.paste(L,((1280-L.width)//2,720-L.height-14),L)
    im.save(f"studio_ai_ep{n}_cover.jpg",quality=90)
