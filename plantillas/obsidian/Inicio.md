---
tipo: panel
tags:
  - inicio
---
# Inicio · MBA

**Cursos:** [[CURSO 1]] · [[CURSO 2]] · [[CURSO 3]]
**Mapa de ideas:** [[Mapa de ideas del Modulo 1]] · **Mantenimiento:** [[Mantenimiento]]
**Canvas de casos:** —
**Tarjetas:** un mazo por curso dentro de `flashcards`. Para estudiar un curso, abre *Review flashcards* y elige su mazo; el mazo `flashcards` repasa todos.

## Próximas clases
```dataview
TABLE WITHOUT ID file.link AS Día
FROM "05 Diario"
WHERE fecha >= date(today)
SORT fecha ASC
LIMIT 5
```

## Lecturas pendientes
```dataview
TABLE WITHOUT ID file.link AS Lectura, tipo AS Tipo, curso AS Curso, fecha_clase AS Clase, elink(pdf, "PDF") AS PDF
FROM "02 Lecturas"
WHERE estado = "pendiente"
SORT fecha_clase ASC
```

## Leídas, por repasar
```dataview
TABLE WITHOUT ID file.link AS Lectura, tipo AS Tipo, curso AS Curso, fecha_clase AS Clase
FROM "02 Lecturas"
WHERE estado = "leída"
SORT fecha_clase DESC
```

## Casos y sus notas técnicas
```dataview
TABLE WITHOUT ID file.link AS Caso, curso AS Curso, notas_tecnicas AS "Notas técnicas", canvas AS Canvas, fecha_clase AS Clase
FROM "02 Lecturas"
WHERE tipo = "caso"
SORT fecha_clase DESC
```

## Conceptos
```dataview
TABLE WITHOUT ID file.link AS Concepto, cursos AS Cursos, length(file.inlinks) AS "Enlaces entrantes"
FROM "03 Conceptos"
SORT file.name ASC
```

## Apuntes de clase
```dataview
TABLE WITHOUT ID file.link AS Apuntes, curso AS Curso, row["sesión"] AS Sesión
FROM "01 Cursos"
WHERE tipo = "apuntes"
SORT file.name ASC
```
