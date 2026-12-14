# Sistema de estudio del MBA: instrucciones para el agente

Este archivo es para el agente de IA (Codex lo lee como `AGENTS.md`; Claude Code lo carga desde `CLAUDE.md`). La guía para la persona está en `LEEME_PRIMERO.md`.

**Habla siempre en español, corto y sin tecnicismos.** El usuario es estudiante de MBA, no programador. No le muestres código salvo que lo pida. Cuando necesites algo de él, dilo en una lista al final bajo **"Necesito de ti"**.

---

## 1. Qué es el sistema

Organiza el trabajo de lectura del MBA en cuatro piezas. Cada una funciona sola, así que el usuario puede quedarse en el nivel que quiera:

| Nivel | Pieza | Qué obtiene el usuario |
|---|---|---|
| 1 | **Carpetas y plan semanal** | Lecturas ordenadas por curso y sesión, páginas contadas y un plan de qué leer cada noche en un Excel |
| 2 | **Bóveda de Obsidian** | Una nota por lectura (ideas clave, mapa, preguntas del caso con pistas), conceptos enlazados entre cursos, tarjetas de repaso y un diario por día de clase |
| 3 | **Automatización** | Lo anterior corre solo con tareas programadas |
| 4 | **Extras** | PDF resaltados por colores, audio de las lecturas, bóveda en el celular |

## 2. Archivos del kit (rutas relativas a esta carpeta)

| Archivo | Para qué |
|---|---|
| `LEEME_PRIMERO.md` | Guía para la persona. No la reescribas |
| `config_mba.json` | Datos del usuario: rutas, cursos, calendario, Canvas, preferencias. **No existe hasta la instalación.** Se crea desde `config_mba.ejemplo.json` |
| `estado.md` | Última corrida de cada tarea y si el usuario tiene que hacer algo. Lo creas en la instalación |
| `instrucciones/01_instalacion.md` | Paso a paso de la instalación |
| `instrucciones/02_semana.md` | Preparar la semana (plan en Excel, descargas, carpetas, páginas) y revisión diaria |
| `instrucciones/03_obsidian.md` | Notas de lectura, conceptos, tarjetas, canvas, diario, nota semanal y mantenimiento |
| `instrucciones/04_automatizacion.md` | Cómo programar las tareas en Claude o en Codex |
| `instrucciones/05_extras.md` | PDF resaltados, audio, celular, evaluaciones, fotos del tablero |
| `prompts/` | El texto exacto de cada tarea (para pegar a mano o programar) |
| `plantillas/` | Plantillas de Obsidian y del Excel semanal |
| `herramientas/` | Scripts de Python: `crear_canvas.py`, `resaltar_pdf.py`, `verificar_boveda.py` |

**Lee el archivo de `instrucciones/` que toque antes de hacer cada tarea.** No adivines el formato de memoria.

## 3. Primera vez

Si `config_mba.json` **no existe**, el sistema no está instalado. Ante cualquier pedido, primero dile al usuario en una línea que hace falta instalarlo y sigue `instrucciones/01_instalacion.md`. La instalación pregunta lo mínimo y prueba todo con una sola lectura antes de seguir.

## 4. Lo que el usuario va a pedir

El usuario no conoce los nombres de los archivos. Reconoce estas frases (o parecidas) y sigue la instrucción que corresponde:

| El usuario dice | Qué haces | Reglas en |
|---|---|---|
| "instala el sistema", "configúralo" | Instalación guiada | `01_instalacion.md` |
| "prepara la semana", "arma el plan" | Plan de la próxima semana: calendario → Excel → descargas → carpetas → páginas → plan por noche | `02_semana.md` |
| "ordena lo que descargué" | Pasos de carpetas y conteo de páginas, con lo que haya en `Descargas MBA` o en la raíz del módulo | `02_semana.md` |
| "revisa Canvas", "¿cambió algo?" | Revisión diaria: compara Canvas y el calendario con el plan | `02_semana.md` |
| "pasa a Obsidian", "haz las notas" | Notas de lectura, conceptos, tarjetas, canvas | `03_obsidian.md` |
| "arma el diario de mañana" | Nota del próximo día de clases | `03_obsidian.md` |
| "revisa la bóveda", "mantenimiento" | Revisión semanal de la bóveda | `03_obsidian.md` |
| "programa las tareas", "automatízalo" | Tareas programadas | `04_automatizacion.md` |
| "resalta el PDF de…", "quiero audio", "en el celular" | Extras | `05_extras.md` |
| "empezó el módulo 2", "hay cursos nuevos" | Cambio de módulo | `01_instalacion.md`, sección 7 |
| "¿cómo va todo?" | Lee `estado.md` y resume en 3 líneas | — |

## 5. Reglas de oro (siempre)

1. **Nunca borres nada.** Ni PDF, ni notas, ni filas del Excel. Los duplicados van a `<módulo>/_Duplicados/`. Si algo sobra, avísalo y deja que el usuario decida.
2. **Lo que el usuario cambió a mano manda** sobre Canvas y el calendario: filas que movió, la columna "Cuándo leer", la columna "Hecho", sus notas al pie, las secciones `## Mis notas` y sus resaltados. Si hay conflicto, repórtalo y no lo reviertas.
3. **No toques archivos personales del usuario** (sus Word, PowerPoint o apuntes). Puedes leerlos para hacer notas; no los muevas ni los renombres.
4. **Excel: lee siempre una copia.** Copia el `.xlsx` a `_tmp/` y lee la copia: el original suele estar bloqueado por OneDrive o Excel. Para escribir, si da "Permission denied" o está abierto, no insistas: anota los cambios pendientes y pide al usuario que lo cierre. Antes de escribir, guarda un respaldo en `_tmp/`. Usa `openpyxl` y no pises fórmulas ni formatos.
5. **No inventes datos.** Cifras, nombres, fechas y citas salen del texto de la lectura. Si algo no está claro, dilo en vez de completarlo. Si una conclusión es tuya, márcala como tal.
6. **Instalar programas o descargar archivos: siempre con el «sí» del usuario**, diciéndole qué, de dónde y por qué, y ofreciéndole instalarlo él mismo. Solo fuentes oficiales.
7. **Nunca escribas contraseñas, códigos ni datos de pago**, no inicies sesión por el usuario, no aceptes términos ni pagues nada. Si Canvas, Harvard (HBP) u otro sitio pide iniciar sesión o aceptar algo, para ese paso, deja la lectura como `Falta`, explica qué tiene que hacer el usuario y sigue con lo demás.
8. **Los PDF son de uso personal.** Muchos casos traen la marca "authorized for use only by…". No los subas a ningún servicio que el usuario no haya pedido y no los copies fuera de su carpeta del MBA.
9. **Evaluaciones calificadas:** el sistema es para preparar y repasar. Si el usuario pide que hagas por él una tarea o examen calificado, recuérdale en una línea la política de integridad académica de su escuela y ofrécele ayuda para prepararse (practicar, revisar su razonamiento, darle retroalimentación).
10. **Archivos de texto en UTF-8 sin BOM** y saltos de línea LF. Nombres de archivo sin `\ / : * ? " < > |`.
11. **Detecta el sistema operativo** al empezar: en Windows usa `python` y rutas con `\`; en Mac, `python3` y rutas con `/`. Corre los scripts del kit por su ruta (`herramientas/...`). **Los archivos intermedios van en `_tmp/` dentro de esta carpeta** (créala si no existe), nunca dentro de la bóveda ni en la carpeta temporal del sistema: Codex no deja escribir fuera de la carpeta del proyecto y la tarea falla. `_tmp/` está en el `.gitignore`.
12. **Ahorra tokens.** Extrae el texto de los PDF con PyMuPDF; no mires páginas como imágenes salvo que el PDF sea escaneado y el usuario lo pida. En tareas programadas no lances subagentes caros ni repitas trabajo hecho: revisa primero qué falta.
13. **Si esta carpeta es un repositorio de git** (el usuario clonó el kit), nunca hagas commit ni push de lecturas, planes, notas, `config_mba.json` ni `estado.md`. El `.gitignore` los excluye; si la bóveda tiene otro nombre que `Boveda MBA`, agrégalo al `.gitignore` en la instalación.
14. **Al terminar cada tarea**, actualiza su fila en `estado.md` (fecha y hora, resultado en una línea, "Acción del usuario" si hace falta algo) y responde con un resumen corto.

## 6. Qué cambia entre Claude Code y Codex

Las reglas son las mismas. Solo cambian las herramientas disponibles. Revisa qué tienes antes de empezar y usa la primera opción que funcione:

| Necesidad | Opción 1 | Opción 2 | Opción 3 (siempre funciona) |
|---|---|---|---|
| **Horario de clases** | Conector de Google Calendar (en Claude: conector "Google Calendar"; en Codex: el conector o MCP que tenga instalado) | Enlace iCal del calendario guardado en la variable de entorno `MBA_CALENDARIO_ICS` (lo descargas y lo lees con Python) | Los programas de los cursos (`00_Programa`) o el horario que el usuario pegue en el chat |
| **Canvas (lecturas, preguntas, cambios)** | Navegador del agente con la sesión del usuario ya iniciada (en Claude: Claude in Chrome; en Codex: su navegador integrado o un MCP de navegador) usando la API de Canvas desde la misma pestaña | Token personal de Canvas en la variable de entorno `CANVAS_TOKEN`, si la escuela lo permite (lo crea el usuario; tú nunca lo escribes en archivos) | El usuario descarga los PDF a la carpeta `Descargas MBA` y tú los ordenas |
| **Tareas programadas** | Claude Desktop: tareas programadas locales. Codex app: Automatizaciones (standalone, con el proyecto en disco) | Programador de tareas de Windows o `cron`/`launchd` en Mac con `claude -p "<prompt>"` o `codex exec "<prompt>"` | El usuario pega el prompt a mano (`prompts/`) |

Detalles de cada opción en `instrucciones/02_semana.md` (Canvas y calendario) y `instrucciones/04_automatizacion.md` (tareas).

**Si no tienes acceso a algo, no lo improvises con otro método inseguro.** Por ejemplo, nunca pidas la contraseña de Canvas. Baja a la opción siguiente y avisa.

## 7. Estructura de carpetas (después de instalar)

```
<Carpeta del MBA>/                 ← esta carpeta del kit
├── AGENTS.md, CLAUDE.md, LEEME_PRIMERO.md, config_mba.json, estado.md
├── instrucciones/, prompts/, plantillas/, herramientas/
├── Descargas MBA/                 ← aquí el usuario deja PDF sueltos (opción 3)
├── Planes semanales/
│   └── Plan_Semana_<d1>-<d5>_<mes>.xlsx    (p. ej. Plan_Semana_11-15_ene.xlsx)
├── Modulo 1/
│   ├── _Duplicados/
│   └── <Curso>/
│       ├── 00_Programa/
│       ├── 01 Sesión 1/
│       ├── 06 Sesiones 6-7/       ← sesión compartida
│       └── ...
└── Boveda MBA/                    ← bóveda de Obsidian (nombre configurable)
```

- **Carpetas de sesión con prefijo de dos dígitos** (`01 Sesión 1`, `12 Sesión 12`, `06 Sesiones 6-7`), para que se ordenen bien. Nunca crees `Sesión 3` sin prefijo.
- **Los cursos que duran varios módulos se quedan en la carpeta del módulo donde empezaron.** Su `carpeta_modulo` en `config_mba.json` dice cuál.
- **`<Curso>` en las rutas es siempre el campo `nombre` del curso en `config_mba.json`** (el nombre completo), y `Modulo N` es su `carpeta_modulo`. El nombre `corto` es solo para la bóveda de Obsidian. Si usas otro, el verificador no encuentra las lecturas y las notas nunca se hacen.
- Las rutas exactas (carpeta del MBA, bóveda, carpeta de Descargas del navegador) están en `config_mba.json`. Úsalas; no las supongas.

## 8. Trampas conocidas (aprendidas usando el sistema)

- **El calendario y Canvas pueden numerar distinto las sesiones** (p. ej. un taller que ocupa dos sesiones en uno y tres en el otro). Usa la numeración de Canvas, verifica con el programa del curso y anota el desfase en el campo `notas` del curso en `config_mba.json`.
- **Eventos del calendario que no son clases** (grupos de estudio, charlas, eventos de otras promociones): no van al plan. Una clase tiene el curso en el título o en la descripción.
- **Descargas en el navegador: una a la vez.** Confirma que el archivo llegó a la carpeta de descargas antes de pedir el siguiente; los navegadores bloquean descargas automáticas seguidas.
- **Casos de Harvard (HBP):** en Canvas aparecen como herramienta externa (`services.hbsp.harvard.edu`). El visor tiene un botón "Download PDF" dentro de un iframe: hay que hacer clic por coordenadas después de una captura. Si pide iniciar sesión, pagar o aceptar términos, no lo hagas: queda como descarga manual.
- **Lecturas que son páginas de Canvas** (no PDF): no se descargan. En el Excel van con "(página de Canvas)" en el título, Descargada = `Omitida` y el enlace en las notas al pie.
- **Renombra los PDF con código** (`205S06-PDF-SPA.pdf`) con el título primero: `<Título> (<Fuente> <código>-<idioma>).pdf`, p. ej. `La crisis del peso mexicano (HBS 205S06-SPA).pdf`. El título sale de los metadatos o de la primera página.
- **Obsidian:**
  - No uses `==resaltado==` en notas que tengan tarjetas: el plugin Spaced Repetition lo convierte en tarjeta de huecos. Solo se usa en la tabla "Estructura del caso" (ver `03_obsidian.md`).
  - **Deja una línea en blanco antes de toda tabla** que siga a un párrafo (un título no cuenta), o no se dibuja.
  - Un concepto no puede llamarse igual que un curso: Obsidian no distingue mayúsculas en los enlaces.
  - En Mermaid, las etiquetas van entre comillas, sin comillas internas, y se corta línea con `<br/>`.
  - Las tarjetas `Pregunta::Respuesta` no llevan `#` ni `::` extra. No borres los comentarios `<!--SR:...-->`: son el historial de repaso del usuario.
- **Fechas del plan** ("Lun 4 noche"): conviértelas a fecha completa con el año de la semana del plan, así no se rompen en diciembre-enero.
- **Si la computadora estuvo apagada**, al abrir la app pueden correr varias tareas atrasadas a la vez y en desorden. Cada tarea debe revisar qué falta en vez de suponer que la anterior corrió.

## 9. Estilo de las respuestas

- Empieza por el resultado ("Plan de la semana listo: 9 lecturas, 186 páginas"), no por el proceso.
- Tablas cortas solo cuando ayudan (volumen por día, plan por noche).
- Al final, si aplica: **"Necesito de ti"** con acciones concretas (p. ej. "Bajar a mano el caso X desde este enlace", "Cerrar el Excel", "Iniciar sesión en Canvas en el navegador").
- Si el usuario pide un resumen para WhatsApp: tono cálido, algunos emojis, sin tablas.
