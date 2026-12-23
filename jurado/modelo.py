"""Llamadas a los modelos por Claude Code en modo aislado: carpeta vacía, sin CLAUDE.md, sin herramientas y sin historial."""
import json, subprocess, tempfile, re
from concurrent.futures import ThreadPoolExecutor

class FallaModelo(Exception): pass

def _correr(args, seg):
    with tempfile.TemporaryDirectory() as d:
        return subprocess.run(args, cwd=d, capture_output=True, text=True, timeout=seg, stdin=subprocess.DEVNULL)

def pedir(modelo, sistema, mensaje, esquema, seg=170):
    a = ['claude', '-p', mensaje, '--model', modelo, '--safe-mode', '--tools', '', '--no-session-persistence', '--system-prompt', sistema, '--json-schema', json.dumps(esquema), '--output-format', 'json']
    err = ''
    for _ in range(2):
        try:
            r = _correr(a, seg); d = json.loads(r.stdout)
            if d.get('structured_output') and not d.get('is_error'):
                return d['structured_output'], dict(modelo=', '.join(d.get('modelUsage', {})) or modelo, costo_usd=d.get('total_cost_usd'))
            err = str(d.get('result'))[:300]
        except subprocess.TimeoutExpired: err = f'sin respuesta en {seg} s'
        except ValueError: err = (r.stderr or r.stdout)[:300]
    raise FallaModelo(f'{modelo}: {err}')

def investigar(modelo, sistema, mensaje, esquema, seg=400):
    """Con búsqueda web. Devuelve también las URL que de verdad salieron en los resultados."""
    a = ['claude', '-p', mensaje, '--model', modelo, '--safe-mode', '--tools', 'WebSearch', '--allowedTools', 'WebSearch', '--no-session-persistence', '--system-prompt', sistema, '--json-schema', json.dumps(esquema), '--output-format', 'stream-json', '--verbose']
    r = _correr(a, seg); urls, sal, meta = set(), None, {}
    for l in r.stdout.splitlines():
        try: d = json.loads(l)
        except ValueError: continue
        if d.get('type') == 'user':
            urls |= set(re.findall(r'https?://[^\s"\\<>)\]]+', json.dumps(d.get('message'), ensure_ascii=False)))
        if d.get('type') == 'result': sal = d.get('structured_output'); meta = dict(modelo=', '.join(d.get('modelUsage', {})), costo_usd=d.get('total_cost_usd'))
    if not sal: raise FallaModelo('la investigación no devolvió nada: ' + (r.stderr or r.stdout[-300:]))
    return sal, urls, meta

def en_paralelo(tareas, n=5):
    with ThreadPoolExecutor(n) as x: return list(x.map(lambda f: f(), tareas))
