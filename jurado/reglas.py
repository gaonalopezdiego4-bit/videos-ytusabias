"""Reglas puras, sin modelos: validan evidencia y calculan el techo. Ningún modelo puede ablandarlas."""
import re, unicodedata
from statistics import mean, median
ORDEN = ['APROBADO', 'CONDICIONADO', 'REVISION', 'RECHAZO', 'VETO']
CRITICAS = ['narrativa', 'originalidad', 'comprension', 'retencion']

def severo(*v): return max(v, key=ORDEN.index)

def _n(t):
    t = unicodedata.normalize('NFD', t.lower())
    return ' '.join(re.findall(r'\w+', ''.join(c for c in t if unicodedata.category(c) != 'Mn')))

def cita_valida(cita, texto):
    c = _n(cita or '')
    return bool(c) and f' {c} ' in f' {_n(texto)} '

def depurar(inf, texto, fuentes=()):
    """Marca citas falsas y baja a hipótesis los 'datos' sin fuente. No toca las notas."""
    for p in inf.get('problemas', []) + inf.get('criterios', []): p['cita_ok'] = cita_valida(p.get('cita'), texto)
    for a in inf.get('afirmaciones', []):
        if a['tipo'] == 'dato' and not (set(re.findall(r'F\d+', a.get('fuente') or '')) & set(fuentes)): a['tipo'] = 'hipotesis'; a['corregido'] = 'dato sin fuente'
    return inf

def promedio(inf): return round(mean(c['nota'] for c in inf['criterios']), 2)

def dimensiones(informes, rubricas):
    d = {k: [] for k in CRITICAS}
    for e, inf in informes.items():
        for c in inf['criterios']:
            dim = rubricas[e]['criterios'][c['id']][1]
            if dim: d[dim].append(c['nota'])
    return {k: round(median(v), 2) for k, v in d.items() if v}

def techo(informes, rubricas, U, espectadores=(), medidas_ok=True):
    """El veredicto más favorable posible, con sus motivos."""
    v, m = 'APROBADO', []
    def baja(a, por):
        nonlocal v
        v = severo(v, a); m.append(f'{a}: {por}')
    if not medidas_ok: baja('REVISION', 'no cumple las medidas del guion')
    if informes:
        p = mean(promedio(i) for i in informes.values())
        if p < U['promedio_rechazo']: baja('RECHAZO', f'promedio del jurado {p:.1f}')
        elif p < U['promedio_revision']: baja('REVISION', f'promedio del jurado {p:.1f}')
        elif p < U['promedio_aprobado']: baja('CONDICIONADO', f'promedio del jurado {p:.1f}')
        for k, x in dimensiones(informes, rubricas).items():
            if x < U['dimension_rechazo']: baja('RECHAZO', f'{k} en {x}, y no se compensa')
            elif x < U['dimension_revision']: baja('REVISION', f'{k} en {x}, y no se compensa')
        for k in CRITICAS:
            q = [e for e, i in informes.items() if any(x['gravedad'] == 'critica' and x['dimension'] == k and x.get('cita_ok') for x in i.get('problemas', []))]
            if len(q) >= U['criticos_rechazo']: baja('RECHAZO', f'{len(q)} evaluadores prueban una falla crítica de {k}')
            elif q: baja('REVISION', f'{q[0]} prueba una falla crítica de {k}')
        s = [e for e, i in informes.items() if i.get('solicita_revision')]
        if len(s) >= U['solicitudes_revision']: baja('REVISION', f'{len(s)} evaluadores piden revisión')
        elif s: baja('CONDICIONADO', 'pide revisión: ' + ', '.join(s))
    if espectadores:
        a = sum(not e['continua'] for e in espectadores)
        if a >= U['abandonos_rechazo']: baja('RECHAZO', f'{a} de {len(espectadores)} espectadores simulados se van')
        elif a >= U['abandonos_revision']: baja('REVISION', f'{a} de {len(espectadores)} espectadores simulados se van')
    return v, m

def desacuerdos(informes, U):
    p = {k: promedio(i) for k, i in informes.items()}
    return [dict(a=a, b=b, notas=[p[a], p[b]]) for a in p for b in p if p[a] - p[b] >= U['desacuerdo']]

def decision(tope, juez, veto):
    """Resultado final. Veto confirmado = VETO; veto devuelto = REVISION como mínimo; el juez nunca ablanda el techo."""
    if veto == 'confirmado': return 'VETO'
    j = juez if juez != 'VETO' else 'RECHAZO'
    return severo(tope, j, 'REVISION') if veto == 'devuelto' else severo(tope, j)
