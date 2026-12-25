// Page language, trailer and a small "memorise and slam" drill based on the game.
'use strict';
const $ = id => document.getElementById(id);

// ---------- Language (English in the HTML, Spanish here) ----------
const ES = {
  h1a: 'Memoriza.', h1b: 'Cambia.', h1c: '¡Slam!',
  navTry: 'Pruébalo', navRules: 'Reglas', endTitle: 'Te toca.',
  intro: 'Un juego de cartas gratuito de memoria y reflejos para 2 a 6 jugadores.',
  playWeb: 'Jugar en el navegador', playAndroid: 'Descargar en Google Play',
  tryTitle: '¿Tienes reflejos?',
  tryText: 'Memoriza tus cartas. Cuando caiga en el descarte una del mismo valor, toca la tuya antes que el mapache. Aquí ves las cuatro. Quédate sin cartas para pasar de ronda.',
  round: 'Ronda', score: 'Puntos', rival: 'Rival', you: 'Tú',
  ready: '¿Listo para hacer Slam?', start: 'Empezar', full: 'Jugar al juego completo',
  keys: 'Con teclado, las teclas 1 a 6 golpean la carta de esa posición.',
  howTitle: 'Cómo se juega',
  s1t: 'Memoriza', s1: 'Recibes cuatro cartas boca abajo y ves dos una sola vez.',
  s2t: 'Cambia o descarta', s2: 'Roba una carta. Cámbiala por una tuya o tírala al descarte.',
  s3t: 'Haz Slam', s3: '¿Mismo valor que el descarte? Arrastra la tuya encima. Si aciertas, una carta menos. Si fallas, una más.',
  s4t: 'Gana', s4: 'Anuncia la última vuelta cuando creas que vas ganando. Gana quien menos puntos tenga: el as vale 1, el rey 13 y el comodín −1.',
  powersTitle: 'Seis poderes',
  p8: 'Mira una carta de un rival.', p9: 'Intercambia cartas de dos rivales sin verlas.',
  p10: 'Mira cartas de dos rivales y decide si las cambias.', p11: 'Mira una de las tuyas.',
  p12: 'Cambia una tuya por una de un rival sin verlas.', p13: 'Mira una tuya y una de un rival, y decide si las cambias.',
  videoTitle: 'Tráiler', videoNote: 'El vídeo se carga desde YouTube al pulsar.',
  modesTitle: 'Juega como quieras',
  m1: 'Contra bots, sin conexión', m2: 'Con amigos en la misma Wi-Fi', m3: 'A distancia, en una sala privada con código',
  m4: 'Práctica guiada para aprender jugando', m5: 'Seis salas en pixel art', m6: 'Sin anuncios, compras ni cuentas',
  privacy: 'Política de privacidad', contact: 'Contacto', credits: 'Créditos',
};
const TEXT = {
  en: {
    look: 'Memorise!', swap: 'They are moving…', watch: 'Watch the pile…', slam: 'One card less!',
    combo: n => `${n} in a row!`, wrong: 'Wrong card: you take another', early: 'No match there: you take another',
    late: 'The raccoon was faster', clear: 'Hand empty! Next round', over: 'Game over',
    result: (s, r, b) => `${s} points, round ${r}. Best: ${b}`, again: 'Play again', card: n => `Card ${n}`,
    paused: 'Paused', resume: 'Resume', video: 'Play the trailer', mute: 'Sound', lives: n => `${n} lives`,
  },
  es: {
    look: '¡Memoriza!', swap: 'Se están moviendo…', watch: 'Atento al descarte…', slam: '¡Una carta menos!',
    combo: n => `¡${n} seguidas!`, wrong: 'Esa no era: te llevas otra', early: 'No tenías esa: te llevas otra',
    late: 'El mapache ha sido más rápido', clear: '¡Sin cartas! Siguiente ronda', over: 'Fin de la partida',
    result: (s, r, b) => `${s} puntos, ronda ${r}. Récord: ${b}`, again: 'Otra vez', card: n => `Carta ${n}`,
    paused: 'En pausa', resume: 'Seguir', video: 'Ver el tráiler', mute: 'Sonido', lives: n => `${n} vidas`,
  },
};
const english = new Map([...document.querySelectorAll('[data-i18n]')].map(e => [e, e.textContent]));
const store = {
  get: k => { try { return localStorage.getItem(k); } catch { return null; } },
  set: (k, v) => { try { localStorage.setItem(k, v); } catch { /* private mode */ } },
};
let lang = new URLSearchParams(location.search).get('lang') || store.get('slam-lang')
  || (navigator.language.startsWith('es') ? 'es' : 'en');
if (lang !== 'es') lang = 'en';
const t = () => TEXT[lang];

function setLang(next) {
  lang = next;
  document.documentElement.lang = lang;
  for (const [el, en] of english) if (el.dataset.i18n) el.textContent = lang === 'es' ? ES[el.dataset.i18n] : en;
  $('lang').textContent = lang === 'es' ? 'English' : 'Español';
  $('lang').lang = lang === 'es' ? 'en' : 'es';
  $('privacy').href = `https://lagosproject.github.io/slamclub/${lang === 'es' ? 'privacidad' : 'privacy'}/`;
  $('video').setAttribute('aria-label', t().video);
  $('mute').setAttribute('aria-label', t().mute);
  hud();
}

$('lang').addEventListener('click', () => {
  setLang(lang === 'es' ? 'en' : 'es');
  store.set('slam-lang', lang);
});

// ---------- Trailer: nothing is requested from YouTube until the click ----------
$('video').addEventListener('click', () => {
  const frame = document.createElement('iframe');
  frame.src = `https://www.youtube-nocookie.com/embed/${lang === 'es' ? 'mUMw6TKKGLo' : 'UW1DPrWxfJg'}?autoplay=1`;
  frame.allow = 'autoplay; encrypted-media; picture-in-picture';
  frame.allowFullscreen = true;
  frame.referrerPolicy = 'strict-origin-when-cross-origin';
  frame.title = 'Slam Club trailer';
  $('video').replaceChildren(frame);
}, { once: true });

// ---------- Sound ----------
const sounds = { slam: 'assets/slam.mp3', hit: 'assets/golpe1.mp3', card: 'assets/papel.mp3' };
const audio = {};
let muted = store.get('slam-muted') === '1';
function play(name) {
  if (muted) return;
  const a = audio[name] || (audio[name] = new Audio(sounds[name]));
  a.currentTime = 0;
  a.play().catch(() => {});
}
$('mute').setAttribute('aria-pressed', muted);
$('mute').addEventListener('click', () => {
  muted = !muted;
  store.set('slam-muted', muted ? '1' : '0');
  $('mute').setAttribute('aria-pressed', muted);
});

// ---------- Drill ----------
const SUITS = ['Hearts', 'Spades', 'Diamonds', 'Clubs'];
const BACK = 'assets/cards/Card_Back.png';
// Up to six slots, two per row; the third row is only for penalty cards.
const SLOTS = [[46, 4], [133, 4], [46, 120], [133, 120], [46, 236], [133, 236]];
const face = c => `assets/cards/${c.suit}_${c.rank}.png`;
const rnd = n => Math.floor(Math.random() * n);
const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };

let hand = [];          // one entry per slot: null or {rank, suit, el}
let lives = 3, score = 0, round = 1, streak = 0;
let run = 0;            // bumps on every new game so old loops stop
let answer = null;      // resolver of the current drop window
let onScreen = true;

function hud() {
  $('hearts').textContent = '♥'.repeat(lives) + '♡'.repeat(3 - lives);
  $('hearts').setAttribute('aria-label', t().lives(lives));
  $('round').textContent = round;
  $('score').textContent = score;
  for (const [i, c] of hand.entries()) if (c) c.el.setAttribute('aria-label', t().card(i + 1));
}
const say = text => { $('msg').textContent = text; };
const paused = () => document.hidden || !onScreen;

// Game clock: only advances while the table is visible. Resolves early if `early` settles.
function wait(ms, id, bar) {
  return new Promise(resolve => {
    let left = ms, last = null, done = false;
    answer = bar ? value => { done = true; answer = null; resolve(value); } : null;
    const step = now => {
      if (done || id !== run) return;
      if (last !== null && !paused()) left -= Math.min(now - last, 100);
      last = now;
      if (bar) $('timer').firstElementChild.style.transform = `scaleX(${Math.max(0, left / ms)})`;
      if (left > 0) return requestAnimationFrame(step);
      done = true; answer = null; resolve(null);
    };
    requestAnimationFrame(step);
  });
}

function makeCard(slot, rank, suit) {
  const el = document.createElement('button');
  el.type = 'button';
  el.className = 'card';
  el.innerHTML = `<img src="${BACK}" alt=""><small>${slot + 1}</small>`;
  const card = { rank, suit, el };
  // pointerdown reacts sooner than click; click with detail 0 is keyboard activation.
  el.addEventListener('pointerdown', e => { e.preventDefault(); tap(card); });
  el.addEventListener('click', e => { if (e.detail === 0) tap(card); });
  place(card, slot);
  $('hand').append(el);
  return card;
}
function place(card, slot) {
  card.el.style.left = `${SLOTS[slot][0]}px`;
  card.el.style.top = `${SLOTS[slot][1]}px`;
  card.el.querySelector('small').textContent = slot + 1;
}
function show(card, up) {
  card.el.classList.add('flip');
  setTimeout(() => {
    card.el.querySelector('img').src = up ? face(card) : BACK;
    card.el.classList.toggle('up', up);
    card.el.classList.remove('flip');
  }, 120);
}
function tap(card) { if (answer && hand.includes(card)) answer(card); }
document.addEventListener('keydown', e => {
  const n = Number(e.key);
  if (n >= 1 && n <= 6 && !e.repeat && hand[n - 1]) tap(hand[n - 1]);
});

function toPile(rank, suit) {
  const img = document.createElement('img');
  img.src = face({ rank, suit });
  img.alt = `${({ 1: 'A', 11: 'J', 12: 'Q', 13: 'K' })[rank] || rank}`;
  $('pile').replaceChildren(img);
  play('card');
}

function burst(streakNow) {
  const b = $('burst');
  b.src = `assets/${['slam', 'slam', 'double', 'triple', 'super'][Math.min(streakNow, 4)]}.png`;
  b.classList.remove('on'); $('table').classList.remove('hit');
  void b.offsetWidth;   // restart the animations
  b.classList.add('on'); $('table').classList.add('hit');
  const r = $('pile').getBoundingClientRect();
  window.ripple?.(r.left + r.width / 2, r.top + r.height / 2, 1.6);
}

function penalty() {
  const slot = hand.indexOf(null) >= 0 ? hand.indexOf(null) : hand.length;
  if (slot >= 6) return;
  const used = new Set(hand.filter(Boolean).map(c => c.rank));
  let rank; do rank = 1 + rnd(13); while (used.has(rank));
  const card = hand[slot] = makeCard(slot, rank, SUITS[rnd(4)]);
  // The drill is kinder than the game: you get one look at the penalty card.
  show(card, true);
  const id = run;
  setTimeout(() => { if (id === run && hand[slot] === card) show(card, false); }, 1300);
}

function lose(text) {
  lives--; streak = 0;
  play('hit');
  say(text);
  hud();
}

async function game() {
  const id = ++run;
  lives = 3; score = 0; round = 1; streak = 0;
  $('overlay').hidden = true;
  while (lives > 0 && id === run) {
    await playRound(id);
    if (id !== run) return;
    if (lives > 0) { say(t().clear); score += 250; round++; hud(); await wait(1300, id); }
  }
  if (id !== run) return;
  const best = Math.max(score, Number(store.get('slam-best')) || 0);
  store.set('slam-best', best);
  $('overTitle').textContent = t().over;
  $('overTitle').removeAttribute('data-i18n');
  $('overText').textContent = t().result(score, round, best);
  $('start').textContent = t().again;
  $('start').removeAttribute('data-i18n');
  $('overPlay').hidden = false;
  $('overlay').hidden = false;
  $('start').focus({ preventScroll: true });
}

async function playRound(id) {
  $('hand').replaceChildren(); $('pile').replaceChildren();
  const ranks = shuffle([...Array(13)].map((_, i) => i + 1));
  hand = [0, 1, 2, 3].map(i => makeCard(i, ranks[i], SUITS[rnd(4)]));
  hud();

  // 1. Memorise
  say(t().look);
  await wait(250, id);
  if (id !== run) return;
  hand.forEach(c => show(c, true)); play('card');
  await wait(Math.max(1800, 4200 - 450 * round), id);
  if (id !== run) return;
  hand.forEach(c => show(c, false));
  await wait(600, id);

  // 2. Swaps, from the second round on
  const swaps = Math.min(round - 1, 5);
  const speed = Math.max(.22, .55 - .05 * round);
  $('hand').style.setProperty('--swap', `${speed}s`);
  if (swaps) say(t().swap);
  for (let i = 0; i < swaps && id === run; i++) {
    const [a, b] = shuffle([0, 1, 2, 3]);
    [hand[a], hand[b]] = [hand[b], hand[a]];
    place(hand[a], a); place(hand[b], b); play('card');
    hud();
    await wait(speed * 1000 + 200, id);
  }

  // 3. Slam: some discards are bait, one of yours comes up sooner or later
  let baits = rnd(3);
  while (id === run && lives > 0 && hand.some(Boolean)) {
    say(t().watch);
    await wait(500 + rnd(700), id);
    if (id !== run) return;
    const mine = hand.filter(Boolean);
    const bait = baits > 0;
    let rank;
    if (bait) {
      do rank = 1 + rnd(13); while (mine.some(c => c.rank === rank));
    } else {
      rank = mine[rnd(mine.length)].rank;
    }
    toPile(rank, SUITS[rnd(4)]);
    const limit = bait ? 1300 : Math.max(1000, 2800 - 220 * round);
    $('timer').style.visibility = bait ? 'hidden' : 'visible';
    const started = performance.now();
    const picked = await wait(limit, id, true);
    if (id !== run) return;
    $('timer').style.visibility = 'hidden';

    if (picked && picked.rank === rank) {
      streak++;
      const quick = Math.max(0, 1 - (performance.now() - started) / limit);
      score += Math.round((100 + 100 * quick) * Math.min(streak, 5));
      play('slam'); burst(streak);
      say(streak > 1 ? t().combo(streak) : t().slam);
      const slot = hand.indexOf(picked);
      hand[slot] = null;
      picked.el.querySelector('img').src = face(picked);
      picked.el.classList.add('up', 'gone');
      picked.el.style.left = '90px'; picked.el.style.top = '-150px';
      setTimeout(() => picked.el.remove(), 350);
      hud();
      baits = rnd(2);
      await wait(800, id);
    } else if (picked) {
      picked.el.classList.add('bad');
      show(picked, true);
      lose(bait ? t().early : t().wrong);
      await wait(900, id);
      if (id !== run) return;
      show(picked, false);
      picked.el.classList.remove('bad');
      penalty(); hud();
      baits = rnd(2);
      await wait(1400, id);
    } else if (bait) {
      baits--;
    } else {
      lose(t().late);
      baits = rnd(2);
      await wait(1100, id);
    }
  }
}

$('start').addEventListener('click', () => {
  $('game').scrollIntoView({ block: 'start' });
  game();
});
$('burst').addEventListener('animationend', () => $('burst').classList.remove('on'));
new IntersectionObserver(([e]) => { onScreen = e.intersectionRatio > .4; }, { threshold: [0, .4, .7] })
  .observe(document.querySelector('.table'));
setLang(lang);
