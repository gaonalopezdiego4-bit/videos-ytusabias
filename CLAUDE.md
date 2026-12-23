# ¿Y Tú Sabías? — estándar de los videos animados

Responder en español, corto y claro. Referencia de calidad: `videos/el-cargador-v3.mp4` (código: `animacion/epcargador3.js`). Todo video nuevo debe igualarlo o superarlo.

## Filtro antes de entregar
Se entrega con 8 de 10 como mínimo, mostrando el resultado real, pase o no pase.
1. Conflicto claro antes del segundo 3.
2. Situación que nos pasa a todos (pareja, casa, oficina).
3. Un chiste o sorpresa cada 5 segundos.
4. Giro que nadie espera.
5. Final que invite a comentar o etiquetar.
6. Máximo 5 segundos sin voz en total.
7. Movimiento de 12 a 15 (`python3 animacion/medir.py videos/x.mp4`).
8. Un plano nuevo cada 2,5 segundos o menos.
9. Mínimo 3 lugares distintos.
10. Cuerpo entero en casi todos los planos: la cámara cerca no gusta.

## Guion
- De 25 a 35 segundos, humor y drama cotidiano, frases cortas. Casi nada de explicación; un dato curioso cabe en una frase y se verifica con fuentes.
- Mostrar el guion y esperar aprobación antes de grabar voces, porque gastan créditos. Avisar cuánto gastarán.

## Fondos vivos (obligatorio)
Nada del escenario queda quieto. Cada lugar lleva:
- **Aire:** tela, hojas, humo o polvo en movimiento continuo y suave.
- **Ventana o fondo con vida propia:** clima, nubes, ciudad, luces que cambian.
- **Reacción a la historia:** objetos que saltan con los golpes; luz y clima que siguen el drama.
- **Testigos:** objetos con cara que miran y reaccionan (como los enchufes).
- **Un objeto que cambia con la trama** (como el retrato).
- **Una sorpresa escondida** que se descubra al repetir el video, y un comentario fijado que invite a buscarla.
- El fondo acompaña: si compite con los personajes, se baja. Sin destellos rápidos repetidos.

## Personajes
- Contorno negro grueso, ropa y accesorios que cuenten quién es cada uno.
- Siempre actuando: entran, corren, saltan, caen, forcejean. Nadie se queda parado hablando.
- Por mejorar: cuerpos que se doblan, vistas de perfil y de espaldas, manos que agarran.

## Voz, música y texto
- Voces a velocidad natural (tempo 1.0) y con emoción. Narrador: Edwin. Los identificadores están en los `animacion/ep*.json`.
- La música cambia con la escena y se corta en seco para el remate.
- Subtítulos blancos de 1 o 2 palabras; letreros grandes solo para rematar chistes.

## Producción (en `animacion/`)
1. `epNOMBRE.json` (guion y voces) y `python3 voces.py epNOMBRE`.
2. `epNOMBRE_sfx.py` (efectos y música) y `epNOMBRE.js` (escena). Partir de `epcargador3.js`: `vida()`, `viento()`, `afuera()`, `caras()`, `salto()`.
3. Revisar cuadros sueltos con `node render.js epNOMBRE 10,50,90 carpeta` antes del render completo.
4. `./hacer_ep.sh epNOMBRE nombre-del-video`; medir, mirar una hoja de cuadros y agregar la fila en `README.md`.
- No se puede oír el audio: decirlo y pedir que lo escuchen.
- Entregar cada video con texto para publicar y comentario para fijar. No publicar ni programar sin aprobación.
- El repositorio es público: no subir voces clonadas ni audio de terceros.
