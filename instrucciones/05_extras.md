# 05 · Extras (solo si el usuario los pide)

## 1. PDF resaltados por colores

Resalta en el mismo PDF lo más importante de cada lectura, con anotaciones reales que se ven en Acrobat, Edge, Vista Previa o cualquier lector de PDF. El script nunca borra los resaltados del usuario y salta las frases que él ya marcó.

- **Colores:** `dato` (amarillo) = cifras clave; `clave` (verde) = dilema, tesis, decisiones, ideas centrales; `pregunta` (rosado) = evidencia para una pregunta del caso (la `nota` dice cuál, p. ej. "P1: costos −30 %"). El color de `preferencias.color_reservado_usuario` (por defecto, celeste o azul) es del usuario: no lo uses.
- **Cantidad:** unos 25-35 resaltados en un caso de 15-20 páginas, 20-28 en una nota técnica, menos si es corta. Cada uno de una a tres líneas, nunca párrafos enteros. Cada uno con una `nota` corta en español. No marques portada, derechos, notas al pie ni tablas de números sueltos.
- **Cómo:**
  1. Extrae el texto por página con PyMuPDF: `" ".join(w[4] for w in page.get_text("words", sort=True))`, que es lo que compara el script.
  2. Escribe la spec en `herramientas/resaltados/<Abrev>-S<N> <Nombre corto>.json` (formato en el encabezado de `herramientas/resaltar_pdf.py`).
  3. Corre `<py> herramientas/resaltar_pdf.py <spec> --prueba`, corrige cada `NO ENCONTRADO` copiando el texto tal como sale de PyMuPDF y, con 0 fallos, córrelo sin `--prueba`.
  4. Si dice `BLOQUEADO` (el PDF está abierto), deja la spec: `<py> herramientas/resaltar_pdf.py --pendientes` la aplica en la próxima corrida.
  5. En la nota de Obsidian, antes de `**Curso:**`: `**PDF resaltado (IA):** 🟨 datos y cifras · 🟩 dilema, ideas y decisiones · 🩷 pistas para las preguntas del caso`.
- Para hacerlo siempre, pon `preferencias.resaltar_pdf: true`: la tarea de la noche lo hace después del Paso 3 de `03_obsidian.md`, con `--faltan` para encontrar lo pendiente.
- No se resaltan páginas web, plantillas sin texto ni PDF escaneados (sin capa de texto). No les hagas OCR: dilo.

## 2. Audio de las lecturas

Para escuchar las lecturas (en el carro, en el gimnasio), el usuario puede subir el PDF a una app de lectura en voz alta (p. ej. ElevenReader, Speechify o la lectura en voz alta de Edge o del celular).
- Lo más simple: subir el PDF tal cual. No lo subas tú salvo que el usuario lo pida y la app tenga sesión iniciada en el navegador del agente.
- Si la voz lee encabezados, pies de página y números de página, se puede generar un TXT limpio del cuerpo. **Es avanzado:** un extractor que funcione con todos los PDF requiere ajuste y pruebas. Si el usuario lo pide, hazlo para una lectura, muéstrale el resultado y no lo automatices sin su visto bueno. Guarda los TXT en una subcarpeta `Audio/` dentro de la carpeta de la sesión, con el título de la lectura en la primera línea.

## 3. La bóveda en el celular

Opciones, de la más simple a la más técnica:
1. **Obsidian Sync** (pago, oficial): lo activa el usuario en Obsidian.
2. **La carpeta del MBA ya está en OneDrive, Google Drive o iCloud:** en iPhone, iCloud funciona con Obsidian; en Android, se puede usar una app de sincronización de carpetas.
3. **Git** (repositorio privado en GitHub): para usuarios técnicos. Si lo pide, guarda el historial fuera de la carpeta de OneDrive para que no se corrompa, y corre la sincronización al empezar y al terminar cada tarea que toque la bóveda. Nunca uses `--force` ni resuelvas conflictos sin preguntar.

## 4. Evaluaciones

Una nota `00 Inicio/Evaluaciones.md` con la lista en el frontmatter (`evaluaciones:` con `fecha`, `hora`, `curso`, `evaluacion`, `peso`, `cubre`), y en `Inicio.md` una tabla de Dataview con las próximas y los días que faltan. Fuentes: los programas, Canvas y el calendario. Para estudiar: practicar el razonamiento con los datos a la vista, no memorizar cifras.

## 5. Fotos del tablero o de las diapositivas

Cuando el usuario mande fotos de la pizarra o de diapositivas de una clase: guarda la foto en `Adjuntos/`, transcríbela en la nota del caso o en el diario del día (sección `## Tablero de clase`, con la imagen embebida `![[foto.jpg]]` y la transcripción ordenada) y enlaza los conceptos. Marca como "(ilegible)" lo que no se lea; no lo inventes.

## 6. Análisis al estilo de un profesor

Si un curso tiene un método propio (p. ej. un marco que el profesor repite en clase), créale una nota en `01 Cursos/<Curso>/Cómo piensa el profesor.md` a partir de los apuntes del usuario, y úsala para las "Posturas para debatir" de las preguntas de los casos de ese curso.
