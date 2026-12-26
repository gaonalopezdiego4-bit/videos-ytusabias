# Jurado de guiones

Evalúa guiones con un comité separado de quien escribe. Se usa desde la raíz del repositorio y necesita `claude` instalado y con sesión.

| Para | Comando |
|---|---|
| Evaluar un guion (cuatro fases) | `python3 -m jurado evaluar animacion/guiones/x.txt` |
| Cinco aperturas comparadas a ciegas (después de la fase 2) | `python3 -m jurado ganchos animacion/guiones/x.txt` |
| Buscar referentes en internet | `python3 -m jurado investigar "tema"` |
| Ver el estado o todo lo de un guion | `python3 -m jurado estado` / `expediente ID` |
| Voto final de la persona dueña | `python3 -m jurado voto ID si --motivo "..."` |
| Enlazar un guion con su video | `python3 -m jurado publicado ID --plataforma instagram --url URL` |
| Importar métricas y comparar | `python3 -m jurado importar datos.json` / `analizar` |
| Medir guiones conocidos sin aprobar nada | `python3 -m jurado calibrar x.txt` |
| Registrar un cambio de rúbrica | `python3 -m jurado rubrica --aprobado-por NOMBRE --motivo "..."` |
| Panel, base SQLite, integridad | `panel` / `db` / `verificar` |
| Pruebas (sin gastar nada) | `python3 -W ignore -m unittest jurado.pruebas` |

**Formato del guion:** `@idea: ...` (obligatorio), `@titulo`, `@escritor`, `@plataforma`, `@canal`; `# Lugar`; `(acción)`; `Personaje: frase`.

## Cómo decide
1. **Idea** (tendencias y audiencia), sin ver el guion.
2. **Técnica** (medidas, guionista y productor).
3. **Viralidad y retención** (psicología, retención, distribución y cinco espectadores simulados).
4. **Auditoría** (destructor y juez).

Una versión no llega a una fase sin aprobar la anterior, y cambiar una letra crea una versión nueva que empieza de cero. El código (`reglas.py`) calcula el veredicto más favorable posible; el juez solo puede endurecerlo. Una dimensión crítica baja (narrativa, originalidad, comprensión, retención) no se compensa. Las citas se comprueban contra el texto: un problema o un veto con una cita falsa no cuenta. Un "dato" sin fuente registrada baja a hipótesis.

## Límites
- Escritor, jurado y auditor son modelos distintos de la misma familia (Claude). La independencia es parcial.
- Los umbrales y las simulaciones son hipótesis hasta compararlos con videos publicados.
- El registro encadenado delata cambios, pero no los impide. Borrar las últimas entradas solo se nota comparando con el historial de git.
- Los prompts están protegidos contra cambios sin registro, no contra lectura: el repositorio es público.
- Las métricas (`resultados.jsonl`), la base y el panel no se suben. Metricool no está conectado al programa: Claude descarga los datos y los importa.

## Series aparte
Un guion con `@serie: NOMBRE` se evalúa con `jurado/serie-NOMBRE.md` en vez de `canal.md`. Umbrales, rúbricas y prompts son los mismos. Crear o cambiar una descripción exige registrarla con `rubrica` y aprobación del usuario.
