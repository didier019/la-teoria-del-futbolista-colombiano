"""Regeneración editorial opcional. Python estándar, no requerido para servir el sitio."""
from pathlib import Path
import json
p=Path(__file__).resolve().parent
x=json.loads((p/'casos.json').read_text(encoding='utf-8'))
ids=[c['id'] for c in x['casos']]; refs=[s['id'] for s in x['fuentes']]
assert len(ids)==len(set(ids)) and len(refs)==len(set(refs))
for c in x['casos']:
    assert c['refs'] and set(c['refs'])<=set(refs), c['id']
    assert not c.get('image') or (c.get('image_verified') and c.get('license') and c.get('attribution') and c['image'].startswith('assets/') and '..' not in c['image']),c['id']
(p/'datos.js').write_text('/* Generated from casos.json; run sincronizar.py after editing. */\nconst CASOS = '+json.dumps(x['casos'],ensure_ascii=False,indent=2)+';\nconst FUENTES = '+json.dumps(x['fuentes'],ensure_ascii=False,indent=2)+';\n',encoding='utf-8')
print(f'{len(ids)} casos, {len(refs)} fuentes sincronizados. Actualiza también el índice HTML, JSON-LD y fechas editoriales si cambian.')
