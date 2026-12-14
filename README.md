# Mis Finanzas

App de finanzas personales: gastos e ingresos del mes, presupuesto, fondos compartidos, tarjeta y meta de ahorro.
Funciona sin conexión (agrégala a la pantalla de inicio desde Safari).

Este repositorio no contiene datos personales: lo que registras se guarda solo en tu teléfono.
Usa el botón 💾 de la app para guardar o cargar un respaldo.

## Cambios
- 14 dic 2026 · En «Te queda en cuenta»: **Por pagar aún** (fijos, club y tarjeta que faltan, con el detalle) y **Después de los fijos**; desde el día 25, botón **«Te sobran $X · pasarlos a ahorro»** (lo que sobra después de todo el presupuesto que falta, se anota una vez en Fondo de Ahorro); y **comparación con el mes pasado** a la misma fecha.
- 14 dic 2026 · **Te queda en cuenta** (en Gastos, debajo de lo gastado): lo que entró este mes (sueldo, bono y extras) menos todo lo que salió, incluidos tarjeta y ahorro. Si aún no registras el sueldo, lo estima con el planificado.
- 4 dic 2026 · Al anotar un gasto, la categoría de la tarjeta ahora dice **«Tarjeta de crédito»** (antes solo «BoFA», que se confundía con la cuenta del banco).
- 4 dic 2026 · **Solo Sueldo, Bono y Extra cuentan** en el presupuesto y el ahorro; Abono y Pago externo quedan registrados aparte (marcados «no cuenta»). «Otro ingreso» ahora se llama «Extra». Diciembre vuelve a ahorro automático.
- 4 dic 2026 · **Tu ahorro** (en «Más» y en Meta): fija cuánto ahorras este mes (diciembre 2026: $300; lo que sobre queda como «Libre») o déjalo automático; y **🆘 Sacar del ahorro** para emergencias (de Ahorro o Binance Earn, con motivo e historial; opcionalmente se anota como gasto fuera del presupuesto).
- 4 dic 2026 · **Salidas y Ocio $150** (+$10), sale del Fondo de Ahorro automático. Una vez, con aviso y Deshacer.
- 4 dic 2026 · **Gasolina $40** ($10 por semana × 4), sale del Fondo de Ahorro automático. Se aplica una vez en el teléfono, con aviso y Deshacer.
- 4 dic 2026 · **Pagos del mes de un toque** (reemplaza «Próximos pagos» en Inicio): alquiler, wifi, tarjeta, condominio, Club Italo, luz (sin fecha fija hasta definirla), Sra. servicio y mercado del 1 y del 15 ($100 cada uno). Botón «Pagar $X» lo registra al instante; ✎ para otro monto. Muestra cuántos pagaste y cuánto falta.
- 4 dic 2026 · **Sueldo de un toque**: mientras no registres el sueldo del mes, Inicio muestra «Sueldo de diciembre: $1.840 (23 días × $80)» con botón para registrarlo (o «Otro monto»). **Aviso del mes que viene**: desde el día 20, si el próximo mes trae más o menos días laborables, te dice su sueldo esperado y cuánto quedará de ahorro automático.
- 4 dic 2026 · **Ajuste de presupuesto** (se aplica una vez en el teléfono, con aviso y Deshacer): nueva categoría fija **Electricidad $20** (también en «Pagar fijos»), **Mercado $200**; ambos salen del Fondo de Ahorro automático. **Sueldo esperado = días laborables (lun–vie) × $80**: 21 días = $1.680, 22 = $1.760, 23 = $1.840, febrero 2027 (20) = $1.600. Al registrar el sueldo real, la app usa el real. Cambiar «Planificado» en Ingresos ajusta el sueldo por día.
- Dic 2026 · **Ícono jade** para la pantalla de inicio. **Gasolina por carga**: el día a día dice cuánto te queda y para cuántas cargas te alcanza (según lo que sueles echar), con la fecha de tu última carga; ya no marca «te pasaste esta semana».
- Dic 2026 · **Diseño Jade**: nueva identidad (grafito cálido + verde jade, cifras en SF Pro Rounded, barra de abajo y hojas de vidrio, brillo suave en las tarjetas principales, entradas escalonadas). Tema **Automático** (sigue al iPhone) además de Oscuro y Claro. Montos rápidos al anotar según lo que sueles gastar en cada categoría. Inicio: «Tu semana» (domingo a martes, celebra el fin de semana sin gastos) y recordatorio de respaldo cada mes. Familia: «Cuadrar BofA» con el saldo real. Cierre de mes: muestra lo que sobró del día a día. Mes a mes, Tarjeta y Meta: un número arriba y el detalle en secciones que se abren. Avisos más amables. La app abre en la última sección que usaste (Inicio, Gastos o Familia). Código: todos los estilos juntos en el encabezado y se quitó la barra vieja del teléfono. Versión anterior: rama `antes-jade`.
- Dic 2026 · **Inicio corto**: arriba «Te quedan para gastar» (toca para ir a Gastos). «Tu dinero del día a día» ahora sigue tu ritmo real: mercado por quincena (compras del 1 y del 15, con un par de días de margen: hasta el día 11 cuenta como la compra del 1) y salidas, gasolina y gastos hormiga por semana (lunes a domingo; lo que queda del mes se reparte entre las semanas que faltan). Próximos pagos: solo los 2 pendientes más cercanos. Alertas, cifras, dólar BCV y patrimonio pasan a «Ver más de tu mes». Los pagos fijos ya no avisan «te pasaste» al pagarse completos.
- Dic 2026 · **Versión sencilla**: lo que seleccionas (categoría, persona, cuenta) ahora se marca en azul con ✓. Un solo ＋ con pestañas Gasto · Ingreso · Familia; nota y fecha en «Agregar nota» (por defecto hoy); el botón Guardar siempre visible; al elegir categoría dice cuánto te queda o si te pasas. Barra de abajo: Inicio · Gastos · ＋ · Familia · Más (Meta pasa a «Más»). Gastos: arriba lo gastado vs. presupuesto, solo las categorías con gastos, movimientos en filas e ingresos en una línea que se abre. Familia: una tarjeta por persona con «＋ Anotar», y los saldos de BofA en una sección que se abre. La app recuerda la última persona y cuenta. Versión anterior: rama `antes-sencilla`.
- Dic 2026: Inicio más simple (lo esencial arriba, «Lo importante hoy» con las 3 primeras alertas y el resto en «Ver más de tu mes»). Ajustes de presupuesto de diciembre aplicados una sola vez en el teléfono, con aviso y botón Deshacer: Gym y Emergencia pasan al Fondo de Ahorro, nueva categoría Psicóloga ($120), tarjeta $150 en diciembre (`cfg.tarjeta_mes`), sueldo de diciembre $1.680. Versión anterior: rama `antes-simple`.

### Mejoras (2 dic 2026)
- «Te queda» ahora dice **Sin gastar todavía** y explica cuánto ya tiene destino o si el presupuesto no alcanza.
- Palabras simples: «Gastado» y «Ahorro real».
- Anotar en **bolívares** (se convierte con la tasa BCV y guarda el monto original en la descripción); categorías ordenadas por lo que más usas.
- «Lo importante hoy»: proyección del gasto del mes y cuánto ahorras pagando $50 más a la tarjeta.
- Celebraciones al pagar 25/50/75/100 % de la tarjeta y por cada $1.000 ahorrados; destello en las cifras al registrar.
- Prueba automática: `tareas/prueba-app.py` (se corre sola en cada cambio).
- Versión anterior en la rama `antes-mejoras`.

### Traído de la versión de Claude (2 dic 2026)
- **Ahorro automático**: el Fondo de Ahorro ya no se escribe a mano; es lo que sobra del ingreso del mes después de los gastos y la tarjeta (etiqueta «automático»).
- **Día a día por frecuencia**: mercado se reparte por quincena; gasolina y salidas por semana, con aviso si lo que sueles gastar no cabe en el presupuesto.

### Presupuesto nuevo (2 dic 2026)
- Se aplica una vez en el teléfono el presupuesto armado en el Google Sheet: Alquiler $400, Condominio $60, Internet $30, Mercado $190, Club $80, Gasolina $30, Psicóloga $120, Tarjeta $150, Salidas $140, Familia $100, Sra. servicio $30; Fondo de Ahorro automático ($350). Total $1.680.
- Pagos fijos y recordatorios nuevos (Alquiler día 5, Internet y Tarjeta día 7, Condominio y Club día 15). Con aviso y botón Deshacer.
