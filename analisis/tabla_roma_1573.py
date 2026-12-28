"""Tabla sacada SOLO de 560r.1-560v.18 y su texto en claro (562r.1-22). Sellada antes de leer lo reservado: no cambiarla.
Regla: el número (o la letra) da la consonante, por orden alfabético; la marca da la vocal: s a, + e, - i, b o, ' u; sin marca, la consonante sola. Si ' va con otra marca: u + vocal."""
import re
VOC={'s':'a','+':'e','-':'i','b':'o','':''}
BASE={'1':'b','o':'c','4':'d','7':'f','8':'g','9':'h','10':'j','12':'l','13':'m','14':'n','17':'p','18':'qu','19':'r','20':'s','21':'t','22':'v','x':'z','y':'x','g':'y','Ø':'ch',
      'b':'br','c':'cr','d':'dr','p':'pr','t':'tr','f':'fr'}   # f = fr: por la regla de las letras, no visto en la parte de estudio
VOCALES={'3':'a','6':'e','16':'o','g':'y','L':'a','22':'u'}
PALABRAS={'^148':'sumagestad','^182':'vuestraalteza','^102':'quando','43':'mas','53':'mucho','53:':'mucha','81':'parte','lo':'carta','se':'correo','xo':'copia','Da':'aqui','pe':'como','fi':'assi',
 'fre':'governador','glu':'fin','co':'año','cu':'antes','bi':'agora','cro':'galera','he':'berveria','bru':'fuerça','dru':'particular','gi':'cosa','bri':'francia','va':'dicha'}
NULOS={'3*','8*'}
def valor(s):
    if s in NULOS: return ''
    if s in PALABRAS: return PALABRAS[s]
    if s in VOCALES: return VOCALES[s]
    m=re.fullmatch(r"(\d+|[a-zØ])([+\-sb]?)('?)",s)
    if not m or m[1] not in BASE: return '¿'+s+'?'
    c=BASE[m[1]]
    if m[1]=='18' and not m[3] and m[2] in('+','-'): return c+VOC[m[2]]
    if m[1]=='18': return 'qu'+VOC[m[2]]
    return c+('u' if m[3] else '')+VOC[m[2]]
