// Adapted from biomwalk/TrackerView-site-; see references/source.md.
export class OneEuro {
  constructor(minCutoff = 1.0, beta = 0.007, dCutoff = 1.0) {
    Object.assign(this, { minCutoff, beta, dCutoff });
    this.x = null;
    this.dx = 0;
    this.t = null;
  }
  static alpha(cutoff, dt) {
    const tau = 1 / (2 * Math.PI * cutoff);
    return 1 / (1 + tau / dt);
  }
  filter(x, tSec) {
    if (this.x === null) {
      this.x = x;
      this.t = tSec;
      return x;
    }
    const dt = Math.max(1e-3, tSec - this.t);
    this.t = tSec;
    const dx = (x - this.x) / dt;
    this.dx += OneEuro.alpha(this.dCutoff, dt) * (dx - this.dx);
    const cutoff = this.minCutoff + this.beta * Math.abs(this.dx);
    this.x += OneEuro.alpha(cutoff, dt) * (x - this.x);
    return this.x;
  }
  reset() {
    this.x = null;
    this.dx = 0;
    this.t = null;
  }
}

function featureVector(g) {
  if (!g) return new Array(13).fill(NaN);
  // Iris offset (u, v), eye openness, head pose and head position, plus a few interactions.
  return [
    g.u, g.v, g.open,
    g.yaw, g.pitch,
    g.hx, g.hy, g.hz,
    g.u * g.u, g.v * g.v, g.u * g.v,
    g.u * g.yaw, g.v * g.pitch,
  ];
}

/** Solve (A) x = b for a small dense system with Gaussian elimination + partial pivoting. */
function solve(A, b) {
  const n = b.length;
  const M = A.map((row, i) => [...row, b[i]]);
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
    [M[c], M[p]] = [M[p], M[c]];
    const d = M[c][c] || 1e-12;
    for (let r = c + 1; r < n; r++) {
      const k = M[r][c] / d;
      for (let k2 = c; k2 <= n; k2++) M[r][k2] -= k * M[c][k2];
    }
  }
  const x = new Array(n).fill(0);
  for (let r = n - 1; r >= 0; r--) {
    let s = M[r][n];
    for (let c = r + 1; c < n; c++) s -= M[r][c] * x[c];
    x[r] = s / (M[r][r] || 1e-12);
  }
  return x;
}

export class GazeModel {
  constructor() {
    this.samples = [];
    this.wx = null;
    this.wy = null;
    this.mean = null;
    this.std = null;
    this.offset = { x: 0, y: 0 };
    this.lambda = 0.5;
    this.fx = new OneEuro(0.6, 0.02);
    this.fy = new OneEuro(0.6, 0.02);
  }

  get calibrated() {
    return !!this.wx;
  }

  clear() {
    this.samples = [];
    this.wx = this.wy = this.mean = this.std = null;
    this.offset = { x: 0, y: 0 };
    this.fx.reset(); this.fy.reset();
  }

  /** target: normalised screen coords 0..1 */
  addSample(gazeFeatures, target) {
    const f = featureVector(gazeFeatures);
    if (![...f, target?.x, target?.y].every(Number.isFinite)) return false;
    this.samples.push({ f, t: { ...target } });
    return true;
  }

  #standardise(f) {
    return [1, ...f.map((v, i) => (v - this.mean[i]) / this.std[i])];
  }

  fit() {
    this.wx = this.wy = null;
    const S = this.samples;
    if (S.length < 20) return null;
    const d = S[0].f.length;
    this.mean = new Array(d).fill(0);
    this.std = new Array(d).fill(0);
    for (const s of S) s.f.forEach((v, i) => (this.mean[i] += v / S.length));
    for (const s of S) s.f.forEach((v, i) => (this.std[i] += (v - this.mean[i]) ** 2 / S.length));
    this.std = this.std.map((v) => Math.sqrt(v) || 1);

    const X = S.map((s) => this.#standardise(s.f));
    const n = d + 1;
    const A = Array.from({ length: n }, () => new Array(n).fill(0));
    const bx = new Array(n).fill(0);
    const by = new Array(n).fill(0);
    X.forEach((row, k) => {
      for (let i = 0; i < n; i++) {
        bx[i] += row[i] * S[k].t.x;
        by[i] += row[i] * S[k].t.y;
        for (let j = 0; j < n; j++) A[i][j] += row[i] * row[j];
      }
    });
    for (let i = 1; i < n; i++) A[i][i] += this.lambda; // ridge (not on bias)
    this.wx = solve(A, bx);
    this.wy = solve(A, by);
    this.offset = { x: 0, y: 0 };
    this.fx.reset();
    this.fy.reset();

    // In-sample error in normalised units (optimistic, but a useful sanity check)
    let err = 0;
    X.forEach((row, k) => {
      const px = row.reduce((s, v, i) => s + v * this.wx[i], 0);
      const py = row.reduce((s, v, i) => s + v * this.wy[i], 0);
      err += Math.hypot(px - S[k].t.x, py - S[k].t.y);
    });
    return err / X.length;
  }

  /** Returns smoothed normalised screen coords {x, y} (0..1), or null if not calibrated. */
  predict(gazeFeatures, tSec, smooth = true) {
    if (!this.calibrated || !featureVector(gazeFeatures).every(Number.isFinite) || (smooth && !Number.isFinite(tSec))) return null;
    const row = this.#standardise(featureVector(gazeFeatures));
    let x = row.reduce((s, v, i) => s + v * this.wx[i], 0) + this.offset.x;
    let y = row.reduce((s, v, i) => s + v * this.wy[i], 0) + this.offset.y;
    if (smooth) {
      x = this.fx.filter(x, tSec);
      y = this.fy.filter(y, tSec);
    }
    return { x: Math.min(1.05, Math.max(-0.05, x)), y: Math.min(1.05, Math.max(-0.05, y)) };
  }
}
