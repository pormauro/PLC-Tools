# Capturas pendientes — mView 1.39.02

Trabajar sólo en `STYLE_SYNTHETIC.vxf`. En cada paso cambiar una sola propiedad, confirmar con **OK**, guardar con **Ctrl+S** y exportar el grupo **MUESTRAS_ESTILO** con las escenas **MUESTRA** y **DESTINO** seleccionadas. Usar el nombre indicado para evitar sobrescribir otra muestra. Marcar una captura al verificar el SCA, no sólo al ver el cambio en pantalla.

## Verificado

- [x] Export repetido sin cambios.
- [x] Etiqueta: color, tamaños Tahoma 9/14/20, regular/negrita, alineación, relleno transparente/pleno y color del relleno.
- [x] Escena: fondo blanco y azul de paleta.
- [x] Display D30: 16/32 bits con signo, decimal/hexadecimal, 4/10 dígitos.
- [x] Entrada D34: 16/32 bits con signo y máximo 3000/2000000000.

## Siguiente: pulsador PULSO (M102)

- [ ] `pulso_R.sca`: **Set ON → Retention**, realizado según operador. Falta export válido: el archivo local más reciente pesa 32 bytes y el lector SCA lo rechaza por payload incompleto. No cambiar de nuevo la propiedad. Registrar el valor actual de **Confirm** y dejar fija la dirección.
- [ ] `pulso_S.sca`: **Retention → Alternating** con el mismo **Confirm** y M102.
- [ ] `pulso_T.sca`: partiendo de **Retention**, cambiar sólo **Confirm** entre `Wait 2Sec` y `Press.action`; si la referencia R no tiene uno de esos valores, guardar primero una referencia separada.
- [ ] Pulsador: color o estilo de cada estado en exportaciones separadas; capturar una foto del selector por variante.

## Después

- [ ] Lámpara BIT M60: cambiar por separado el color OFF y el ON; mantener las condiciones `0/1`. Capturar los colores RGB exactos si el selector los permite y una variante de estilo de estado.
- [ ] Botón **DESTINO**: variantes separadas de estilo, color de texto y relleno; mantener el destino.
- [ ] Display D30: variantes separadas de color de texto, fuente/tamaño y relleno.
- [ ] Entrada D34: variantes separadas de formato decimal/hexadecimal, color, fuente y relleno.
- [ ] Rectángulo/Bevel: crear una referencia propia, luego variar por separado relleno, borde/color del borde y plano/relieve; esquinas sólo si existe la propiedad.
- [ ] Fondo de escena: colores asimétricos si el selector admite RGB; registrar el valor exacto.
- [ ] Progreso: comprobar si el editor ofrece barra/expresión D30/D32 sin registro nuevo. Registrar disponibilidad; no implementar.
