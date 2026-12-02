# Mis Finanzas

App de finanzas personales: gastos e ingresos del mes, presupuesto, fondos compartidos, tarjeta y meta de ahorro.
Funciona sin conexión (agrégala a la pantalla de inicio desde Safari).

Este repositorio no contiene datos personales: lo que registras se guarda solo en tu teléfono.
Usa el botón 💾 de la app para guardar o cargar un respaldo.

## Cambios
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
