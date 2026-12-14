# 04 · Automatización (tareas programadas)

**Antes de programar nada, corre cada tarea una vez a mano con el usuario mirando** y corrige lo que falle. Una tarea programada no puede preguntarle nada al usuario a mitad de camino: si algo necesita permiso o acción suya, lo anota en `estado.md` y sigue.

## Las cuatro tareas

| Tarea | Cuándo | Prompt | Qué hace |
|---|---|---|---|
| Preparar semana | Sábado 10:00 | `prompts/preparar_semana.md` | Plan de la próxima semana, descargas, carpetas, páginas |
| Revisión diaria | Domingo a viernes 12:30 | `prompts/revision_diaria.md` | Cambios de Canvas y del calendario |
| Obsidian (noche) | Todos los días 19:30 | `prompts/obsidian_noche.md` | Notas nuevas y diario del próximo día de clases; los sábados, nota semanal |
| Mantenimiento | Domingo 10:00 (opcional) | `prompts/mantenimiento.md` | Revisión de la bóveda y reporte |

**Por qué en ese orden:** primero se baja y se ordena (mediodía), después se hacen las notas (noche), así la tarea de la noche encuentra los PDF en su lugar y el diario puede enlazar las notas recién creadas. Las horas son sugerencias: ajústalas al horario del usuario, pero respeta el orden.

**Modelo:** las tareas son rutinarias. Si la herramienta deja elegir, usa un modelo intermedio (p. ej. Sonnet en Claude), no el más caro. La de Obsidian es la que más trabaja: si el usuario nota notas pobres, súbela de modelo solo a esa.

## Requisitos (díselos al usuario)

- La computadora **prendida** y la app del agente **abierta** a esa hora. Si estaba apagada, la tarea corre al volver a abrirla (en Claude) o se salta (depende de la herramienta).
- Para Canvas por navegador: el navegador abierto, con la extensión o integración activa y la sesión de Canvas iniciada.
- Si algo falla, el usuario lo ve en `estado.md`, columna "Acción del usuario".

## Opción 1a · Claude Desktop (tareas programadas locales)

1. El usuario abre Claude Desktop, pestaña **Code**, en esta carpeta.
2. Si tienes la herramienta para crear tareas programadas, créalas tú: una por fila de la tabla, con su horario, el texto del prompt (copia el contenido del archivo de `prompts/`) y la carpeta de trabajo = `<base>`. Si no la tienes, guía al usuario por el panel de tareas programadas de la app.
3. Pide al usuario que corra cada tarea una vez con el botón de "ejecutar ahora" y que apruebe los permisos que pida (leer y escribir en la carpeta, Python, navegador). Las siguientes corridas ya no preguntan lo mismo.
4. **No uses tareas en la nube** para esto: no ven los archivos de la computadora del usuario.

## Opción 1b · Codex app (Automatizaciones)

1. El usuario abre la app de Codex con esta carpeta como proyecto.
2. Crea (o guía al usuario para crear) una **automatización independiente** ("standalone") por tarea, con el proyecto de esta carpeta, el horario (o sintaxis cron) y el texto del prompt.
3. La automatización necesita permiso para escribir en esta carpeta y para correr Python; si usa el navegador o red para Canvas, también eso.
4. Los resultados aparecen en la bandeja de la app ("Triage"). Que el usuario pruebe cada una a mano en un hilo normal antes de dejarla programada.

## Opción 2 · Programador del sistema operativo

Si la app no tiene tareas programadas, o el usuario prefiere que corran con la app cerrada:
- **Windows:** Programador de tareas, una tarea por fila, que ejecute `claude -p "<prompt>"` o `codex exec -s workspace-write -C "<base>" "<prompt>"`. `codex exec` rechaza solo cualquier pedido de permiso: por eso todo (también los temporales, en `_tmp/`) debe quedar dentro de `<base>`.
- **Mac:** `launchd` (o `cron`) con el mismo comando.

Antes de crearlas, muéstrale al usuario el comando exacto y qué permisos le da, y espera su "sí". Dale los permisos mínimos que necesite (esta carpeta, Python), nunca acceso total al disco.

## Opción 3 · A mano

El usuario pega el texto del prompt en el chat cuando quiera, o dice la frase corta (p. ej. "prepara la semana"). Funciona igual, solo que no es automático.

## Al terminar

Escribe en `estado.md` las tareas programadas, con su hora y su herramienta, y explícale al usuario en tres líneas cómo pausarlas.
