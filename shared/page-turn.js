// Efeito de virar página: a folha dobra a partir do canto e acompanha o dedo (ou o mouse).
//
// Geometria: o canto da folha (A) é levado até o ponto F. A dobra é a mediatriz de A–F.
// - a parte da folha do lado de cá da dobra continua no lugar (recortada com clip-path);
// - a parte do lado de lá é refletida sobre a dobra e vira o verso do papel (a "aba");
// - por baixo aparece a página seguinte, com uma sombra junto da dobra.

const reduceMotion = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches;

/**
 * book: elemento que contém a página atual (.page)
 * opts.canTurn(dir) → bool, opts.makePage(dir) → elemento .page da página de destino,
 * opts.onTurned(dir) → chamado quando a folha termina de virar.
 */
export function attachPageTurn(book, opts) {
  let turn = null;      // virada em andamento
  let drag = null;      // gesto em andamento
  let raf = 0;

  // ---------- montagem das camadas ----------
  function begin(dir, grabY) {
    const current = book.querySelector(".page");
    const other = opts.makePage(dir);
    const under = dir > 0 ? other : current;   // a que fica por baixo
    const leaf = dir > 0 ? current : other;    // a folha que se move
    leaf.classList.add("leaf");
    under.classList.add("under");
    const shade = document.createElement("div");
    shade.className = "turn-shade";
    const flap = leaf.cloneNode(true);
    flap.classList.remove("leaf");
    flap.classList.add("flap");
    flap.setAttribute("aria-hidden", "true");
    const leafShade = document.createElement("div");
    leafShade.className = "leaf-shade";
    leaf.appendChild(leafShade);
    book.replaceChildren(under, shade, leaf, flap);
    book.classList.add("turning");
    const r = book.getBoundingClientRect();
    const W = r.width, H = r.height;
    const A = { x: W, y: grabY > H * 0.5 ? H : 0 };
    turn = { dir, W, H, A, under, leaf, flap, shade, leafShade, F: { x: dir > 0 ? W : -W, y: A.y } };
    setFold(turn.F);
  }

  function setFold(F) {
    const { A, W, H, leaf, flap, shade, leafShade } = turn;
    turn.F = F;
    let nx = A.x - F.x, ny = A.y - F.y;
    const len = Math.hypot(nx, ny);
    if (len < 1) {
      leaf.style.clipPath = "none";
      flap.style.visibility = shade.style.visibility = "hidden";
      return;
    }
    flap.style.visibility = shade.style.visibility = "visible";
    nx /= len; ny /= len;                       // normal da dobra, apontando para o canto
    const mx = (A.x + F.x) / 2, my = (A.y + F.y) / 2;
    const side = p => (p[0] - mx) * nx + (p[1] - my) * ny;
    const rect = [[0, 0], [W, 0], [W, H], [0, H]];
    const keep = clipPoly(rect, p => -side(p));
    const cut = clipPoly(rect, side);
    leaf.style.clipPath = keep.length ? poly(keep) : "polygon(0 0, 0 0, 0 0)";
    flap.style.clipPath = shade.style.clipPath = cut.length ? poly(cut) : "polygon(0 0, 0 0, 0 0)";

    // reflexão sobre a dobra: R = 2uuᵀ − I (u = direção da dobra)
    const ux = -ny, uy = nx;
    const a = 2 * ux * ux - 1, b = 2 * ux * uy, d = 2 * uy * uy - 1;
    const e = mx - (a * mx + b * my), f = my - (b * mx + d * my);
    flap.style.transform = `matrix(${a},${b},${b},${d},${e},${f})`;

    const depth = len / 2;                      // distância da dobra até o canto
    flap.style.backgroundImage = grad(W, H, nx, ny, mx, my, [
      [0, "rgba(70,40,15,.42)"], [Math.min(14, depth * .15), "rgba(70,40,15,.12)"],
      [depth * .45, "rgba(255,250,235,.38)"], [depth, "rgba(70,40,15,.18)"]
    ]) + ", var(--noise)";
    shade.style.background = grad(W, H, nx, ny, mx, my, [
      [0, "rgba(40,20,5,.55)"], [Math.min(90, 20 + depth * .5), "rgba(40,20,5,0)"]
    ]);
    leafShade.style.background = grad(W, H, -nx, -ny, mx, my, [
      [0, "rgba(60,30,10,.32)"], [Math.min(50, 8 + depth * .25), "rgba(60,30,10,0)"]
    ]);
  }

  // canto da folha a partir da posição do dedo
  function fingerToCorner(x, y) {
    const { dir, W, H, A } = turn;
    const dx = x - drag.x0;
    const fx = dir > 0 ? W + dx * 2 : -W + dx * 2;
    const clampedX = Math.max(-W, Math.min(W, fx));
    const progress = (W - clampedX) / (2 * W);
    const lift = Math.sin(progress * Math.PI) * H * 0.07 * (A.y > 0 ? 1 : -1);
    const fy = A.y + (y - drag.y0) * 0.5 - lift;
    return { x: clampedX, y: Math.max(-H * .3, Math.min(H * 1.3, fy)) };
  }

  function animateTo(target, done) {
    cancelAnimationFrame(raf);
    const from = { ...turn.F };
    const dist = Math.hypot(target.x - from.x, target.y - from.y);
    const ms = Math.max(160, Math.min(650, dist / turn.W * 420));
    const t0 = performance.now();
    const step = now => {
      const k = Math.min(1, (now - t0) / ms);
      const ease = 1 - Math.pow(1 - k, 3);
      setFold({ x: from.x + (target.x - from.x) * ease, y: from.y + (target.y - from.y) * ease });
      if (k < 1) raf = requestAnimationFrame(step);
      else done();
    };
    raf = requestAnimationFrame(step);
  }

  function finish(completed) {
    const { dir } = turn;
    const end = completed ? dir > 0 : dir < 0;   // folha termina virada?
    const target = { x: end ? -turn.W : turn.W, y: turn.A.y };
    animateTo(target, () => {
      const t = turn;
      turn = null;
      book.classList.remove("turning");
      if (completed) opts.onTurned(dir);
      else {
        // desfaz: deixa só a página atual
        const keepPage = dir > 0 ? t.leaf : t.under;
        keepPage.classList.remove("leaf", "under");
        keepPage.style.clipPath = "";
        keepPage.querySelector(".leaf-shade")?.remove();
        book.replaceChildren(keepPage);
      }
    });
  }

  // ---------- gesto ----------
  book.addEventListener("pointerdown", e => {
    if (turn || e.button > 0 || e.target.closest("button, a, input")) return;
    const r = book.getBoundingClientRect();
    drag = { id: e.pointerId, x0: e.clientX - r.left, y0: e.clientY - r.top, r, started: false, lastX: e.clientX, lastT: e.timeStamp, vx: 0 };
  });

  book.addEventListener("pointermove", e => {
    if (!drag || e.pointerId !== drag.id) return;
    const x = e.clientX - drag.r.left, y = e.clientY - drag.r.top;
    if (!drag.started) {
      const dx = x - drag.x0, dy = y - drag.y0;
      if (Math.abs(dx) < 10 || Math.abs(dx) < Math.abs(dy)) {
        if (Math.abs(dy) > 14) drag = null;    // é rolagem vertical
        return;
      }
      const dir = dx < 0 ? 1 : -1;
      if (!opts.canTurn(dir)) { drag = null; return; }
      drag.started = true;
      book.setPointerCapture(e.pointerId);
      begin(dir, drag.y0);
    }
    const dt = Math.max(1, e.timeStamp - drag.lastT);
    drag.vx = drag.vx * 0.6 + ((e.clientX - drag.lastX) / dt) * 0.4;
    drag.lastX = e.clientX; drag.lastT = e.timeStamp;
    setFold(fingerToCorner(x, y));
    e.preventDefault();
  });

  const release = e => {
    if (!drag || e.pointerId !== drag.id) return;
    const d = drag;
    drag = null;
    if (!d.started || !turn) return;
    if (e.timeStamp - d.lastT > 120) d.vx = 0;               // parou antes de soltar: sem "peteleco"
    const progress = (turn.W - turn.F.x) / (2 * turn.W);   // 0 = folha deitada, 1 = virada
    const completed = turn.dir > 0
      ? (progress > 0.3 || d.vx < -0.35) && d.vx < 0.35
      : (progress < 0.7 || d.vx > 0.35) && d.vx > -0.35;
    finish(e.type === "pointercancel" ? false : completed);
  };
  book.addEventListener("pointerup", release);
  book.addEventListener("pointercancel", release);

  // virada pelos botões ou pelo teclado
  return function turnPage(dir) {
    if (turn || drag || !opts.canTurn(dir)) return false;
    if (reduceMotion()) {
      opts.onTurned(dir);
      return true;
    }
    const r = book.getBoundingClientRect();
    begin(dir, r.height * 0.85);
    finish(true);
    return true;
  };
}

// recorta um polígono convexo pelo semiplano onde f(p) >= 0 (Sutherland–Hodgman)
function clipPoly(pts, f) {
  const out = [];
  for (let i = 0; i < pts.length; i++) {
    const p = pts[i], q = pts[(i + 1) % pts.length];
    const fp = f(p), fq = f(q);
    if (fp >= 0) out.push(p);
    if ((fp >= 0) !== (fq >= 0)) {
      const t = fp / (fp - fq);
      out.push([p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t]);
    }
  }
  return out;
}

function poly(pts) {
  return `polygon(${pts.map(p => `${p[0].toFixed(1)}px ${p[1].toFixed(1)}px`).join(",")})`;
}

// gradiente linear que começa exatamente na dobra e segue na direção (dx, dy)
function grad(W, H, dx, dy, mx, my, stops) {
  const deg = Math.atan2(dx, -dy) * 180 / Math.PI;
  const L = Math.abs(W * dx) + Math.abs(H * dy);
  const sx = W / 2 - dx * L / 2, sy = H / 2 - dy * L / 2;
  const p0 = (mx - sx) * dx + (my - sy) * dy;
  return `linear-gradient(${deg.toFixed(2)}deg, transparent ${p0.toFixed(1)}px, ${stops.map(([o, c]) => `${c} ${(p0 + o).toFixed(1)}px`).join(", ")})`;
}
