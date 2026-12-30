"""Figura: el primer renglón de la cifra (h. 36v) y, debajo, el del descifrado de la época (h. 37r). Uso: python3 -I analisis/figura_aca.py ."""
import sys
from pathlib import Path
from PIL import Image

R = Path(sys.argv[1]).resolve()
im = Image.open(R / "datos/derivados/img041.png").convert("RGB")
W, H = im.size
caja = lambda x0, x1, y0, y1: im.crop((int(W * x0), int(H * y0), int(W * x1), int(H * y1)))
a, b = caja(.122, .422, .140, .172), caja(.572, .922, .112, .178)
an = 1400
a, b = (x.resize((an, round(x.height * an / x.width)), Image.LANCZOS) for x in (a, b))
o = Image.new("RGB", (an, a.height + b.height + 14), "white")
o.paste(a, (0, 0))
o.paste(b, (0, a.height + 14))
o.save(R / "docs/img/carta_1580_aca_no_ay_sombra.jpg", quality=88)
print(o.size)
