# Filtro de guiones (versión 3)

Todo guion de cualquier canal (terror, Toby, curiosidades, familia) pasa por estas 7 fases, en orden. **No se generan voces ni se anima nada hasta aprobar la fase 6. El video completo no se genera hasta aprobar la fase 7.**

Si una fase encuentra un problema, se corrige y se vuelve a pasar desde la fase 3.

Al final de cada guion va el **Reporte del filtro** (plantilla al final).

---

## Fase 1: Ideas

1. Generar **al menos 5 ideas** (una línea cada una: premisa + giro).
2. Calificar de 1 a 5:
   - **Gancho:** ¿la primera frase obliga a quedarse?
   - **Cotidiano y local:** ¿lugar o costumbre que el público reconoce (Colombia / Latinoamérica)?
   - **Giro:** ¿el final cambia cómo se entiende lo anterior?
   - **Discusión:** ¿genera comentarios (A o B, "¿tú qué harías?")?
   - **Producible:** ¿pocos escenarios y personajes, se pueden reutilizar?
   - **Momento:** ¿aprovecha una fecha, temporada o tendencia?
3. Elegir la de mayor puntaje. Si hay empate, gana la de mejor **gancho**.
4. Revisar que no se parezca demasiado a un video de otro canal: tomar el formato, nunca la historia, los personajes ni la música de otros.

## Fase 2: Guion

1. Estructura según el formato:
   - **Terror interactivo:** gancho con la regla → contexto (hora, lugar, por qué estás ahí) → cuenta regresiva → alguien rompe la regla → el celular empeora todo → dos voces se contradicen → detalle que delata al impostor → "¿Qué haces? A / B" → "Comenta A o B".
   - **Historia corta con narrador (estilo censista):** misterio cotidiano → personaje con oficio o rutina → repetición con variación → explicación lógica falsa → acción del personaje → giro final → pregunta al público.
   - **Toby y familia:** gancho → situación → 3 intentos o peleas que escalan → remate → cierre de serie ("Parte X mañana").
2. Tabla toma por toma: **# | voz (quién habla) | lo que se ve | texto en pantalla / sonido / música**.
3. **Duración:** contar palabras ÷ 3,5 + pausas (1,5 a 2,5 s después de cada revelación). Terror 1:30–2:00; Toby 0:30–0:60.

## Fase 3: Revisión y mejora (retención)

- [ ] **Primeros 3 segundos:** gancho dicho Y mostrado en la primera imagen; se entiende sin contexto.
- [ ] **Una pregunta nueva cada 10–15 s:** siempre debe haber algo que el público quiere saber (¿quién sobra?, ¿qué pasa en cero?).
- [ ] **Escalada:** cada cosa rara es más grave que la anterior; nunca baja la tensión antes del final.
- [ ] **Regla de tres:** repeticiones de 3 (tres golpes, tres casas, tres veces la curva); la tercera cambia.
- [ ] Cada frase aporta algo nuevo; cortar lo que repite o explica de más.
- [ ] Cada línea de voz tiene una imagen concreta.
- [ ] **Música:** baja bajo la voz, protagonista en las pausas, **silencio justo antes de cada revelación y golpe en la revelación**, crescendo antes del final.
- [ ] Opciones A y B **igual de tentadoras**: cada una tiene una buena razón y un riesgo claro.

## Fase 4: Fallas de lógica

- [ ] **Costumbres y datos reales:** ¿es cierto en la vida real? (El Niño Dios se pone a las 12 del 24; la novena se reza temprano.)
- [ ] **Horas y tiempos:** avanzan en orden; lo que pasa cabe en el tiempo que dice la historia.
- [ ] **Cuentas regresivas:** van hacia donde dice la historia, y se dice **qué pasa en cero**.
- [ ] **Conteos y números:** cuadran de principio a fin. Se dice cuál es el número normal antes de mostrar el raro ("trece, como todos los años").
- [ ] **Quién sabe qué:** cada personaje solo sabe lo que podría saber (¿cómo tiene tu número?, ¿cómo sabe tu nombre?).
- [ ] **Quién está dónde:** cada personaje está donde la historia dice. Lo que alguien dijo antes no contradice lo que dice después (si el celador te saludó, no puede decir que tu hermano llegó hace una hora).
- [ ] **Objetos y fotos:** una foto o video muestra exactamente lo que había en ese momento.
- [ ] **Reglas del misterio:** se cumplen igual cada vez; romperlas tiene una consecuencia visible.
- [ ] **Siembra y cosecha:** todo lo que se muestra con importancia se usa después, y todo lo que se usa al final fue mostrado antes.
- [ ] **Causa y efecto:** cada cosa rara tiene una reacción; nadie ignora algo enorme sin razón.
- [ ] **Opciones finales:** si A o B rompen una regla, tienen un motivo para tentar.
- [ ] **Tratamiento y género:** consistentes (tú / usted); no se asume el género de quien ve ("solo tú", no "sola").

## Fase 5: Abogado del diablo

Escribir los **3 comentarios críticos** que más probablemente dejaría el público ("eso no tiene sentido porque…", "¿y por qué no simplemente…?") y resolver cada uno en el guion, o confirmar que la historia ya lo responde.

Ejemplo: "¿Por qué no sale corriendo?" → mostrar por qué no puede (puertas, regla, alguien lo agarra).

## Fase 6: Coordinación final y producción

**Comprensión**
- [ ] Se entiende la historia completa **solo con el audio**, y también **solo con imagen y subtítulos**.
- [ ] Voz, imagen, texto en pantalla y sonido dicen lo mismo en el mismo momento.
- [ ] Los textos en pantalla (horas, números, mensajes) coinciden con la narración y avanzan en orden.
- [ ] Vestuario, lugares y objetos son iguales en todas las tomas.

**Texto para la voz (ElevenLabs)**
- [ ] Números, horas y siglas escritos como se dicen ("once y cincuenta", no "11:50"; "setecientos uno", no "701").
- [ ] Signos ¿? ¡! completos; "…" donde va una pausa dramática.
- [ ] Cada voz asignada a un personaje, siempre la misma (ver `CLAUDE.md`).
- [ ] Contar los caracteres del guion y confirmar que alcanzan los créditos de ElevenLabs.

**Plataformas**
- [ ] Terror: marcar "no es para niños" al subir; sin sangre ni violencia explícita.
- [ ] Respeto con lo religioso y lo familiar: el miedo viene del misterio, no de burlarse.
- [ ] Sin marcas reales ni personas reales.
- [ ] Si hay voces o imágenes realistas hechas con IA, marcar "contenido generado con IA".

**Serie**
- [ ] Ideas para la parte 2 de **ambas** opciones, y que las dos sigan la lógica de la parte 1.
- [ ] El cierre pide la acción correcta (comentar, seguir, parte 2).
- [ ] La duración final está dentro del objetivo.

## Fase 7: Filtro visual (que la imagen cuente lo mismo y sume al suspenso)

El sonido y la narración mandan en el suspenso; la imagen los acompaña y nunca los contradice. Esta fase tiene dos partes: el **plan visual** (antes de animar) y la **hoja de contacto** (antes de generar el video completo).

### 7.1 Plan visual (tabla en el guion)

Tabla toma por toma: **# | lo que se ve | aparece en la palabra | tensión (1–5) | cara y expresión | color y luz | cámara**.

### 7.2 Reglas

**Imagen y voz dicen lo mismo**
- [ ] **La imagen nunca se adelanta a la voz:** lo que se revela aparece en la palabra exacta que lo dice ("Catorce", "Solo tú"), nunca antes.
- [ ] Lo que se nombra se ve; nada importante aparece sin que la historia lo use.
- [ ] Números, horas y relojes en pantalla iguales a la voz y **continuos entre tomas** (un reloj no salta de 2:30 a 2:07 sin razón).

**Esconder para asustar**
- [ ] La amenaza se ve por partes (sombra, espalda, contraluz, borde del cuadro) y **completa solo en el clímax**.
- [ ] **Cara según la emoción de cada línea:** nadie sonríe de caricatura en un momento tenso. Lo raro se nota en detalles: sonrisa fija, ojos que no pestañean, cabeza ladeada, reflejo que no coincide.
- [ ] Los personajes "normales" se ven normales y el que asusta se ve distinto (luz, quietud, mirada).

**La imagen sigue la curva de tensión**
- [ ] Calma: planos abiertos, luz cálida, cámara quieta. Tensión: acercamiento lento, colores más fríos y oscuros, tomas más cortas.
- [ ] **Silencio visual:** en el silencio antes de un golpe, la imagen se queda quieta; el golpe trae el corte, el temblor o el destello.
- [ ] **Golpes visuales contados:** temblor y destello solo en las 3 o 4 revelaciones principales.
- [ ] **Color del miedo reservado:** un color (rojo por defecto) solo aparece con la amenaza; ningún personaje normal lo lleva puesto.

**Pistas y continuidad**
- [ ] **Siembra visual:** la pista del final se ve en el fondo antes (el espejo, el botón, el puesto vacío).
- [ ] Ropa, posiciones, luz, puertas y objetos iguales entre tomas; en un recuerdo no aparece lo que todavía no existía.
- [ ] **Punto de vista:** si la historia dice "tú", se ve desde tus ojos (tus manos, tu celular), nunca tu cara.

### 7.3 Hoja de contacto (antes del video completo)

Un fotograma por toma y uno en cada revelación, revisados contra las reglas.

- [ ] **Prueba en mudo:** solo con imagen y subtítulos, ¿se entiende la historia?
- [ ] **Prueba a ciegas:** solo con el audio, ¿da miedo?
- [ ] **Prueba de celular:** en tamaño pequeño lo importante se entiende en 1 segundo, está en el centro y no queda bajo los subtítulos (franja del 75 % al 85 % de la altura).
- [ ] **Primer fotograma:** ya muestra lo raro.

---

## Plantilla: Reporte del filtro

```
### Reporte del filtro
- Fase 1 (ideas): idea elegida y puntaje.
- Fase 3 (retención): qué se cortó o reescribió.
- Fase 4 (lógica): falla → corrección.
- Fase 5 (abogado del diablo): 3 comentarios críticos → cómo se resolvieron.
- Fase 6 (coordinación y producción): ajustes de sincronía, textos, voz, plataforma.
- Fase 7 (visual): reglas que fallaron en la hoja de contacto → corrección.
- Duración final: X s · Caracteres de voz: N.
```
