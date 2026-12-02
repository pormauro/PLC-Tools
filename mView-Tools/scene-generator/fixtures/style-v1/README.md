# mView 1.39.02 — capturas sintéticas de estilo

Campaña [#3](https://github.com/pormauro/PLC-Tools/issues/3), Windows, 2026-12-02. Modelo TK6043FH horizontal, sin comunicación con equipo. Los tres SCA son exportaciones de mView; el VXF es el proyecto sintético guardado en el estado C. El SCA de arranque reutilizó plantillas de objetos del generador existente y se redujo a dos escenas sintéticas. `texto_A.sca` es idéntico al SCA de arranque; `texto_A_repetido.sca` es su control de exportación sin cambios.

**Primer par: color del texto estático.** A: negro, según captura del operador. C: magenta seleccionado en la paleta; no se registró RGB numérico. La captura de C muestra Tahoma 9, `Top, Center`, efecto y flash `Normal`, `Word Wrap` activado y texto `MUESTRA`. Las capturas están en la conversación del operador; no se incluyen imágenes reconstruidas.

El core existente leyó los tres SCA. A y A repetido son idénticos; entre A y C coinciden la metadata de ambas escenas y los otros seis objetos. Cambian dos bytes del body del objeto 0, que también se encuentra intacto dentro del VXF C. Este par no acredita una codificación de color general. El primer `texto_B.sca` enviado era idéntico a A y se excluye como variante.

- [`pares.csv`](pares.csv): propiedad, evidencia y archivos del par.
- [`objetos.csv`](objetos.csv): mapa por escena e índice (base cero); rectángulos en píxeles.
- [`SHA256SUMS`](SHA256SUMS): hashes de los archivos de muestra.

Pendientes: un tercer color exportado correctamente; fondo de escena; estilo, fuente, negrita, alineación y fondo del texto; propiedades de display, entrada, pulsador, indicador, navegación y rectángulo; disponibilidad de progreso. No se incluye decodificador.
