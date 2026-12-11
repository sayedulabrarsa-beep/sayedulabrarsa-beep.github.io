/* Achievements "gallery hall": scroll walks into a 3D corridor, then stops at each framed exhibit.
   Build: esbuild _src/achievements_hall/hall.js --bundle --minify --format=iife --outfile=assets/achievements-hall.js */
import {Scene,PerspectiveCamera,WebGLRenderer,Color,Fog,Group,Mesh,PlaneGeometry,BoxGeometry,ExtrudeGeometry,TubeGeometry,Shape,
  Vector3,CatmullRomCurve3,MeshBasicMaterial,MeshLambertMaterial,CanvasTexture,SRGBColorSpace,AmbientLight,DirectionalLight,
  AdditiveBlending,CircleGeometry} from 'three';

const root = document.getElementById('hall');
let renderer = null, dead = false;
if (root) { try { start(); } catch (e) { bail(e); } }

/* Any failure (no WebGL, lost context, script error, all-black picture) turns the hall back into the plain card list. */
function bail(e) {
  if (dead) return; dead = true;
  try { if (e && window.console) console.warn('Achievements hall disabled:', e); } catch (x) {}
  root.classList.remove('ah-on', 'ah-in', 'ah-walk', 'ah-pre');
  try { if (renderer) { renderer.dispose(); renderer.forceContextLoss(); } } catch (x) {}
  root.querySelectorAll('.ah-card').forEach(c => c.classList.remove('is-on'));
  const intro = root.querySelector('.ah-intro'); if (intro) { intro.style.opacity = ''; intro.style.visibility = ''; }
}

function start() {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) return;                       // the plain card grid stays
  const canvas = root.querySelector('canvas');
  let cur = 0, goal = 0, need = true, raf = 0, active = -2;   // declared first: image callbacks can fire at once when cached
  try { renderer = new WebGLRenderer({ canvas, antialias: true, powerPreference: 'high-performance' }); }
  catch (e) { bail(e); return; }
  if (!renderer.getContext || renderer.getContext().isContextLost()) { bail('no WebGL'); return; }
  canvas.addEventListener('webglcontextlost', e => { e.preventDefault(); bail('context lost'); });
  root.classList.add('ah-on');

  const cards = [...root.querySelectorAll('.ah-card')];
  const n = cards.length, GAP = 6.5, FIRST = 13, WALL = 3.4, FY = 2.35;
  const END = FIRST + (n - 1) * GAP + 12;
  const scene = new Scene(); scene.background = new Color('#120805'); scene.fog = new Fog('#120805', 12, 44);
  const camera = new PerspectiveCamera(50, 1, 0.1, 120);
  const dirty = () => { if (dead) return; need = true; kick(); };

  const tex = (w, h, draw) => {
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    const g = c.getContext('2d'); draw(g, w, h);
    const t = new CanvasTexture(c); t.colorSpace = SRGBColorSpace; t.anisotropy = 8;
    t.redraw = () => { g.clearRect(0, 0, w, h); draw(g, w, h); t.needsUpdate = true; dirty(); };
    return t;
  };
  const basic = o => new MeshBasicMaterial(o);
  const add = (geo, mat, x, y, z, ry = 0, rx = 0, parent = scene) => {
    const m = new Mesh(geo, mat); m.position.set(x, y, z); m.rotation.set(rx, ry, 0); parent.add(m); return m;
  };

  /* room shell */
  const len = END + 10, mid = -(END - 10) / 2;
  const grad = stops => tex(4, 256, (g, w, h) => { const l = g.createLinearGradient(0, 0, 0, h); stops.forEach(s => l.addColorStop(s[0], s[1])); g.fillStyle = l; g.fillRect(0, 0, w, h); });
  add(new PlaneGeometry(len, 5.4), basic({ map: grad([[0, '#3b2a1a'], [.45, '#7a6142'], [1, '#4d3924']]) }), WALL, 2.7, mid, -Math.PI / 2);
  const floorT = tex(256, 4, (g, w, h) => { const l = g.createLinearGradient(0, 0, w, 0); [[0, '#1d0c06'], [.5, '#2c160c'], [1, '#4b3220']].forEach(s => l.addColorStop(s[0], s[1])); g.fillStyle = l; g.fillRect(0, 0, w, h); });
  add(new PlaneGeometry(9, len), basic({ map: floorT }), -1.1, 0, mid, 0, -Math.PI / 2);
  add(new PlaneGeometry(9, len), basic({ color: '#120d08' }), -1.1, 5.4, mid, 0, Math.PI / 2);
  add(new PlaneGeometry(len, 5.4), basic({ color: '#070504' }), -5.6, 2.7, mid, Math.PI / 2);
  add(new BoxGeometry(.04, .05, len), basic({ color: '#ffe2a6', fog: false }), WALL - .05, 4.75, mid);

  /* end wall with the SA logo */
  add(new PlaneGeometry(9, 5.4), basic({ color: '#2a2116' }), -1.1, 2.7, -END);
  const logo = new Image();
  const logoT = tex(256, 256, (g, w, h) => { if (logo.naturalWidth) g.drawImage(logo, 0, 0, w, h); });
  logo.onload = () => logoT.redraw(); logo.src = '/assets/img/sayedul-abrar-logo-badge-192.png';
  add(new CircleGeometry(.95, 48), basic({ map: logoT, transparent: true, fog: false }), -.4, 2.7, -END + .05);

  /* arches on the left */
  scene.add(new AmbientLight('#ffe7c4', 1.5));
  const sun = new DirectionalLight('#ffd89a', 2.2); sun.position.set(6, 3, 4); scene.add(sun);
  const shape = new Shape();
  shape.moveTo(-4.7, 0); shape.lineTo(-3.9, 0); shape.lineTo(-3.9, 3.1);
  shape.quadraticCurveTo(-3.9, 4.7, -2.2, 4.75); shape.lineTo(-.4, 4.75); shape.lineTo(-.4, 5.4);
  shape.lineTo(-2.3, 5.4); shape.quadraticCurveTo(-4.7, 5.4, -4.7, 3.1); shape.closePath();
  const ribG = new ExtrudeGeometry(shape, { depth: .7, bevelEnabled: false, curveSegments: 16 });
  const ribM = new MeshLambertMaterial({ color: '#93391b' });
  const line = new CatmullRomCurve3([[-3.88, .1], [-3.88, 1.6], [-3.88, 3.1], [-3.55, 4.15], [-2.95, 4.62], [-2.2, 4.73], [-.45, 4.73]].map(p => new Vector3(p[0], p[1], .71)));
  const lineG = new TubeGeometry(line, 40, .022, 5), lineM = basic({ color: '#ffe3b8', fog: false });
  for (let z = 3; z > -END + 1; z -= 2.6) { add(ribG, ribM, 0, 0, z); add(lineG, lineM, 0, 0, z); }

  /* benches */
  const seatM = basic({ color: '#cdb58a' }), legM = basic({ color: '#1b120a' });
  for (let i = -1; i < n; i++) {
    const z = -(FIRST + i * GAP + GAP / 2);
    add(new BoxGeometry(.6, .14, 1.7), seatM, WALL - .55, .55, z);
    [-.75, .75].forEach(dz => [-.22, .22].forEach(dx => add(new BoxGeometry(.06, .48, .06), legM, WALL - .55 + dx, .24, z + dz)));
  }

  /* light cone behind each frame */
  const glowT = tex(256, 256, (g, w, h) => {
    const r = g.createRadialGradient(w / 2, h * .16, 4, w / 2, h * .5, w * .56);
    r.addColorStop(0, 'rgba(255,226,170,.85)'); r.addColorStop(.45, 'rgba(255,205,130,.34)'); r.addColorStop(1, 'rgba(255,190,110,0)');
    g.fillStyle = r; g.fillRect(0, 0, w, h);
  });
  const glowM = basic({ map: glowT, transparent: true, blending: AdditiveBlending, depthWrite: false });

  /* trophy alcove: lit from both sides, the trophy standing on a brass plinth in the middle */
  const wash = tex(256, 256, (g, w, h) => {
    g.fillStyle = '#1a0d07'; g.fillRect(0, 0, w, h);
    const r = g.createRadialGradient(w / 2, h * .42, 6, w / 2, h * .45, w * .62);
    r.addColorStop(0, '#8a5a2c'); r.addColorStop(.55, '#46240f'); r.addColorStop(1, '#1a0d07');
    g.fillStyle = r; g.fillRect(0, 0, w, h);
  });
  const sideT = tex(128, 8, (g, w, h) => {
    const l = g.createLinearGradient(0, 0, w, 0);
    l.addColorStop(0, 'rgba(255,205,130,0)'); l.addColorStop(.5, 'rgba(255,214,145,.75)'); l.addColorStop(1, 'rgba(255,205,130,0)');
    g.fillStyle = l; g.fillRect(0, 0, w, h);
  });
  const sideM = basic({ map: sideT, transparent: true, blending: AdditiveBlending, depthWrite: false });
  const niche = (d, z) => {
    const w = 2.1, h = 2.8;
    const gr = new Group(); gr.position.set(WALL - .02, FY, z); gr.rotation.y = -Math.PI / 2; scene.add(gr);
    const box = (bw, bh, bd, col, x, y, bz) => add(new BoxGeometry(bw, bh, bd), basic({ color: col }), x, y, bz, 0, 0, gr);
    add(new PlaneGeometry(w * 2.5, h * 1.9), glowM, 0, .1, .004, 0, 0, gr);
    add(new PlaneGeometry(w - .3, h - .3), basic({ map: wash }), 0, 0, .03, 0, 0, gr);
    [-1, 1].forEach(k => {
      box(.18, h, .46, '#d9c7a3', k * (w / 2 - .09), 0, .23);
      box(.03, h - .34, .44, '#7a5a33', k * (w / 2 - .195), 0, .22);
      add(new PlaneGeometry(.55, h - .4), sideM, k * (w / 2 - .34), 0, .1, 0, 0, gr);
      add(new BoxGeometry(.045, h - .62, .045), basic({ color: '#fff3d2', fog: false }), k * (w / 2 - .235), .02, .43, 0, 0, gr);
    });
    box(w, .18, .48, '#ece0c6', 0, h / 2 - .09, .24);
    box(w + .14, .24, .6, '#e2d2b0', 0, -h / 2 + .12, .3);
    add(new BoxGeometry(.7, .03, .08), basic({ color: '#fff3d2', fog: false }), 0, h / 2 - .2, .36, 0, 0, gr);
    box(.95, .14, .38, '#b08a4e', 0, -h / 2 + .31, .23);
    const plate = tex(768, 96, (g, W, H) => {
      g.fillStyle = '#c9a24d'; g.fillRect(0, 0, W, H); g.fillStyle = '#2b1e10'; g.textAlign = 'center'; g.textBaseline = 'middle';
      g.font = '700 44px Georgia, serif'; g.fillText(d.plate, W / 2, H / 2, W - 30);
    });
    add(new PlaneGeometry(1.5, .1875), basic({ map: plate }), 0, -h / 2 + .12, .604, 0, 0, gr);
    const cup = new Image();
    cup.onload = () => {
      const th = 2.02, tw = th * cup.naturalWidth / cup.naturalHeight;
      const ct = tex(cup.naturalWidth, cup.naturalHeight, g => g.drawImage(cup, 0, 0));
      add(new PlaneGeometry(tw, th), basic({ map: ct, transparent: true }), 0, -h / 2 + .38 + th / 2, .3, 0, 0, gr);
      dirty();
    };
    cup.src = d.img;
    return { z, w: w + .14, h, t: plate };
  };

  /* exhibits */
  const ins = {};
  const image = (src, done) => {
    if (!ins[src]) { const i = new Image(); i.decoding = 'async'; ins[src] = { i, cbs: [] }; i.onload = () => ins[src].cbs.forEach(f => f()); i.src = src; }
    ins[src].cbs.push(done); if (ins[src].i.complete && ins[src].i.naturalWidth) done(); return ins[src].i;
  };
  const wrap = (g, text, max) => { const out = []; let l = ''; text.split(' ').forEach(w => { const t = l ? l + ' ' + w : w; if (g.measureText(t).width > max && l) { out.push(l); l = w; } else l = t; }); out.push(l); return out; };

  const stations = cards.map((card, i) => {
    const d = card.dataset, wide = d.shape === 'wide';
    const z = -(FIRST + i * GAP);
    if (d.shape === 'niche') return niche(d, z);
    const w = wide ? 2.9 : 1.9, h = wide ? 2.15 : 2.55;
    const pw = wide ? 1024 : 760, ph = wide ? Math.round(1024 * (h - .36) / (w - .36)) : Math.round(760 * (h - .36) / (w - .36));
    let img = null, logoI = null;
    const k2 = d.img ? 1.5 : 1;          // real certificates get a sharper texture
    const t = tex(Math.round(pw * k2), Math.round(ph * k2), (g, W, H) => {
      g.fillStyle = '#f6efdf'; g.fillRect(0, 0, W, H);
      if (d.img) {                       // real certificate or photograph, never cropped for certificates
        if (!img || !img.naturalWidth) return;
        g.imageSmoothingQuality = 'high';
        const m = Math.round(34 * k2), bw = W - m * 2, bh = H - m * 2, s = (wide || d.fit === 'contain' ? Math.min : Math.max)(bw / img.naturalWidth, bh / img.naturalHeight);
        const sw = Math.min(img.naturalWidth, bw / s), sh = Math.min(img.naturalHeight, bh / s);
        const dw = sw * s, dh = sh * s;
        g.drawImage(img, (img.naturalWidth - sw) / 2, (img.naturalHeight - sh) * .3, sw, sh, (W - dw) / 2, (H - dh) / 2, dw, dh);
      } else {                           // course plaque: text only, deliberately not a copy of a certificate
        g.strokeStyle = '#c9a24d'; g.lineWidth = 3; g.strokeRect(30, 30, W - 60, H - 60);
        g.textAlign = 'center'; g.fillStyle = '#8a5f12'; g.font = '700 36px Poppins, sans-serif';
        g.fillText((d.kind || 'Course').toUpperCase(), W / 2, H * .17);
        g.fillStyle = '#0d4a3c'; g.font = '700 ' + (wide ? 80 : 78) + 'px Georgia, serif';
        const ls = wrap(g, d.title, W - 130), lh = wide ? 96 : 94, y0 = H * .47 - (ls.length - 1) * lh / 2;
        ls.forEach((s, k) => g.fillText(s, W / 2, y0 + k * lh));
        g.fillStyle = '#c9a24d'; g.fillRect(W / 2 - 45, H * .70, 90, 4);
        if (logoI && logoI.naturalWidth) { const s = Math.min(220 / logoI.naturalWidth, 70 / logoI.naturalHeight); g.drawImage(logoI, W / 2 - logoI.naturalWidth * s / 2, H * .74, logoI.naturalWidth * s, logoI.naturalHeight * s); }
        g.fillStyle = '#4b5a53'; g.font = '500 40px Poppins, sans-serif'; g.fillText(d.by, W / 2, H * .89);
      }
    });
    if (d.img) img = image(d.img, () => t.redraw());
    if (d.logo) logoI = image(d.logo, () => t.redraw());
    const gr = new Group(); gr.position.set(WALL - .02, FY, z); gr.rotation.y = -Math.PI / 2; scene.add(gr);
    add(new PlaneGeometry(w * 2.7, h * 2.1), glowM, 0, .1, .005, 0, 0, gr);
    add(new BoxGeometry(w + .1, h + .1, .02), basic({ color: '#2b1e10' }), .04, -.05, .02, 0, 0, gr);
    add(new BoxGeometry(w, h, .1), basic({ color: '#ece0c6' }), 0, 0, .06, 0, 0, gr);
    add(new PlaneGeometry(w - .3, h - .3), basic({ color: '#b08a4e' }), 0, 0, .112, 0, 0, gr);
    add(new PlaneGeometry(w - .36, h - .36), basic({ map: t }), 0, 0, .116, 0, 0, gr);
    return { z, w, h, t };
  });
  if (document.fonts) document.fonts.load('700 28px Poppins').then(() => stations.forEach(s => s.t.redraw()), () => {});

  /* camera path */
  const stick = root.querySelector('.ah-stick'), intro = root.querySelector('.ah-intro');
  const rail = [...root.querySelectorAll('.ah-rail button')];
  const WALK = 2, units = WALK + n - 1;
  let keys = [], portrait = false, top = 0;
  function layout() {
    const header = document.querySelector('header');
    top = header ? Math.round(header.getBoundingClientRect().height) : 0;
    root.style.setProperty('--ah-top', top + 'px');
    const W = stick.clientWidth, H = stick.clientHeight, a = W / H;
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, innerWidth < 800 ? 1.5 : 2)); renderer.setSize(W, H, false);
    camera.aspect = a; camera.updateProjectionMatrix(); portrait = a < .85;
    const k = 2 * Math.tan(25 * Math.PI / 180);
    keys = [
      { p: new Vector3(-1.2, 2.2, 5), l: new Vector3(.2, 2.15, -12) },
      { p: new Vector3(-1.3, 2.25, -FIRST + 7.5), l: new Vector3(2.4, 2.25, -FIRST - 2) },
      ...stations.map(s => {
        const dist = portrait ? Math.max(s.w / (.8 * k * a), s.h / (.46 * k)) : Math.max(s.h / (.74 * k), s.w / (.5 * k * a));
        const x = Math.max(-3.5, WALL - dist), real = WALL - x;
        const dz = portrait ? 0 : real * k * a * .13, dy = portrait ? real * k * .17 : 0;
        return { p: new Vector3(x, FY - dy, s.z + dz), l: new Vector3(WALL, FY - dy, s.z + dz) };
      })
    ];
    dirty();
  }
  const ease = t => t * t * (3 - 2 * t);
  const pos = new Vector3(), look = new Vector3();
  function read() {
    const r = root.getBoundingClientRect(), range = r.height - stick.offsetHeight;
    goal = Math.max(0, Math.min(1, (top - r.top) / (range || 1))) * units;
  }
  function target(u) {                       // u -> position in the key list, resting at each frame
    if (u <= 1) return u;                    // walking in
    const i = Math.min(Math.floor(u), units), f = u - i;
    return Math.min(i + ease(Math.max(0, Math.min(1, (f - .22) / .56))), keys.length - 1);
  }
  function render() {
    const q = target(cur), i = Math.min(Math.floor(q), keys.length - 2), f = q - i;
    const e = i === 0 ? ease(f) : f;
    pos.lerpVectors(keys[i].p, keys[i + 1].p, e); look.lerpVectors(keys[i].l, keys[i + 1].l, e);
    camera.position.copy(pos); camera.lookAt(look); renderer.render(scene, camera);
    const near = Math.round(q) - 2, on = Math.abs(q - 2 - near) < .2 && near >= 0 ? near : -1;
    intro.style.opacity = Math.max(0, 1 - cur * 1.8); intro.style.visibility = cur > .6 ? 'hidden' : '';
    root.classList.toggle('ah-in', q > 1.6); root.classList.toggle('ah-walk', cur > .15);
    if (on !== active) {
      active = on;
      cards.forEach((c, k) => c.classList.toggle('is-on', k === on));
    }
    rail.forEach((b, k) => b.setAttribute('aria-current', k === (cur < 1 ? 0 : Math.max(1, near + 1)) ? 'true' : 'false'));
  }
  let checked = 0;
  function looksBlack() {
    const gl = renderer.getContext(), w = gl.drawingBufferWidth, h = gl.drawingBufferHeight, px = new Uint8Array(4);
    for (let i = 1; i < 8; i++) for (let j = 1; j < 8; j++) {
      gl.readPixels((w * i / 8) | 0, (h * j / 8) | 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px);
      if (px[0] + px[1] + px[2] > 90) return false;
    }
    return true;
  }
  function frame() {
    raf = 0; if (dead) return;
    try { step(); } catch (e) { bail(e); }
  }
  function step() {
    const gap = goal - cur;
    if (Math.abs(gap) > .001) { cur += gap * .16; need = true; } else if (cur !== goal) { cur = goal; need = true; }
    if (need) { need = false; render(); if (checked < 3 && ++checked) { if (looksBlack()) { bail('blank picture'); return; } } if (checked === 1) requestAnimationFrame(() => root.classList.remove('ah-pre')); }
    if (cur !== goal) kick();
  }
  function kick() { if (!raf && !dead) raf = requestAnimationFrame(frame); }
  function jump(u) {
    const range = root.offsetHeight - stick.offsetHeight;
    scrollTo({ top: scrollY + root.getBoundingClientRect().top - top + range * u / units, behavior: 'smooth' });
  }
  rail.forEach((b, k) => b.addEventListener('click', () => jump(k === 0 ? 0 : k - 1 + WALK)));
  cards.forEach((c, k) => c.addEventListener('focusin', () => { if (active !== k) jump(k + WALK); }));

  root.style.setProperty('--ah-units', units);
  addEventListener('scroll', () => { read(); kick(); }, { passive: true });
  addEventListener('resize', () => { layout(); read(); kick(); });
  layout(); read(); cur = goal; kick();
}
