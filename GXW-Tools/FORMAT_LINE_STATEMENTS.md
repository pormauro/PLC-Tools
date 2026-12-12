# GX Works2 — Line Statements (acotaciones de línea Ladder)

## Estado de la evidencia

**Formato CSV exportado: PASS diferencial byte a byte.** Muestras del operador del 2026-12-12, proyecto `BASE_PLC_V04`, PLC `FXCPU FX3G/FX3GC`. La captura muestra el editor Ladder de GX Works2 con dos acotaciones encima de sus respectivas líneas. No atribuir este formato a FATEK WinProLadder.

| Muestra | Bytes | Filas (incluidas 3 de cabecera) | Filas con Instruction | Line Statements |
|---|---:|---:|---:|---:|
| MAIN.csv | 72486 | 1222 | 777 | 0 |
| MAIN II.csv | 72678 | 1224 | 777 | 2 |

SHA-256 de las muestras originales (conservadas por el operador):
- MAIN.csv: `b1ae49b1e7543afd84cccb5219fc8fa59ab26aa467accb65d3ea217be39e3a85`
- MAIN II.csv: `83b09b7a8dd49e5e5f13afa06eefb95b8fab0e5f8d99ed9f9348ac1d3722dc9f`

Se eliminaron exactamente las dos filas nuevas, incluido su terminador CRLF, del segundo archivo: los 72486 bytes resultantes son idénticos al primero. No hay cambios en instrucciones, operandos, números de paso, encabezados ni resto del archivo. No se publican los programas completos de la máquina.

## Serialización observada

- UTF-16LE con BOM `FF FE`.
- Separador TAB (U+0009); extensión `.csv`.
- Fin de fila CRLF, incluido el final del archivo.
- Campos entre comillas dobles, incluso campos vacíos.
- Dos filas iniciales de metadata; tercera fila con siete nombres de columna.
- La acotación usa `Line Statement` (segunda columna), **no** `Note` (séptima) ni `PI Statement` (sexta).
- Fila autónoma: `Step No.` contiene el mismo paso que la instrucción siguiente, `Line Statement` contiene el texto y los otros cinco campos están vacíos.
- No se renumeran pasos ni se generan instrucciones adicionales. El asterisco de presentación en la captura no forma parte del texto exportado.

Extracto literal del segundo CSV, con tabuladores reales (el bloque de Markdown no reproduce el BOM ni garantiza CRLF):

```text
"BASE_PLC_V04"
"PLC Information:"	"FXCPU FX3G/FX3GC"
"Step No."	"Line Statement"	"Instruction"	"I/O(Device)"	"Blank"	"PI Statement"	"Note"
"0"	"Hola soy una Nota/Estado"	""	""	""	""	""
"0"	""	"LD"	"M8002"	""	""	""
"1"	""	"MOV"	"K0"	""	""	""
""	""	""	"D0"	""	""	""
"6"	"Hola soy una Nota/Estado 2"	""	""	""	""	""
"6"	""	"LD"	"M8002"	""	""	""
"7"	""	"MOV"	"K0"	""	""	""
""	""	""	"D4"	""	""	""
```

Diferencial: dos inserciones, en los pasos 0 y 6; 192 bytes adicionales (96 unidades UTF-16 contando tabuladores, comillas y CRLF). El mismo número de paso aparece dos veces: acotación e instrucción; no deduplicar por paso.

## Contrato para un futuro importador/exportador

- Representar la acotación como metadata de línea/red, separada de la lógica ejecutable y de los Device Comments (`COMMENT.qcd`).
- Preservar texto exacto, orden y anclaje. Al editar Ladder, recalcular el paso de exportación desde la red correspondiente, sin interpretar el texto como una instrucción.
- Mantener las filas de continuación de operandos (paso vacío) intactas.
- Ejemplo conceptual de representación intermedia, aún no implementada:

```json
[
  {"kind": "line_statement", "step": 0, "text": "Hola soy una Nota/Estado"},
  {"kind": "line_statement", "step": 6, "text": "Hola soy una Nota/Estado 2"}
]
```

## Límites y próximo gate

Este hallazgo documenta exclusivamente el formato de intercambio CSV y su diferencia observada. No acredita todavía la importación en GX Works2, el almacenamiento binario dentro de `.gxw`, ni que GX-Text-Writer o GXW-Tools puedan generar/preservar Line Statements nativos. No se modifica el compilador ni se cambia la lógica del PLC.

Pendiente: importar un CSV de prueba y reexportar; obtener dos GXW del mismo proyecto antes/después de agregar las acotaciones; localizar los recursos binarios afectados y validar round-trip sin tocar otros recursos. Hasta entonces no inventar tokens, tamaños o ubicaciones nativas. Ver también [Device Comments](FORMAT_LABELS.md), que son una estructura distinta.
