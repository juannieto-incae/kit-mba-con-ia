# Kit MBA con IA

Convierte a **Claude Code** o a **Codex** en un asistente de estudio para el MBA: ordena tus lecturas por curso y sesión, cuenta páginas, arma el plan de qué leer cada noche y te prepara notas de estudio en Obsidian (ideas clave, mapa, preguntas del caso con pistas y tarjetas de repaso). Se instala conversando, sin programar.

## Cómo empezar

1. Arriba en esta página: botón verde **Code → Download ZIP**. Descomprímelo en un lugar fijo (idealmente dentro de OneDrive, Google Drive o iCloud).
2. Abre esa carpeta con Claude Desktop (pestaña **Code**) o con la app de **Codex**.
3. Escribe: **`Instala el sistema`**.

La guía completa, sin tecnicismos, está en **[LEEME_PRIMERO.md](LEEME_PRIMERO.md)**.

## Qué hay aquí

| Para quién | Archivo |
|---|---|
| Para ti | [`LEEME_PRIMERO.md`](LEEME_PRIMERO.md) (también en HTML) |
| Para tu asistente | [`AGENTS.md`](AGENTS.md) (Codex lo lee solo; [`CLAUDE.md`](CLAUDE.md) se lo pasa a Claude), [`instrucciones/`](instrucciones), [`prompts/`](prompts), [`plantillas/`](plantillas), [`herramientas/`](herramientas) |

## Importante

- **No subas tus lecturas ni tus notas a GitHub.** Los casos son de uso personal. Si clonas este repo para usarlo, el `.gitignore` ya deja fuera tus PDF, tu Excel, tu bóveda y tu configuración; aun así, no hagas `push` de tu carpeta.
- Probado con Claude Code y con Codex (instalación, plan semanal y notas de Obsidian). Las automatizaciones de la app de Codex todavía no se han probado: si algo falla, abre un *issue*.
- La IA se puede equivocar: las notas son una guía para preparar la discusión. Úsalo para preparar y repasar, y respeta la política de integridad académica de tu escuela.
