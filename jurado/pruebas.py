"""python3 -m unittest jurado.pruebas   (sin modelos reales ni créditos)"""
import os, tempfile, json, unittest
_d = tempfile.mkdtemp(); os.environ['JURADO_REGISTRO'] = _d + '/r.jsonl'; os.environ['JURADO_RESULTADOS'] = _d + '/m.jsonl'
from . import registro as R, reglas as G, fases as F, modelo as M, aprender as A
RUB, U = F.RUB, F.U
def inf(ev, nota=8, **k): return dict(dict(criterios=[dict(id=c, nota=nota, justificacion='', linea=1, cita='hola') for c in RUB[ev]['criterios']], problemas=[], afirmaciones=[], solicita_revision=False, confianza=50, resumen='', motivo_revision=''), **k)
def todos(n=8): return {e: inf(e, n) for e in RUB}
GUION = '@idea: Pelean por la cena\n@escritor: opus\n# Casa\nA: Hola, ¿qué quieres de comer hoy?\n# Calle\nB: Lo que tú quieras.\n# Tienda\n' + 'A: Uno dos tres cuatro cinco.\n' * 12
class Reglas(unittest.TestCase):
    def test_alto_pasa(self): self.assertEqual(G.techo(todos(), RUB, U)[0], 'APROBADO')
    def test_no_compensa(self):
        i = todos(10)
        for e in i.values():
            for c in e['criterios']:
                if RUB[[k for k in i if i[k] is e][0]]['criterios'][c['id']][1] == 'originalidad': c['nota'] = 3
        self.assertEqual(G.techo(i, RUB, U)[0], 'RECHAZO')
    def test_criticos(self):
        p = dict(gravedad='critica', dimension='narrativa', cita_ok=True); i = todos(9); i['guionista']['problemas'] = [p]
        self.assertEqual(G.techo(i, RUB, U)[0], 'REVISION'); i['psicologo']['problemas'] = [p]; self.assertEqual(G.techo(i, RUB, U)[0], 'RECHAZO')
        for e in i.values(): e['problemas'] = [dict(p, cita_ok=False)]
        self.assertEqual(G.techo(i, RUB, U)[0], 'APROBADO')
    def test_espectadores(self): self.assertEqual([G.techo(todos(), RUB, U, [dict(continua=k >= n) for k in range(5)])[0] for n in (1, 2, 4)], ['APROBADO', 'REVISION', 'RECHAZO'])
    def test_juez_no_ablanda(self):
        self.assertEqual(G.decision('RECHAZO', 'APROBADO', 'no_hay_veto'), 'RECHAZO'); self.assertEqual(G.decision('APROBADO', 'REVISION', 'no_hay_veto'), 'REVISION')
        self.assertEqual(G.decision('APROBADO', 'APROBADO', 'confirmado'), 'VETO'); self.assertEqual(G.decision('APROBADO', 'APROBADO', 'devuelto'), 'REVISION')
    def test_citas(self):
        self.assertTrue(G.cita_valida('¿Me estás OYENDO', 'Cargador: ¿Me estás oyendo?')); self.assertFalse(G.cita_valida('me oyes', 'Me estás oyendo')); self.assertFalse(G.cita_valida('...', 'hola'))
    def test_dato_sin_fuente(self):
        i = G.depurar(dict(afirmaciones=[dict(texto='x', tipo='dato', fuente='mi experiencia'), dict(texto='y', tipo='dato', fuente='F1')]), 'x', ['F1']); self.assertEqual([a['tipo'] for a in i['afirmaciones']], ['hipotesis', 'dato'])
class Flujo(unittest.TestCase):
    def setUp(self):
        for v in ('JURADO_REGISTRO', 'JURADO_RESULTADOS'):
            if os.path.exists(os.environ[v]): os.remove(os.environ[v])
        R.anotar('rubrica', huella=F.huella(), aprobado_por='prueba', motivo='prueba'); self.r = _d + '/g.txt'; open(self.r, 'w').write(GUION); self.nota = 8; self.veto = self.adivinan = False; self.pedidos = []
        def falso(m, sis, msg, esq, seg=0):
            self.pedidos.append((m, sis, msg)); P = esq['properties']; meta = dict(modelo=m, costo_usd=0)
            if 'criterios' in P:
                ids = P['criterios']['items']['properties']['id']['enum']; x = inf([e for e in RUB if list(RUB[e]['criterios']) == ids][0], self.nota)
                if 'prediccion' in P: x['prediccion'] = dict(frente_a_mediana='arriba', motivo='', linea_de_riesgo=1)
                return x, meta
            if 'apuesta' in P: self.assertNotIn('FINAL', msg); return dict(apuesta='x'), meta
            if 'resultados' in P: return dict(resultados=[dict(numero=i, acierta=self.adivinan) for i in range(1, 6)]), meta
            if 'continua' in P: return dict(continua=True, linea_abandono=0, interes='', emocion='', compartiria=True, a_quien='', bando='', cambiaria=''), meta
            if 'veto' in P: return dict(razones_de_fracaso=[], veto=self.veto, motivo_veto='', citas_veto=[self.cita] if self.veto else [], confianza=50), meta
            if 'ganchos' in P: return dict(ganchos=[dict(accion='x', linea=f'A: gancho {i}') for i in range(5)]), meta
            if 'notas' in P: return dict(notas=[dict(apertura=i, razon='', **{c: 9 if f'{i}. (x) A: gancho 3' in msg else 5 for c in ('curiosidad', 'claridad', 'impacto', 'originalidad', 'coherencia', 'publico_correcto')}) for i in range(1, 7)]), meta
            return dict(sobre_el_veto='confirmado' if self.veto else 'no_hay_veto', razon_veto='', veredicto='APROBADO', motivos=['ok'], quejas_descartadas=[], cambios_obligatorios=[], confianza=50), meta
        self.real, M.pedir = M.pedir, falso; self.mudo = lambda *_: None
    def tearDown(self): M.pedir = self.real
    def test_completo_y_ciego(self):
        self.assertEqual(F.evaluar_todo(self.r, self.mudo), 'APROBADO'); self.assertEqual([e['datos']['fase'] for e in R.buscar('fase')], [1, 2, 3, 4]); self.assertEqual(R.verificar(), [])
        for m, sis, msg in self.pedidos[:-1]: self.assertNotIn('INFORMES', msg); self.assertNotIn('opus', msg)
        n = len(self.pedidos); F.evaluar_todo(self.r, self.mudo); self.assertEqual(len(self.pedidos), n)
    def test_no_saltar(self):
        g = F.cargar(self.r)
        for f in (F.fase2, F.fase3, F.fase4): self.assertRaises(SystemExit, f, g)
    def test_nota_baja_detiene(self): self.nota = 4; self.assertEqual(F.evaluar_todo(self.r, self.mudo), 'RECHAZO'); self.assertEqual(len(R.buscar('fase')), 1)
    def test_veto(self): self.veto = True; self.cita = 'Lo que tú quieras'; self.assertEqual(F.evaluar_todo(self.r, self.mudo), 'VETO')
    def test_veto_sin_prueba(self): self.veto = True; self.cita = 'frase que no existe'; self.assertEqual(F.evaluar_todo(self.r, self.mudo), 'APROBADO'); self.assertFalse(R.buscar('destructor')[0]['datos']['veto_valido'])
    def test_version_nueva_empieza_de_cero(self):
        F.evaluar_todo(self.r, self.mudo); open(self.r, 'a').write('B: Otra cosa.\n'); g = F.cargar(self.r); self.assertEqual(g['datos']['numero'], 2); self.assertRaises(SystemExit, F.fase2, g)
    def test_produccion(self):
        self.assertRaises(SystemExit, F.exigir_aprobado, self.r); F.evaluar_todo(self.r, self.mudo); F.exigir_aprobado(self.r)
        R.anotar('voto', 'g', F.cargar(self.r)['version'], decision='no', motivo='x'); self.assertRaises(SystemExit, F.exigir_aprobado, self.r)
    def test_final_predecible(self): self.adivinan = True; self.assertEqual(F.evaluar_todo(self.r, self.mudo), 'REVISION')
    def test_corte(self): a, b = F.cortar('# x\nA: uno\nB: dos\nA: tres\n(acción)\nB: cuatro\nA: cinco'); self.assertNotIn('cuatro', a); self.assertNotIn('acción', a); self.assertIn('tres', a)
    def test_recuperar_version(self):
        a = F.cargar(self.r)['version']; open(self.r, 'a').write('B: Otra.\n'); b = F.cargar(self.r)['version']; self.assertEqual(F.vigente('g'), b); open(self.r, 'w').write(GUION); F.cargar(self.r); self.assertEqual(F.vigente('g'), a)
    def test_ganchos(self): F.evaluar_todo(self.r, self.mudo); F.ganchos(self.r, self.mudo); self.assertEqual(R.buscar('ganchos')[0]['datos']['recomendado'], 'alternativa 4')
    def test_registro_alterado(self):
        F.cargar(self.r); L = open(R.RUTA).read().replace('Pelean', 'Cantan'); open(R.RUTA, 'w').write(L); self.assertTrue(R.verificar()); self.assertRaises(SystemExit, R.anotar, 'voto')
    def test_rubrica_cambiada(self): R.anotar('rubrica', huella='otra', aprobado_por='x', motivo='x'); self.assertRaises(SystemExit, F.evaluar_todo, self.r, self.mudo)
    def test_aprendizaje(self):
        json.dump(dict(plataforma='ig', canal='c', capturado='hoy', columnas=dict(url=0, tiempo_medio=1), rows=[[f'u{i}', 10 + i] for i in range(9)]), open(_d + '/m.json', 'w')); A.importar(_d + '/m.json')
        self.assertEqual(A.analizar(), {})
        for i in range(9):
            open(self.r, 'w').write(f'@id: g{i}\n' + GUION + f'B: Fin {i}.\n'); self.nota = 8 + (i > 4); F.evaluar_todo(self.r, self.mudo); R.anotar('publicacion', f'g{i}', F.cargar(self.r)['version'], plataforma='ig', url=f'u{i}')
            if i == 2: self.assertIn('insuficiente', A.analizar()['ig · c']['estado'])
        self.assertGreater(A.analizar()['ig · c']['criterios']['retencion.mitad'], .8); self.assertEqual(sum(bool(x['acierto']) for x in A.comparar()), 4)
if __name__ == '__main__': unittest.main()
