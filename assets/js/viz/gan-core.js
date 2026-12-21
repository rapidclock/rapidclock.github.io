// The GAN of the "Generative Adversarial Networks" page, in plain JavaScript:
// a generator and a discriminator, each a small ReLU network, trained in
// turns with Adam (beta1 = 0.5, as in the program). Batches are row-major
// Float64Arrays; nothing here touches the page.

export const Z = 2; // size of the noise vector the generator starts from
const BATCH = 128;

/** The three data sets the visual offers. Each returns a sampler and the "modes" to count. */
export function dataset(kind) {
  if (kind === "ring") {
    // A continuous ring of radius 2: "modes" are eight equal arcs of it.
    const modes = Array.from({ length: 8 }, (_, k) => [2 * Math.cos((2 * Math.PI * k) / 8), 2 * Math.sin((2 * Math.PI * k) / 8)]);
    return {
      kind,
      modes,
      sample: (r) => {
        const a = r.uniform(0, 2 * Math.PI);
        const rad = 2 + r.normal(0, 0.05);
        return [rad * Math.cos(a), rad * Math.sin(a)];
      },
      // a point is "on the data" if it is near the ring; its mode is its arc
      locate: (x, y) => {
        const arc = ((Math.round((Math.atan2(y, x) / (2 * Math.PI)) * 8) % 8) + 8) % 8;
        return { mode: arc, on: Math.abs(Math.hypot(x, y) - 2) < 0.3 };
      },
    };
  }
  const K = kind === "two" ? 2 : 8;
  const modes = Array.from({ length: K }, (_, k) => [2 * Math.cos((2 * Math.PI * k) / K), 2 * Math.sin((2 * Math.PI * k) / K)]);
  return {
    kind,
    modes,
    sample: (r) => {
      const [cx, cy] = modes[r.int(0, K - 1)];
      return [cx + r.normal(0, 0.1), cy + r.normal(0, 0.1)];
    },
    locate: (x, y) => {
      let best = 0;
      let bd = Infinity;
      modes.forEach(([cx, cy], k) => {
        const d = Math.hypot(x - cx, y - cy);
        if (d < bd) [bd, best] = [d, k];
      });
      return { mode: best, on: bd < 0.3 };
    },
  };
}

/** He-initialised layers, like the program's init(). */
export function makeNet(sizes, r) {
  return sizes.slice(1).map((m, l) => {
    const n = sizes[l];
    return { n, m, W: Float64Array.from({ length: n * m }, () => r.normal(0, Math.sqrt(2 / n))), b: new Float64Array(m) };
  });
}

/** Forward pass for a batch of `rows` inputs; returns every layer's values (ReLU between layers). */
export function forward(net, X, rows) {
  const values = [X];
  let x = X;
  net.forEach(({ n, m, W, b }, l) => {
    const out = new Float64Array(rows * m);
    for (let r = 0; r < rows; r++) {
      const o = r * m;
      for (let j = 0; j < m; j++) out[o + j] = b[j];
      for (let i = 0; i < n; i++) {
        const xi = x[r * n + i];
        if (xi === 0) continue;
        const wi = i * m;
        for (let j = 0; j < m; j++) out[o + j] += xi * W[wi + j];
      }
      if (l < net.length - 1) for (let j = 0; j < m; j++) if (out[o + j] < 0) out[o + j] = 0;
    }
    values.push(out);
    x = out;
  });
  return values;
}

/** Backpropagation: weight gradients, and the blame on the network's input. */
export function backward(net, values, blame, rows, weights = true) {
  const grads = new Array(net.length);
  for (let l = net.length - 1; l >= 0; l--) {
    const { n, m, W } = net[l];
    if (l < net.length - 1) {
      const v = values[l + 1];
      for (let k = 0; k < blame.length; k++) if (v[k] <= 0) blame[k] = 0; // back through ReLU
    }
    const x = values[l];
    const gW = new Float64Array(n * m);
    const gb = new Float64Array(m);
    const below = new Float64Array(rows * n);
    for (let r = 0; r < rows; r++) {
      const o = r * m;
      if (weights) for (let j = 0; j < m; j++) gb[j] += blame[o + j];
      for (let i = 0; i < n; i++) {
        const xi = x[r * n + i];
        const wi = i * m;
        let s = 0;
        if (weights && xi !== 0) {
          for (let j = 0; j < m; j++) {
            const bl = blame[o + j];
            gW[wi + j] += xi * bl;
            s += bl * W[wi + j];
          }
        } else {
          for (let j = 0; j < m; j++) s += blame[o + j] * W[wi + j];
        }
        below[r * n + i] = s;
      }
    }
    grads[l] = [gW, gb];
    blame = below;
  }
  return { grads, blame };
}

export function adam(net, lr) {
  const zeros = () => net.map(({ W, b }) => [new Float64Array(W.length), new Float64Array(b.length)]);
  return { net, lr, t: 0, m: zeros(), v: zeros() };
}

function adamStep(opt, grads) {
  opt.t += 1;
  const c1 = 1 - 0.5 ** opt.t;
  const c2 = 1 - 0.999 ** opt.t;
  opt.net.forEach((layer, l) => {
    [layer.W, layer.b].forEach((p, j) => {
      const g = grads[l][j];
      const m = opt.m[l][j];
      const v = opt.v[l][j];
      for (let k = 0; k < p.length; k++) {
        m[k] = 0.5 * m[k] + 0.5 * g[k];
        v[k] = 0.999 * v[k] + 0.001 * g[k] * g[k];
        p[k] -= (opt.lr * (m[k] / c1)) / (Math.sqrt(v[k] / c2) + 1e-8);
      }
    });
  });
}

export const sigmoid = (s) => 1 / (1 + Math.exp(-s));

function noise(r, rows) {
  return Float64Array.from({ length: rows * Z }, () => r.normal(0, 1));
}

function realBatch(data, r, rows) {
  const X = new Float64Array(rows * 2);
  for (let i = 0; i < rows; i++) [X[2 * i], X[2 * i + 1]] = data.sample(r);
  return X;
}

/** One discriminator step: score real points up, generated points down. */
export function trainDiscriminator(game) {
  const { G, D, optD, data, r } = game;
  const n = BATCH;
  const fake = forward(G, noise(r, n), n).at(-1);
  // Real and generated points go through in one batch of 2n rows; the
  // gradients add up exactly as the program's two backward passes do.
  const both = new Float64Array(4 * n);
  both.set(realBatch(data, r, n));
  both.set(fake, 2 * n);
  const v = forward(D, both, 2 * n);
  const score = v.at(-1);
  const blame = new Float64Array(2 * n);
  for (let i = 0; i < n; i++) blame[i] = (sigmoid(score[i]) - 1) / n; // loss: -log D(real)
  for (let i = n; i < 2 * n; i++) blame[i] = sigmoid(score[i]) / n; //  loss: -log(1 - D(fake))
  adamStep(optD, backward(D, v, blame, 2 * n).grads);
}

/** One generator step: move generated points to where the discriminator says "real". */
export function trainGenerator(game) {
  const { G, D, optG, r, loss } = game;
  const n = BATCH;
  const vg = forward(G, noise(r, n), n);
  const vd = forward(D, vg.at(-1), n);
  // -log D(fake): blame (D - 1); the "minimise log(1 - D(fake))" form: blame -D
  const blame = vd.at(-1).map((s) => (loss === "log1m" ? -sigmoid(s) : sigmoid(s) - 1) / n);
  const onPoints = backward(D, vd, blame, n, false).blame; // the discriminator's weights are not touched
  adamStep(optG, backward(G, vg, onPoints, n).grads);
}

export function newGame({ seed = 1, kind = "eight", lrD = 1e-3, gSteps = 1, loss = "neglog", r }) {
  const data = dataset(kind);
  const G = makeNet([Z, 32, 32, 2], r);
  const D = makeNet([2, 32, 32, 1], r);
  return { seed, data, G, D, optG: adam(G, 1e-3), optD: adam(D, lrD), gSteps, loss, r, round: 0 };
}

export function playRound(game) {
  trainDiscriminator(game);
  for (let s = 0; s < game.gSteps; s++) trainGenerator(game);
  game.round += 1;
}

/** Where generated points land: modes covered (>= 2% of points each), share on the data, favourite mode. */
export function describe(game, points) {
  const K = game.data.modes.length;
  const count = new Array(K).fill(0);
  const countOn = new Array(K).fill(0);
  let on = 0;
  for (let i = 0; i < points.length; i += 2) {
    const loc = game.data.locate(points[i], points[i + 1]);
    count[loc.mode] += 1;
    if (loc.on) {
      on += 1;
      countOn[loc.mode] += 1;
    }
  }
  const total = points.length / 2;
  const fav = count.indexOf(Math.max(...count));
  const coveredMask = countOn.map((c) => c >= 0.02 * total);
  // How spread out the points are: root-mean-square distance from their mean.
  let [mx, my, ss] = [0, 0, 0];
  for (let i = 0; i < points.length; i += 2) [mx, my] = [mx + points[i] / total, my + points[i + 1] / total];
  for (let i = 0; i < points.length; i += 2) ss += ((points[i] - mx) ** 2 + (points[i + 1] - my) ** 2) / total;
  return {
    covered: coveredMask.filter(Boolean).length,
    coveredMask,
    onShares: countOn.map((c) => c / total),
    K,
    onShare: on / total,
    favourite: fav,
    favShare: count[fav] / total,
    spread: Math.sqrt(ss),
  };
}

/** The discriminator's verdict (probability "real") for a batch of points. */
export function verdicts(game, X, rows) {
  return forward(game.D, X, rows).at(-1).map(sigmoid);
}

/** For each point, the direction the generator's loss pushes it (minus the gradient). */
export function pushes(game, X, rows) {
  const vd = forward(game.D, X, rows);
  const blame = vd.at(-1).map((s) => (game.loss === "log1m" ? -sigmoid(s) : sigmoid(s) - 1));
  const g = backward(game.D, vd, blame, rows, false).blame;
  return g.map((v) => -v);
}
