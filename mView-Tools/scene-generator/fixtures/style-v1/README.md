# mView 1.39.02 — capturas sintéticas de estilo

Campaña [#3](https://github.com/pormauro/PLC-Tools/issues/3), Windows, 2026-12-02. Modelo TK6043FH horizontal, sin comunicación con equipo. Los tres SCA son exportaciones de mView; el VXF es el proyecto sintético guardado en el estado C. El SCA de arranque reutilizó plantillas de objetos del generador existente y se redujo a dos escenas sintéticas. `texto_A.sca` es idéntico al SCA de arranque; `texto_A_repetido.sca` es su control de exportación sin cambios.

**Primer par: color del texto estático.** A: negro, según captura del operador. C: magenta seleccionado en la paleta; no se registró RGB numérico. La captura de C muestra Tahoma 9, `Top, Center`, efecto y flash `Normal`, `Word Wrap` activado y texto `MUESTRA`. Las capturas están en la conversación del operador; no se incluyen imágenes reconstruidas.

El core existente leyó los tres SCA. A y A repetido son idénticos; entre A y C coinciden la metadata de ambas escenas y los otros seis objetos. Cambian dos bytes del body del objeto 0, que también se encuentra intacto dentro del VXF C. Este par no acredita una codificación de color general. El primer `texto_B.sca` enviado era idéntico a A y se excluye como variante.

- [`pares.csv`](pares.csv): propiedad, evidencia y archivos del par.
- [`objetos.csv`](objetos.csv): mapa por escena e índice (base cero); rectángulos en píxeles.
- [`SHA256SUMS`](SHA256SUMS): hashes de los archivos de muestra.

**Tercera muestra D:** exportada tras seleccionar cian según la instrucción al operador; sin captura del selector ni RGB numérico. El mismo objeto difiere de A en esos dos bytes y se encuentra intacto en `STYLE_SYNTHETIC_D.vxf`. El resto de los objetos y la metadata no cambian. Bytes del body en offsets 108–109 (base cero): A `00 00`, C `1F F8`, D `FF 07`. Los valores son compatibles con un color RGB565 little-endian para estas tres observaciones; no prueban la codificación de otros widgets.

**Par D/E, tamaño del texto estático:** Tahoma 9 → 14 con color cian. En el objeto 0 de `MUESTRA` cambia sólo el byte 102 del body, `09` → `0E`. La geometría, texto, color, metadatos y otros objetos se conservan; el objeto de E coincide con el del VXF guardado. No se adjuntó captura de propiedades para E.

**Par E/F, tercera muestra de tamaño:** Tahoma 14 → 20 (19 no disponible en el selector del operador). Cambia sólo el mismo byte 102, `0E` → `14` hexadecimal, con coincidencia del objeto en el VXF F. El color y todo lo demás se conserva.

**Par F/G, negrita:** Tahoma 20 regular → negrita, con cian. Sólo cambia el byte 107 del body de la etiqueta, de `00` a `01`. El objeto exportado en G coincide con el VXF guardado después de exportar.

**Par G/H, alineación:** `Top, Center` → `Top, Left`. Sólo cambia el byte 112 del body de la etiqueta, de `01` a `00`. El objeto de H coincide con el VXF guardado.

**Par H/I, relleno de etiqueta:** `Label → Bevel → Select Brush → Pattern`, transparente → pleno. Sólo cambia el byte 48 del body de la etiqueta, de `00` a `01`; no se cambió el color. El objeto de I coincide con el VXF guardado después de exportar.

**Par I/J, color de relleno de etiqueta:** pleno con color previo → verde, según el operador. Sólo cambian los bytes 44–45 del body de la etiqueta, `18 C6` → `E0 07`. La metadata de las dos escenas no cambia; J no es una muestra de fondo de escena. El objeto J coincide con el VXF guardado después de exportar.

**Par J/K, fondo de escena:** fondo previo → blanco, según el operador. En los bytes 22–23 de la metadata de `MUESTRA` se lee `F3 FF` → `FF FF`; sólo cambia el byte 22. Los siete objetos y la metadata de `DESTINO` están intactos. La metadata de K coincide con la del VXF guardado.

**Par K/L, fondo de escena:** blanco → azul de paleta, según el operador. Sólo cambian los bytes 22–23 de la metadata de `MUESTRA`: `FF FF` → `1F 00`, compatible con azul puro RGB565 little-endian. Los siete objetos y `DESTINO` están intactos. La metadata de L coincide con el VXF guardado.

**Par L/M, display D30:** `[16Bit] Signed` → `[32Bit] Signed`. Sólo el objeto 1 cambia; los bytes 134, 150 y 160 del body pasan de `03` a `05`. Conserva `D30`, el rectángulo y la máscara de cuatro dígitos `####`. Coincide con el VXF guardado.

**Par M/N, formato del display D30:** decimal → hexadecimal, según el operador. Sólo cambia el byte 130 del body (`00` → `02`). El tipo de 32 bits con signo, `D30`, la máscara `####` y los demás objetos se conservan. No hay VXF N verificado: el último guardado que se pudo leer aún era M.

**Par M/O, dígitos del display D30:** decimal con 32 bits con signo en ambos. `Integer` 4 → 10. Sólo cambia el display: máscara `####` → `##########` (12 bytes UTF-16LE adicionales) y valor `04` → `0A` en el campo correspondiente (offset 122 en M y 134 en O). Rectángulo y dirección intactos; el objeto coincide con el VXF O. El archivo local `texto_Ñ.sca` se publicó como `texto_O.sca` sin cambiar bytes.

**Par O/P, entrada D34:** `[16Bit] Signed` → `[32Bit] Signed`. Los bytes 226, 242, 260 y 274 pasan de `03` a `05`. Sólo cambia la entrada: ambas direcciones D34, límites 10–3000 y máscara quedan iguales. Coincide con el VXF P. El export local `texto_O.sca` de esta variante se publicó como `texto_P.sca`; la muestra O ya publicada se conserva.

**Par P/Q, límite de entrada D34:** sólo cambia Max de `3000` a `2000000000` (QString a partir del offset 246 del cuerpo). Min sigue en `10`. El objeto coincide con el VXF Q. El export local `texto_P.sca` de esta variante se publicó como `texto_Q.sca`; P se conserva.

**Par Q/R, modo del pulsador M102:** `Set ON` → `Retention`, según el operador. Sólo cambia el byte 0 del cuerpo del objeto 3, de `00` a `03`; el texto, dirección, geometría y demás bytes no cambian. Coincide con el VXF guardado. El export local `texto_Q.sca` se publicó como `pulso_R.sca`; Q se conserva.

**Par R/S, modo del pulsador M102:** `Retention` → `Alternating`. Sólo cambia el mismo byte 0, de `03` a `02`. Dirección y demás bytes se conservan. Se publicó el export local `texto_S.sca` como `pulso_S.sca`. El último VXF guardado que se pudo leer todavía era R.

**Par R/T, confirmación del pulsador M102:** el operador mantuvo `Retention` y seleccionó `Press.action`. Sólo cambian los bytes 64–65 del body: `14 00` → `FF FF`. El nombre del valor anterior en el selector no quedó registrado. Se publicó el export local `texto_T.sca` como `pulso_T.sca`; el último VXF guardado todavía era R.

**Par T/U, lámpara M60 OFF:** rojo → naranja de paleta, según el operador. Sólo cambian los bytes 100–101 del cuerpo del objeto 4, de `00 F8` a `C0 FC`. Dirección, condiciones `0/1`, estado ON y resto del grupo quedan intactos. El export local `texto_U.sca` se publicó como `lampara_U.sca`; no hay VXF U verificado.

**Par U/V, lámpara M60 ON:** color previo → azul de paleta, según el operador. Sólo cambian los bytes 246–247 del cuerpo de la lámpara, de `CC 34` a `10 00`. OFF naranja y condiciones `0/1` intactos. El export local `texto_V.sca` se publicó como `lampara_V.sca`; no hay VXF V verificado.

**Par V/W, patrón ON de M60:** pleno → rayado horizontal, según el operador. Sólo cambia el byte 250 del cuerpo del objeto 4, de `01` a `02`. Se conservan los colores, dirección y condiciones. El export local `texto_W.sca` se publicó como `lampara_W.sca`; no hay VXF W verificado.

**Par W/X, botón de navegación:** el operador eligió rojo en posición 0. Sólo cambia el objeto 5, que pasa de 304 a 356 bytes: hay dos sustituciones y una inserción de 52 bytes. Se conservan ambos textos, el rectángulo y el destino `2`. No se atribuye toda la diferencia al campo de color. El export local `texto_X.sca` se publicó como `nav_X.sca`; no hay VXF X verificado.

**Par X/Y, estilo del botón:** `3D_Circle-Mean` → `3D_Circle-Tiny`, cotejado con la captura del selector y el reporte del operador. Sólo cambia el byte 24 del cuerpo del objeto 5, de `01` a `00`. El rectángulo y el destino `2` permanecen intactos. El export local `texto_Y.sca` se publicó como `nav_Y.sca`; no hay VXF Y verificado.

**Captura Z, relleno de DESTINO:** en la posición 0 el operador cambió el patrón de transparente a pleno y el color a celeste. Sólo cambia el objeto 5: bytes 84–85 `FF FF` → `7F 9E` y byte 88 `00` → `01`. Se conservan el rectángulo y el destino `2`. Se publica como referencia compuesta para preparar pares aislados; no se cuenta como par de una sola propiedad en `pares.csv`.

**Par Z/AA, color de relleno de DESTINO:** con patrón pleno, celeste → verde. Sólo cambian los bytes 84–85 del objeto 5, `7F 9E` → `CC 34`. El patrón, rectángulo y destino quedan iguales. No hay VXF AA verificado.

**Captura AB, Progress Bar:** se agregó únicamente el objeto 6 a `MUESTRA`, tipo `(6, 1)`, cuerpo de 100 bytes. La captura del editor muestra orientación horizontal, lectura `D30`, `[16Bit] Signed`, `Max` y `Min` vacíos. Los siete objetos anteriores y la metadata de ambas escenas coinciden con `nav_AA.sca`. Es una referencia de objeto nuevo, no una variante de relleno ni un par de cambio de propiedad. No hay VXF AB coincidente ni prueba de D32 como máximo o del caso cero.

**Captura AC, Fill Round Rectangle:** agrega únicamente el objeto 7 a `MUESTRA`, tipo `(4, 0)`, cuerpo de 56 bytes, sin dirección de dispositivo. La captura de mView muestra borde y relleno negros, `Pen Style` 11 y posición `X=320, Y=24, W=142, H=149`; el rectángulo serializado es `(320, 24, 461, 172)`. Los ocho objetos previos y la metadata de ambas escenas coinciden con AB. Es una referencia de objeto nuevo, sin VXF AC coincidente.

**Captura AD, límites de Progress Bar:** frente a AC sólo cambia el objeto 6. El operador fijó `Max=100` y `Min=0`; las cadenas exportadas son `D30`, `100`, `0` y el cuerpo pasa de 100 a 108 bytes. Se conservan el tipo, el rectángulo, los otros objetos y la metadata de ambas escenas. Es una captura de dos propiedades, no un par aislado; no hay VXF AD coincidente. No acredita máximo dinámico ni comportamiento con objetivo cero.

**Captura AE, Fill Rectangle:** frente a AD, sólo se agrega el objeto 1 de `DESTINO`, tipo `(3, 0)`, cuerpo de 56 bytes y sin dirección de dispositivo. La captura de mView muestra borde y relleno negros, `Pen Style` 11 y `X=104, Y=72, W=264, H=72`; rectángulo serializado `(104, 72, 367, 143)`. Los nueve objetos previos y la metadata de ambas escenas permanecen intactos. Es una referencia de objeto nuevo, sin VXF AE coincidente.

Pendientes y pasos de captura: [CHECKLIST.md](CHECKLIST.md). No se incluye decodificador.
