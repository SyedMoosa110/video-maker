#!/usr/bin/env node
/**
 * Reusable 1080x1920 Transparent RGBA Typography & Brand Crest Renderer.
 * Uses Headless Chrome + puppeteer-core (bundled with global `hyperframes` or local `puppeteer-core`).
 *
 * Supports customizable brand palettes (`spec.palette`) and two built-in visual styles:
 *   1. "classic-centered"   — Centered Gradient Display Headline + Accent Divider + Subtext + Pill CTA
 *   2. "editorial-magazine" — Asymmetric Playfair Italic + Bold Display + 5px Brand-Accent Bar Card
 *
 * Usage:
 *   node scripts/render_overlays.mjs --spec _drafts/scenes_spec.json --out-dir _drafts/overlays
 */

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { createRequire } from 'node:module';

function loadPuppeteer() {
  const candidates = [
    path.join(process.cwd(), 'package.json'),
    path.join(os.homedir(), 'AppData', 'Roaming', 'npm', 'node_modules', 'hyperframes', 'package.json'),
    '/usr/local/lib/node_modules/hyperframes/package.json',
    '/opt/homebrew/lib/node_modules/hyperframes/package.json',
  ];
  for (const c of candidates) {
    if (fs.existsSync(c)) {
      try {
        return createRequire(c)('puppeteer-core');
      } catch {}
    }
  }
  throw new Error('puppeteer-core not found. Install hyperframes (`npm i -g hyperframes`) or `npm i puppeteer-core`.');
}

function findChrome() {
  const paths = [
    process.env.CHROME_PATH,
    'C:/Program Files/Google/Chrome/Application/chrome.exe',
    'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/usr/bin/google-chrome',
    '/usr/bin/chromium-browser',
    '/usr/bin/chromium',
  ].filter(Boolean);
  for (const p of paths) {
    if (fs.existsSync(p)) return p;
  }
  throw new Error('Google Chrome / Chromium executable not found. Set CHROME_PATH env var.');
}

function getArg(flag, fallback = null) {
  const idx = process.argv.indexOf(flag);
  return idx !== -1 && process.argv[idx + 1] ? process.argv[idx + 1] : fallback;
}

const specPath = getArg('--spec');
const outDir = getArg('--out-dir', '_drafts/overlays');
const fontsDir = getArg('--fonts-dir', '_drafts/fonts');

if (!specPath || !fs.existsSync(specPath)) {
  console.error('Usage: node scripts/render_overlays.mjs --spec <scenes.json> [--out-dir _drafts/overlays]');
  process.exit(1);
}

const spec = JSON.parse(fs.readFileSync(specPath, 'utf8'));
const styleMode = spec.style || 'classic-centered';
const pal = {
  accent: '#D4AF37',
  accentLight: '#FFF5CC',
  accentDark: '#B88722',
  secondary: '#3B82F6',
  ...(spec.palette || {}),
};
const logoPath = spec.logoPath || 'raw/brand/logo.png';
const logoB64 = fs.existsSync(logoPath) ? fs.readFileSync(logoPath).toString('base64') : '';

fs.mkdirSync(outDir, { recursive: true });

let fontFaceCss = '';
const fontMap = [
  ['CinzelLocal', 'Cinzel.ttf', 'normal'],
  ['MontserratLocal', 'Montserrat.ttf', 'normal'],
  ['PlayfairLocal', 'PlayfairDisplay.ttf', 'normal'],
  ['PlayfairItalicLocal', 'PlayfairDisplay-Italic.ttf', 'italic'],
];
for (const [fam, fn, st] of fontMap) {
  const fp = path.join(fontsDir, fn);
  if (fs.existsSync(fp)) {
    fontFaceCss += `@font-face { font-family: '${fam}'; src: url(data:font/ttf;base64,${fs.readFileSync(fp).toString('base64')}) format('truetype'); font-weight: 100 900; font-style: ${st}; }\n`;
  }
}

const css = `
  :root {
    --accent: ${pal.accent};
    --accent-light: ${pal.accentLight};
    --accent-dark: ${pal.accentDark};
    --secondary: ${pal.secondary};
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body { width: 1080px; height: 1920px; background: transparent !important; overflow: hidden; }

  /* Classic Centered Safe-Zone Layout (Y: 320..1510) */
  .safe-center {
    position: absolute; top: 320px; bottom: 410px; left: 76px; right: 76px;
    display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center;
  }
  .classic-backdrop {
    background: radial-gradient(ellipse at center, rgba(11,11,13,0.64) 0%, rgba(11,11,13,0.26) 64%, rgba(11,11,13,0) 100%);
    padding: 48px 36px; border-radius: 32px; display: flex; flex-direction: column; align-items: center; gap: 24px; width: 100%;
  }
  .eyebrow {
    font-family: 'MontserratLocal', 'Segoe UI', sans-serif; font-weight: 600; font-size: 23px;
    letter-spacing: 0.34em; text-transform: uppercase; color: var(--accent-light);
    text-shadow: 0 4px 18px rgba(0,0,0,0.94); display: flex; align-items: center; gap: 18px;
  }
  .eyebrow::before, .eyebrow::after {
    content: ''; width: 48px; height: 2px;
    background: linear-gradient(90deg, transparent, var(--accent), transparent);
  }
  .gold-headline {
    font-family: 'CinzelLocal', 'MontserratLocal', 'Georgia', serif; font-weight: 800; font-size: 62px;
    line-height: 1.24; letter-spacing: 0.05em; text-transform: uppercase;
    background: linear-gradient(180deg, var(--accent-light) 0%, var(--accent) 58%, var(--accent-dark) 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 10px 24px rgba(0,0,0,0.94));
  }
  .divider {
    width: 240px; height: 2px;
    background: linear-gradient(90deg, transparent, var(--secondary) 22%, var(--accent) 50%, var(--secondary) 78%, transparent);
  }
  .subtext {
    font-family: 'MontserratLocal', 'Segoe UI', sans-serif; font-weight: 500; font-size: 30px;
    line-height: 1.45; letter-spacing: 0.04em; color: #FFFFFF; max-width: 820px;
    text-shadow: 0 6px 20px rgba(0,0,0,0.95);
  }
  .cta-pill {
    margin-top: 10px; padding: 20px 52px; border-radius: 999px;
    background: linear-gradient(135deg, rgba(20,20,28,0.92) 0%, rgba(11,11,13,0.96) 100%);
    border: 2px solid var(--accent); box-shadow: 0 10px 28px rgba(0,0,0,0.92);
    font-family: 'MontserratLocal', 'Segoe UI', sans-serif; font-weight: 700; font-size: 28px;
    letter-spacing: 0.18em; text-transform: uppercase; color: var(--accent-light);
  }

  /* High-Fashion Editorial Magazine Lower-Third Safe-Zone Layout (Y: 940..1360) */
  .editorial-stage {
    position: absolute; top: 940px; left: 78px; right: 78px; display: flex; flex-direction: column;
  }
  .editorial-card {
    width: 100%; padding: 36px 42px 38px 38px;
    background: linear-gradient(125deg, rgba(11,11,13,0.84) 0%, rgba(18,18,24,0.74) 60%, rgba(11,11,13,0.50) 100%);
    border-left: 5px solid var(--accent); border-top: 1px solid rgba(255,255,255,0.18);
    border-right: 1px solid rgba(255,255,255,0.10); border-bottom: 1px solid rgba(255,255,255,0.16);
    border-radius: 4px 22px 22px 4px; box-shadow: 0 22px 50px rgba(0,0,0,0.86);
    display: flex; flex-direction: column; gap: 15px;
  }
  .chapter-row { display: flex; align-items: center; gap: 16px; }
  .chapter-tag {
    font-family: 'MontserratLocal', 'Segoe UI', sans-serif; font-weight: 700; font-size: 20px;
    letter-spacing: 0.30em; text-transform: uppercase; color: var(--accent);
  }
  .chapter-line { flex: 1; height: 1.5px; background: linear-gradient(90deg, var(--accent), var(--secondary), transparent); }
  .italic-lead {
    font-family: 'PlayfairItalicLocal', 'Georgia', serif; font-style: italic; font-size: 44px;
    line-height: 1.22; color: #FFF8E7; text-shadow: 0 4px 18px rgba(0,0,0,0.94);
  }
  .editorial-gold {
    font-family: 'PlayfairLocal', 'CinzelLocal', 'MontserratLocal', serif; font-weight: 800; font-size: 58px;
    line-height: 1.14; letter-spacing: 0.04em; text-transform: uppercase;
    background: linear-gradient(180deg, var(--accent-light) 0%, var(--accent) 62%, var(--accent-dark) 100%);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    filter: drop-shadow(0 6px 18px rgba(0,0,0,0.94));
  }
  .finale-stage {
    position: absolute; top: 490px; left: 74px; right: 74px; display: flex; flex-direction: column; align-items: center; text-align: center;
  }
  .finale-card {
    width: 100%; padding: 46px 40px;
    background: linear-gradient(160deg, rgba(11,11,13,0.86) 0%, rgba(20,20,28,0.80) 52%, rgba(11,11,13,0.88) 100%);
    border: 1.5px solid var(--accent); border-radius: 28px; box-shadow: 0 26px 64px rgba(0,0,0,0.92);
    display: flex; flex-direction: column; align-items: center; gap: 18px;
  }
  .logo-img { width: 230px; height: 230px; object-fit: contain; }
`;

function renderSceneHtml(scene, isFinale) {
  if (isFinale) {
    return `
      <div class="${styleMode === 'editorial-magazine' ? 'finale-stage' : 'safe-center'}">
        <div class="${styleMode === 'editorial-magazine' ? 'finale-card' : 'classic-backdrop'}">
          ${logoB64 ? `<img class="logo-img" src="data:image/png;base64,${logoB64}" />` : ''}
          <div class="gold-headline">${scene.headline || ''}</div>
          <div class="divider"></div>
          ${scene.subtext ? `<div class="${styleMode === 'editorial-magazine' ? 'italic-lead' : 'subtext'}" style="font-size:32px;">${scene.subtext}</div>` : ''}
          ${scene.cta ? `<div class="cta-pill">${scene.cta}</div>` : ''}
        </div>
      </div>`;
  }
  if (styleMode === 'editorial-magazine') {
    return `
      <div class="editorial-stage">
        <div class="editorial-card">
          ${scene.eyebrow ? `<div class="chapter-row"><span class="chapter-tag">${scene.eyebrow}</span><span class="chapter-line"></span></div>` : ''}
          ${scene.leadItalic ? `<div class="italic-lead">${scene.leadItalic}</div>` : ''}
          <div class="editorial-gold">${scene.headline || ''}</div>
          ${scene.subtext ? `<div class="subtext" style="font-size:25px;">${scene.subtext}</div>` : ''}
        </div>
      </div>`;
  }
  return `
    <div class="safe-center">
      <div class="classic-backdrop">
        ${scene.eyebrow ? `<div class="eyebrow">${scene.eyebrow}</div>` : ''}
        <div class="gold-headline">${scene.headline || ''}</div>
        <div class="divider"></div>
        ${scene.subtext ? `<div class="subtext">${scene.subtext}</div>` : ''}
      </div>
    </div>`;
}

const puppeteer = loadPuppeteer();
const browser = await puppeteer.launch({
  executablePath: findChrome(),
  headless: 'new',
  args: ['--no-sandbox', '--disable-gpu', '--font-render-hinting=none'],
});

try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1080, height: 1920, deviceScaleFactor: 1 });
  const scenes = spec.scenes || [];
  for (let i = 0; i < scenes.length; i++) {
    const sc = scenes[i];
    const isFinale = Boolean(sc.isFinale) || i === scenes.length - 1;
    const html = `<!DOCTYPE html><html><head><meta charset="utf-8"/><style>${fontFaceCss}${css}</style></head><body>${renderSceneHtml(sc, isFinale)}</body></html>`;
    await page.setContent(html, { waitUntil: 'domcontentloaded' });
    await page.evaluate(() => document.fonts.ready);
    const outFile = path.join(outDir, sc.file || `ov_${i + 1}.png`);
    await page.screenshot({ path: outFile, omitBackground: true });
    console.log('Rendered overlay:', outFile);
  }
} finally {
  await browser.close();
}
