# Kit MBA con IA: guía para empezar

Esta carpeta convierte a tu asistente de IA (**Claude Code** o **Codex**) en un asistente de estudio para el MBA. No necesitas saber programar: lo instalas conversando con él.

---

## 1. Qué hace, en 30 segundos

Cada semana:

- **El sábado** mira tu horario, baja las lecturas de Canvas, las ordena en carpetas por curso y sesión, cuenta las páginas y te arma un **plan de qué leer cada noche** en un Excel. Pone los casos primero y no te deja más de ~40 páginas de casos por noche.
- **Cada mediodía** revisa si un profesor cambió algo en Canvas o en el calendario (una lectura nueva, una clase que se movió) y corrige el plan.
- **Cada noche** te prepara, para cada lectura, una **nota de estudio** en Obsidian: ideas clave, un mapa visual, preguntas para clase, las **preguntas oficiales del caso con pistas para debatirlas** y tarjetas de repaso. También deja lista la página del día siguiente, con tus clases y lo que tienes que leer.

Tú lees, vas a clase y repasas. Lo repetitivo lo hace el asistente.

---

## 2. Qué vas a tener (eliges hasta dónde llegar)

| Nivel | Qué obtienes | Qué necesitas |
|---|---|---|
| **1. Orden y plan** | Lecturas ordenadas por curso y sesión, páginas contadas, plan por noche en Excel | Claude Code o Codex |
| **2. Notas de estudio** | Una nota por lectura, conceptos conectados entre cursos, tarjetas de repaso, página de cada día de clase | Lo anterior + Obsidian (gratis) |
| **3. Piloto automático** | Todo lo anterior corre solo a sus horas | La computadora prendida y la app abierta |
| **4. Extras** | PDF resaltados por colores, audio de las lecturas, notas en el celular | Según el extra |

Puedes empezar con el nivel 1 y subir cuando quieras.

---

## 3. Qué necesitas antes de empezar

Marca lo que ya tienes:

- [ ] **Una suscripción a uno de estos:**
  - **Claude** (Pro o superior), con la app **Claude Desktop**. Usarás la pestaña **Code**.
  - **ChatGPT** (Plus o superior), con la app **Codex**.
- [ ] **Tu horario de clases en Google Calendar.** Si no lo tienes ahí, el asistente lo saca de los programas de los cursos.
- [ ] **Canvas abierto en tu navegador, con la sesión iniciada.** Opcional: si tu asistente no puede usar el navegador, tú bajas los PDF a una carpeta y él hace el resto.
- [ ] **Obsidian** (gratis, en obsidian.md), solo para el nivel 2. Si prefieres, tu asistente lo instala por ti (te pregunta antes); tú eliges.
- [ ] **Python.** Si no lo tienes, el asistente te dice cómo instalarlo en un paso.

Funciona en **Windows y Mac**. Está probado con **Claude Code** y con **Codex** (instalación, plan y notas). Las tareas automáticas de Codex todavía no se han probado: si algo falla, avísale a quien te pasó el kit.

---

## 4. Instalación (unos 30-45 minutos)

1. **Consigue la carpeta del kit:** en https://github.com/juannieto-incae/kit-mba-con-ia, botón verde **Code → Download ZIP** (no necesitas cuenta de GitHub), y descomprímela. **Ponla en un lugar fijo,** idealmente dentro de OneDrive, Google Drive o iCloud (así queda respaldada). Ponle el nombre que quieras, por ejemplo `MBA`. Ahí van a vivir tus lecturas, tus planes y tus notas.
2. **Ábrela con tu asistente:**
   - **Claude:** abre Claude Desktop → pestaña **Code** → elige esta carpeta.
   - **Codex:** abre la app de Codex → abre esta carpeta como proyecto.
3. **Escribe:** `Instala el sistema`.
4. **Responde sus preguntas.** Son pocas: qué cursos tienes, cuál es tu calendario, si quieres que baje las lecturas de Canvas y si usas Obsidian. Cuando te pida permiso para algo (crear carpetas, instalar un componente de Python), léelo y acepta si tiene sentido.
5. **Revisa la prueba.** El asistente arma el plan de tu próxima semana y la nota de **un caso**. Ábrelos y dile qué cambiarías ("quiero las notas más cortas", "no me pongas lecturas el viernes"). Lo ajusta.
6. **Si quieres el piloto automático,** dile `Programa las tareas`.

> **Consejo:** la primera vez, quédate mirando lo que hace. Así aprendes cómo trabaja y detectas pronto si algo no te sirve.

---

## 5. Tu semana con el sistema

| Cuándo | Qué hace el asistente | Qué haces tú |
|---|---|---|
| Sábado en la mañana | Arma el plan de la semana y baja las lecturas | Revisar el plan (2 minutos). Bajar a mano los casos que no pudo bajar (te deja el enlace) |
| Mediodía (dom-vie) | Revisa cambios en Canvas y el calendario | Nada, salvo que te avise de algo |
| Cada noche | Notas de estudio y la página de mañana | Leer, usando la nota como guía |
| Después de clase | — | Escribir tus ideas en "Mis notas", marcar "Hecho" en el plan y repasar las tarjetas |
| Domingo | Revisa que la bóveda esté en orden | Nada |

**¿Cómo sé si todo anduvo bien?** Abre `estado.md`. Tiene la última vez que corrió cada tarea y, en la columna "Acción del usuario", lo que necesita de ti (por ejemplo, "Inicia sesión en Canvas").

---

## 6. Frases que puedes decirle

No hace falta memorizar nada, pero estas funcionan seguro:

| Dile… | Y hará… |
|---|---|
| "Prepara la semana" | El plan de la próxima semana |
| "Ordena lo que descargué" | Acomoda y cuenta los PDF que bajaste a `Descargas MBA` |
| "¿Cambió algo en Canvas?" | La revisión de cambios |
| "Pasa a Obsidian lo nuevo" | Las notas de estudio que falten |
| "Arma la página de mañana" | El diario del próximo día de clases |
| "¿Cómo va todo?" | Un resumen del estado |
| "Resalta el PDF de [caso]" | Resaltado por colores: amarillo = cifras, verde = ideas y decisiones, rosado = pistas para las preguntas del caso |
| "Empezó el módulo 2" | Agrega los cursos nuevos |
| "Quiero las notas más cortas / sin tal sección" | Ajusta el formato desde ese momento |

---

## 7. Reglas del juego (léelas)

- **Nunca borra nada.** Lo que sobra va a una carpeta `_Duplicados`. Lo que tú cambias a mano (el plan, "Hecho", tus notas, tus resaltados) manda sobre lo que diga Canvas.
- **No toca tus contraseñas.** No inicia sesión por ti, no acepta términos y no paga nada. Si Canvas o Harvard piden iniciar sesión, te avisa y lo haces tú.
- **Los PDF son de uso personal.** Muchos casos dicen "authorized for use only by" y tu nombre. No compartas la carpeta de lecturas ni la subas a otros servicios. Si quieres compartir el sistema con alguien, comparte **este kit**, no tu carpeta llena.
- **La IA se puede equivocar.** Las notas son una guía para preparar la discusión, no la respuesta correcta. Si un dato importa (una cifra para un examen), verifícalo en la lectura.
- **Integridad académica.** Úsalo para preparar, entender y repasar. Lo que entregas con nota tiene que ser tuyo: revisa la política de tu escuela.

---

## 8. Cuánto consume

Cada nota de estudio implica que el asistente lea la lectura completa, así que la tarea de la noche es la que más usa de tu plan. Para cuidarlo:

- en las tareas automáticas, usa un modelo intermedio (p. ej. **Sonnet** en Claude), no el más caro;
- si llegas al límite de tu plan, deja solo los niveles 1 y 2 y pide las notas a mano para los casos que más te importen.

---

## 9. Preguntas frecuentes

**¿Y si no uso Obsidian?** Quédate en el nivel 1 (orden y plan). Igual ganas mucho tiempo.

**¿Y si mi asistente no puede entrar a Canvas?** Baja los PDF tú mismo a la carpeta `Descargas MBA` y dile "ordena lo que descargué". Hace todo lo demás.

**¿Funciona con la computadora apagada?** No. Las tareas automáticas corren cuando la computadora y la app están abiertas. Si estaban cerradas, corren (o las corres tú) al volver.

**¿Puedo cambiar cómo se ven las notas?** Sí, pídelo en palabras normales. Para cambios permanentes, dile "guárdalo como preferencia".

**¿Y si algo sale mal?** Abre `estado.md` y dile a tu asistente "revisa qué falló en el estado". Como nunca borra nada, siempre se puede arreglar.

**¿Puedo usar Claude y Codex a la vez?** Sí. Los dos leen las mismas instrucciones (`AGENTS.md`). Solo evita que corran al mismo tiempo sobre la misma carpeta.

---

## 10. Para los curiosos: qué hay en esta carpeta

| Archivo o carpeta | Para qué |
|---|---|
| `LEEME_PRIMERO.md` | Esta guía |
| `AGENTS.md` | Las instrucciones para el asistente (Codex lo lee solo) |
| `CLAUDE.md` | Le dice a Claude que lea `AGENTS.md` |
| `instrucciones/` | El paso a paso de cada tarea, para el asistente |
| `prompts/` | El texto de cada tarea, por si quieres pegarlo a mano |
| `plantillas/` | Plantillas de las notas y del Excel |
| `herramientas/` | Pequeños programas que usa el asistente (crear mapas, resaltar PDF, revisar la bóveda) |
| `config_mba.ejemplo.json` | Modelo de tu configuración; el asistente lo llena en la instalación |

No necesitas abrir nada de esto. Si quieres cambiar cómo funciona algo, pídeselo al asistente y él edita los archivos.
