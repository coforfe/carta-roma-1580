"""Figura del README: los dos nombres de la parte en claro, «Juo Gomez de Silua» (h. 38r) y «Ruy gomez» (h. 38v).
Uso: python3 -I analisis/figura_embajador.py .   Fotos: Biblioteca Nacional de España, MSS/18181, CC BY 4.0."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(sys.argv[1])


def trozo(n, x0, x1, y0, y1):
    im = Image.open(R / f"datos/derivados/{n}.png").convert("RGB")
    c = im.crop((int(im.width * x0), int(im.height * y0), int(im.width * x1), int(im.height * y1)))
    return c.resize((1400, round(c.height * 1400 / c.width)), Image.LANCZOS)


a, b = trozo("img042", .555, .945, .762, .862), trozo("img043", .135, .505, .457, .499)
F = lambda s: ImageFont.truetype("/System/Library/Fonts/Supplemental/Georgia.ttf", s)
o = Image.new("RGB", (1400, a.height + b.height + 108), "white")
g = ImageDraw.Draw(o)
g.text((14, 8), "h. 38r · f. 38r: «Juo Gomez de Silua que es el que aqui residia por Embaxor»", font=F(30), fill="#7a1f1f")
o.paste(a, (0, 52))
g.text((14, a.height + 62), "h. 38v · f. 38v: «es de los mas cercanos deudos que Ruy gomez dexo en Portu-»", font=F(30), fill="#7a1f1f")
o.paste(b, (0, a.height + 108))
o.save(R / "docs/img/carta_1580_embajador.jpg", quality=88)
print(o.size)
