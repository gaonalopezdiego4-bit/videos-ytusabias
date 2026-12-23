"""Genera panel.html con todo dentro (sin servidor). Incluye métricas privadas: no se sube al repositorio."""
import json, os
from . import registro as R, fases as F, aprender as A
def datos():
    E = R.leer(); G = {}
    for e in E:
        if not e['guion']: continue
        g = G.setdefault(e['guion'], dict(id=e['guion'], versiones={}))
        v = g['versiones'].setdefault(e['version'], dict(v=e['version'], informes=[], espectadores=[], fases=[], votos=[], calibraciones=[]))
        d = e['datos']; t = e['tipo']
        if t == 'guion': v.update(titulo=d['titulo'], idea=d['idea'], texto=d['texto'], numero=d['numero'], fecha=e['fecha'][:10], escritor=d['escritor'], prueba=d.get('prueba', ''))
        elif t == 'evaluacion': v['informes'].append(dict(ev=F.RUB[d['evaluador']]['nombre'], modelo=d['modelo'], promedio=d['promedio'], **d['informe']))
        elif t == 'espectador': v['espectadores'].append(d)
        elif t == 'fase': v['fases'].append(d)
        elif t == 'calibracion': v['calibraciones'].append({F.RUB[k]['nombre']: round(sum(c['nota'] for c in i['criterios']) / len(i['criterios']), 1) for k, i in d['informes'].items()})
        elif t == 'vigente': pass
        elif t == 'voto': v['votos'].append(d)
        else: v[t] = d
    return dict(guiones=[dict(id=g['id'], versiones=list(g['versiones'].values()), vigente=F.vigente(g['id'])) for g in G.values()], resultados=A.resultados(), analisis=A.analizar('tiempo_medio', F.U['muestra_minima']), comparacion=A.comparar(), integro=not R.verificar(E), entradas=len(E), umbrales=F.U, criterios={k: c[0] for r in F.RUB.values() for k, c in r['criterios'].items()}, fuentes=F.fuentes(), generado=E[-1]['fecha'][:16].replace('T', ' ') if E else '')
def generar():
    q = os.path.join(F.AQUI, 'panel.html')
    with open(os.path.join(F.AQUI, 'panel.plantilla.html'), encoding='utf8') as f: t = f.read()
    with open(q, 'w', encoding='utf8') as f: f.write(t.replace('/*DATOS*/null', json.dumps(datos(), ensure_ascii=False).replace('<', '\\u003c')))
    return q
