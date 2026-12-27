"""Más componentes para dibujar: transistores en cualquier posición, diodos, zeners y rieles.
Lo usan las unidades 5 en adelante. Amplía el Analogico de analogico.py."""
import numpy as np
from matplotlib.patches import Circle, Polygon

from analogico import Analogico, _fin  # noqa: F401  (_fin se reexporta)
from estilo import FONDO, GRIS, TINTA

LW = 1.6


class Placa(Analogico):
    # -- rieles y nombres
    def riel(self, x1, x2, y, nombre="", lado="izq", color=TINTA):
        self.cable((x1, y), (x2, y), lw=2.2, color=color)
        if nombre:
            self.texto(x1 - 0.15 if lado == "izq" else x2 + 0.15, y, nombre, ha="right" if lado == "izq" else "left")

    def alim(self, x, y, nombre="$V_{CC}$"):
        """Rayita de alimentación en (x, y), con el nombre arriba."""
        self.cable((x - 0.26, y), (x + 0.26, y), lw=2.2)
        self.texto(x, y + 0.27, nombre, fontsize=9.5)

    def nota(self, x, y, s, color=GRIS, ha="center", fontsize=9):
        self.texto(x, y, s, color=color, ha=ha, fontsize=fontsize)

    def salto(self, x, y, color=TINTA):
        """Un cable horizontal que pasa por encima de otro, centrado en x. Mide 0,32."""
        t = np.linspace(np.pi, 0, 20)
        self.ax.plot(x + 0.16 * np.cos(t), y + 0.16 * np.sin(t), color=color, lw=LW, zorder=3)

    def salida(self, x1, x2, y, nombre="$V_o$", color=TINTA):
        self.cable((x1, y), (x2, y)), self.borne(x2 + 0.07, y)
        self.texto(x2 + 0.07, y + 0.33, nombre, color=color)

    # -- bipolares verticales: terminales en y ± 0.7, base en x - 0.7 (x + 0.7 si esp)
    def q(self, x, y, tipo="npn", nombre="", esp=False, color=TINTA):
        """NPN: colector arriba. PNP: emisor arriba. esp: base a la derecha."""
        s = 1 if esp else -1
        self.cable((x + s * .7, y), (x + s * .25, y), color=color)
        self.cable((x + s * .25, y + .32), (x + s * .25, y - .32), lw=2.6, color=color)
        if tipo == "npn":
            self.cable((x + s * .25, y + .13), (x, y + .36), (x, y + .7), color=color)
            self.cable((x, y - .36), (x, y - .7), color=color)
            self.flecha((x + s * .25, y - .13), (x - s * .01, y - .38), color=color)
        else:
            self.cable((x + s * .25, y - .13), (x, y - .36), (x, y - .7), color=color)
            self.cable((x, y + .36), (x, y + .7), color=color)
            self.flecha((x, y + .38), (x + s * .24, y + .13), color=color)
        self.texto(x - s * .16, y, nombre, ha="left" if s < 0 else "right", fontsize=9, color=GRIS)

    def paso(self, x, y, tipo="npn", nombre="", color=TINTA):
        """Transistor acostado sobre un cable horizontal; la base sale para abajo, en (x, y - 0.8).
        NPN: colector a la izquierda. PNP: emisor a la izquierda. Ocupa x ± 0.7."""
        self.cable((x - .7, y), (x - .36, y), color=color), self.cable((x + .36, y), (x + .7, y), color=color)
        self.cable((x - .32, y - .28), (x + .32, y - .28), lw=2.6, color=color)
        self.cable((x, y - .28), (x, y - .8), color=color)
        a, b = ((x - .36, y), (x - .13, y - .28)), ((x + .13, y - .28), (x + .38, y))
        if tipo == "npn":
            self.cable(*a, color=color), self.flecha(*b, color=color)
        else:
            self.flecha(*a, color=color), self.cable(*b, color=color)
        self.texto(x, y + .32, nombre, fontsize=9, color=GRIS)

    def techo(self, x, y, tipo="npn", nombre="", color=TINTA):
        """Transistor acostado con la base para arriba, en (x, y + 0.8). NPN: colector a la izquierda."""
        self.cable((x - .7, y), (x - .36, y), color=color), self.cable((x + .36, y), (x + .7, y), color=color)
        self.cable((x - .32, y + .28), (x + .32, y + .28), lw=2.6, color=color)
        self.cable((x, y + .28), (x, y + .8), color=color)
        a, b = ((x - .36, y), (x - .13, y + .28)), ((x + .13, y + .28), (x + .38, y))
        if tipo == "npn":
            self.cable(*a, color=color), self.flecha(*b, color=color)
        else:
            self.flecha(*a, color=color), self.cable(*b, color=color)
        self.texto(x, y - .3, nombre, fontsize=9, color=color if color != TINTA else GRIS)

    def paso_mos(self, x, y, tipo="p", nombre="", color=TINTA):
        """MOSFET acostado. PMOS: surtidor a la izquierda. Compuerta abajo, en (x, y - 0.8)."""
        for s in (-1, 1):
            self.cable((x + s * .7, y), (x + s * .28, y), (x + s * .28, y - .24), color=color)
        self.cable((x - .36, y - .24), (x + .36, y - .24), lw=2.4, color=color)
        self.cable((x - .28, y - .38), (x + .28, y - .38), lw=2.4, color=color)
        self.cable((x, y - .38), (x, y - .8), color=color)
        if tipo == "p":
            self.flecha((x - .62, y), (x - .3, y), color=color)
        else:
            self.flecha((x + .28, y), (x + .6, y), color=color)
        self.texto(x, y + .32, nombre, fontsize=9, color=GRIS)

    # -- MOS verticales con flecha en el surtidor: terminales en y ± 0.6, compuerta en x - 0.8
    def m(self, x, y, tipo="n", nombre="", esp=False, color=TINTA):
        """NMOS: drenaje arriba. PMOS: surtidor arriba. esp: compuerta a la derecha."""
        s = 1 if esp else -1
        self.cable((x, y + .6), (x, y + .28), (x + s * .2, y + .28), color=color)
        self.cable((x, y - .6), (x, y - .28), (x + s * .2, y - .28), color=color)
        self.cable((x + s * .2, y + .36), (x + s * .2, y - .36), color=color, lw=2.4)
        self.cable((x + s * .34, y + .28), (x + s * .34, y - .28), color=color, lw=2.4)
        self.cable((x + s * .34, y), (x + s * .8, y), color=color)
        if tipo == "n":
            self.flecha((x + s * .2, y - .28), (x - s * .06, y - .28), color=color)
        else:
            self.flecha((x - s * .06, y + .28), (x + s * .2, y + .28), color=color)
        self.texto(x - s * .16, y, nombre, ha="left" if s < 0 else "right", fontsize=9, color=GRIS)

    # -- diodos verticales entre y1 (arriba) e y2 (abajo)
    def diodo(self, x, y1, y2, nombre="", lado="der", color=TINTA, zener=False, catodo_abajo=False):
        """Diodo común: conduce hacia abajo. Zener: el cátodo queda arriba, salvo catodo_abajo."""
        ym, s = (y1 + y2) / 2, -1 if zener and not catodo_abajo else 1
        self.cable((x, y1), (x, ym + .2), color=color), self.cable((x, y2), (x, ym - .2), color=color)
        self.ax.add_patch(Polygon([(x - .22, ym + s * .2), (x + .22, ym + s * .2), (x, ym - s * .18)], fc=FONDO, ec=color, lw=LW, zorder=3))
        k = ym - s * .2
        if zener:
            self.cable((x - .32, k - .1), (x - .22, k), (x + .22, k), (x + .32, k + .1), lw=2.2, color=color)
        else:
            self.cable((x - .22, k), (x + .22, k), lw=2.2, color=color)
        d = .36 if lado == "der" else -.36
        self.texto(x + d, ym, nombre, ha="left" if d > 0 else "right", fontsize=9.5, color=color)

    def zener(self, x, y1, y2, nombre="", lado="der", color=TINTA, masa=False, catodo_abajo=False):
        self.diodo(x, y1, y2, nombre, lado, color, True, catodo_abajo)
        if masa:
            self.gnd(x, y2)

    # -- fuente de corriente hacia abajo entre y1 e y2
    def fi(self, x, y1, y2, nombre="", lado="der", color=TINTA, arriba=False):
        ym = (y1 + y2) / 2
        self.cable((x, y1), (x, ym + .3), color=color), self.cable((x, y2), (x, ym - .3), color=color)
        self.ax.add_patch(Circle((x, ym), .3, fc=FONDO, ec=color, lw=LW, zorder=3))
        p, r = (x, ym + .2), (x, ym - .22)
        self.flecha(*((r, p) if arriba else (p, r)), color=color)
        d = .42 if lado == "der" else -.42
        self.texto(x + d, ym, nombre, ha="left" if d > 0 else "right", fontsize=9.5, color=color)

    def ajuste(self, x, y, vertical=False, color=TINTA):
        """Flecha diagonal: la resistencia centrada en (x, y) es ajustable."""
        self.flecha((x - .3, y - .3), (x + .32, y + .32), color=color, lw=1.2)
