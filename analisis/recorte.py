"""Recorta y amplía una franja de una imagen de datos/derivados. Uso:
python3 -I analisis/recorte.py . img041 x0 x1 y0 y1 salida.png [escala]   (x, y en fracciones de la imagen)."""
import sys
from pathlib import Path
from PIL import Image
R=Path(sys.argv[1]).resolve(); im=Image.open(R/'datos/derivados'/(sys.argv[2]+'.png')); W,H=im.size
x0,x1,y0,y1=map(float,sys.argv[3:7]); k=float(sys.argv[8]) if len(sys.argv)>8 else 2
c=im.crop((int(W*x0),int(H*y0),int(W*x1),int(H*y1))); c.resize((int(c.width*k),int(c.height*k)),Image.LANCZOS).save(sys.argv[7])
