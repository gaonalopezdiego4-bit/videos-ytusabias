import argparse, json, sys, sqlite3, os
from . import registro as R, fases as F, aprender as A, modelo as M
p = argparse.ArgumentParser(prog='python3 -m jurado', description='Comité independiente de evaluación de guiones'); s = p.add_subparsers(dest='c', required=True)
def c(n, h, *a):
    q = s.add_parser(n, help=h)
    for x in a: q.add_argument(x[0], **x[1])
r = ('ruta', {}); g = ('guion', {}); req = dict(required=True)
c('evaluar', 'pasa un guion por las cuatro fases', r); c('ganchos', 'cinco aperturas alternativas, comparadas a ciegas', r)
c('calibrar', 'mide un guion conocido en todas las fases, sin aprobar nada', r); c('investigar', 'busca referentes en internet', ('tema', {})); c('estado', 'último veredicto de cada guion'); c('expediente', 'todo lo registrado de un guion', g)
c('verificar', 'revisa que nadie haya alterado el registro'); c('rubrica', 'registra un cambio de rúbricas o prompts', ('--aprobado-por', req), ('--motivo', req))
c('voto', 'voto final de la persona dueña', g, ('decision', dict(choices=['si', 'no'])), ('--motivo', req)); c('publicado', 'enlaza un guion con su video', g, ('--plataforma', req), ('--url', req))
c('importar', 'importa métricas reales', r); c('analizar', 'predicción contra realidad', ('--metrica', dict(default='tiempo_medio'))); c('panel', 'genera el panel'); c('db', 'genera la base SQLite para consultar')
a = p.parse_args(); J = lambda x: print(json.dumps(x, ensure_ascii=False, indent=1))
def ultima(x):
    v = R.buscar('guion', x)
    if not v: sys.exit('No existe ese guion')
    return v[-1]['version']
try:
    if a.c == 'evaluar': v = F.evaluar_todo(a.ruta); print('VEREDICTO:', v); sys.exit(0 if v in ('APROBADO', 'CONDICIONADO') else 2)
    if a.c == 'ganchos': F.ganchos(a.ruta)
    if a.c == 'calibrar': F.calibrar(a.ruta)
    if a.c == 'investigar': F.investigar(a.tema)
    if a.c == 'estado':
        for x in dict.fromkeys(e['guion'] for e in R.buscar('guion')):
            v = R.buscar('veredicto', x, ultima(x)); print(f"{x}: {v[-1]['datos']['veredicto'] + ' en fase ' + str(v[-1]['datos']['fase']) if v else 'PENDIENTE'}")
    if a.c == 'expediente': J([e for e in R.leer() if e['guion'] == a.guion])
    if a.c == 'verificar': m = R.verificar(); print('\n'.join(m) or f'Registro íntegro: {len(R.leer())} entradas'); sys.exit(bool(m))
    if a.c == 'rubrica': print('Rúbrica', R.anotar('rubrica', huella=F.huella(), aprobado_por=a.aprobado_por, motivo=a.motivo)['datos']['huella'][:10])
    if a.c == 'voto': R.anotar('voto', a.guion, ultima(a.guion), decision=a.decision, motivo=a.motivo)
    if a.c == 'publicado': R.anotar('publicacion', a.guion, ultima(a.guion), plataforma=a.plataforma, url=a.url)
    if a.c == 'importar': print(A.importar(a.ruta), 'videos importados')
    if a.c == 'analizar': J(dict(comparacion=A.comparar(a.metrica), criterios=A.analizar(a.metrica, F.U['muestra_minima']), jurado_contra_voto=A.contra_usuario()))
    if a.c == 'panel': from . import panel; print(panel.generar())
    if a.c == 'db':
        q = os.path.join(F.AQUI, 'historial.db')
        if os.path.exists(q): os.remove(q)
        b = sqlite3.connect(q); b.execute('create table registro(n integer primary key,fecha,tipo,guion,version,datos,hash)'); b.execute('create table notas(guion,version,evaluador,criterio,nota)'); b.execute('create table resultados(url,plataforma,canal,datos)')
        for e in R.leer():
            b.execute('insert into registro values(?,?,?,?,?,?,?)', (e['n'], e['fecha'], e['tipo'], e['guion'], e['version'], json.dumps(e['datos'], ensure_ascii=False), e['hash']))
            if e['tipo'] == 'evaluacion': b.executemany('insert into notas values(?,?,?,?,?)', [(e['guion'], e['version'], e['datos']['evaluador'], k['id'], k['nota']) for k in e['datos']['informe']['criterios']])
        b.executemany('insert into resultados values(?,?,?,?)', [(x['url'], x['plataforma'], x['canal'], json.dumps(x, ensure_ascii=False)) for x in A.resultados()]); b.commit(); print(q)
except M.FallaModelo as e: sys.exit(f'Un modelo no respondió y no se registró veredicto: {e}')
