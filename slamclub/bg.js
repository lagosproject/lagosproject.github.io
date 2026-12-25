// Animated dot grid behind the page: slow waves, shock rings and a glow under the pointer.
'use strict';
(() => {
  const canvas = document.getElementById('bg');
  const ctx = canvas.getContext('2d');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const GAP = 26;
  let w = 0, h = 0, rings = [], mouse = null, next = 0, last = 0;

  function size() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    w = innerWidth; h = innerHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (still.matches) draw(0);
  }

  // A ring that travels out from a point, like a slam on the table.
  window.ripple = (x, y, power = 1) => {
    if (!still.matches) rings.push({ x, y, power, born: last });
  };

  function draw(now) {
    const s = now / 1000;
    rings = rings.filter(r => now - r.born < 2600);
    ctx.clearRect(0, 0, w, h);
    const drift = still.matches ? 0 : (scrollY * .15) % GAP;
    for (let y = GAP / 2 - drift; y < h + GAP; y += GAP) {
      for (let x = (w % GAP) / 2; x < w; x += GAP) {
        const wave = Math.max(0, Math.sin(x * .008 + y * .005 - s * 1.1) * Math.sin(y * .011 - x * .003 + s * .7));
        let lit = wave * wave * .8, dx = 0, dy = 0;
        for (const r of rings) {
          const age = (now - r.born) / 1000;
          const d = Math.hypot(x - r.x, y - r.y);
          const off = Math.abs(d - age * 420);
          if (off < 50 && d > 0) {
            const k = (1 - off / 50) * (1 - age / 2.6) * r.power;
            lit += k; dx += (x - r.x) / d * k * 7; dy += (y - r.y) / d * k * 7;
          }
        }
        if (mouse) {
          const d = Math.hypot(x - mouse.x, y - mouse.y);
          if (d < 160) lit += (1 - d / 160) * .9;
        }
        lit = Math.min(lit, 1);
        const size = lit > .55 ? 6 : lit > .25 ? 4 : 2; // whole steps, like pixels
        // Gold, the pink of the card backs and the green of the felt.
        ctx.globalAlpha = lit > .12 ? Math.min(.25 + lit * .6, .85) : .16;
        ctx.fillStyle = lit > .55 ? '#ffda67' : lit > .25 ? '#d77f8c' : lit > .12 ? '#3f9a6e' : '#fff5e1';
        ctx.fillRect(Math.round(x + dx - size / 2), Math.round(y + dy - size / 2), size, size);
      }
    }
  }

  function frame(now) {
    // 30 fps is enough for a background.
    if (now - last >= 32 && !still.matches) {
      last = now;
      if (now > next) {
        window.ripple(Math.random() * w, Math.random() * h, .8);
        next = now + 2200 + Math.random() * 2000;
      }
      draw(now);
    }
    requestAnimationFrame(frame);
  }

  addEventListener('resize', size);
  addEventListener('pointermove', e => { if (e.pointerType === 'mouse') mouse = { x: e.clientX, y: e.clientY }; });
  document.addEventListener('pointerleave', () => { mouse = null; });
  addEventListener('pointerdown', e => { if (!e.target.closest('#game')) window.ripple(e.clientX, e.clientY); });
  still.addEventListener('change', size);
  size();
  requestAnimationFrame(frame);
})();
