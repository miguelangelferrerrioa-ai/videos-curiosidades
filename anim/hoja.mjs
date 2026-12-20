// Fotogramas de prueba de una composición (un solo empaquetado y un solo navegador) + hoja de contactos.
// Uso: node hoja.mjs <Id> <carpeta> <escala> <seg1> <seg2> ...
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition, openBrowser} from '@remotion/renderer';
const [id, dir, esc, ...ts] = process.argv.slice(2);
const inputProps = process.env.LETRA ? {letra: process.env.LETRA} : {};
const serveUrl = await bundle({entryPoint: 'src/index.ts'});
const browser = await openBrowser('chrome', {chromiumOptions: {gl: 'angle'}});
const comp = await selectComposition({serveUrl, id, inputProps, puppeteerInstance: browser, chromiumOptions: {gl: 'angle'}});
for (const t of ts) {
  const frame = Math.min(comp.durationInFrames - 1, Math.round(parseFloat(t) * comp.fps));
  await renderStill({composition: comp, serveUrl, inputProps, output: `${dir}/t${String(t).padStart(5, '0')}.jpg`, frame, scale: parseFloat(esc), imageFormat: 'jpeg', jpegQuality: 85, puppeteerInstance: browser, chromiumOptions: {gl: 'angle'}});
  console.log('ok', t);
}
await browser.close({silent: true});
