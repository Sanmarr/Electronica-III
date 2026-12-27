"""Punto de trabajo de circuitos con transistores, sin suponer V_BE fija ni zona de trabajo.

Resuelve por Newton el circuito con las ecuaciones exponenciales (Ebers-Moll), así que
muestra solo dónde satura, dónde corta y dónde actúa una protección:

    c = Continua()
    c.V("cc", "0", 15), c.R("cc", "b", 1e3)
    c.npn("b", "cc", "e", hfe=50, i07=1)      # base, colector, emisor
    c.R("e", "0", 10)
    s = c.resolver()
    s["e"]                                     # tensión del nodo
    s.ic["Q1"]                                 # corriente de colector, si le pusiste nombre

i07 es la corriente de colector con la que V_BE vale justo 0,7 V.
"""
import numpy as np

VT = 0.025


class Punto(dict):
    def __init__(self, *a):
        super().__init__(*a)
        self.ic, self.ib, self.iv = {}, {}, {}

    def i(self, a, b, r):
        return (self[a] - self[b]) / r


class Continua:
    def __init__(self):
        self.n, self.r, self.f, self.v, self.q, self.d, self.g, self.m = {}, [], [], [], [], [], [], []
        self.x = None

    def _k(self, a):
        return -1 if a == "0" else self.n.setdefault(a, len(self.n))

    def R(self, a, b, r):
        self.r.append((self._k(a), self._k(b), 1 / r))

    def I(self, a, b, i):
        """Fuente de corriente de a hacia b."""
        self.f.append([self._k(a), self._k(b), i])

    def V(self, a, b, v, nombre=None):
        """Devuelve un objeto que se puede modificar: c.v[k][2] = nuevo valor."""
        self.v.append([self._k(a), self._k(b), v, nombre])
        return self.v[-1]

    def npn(self, b, c, e, hfe=100, i07=10e-3, nombre=None, va=np.inf, s=1):
        self.q.append((self._k(b), self._k(c), self._k(e), hfe, i07 * np.exp(-0.7 / VT), s, nombre, va))

    def pnp(self, b, c, e, **k):
        self.npn(b, c, e, s=-1, **k)

    def D(self, a, k, i07=10e-3, vz=None, rz=1.0):
        """Diodo de a (ánodo) a k. Con vz es un zener: en inversa conduce a partir de vz."""
        if vz:
            m = f"_z{len(self.d)}"
            self.R(a, m, max(rz, 1e-3))
            a = m
        self.d.append((self._k(a), self._k(k), i07 * np.exp(-0.7 / VT), vz))

    def ao(self, mas, menos, sal, A=1e5, vmax=np.inf, vmin=-np.inf, ro=1.0):
        """Operacional con saturación suave entre vmin y vmax."""
        self.g.append((self._k(mas), self._k(menos), self._k(sal), A, vmax, vmin, ro))

    def mos(self, g, d, s, k, vt, tipo="n", nombre=None, lam=0.0):
        """I_D = k (V_GS - V_T)^2 en saturación. k ya incluye el 1/2 y W/L."""
        self.m.append((self._k(g), self._k(d), self._k(s), k, abs(vt), 1 if tipo == "n" else -1, nombre, lam))

    # ------------------------------------------------------------------
    def _arma(self, x, gmin, esc, guarda=None):
        n, N = len(self.n), len(self.n) + len(self.v)
        J, F = np.zeros((N + 1, N + 1)), np.zeros(N + 1)      # la última fila y columna son masa
        X = np.append(x, 0.0)

        def g(a, b, c, d, y):                                 # corriente de a hacia b, y (vc - vd)
            J[a, c] += y
            J[a, d] -= y
            J[b, c] -= y
            J[b, d] += y

        def i(a, b, val):
            F[a] += val
            F[b] -= val
        for k in range(n):
            J[k, k] += 1e-12
            F[k] += 1e-12 * X[k]
        for a, b, y in self.r:
            g(a, b, a, b, y), i(a, b, y * (X[a] - X[b]))
        for a, b, val in self.f:
            i(a, b, val * esc)
        for k, (a, b, val, _) in enumerate(self.v):
            j = n + k
            J[a, j] += 1
            J[b, j] -= 1
            F[a] += X[j]
            F[b] -= X[j]
            J[j, a] += 1
            J[j, b] -= 1
            F[j] += X[a] - X[b] - val * esc

        def ex(u):
            u = min(u, 45.0)
            return np.exp(u)
        for b, c, e, hf, Is, s, nom, va in self.q:
            vbe, vbc = s * (X[b] - X[e]), s * (X[b] - X[c])
            ef, er = Is * ex(vbe / VT), Is * ex(vbc / VT)
            hr = 2.0
            k = 1 + max(-vbc, 0) / va
            dk = (-1 / va if vbc < 0 else 0.0)
            ic = (ef - er) * k - (er - Is) / hr
            ib = (ef - Is) / hf + (er - Is) / hr
            gf, gr = ef / VT, er / VT
            i(c, e, s * ic), i(b, e, s * ib)
            g(c, e, b, e, gf * k), g(c, e, b, c, -gr * k - gr / hr + (ef - er) * dk)
            g(b, e, b, e, gf / hf + gmin), g(b, e, b, c, gr / hr)
            i(b, e, gmin * (X[b] - X[e]))
            g(b, c, b, c, gmin), i(b, c, gmin * (X[b] - X[c]))
            if guarda is not None and nom:
                guarda.ic[nom], guarda.ib[nom] = ic, ib
        for a, k, Is, vz in self.d:
            v = X[a] - X[k]
            ed = Is * ex(v / VT)
            y, val = ed / VT + gmin, ed - Is + gmin * v
            if vz:
                ez = 5e-3 * ex((-v - vz) / VT)
                y, val = y + ez / VT, val - ez
            g(a, k, a, k, y), i(a, k, val)
        for p, m, o, A, vM, vm, ro in self.g:
            u = A * (X[p] - X[m])
            if np.isfinite(vM):
                cen, amp = (vM + vm) / 2, (vM - vm) / 2
                t = np.tanh((u - cen) / amp)
                vo, dv = cen + amp * t, max(A * (1 - t * t), 1e-3 * A if gmin > 1e-10 else 1e-9)
            else:
                vo, dv = u, A
            i(o, -1, (X[o] - vo) / ro)
            J[o, o] += 1 / ro
            J[o, p] -= dv / ro
            J[o, m] += dv / ro
        for gg, d, so, k, vt, s, nom, lam in self.m:
            vds = s * (X[d] - X[so])
            inv = vds < 0
            D, S = (so, d) if inv else (d, so)
            vds, vgs = abs(vds), s * (X[gg] - X[S])
            ov = vgs - vt
            if ov <= 0:
                idd, gm, gds = 0.0, 0.0, 0.0
            elif vds >= ov:
                idd, gm, gds = k * ov**2 * (1 + lam * vds), 2 * k * ov * (1 + lam * vds), k * ov**2 * lam
            else:
                w = 1 + lam * vds
                idd = k * (2 * ov * vds - vds**2) * w
                gm, gds = 2 * k * vds * w, k * (2 * ov - 2 * vds) * w + k * (2 * ov * vds - vds**2) * lam
            i(D, S, s * idd), g(D, S, gg, S, gm), g(D, S, D, S, gds + gmin), i(D, S, gmin * (X[D] - X[S]))
            if guarda is not None and nom:
                guarda.ic[nom] = -idd if inv else idd
        J[-1, :] = 0
        J[:, -1] = 0
        J[-1, -1] = 1
        F[-1] = 0
        return J, F

    def _newton(self, x, gmin, esc, n=400):
        nn = len(self.n)
        for _ in range(n):
            J, F = self._arma(x, gmin, esc)
            dx = -np.linalg.solve(J, F)[:-1]
            paso = max(abs(dx[:nn])) if nn else 0
            lim = 0.1 if paso > 0.1 else paso
            x = x + (dx * (lim / paso) if paso > 0.1 else dx)
            if paso < 1e-9:
                return x
        return None

    def resolver(self, desde=None):
        """desde: solución anterior, para barrer un parámetro sin arrancar de cero."""
        N = len(self.n) + len(self.v)
        x = None
        if desde is None:
            desde = self.x
        if desde is not None and len(desde) == N:
            x = self._newton(desde, 1e-13, 1.0)
        if x is None:
            x = np.zeros(N)
            for esc in np.linspace(0.1, 1, 10):
                y = self._newton(x, 1e-6, esc, 600)
                x = x if y is None else y
            for gm in 10.0 ** np.arange(-6, -14, -1):
                y = self._newton(x, gm, 1.0, 900)
                if y is None:
                    raise RuntimeError("no converge")
                x = y
        self.x = x
        s = Punto({k: x[i] for k, i in self.n.items()})
        s["0"] = 0.0
        self._arma(x, 0.0, 1.0, s)
        for k, (*_, nom) in enumerate(self.v):
            if nom:
                s.iv[nom] = -x[len(self.n) + k]              # corriente que entrega la fuente
        return s
