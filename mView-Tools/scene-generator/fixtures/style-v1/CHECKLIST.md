# Capturas pendientes — mView 1.39.02

Trabajar sólo en `STYLE_SYNTHETIC.vxf`. En cada paso cambiar una sola propiedad, confirmar con **OK**, guardar con **Ctrl+S** y exportar el grupo **MUESTRAS_ESTILO** con las escenas **MUESTRA** y **DESTINO** seleccionadas. Usar el nombre indicado para evitar sobrescribir otra muestra. Marcar una captura al verificar el SCA, no sólo al ver el cambio en pantalla.

## Verificado

- [x] Export repetido sin cambios.
- [x] Etiqueta: color, tamaños Tahoma 9/14/20, regular/negrita, alineación, relleno transparente/pleno y color del relleno.
- [x] Escena: fondo blanco y azul de paleta.
- [x] Display D30: 16/32 bits con signo, decimal/hexadecimal, 4/10 dígitos.
- [x] Entrada D34: 16/32 bits con signo y máximo 3000/2000000000.

## Siguiente: pulsador PULSO (M102)

- [x] `pulso_R.sca`: **Set ON → Retention**; export reintentado y verificado contra el VXF. El valor visible de **Confirm** queda por registrar.
- [x] `pulso_S.sca`: **Retention → Alternating**; coincide todo salvo el byte de modo. VXF S no capturado.
- [x] `pulso_T.sca`: **Retention**, cambio aislado de **Confirm** a `Press.action`. Falta confirmar el nombre que mostraba el selector en R y obtener un VXF T.
- [ ] Pulsador: color o estilo de cada estado en exportaciones separadas; capturar una foto del selector por variante.

## Después

- [x] `lampara_U.sca`: color OFF de M60 a naranja. Condiciones `0/1` y estado ON intactos. VXF U no capturado.
- [x] `lampara_V.sca`: color ON de M60 a azul de paleta. Condiciones `0/1` y OFF intactos. VXF V no capturado.
- [x] `lampara_W.sca`: patrón ON de M60, pleno → rayado horizontal; colores y condiciones `0/1` intactos. VXF W no capturado.
- [x] `nav_X.sca`: color rojo en posición 0 de **DESTINO**, según el operador; destino conservado. mView también agregó metadata al objeto.
- [x] `nav_Y.sca`: estilo de **DESTINO**, `3D_Circle-Mean` → `3D_Circle-Tiny`; destino conservado.
- [x] `nav_AA.sca`: sólo color del relleno pleno de **DESTINO**, celeste → verde, comparado con `nav_Z.sca`.
- [ ] Botón **DESTINO**: patrón de relleno aislado, con el mismo color en ambos estados de la comparación.
- [ ] Display D30: variantes separadas de color de texto, fuente/tamaño y relleno.
- [ ] Entrada D34: variantes separadas de formato decimal/hexadecimal, color, fuente y relleno.
- [x] `nav_AC.sca`: referencia nativa de **Fill Round Rectangle**, relleno y borde negros, `Pen Style` 11.
- [x] `nav_AE.sca`: referencia nativa de **Fill Rectangle** en `DESTINO`, relleno y borde negros, `Pen Style` 11.
- [ ] Rectángulo: variantes aisladas de relleno y borde. Radio de esquina o plano/relieve sólo si el objeto ofrece esos controles.
- [ ] Fondo de escena: colores asimétricos si el selector admite RGB; registrar el valor exacto.
- [x] `nav_AB.sca`: **Progress Bar** nativa, horizontal, lectura D30 (`[16Bit] Signed`). `Max` y `Min` vacíos en la captura.
- [x] `nav_AD.sca`: límites constantes `Min=0` y `Max=100`. Captura compuesta: se cambiaron los dos campos.
- [ ] Progreso: no se verificó que `Max` acepte D32 ni el comportamiento si el objetivo es cero; no implementar todavía.
