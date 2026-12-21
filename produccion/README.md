# Kit de producción: terror interactivo

Esta carpeta tiene todo lo necesario para que otra sesión de Claude Code anime los videos de terror de **¿Y Tú Sabías?**: el código, las voces ya generadas, la fuente y las instrucciones.

## Para el usuario: cómo pasárselo a Claude Code

1. En tu PC, clona o actualiza el repo y cámbiate a la rama donde está este kit:
   ```
   git fetch origin claude/blissful-fermat-kl6ceq
   git checkout claude/blissful-fermat-kl6ceq
   ```
2. Abre Claude Code en la carpeta del repo y pégale este mensaje:

   > Lee `CLAUDE.md`, `guiones/FILTRO.md`, `guiones/terror-interactivo.md` y `produccion/README.md`. Luego anima "El ascensor" (o la historia que elijas) siguiendo las instrucciones de `produccion/README.md`.

---

## Para Claude Code: instrucciones

### Qué hay aquí

| Ruta | Qué es |
|---|---|
| `../guiones/terror-interactivo.md` | Los 3 guiones: La novena, El ascensor y La excursión. Cada uno trae tabla toma por toma, **plan visual (fase 7)** y reporte del filtro. |
| `../guiones/FILTRO.md` | El filtro obligatorio de 7 fases. Cualquier cambio de guion vuelve a pasar por él. |
| `../musica/` | Música de suspenso: `terror-01-cuatro-platos` (principal), `terror-02-cajita`, `terror-03-pulso`, `terror-04-viento`. |
| `fuentes/` | Fredoka 600, la fuente de los subtítulos. |
| `terror/motor.py` | Motor compartido. Contiene la clase `Story` (tiempos por palabra, sacados de las marcas de ElevenLabs), `Music` (secciones por momento), efectos de sonido, `Mix` (ducking de música bajo la voz), subtítulos de una palabra a la vez, tintes de tensión y `run()` (render a mp4). |
| `terror/arte.py`, `novena/arte.py` | Dibujo vectorial (SVG → PIL con cairosvg): personajes en recorte, caras, brillos y niebla. |
| `terror/ascensor.py` | "El ascensor" en 2D animado (138 s). |
| `terror/ascensor3d.py` | "El ascensor" en Blender EEVEE: escenarios 3D con personajes en recorte 2D. |
| `terror/excursion.py` | "La excursión, parte 1" en 2D (106 s). |
| `novena/novena.py` | "La novena" en 2D (~2 min). |
| `*/lineas.json` | Líneas de voz: `[clave, personaje, texto]`. |
| `*/audio/` | Voces ya generadas (`.mp3`) con marcas de tiempo por carácter (`.json`). **No hay que volver a generarlas.** |
| `terror/tts.py`, `novena/tts.py` | Generan solo las voces que falten (salta las que ya tienen `.json`). |

### Instalación

- Python 3.10 o más reciente.
- Paquetes: `pip install numpy pillow cairosvg`.
- **ffmpeg** en el PATH.
- En Windows, cairosvg necesita la librería Cairo. La forma más fácil es instalar GTK3 runtime, o usar WSL.
- Solo para la versión 3D: `pip install bpy` (Blender como módulo; bpy 5.x pide Python 3.13). Se probó con bpy 5.3.1. Con tarjeta gráfica, EEVEE va decenas de veces más rápido que en la nube.

### Comandos

Correr desde la carpeta de cada historia:

```
cd produccion/terror
python ascensor.py --frames 5 50 110      # fotogramas de prueba en ascensor/test/
python ascensor.py --audio                # solo la mezcla de audio (ascensor/mezcla.wav)
python ascensor.py                        # video completo → ascensor/el-ascensor.mp4
python excursion.py                       # → excursion/la-excursion.mp4

cd produccion/novena
python novena.py --frames 40              # prueba
python novena.py                          # → la-novena.mp4

cd produccion/terror                      # versión 3D (Blender EEVEE)
python ascensor3d.py --test 6 24 52       # fotogramas de prueba ya terminados, en ascensor/3d/test/
python ascensor3d.py --render 0 1         # render de todos los fotogramas (reanudable)
python ascensor3d.py --render 0 2 & python ascensor3d.py --render 1 2   # en 2 procesos paralelos
python ascensor3d.py --encode             # une fotogramas + audio → ascensor/el-ascensor-3d.mp4
```

Al terminar, copia el mp4 a `videos/` y agrega su fila al `README.md` principal.

### Voces (ElevenLabs, modelo `eleven_multilingual_v2`)

Para generar voces nuevas, define la variable de entorno `ELEVENLABS_API_KEY` y corre `python tts.py ascensor` (o `excursion`), o `python tts.py` dentro de `novena/`.

| Personaje | Voz | voice_id |
|---|---|---|
| Narrador | David Misterioso | `K3TeN3ZVK8WnOeJ0NYqZ` |
| Celador, don Hernando (conductor) | Miguel Cine | `k8cFOyAg7B9qwBlDDNTC` |
| Mateo, Kevin, Andrés | Santiago | `15bJsujCI3tcDWeoZsQP` |
| Doña Gloria, la abuela, la de la ruana | Amparo (abuela) | `wAYEahsBfCwardPsJGC0` |
| Sofi | Sandra | `rEVYTKPqwSMhytFPayIb` |
| Juanes | Lulu | `CPv3Zr3CQCqE4ZzuCgBP` |
| Profe, mamá | Lily | `zl7szWVBXnpgrJmAalgz` |

Los ajustes de estabilidad y estilo de cada personaje están en el diccionario `V` de cada `tts.py`.

**Números y horas se escriben como se dicen** ("dos y catorce", "setecientos uno"); si no, ElevenLabs los lee mal. Si cambias un texto en `lineas.json`, borra el `.json` y el `.mp3` de esa línea y vuelve a correr `tts.py`.

### Cómo está armada cada historia

1. **`SHOTS`**: lista de tomas `(escena, [(clave_de_voz o "_", pausa)], cola)`. `Story` encadena las voces y calcula cuándo dice cada palabra, con `S.word(clave, "palabra")`, `S.start(clave)`, `S.end(clave)` y `S.scene(nombre)`.
2. **Revelaciones** (`R_...`): tiempos exactos de las palabras clave. Imagen, golpe de sonido y silencio se cuadran con esas palabras, nunca con segundos fijos.
3. **Escenas**: una clase por toma con `frame(tt)`. Las cámaras se mueven con `Scene.k()` (acercamientos lentos).
4. **`build_audio()`**: cada momento usa la pista que mejor le queda:
   - cuentas regresivas con `pulso`;
   - noche y niebla con `viento`;
   - lo infantil o la abuela con `cajita`;
   - golpes y subidas con `cuatro`.

   La música baja bajo la voz (ducking) y, después de la primera revelación, pasa a ser protagonista. Antes de cada revelación va un silencio, y al final se normaliza a −14 LUFS.
5. **`CAPS`**: subtítulos de una palabra a la vez, en mayúsculas; **`HITS`**: temblor y destello solo en 3 o 4 golpes.

### Reglas que no se rompen

- Todo guion nuevo o cambiado pasa por `guiones/FILTRO.md` (7 fases). No se generan voces ni animación antes de aprobar la fase 6, ni el video completo antes de la hoja de contacto de la fase 7.
- Fase 7, filtro visual:
  - la imagen nunca se adelanta a la voz;
  - los relojes y cuentas regresivas son continuos;
  - la amenaza se ve a medias hasta el clímax;
  - las caras coinciden con la emoción;
  - el rojo se reserva para la amenaza;
  - las pistas se siembran desde antes;
  - antes de cada golpe hay silencio visual.
- Antes del render completo, haz una **hoja de contacto** (`terror/hoja.py`) con un fotograma por toma y revísala.
- Historias originales: no copiar historias, personajes ni música de otros canales.
- Videos de terror: marcar "no es para niños" al subir.

### Estado actual

| Historia | 2D | 3D (Blender EEVEE) |
|---|---|---|
| La novena | listo (`videos/la-novena.mp4`); hecho antes de la fase 7, conviene pasarle el filtro visual | — |
| El ascensor | listo (`videos/el-ascensor.mp4`) | `ascensor3d.py` terminado; render en curso en la nube |
| La excursión, parte 1 | listo (`videos/la-excursion.mp4`) | por hacer: puede seguir el modelo de `ascensor3d.py` (bus por dentro, niebla, luces de emergencia) |
