"""Optional local publishing helper. Usage: python configurar_url.py https://usuario.github.io/repositorio/"""
from pathlib import Path
from urllib.parse import urlsplit
import sys,re
p=Path(__file__).resolve().parent
if len(sys.argv)!=2: raise SystemExit(__doc__)
u=sys.argv[1].rstrip('/')+'/'
a=urlsplit(u)
if a.scheme!='https' or not a.netloc or a.query or a.fragment or a.hostname=='example.com': raise SystemExit('Introduce la URL HTTPS pública definitiva, sin query ni fragmento.')
index=(p/'index.html').read_text(encoding='utf-8');old=re.search(r'<link[^>]*href="([^"]+)"[^>]*rel="canonical"',index)
if not old: old=re.search(r'<link[^>]*rel="canonical"[^>]*href="([^"]+)"',index)
base=old.group(1)
for name in ('index.html','sitemap.xml','robots.txt'):
    f=p/name;f.write_text(f.read_text(encoding='utf-8').replace(base,u),encoding='utf-8')
print('URL configurada:',u)
