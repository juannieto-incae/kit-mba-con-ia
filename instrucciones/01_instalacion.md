# 01 · Instalación guiada

Objetivo: dejar el sistema funcionando con **una lectura de prueba** en menos de una hora, preguntando lo mínimo. Avanza nivel por nivel y pregunta antes de pasar al siguiente: el usuario puede quedarse en el nivel 1 o 2.

Habla en español, sin tecnicismos. Haz **una pregunta a la vez** si el usuario parece perdido; si va rápido, junta varias.

## 1. Revisar el equipo (sin preguntar)

1. Sistema operativo y carpeta actual. Esta carpeta (la del kit) será la carpeta del MBA.
   - Si está dentro de OneDrive, Google Drive o iCloud, perfecto (respaldo automático).
   - Si está en Descargas o en el Escritorio, sugiere moverla a un lugar fijo antes de seguir.
2. Python 3.10 o más nuevo: `python --version` (Windows) o `python3 --version` (Mac).
   - Si no está, ofrécele dos opciones y que elija él: **A.** lo instalas tú, con su «sí» (Windows: `winget install --id Python.Python.3.12 -e`; Mac: `brew install python`; si falla, pasa a B), o **B.** lo instala él (Windows: Microsoft Store, «Python 3.12»; Mac: python.org).
3. Paquetes: `pymupdf`, `openpyxl`, `python-docx`. Si faltan, pide permiso y corre `<python> -m pip install --user pymupdf openpyxl python-docx`.
4. Qué herramientas tienes (ver `AGENTS.md`, sección 6):
   - ¿Conector de Google Calendar?
   - ¿Navegador con la sesión del usuario (Claude in Chrome, navegador de Codex o MCP de navegador)?
   - ¿Tareas programadas o Automatizaciones?

   Anota lo que encontraste; lo usarás en los pasos siguientes.

## 2. Preguntas al usuario (lo mínimo)

1. "¿En qué módulo vas y qué cursos tienes?" Si hay conector de calendario o acceso a Canvas, **no preguntes**: búscalos tú y pide que confirme la lista.
2. "¿Cómo se llama el calendario donde están tus clases?" Con el conector, lista los calendarios y propón el que tenga eventos de clases (título con el nombre del curso y sesión). Sin conector, ofrece las opciones 2 y 3 de la tabla de `AGENTS.md`.
3. "¿Quieres que baje las lecturas de Canvas por ti o prefieres bajarlas tú a la carpeta `Descargas MBA`?" Explica en una línea qué necesita cada opción (navegador abierto con la sesión iniciada, o nada).
4. "¿Usas Obsidian?" Si no, explica en dos líneas qué es (una app gratis de notas enlazadas, los archivos quedan en tu computadora) y si quiere el nivel 2.
5. **Si no hay calendario ni programas** (modo manual): pide, curso por curso, los días y horas de clase de la próxima semana, el número de sesión y sus lecturas. El usuario puede pegar el programa del curso o mandar una foto; no le pidas que escriba una tabla.
6. Preferencias del plan (ofrece los valores por defecto y que diga "ok"): máximo ~40 páginas de casos por noche, cada lectura la noche anterior a su clase (las del lunes, el domingo), casos primero y notas técnicas si hay tiempo.

## 3. Nivel 1 · Carpetas y plan semanal

1. Copia `config_mba.ejemplo.json` como `config_mba.json` y llénalo. Borra los campos que no apliquen (p. ej., en modo manual, `canvas_id` y el `id` del calendario); no dejes valores entre `< >`. Escríbelo tú con Python (`json.dump`), así las rutas de Windows quedan bien escapadas; el usuario no tiene que editarlo a mano.
   - `slug` de cada curso: el nombre corto en minúsculas, sin tildes, con guiones.
   - `canvas_id`: con acceso a Canvas, de `/api/v1/courses?enrollment_state=active`.
2. Crea `Descargas MBA/`, `Planes semanales/`, `<Modulo N>/_Duplicados/` y, por curso, `<carpeta_modulo>/<nombre>/00_Programa/`, donde `<nombre>` es el **nombre completo** del curso en `config_mba.json` (no el `corto`).
3. Pide al usuario (o baja de Canvas) el programa de cada curso a `00_Programa/`. Es lo que dice qué lectura va en cada sesión.
4. Crea `estado.md`:

   ```markdown
   # Estado del sistema

   | Tarea | Última corrida | Resultado | Acción del usuario |
   |---|---|---|---|
   | Preparar semana | — | — | — |
   | Revisión diaria | — | — | — |
   | Obsidian (noche) | — | — | — |
   | Mantenimiento | — | — | — |
   ```

5. **Prueba:** corre `instrucciones/02_semana.md` para la próxima semana de clases. Muéstrale al usuario el plan por noche y abre con él el Excel. Pregunta si el formato le sirve antes de seguir.

## 4. Nivel 2 · Obsidian

1. **Obsidian: ofrécele dos opciones y deja que elija él, siempre.** Nunca instales nada sin su «sí» de esta conversación.
   - **A. Instálalo tú.** Dile qué vas a instalar (Obsidian, gratis, de la fuente oficial) y espera su «sí». Windows: `winget install --id Obsidian.Obsidian -e` (si pide permiso de administrador, díselo). Mac: `brew install --cask obsidian` si tiene Homebrew. Si el comando no existe o falla, no insistas: pasa a la opción B. Al terminar, comprueba que quedó instalado y dile cuál es la versión.
   - **B. Lo instala él.** Dile que entre a obsidian.md, descargue la versión de su sistema y la instale (2 minutos). Espera a que te diga que ya.
   - Si ya lo tiene, sigue.
2. Crea la bóveda en `<base>/<boveda>/` con estas carpetas:

   ```
   00 Inicio/  01 Cursos/  02 Lecturas/  03 Conceptos/  04 Mapas/  05 Diario/  06 Semanas/  99 Plantillas/  Adjuntos/
   ```

3. Copia a `99 Plantillas/` los archivos de `plantillas/obsidian/` (`Lectura.md`, `Concepto.md`, `Clase del día.md`, `Curso.md`).
4. Crea:
   - `00 Inicio/Inicio.md` desde `plantillas/obsidian/Inicio.md` (panel con consultas de Dataview). Cambia `[[CURSO 1]]`… por los nombres `corto` de los cursos y `Modulo 1` por el módulo actual.
   - una nota por curso, `01 Cursos/<Corto>/<Corto>.md`, desde `Curso.md`, con su mapa de sesiones según el programa;
   - `00 Inicio/Mapa de ideas del Modulo N.md`: hilos que conectan los cursos (empieza con 3 o 4 según los cursos);
   - `00 Inicio/Mantenimiento.md` con una línea: "Aquí se escribe el reporte del mantenimiento semanal."
5. Crea `.obsidian/app.json` con `{"newFileFolderPath": "02 Lecturas", "newFileLocation": "folder", "attachmentFolderPath": "Adjuntos"}` y `.obsidian/community-plugins.json` con `["dataview", "obsidian-spaced-repetition"]`.
6. **Plugins: ofrécele otra vez las dos opciones y que elija.**
   - **A. Los dejas instalados tú.** Dile de dónde vienen (los repositorios oficiales de sus autores en GitHub) y espera su «sí». Para cada uno, crea `<boveda>/.obsidian/plugins/<id>/` y descarga **de a un archivo** `main.js`, `manifest.json` y `styles.css` desde `https://github.com/<repo>/releases/latest/download/<archivo>`:
     - `dataview` → `blacksmithgu/obsidian-dataview`
     - `obsidian-spaced-repetition` → `st3v3nmw/obsidian-spaced-repetition`

     Comprueba que cada `manifest.json` tenga el `id` de su carpeta. Aun así, él tiene que **activar los plugins de la comunidad** (ver abajo): es un ajuste de seguridad de Obsidian y no lo toques tú.
   - **B. Los instala él**, desde Obsidian: Configuración → Plugins de la comunidad → Activar → Explorar → instalar y activar **Dataview** y **Spaced Repetition**.
   - Opcionales, solo si los pide: **Excalidraw** (dibujar) y **Tasks** (pendientes).
7. Lo que sí o sí hace él en Obsidian (no puedes hacerlo tú):
   1. Abrir Obsidian → «Abrir carpeta como bóveda» → elegir `<boveda>`.
   2. Si elegiste la opción A de plugins: Configuración → Plugins de la comunidad → **Activar plugins de la comunidad** (quitar el modo restringido) y encender Dataview y Spaced Repetition en la lista.
   3. Abrir la nota `Inicio`.
8. **Prueba:** elige con el usuario **un caso** de la próxima semana y haz su nota completa con `03_obsidian.md` (nota, 2 a 5 conceptos, tarjetas, canvas). Corre `herramientas/verificar_boveda.py`. Pídele que la abra y diga si el nivel de detalle le sirve. Ajusta las preferencias en `config_mba.json` (p. ej. `seccion_analisis_de_casos: false` si la quiere más corta).

## 5. Nivel 3 · Automatización

Sigue `instrucciones/04_automatizacion.md`. Antes de programar nada, corre cada tarea una vez a mano con el usuario mirando.

## 6. Nivel 4 · Extras

Solo si el usuario los pide. Ver `instrucciones/05_extras.md`.

## 7. Cambio de módulo

Cuando el calendario o Canvas traen cursos que no están en `config_mba.json`:
1. Crea la carpeta `Modulo N` con su `_Duplicados/`.
2. Agrega cada curso nuevo a `config_mba.json` (todos los campos) y actualiza `modulo_actual`.
3. Los cursos que siguen del módulo anterior **no se mudan**: conservan su `carpeta_modulo`.
4. En Obsidian: nota del curso, enlace en `Inicio.md` y `Mapa de ideas del Modulo N.md`.
5. En receso (semanas sin clases), las tareas terminan sin hacer nada y lo dicen en una línea.

## 8. Al terminar la instalación

Resume al usuario, sin tecnicismos:
- qué quedó listo (niveles);
- qué frases puede decirte (tabla de `AGENTS.md`, sección 4, en lenguaje simple);
- qué tiene que hacer él cada semana (normalmente: nada, o bajar a mano los casos que Canvas no deja bajar);
- dónde mirar si algo falla: `estado.md`.
