---
tipo: curso
nombre_completo: "NOMBRE COMPLETO DEL CURSO"
módulo: 1
tags:
  - curso
---
# NOMBRE CORTO

> NOMBRE COMPLETO · Módulo 1 · Profesor · [[Inicio]]

## Mapa del curso

| Sesión | Tema | Lecturas y casos | Canvas |
|---|---|---|---|
| 1 | Tema de la sesión | — **sin descargar** | — |

## Conexiones con otros cursos
-

## Lecturas y casos en la bóveda
```dataview
TABLE WITHOUT ID file.link AS Lectura, tipo AS Tipo, row["sesión"] AS Sesión, fecha_clase AS Clase, estado AS Estado
FROM "02 Lecturas"
WHERE contains(string(curso), this.file.name)
SORT fecha_clase ASC
```

## Mis notas
