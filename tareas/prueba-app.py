"""Prueba automática de Mis Finanzas: abre la app como un iPhone, anota gastos ($ y Bs) y revisa que no haya errores."""
import asyncio, os, sys, threading, http.server, functools
from playwright.async_api import async_playwright
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def servir():
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(H, directory=RAIZ))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
FALLOS = []
def check(ok, msg):
    print(('✔ ' if ok else '✘ ') + msg)
    if not ok: FALLOS.append(msg)
async def main():
    srv = servir(); url = f'http://127.0.0.1:{srv.server_port}/'
    async with async_playwright() as p:
        chrome = '/usr/bin/google-chrome'
        b = await p.chromium.launch(executable_path=chrome) if os.path.exists(chrome) else await p.chromium.launch()
        pg = await b.new_page(viewport={'width': 390, 'height': 844})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        await pg.goto(url); await pg.wait_for_timeout(1500)
        await pg.evaluate("""()=>{localStorage.setItem('mf-bcv',JSON.stringify({usd:250}));D.card={bal:3000,apr:24,pay:150};
          D.cfg.tarjeta_saldo_inicial=4000;const k=curKey();D.inc.push({d:k+'-01',k:'Sueldo',a:1680});
          D.tx.push({d:k+'-01',c:'Mercado / Comida',a:120,s:'x'});saveLocal();render()}""")
        await pg.wait_for_timeout(500)
        check(await pg.locator('#topAl').count() == 1, 'Aparece «Lo importante hoy»')
        check('Gym' not in await pg.evaluate("JSON.stringify(D.bud)"), 'Gym ya no está en el presupuesto')
        check('Psicóloga' in await pg.evaluate("JSON.stringify(D.bud)"), 'Psicóloga está en el presupuesto')
        await pg.evaluate("openTx('gasto')"); await pg.wait_for_timeout(300)
        await pg.click('#mCur [data-cur=bs]'); await pg.fill('#mAmt', '5000'); await pg.wait_for_timeout(200)
        check('20,00' in await pg.inner_text('#mConv'), 'Convierte Bs 5.000 a $20 con la tasa BCV')
        n = await pg.evaluate("D.tx.length"); await pg.click('#mSave'); await pg.wait_for_timeout(800)
        last = await pg.evaluate("D.tx[D.tx.length-1]")
        check(await pg.evaluate("D.tx.length") == n + 1 and abs(last['a'] - 20) < .01, 'El gasto en Bs se guarda en dólares')
        await pg.evaluate("D.card.bal=1900;hitos()"); await pg.wait_for_timeout(300)
        check('50' in await pg.inner_text('#festejo'), 'Celebra el 50 % de la tarjeta pagada')
        check(not errs, 'Sin errores de JavaScript ' + ('' if not errs else str(errs)))
        await b.close()
    srv.shutdown()
    print('\nResultado:', 'TODO BIEN' if not FALLOS else f'{len(FALLOS)} fallo(s)'); sys.exit(1 if FALLOS else 0)
asyncio.run(main())
