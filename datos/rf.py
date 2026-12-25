"""Los datos y modelos del curso «Matemática del riesgo financiero» (https://aaramirez.github.io/mate-riesgo-financiero/).

Todo es ficticio (Banco Ejemplo), salvo indices(), que viene de la biblioteca pública de Kenneth French.
Montos en millones de dólares (M), salvo donde se dice otra cosa.

Uso:
    from rf import mercado, perdida_mesa, SIGMA, creditos, MIG, BALANCE

Las tablas se leen del CSV que esté junto a este archivo o, si no está, del sitio del curso.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats

URL = "https://aaramirez.github.io/mate-riesgo-financiero/datos/"
AQUI = Path(__file__).resolve().parent
N = stats.norm

# ---------------- la mesa de tesorería ----------------
S0, UNIDADES = 100.0, 0.4             # fondo de acciones: 0,4 M de participaciones a 100 = 40 M
DIVISA = 20.0                         # posición en euros, en M de dólares
NOMINAL, CUPON, PLAZO = 50.0, 0.04, 5 # bono del Estado: cupón anual 4 %, 5 años
Y0 = 0.04                             # tasa del bono (efectiva anual) y tasa libre de riesgo (continua) de la opción
CALLS, K, T_OP, VOL0 = 0.6, 105.0, 0.25, 0.20   # 0,6 M de opciones de compra vendidas
FACTORES = ["acciones", "divisa", "tasa", "vol"]
# desviaciones diarias: 1,25 %; 0,6 %; 6 puntos básicos; 0,8 puntos de volatilidad
SD = np.array([0.0125, 0.006, 0.0006, 0.008])
RHO = np.array([[1, .30, .25, -.70], [.30, 1, .10, -.20], [.25, .10, 1, -.20], [-.70, -.20, -.20, 1]])
SIGMA = np.outer(SD, SD) * RHO        # covarianza diaria de los factores


def bs_call(s, k, t, r, v):
    """Precio de una opción de compra europea (Black-Scholes)."""
    d1 = (np.log(s / k) + (r + v * v / 2) * t) / (v * np.sqrt(t))
    return s * N.cdf(d1) - k * np.exp(-r * t) * N.cdf(d1 - v * np.sqrt(t))


def precio_bono(y, nominal=NOMINAL, cupon=CUPON, plazo=PLAZO):
    t = np.arange(1, plazo + 1)
    f = np.where(t == plazo, cupon + 1, cupon) * nominal
    return (f / (1 + np.asarray(y)[..., None]) ** t).sum(-1)


def perdida_mesa(x, por_posicion=False):
    """Pérdida (M) con revaluación completa e instantánea. x: cambios de los factores en las columnas
    [rendimiento log de las acciones, rendimiento log de la divisa, cambio de tasa, cambio de volatilidad]."""
    x = np.atleast_2d(x)
    s, v = S0 * np.exp(x[:, 0]), np.maximum(VOL0 + x[:, 3], 0.01)
    p = np.column_stack([
        -UNIDADES * (s - S0),
        -DIVISA * (np.exp(x[:, 1]) - 1),
        -(precio_bono(Y0 + x[:, 2]) - precio_bono(np.array(Y0))),
        CALLS * (bs_call(s, K, T_OP, Y0, v) - bs_call(S0, K, T_OP, Y0, VOL0))])
    return p if por_posicion else p.sum(1)


def griegas():
    """delta, gamma, vega de una opción de compra de la mesa."""
    d1 = (np.log(S0 / K) + (Y0 + VOL0 ** 2 / 2) * T_OP) / (VOL0 * np.sqrt(T_OP))
    return N.cdf(d1), N.pdf(d1) / (S0 * VOL0 * np.sqrt(T_OP)), S0 * N.pdf(d1) * np.sqrt(T_OP)


def delta_gamma():
    """(b, G): pérdida ≈ −(b·x + ½ xᵀGx) con x en rendimientos log y cambios de tasa y de volatilidad."""
    d, g, vg = griegas()
    t = np.arange(1, PLAZO + 1)
    f = np.where(t == PLAZO, CUPON + 1, CUPON) * NOMINAL
    dp = -(t * f / (1 + Y0) ** (t + 1)).sum()
    cp = (t * (t + 1) * f / (1 + Y0) ** (t + 2)).sum()
    neta = UNIDADES - CALLS * d
    b = np.array([neta * S0, DIVISA, dp, -CALLS * vg])
    G = np.diag([neta * S0 - CALLS * g * S0 ** 2, DIVISA, cp, 0.0])
    return b, G


# ---------------- crédito ----------------
GRADOS = ["1", "2", "3", "4", "5", "impago"]
MIG = np.array([[.9000, .0850, .0120, .0020, .0005, .0005],
                [.0200, .9000, .0650, .0110, .0010, .0030],
                [.0020, .0400, .8800, .0600, .0080, .0100],
                [.0000, .0040, .0600, .8200, .0760, .0400],
                [.0000, .0010, .0060, .0800, .7630, .1500],
                [0, 0, 0, 0, 0, 1.0]])
LGD = 0.45
GRANULAR = dict(pd=0.02, lgd=0.45, rho=0.15, ead=500.0)   # cartera homogénea de referencia
MERTON = dict(V=150.0, D=100.0, vol=0.25, r=0.04, T=1.0)  # la empresa listada del cap. 11
CDS, LGD_CDS = 0.015, 0.60


def vasicek_cuantil(p, pd_, rho):
    """Cuantil p de la fracción de incumplimientos de una cartera infinitamente granular."""
    return N.cdf((N.ppf(pd_) + np.sqrt(rho) * N.ppf(p)) / np.sqrt(1 - rho))


def irb_empresas(pd_, lgd=LGD, m=2.5):
    """(rho, b, K): correlación, ajuste por vencimiento y requerimiento por unidad de EAD (Basilea, empresas)."""
    pd_ = np.maximum(pd_, 0.0005)
    w = (1 - np.exp(-50 * pd_)) / (1 - np.exp(-50))
    rho = 0.12 * w + 0.24 * (1 - w)
    b = (0.11852 - 0.05478 * np.log(pd_)) ** 2
    k = lgd * (vasicek_cuantil(0.999, pd_, rho) - pd_) * (1 + (m - 2.5) * b) / (1 - 1.5 * b)
    return rho, b, k


# ---------------- contraparte ----------------
SWAP = dict(nocional=10.0, plazo=5, kappa=0.30, theta=0.04, sigma=0.012, r0=0.04, lam=0.02, lgd=0.60)

# ---------------- balance (M) por banda de reprecio ----------------
BANDAS = ["≤1 mes", "1-3 meses", "3-12 meses", "1-2 años", "2-3 años", "3-5 años", "5-10 años", ">10 años"]
MEDIO = np.array([0.04, 0.17, 0.625, 1.5, 2.5, 4.0, 7.5, 15.0])   # punto medio de cada banda, en años
BALANCE = {
    "caja y reservas": [150, 0, 0, 0, 0, 0, 0, 0],
    "títulos": [0, 10, 40, 50, 50, 50, 50, 0],
    "créditos a empresas": [200, 200, 60, 20, 10, 10, 0, 0],
    "consumo": [20, 40, 120, 110, 70, 40, 0, 0],
    "hipotecas": [5, 10, 45, 60, 60, 110, 190, 120],
    "depósitos a la vista": [-120, -20, -60, -150, -150, -300, 0, 0],   # 120 volátiles + 680 de núcleo repartido
    "depósitos a plazo": [-60, -120, -350, -110, -40, -20, 0, 0],
    "mayorista": [-60, -60, -50, -10, -10, -10, 0, 0],
    "bonos emitidos": [0, 0, 0, 0, 0, -100, 0, 0]}
OTROS_ACTIVOS, PATRIMONIO = 100.0, 200.0        # no sensibles a la tasa
CET1, RWA = 180.0, 1350.0
LIQUIDEZ = dict(hqla=260.0, vista_estable=500.0, vista_menos_estable=300.0, plazo_30d=60.0, mayorista_30d=60.0,
                lineas=300.0, entradas_30d=120.0)


# vencimientos (no reprecio) para las brechas de liquidez, M por banda
BANDAS_LIQ = ["1 día", "2-7 días", "8-30 días", "1-3 meses", "3-6 meses", "6-12 meses", ">1 año"]
VENCIMIENTOS = {
    "caja y reservas": [150, 0, 0, 0, 0, 0, 0],
    "títulos (venta o vencimiento)": [0, 60, 60, 0, 0, 0, 130],
    "créditos": [5, 15, 100, 130, 150, 200, 900],
    "depósitos a plazo": [-2, -13, -45, -120, -170, -180, -170],
    "mayorista": [-10, -15, -35, -60, -30, -20, -30],
    "bonos emitidos": [0, 0, 0, 0, 0, 0, -100]}
VISTA_CONTRACTUAL = [-800, 0, 0, 0, 0, 0, 0]
VISTA_NORMAL = [-10, -20, -40, -40, -30, -30, -630]      # supuesto de comportamiento en calma
VISTA_ESTRES = [-80, -140, -120, -90, -60, -50, -260]    # y en una corrida


def curva(t):
    """Tasa cero continua de la curva base del curso (Nelson-Siegel)."""
    t = np.asarray(t, float); u = t / 2.0
    c = (1 - np.exp(-u)) / u
    return 0.05 - 0.015 * c - 0.005 * (c - np.exp(-u))


# ---------------- agregación (M, un año) ----------------
RIESGOS = ["mercado", "crédito", "operacional"]
CAPITAL = np.array([30.0, 90.0, 26.0])          # capital económico aislado al 99,9 %
CORR_RIESGOS = np.array([[1, .5, .2], [.5, 1, .2], [.2, .2, 1]])
NEGOCIOS = ["tesorería", "empresas", "personas"]
SD_NEG = np.array([8.0, 15.0, 12.0])            # desviación de la pérdida anual de cada negocio
CORR_NEG = np.array([[1, .3, .2], [.3, 1, .6], [.2, .6, 1]])
RESULTADO = np.array([3.0, 4.5, 6.0])           # resultado anual ajustado por pérdida esperada
COSTO_CAPITAL = 0.12

# ---------------- precios ----------------
CREDITO = dict(monto=10_000, a=4.2, b=0.30, pd=0.03, lgd=0.50, fondeo=6.0)      # tasa en puntos porcentuales
POLIZA = dict(costo=360.0, a_renueva=6.5, b_renueva=0.010, a_nuevo=8.0, b_nuevo=0.020)  # prima en dólares


def _leer(nombre):
    local = AQUI / f"{nombre}.csv"
    return pd.read_csv(local if local.exists() else URL + f"{nombre}.csv")


def mercado():
    """2 000 días simulados de los cuatro factores: dia, acciones, divisa, tasa, vol (cambios diarios)."""
    return _leer("mercado")


def backtest():
    """Los últimos 500 días: dia, perdida de la mesa (M) y, del modelo histórico y del filtrado, VaR 99 % y ES 97,5 %."""
    return _leer("backtest")


def cambios_curva():
    """1 000 días de cambios (puntos básicos) de la curva cero en 20 vértices; las columnas son los años."""
    return _leer("cambios_curva")


def indices():
    """Rendimientos semanales reales (fracción) del mercado de EE. UU. y de Europa, 2000-2024. Fuente: biblioteca de datos
    de Kenneth R. French (Mkt-RF + RF, en dólares), agregados por semana."""
    return _leer("indices")


def creditos():
    """100 créditos a empresas: id, grado, pd, lgd, ead (M) y sector. Los diez primeros son «los diez créditos» del cap. 9."""
    return _leer("creditos")


def historias():
    """Historias de calificación de 1 500 empresas en 10 años: empresa, t (años, inicio del estado) y grado (6 = impago)."""
    return _leer("historias")


def solicitudes():
    """12 000 créditos de consumo en 24 meses: mes, edad, ingreso (dólares al mes), antiguedad, uso (%), moras y malo."""
    return _leer("solicitudes")


def operacional():
    """Pérdidas operacionales de 10 000 dólares o más, 2017-2026, en dólares: anio, celda (1-8) y monto."""
    return _leer("operacional")


def macro():
    """60 trimestres: trimestre, pib (% anual), desempleo (%), tasa (%) e impago (tasa anualizada, fracción)."""
    return _leer("macro")


def realizada():
    """1 500 días simulados: dia, r (rendimiento) y rv (varianza realizada diaria)."""
    return _leer("realizada")


def opciones():
    """Cadena simulada sobre el índice (100): dias (23 y 37), k, tipo (C o P), compra, venta y iv verdadera."""
    return _leer("opciones")


def ofertas():
    """8 000 ofertas de crédito de consumo: pd, tasa (%), experimento (1 = tasa al azar) y acepta."""
    return _leer("ofertas")
