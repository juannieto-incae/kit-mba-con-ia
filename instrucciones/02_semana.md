# 02 · Preparar la semana y revisión diaria

Datos fijos en `config_mba.json`: rutas, cursos, calendario, Canvas y preferencias. `<base>` es la carpeta del MBA (campo `base`) y `<py>` es el Python (campo `python`).

---

## A. Preparar la semana (sábado, o cuando el usuario lo pida)

La semana objetivo es la **próxima semana de clases**: de lunes a viernes después de hoy. Si el usuario nombra otra, usa esa.

### Paso 1 · Clases de la semana

1. Lee las clases de esa semana según la fuente de `calendario.fuente`:
   - **Conector de Google Calendar:** los eventos del calendario `calendario.nombre`, de lunes a viernes (o sábado, si hay clases). Usa la zona horaria de `config_mba.json`.
   - **ICS:** descarga la URL de la variable de entorno `MBA_CALENDARIO_ICS` a `_tmp/` y lee los `VEVENT` con Python. Nunca escribas esa URL en un archivo: es privada.
   - **Manual:** usa los programas de `00_Programa/` y pide al usuario que confirme días y horas.
2. **Una clase** es un evento cuyo título o descripción trae el nombre de un curso de `config_mba.json`. Saca de él el curso, el número de sesión y la hora.
3. **Excluye** los eventos que contengan algo de `preferencias.excluir_eventos_que_contengan` (p. ej. "GRUPO") y los que no sean de un curso: charlas, eventos de otras promociones. Menciónalos al final como "otros eventos de la semana".
4. Si el calendario no tiene **ninguna clase** esa semana (receso, feriados), no crees el plan: responde "semana sin clases" y termina.
5. **Cursos nuevos** que no están en `config_mba.json`: sigue `01_instalacion.md`, sección 7, antes de seguir.

### Paso 2 · Excel de la semana

1. Nombre: `Planes semanales/Plan_Semana_<d1>-<d5>_<mes>.xlsx`, p. ej. `Plan_Semana_11-15_ene.xlsx`. Si la semana cruza de mes, pon el mes en cada extremo: `Plan_Semana_30_nov-4_dic.xlsx`.
2. **Si ya existe, úsalo.** Nunca lo reemplaces.
3. Si no existe, cópialo desde el plan de la semana anterior (conserva formato) o, si es el primero, desde `plantillas/Plan_Semana_plantilla.xlsx`. Tiene tres hojas:
   - **Semana**: una fila por lectura de cada clase. Columnas: Sem. · Día · Hora (`8:30 - 9:50`) · Curso · No. Sesión · Lectura · Tipo · Pág. · Anex. · Total (fórmula) · Descargada.
   - **Plan de lectura**: Cuándo leer · Para la clase del · Prioridad · Curso · Lectura · Pág. · Anex. · Total (fórmula) · Hecho.
   - **Todas las lecturas**: el listado de todo el módulo, por curso y sesión: Curso · No. Sesión · Tema · Lectura · Tipo · Pág. · Anex. · Total (fórmula) · Descargada. Se arma una vez desde los programas y se va completando.
4. Al copiar de la semana anterior: renombra la hoja Semana, cambia el título, sube en 1 la columna Sem., borra la hoja "Plan de lectura" (se rehace en el Paso 5) y deja en las notas al pie solo lo que sigue vigente.
5. Las lecturas de cada sesión salen de "Todas las lecturas" y de los programas (`00_Programa`). Si una sesión no tiene lectura, pon "Sin lectura asignada" con Descargada = `N/A`.
6. Tipo: `Caso`, `Nota Técnica`, `Artículo` o `Por confirmar` (se confirma al abrir el PDF).

### Paso 3 · Descargar las lecturas

Según `canvas.acceso`:

**Navegador (opción 1).** Usa el navegador del agente, donde el usuario ya inició sesión en Canvas. Si el navegador no está disponible o Canvas pide iniciar sesión, **no intentes entrar**: anótalo en "Necesito de ti" y sigue con lo que ya esté descargado.
1. Abre una pestaña nueva en `canvas.url` y consulta la API **desde esa misma pestaña** (usa la sesión del usuario) ejecutando JavaScript con `fetch`:
   - cursos: `/api/v1/courses?enrollment_state=active&per_page=50`;
   - módulos con ítems: `/api/v1/courses/<canvas_id>/modules?include[]=items&per_page=50`. Los módulos suelen llamarse "Sesión N".
2. Por cada lectura de la semana que todavía no esté en la carpeta del módulo (compara por título y por código del caso):
   - **Ítem `File`:** pide `/api/v1/courses/<id>/files/<content_id>` y descarga su `url`.
   - **Ítem `ExternalTool` hacia `services.hbsp.harvard.edu` (caso de Harvard):** abre el `html_url` del ítem. Si tiene `new_tab=true`, haz clic en "Cargar … en una ventana nueva" y trabaja en la pestaña nueva. El visor muestra "Download PDF" dentro de un iframe: toma una captura y haz clic por coordenadas. Baja la versión en español y, si existe, la inglesa. Si pide iniciar sesión, pagar o aceptar términos, no lo hagas: deja la lectura como `Falta` y lístala como **descarga manual** con su enlace.
   - **Ítem `Page` o `ExternalUrl` que es la lectura:** no se descarga. En el Excel: `<título> (página de Canvas)`, Descargada = `Omitida`, y el enlace (`html_url`) en las notas al pie.
   - **"Preguntas Caso …"** u otros ítems de `preferencias.omitir_en_plan`: no se descargan ni se listan como faltantes.
3. **Un archivo a la vez:** confirma que llegó a `descargas_navegador` antes de pedir el siguiente.
4. Mueve **solo los archivos que bajaste en esta corrida** de `descargas_navegador` a la raíz de la carpeta del módulo. Cierra las pestañas que abriste.

**Token (opción 2).** Igual que la opción 1, pero con Python y el encabezado `Authorization: Bearer $CANVAS_TOKEN`. Los casos de Harvard no se pueden bajar así: quedan como descarga manual.

**Manual (opción 3).** Lista para el usuario qué lecturas faltan, con su curso y sesión, y pídele que las baje a `Descargas MBA/`. Cuando estén, sigue con el Paso 4.

### Paso 4 · Ordenar, renombrar y contar páginas

1. Busca PDF sueltos en `Descargas MBA/` y en la raíz de la carpeta del módulo.
2. Identifica cada uno abriendo el PDF con PyMuPDF (título, código del caso, primera página) y crúzalo con el Excel y los programas.
3. **Renombra** los que llegan con un código adelante: `<Título> (<Fuente> <código>-<idioma>).pdf`. Fuente: `HBS`, `HBR`, el nombre de la escuela, etc. Idioma: `SPA`, `ENG`. El título sale de `doc.metadata['title']` o de la primera página. Quita los signos `¿ ? ¡ !` y los caracteres inválidos (`\ / : * " < > |`). Si la lectura no trae fuente ni código, el nombre es solo el título.
4. **Muévelo** a `<carpeta_modulo>/<nombre>/<NN> Sesión <N>/`, o a `<NN> Sesiones <A>-<B>/` si la lectura es de una sesión compartida. `<nombre>` es el nombre completo del curso en `config_mba.json`. Crea la carpeta si no existe. `NN` es el primer número de la sesión con dos dígitos.
   - Si hay versión en español y en inglés, las dos van a la misma carpeta.
   - Los duplicados (mismo contenido) van a `<carpeta_modulo>/_Duplicados/`. **Nunca borres.**
   - Si un archivo no corresponde a ninguna lectura, déjalo donde está y avísalo.
5. **Cuenta las páginas** de cada lectura (de la versión en español si hay dos):
   - **Pág.** = el cuerpo, con las preguntas del caso. No cuentan la portada, las páginas en blanco o que solo traen el aviso de derechos, las notas finales ni las referencias.
   - **Anex.** = páginas de anexos ("Anexo", "Exhibit", "Gráfico"). Una página de anexos que solo tiene imágenes sí cuenta: revísala con `page.get_images()`.
   - Si el Tipo estaba "Por confirmar" y es un caso, cámbialo a `Caso`.

### Paso 5 · Completar el Excel y armar el plan

1. Respaldo del Excel en `_tmp/`. Edita con `openpyxl` sin pisar fórmulas ni formatos. Si está bloqueado, no lo edites: anota los cambios en la respuesta.
2. **La columna Total ya trae fórmula en cada fila de la plantilla: nunca escribas en ella** (ni `None`). Llena las filas desde la 4 hacia abajo sin saltarte filas. En Semana y en "Todas las lecturas": llena Pág. y Anex. y la columna Descargada: `Sí`, `Falta` (relleno rojo claro), `N/A` u `Omitida`.
3. **Plan de lectura.** Si la hoja ya existe, **no la reemplaces**: agrega lo nuevo y actualiza páginas. Nunca cambies "Cuándo leer", "Hecho" ni el orden que puso el usuario. Si no existe, créala con estas reglas (de `preferencias`):
   - **Prioridad 1: casos, siempre** (relleno celeste). Prioridad 2: notas técnicas, si hay tiempo.
   - Cada lectura se lee **la noche anterior** a su clase. Las del lunes, el domingo.
   - Máximo `max_paginas_casos_por_noche` (~40) de casos por noche. Si un día se pasa, adelanta casos a noches más livianas y márcalos "1 Caso (adelanto)".
   - Las notas técnicas van a las noches con menos casos, siempre antes de su clase.
   - Las que faltan descargar entran con "(FALTA DESCARGAR)".
   - Usa las columnas de la plantilla. «Cuándo leer» y «Para la clase del» van como día corto y número (`Dom 10`, `Lun 11`); Prioridad, `1 Caso` o `2 Nota técnica`.
   - El resumen por noche va **debajo de la nota al pie (desde la fila 33)**, no en las filas de lecturas: fórmulas `SUMIFS` sobre «Cuándo leer» (páginas de casos / de notas / total).
4. Recomienda hojear los anexos y leer a fondo solo los que se necesiten.

### Paso 6 · Respuesta

1. Lo que se descargó y adónde se movió (tabla corta).
2. Volumen por día de clase: casos, notas y total de páginas.
3. El plan por noche.
4. **Necesito de ti:** primero las **descargas manuales** (enlace y noche en que toca leerla), después lo demás. Dile que, cuando las baje a `Descargas MBA/`, puede pedir "ordena lo que descargué".
5. Los conteos que son supuestos.
6. Actualiza `estado.md`, fila "Preparar semana".

---

## B. Revisión diaria (domingo a viernes, al mediodía)

Objetivo: detectar a tiempo lo que cambió en Canvas o en el calendario. **Esta tarea no crea notas de Obsidian** (eso es de la tarea de la noche).

1. **Alcance:** las clases desde mañana hasta el viernes de la semana siguiente, en los planes que ya existen. No crea planes nuevos.
2. **Calendario:** compara día, hora y número de sesión de cada clase con la hoja Semana.
3. **Canvas** (si hay acceso):
   - los módulos de cada curso, contra las lecturas del plan;
   - los archivos nuevos: `/api/v1/courses/<id>/files?sort=updated_at&order=desc`;
   - los anuncios desde ayer: `/api/v1/announcements?context_codes[]=course_<id>&start_date=<ayer>`.

   Busca lecturas nuevas, reemplazadas y cambios de fecha.
4. **Si hay diferencias:**
   - **Lectura nueva:** descárgala, renómbrala, muévela, cuenta páginas y agrégala al Excel y al plan (Pasos 3 a 5).
   - **Cambio de día u hora:** mueve la fila y reacomoda el plan con las mismas reglas. Agrega una nota fechada al pie.
   - **Conflicto con algo que cambió el usuario:** no lo reviertas; repórtalo.
5. **Obsidian, solo cambios de fecha:** si una clase cambió de fecha y su lectura ya tiene nota, corrige `fecha_clase`. Si existe el diario de la fecha vieja o de la nueva, corrige solo esa fila de "## Clases" y agrega en "## Pendientes": `- [ ] Cambio de fecha: <lectura> pasó del <fecha vieja> al <fecha nueva>`.
6. Si no cambió nada, responde en una línea. Actualiza `estado.md`, fila "Revisión diaria".
