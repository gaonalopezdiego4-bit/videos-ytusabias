"""Registro encadenado: solo se agrega. Cada entrada lleva el hash de la anterior; cambiar o borrar una rompe la cadena."""
import json, hashlib, os, datetime, threading, fcntl
AQUI = os.path.dirname(os.path.abspath(__file__))
RUTA = os.environ.get('JURADO_REGISTRO', os.path.join(AQUI, 'registro.jsonl'))
_l = threading.Lock()

def _hash(e):
    return hashlib.sha256(json.dumps({k: v for k, v in e.items() if k != 'hash'}, ensure_ascii=False, sort_keys=True).encode()).hexdigest()

def leer():
    if not os.path.exists(RUTA): return []
    return [json.loads(x) for x in open(RUTA, encoding='utf8') if x.strip()]

def verificar(entradas=None):
    """Devuelve la lista de fallas de la cadena (vacía = íntegra)."""
    prev, mal = '0' * 64, []
    for i, e in enumerate(leer() if entradas is None else entradas):
        if e['n'] != i: mal.append(f"entrada {i}: falta o sobra una entrada")
        if e['prev'] != prev: mal.append(f"entrada {i}: no enlaza con la anterior")
        if _hash(e) != e['hash']: mal.append(f"entrada {i}: el contenido fue modificado")
        prev = e['hash']
    return mal

def anotar(tipo, guion=None, version=None, **datos):
    with _l, open(RUTA + '.lock', 'w') as c:
        fcntl.flock(c, fcntl.LOCK_EX)  # varios procesos a la vez
        E = leer()
        mal = verificar(E)
        if mal: raise SystemExit('Registro alterado, no se escribe nada: ' + mal[0])
        e = dict(n=len(E), fecha=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'), tipo=tipo, guion=guion, version=version, datos=datos, prev=E[-1]['hash'] if E else '0' * 64)
        e['hash'] = _hash(e)
        with open(RUTA, 'a', encoding='utf8') as f: f.write(json.dumps(e, ensure_ascii=False) + '\n')
        return e

def buscar(tipo=None, guion=None, version=None):
    return [e for e in leer() if (tipo is None or e['tipo'] == tipo) and (guion is None or e['guion'] == guion) and (version is None or e['version'] == version)]
