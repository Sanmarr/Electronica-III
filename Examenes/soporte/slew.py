"""Cuentas de slew rate y de compensación con copia de corriente (Ahuja).

Frecuencias en Hz, slew rate en V/s.
"""
import numpy as np
from scipy.integrate import solve_ivp

from lazo import CircuitoAC


def dos_bloques(f, A1, A2, k, beta, ideal, f1=np.inf, f2=np.inf):
    """Dos amplificadores en cascada adentro de un lazo.

    k: divisor entre la salida del 1 y la entrada del 2. beta: lo que vuelve al 1.
    ideal: ganancia cerrada con lazo infinito. Devuelve (|H|, |V1/Vi|, |T|).
    """
    a1, a2 = A1 / (1 + 1j * f / f1), A2 / (1 + 1j * f / f2)
    T = a1 * a2 * k * beta
    H = ideal * T / (1 + T)
    return abs(H), abs(H / (a2 * k)), abs(T)


def escalon_slew(V, tau, sr, t):
    """Escalón de un sistema de un polo que no puede moverse más rápido que sr."""
    if V / tau <= sr:
        return V * (1 - np.exp(-t / tau))
    t1 = V / sr - tau                       # hasta acá es una recta
    return np.where(t < t1, sr * t, V - sr * tau * np.exp(-(t - t1) / tau))


def seno_slew(rho, periodos=4, n=4000):
    """Persigue a un seno de amplitud 1 con pendiente limitada a rho veces la necesaria.

    Devuelve (fase / 2 pi, entrada, salida)."""
    x = np.arange(periodos * n + 1) / n
    u, y, paso = np.sin(2 * np.pi * x), np.zeros(periodos * n + 1), 2 * np.pi * rho / n
    for i in range(1, len(x)):
        y[i] = y[i - 1] + np.clip(u[i] - y[i - 1], -paso, paso)
    return x, u, y


def simular_clase(Vi, f=483e3, periodos=14, SR1=1e6, SR2=10e6):
    """Ejercicio 2 de la clase 14 en el tiempo. La entrada crece de a poco. Devuelve (t, v1, vo)."""
    w1, w2, w = 2 * np.pi * 10e3, 2 * np.pi * 100e3, 2 * np.pi * f

    def d(t, v):
        vi = Vi * min(1, t * f / 6) * np.sin(w * t)
        vm = 0.4 * vi + v[1] / 3                          # nodo del menos, con Rin1
        return [np.clip(w1 * (-1000 * vm - v[0]), -SR1, SR1),
                np.clip(w2 * (100 * 0.3 * v[0] - v[1]), -SR2, SR2)]
    t = np.linspace(0, periodos / f, periodos * 200)
    s = solve_ivp(d, (0, t[-1]), [0, 0], t_eval=t, method="LSODA", max_step=5e-9, rtol=1e-6, atol=1e-7)
    return t, s.y[0], s.y[1]


def rec_ahuja(f, C, modo, gmc=1e3, RM=1e-3):
    """V_o/V_i del ejercicio de Ahuja, por nodos. modo: "nada", "miller" o "ahuja".

    gmc es la transconductancia del transistor que copia la corriente."""
    c = CircuitoAC(f)
    c.V("i", "0", 1)
    c.G("0", "1", "i", "0", 10e-3), c.R("1", "0", 100e3), c.C("1", "0", 100e-12)
    c.G("o", "0", "1", "0", 20e-3), c.R("o", "0", 10e3), c.C("o", "0", 1e-9)
    if modo == "miller":
        c.C("o", "m", C), c.R("m", "1", RM)
    elif modo == "ahuja":
        c.C("o", "x", C), c.R("x", "0", 1 / gmc), c.G("0", "1", "x", "0", gmc)
    return c.resolver()["o"]


def cruce(f, T):
    """Cruce y margen de fase de un T calculado punto a punto (sin el signo menos)."""
    i = np.argmax(abs(T) < 1)
    return f[i], 180 + np.degrees(np.unwrap(np.angle(T)))[i]
