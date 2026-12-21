"""Build times/<id>/<pdf> for every issue in times/index.json (or only the ids given).
Run from the site root with a local server on PORT serving the site."""
import asyncio, json, sys
from playwright.async_api import async_playwright
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8770
only = set(sys.argv[2:])
async def main():
    ix = json.load(open('times/index.json'))['issues']
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={'width': 1100, 'height': 1400})
        errs = []; pg.on('pageerror', lambda e: errs.append(str(e)))
        for it in ix:
            if only and it['id'] not in only: continue
            await pg.goto(f"http://localhost:{PORT}/index.html#times/{it['id']}")
            await pg.wait_for_function("document.querySelectorAll('#tBody article img').length>=4")
            await pg.evaluate("Promise.all([...document.querySelectorAll('#tBody img')].map(i=>i.complete?1:new Promise(r=>{i.onload=i.onerror=r})))")
            await pg.evaluate("document.querySelectorAll('#tBody img').forEach(i=>i.loading='eager')")
            await pg.wait_for_timeout(600)
            await pg.emulate_media(media='print')
            out = f"times/{it['id']}/{it['pdf']}"
            await pg.pdf(path=out, format='A4', print_background=True, margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
            await pg.emulate_media(media='screen'); print('wrote', out)
        await b.close(); print('errors', errs)
asyncio.run(main())
