// A small fully connected network for visuals that train in the browser:
// hidden layers (ReLU unless told otherwise), one sigmoid output, binary
// cross-entropy, trained by Adam on mini-batches. Plain arrays of
// Float64Array, no dependencies.

// Each activation: the function of the weighted sum, its slope written in
// terms of the output, and the gain used to scale the starting weights.
const ACTIVATIONS = {
  relu: { f: (s) => Math.max(0, s), slope: (a) => (a > 0 ? 1 : 0), gain: 2 },
  tanh: { f: Math.tanh, slope: (a) => 1 - a * a, gain: 1 },
  sigmoid: { f: (s) => 1 / (1 + Math.exp(-s)), slope: (a) => a * (1 - a), gain: 1 },
  none: { f: (s) => s, slope: () => 1, gain: 1 },
};

export function makeMLP(sizes, r, init = "scaled", activation = "relu") {
  const act = ACTIVATIONS[activation];
  const W = [];
  const b = [];
  for (let l = 0; l < sizes.length - 1; l++) {
    const [n, m] = [sizes[l], sizes[l + 1]];
    const scale = init === "zeros" ? 0 : Math.sqrt(act.gain / n) * (init === "large" ? 12 : 1);
    W.push(Float64Array.from({ length: n * m }, () => (scale ? r.normal(0, scale) : 0)));
    b.push(new Float64Array(m));
  }
  const zeroLike = () => ({ W: W.map((w) => new Float64Array(w.length)), b: b.map((v) => new Float64Array(v.length)) });
  return { sizes, act, W, b, m: zeroLike(), v: zeroLike(), t: 0 };
}

// Forward pass for one input; returns every layer's activations and the logit.
export function forwardOne(net, x) {
  const acts = [Float64Array.from(x)];
  const L = net.sizes.length - 1;
  for (let l = 0; l < L; l++) {
    const [n, m] = [net.sizes[l], net.sizes[l + 1]];
    const a = acts[l];
    const out = new Float64Array(m);
    const W = net.W[l];
    for (let j = 0; j < m; j++) {
      let s = net.b[l][j];
      for (let i = 0; i < n; i++) s += a[i] * W[i * m + j];
      out[j] = l < L - 1 ? net.act.f(s) : s;
    }
    acts.push(out);
  }
  return acts;
}

export function predict(net, x) {
  const acts = forwardOne(net, x);
  const z = acts[acts.length - 1][0];
  return 1 / (1 + Math.exp(-z));
}

export function lossOn(net, X, y) {
  let loss = 0;
  let right = 0;
  for (let k = 0; k < X.length; k++) {
    const p = Math.min(1 - 1e-9, Math.max(1e-9, predict(net, X[k])));
    loss -= y[k] ? Math.log(p) : Math.log(1 - p);
    if ((p > 0.5 ? 1 : 0) === y[k]) right++;
  }
  return { loss: loss / X.length, acc: right / X.length };
}

// One Adam step on a batch. decay is decoupled weight decay (AdamW).
// Returns the typical (root mean square) gradient of each layer's weights.
export function stepBatch(net, X, y, idx, lr, decay = 0) {
  const L = net.sizes.length - 1;
  const gW = net.W.map((w) => new Float64Array(w.length));
  const gb = net.b.map((v) => new Float64Array(v.length));
  for (const k of idx) {
    const acts = forwardOne(net, X[k]);
    const p = 1 / (1 + Math.exp(-acts[L][0]));
    let delta = Float64Array.of((p - y[k]) / idx.length);
    for (let l = L - 1; l >= 0; l--) {
      const [n, m] = [net.sizes[l], net.sizes[l + 1]];
      const a = acts[l];
      const W = net.W[l];
      for (let j = 0; j < m; j++) {
        gb[l][j] += delta[j];
        if (delta[j] === 0) continue;
        for (let i = 0; i < n; i++) gW[l][i * m + j] += a[i] * delta[j];
      }
      if (l > 0) {
        const next = new Float64Array(n);
        for (let i = 0; i < n; i++) {
          const slope = net.act.slope(a[i]);
          if (slope === 0) continue;
          let s = 0;
          for (let j = 0; j < m; j++) s += delta[j] * W[i * m + j];
          next[i] = s * slope;
        }
        delta = next;
      }
    }
  }
  net.t += 1;
  const [b1, b2, eps] = [0.9, 0.999, 1e-8];
  const c1 = 1 - b1 ** net.t;
  const c2 = 1 - b2 ** net.t;
  const update = (P, G, M, V, wd) => {
    for (let i = 0; i < P.length; i++) {
      M[i] = b1 * M[i] + (1 - b1) * G[i];
      V[i] = b2 * V[i] + (1 - b2) * G[i] * G[i];
      P[i] -= lr * ((M[i] / c1) / (Math.sqrt(V[i] / c2) + eps) + wd * P[i]);
    }
  };
  for (let l = 0; l < L; l++) {
    update(net.W[l], gW[l], net.m.W[l], net.v.W[l], decay);
    update(net.b[l], gb[l], net.m.b[l], net.v.b[l], 0);
  }
  return gW.map((g) => Math.sqrt(g.reduce((t, v) => t + v * v, 0) / g.length));
}
