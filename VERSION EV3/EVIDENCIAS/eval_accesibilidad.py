"""Evaluación del prototipo TrabajoClaro: capturas, axe-core y pruebas de teclado.

Uso:
    npm install axe-core@4
    pip install playwright && playwright install chromium
    python eval_accesibilidad.py ../../../index.html salida/ node_modules/axe-core/axe.min.js
"""
import json, sys, pathlib
from playwright.sync_api import sync_playwright
PROTO=pathlib.Path(sys.argv[1]).resolve().as_uri(); OUT=pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True,exist_ok=True)
AXE=pathlib.Path(sys.argv[3]).read_text()
res={"axe":{},"notas":[]}
def axe(pg,n):
    pg.add_script_tag(content=AXE)
    res["axe"][n]=pg.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21aa','wcag22aa','best-practice']}});return r.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,n:v.nodes.length,ej:v.nodes.slice(0,3).map(x=>x.html.slice(0,120))}))}""")
act=lambda pg:pg.evaluate("(()=>{const e=document.activeElement;return e.tagName+'#'+(e.id||'')+' '+(e.innerText||'').trim().slice(0,30).replace(/\\n/g,' ')})()")
nota=lambda s:res["notas"].append(s)
with sync_playwright() as p:
    b=p.chromium.launch()
    for vw,tag in [((1280,860),"escritorio"),((390,844),"movil")]:
        ctx=b.new_context(viewport={"width":vw[0],"height":vw[1]},device_scale_factor=2 if tag=="movil" else 1,locale="es-CL"); pg=ctx.new_page()
        pg.goto(PROTO); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
        pg.screenshot(path=str(OUT/f"{tag}_01_resumen.png")); axe(pg,f"{tag}_resumen")
        lbl=pg.evaluate("(()=>{const l=document.querySelector('label[for=role]');const r=l.getBoundingClientRect();return [r.width,r.height,getComputedStyle(l).display]})()")
        nota(f"[{tag}] Etiqueta 'Vista de usuario' tamaño/display: {lbl}")
        pg.click("[data-open=t1]"); pg.wait_for_timeout(200); nota(f"[{tag}] Foco tras abrir ficha: {act(pg)}")
        pg.screenshot(path=str(OUT/f"{tag}_02_ficha.png")); axe(pg,f"{tag}_ficha")
        if tag=="movil":
            pg.select_option("#role","cliente"); pg.wait_for_timeout(200); pg.click("[data-open=t1]"); pg.wait_for_timeout(200)
            pg.click("#tab-adicionales"); pg.wait_for_timeout(150); pg.screenshot(path=str(OUT/"movil_03_cliente_adicional.png"))
            pg.click("[data-action=accept-extra]"); pg.wait_for_timeout(150); pg.screenshot(path=str(OUT/"movil_04_dialogo_confirmacion.png")); axe(pg,"movil_dialogo")
            nota(f"Foco al abrir diálogo: {act(pg)}")
            for i in range(4): pg.keyboard.press("Tab")
            nota(f"Tras 4 Tab dentro del diálogo, foco en: {act(pg)} (¿sale del diálogo?: {pg.evaluate('!document.querySelector(\".modal\").contains(document.activeElement)')})")
            pg.keyboard.press("Escape"); pg.wait_for_timeout(150)
            nota(f"Tras Escape, diálogo abierto: {pg.locator('.modal').count()>0}")
            if pg.locator('.modal').count(): pg.click("#cancel-modal"); pg.wait_for_timeout(150)
            nota(f"Foco tras cerrar el diálogo: {act(pg)}")
            pg.select_option("#role","trabajador"); pg.wait_for_timeout(200)
            pg.click("[data-open=t1]"); pg.click("#add-payment"); pg.wait_for_timeout(150)
            pg.fill("#amount","70000"); pg.click("button[type=submit]"); pg.wait_for_timeout(150); pg.screenshot(path=str(OUT/"movil_05_pago_bloqueado.png")); axe(pg,"movil_form_pago")
            pg.fill("#amount","10000"); pg.click("button[type=submit]"); pg.wait_for_timeout(200); pg.screenshot(path=str(OUT/"movil_06_pago_registrado.png"))
            pg.wait_for_timeout(6800); nota(f"Deshacer visible tras 7 s: {pg.locator('#undo').count()>0}")
            if pg.locator('#toast-close').count(): pg.click('#toast-close')
            pg.click("#back"); pg.wait_for_timeout(150); pg.screenshot(path=str(OUT/"movil_07_mis_trabajos.png"))
            vencidos=pg.evaluate("document.body.innerText.includes('Vencido')||document.body.innerText.includes('vencido')"); nota(f"Aparece la palabra vencido en la lista: {vencidos} (hoy 2026-12-11; Ana T. vence 02/12 sin saldo)")
            pg.set_viewport_size({"width":320,"height":640}); pg.click("[data-open=t1]"); pg.wait_for_timeout(150)
            nota(f"320px: scrollWidth doc vs ventana: {pg.evaluate('[document.documentElement.scrollWidth,innerWidth]')}")
            pg.screenshot(path=str(OUT/"movil_08_ficha_320px.png"))
        ctx.close()
    b.close()
(OUT/"resultados_v2.json").write_text(json.dumps(res,ensure_ascii=False,indent=1))
for k,v in res["axe"].items(): print(k,[(x["id"],x["impact"],x["n"]) for x in v])
print("\n".join(res["notas"]))
