// Logo fictif « Tonton Braise » : flamme moustachue. usage : node logo.js  -> assets/logo.png
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 900, height: 900 } });
  await p.setContent(`<style>@font-face{font-family:A;src:url(data:font/ttf;base64,${require('fs').readFileSync('../../miniatures/polices/Anton-Regular.ttf').toString('base64')})}body{margin:0;background:transparent}</style>
  <svg width="900" height="900" viewBox="0 0 900 900"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFC531"/><stop offset=".55" stop-color="#FF7A1A"/><stop offset="1" stop-color="#E8330F"/></linearGradient></defs>
  <path d="M455 20C490 130 640 200 640 370C640 490 560 560 450 560C340 560 260 490 260 375C260 300 300 250 335 205C345 250 362 275 390 285C375 190 395 95 455 20Z" fill="url(#g)"/>
  <path d="M455 270C475 330 545 360 545 440C545 505 505 540 450 540C395 540 355 505 355 445C355 395 385 370 405 345C412 370 422 380 437 384C430 340 437 300 455 270Z" fill="#FFE08A" opacity=".55"/>
  <circle cx="395" cy="392" r="17" fill="#1a0d08"/><circle cx="505" cy="392" r="17" fill="#1a0d08"/><circle cx="401" cy="386" r="5" fill="#fff"/><circle cx="511" cy="386" r="5" fill="#fff"/>
  <path d="M450 452C425 418 370 420 345 452C328 473 300 474 284 458C290 505 335 522 375 512C410 503 435 485 450 470C465 485 490 503 525 512C565 522 610 505 616 458C600 474 572 473 555 452C530 420 475 418 450 452Z" fill="#1a0d08"/>
  <text x="450" y="745" text-anchor="middle" font-family="A" font-size="168" fill="#FFF6E6" textLength="800" lengthAdjust="spacingAndGlyphs">TONTON BRAISE</text>
  <rect x="50" y="793" width="180" height="7" rx="3" fill="#FF7A1A"/><rect x="670" y="793" width="180" height="7" rx="3" fill="#FF7A1A"/>
  <text x="450" y="818" text-anchor="middle" font-family="A" font-size="54" letter-spacing="5" fill="#FF9A3D">BURGERS AU FEU</text></svg>`);
  await p.waitForTimeout(300); await p.screenshot({ path: 'assets/logo.png', omitBackground: true }); await b.close();
})();
