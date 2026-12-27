"""Unidad 9: modos común y diferencial, CMFB y offset."""
import numpy as np

from continua import Continua


def modos(M):
    """Matriz [[Add, Acd], [Adc, Acc]] a partir de vo1 = a v1 + b v2, vo2 = c v1 + d v2."""
    M = np.asarray(M, float)
    entra = np.array([[.5, 1], [-.5, 1]])          # (vd, vc) -> (v1, v2)
    sale = np.array([[1, -1], [.5, .5]])           # (vo1, vo2) -> (vod, voc)
    return sale @ M @ entra


def fd_realimentado(v1, v2, R1a=10e3, R2a=40e3, R1b=10e3, R2b=40e3, vocm=0.0):
    """Fully differential ideal: v_a = v_b y (vo1 + vo2)/2 = vocm. Devuelve (vo1, vo2, v_a)."""
    ka, kb = R1a / (R1a + R2a), R1b / (R1b + R2b)
    A = np.array([[ka, -kb], [.5, .5]])
    b = np.array([v2 * (1 - kb) - v1 * (1 - ka), vocm])
    vo1, vo2 = np.linalg.solve(A, b)
    return vo1, vo2, v1 * (1 - ka) + vo1 * ka


def vod_realimentado(v1, v2, vocm=0.0, **r):
    vo1, vo2, _ = fd_realimentado(v1, v2, vocm=vocm, **r)
    return vo1 - vo2


def telescopico(di=0.0, lazo=True, vd=0.0, RS=np.inf, AE=10, desde=None, vg=1.4):
    """Cascode telescópico fully differential de la Recopilación. di: exceso de corriente en M3 y M4."""
    c, lam = Continua(), .1
    kn, kp = 100e-6 / .2**2 / 1.05, 100e-6 / .3**2 / 1.05
    c.V("dd", "0", 2.5), c.V("i1", "0", 1.2 + vd / 2), c.V("i2", "0", 1.2 - vd / 2)
    c.V("cn", "0", 1.4), c.V("cp", "0", 1.1), c.V("vb", "0", .9)
    c.mos("vb", "t", "0", 200e-6 / .2**2 / 1.03, .7, lam=lam)
    for j in "12":
        c.mos("i" + j, "a" + j, "t", kn, .7, lam=lam), c.mos("cn", "o" + j, "a" + j, kn, .7, lam=lam)
        c.mos("g", "p" + j, "dd", kp, .8, "p", lam=lam), c.mos("cp", "o" + j, "p" + j, kp, .8, "p", lam=lam)
        c.I("dd", "p" + j, di)
        c.R("o" + j, "s", RS if np.isfinite(RS) else 1e9)
    if lazo:                                      # referencia corregida para que el reposo dé 1,4 V en la compuerta
        c.V("ref", "0", 1.3 - 1.4 / AE), c.ao("s", "ref", "g", A=AE)
    else:
        c.V("g", "0", vg)
    if desde is None:
        g = dict(dd=2.5, i1=1.2, i2=1.2, cn=1.4, cp=1.1, vb=.9, t=.3, a1=.5, a2=.5, o1=1.3, o2=1.3, p1=2.2, p2=2.2, g=1.4, s=1.3, ref=1.16)
        c.x = np.array([g[k] for k in c.n] + [0.0] * len(c.v))
        s = c.resolver()
    else:
        s = c.resolver(desde.x)
    s.x = c.x
    return s


def parcial_1c(k3=1.0, lazo=True, vx=14.3, ro=1e6, A=100):
    """Segundo parcial 2026, 1C. k3: cuánto más grande es la corriente que dan Q3 y Q4 con la misma V_EB."""
    c = Continua()
    c.V("cc", "0", 15), c.V("b", "0", 5), c.V("ref", "0", 7.5), c.I("t", "0", 1e-3)
    for o in ("o1", "o2"):
        c.npn("b", o, "t", hfe=200, i07=5e-4), c.pnp("x", o, "cc", hfe=200, i07=5e-4 * k3)
        c.R(o, "m", ro), c.R(o, "s", 1e9)         # ro: salida de cada rama; los buffers no cargan
    c.V("m", "0", 7.5)
    if lazo:
        c.ao("s", "ref", "x", A=A)
    else:
        c.V("x", "0", vx)
    g = dict(cc=15, b=5, ref=7.5, t=4.3, x=14.3, o1=7.6, o2=7.6, s=7.6, m=7.5)
    c.x = np.array([g[k] for k in c.n] + [0.0] * len(c.v))
    return c.resolver()


def ganancia_telescopico(RS=np.inf, d=1e-5):
    p, n = telescopico(vd=d, RS=RS), telescopico(vd=-d, RS=RS)
    return ((p["o1"] - p["o2"]) - (n["o1"] - n["o2"])) / (2 * d)


def barrido_cmfb(lazo, di):
    """Modo común de salida contra el exceso de corriente en M3 y M4."""
    vg = float(telescopico()["g"])                # con esta tensión fija el circuito nominal queda centrado
    r = {}
    for rama in (sorted(x for x in di if x >= 0), sorted((x for x in di if x < 0), reverse=True)):
        s = None
        for x in rama:
            s = telescopico(x, lazo, desde=s, vg=vg)
            r[x] = (s["o1"] + s["o2"]) / 2
    return np.array([r[x] for x in di])


# ---------------------------------------------------------------- offset
def montecarlo(Vov, n=20000, AVT=5e-3, AK=.02, area=25.0, semilla=1):
    """AVT en V·µm, AK sin unidad·µm, area en µm². Devuelve (offset del par, error relativo del espejo)."""
    g = np.random.default_rng(semilla)
    dvt, dk = AVT / np.sqrt(area) * g.standard_normal(n), AK / np.sqrt(area) * g.standard_normal(n)
    k1, k2 = 1 - dk / 2, 1 + dk / 2
    par = dvt + Vov * (k2**-.5 - k1**-.5)         # misma corriente en los dos
    espejo = (1 + dk) * (1 - dvt / Vov) ** 2 - 1  # misma V_GS en los dos
    return par, espejo


def chopper(f=50.0, fs=1e3, A=100, vos=5e-3, vi=1e-3, n=2, puntos=40000, fc=150.0):
    """Señal, salida del amplificador, después del segundo mezclador y después del filtro."""
    t = np.linspace(0, n / f, puntos, endpoint=False)
    sq = np.where((t * fs) % 1 < .5, 1.0, -1.0)
    x = vi * np.sin(2 * np.pi * f * t)
    y = A * (x * sq + vos)
    z = y * sq
    F, fr = np.fft.rfft(z), np.fft.rfftfreq(puntos, t[1] - t[0])
    o = np.fft.irfft(F / (1 + 1j * fr / fc) ** 2, puntos)
    return t, x, y, z, o
