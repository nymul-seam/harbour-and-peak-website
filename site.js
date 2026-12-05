/* Harbour & Peak — behaviour. No trackers, no network requests; only a session flag and an optional plan draft are stored locally. */
{
const $ = (s, el = document) => el.querySelector(s);
const $$ = (s, el = document) => [...el.querySelectorAll(s)];
const root = document.documentElement, body = document.body;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const money = n => '$' + Math.round(n).toLocaleString('en-AU');
const wait = ms => new Promise(r => setTimeout(r, ms));
const store = { get(k) { try { return JSON.parse(sessionStorage.getItem(k)); } catch (e) { return null; } }, set(k, v) { try { sessionStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };
const toast = msg => { const t = $('.toast'); if (!t) return; t.textContent = msg; t.classList.add('show'); clearTimeout(toast.t); toast.t = setTimeout(() => t.classList.remove('show'), 2600); };

/* ---------- sound: "Derwent Nocturne", an original motif synthesised in the browser ---------- */
const Sound = (() => {
  let ctx = null, out = null, loopT = null;
  const hz = n => 440 * Math.pow(2, (n - 69) / 12);
  const init = () => {
    if (ctx) return true;
    const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return false;
    ctx = new AC(); out = ctx.createGain(); out.gain.value = 0;
    const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = 2200;
    const verb = ctx.createConvolver(), len = ctx.sampleRate * 4, ir = ctx.createBuffer(2, len, ctx.sampleRate);
    for (let c = 0; c < 2; c++) { const d = ir.getChannelData(c); for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / len, 3); }
    verb.buffer = ir; const wet = ctx.createGain(); wet.gain.value = .7;
    out.connect(lp); lp.connect(ctx.destination); out.connect(verb); verb.connect(wet); wet.connect(ctx.destination);
    return true;
  };
  const pad = (ns, t, d) => ns.forEach((n, i) => ['sine', 'triangle'].forEach((ty, k) => {
    const o = ctx.createOscillator(), g = ctx.createGain(), pk = k ? .011 : .026;
    o.type = ty; o.frequency.value = hz(n); o.detune.value = (k ? 5 : -4) + (i % 2 ? 2 : -2);
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(pk, t + 2.2); g.gain.setValueAtTime(pk, t + d - 2); g.gain.linearRampToValueAtTime(0, t + d);
    o.connect(g); g.connect(out); o.start(t); o.stop(t + d + .1);
  }));
  const keyNote = (n, t, v) => { /* soft felt-piano: triangle + octave sine with fast decay */
    const a = ctx.createOscillator(), b = ctx.createOscillator(), g = ctx.createGain(), g2 = ctx.createGain();
    a.type = 'triangle'; b.type = 'sine'; a.frequency.value = hz(n); b.frequency.value = hz(n + 12); g2.gain.value = .18;
    g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(v, t + .015); g.gain.exponentialRampToValueAtTime(.0001, t + 2.8);
    a.connect(g); b.connect(g2); g2.connect(g); g.connect(out); a.start(t); b.start(t); a.stop(t + 3); b.stop(t + 3);
  };
  const phrase = t => {
    pad([50, 57, 61, 64, 66], t, 5.6); pad([47, 54, 57, 62, 64], t + 4.8, 5.6); pad([43, 50, 54, 57, 62], t + 9.6, 6);
    const mel = [[74, 0], [73, .9], [69, 1.8], [66, 3.0], [71, 4.9], [69, 5.8], [66, 6.7], [64, 7.9], [67, 9.7], [66, 10.6], [62, 11.5], [69, 12.9]];
    mel.forEach(([n, d]) => keyNote(n, t + .5 + d, .045));
  };
  const ramp = (v, s) => { const t = ctx.currentTime; out.gain.cancelScheduledValues(t); out.gain.setValueAtTime(out.gain.value, t); out.gain.linearRampToValueAtTime(v, t + s); };
  return {
    play() { if (!init()) return false; ctx.resume(); ramp(.9, 1.5); phrase(ctx.currentTime + .05); return true; },
    loop(on) {
      if (on) { if (!init()) return false; ctx.resume(); ramp(.85, 2); phrase(ctx.currentTime + .05); clearInterval(loopT); loopT = setInterval(() => phrase(ctx.currentTime + .05), 15200); return true; }
      clearInterval(loopT); if (ctx) ramp(0, 1.6); return false;
    }
  };
})();
const amb = $('[data-amb]');
amb?.addEventListener('click', () => {
  const on = amb.getAttribute('aria-pressed') !== 'true', ok = Sound.loop(on);
  amb.setAttribute('aria-pressed', String(on && ok)); amb.setAttribute('aria-label', on && ok ? 'Turn music off' : 'Play music');
});

/* ---------- header + menu ---------- */
const top = $('.top'), nav = $('.nav'), menuBtn = $('.menu-btn');
const onScroll = () => top?.classList.toggle('solid', scrollY > 40 || nav?.classList.contains('open'));
addEventListener('scroll', onScroll, { passive: true }); onScroll();
menuBtn?.addEventListener('click', () => { const o = !nav.classList.contains('open'); nav.classList.toggle('open', o); menuBtn.setAttribute('aria-expanded', String(o)); onScroll(); });
addEventListener('keydown', e => { if (e.key === 'Escape' && nav?.classList.contains('open')) { nav.classList.remove('open'); menuBtn.setAttribute('aria-expanded', 'false'); menuBtn.focus(); onScroll(); } });

/* ---------- reveals ---------- */
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
$$('.fade').forEach(el => reduce ? el.classList.add('in') : io.observe(el));
$$('[data-year]').forEach(el => { el.textContent = new Date().getFullYear(); });

/* ---------- hero + intro ---------- */
const hero = $('.hero');
const startHero = () => hero?.classList.add('go');
const intro = $('.intro');
if (intro && root.classList.contains('intro-on')) {
  let done = false; const hello = $('.hello', intro);
  const close = (d = 0) => {
    if (done) return; done = true; store.set('hp-intro', 1);
    setTimeout(() => { intro.classList.add('out'); setTimeout(() => { root.classList.remove('intro-on'); intro.remove(); startHero(); $('#main')?.focus({ preventScroll: true }); }, 1200); }, d);
  };
  $('[data-sound]', intro).addEventListener('click', () => { Sound.play(); hello.textContent = 'Welcome to Hobart. Your day is about to begin.'; close(4200); });
  $('[data-quiet]', intro).addEventListener('click', () => { hello.textContent = 'Welcome to Hobart.'; close(1200); });
  $('.skip-intro', intro).addEventListener('click', () => close(0));
  intro.addEventListener('keydown', e => { if (e.key === 'Escape') close(0); });
  setTimeout(() => $('[data-sound]', intro)?.focus({ preventScroll: true }), 4200);
  setTimeout(() => close(0), 20000);
} else { intro?.remove(); startHero(); }

/* ---------- costing (journey finale + packages page) ---------- */
const PK = {
  classic: { name: 'Classic Day', adult: 295, items: [
    ['Chauffeured coach and local guide', '7:30 am to 8:30 pm, small group', 135],
    ['Bruny Island car ferry', 'Return crossing of the channel', 30],
    ['Summit hospitality on kunanyi', 'Coffee and leatherwood honey shortbread', 15],
    ['Lunch at Mako Seafood', 'The Tassie fish basket and a soft drink', 45],
    ['Battery Point afternoon tea', 'Bakery café, tea or coffee', 25],
    ['Planning, insurance and your journal map', 'A printed keepsake of the day', 45]],
    extra: [['Dinner in Salamanca Place', 'We reserve a table; you choose and pay', 'Your own expense']] },
  signature: { name: 'Signature Day', adult: 425, items: [
    ['Chauffeured coach and local guide', '7:30 am to 8:30 pm, small group', 135],
    ['Bruny Island car ferry', 'Return crossing of the channel', 30],
    ['Summit hospitality on kunanyi', 'Coffee and leatherwood honey shortbread', 15],
    ['Lunch at Mako Seafood', 'The Tassie fish basket and a soft drink', 45],
    ['Battery Point afternoon tea', 'Bakery café, tea or coffee', 25],
    ['Planning, insurance and your journal map', 'A printed keepsake of the day', 45],
    ['Bruny oyster and cheese tasting', 'Half a dozen oysters and two island cheeses', 35],
    ['Three-course dinner in Salamanca', 'Matched with Tasmanian wines', 95]],
    extra: [['Hotel chauffeur pick-up and drop-off', 'Anywhere in central Hobart', 'Included']] },
  private: { name: 'Private Charter', flat: 2450, cap: 6, items: [
    ['Private vehicle and personal guide', 'Your start time, your order, your pace', 1250],
    ['Bruny ferry, oyster and cheese tastings', 'For up to six guests', 240],
    ['Lunch and three-course dinner with wine', 'For up to six guests', 840],
    ['Summit hospitality and afternoon tea', 'For up to six guests', 120]],
    extra: [['Hotel chauffeur pick-up and drop-off', 'Anywhere in greater Hobart', 'Included']] }
};
const childPrice = a => Math.round(a * .7);
function costing(el) {
  const saved = store.get('hp-plan') || {};
  const st = { k: PK[location.hash.slice(1)] ? location.hash.slice(1) : (saved.k || el.dataset.default || 'signature'), a: saved.a || 2, c: saved.c || 0 };
  const tabs = $$('.tabs button', el), led = $('.ledger', el), tot = $('.total', el), form = $('.formula', el), reserve = $('[data-reserve]', el), cap = $('.capnote', el);
  const render = () => {
    const p = PK[st.k];
    if (p.flat && st.a + st.c > p.cap) { st.c = Math.max(0, p.cap - st.a); if (st.a > p.cap) st.a = p.cap; }
    tabs.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.k === st.k)));
    led.textContent = '';
    const line = (t, s, v, cls) => { const li = document.createElement('li'); if (cls) li.className = cls; const a = document.createElement('span'), sm = document.createElement('small'), b = document.createElement('span'); a.textContent = t; sm.textContent = s; a.append(sm); b.textContent = v; li.append(a, b); led.append(li); };
    p.items.forEach(([t, s, v]) => line(t, s, money(v)));
    p.extra.forEach(([t, s, v]) => line(t, s, v, 'incl'));
    let total, f;
    if (p.flat) { total = p.flat; f = `Private charter for ${st.a + st.c} guest${st.a + st.c > 1 ? 's' : ''} (up to ${p.cap})`; }
    else {
      total = st.a * p.adult + st.c * childPrice(p.adult);
      f = `${st.a} adult${st.a > 1 ? 's' : ''} × ${money(p.adult)}` + (st.c ? ` + ${st.c} child${st.c > 1 ? 'ren' : ''} × ${money(childPrice(p.adult))}` : '');
    }
    tot.textContent = money(total); form.textContent = f;
    $('.out-a', el).value = st.a; $('.out-c', el).value = st.c;
    if (cap) cap.textContent = p.flat ? 'Private Charter covers up to six guests in one vehicle.' : 'Per-guest prices shown above. Children aged 5 to 15 pay 30% less.';
    if (reserve) reserve.href = 'contact.html#' + st.k;
    store.set('hp-plan', { k: st.k, a: st.a, c: st.c, total });
  };
  tabs.forEach(b => b.addEventListener('click', () => { st.k = b.dataset.k; render(); }));
  $$('[data-step]', el).forEach(b => b.addEventListener('click', () => {
    const [w, d] = b.dataset.step.split(':'), p = PK[st.k], max = p.flat ? p.cap : (w === 'a' ? 8 : 6);
    st[w] = Math.max(w === 'a' ? 1 : 0, Math.min(max, st[w] + +d));
    if (p.flat && st.a + st.c > p.cap) st[w] -= 1;
    render();
  }));
  render();
}
$$('[data-costing]').forEach(costing);

/* ---------- the journey ---------- */
const jr = $('#journey');
if (jr) {
  const svg = $('svg.map', jr), coach = $('.coach', svg), trails = $$('.route-trail', svg), stops = $$('.stop', svg);
  const sheets = $$('.sheet[data-i]'), costs = $('#costs'), card = $('.startcard', jr);
  const st = { sb: $('.status small', jr), b: $('.status b', jr), s: $('.status span', jr) };
  const pips = $$('.pips button', jr), pauseBtn = $('[data-pause]', jr);
  const LEGS = JSON.parse(jr.dataset.legs);
  const VB0 = { x: 170, y: 170, w: 560, h: 820 };
  let vb = { ...VB0 }, run = 0, paused = false, at = -1;

  const scaleAll = () => {
    const k = vb.w / Math.max(1, svg.clientWidth);
    svg.classList.toggle('near', vb.w < 260);
    trails.forEach(t => { t.style.strokeWidth = (2.6 * k).toFixed(3); });
    $$('[data-at]', svg).forEach(g => { const [x, y] = g.dataset.at.split(',').map(Number); g.setAttribute('transform', `translate(${x} ${y}) scale(${k.toFixed(4)})`); });
  };
  const fit = r => { /* expand a box to the viewport's aspect */
    const a = svg.clientWidth / Math.max(1, svg.clientHeight);
    let { x, y, w, h } = r; const cx = x + w / 2, cy = y + h / 2;
    if (w / h < a) w = h * a; else h = w / a;
    return { x: cx - w / 2, y: cy - h / 2 + h * .03, w, h };
  };
  const setVB = v => { vb = v; svg.setAttribute('viewBox', `${v.x.toFixed(2)} ${v.y.toFixed(2)} ${v.w.toFixed(2)} ${v.h.toFixed(2)}`); scaleAll(); };
  const ease = t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2;
  const camera = (to, ms = 1100) => new Promise(res => {
    if (reduce) { setVB(to); return res(); }
    const from = { ...vb }, t0 = performance.now();
    const f = now => { const p = Math.min(1, (now - t0) / ms), e = ease(p); setVB({ x: from.x + (to.x - from.x) * e, y: from.y + (to.y - from.y) * e, w: from.w + (to.w - from.w) * e, h: from.h + (to.h - from.h) * e }); p < 1 ? requestAnimationFrame(f) : res(); };
    requestAnimationFrame(f);
  });
  const boxOf = (el, pad, minW) => { const b = el.getBBox(); const w = Math.max(b.width * (1 + pad), minW), h = Math.max(b.height * (1 + pad), minW * .7); return fit({ x: b.x + b.width / 2 - w / 2, y: b.y + b.height / 2 - h / 2, w, h }); };
  const around = (x, y, w) => fit({ x: x - w / 2, y: y - w * .35, w, h: w * .7 });
  const placeCoach = (x, y) => { coach.dataset.at = `${x},${y}`; scaleAll(); };
  const status = (small, big, line) => { st.sb.textContent = small; st.b.textContent = big; st.s.textContent = line; };
  const mark = i => {
    stops.forEach((s, j) => { s.classList.toggle('done', j < i); s.classList.toggle('active', j === i); });
    pips.forEach((p, j) => { p.classList.toggle('done', j < i); p.toggleAttribute('aria-current', j === i); });
  };
  const resetTrails = upto => trails.forEach((t, j) => { const L = t.getTotalLength(); t.style.strokeDasharray = L; t.style.strokeDashoffset = j < upto ? 0 : L; });
  const holdWhilePaused = async id => { while (paused && id === run) await wait(150); };

  const travel = async (i, id) => {
    const leg = LEGS[i], path = trails[i], L = path.getTotalLength();
    status(leg.when, leg.to, 'En route · ' + leg.label);
    await camera(boxOf(path, .6, 120), 1200); if (id !== run) return false;
    const dur = reduce ? 0 : Math.max(2200, Math.min(6000, L * 9));
    await new Promise(res => {
      if (!dur) { const p = path.getPointAtLength(L); placeCoach(p.x, p.y); path.style.strokeDashoffset = 0; return res(); }
      let t0 = performance.now(), pausedAt = 0;
      const f = now => {
        if (id !== run) return res();
        if (paused) { if (!pausedAt) pausedAt = now; return requestAnimationFrame(f); }
        if (pausedAt) { t0 += now - pausedAt; pausedAt = 0; }
        const p = Math.min(1, (now - t0) / dur), e = ease(p), pt = path.getPointAtLength(L * e);
        placeCoach(pt.x, pt.y); path.style.strokeDashoffset = L * (1 - e);
        p < 1 ? requestAnimationFrame(f) : res();
      };
      requestAnimationFrame(f);
    });
    if (id !== run) return false;
    if (leg.stop != null) { const s = stops[leg.stop]; const [x, y] = s.dataset.at.split(',').map(Number); await camera(around(x, y, leg.zoom || 110), 1000); }
    return id === run;
  };

  /* sheets: open, read, scroll to the end and it returns you to the map */
  let openSheetEl = null;
  const openSheet = el => new Promise(res => {
    openSheetEl = el; el.scrollTop = 0; el.classList.add('open'); body.classList.add('locked'); el.setAttribute('aria-hidden', 'false');
    setTimeout(() => $('h2', el)?.focus({ preventScroll: true }), 300);
    const end = $('.endzone', el); let timer = null;
    const finish = () => {
      clearTimeout(timer); eio.disconnect(); document.removeEventListener('keydown', key);
      el.classList.remove('open'); body.classList.remove('locked'); el.setAttribute('aria-hidden', 'true'); end?.classList.remove('counting');
      openSheetEl = null; setTimeout(() => { $('.status', jr)?.focus({ preventScroll: true }); res(); }, reduce ? 0 : 900);
    };
    const eio = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting && e.intersectionRatio > .8) { end.classList.add('counting'); clearTimeout(timer); timer = setTimeout(finish, 2400); }
      else { end.classList.remove('counting'); clearTimeout(timer); }
    }), { root: el, threshold: [0, .8, 1] });
    if (end && !end.hasAttribute('data-manual')) eio.observe(end);
    const key = e => {
      if (e.key === 'Escape') { e.preventDefault(); finish(); }
      if (e.key === 'Tab') { const f = $$('a[href],button:not([disabled]),input,select,textarea,[tabindex="-1"]', el).filter(x => x.offsetParent !== null || x === document.activeElement); if (!f.length) return; const a = f[0], z = f[f.length - 1]; if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
    };
    document.addEventListener('keydown', key);
    $$('[data-close]', el).forEach(b => { b.onclick = finish; });
  });

  const go = async (from = at + 1) => {
    const id = ++run; paused = false; pauseBtn.setAttribute('aria-pressed', 'false');
    card?.classList.add('gone'); body.classList.add('journeying');
    for (let i = from; i < LEGS.length; i++) {
      await holdWhilePaused(id); if (id !== run) return;
      if (!(await travel(i, id))) return;
      const leg = LEGS[i];
      if (leg.stop != null) {
        at = leg.stop; mark(at); status(leg.when, leg.to, `Stop ${at + 1} of ${stops.length} · ${leg.blurb}`);
        await wait(reduce ? 0 : 500); if (id !== run) return;
        await openSheet(sheets[at]); if (id !== run) return;
        await wait(reduce ? 0 : 400);
      }
    }
    if (id !== run) return;
    mark(stops.length); status('8:30 pm', 'Your day, costed', 'Back at Brooke Street Pier. Here is what your day includes.');
    await camera(fit(VB0), 1400); if (id !== run) return;
    await openSheet(costs); if (id !== run) return;
    body.classList.remove('journeying'); status('Journey complete', 'Until next time, Hobart', 'Replay the journey, or reserve your date.');
    card?.classList.remove('gone'); card?.classList.add('done');
  };
  const reset = async () => {
    run++; at = -1; mark(-1); resetTrails(0);
    const [x, y] = $('.pier', svg).dataset.at.split(',').map(Number); placeCoach(x, y);
    setVB(fit(VB0)); status('7:30 am', 'Brooke Street Pier', 'Your day begins on Franklin Wharf.');
  };
  const jump = async i => { /* go straight to a stop */
    const id = ++run; at = i; resetTrails(LEGS.findIndex(l => l.stop === i) + 1);
    const s = stops[i], [x, y] = s.dataset.at.split(',').map(Number); placeCoach(x, y); mark(i);
    card?.classList.add('gone'); body.classList.add('journeying');
    const leg = LEGS.find(l => l.stop === i); status(leg.when, leg.to, `Stop ${i + 1} of ${stops.length} · ${leg.blurb}`);
    await camera(around(x, y, leg.zoom || 110), 900); if (id !== run) return;
    await openSheet(sheets[i]); if (id !== run) return;
    go(LEGS.findIndex(l => l.stop === i) + 1);
  };

  reset();
  addEventListener('resize', () => { if (!openSheetEl) setVB(fit(vb)); });
  $$('[data-begin]').forEach(b => b.addEventListener('click', async e => {
    e.preventDefault(); jr.scrollIntoView({ behavior: reduce ? 'auto' : 'smooth' });
    if (card?.classList.contains('done')) { card.classList.remove('done'); await reset(); }
    await wait(reduce ? 0 : 900); if (at === -1) go(0); else go();
  }));
  pauseBtn.addEventListener('click', () => { paused = !paused; pauseBtn.setAttribute('aria-pressed', String(paused)); pauseBtn.setAttribute('aria-label', paused ? 'Resume the journey' : 'Pause the journey'); toast(paused ? 'Journey paused' : 'Journey resumed'); });
  $('[data-replay]', jr).addEventListener('click', async () => { await reset(); card?.classList.remove('done'); await wait(400); go(0); });
  $('[data-costs]', jr).addEventListener('click', async () => { run++; card?.classList.add('gone'); await openSheet(costs); });
  pips.forEach((p, i) => p.addEventListener('click', () => jump(i)));
  $$('.stop', svg).forEach((s, i) => { s.addEventListener('click', () => jump(i)); s.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); jump(i); } }); });
  if (reduce && svg.pauseAnimations) svg.pauseAnimations();
}

/* ---------- reservation enquiry ---------- */
const form = $('#enquiry');
if (form) {
  const plan = store.get('hp-plan') || {}, hk = location.hash.slice(1);
  const sel = $('#f-pkg', form); if (PK[hk]) sel.value = hk; else if (plan.k) sel.value = plan.k;
  if (plan.a) $('#f-adults', form).value = plan.a; if (plan.c != null) $('#f-children', form).value = plan.c;
  const d = new Date(); d.setDate(d.getDate() + 2);
  $('#f-date', form).min = `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const sum = $('.summary', form), err = $('.err', form);
  const build = () => {
    const f = new FormData(form), name = String(f.get('name') || '').trim(), email = String(f.get('email') || '').trim(), date = f.get('date');
    if (!name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || !date) { err.textContent = 'Please add your name, a valid email address and your preferred date.'; return null; }
    err.textContent = '';
    const p = PK[f.get('pkg')], a = +f.get('adults') || 1, c = +f.get('children') || 0;
    const est = p.flat ? p.flat : a * p.adult + c * childPrice(p.adult);
    const when = new Date(date + 'T00:00').toLocaleDateString('en-AU', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });
    return [`Good day Harbour & Peak,`, ``, `I'd like to reserve a journey.`, `Package: ${p.name}`, `Date: ${when}`, `Guests: ${a} adult(s), ${c} child(ren)`, `Estimated total: ${money(est)} AUD`,
      ``, `Name: ${name}`, `Email: ${email}`, f.get('phone') ? `Phone: ${f.get('phone')}` : '', f.get('hotel') ? `Staying at: ${f.get('hotel')}` : '', f.get('notes') ? `Notes: ${f.get('notes')}` : ''].filter((x, i) => x !== '' || i < 3).join('\n');
  };
  form.addEventListener('submit', e => {
    e.preventDefault(); const t = build(); if (!t) return;
    sum.textContent = t; sum.classList.add('show');
    $('[data-mail]', form).href = `mailto:${form.dataset.email}?subject=${encodeURIComponent('Reservation enquiry')}&body=${encodeURIComponent(t)}`;
    $('[data-sms]', form).href = `sms:${form.dataset.sms}?&body=${encodeURIComponent(t)}`;
    $('.send', form).classList.remove('hide'); toast('Your enquiry is ready to send');
  });
  $('[data-copy]', form).addEventListener('click', async () => { const t = build(); if (!t) return; sum.textContent = t; sum.classList.add('show'); try { await navigator.clipboard.writeText(t); toast('Copied to your clipboard'); } catch (e) { toast('Select the text below to copy it'); } });
}

/* ---------- FAQ search ---------- */
const q = $('#faq-q');
q?.addEventListener('input', () => {
  const v = q.value.trim().toLowerCase(); let n = 0;
  $$('.faq details').forEach(d => { const hit = !v || d.textContent.toLowerCase().includes(v); d.classList.toggle('hide', !hit); n += hit; });
  $('.empty').style.display = n ? 'none' : 'block';
});
}
