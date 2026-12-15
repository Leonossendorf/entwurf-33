// Startseite: Kopfzeile, Fashion · Food · Fun, Karte, Jobs, Kontaktformular und das Schaufenster oben (Logo wählen, Bild wechselt).
import { $, $$, clamp, start, run, onTick, scrollToY, lenis } from './common.js?v=20261215163338';

start();
const hero = document.body.dataset.hero, nav = $('#nav'), top = $('#start');

// Fashion · Food · Fun: die drei Tropfen fließen nur durch Scrollen zusammen, nie von selbst
const ff = $('#dach'), st = ff && $('[data-ffp]', ff);
if (st) {
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches; let ffT = 0;
  const ffSet = () => {
    ffT = 0; let p = 1;
    if (!still) { const r = st.getBoundingClientRect(); p = clamp((innerHeight * +st.dataset.o - (r.top + r.height * +st.dataset.a)) / (innerHeight * +st.dataset.b)); }
    ff.style.setProperty('--p', p.toFixed(3));
  };
  const goo = () => { const d = $('.fb-d'), f = $('#ffGoo feGaussianBlur'); if (d && f && d.offsetWidth) f.setAttribute('stdDeviation', (d.offsetWidth * .048).toFixed(1)); };
  addEventListener('resize', () => { goo(); ffSet(); });
  addEventListener('scroll', () => { if (!ffT) ffT = requestAnimationFrame(ffSet); }, { passive: true });
  goo(); ffSet();
}

// Karte: Orte nach Breiten- und Längengrad setzen (gleicher Ausschnitt wie tools/karte.py)
const S = 51.22, N = 52.78, W = 6.15, E = 10.85;
for (const el of $$('#kMap [data-lat]')) {
  const x = (+el.dataset.lon - W) / (E - W) * 100;
  el.style.left = x.toFixed(2) + '%'; el.style.top = ((N - +el.dataset.lat) / (N - S) * 100).toFixed(2) + '%';
}
// Schild nach links klappen, wenn es rechts aus der Karte ragen würde
const kMap = $('#kMap'), klappen = () => { const m = kMap.getBoundingClientRect(); for (const p of $$('.k-pin[data-lat]')) { p.classList.remove('links'); if (p.dataset.seite === 'links' || p.getBoundingClientRect().right > m.right - 8) p.classList.add('links'); } };
klappen(); addEventListener('resize', klappen); addEventListener('load', klappen);
const pins = $$('.k-pin'), orte = $$('.k-ort');
for (const p of pins) p.addEventListener('click', () => {
  for (const q of pins) q.classList.toggle('on', q === p);
  for (const o of orte) o.classList.toggle('on', o.dataset.ort === p.dataset.ort);
});

// Jobs und Kontakt: „Jetzt bewerben“ stellt das Formular auf Bewerbung
const form = $('#form'), thema = $('#fThema'), stelle = $('#fStelle'), note = $('#fNote');
const jobFelder = () => { for (const el of $$('.only-job', form)) el.hidden = thema.value !== 'Bewerbung'; };
thema.addEventListener('change', jobFelder);
for (const a of $$('a[data-job]')) a.addEventListener('click', () => { thema.value = 'Bewerbung'; stelle.value = a.dataset.job; jobFelder(); });
const geladen = Date.now(), senden = $('#fSend'), NOTE = note.innerHTML;
form.addEventListener('submit', async e => {
  e.preventDefault();
  const d = new FormData(form);
  d.append('dauer', String(Date.now() - geladen));
  d.append('id', crypto.randomUUID ? crypto.randomUUID() : '10000000-1000-4000-8000-100000000000'.replace(/[018]/g, c => (c ^ crypto.getRandomValues(new Uint8Array(1))[0] & 15 >> c / 4).toString(16)));
  d.append('seite', location.pathname);
  if (thema.value !== 'Bewerbung') d.delete('unterlagen');
  senden.disabled = true; note.classList.remove('fehler'); note.textContent = 'Wird gesendet …';
  try {
    const r = await fetch('https://genussmanufaktur-kontakt.leon-ossendorf.workers.dev/api/kontakt', { method: 'POST', body: d });
    const j = await r.json().catch(() => ({}));
    if (!r.ok) throw new Error(j.errors ? Object.values(j.errors).join(' ') : (j.error || 'Der Versand hat leider nicht geklappt. Bitte schreib an info@frooters.eu.'));
    form.reset(); jobFelder();
    note.textContent = 'Danke! Deine Nachricht ist angekommen. Wir melden uns so schnell wie möglich.';
  } catch (err) {
    note.classList.add('fehler');
    note.textContent = err.message && !/fetch|network/i.test(err.message) ? err.message : 'Der Versand hat leider nicht geklappt. Bitte schreib an info@frooters.eu oder ruf an: 02553 79205.';
  } finally { senden.disabled = false; }
});

// Logo wählen, das große Bild wechselt
if (hero === 'b') {
  const tabs = $$('.hb-tab[data-w]'), slides = $$('.hb-slide'), sub = $('#hbSub'), go = $('#hbGo');
  let cur = 'frooters', timer = 0;
  const wahl = w => {
    if (w === cur) return; cur = w;
    for (const t of tabs) t.classList.toggle('on', t.dataset.w === w);
    for (const s of slides) { const on = s.dataset.w === w; if (on) for (const i of $$('img[data-src]', s)) { i.src = i.dataset.src; i.removeAttribute('data-src'); } s.classList.toggle('on', on); }
    const t = tabs.find(t => t.dataset.w === w);
    sub.classList.add('sw'); clearTimeout(timer);
    timer = setTimeout(() => { sub.textContent = t.dataset.t; sub.classList.remove('sw'); }, 220);
    go.href = t.getAttribute('href'); go.firstChild.textContent = `${t.dataset.zu} ${t.dataset.n} `;
    top.dataset.w = w;
  };
  for (const t of tabs) {
    t.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') wahl(t.dataset.w); });
    t.addEventListener('focus', () => wahl(t.dataset.w));
    t.addEventListener('click', e => { if (t.dataset.w !== cur) { e.preventDefault(); wahl(t.dataset.w); } });
  }
  // die übrigen Bilder nach dem ersten Aufbau vorladen, damit der Wechsel sofort sitzt
  addEventListener('load', () => setTimeout(() => { for (const i of $$('.hb-slide img[data-src]')) { const p = new Image(); p.src = i.dataset.src; } }, 600), { once: true });
}

onTick(() => {
  nav.classList.toggle('bar', top.getBoundingClientRect().bottom < 70);

});
run();
