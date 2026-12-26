"""Las cuatro fases. Cada una exige que la anterior esté aprobada para el mismo texto exacto."""
import json, os, hashlib, random, sys, re
from statistics import mean
from . import registro as R, reglas as G, modelo as M
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'animacion'))
from medir_guion import medir
def _t(*p): return open(os.path.join(AQUI, *p), encoding='utf8').read()
CFG = json.loads(_t('config.json')); RUB = json.loads(_t('rubricas.json')); U = CFG['umbrales']
PALABRAS_SEG = 2.45  # ritmo medido en los episodios ya hechos (unas 84 palabras en 34,6 s)
SECCIONES = ['primeros_3_segundos', 'primer_25_por_ciento', 'desarrollo_central', 'transiciones', 'climax', 'desenlace', 'ultimos_segundos']
PERFILES = {
    'impaciente': 'Espectador impaciente: deslizas al primer segundo aburrido. Nada te debe nada.',
    'curioso': 'Espectador curioso: te quedas si hay algo por resolver, y te vas si ya lo resolviste.',
    'critico': 'Espectador crítico: has visto miles de videos y detectas chistes repetidos y actuaciones falsas.',
    'emocional': 'Espectador emocional: te enganchas si un personaje te importa o te recuerda a alguien.',
    'del_nicho': 'Espectador habitual de animaciones de humor con objetos: comparas con las que ya sigues.'}

# ---------- rúbricas protegidas ----------
def huella():
    h = hashlib.sha256()
    for p in ['config.json', 'rubricas.json', 'canal.md', 'reglas.py'] + sorted(x for x in os.listdir(AQUI) if x.startswith('serie-')) + sorted('prompts/' + x for x in os.listdir(os.path.join(AQUI, 'prompts'))): h.update(p.encode() + b'\0' + _t(p).encode())
    return h.hexdigest()

def exigir_rubrica():
    v = R.buscar('rubrica')
    if not v or v[-1]['datos']['huella'] != huella(): raise SystemExit('Las rúbricas o los prompts cambiaron sin registro. Usa: python3 -m jurado rubrica --aprobado-por NOMBRE --motivo "..."')
    return huella()[:10]

def independencia(escritor):
    e = (escritor or 'desconocido').lower(); usados = {CFG['modelos']['jurado'], CFG['modelos']['auditor'], CFG['modelos']['juez']}
    if e == 'desconocido': return 'No se sabe qué modelo escribió el guion: la independencia no se puede afirmar.'
    choque = [m for m in usados if m in e]
    if choque: return f'Independencia solo metodológica: {", ".join(choque)} también escribió el guion.'
    return 'Escritor, jurado y auditor son modelos distintos, pero de la misma familia (Claude): la independencia es parcial y pueden compartir errores.'

# ---------- guiones ----------
def vigente(gid):
    """Versión en uso: la última cargada, aunque sea una anterior que se recuperó."""
    v = [e for e in R.buscar(None, gid) if e['tipo'] in ('guion', 'vigente')]; return v[-1]['version'] if v else None

def cargar(ruta):
    t = open(ruta, encoding='utf8').read(); meta = dict(re.findall(r'^@(\w+):\s*(.+)$', t, re.M))
    cuerpo = re.sub(r'^@.*\n?', '', t, flags=re.M).strip()
    if 'idea' not in meta: raise SystemExit(f'{ruta}: falta la línea "@idea: ..."')
    gid = meta.get('id') or os.path.splitext(os.path.basename(ruta))[0]
    serie = meta.get('serie', '')
    if serie and not (re.fullmatch(r'[a-z-]+', serie) and os.path.exists(os.path.join(AQUI, f'serie-{serie}.md'))): raise SystemExit(f'{ruta}: no existe la serie "{serie}"')
    ver = hashlib.sha256((meta['idea'] + '\n' + cuerpo + (f'\n@serie {serie}' if serie else '')).encode()).hexdigest()[:10]
    if not R.buscar('guion', gid, ver):
        R.anotar('guion', gid, ver, texto=cuerpo, idea=meta['idea'], titulo=meta.get('titulo', gid), numero=len(R.buscar('guion', gid)) + 1, escritor=meta.get('escritor', 'desconocido'), plataforma=meta.get('plataforma', ''), canal=meta.get('canal', ''), prueba=meta.get('prueba', ''), **(dict(serie=serie) if serie else {}))
    if vigente(gid) != ver: R.anotar('vigente', gid, ver)
    return R.buscar('guion', gid, ver)[-1]

def numerado(texto):
    s, o = 0.0, []
    for i, l in enumerate(texto.splitlines(), 1):
        hablado = ':' in l and not l.startswith(('#', '('))
        o.append(f'[{i}] ~{s:.0f}s {l}' if hablado else f'[{i}] {l}')
        if hablado: s += len(re.findall(r'\w+', l.split(':', 1)[1])) / PALABRAS_SEG
    return '\n'.join(o) + f'\n(Duración estimada: {s:.0f} segundos)'

def fuentes():
    v = R.buscar('investigacion'); return v[-1]['datos']['fuentes'] if v else []

# ---------- esquemas ----------
S = {'type': 'string'}; B = {'type': 'boolean'}; I = {'type': 'integer'}
def obj(**p): return {'type': 'object', 'properties': p, 'required': list(p), 'additionalProperties': False}
def lista(x, a=0, b=8): return {'type': 'array', 'items': x, 'minItems': a, 'maxItems': b}
def uno(*v): return {'type': 'string', 'enum': list(v)}
NOTA = {'type': 'integer', 'minimum': 1, 'maximum': 10}; PCT = {'type': 'integer', 'minimum': 0, 'maximum': 100}
PROBLEMA = obj(gravedad=uno('critica', 'importante', 'menor'), dimension=uno(*G.CRITICAS, 'produccion', 'otra'), linea=I, cita=S, explicacion=S, arreglo=S)

def esquema(ev):
    c = list(RUB[ev]['criterios'])
    p = dict(criterios=lista(obj(id=uno(*c), nota=NOTA, justificacion=S, linea=I, cita=S), len(c), len(c)), problemas=lista(PROBLEMA, 0, 5), afirmaciones=lista(obj(texto=S, tipo=uno('dato', 'inferencia', 'hipotesis'), fuente=S), 1, 5), confianza=PCT, solicita_revision=B, motivo_revision=S, resumen=S)
    if ev == 'guionista': p['secciones'] = lista(obj(seccion=uno(*SECCIONES), estado=uno('bien', 'debil', 'falla'), observacion=S), 7, 7)
    if ev == 'retencion': p['prediccion'] = obj(frente_a_mediana=uno('arriba', 'igual', 'abajo'), motivo=S, linea_de_riesgo=I)
    return obj(**p)

def evaluar(ev, material, cita_en):
    r = RUB[ev]; sis = _t('prompts', '_base.md') + _t('prompts', ev + '.md') + '\nCRITERIOS\n' + '\n'.join(f'- {k}: {v[0]}' for k, v in r['criterios'].items())
    for intento in range(2):
        inf, meta = M.pedir(CFG['modelos']['jurado'], sis, material, esquema(ev))
        if {c['id'] for c in inf['criterios']} == set(r['criterios']): break
    else: raise M.FallaModelo(f'{ev}: no puntuó todos sus criterios')
    return G.depurar(inf, cita_en, [f['id'] for f in fuentes()]), meta

def _informes(g, evs, material, cita_en, rub):
    res = M.en_paralelo([lambda e=e: evaluar(e, material, cita_en) for e in evs])
    for e, (inf, meta) in zip(evs, res): R.anotar('evaluacion', g['guion'], g['version'], evaluador=e, fase=RUB[e]['fase'], informe=inf, promedio=G.promedio(inf), rubrica=rub, **meta)
    return {e: r[0] for e, r in zip(evs, res)}

def _fase(g, n):
    v = [e for e in R.buscar('fase', g['guion'], g['version']) if e['datos']['fase'] == n]; return v[-1]['datos'] if v else None

def _exigir(g, n):
    f = _fase(g, n)
    if not f or not f['pasa']: raise SystemExit(f'{g["guion"]}: la fase {n} no está aprobada para esta versión. No se puede saltar.')

def _cerrar(g, n, v, motivos, **x):
    R.anotar('fase', g['guion'], g['version'], fase=n, techo=v, motivos=motivos, pasa=G.ORDEN.index(v) <= 1, **x); return v, motivos

def evs(n): return [k for k, r in RUB.items() if r['fase'] == n]
def marco(x, g):
    """Cada serie se evalúa con su propia descripción (serie-NOMBRE.md); sin @serie, la del canal."""
    z = g['datos'].get('serie'); return f'CANAL\n{_t(f"serie-{z}.md" if z else "canal.md")}\n=== MATERIAL ===\n{x}\n=== FIN DEL MATERIAL ==='

def fase1(g):
    rub = exigir_rubrica(); d = g['datos']; F = fuentes()
    fx = '\n'.join(f'{f["id"]}: {f["patron"]} ({f["url"]}, fecha: {f["fecha"]})' for f in F) or 'No hay fuentes registradas.'
    inf = _informes(g, evs(1), marco(f'IDEA (línea 1): {d["idea"]}\n\nFUENTES\n{fx}', g), d['idea'] + '\n' + fx, rub)
    return _cerrar(g, 1, *G.techo(inf, RUB, U))

def fase2(g):
    _exigir(g, 1); rub = exigir_rubrica(); t = g['datos']['texto']; m = medir(t); ok = all(x[2] for x in m)
    R.anotar('medidas', g['guion'], g['version'], medidas=[list(x) for x in m])
    return _cerrar(g, 2, *G.techo(_informes(g, evs(2), marco(numerado(t), g), t, rub), RUB, U, medidas_ok=ok))

def cortar(texto):
    """Separa el último cuarto hablado, para que nadie apueste el final después de haberlo leído."""
    L = texto.splitlines(); h = [i for i, l in enumerate(L) if ':' in l and not l.startswith(('#', '('))]
    k = h[-max(2, round(len(h) / 4))]
    while k and L[k - 1].startswith(('(', '#')): k -= 1
    return '\n'.join(L[:k]), '\n'.join(L[k:])

def adivinanza(texto):
    a, b = cortar(texto); ms = CFG['modelos']['espectadores']
    ap = M.en_paralelo([lambda i=i, p=p: M.pedir(ms[i % len(ms)], _t('prompts', 'espectador.md') + PERFILES[p] + '\nEl video está cortado antes del final. Apuesta en una frase concreta cómo termina.', numerado(a), obj(apuesta=S))[0]['apuesta'] for i, p in enumerate(PERFILES)])
    r, _ = M.pedir(CFG['modelos']['auditor'], 'Comparas apuestas con el final real de un video. "acierta" es verdadero solo si la apuesta anticipa el giro o remate concreto, no el tono general.', 'FINAL REAL\n' + b + '\n\nAPUESTAS\n' + '\n'.join(f'{i}. {x}' for i, x in enumerate(ap, 1)), obj(resultados=lista(obj(numero={'type': 'integer', 'minimum': 1, 'maximum': 5}, acierta=B), 5, 5)))
    ok = {x['numero']: x['acierta'] for x in r['resultados']}
    return [dict(final_esperado=x, adivino_el_final=bool(ok.get(i))) for i, x in enumerate(ap, 1)]

def espectadores(g, anota=True):
    t = g['datos']['texto']; ms = CFG['modelos']['espectadores']
    esq = obj(continua=B, linea_abandono=I, interes=S, emocion=S, compartiria=B, a_quien=S, bando=S, cambiaria=S)
    def ver(i, p):
        x, meta = M.pedir(ms[i % len(ms)], _t('prompts', 'espectador.md') + PERFILES[p] + '\nEn "continua" pon false si deslizarías antes del final. En "linea_abandono" pon 0 si llegas al final. En "bando" responde la pregunta final.', numerado(t), esq)
        return dict(perfil=p, **x), meta
    r = M.en_paralelo([lambda i=i, p=p: ver(i, p) for i, p in enumerate(PERFILES)])
    for (x, _), y in zip(r, adivinanza(t)): x.update(y)
    for x, meta in r if anota else []: R.anotar('espectador', g['guion'], g['version'], naturaleza='hipótesis: simulación, no comportamiento real', **x, **meta)
    return [x for x, _ in r]

def fase3(g):
    _exigir(g, 2); rub = exigir_rubrica(); t = g['datos']['texto']
    inf = _informes(g, evs(3), marco(numerado(t), g), t, rub); esp = espectadores(g)
    v, m = G.techo(inf, RUB, U, esp)
    if sum(e['adivino_el_final'] for e in esp) >= U['adivinan_revision']: v = G.severo(v, 'REVISION'); m.append('REVISION: demasiados espectadores simulados adivinan el final')
    return _cerrar(g, 3, v, m)

def informes(g):
    o = {}
    for e in R.buscar('evaluacion', g['guion'], g['version']): o[e['datos']['evaluador']] = e['datos']['informe']
    return o

def fase4(g):
    _exigir(g, 3); rub = exigir_rubrica(); t = g['datos']['texto']; inf = informes(g)
    esq = obj(razones_de_fracaso=lista(PROBLEMA, 1, 6), veto=B, motivo_veto=S, citas_veto=lista(S, 0, 4), confianza=PCT)
    des, meta = M.pedir(CFG['modelos']['auditor'], _t('prompts', '_base.md') + _t('prompts', 'destructor.md'), marco(numerado(t), g), esq)
    G.depurar({'problemas': des['razones_de_fracaso']}, t)
    valido = des['veto'] and any(G.cita_valida(c, t) for c in des['citas_veto'])
    R.anotar('destructor', g['guion'], g['version'], informe=des, veto_valido=valido, rubrica=rub, **meta)
    n = {}
    for e in R.buscar('espectador', g['guion'], g['version']): n[e['datos']['perfil']] = e['datos']
    v, m = G.techo(inf, RUB, U, list(n.values()), all(x[2] for x in medir(t)))
    D = G.desacuerdos(inf, U); R.anotar('desacuerdos', g['guion'], g['version'], lista=D)
    ex = {RUB[k]['nombre']: dict(promedio=G.promedio(i), problemas=[p for p in i['problemas'] if p['cita_ok']], pide_revision=i['solicita_revision'], resumen=i['resumen']) for k, i in inf.items()}
    msg = marco(numerado(t), g) + '\n\nINFORMES\n' + json.dumps(ex, ensure_ascii=False) + '\n\nDESTRUCTOR\n' + json.dumps(dict(des, veto=valido), ensure_ascii=False) + '\n\nESPECTADORES SIMULADOS\n' + json.dumps([{k: x[k] for k in ('perfil', 'continua', 'linea_abandono', 'cambiaria')} for x in n.values()], ensure_ascii=False) + f'\n\nTECHO POR REGLAS: {v}\n' + '\n'.join(m)
    esq = obj(sobre_el_veto=uno('no_hay_veto', 'confirmado', 'devuelto'), razon_veto=S, veredicto=uno('APROBADO', 'CONDICIONADO', 'REVISION', 'RECHAZO'), motivos=lista(S, 1, 5), quejas_descartadas=lista(S, 0, 4), cambios_obligatorios=lista(obj(linea=I, cambio=S), 0, 5), confianza=PCT)
    j, meta = M.pedir(CFG['modelos']['juez'], _t('prompts', '_base.md') + _t('prompts', 'juez.md'), msg, esq)
    veto = (j['sobre_el_veto'] if j['sobre_el_veto'] != 'no_hay_veto' else 'devuelto') if valido else 'no_hay_veto'
    f = G.decision(v, j['veredicto'], veto)
    R.anotar('juez', g['guion'], g['version'], informe=j, veto=veto, techo=v, rubrica=rub, **meta)
    _cerrar(g, 4, f, m); return f, m + [f'Juez: {x}' for x in j['motivos']]

def final(g, v, fase, motivos):
    pr = informes(g); R.anotar('veredicto', g['guion'], g['version'], veredicto=v, fase=fase, motivos=motivos, promedio=round(mean(G.promedio(i) for i in pr.values()), 2) if pr else None, prediccion=pr.get('retencion', {}).get('prediccion'), independencia=independencia(g['datos']['escritor']), rubrica=huella()[:10])
    return v

def evaluar_todo(ruta, di=print):
    exigir_rubrica(); g = cargar(ruta); pre = R.buscar('veredicto', g['guion'], g['version'])
    if pre and pre[-1]['datos']['rubrica'] == huella()[:10]:
        di(f'{g["guion"]}: esta versión ya tiene veredicto ({pre[-1]["datos"]["veredicto"]}). Para otra evaluación, cambia el guion.'); return pre[-1]['datos']['veredicto']
    for n, f in enumerate((fase1, fase2, fase3, fase4), 1):
        v, m = f(g); di(f'{g["guion"]} · fase {n}: {v}' + ''.join('\n   - ' + x for x in m))
        if G.ORDEN.index(v) > 1 or n == 4: return final(g, v, n, m)

# ---------- laboratorio de ganchos ----------
def ganchos(ruta, di=print):
    exigir_rubrica(); g = cargar(ruta); _exigir(g, 2); t = g['datos']['texto']
    L = t.splitlines(); i0 = next(i for i, l in enumerate(L) if ':' in l and not l.startswith(('#', '(')))
    esc, meta = M.pedir(CFG['modelos']['ganchos'], _t('prompts', 'ganchos.md'), marco(numerado(t), g), obj(ganchos=lista(obj(accion=S, linea=S), 5, 5)))
    op = [dict(origen='original', texto=(L[i0 - 1] + ' ' if i0 and L[i0 - 1].startswith('(') else '') + L[i0])] + [dict(origen=f'alternativa {i}', texto=f'({x["accion"].strip("()")}) {x["linea"]}') for i, x in enumerate(esc['ganchos'], 1)]
    C = ['curiosidad', 'claridad', 'impacto', 'originalidad', 'coherencia', 'publico_correcto']
    def juzgar(m):
        o = list(range(6)); random.shuffle(o)
        for _ in range(2):
            r, me = M.pedir(m, _t('prompts', 'juez_ganchos.md'), marco(numerado('\n'.join(L[i0 + 1:])), g) + '\n\nAPERTURAS\n' + '\n'.join(f'{k + 1}. {op[x]["texto"]}' for k, x in enumerate(o)), obj(notas=lista(obj(apertura={'type': 'integer', 'minimum': 1, 'maximum': 6}, razon=S, **{c: NOTA for c in C}), 6, 6)))
            if len({n['apertura'] for n in r['notas']}) == 6: return [(o[n['apertura'] - 1], n, me['modelo']) for n in r['notas']]
        raise M.FallaModelo('juez de ganchos incompleto')
    for r in M.en_paralelo([lambda m=m: juzgar(m) for m in CFG['modelos']['jueces_ganchos']]):
        for x, n, m in r: op[x].setdefault('notas', []).append(dict(modelo=m, razon=n['razon'], **{c: n[c] for c in C}))
    for x in op: x['promedio'] = round(mean(n[c] for n in x['notas'] for c in C), 2)
    alt = max(op[1:], key=lambda x: x['promedio']); mejor = alt if alt['promedio'] - op[0]['promedio'] >= U['mejora_gancho'] else op[0]
    R.anotar('ganchos', g['guion'], g['version'], opciones=op, recomendado=mejor['origen'], nota='Usar una alternativa crea una versión nueva, que pasa otra vez por las cuatro fases.')
    for x in sorted(op, key=lambda x: -x['promedio']): di(f'{x["promedio"]:.1f} {x["origen"]}: {x["texto"]}')
    di('Recomendado: ' + mejor['origen'])

def investigar(tema, di=print):
    exigir_rubrica(); esq = obj(hallazgos=lista(obj(url=S, fecha=S, tipo=uno('plataforma', 'referente', 'mercado'), patron=S), 1, 12), vacios=lista(S, 0, 5))
    r, urls, meta = M.investigar(CFG['modelos']['investigador'], _t('prompts', 'investigador.md'), tema, esq)
    li = lambda u: u.rstrip('/.,'); ok = {li(u) for u in urls}; F = [h for h in r['hallazgos'] if li(h['url']) in ok]
    for i, f in enumerate(F, 1): f['id'] = f'F{i}'
    R.anotar('investigacion', tema=tema, fuentes=F, descartadas=[h['url'] for h in r['hallazgos'] if li(h['url']) not in ok], vacios=r['vacios'], **meta)
    for f in F: di(f'{f["id"]} [{f["fecha"]}] {f["patron"]} {f["url"]}')
    di(f'Descartadas por no aparecer en los resultados: {len(r["hallazgos"]) - len(F)}')

def calibrar(ruta, di=print):
    """Mide todos los evaluadores sin pasar por las compuertas. Se registra aparte y nunca aprueba nada."""
    rub = exigir_rubrica(); g = cargar(ruta); d = g['datos']; t = d['texto']
    fx = '\n'.join(f'{f["id"]}: {f["patron"]} ({f["url"]}, fecha: {f["fecha"]})' for f in fuentes())
    def una(e):
        c = d['idea'] + '\n' + fx if RUB[e]['fase'] == 1 else t
        return evaluar(e, marco(f'IDEA (línea 1): {d["idea"]}\n\nFUENTES\n{fx}', g) if RUB[e]['fase'] == 1 else marco(numerado(t), g), c)[0]
    inf = dict(zip(RUB, M.en_paralelo([lambda e=e: una(e) for e in RUB])))
    esp = espectadores(g, anota=False)
    R.anotar('calibracion', g['guion'], g['version'], rubrica=rub, informes=inf, espectadores=esp, medidas_ok=all(x[2] for x in medir(t)))
    di(g['guion'], {k: G.promedio(v) for k, v in inf.items()}, 'se van', sum(not e['continua'] for e in esp), 'adivinan', sum(e['adivino_el_final'] for e in esp))

def exigir_aprobado(ruta):
    """Compuerta para producción: el texto exacto debe estar aprobado con la rúbrica vigente y sin un voto en contra."""
    exigir_rubrica(); g = cargar(ruta); v = R.buscar('veredicto', g['guion'], g['version']); w = R.buscar('voto', g['guion'], g['version'])
    if w and w[-1]['datos']['decision'] == 'no': raise SystemExit(f'{g["guion"]}: la persona dueña votó que no.')
    if not v or v[-1]['datos']['rubrica'] != huella()[:10] or v[-1]['datos']['veredicto'] not in ('APROBADO', 'CONDICIONADO'): raise SystemExit(f'{g["guion"]}: esta versión no está aprobada por el jurado. No se graban voces.')
