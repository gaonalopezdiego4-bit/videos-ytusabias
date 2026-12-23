"""Resultados reales contra predicciones. Las métricas quedan en resultados.jsonl, fuera del repositorio público."""
import json, os
from statistics import median, mean
from . import registro as R, reglas as G
AQUI = os.path.dirname(os.path.abspath(__file__)); RUTA = os.environ.get('JURADO_RESULTADOS', os.path.join(AQUI, 'resultados.jsonl'))
def resultados():
    """La captura más reciente de cada video."""
    d = {}
    if os.path.exists(RUTA):
        for l in open(RUTA, encoding='utf8'):
            if l.strip(): x = json.loads(l); d[x['url']] = x
    return list(d.values())

def importar(ruta):
    """Archivo JSON: {"plataforma","canal","capturado","columnas":{campo: posición},"rows":[...]} con la respuesta de Metricool."""
    d = json.load(open(ruta, encoding='utf8')); n = 0
    with open(RUTA, 'a', encoding='utf8') as f:
        for r in d['rows']:
            x = dict(plataforma=d['plataforma'], canal=d['canal'], capturado=d['capturado'])
            for k, i in d['columnas'].items():
                v = r[i]
                x[k] = v if k in ('fecha', 'url', 'titulo') else (float(v) if v not in (None, '') else None)
            f.write(json.dumps(x, ensure_ascii=False) + '\n'); n += 1
    return n

def rangos(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0.0] * len(v); i = 0
    while i < len(o):
        j = i
        while j + 1 < len(o) and v[o[j + 1]] == v[o[i]]: j += 1
        for k in range(i, j + 1): r[o[k]] = (i + j) / 2
        i = j + 1
    return r

def spearman(a, b):
    a, b = rangos(a), rangos(b); ma, mb = mean(a), mean(b)
    va, vb = sum((x - ma) ** 2 for x in a), sum((y - mb) ** 2 for y in b)
    return None if not va or not vb else round(sum((x - ma) * (y - mb) for x, y in zip(a, b)) / (va * vb) ** .5, 2)

def comparar(metrica='tiempo_medio'):
    """Predicción de retención contra la mediana del propio canal."""
    T = {x['url']: x for x in resultados()}; o = []
    for p in R.buscar('publicacion'):
        x = T.get(p['datos']['url']); v = R.buscar('veredicto', p['guion'], p['version'])
        if not x or x.get(metrica) is None or not v: continue
        c = [y[metrica] for y in T.values() if (y['plataforma'], y['canal']) == (x['plataforma'], x['canal']) and y['url'] != x['url'] and y.get(metrica) is not None]
        if not c: continue
        m = median(c); real = 'arriba' if x[metrica] > m * 1.1 else 'abajo' if x[metrica] < m * .9 else 'igual'
        pr = (v[-1]['datos'].get('prediccion') or {}).get('frente_a_mediana')
        o.append(dict(guion=p['guion'], version=p['version'], plataforma=x['plataforma'], canal=x['canal'], valor=x[metrica], mediana=round(m, 1), real=real, prediccion=pr, acierto=pr == real if pr else None))
    return o

def analizar(metrica='tiempo_medio', minimo=8):
    """Qué criterio se mueve con el resultado, por canal. Con poca muestra no da números."""
    gr = {}
    for x in comparar(metrica):
        n = {}
        for e in R.buscar('evaluacion', x['guion'], x['version']):
            for c in e['datos']['informe']['criterios']: n[f"{e['datos']['evaluador']}.{c['id']}"] = c['nota']
        gr.setdefault(f"{x['plataforma']} · {x['canal']}", []).append((x['valor'], n))
    s = {}
    for k, v in gr.items():
        if len(v) < minimo: s[k] = dict(n=len(v), estado=f'Muestra insuficiente: {len(v)} de {minimo} videos evaluados y publicados.'); continue
        q = {c: spearman([n[c] for _, n in w], [y for y, _ in w]) for c in set().union(*(n for _, n in v)) if len(w := [z for z in v if c in z[1]]) >= minimo}
        s[k] = dict(n=len(v), estado='Correlación, no causa.', criterios=dict(sorted(((c, r) for c, r in q.items() if r is not None), key=lambda z: -abs(z[1]))))
    return s

def contra_usuario():
    """Coincidencia entre el jurado y el voto de la persona dueña del canal."""
    o = []
    for v in R.buscar('voto'):
        j = R.buscar('veredicto', v['guion'], v['version'])
        if j: o.append(dict(guion=v['guion'], voto=v['datos']['decision'], jurado=j[-1]['datos']['veredicto'], coincide=(G.ORDEN.index(j[-1]['datos']['veredicto']) <= 1) == (v['datos']['decision'] == 'si')))
    return o
