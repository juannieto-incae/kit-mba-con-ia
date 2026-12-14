# 03 · Obsidian: notas, conceptos, tarjetas, canvas y diario

`<boveda>` = `<base>/<boveda>` de `config_mba.json`. `<py>` = campo `python`.

## Reglas de la bóveda

- **Fuera de la bóveda solo se lee.** Aquí no se mueven ni renombran PDF (eso es de `02_semana.md`).
- **Dentro de la bóveda no borres notas** ni toques lo del usuario: las secciones `## Mis notas`, el texto que escribió en el diario, el campo `estado` de notas que ya existen (salvo pasar de `pendiente` a `leída` cuando marcó Hecho = Sí en el plan) y los comentarios `<!--SR:...-->` de las tarjetas.
- Español, UTF-8 sin BOM, LF.
- **Tarjetas, un mazo por curso.** Cada concepto, caso, nota técnica y artículo lleva `## Tarjetas`.
  - La primera línea de esa sección es la etiqueta del mazo: `#flashcards/<slug>` (`slug` del curso en `config_mba.json`). Si la nota es de varios cursos, pon todas las etiquetas en esa línea, separadas por espacio. Nunca `#flashcards` solo.
  - Cada tarjeta es una línea `Pregunta::Respuesta`. No escribas `::` en ningún otro lugar de la nota, ni `#` dentro de una tarjeta.
  - **Excepción, tarjetas de varias líneas** (preguntas del caso): la pregunta, una línea que solo tiene `?` y la respuesta. La tarjeta termina en la primera línea en blanco: no dejes líneas en blanco dentro, y deja una entre tarjetas.
- No uses `==resaltado==` salvo en la tabla "Estructura del caso" (punto 2b).
- Línea en blanco antes de toda tabla.
- Enlaces a PDF fuera de la bóveda: `[Lectura](<file:///ruta absoluta sin codificar>)`. En el frontmatter, el campo `pdf` va codificado: `"file:///" + urllib.parse.quote(ruta.replace("\\","/"), safe="/:")`.

## A. Notas nuevas (tarea de la noche, o "pasa a Obsidian")

### Paso 1 · ¿Qué falta?

1. Corre `<py> herramientas/verificar_boveda.py --pendientes`. Lista los PDF de las carpetas de sesión que ninguna nota enlaza todavía (campo `pdf`) y los `.docx` de apuntes sin nota.
2. Si dice `PENDIENTES: 0`, revisa solo si aparecieron en Canvas las preguntas oficiales de casos con `preguntas_caso: propias` y clase de hoy en adelante (punto 3.7). Si no hay nada, responde "Obsidian al día" y pasa a la parte B.
3. Para cada PDF, saca del Excel (siempre una copia) el curso, la sesión, `fecha_clase` (respetando los cambios de las notas al pie), el tipo y si ya se leyó (Hecho).
4. Si el mismo texto está en español y en inglés, haz **una sola** nota, de la versión en español, y enlaza la otra en el cuerpo como `[Versión en inglés](<file:///…>)`.
5. **Orden:** primero las clases más próximas; dentro de la misma clase, los casos antes que las notas técnicas. Si no alcanzas a hacer todo, lista lo que quedó: la próxima corrida lo toma.

### Paso 2 · Antes de escribir

1. Si ya hay notas en la bóveda, **lee una del mismo tipo** para copiar el estilo. Si no, usa `99 Plantillas/Lectura.md`.
2. Lista `03 Conceptos/` y `02 Lecturas/` para reutilizar lo que existe y no crear duplicados ni sinónimos.
3. Extrae el texto **completo** con PyMuPDF (`import pymupdf`) a `_tmp/` y léelo entero. Los `.docx` se leen con `python-docx`. No inventes datos.
4. **En los casos, junta las preguntas oficiales**, en este orden:
   1. **Canvas** (si hay acceso): en el módulo de la sesión, las páginas (`/api/v1/courses/<id>/pages/<page_url>`) tipo "Preguntas Caso X" o la página de la sesión con una sección "Preguntas", y las tareas (`/assignments`) de esa sesión. Si viene la versión en inglés debajo, usa la española.
   2. **El texto del caso:** una sección al final ("Preguntas para discusión", "Preguntas guía").
   3. **Un documento del usuario** con las preguntas: toma solo las preguntas. Sus respuestas son suyas: enlaza el archivo, no las copies.
   4. **Si no hay oficiales:** escribe 3 a 5 propias y márcalas como propias.

   Anota la fuente en el campo `preguntas_caso`: `canvas`, `texto`, `docx`, `propias` o `mixta`.

### Paso 3 · Nota de lectura (`02 Lecturas/<Título>.md`)

**Nombre:** el título de la lectura en el idioma del PDF, sin caracteres inválidos. Los títulos en otro idioma y los nombres cortos van en `aliases`.

**Frontmatter:**

| Campo | Valor |
|---|---|
| `tipo` | `caso`, `nota técnica` o `artículo` |
| `curso` | `"[[<Curso corto>]]"` |
| `sesión` | número |
| `fecha_clase` | `AAAA-MM-DD` |
| `pdf` | URI codificada (ver reglas) |
| `estado` | `pendiente`, o `leída` si Hecho = Sí |
| `notas_tecnicas` | en casos: lista de `"[[...]]"` |
| `casos` | en notas técnicas: lista de `"[[...]]"` |
| `canvas` | en casos: `"[[Canvas - <nombre corto del caso>.canvas]]"`, p. ej. `Canvas - Cafetal Andino.canvas` (el del caso, **no** el del curso) |
| `preguntas_caso` | en casos: la fuente |
| `aliases` | otros títulos y nombres cortos |
| `tags` | `lectura` y además `caso` o `nota-tecnica` |

**Cuerpo:**
1. Una línea `>` con el tipo, los autores, la fuente y el código, el curso, la sesión, el tema y la fecha.
2. Enlaces: `**PDF:** [Lectura](<file:///…>)`, el curso y las notas técnicas o los casos.
   - **2b. Solo en casos, si `preferencias.seccion_analisis_de_casos` es `true`**, antes de `## Ideas clave`:
     - `## Protagonista`: nombre, cargo y organización (1 a 3 líneas).
     - `## Dilema`: la decisión, cuándo y la tensión central.
     - `## Actores`: tabla `Actor | Rol en el caso`, con nombres. Incluye grupos que pesan (clientes, reguladores, competidores).
     - `## Estructura del caso`: tabla `Sección | Qué información trae | Relevancia para el dilema`, en el orden del caso, con los títulos tal como vienen en el PDF. Antes de la tabla, la línea `==Resaltado==: las secciones que, a mi juicio, más pesan para resolver el dilema.` y una línea en blanco. Marca con `==texto==` la Sección y la Relevancia de las 2 a 4 filas que más ayudan a **resolver** el dilema.
     - Si un dato no está en el texto, dilo en vez de inventarlo.
3. `## Ideas clave`: 5 a 8 viñetas concretas, con datos.
4. `## Mapa`: un bloque ```` ```mermaid ```` con los `classDef` de la plantilla. Etiquetas entre comillas, sin comillas internas, `<br/>` para cortar línea, número par de `"` en cada línea.
5. `## Conceptos`: viñetas `[[Concepto]] — cómo aparece en esta lectura`.
6. `## Preguntas para clase`: 3 a 5 preguntas.
7. `## Tarjetas`: la etiqueta del mazo y 3 a 5 tarjetas sobre la lectura (no repitas las de sus conceptos).
   - Notas técnicas: tesis, autores, marcos, listas, datos y ejemplos.
   - Casos: la decisión, las cifras clave, cómo se aplican los conceptos y la lección.
   - **En casos, además, `### Preguntas del caso`** al final, con **una tarjeta de varias líneas por pregunta oficial**:
     - Debajo del título: `> Fuente: …` y "Las respuestas son pistas para preparar la discusión, no la respuesta correcta." Luego una línea en blanco.
     - Pregunta: `<Caso corto> (<fuente corta>): <pregunta tal como viene>`.
     - Una línea con solo `?`.
     - **Respuesta, nunca única ni absoluta**, en viñetas sin líneas en blanco:
       - `- **Pistas del caso:**` 2 a 4 hechos o cifras que sirven para responder.
       - `- **Lentes:**` qué nota técnica o concepto ayuda y cómo, con `[[enlaces]]`.
       - `- **Posturas para debatir:**` y debajo, con 4 espacios, 2 o 3 respuestas defendibles, cada una con su argumento y su "Punto débil:".
       - `- **Para decidir:**` el criterio que inclina la balanza.
     - Si después aparecen preguntas oficiales en una nota con preguntas propias: agrega las oficiales, no borres las propias (tienen historial de repaso) y cambia `preguntas_caso` a `mixta`.
8. `## Mis notas`: vacía.

**Enlaces caso ↔ nota técnica:** un caso enlaza las notas técnicas de su sesión (si no hay, las de sesiones anteriores del curso, y lo dices) y los puentes de otros cursos que apliquen. Después agrega el caso a `casos:` de cada nota técnica enlazada; no toques nada más de esas notas.

### Paso 4 · Conceptos (`03 Conceptos/`)

- **Si ya existe:** agrega una viñeta en `## Lecturas que lo usan` (`- [[Lectura]] — cómo lo usa`). Si el curso es nuevo para el concepto, súmalo a `cursos:` y su etiqueta a la línea de `## Tarjetas`.
- **Si no existe**, créalo desde `99 Plantillas/Concepto.md`: definición de 2 a 3 líneas, `## Lecturas que lo usan`, `## Relacionados` y `## Tarjetas` con 1 o 2 tarjetas.
- **Pocos y útiles:** 2 a 5 por lectura como máximo. Busca sinónimos antes de crear uno. Un concepto no se llama igual que un curso ("Valor creado", no "Creación de valor").

### Paso 5 · Canvas (solo casos)

1. Escribe un spec JSON en `_tmp/` con `"archivo": "Canvas - <nombre corto del caso>.canvas"` (el mismo del campo `canvas` de la nota), con el formato del encabezado de `herramientas/crear_canvas.py`: las notas técnicas, 4 a 6 filas concepto → evidencia del caso (con cifras), la decisión del protagonista, 3 o 4 preguntas guía y el caso.
2. Corre `<py> herramientas/crear_canvas.py <spec.json>`. No sobrescribe un canvas existente. Si dice ERROR, corrige el spec.

### Paso 6 · Apuntes del usuario (`.docx`)

- **Apuntes de clase:** `01 Cursos/<Curso>/Apuntes <Abrev> S<N> - <tema>.md`, con `tipo: apuntes`, `curso`, `sesión`, `fecha_clase`, `tags: [apuntes]`. Una línea `>` "Mis apuntes de clase" con `[docx original](<file:///…>)` (así el verificador sabe que ya tiene nota). Ordena el contenido **conservando sus palabras**, enlaza las lecturas y los conceptos. No corrijas sus opiniones.
- **Reflexiones personales** (valores, autoevaluaciones): una sección nueva en `01 Cursos/<Curso>/Mi perfil.md`, con el enlace al archivo.

### Paso 7 · Conectar

1. **Nota del curso** (`01 Cursos/<Corto>/<Corto>.md`), en `## Mapa del curso`: la fila de la sesión con los `[[enlaces]]` y el canvas. Si no hay fila, agrégala. Una sesión sin lectura lleva «Sin lectura asignada» y «—» en Canvas. En el encabezado de la nota quita «Profesor» si no lo sabes.
2. **`00 Inicio/Mapa de ideas del Modulo N.md`:** si la lectura conecta con otro curso, agrega una viñeta concreta en el hilo que corresponda (p. ej. "Caso A ↔ Caso B: marca propia").
3. **`00 Inicio/Inicio.md`:** agrega el canvas nuevo a la línea "Canvas de casos", bajo su curso.
4. **Diario de esa fecha, si ya existe:** en la tabla de clases, cambia el título en texto plano por `[[Nota]]` y pon el canvas. En "Conceptos del día", agrega los conceptos.

### Paso 8 · Verificar

1. `<py> herramientas/verificar_boveda.py` debe terminar en `RESULTADO: OK`. Si no, corrige lo que causaste en esta corrida y repite.
2. Las lecturas con Hecho = Sí en el plan pasan de `estado: pendiente` a `leída`. Nunca bajes un estado ni toques `repasada`.

---

## B. Diario del próximo día de clases (cada noche)

1. El próximo día de clases es la primera fecha después de hoy que tiene clases en los planes (salta fines de semana, feriados y recesos). Si no hay ninguno en los próximos 10 días, no crees diario y dilo.
2. Ruta: `05 Diario/Semana <lunes>/<AAAA-MM-DD>.md`, donde `<lunes>` es la fecha del lunes de esa semana en formato `AAAA-MM-DD` (p. ej. `05 Diario/Semana 2027-01-11/2027-01-12.md`). **Si ya existe, no lo toques.**
3. Créalo desde `99 Plantillas/Clase del día.md`:
   - Frontmatter: `tipo: diario`, `fecha`, `tags: [diario]`.
   - Título `# Clases del <día de la semana> <D> de <mes> de <AAAA>`, en español (p. ej. `# Clases del lunes 11 de enero de 2027`).
   - Línea `[[Inicio]] · Plan: [Plan semana …](<file:///…xlsx>)`.
   - `## Clases`: tabla `Hora | Curso | Sesión | Lecturas | Canvas`, una fila por clase. Lecturas con `[[Nota]]` si existe, "(caso)" / "(nota)", y "—" si no hay.
   - `## Lecturas de hoy`: el bloque de Dataview de la plantilla, sin cambios.
   - `## Notas de clase`: un `### <Curso> · <caso> (<hora>)` y un `-` por clase.
   - `## Para repasar`: "Conceptos del día:" con los `[[conceptos]]` de las lecturas del día, y `- [ ] Repasar tarjetas: ` con los mazos del día entre comillas invertidas y sin `#` (`` `flashcards/<slug>` ``).
   - `## Pendientes`: `- [ ] Pasar a estado: repasada las lecturas de hoy después de clase`, una tarea por lectura del día que siga `pendiente` y "- [ ] Esta noche: leer <lectura> (<curso>, para <clase>)" por cada lectura del plan para esa noche.

## C. Nota semanal (sábados, opcional)

`06 Semanas/Semana <lunes>.md`, con `semana_inicio` y `semana_fin` en el frontmatter, una tabla por día (clases y lecturas, enlazadas a sus notas si existen), el plan por noche y una sección `## Mis notas` vacía. Si ya existe, no la sobrescribas.

## D. Mantenimiento (domingo)

1. Corre `<py> herramientas/verificar_boveda.py --mantenimiento`.
2. **Corrige solo lo seguro:** enlaces que difieren de un archivo único solo en tildes o mayúsculas (`--corregir-enlaces`, que conserva el alias), y lecturas `pendiente` cuya clase ya pasó y el plan dice Hecho = Sí.
3. Lo demás (enlaces rotos sin coincidencia única, canvas con ids duplicados, conceptos huérfanos) **se reporta, no se arregla**.
4. Escribe el reporte en `00 Inicio/Mantenimiento.md`: fecha, conteos (lecturas, conceptos, canvas, tarjetas por mazo), correcciones hechas ("antes → después") y lo que necesita al usuario.

## Respuesta

Sección corta **"Obsidian"**: notas creadas (curso, sesión, canvas), conceptos nuevos y actualizados, tarjetas por mazo (y cuántas son preguntas del caso y de qué fuente), conexiones entre cursos, apuntes, resultado del verificador y pendientes con motivo. Si no había nada: "Obsidian al día". Actualiza `estado.md`, fila "Obsidian (noche)" o "Mantenimiento".
