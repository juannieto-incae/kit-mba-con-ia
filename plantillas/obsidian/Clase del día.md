---
tipo: diario
fecha: {{date:YYYY-MM-DD}}
tags:
  - diario
---
# Clases del {{date:dddd D [de] MMMM [de] YYYY}}

[[Inicio]]

## Clases

| Hora | Curso | Sesión | Lecturas | Canvas |
|---|---|---|---|---|
|  |  |  |  |  |

## Lecturas de hoy
```dataview
TABLE WITHOUT ID file.link AS Lectura, tipo AS Tipo, curso AS Curso, estado AS Estado, elink(pdf, "PDF") AS PDF
FROM "02 Lecturas"
WHERE fecha_clase = this.fecha
SORT curso ASC
```

## Notas de clase
### Clase 1
-

## Para repasar
- Conceptos del día:
- [ ] Repasar tarjetas, mazos del día: `flashcards/<curso>`

## Pendientes
- [ ] Pasar a estado: repasada las lecturas de hoy después de clase
