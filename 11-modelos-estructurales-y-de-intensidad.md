---
titulo: "Modelos de incumplimiento: estructurales y de intensidad"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 11 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Modelos de incumplimiento: estructurales y de intensidad

*Una empresa cotiza en bolsa, debe 100 millones y sus activos valen 150. Un modelo mira su balance y responde con una probabilidad de que no pueda pagar; otro no mira el balance y la lee en el precio de un seguro contra su impago. El capítulo construye los dos, demuestra sus fórmulas, deduce los activos a partir del precio de la acción y compara lo que cada uno dice del corto plazo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los dos capítulos anteriores midieron el riesgo de un crédito con datos de muchos deudores: la [matriz de migración](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html) y la [tarjeta de puntos](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html). Para una empresa grande que cotiza en bolsa hay otra fuente, y muy rica: el mercado pone precio cada día a sus acciones y a su deuda. ¿Cómo se convierte ese precio en una **probabilidad de incumplimiento** (PD, *probability of default*)?

**Observación 11.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio, con 2 000 millones de dólares de activos; su director de riesgos, **Fausto Arismendi**, hace las preguntas. Aquí mira una empresa que cotiza en bolsa, sin nombre: sus activos valen 150 millones de dólares (M), debe 100 M que vencen en un año, la volatilidad de sus activos es 25 % anual y la tasa libre de riesgo, 4 %. En el mercado, protegerse contra su impago cuesta 150 puntos básicos al año.

> **Imagínalo así.** Dos formas de anticipar que una lámpara se apagará. Una abre la lámpara y mide cuánto filamento queda: cuando se agota, se apaga, y se sabe por qué. La otra no la abre; mira miles de lámparas y dice que cada hora hay una pequeña probabilidad de que falle. La primera explica; la segunda describe.

Esas son las dos familias del capítulo. Un modelo **estructural** (*structural model*) explica el incumplimiento con el balance de la empresa. Un modelo de **intensidad** (*intensity model*, o de forma reducida, *reduced-form*) lo trata como un suceso que llega a cierta velocidad.

*Diagrama: **Dos familias.** A la izquierda, el balance produce el incumplimiento; a la derecha, se calibra la velocidad a la que llega. KMV (por Kealhofer, McQuown y Vasicek) es la firma que llevó a la práctica el modelo de Merton, y un CDS (*credit default swap*, permuta de incumplimiento crediticio) es un seguro contra el impago cuyo precio se cotiza.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-1))

## El modelo de Merton: el patrimonio como opción de compra sobre los activos (Black-Scholes está en Finanzas cuantitativas)

En 1974, Robert Merton propuso el modelo estructural más simple. La empresa tiene **activos** de valor $V_t$ y una sola deuda: un bono sin cupones que paga $B$ en la fecha $T$. Lo que no es deuda es **patrimonio** (*equity*), de los accionistas. En $T$, si los activos alcanzan, se paga la deuda y los accionistas se quedan con el resto; si no alcanzan, los accionistas, con responsabilidad limitada, se van sin nada y los acreedores se quedan con los activos. El incumplimiento es el suceso $V_T<B$, y su indicador es $D=\mathbf 1\{V_T<B\}$.

**Proposición 11.2** (los pagos al vencimiento). En $T$ los accionistas reciben $E_T=\max(V_T-B,\,0)$ y los acreedores $\min(V_T,B)=B-\max(B-V_T,\,0)$.

**Demostración · [Proposición 11.2](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-pagos).** Si $V_T\ge B$ se paga $B$ y sobran $V_T-B\ge0$. Si $V_T<B$, los acreedores reciben $V_T$ y los accionistas 0. Las dos ramas son las fórmulas; además, $\min(V_T,B)+\max(V_T-B,0)=V_T$, y $\min(V_T,B)=B-\max(B-V_T,0)$. $\blacksquare$

∎

*Diagrama: **Quién cobra qué.** La deuda se aplana en 100; el patrimonio nace ahí.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-2))

El primer pago es el de una **opción de compra** (*call option*) sobre los activos con precio de ejercicio $B$. El segundo es un bono seguro de nominal $B$ menos una **opción de venta** (*put option*): quien presta a una empresa presta sin riesgo y, a la vez, regala a los accionistas el derecho a entregarle los activos en lugar de la deuda.

Para poner precio hace falta un modelo de $V$. Merton supone un **movimiento browniano geométrico** (*geometric Brownian motion*, ver [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/11-movimiento-browniano.html)): $dV_t=\mu V_t\,dt+\sigma V_t\,dW_t$, de donde

$$
\ln V_T=\ln V_0+\Bigl(\mu-\tfrac12\sigma^2\Bigr)T+\sigma\sqrt T\,Z,\qquad Z\sim N(0,1).\tag{11.1}
$$

Para valorar se usa la **medida neutral al riesgo** (*risk-neutral measure*), bajo la cual la deriva $\mu$ se reemplaza por la tasa libre de riesgo $r$. La fórmula de Black-Scholes, que se deduce en [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html), da entonces el valor de hoy del patrimonio y de la deuda:

$$
E_0=V_0\,\Phi(d_1)-B e^{-rT}\Phi(d_2),\qquad F_0=V_0-E_0,\tag{11.2}
$$

$$
d_1=\frac{\ln(V_0/B)+(r+\sigma^2/2)T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T.\tag{11.3}
$$

Aquí $F_0$ es el valor de mercado de la deuda. En el caso, $d_1=1{,}9069$, $d_2=1{,}6569$, $E_0=54{,}37$ y $F_0=95{,}63$ (M). La deuda sin riesgo valdría $100e^{-0{,}04}=96{,}08$: la diferencia, 0,45, es el precio de la opción de venta que los acreedores regalan.

## La PD de Merton, la distancia al incumplimiento y el diferencial de crédito

**Teorema 11.3** (PD de Merton). Con [(11.1)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-gbm), la probabilidad de que $V_T<B$ es

$$
\text{PD}=\Phi(-\text{DD}),\qquad \text{DD}=\frac{\ln(V_0/B)+(\mu-\sigma^2/2)\,T}{\sigma\sqrt T}.\tag{11.4}
$$

**Demostración · [Teorema 11.3](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-pd).** El logaritmo es creciente, así que $\{V_T<B\}=\{\ln V_T<\ln B\}$. Por [(11.1)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-gbm) eso es

$$
\sigma\sqrt T\,Z<\ln(B/V_0)-(\mu-\sigma^2/2)T,
$$

o sea, $Z<-\text{DD}$. Como $Z$ es normal estándar, la probabilidad es $\Phi(-\text{DD})$. $\blacksquare$

∎

DD es la **distancia al incumplimiento** (*distance to default*): cuántas desviaciones separan el logaritmo esperado de los activos del logaritmo de la deuda. Con $\mu=r$, DD es exactamente $d_2$ y la PD es neutral al riesgo: en el caso, $\text{DD}=1{,}6569$ y $\text{PD}=4{,}88\,\%$. Para la probabilidad **real** hace falta la deriva real $\mu$; si es mayor que $r$, la PD real es menor. La deriva es muy difícil de estimar, y por eso las dos se confunden con facilidad: decir siempre cuál es.

*Diagrama: **La distancia al incumplimiento.** El área sombreada es la PD; la flecha, la distancia en desviaciones.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-3))

El **diferencial de crédito** (*credit spread*) $s$ es cuánto más rinde la deuda de la empresa que la deuda sin riesgo: se define por $F_0=Be^{-(r+s)T}$.

**Proposición 11.4** (el diferencial de Merton). Sea $\ell=1-E[V_T/B\mid V_T<B]$ la pérdida media, como fracción de $B$, cuando hay incumplimiento (bajo la medida neutral). Entonces

$$
s=-\frac1T\ln\bigl(1-\text{PD}\cdot\ell\bigr),\qquad \ell=1-\frac{V_0e^{rT}\,\Phi(-d_1)}{B\,\Phi(-d_2)}.\tag{11.5}
$$

**Demostración · [Proposición 11.4](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-dif).** La deuda vale $F_0=e^{-rT}E[\min(V_T,B)]=Be^{-rT}\bigl(1-E[(1-V_T/B)\,D]\bigr)$, y el paréntesis es $1-\text{PD}\cdot\ell$. Tomando logaritmos en $F_0=Be^{-(r+s)T}$ sale la primera fórmula. Para $\ell$ falta $E[V_T D]$. Escribiendo $V_T=V_0e^{(r-\sigma^2/2)T+\sigma\sqrt T Z}$ y $D=\mathbf 1\{Z<-d_2\}$, con $\phi$ la densidad normal,

$$
E[V_TD]=V_0e^{rT}\int_{-\infty}^{-d_2}e^{-\sigma^2T/2+\sigma\sqrt T z}\phi(z)\,dz=V_0e^{rT}\int_{-\infty}^{-d_2}\phi(z-\sigma\sqrt T)\,dz,
$$

porque al completar el cuadrado el integrando es $\phi(z-\sigma\sqrt T)$. El resultado es $V_0e^{rT}\Phi(-d_2-\sigma\sqrt T)=V_0e^{rT}\Phi(-d_1)$. Como $E[V_T\mid D=1]=E[V_TD]/\text{PD}$ y $\text{PD}=\Phi(-d_2)$, sale $\ell$. $\blacksquare$

∎

> **Laboratorio interactivo: Merton en vivo: mueve el valor de los activos, su volatilidad y la deuda y mira la distancia al incumplimiento y la PD**
>
> Arranca en la empresa del caso. **Apuesta antes**: con la volatilidad en 40 % en lugar de 25 %, ¿el patrimonio sube, baja o no cambia? Después mueve la deriva $\mu$ y mira qué cifra cambia y cuál no.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-1

En el caso, $s=46{,}5$ puntos básicos (pb; 1 pb es 0,01 %). La PD neutral es 4,88 %, pero la pérdida media dado el incumplimiento es apenas 9,5 % del nominal: cuando la empresa falla en este modelo, sus activos valen en promedio 90,5 de los 100 que debe.

> **En la práctica.** Las agencias y los proveedores de datos calculan distancias al incumplimiento sobre miles de empresas cotizadas cada día, y los bancos las usan como **señal de alerta temprana** (*early warning*): no reemplazan la calificación interna, pero suelen moverse antes, porque el precio de la acción se mueve antes que el balance.

## KMV: el valor y la volatilidad de los activos desde el precio de la acción, y la frecuencia esperada de incumplimiento

El modelo pide $V_0$ y $\sigma$, que no se observan: ninguna bolsa cotiza «los activos». Sí se observan el valor de mercado del patrimonio (precio por número de acciones), $E_0$, y su volatilidad, $\sigma_E$. La firma **KMV** (de Kealhofer, McQuown y Vasicek), comprada por Moody's en 2002, hizo de invertir el modelo un producto.

**Proposición 11.5** (volatilidad del patrimonio). En el modelo de Merton, $\sigma_E\,E_0=\Phi(d_1)\,\sigma\,V_0$.

**Demostración · [Proposición 11.5](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-se).** El patrimonio es una función suave $E=C(V_t,t)$ del valor de los activos. Por la fórmula de Itô, $dE=(\dots)\,dt+\dfrac{\partial C}{\partial V}\,\sigma V_t\,dW_t$, y la delta de la opción de compra es $\partial C/\partial V=\Phi(d_1)$. Por otra parte, si el patrimonio tiene volatilidad $\sigma_E$, su término aleatorio es $\sigma_E E\,dW_t$. Igualando los coeficientes de $dW_t$ en $t=0$ sale la relación. $\blacksquare$

∎

Junto con [(11.2)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-call) son **dos ecuaciones con dos incógnitas**, $V_0$ y $\sigma$, y se resuelven con un método numérico. La volatilidad del patrimonio es mayor que la de los activos por el **apalancamiento** (*leverage*): los accionistas absorben primero las oscilaciones de un activo más grande que ellos. En el caso, $\sigma_E=\Phi(1{,}9069)\cdot0{,}25\cdot150/54{,}37=67{,}0\,\%$.

*Diagrama: **El procedimiento de KMV**, desde el precio de la acción hasta la frecuencia de impago.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-4))

El último paso se aparta de la fórmula. En la práctica de KMV, la deuda relevante no es el total sino un **punto de impago** (*default point*), que queda entre la deuda de corto plazo y la deuda total; la regla que suele atribuirse a Moody's KMV es la deuda de corto plazo más la mitad de la de largo plazo. Y la DD no se convierte en PD con $\Phi$, sino con una tabla empírica: de las empresas que alguna vez estuvieron a esa distancia, ¿qué fracción incumplió en el año siguiente? Esa es la **frecuencia esperada de incumplimiento** (EDF, *expected default frequency*). La normal subestima las colas, y la base histórica las trae; como es propiedad del proveedor, aquí no se reproduce.

Bharath y Shumway compararon la DD con una versión ingenua, sin resolver el sistema, y hallaron que lo útil es la forma de la fórmula más que su solución exacta: una señal ingenua bien construida predice incluso algo mejor.

> **Laboratorio interactivo: Del precio de la acción a los activos: resuelve el sistema de dos ecuaciones de KMV y mira cómo cambia la PD con la volatilidad de la acción**
>
> Arranca en el patrimonio 54,37 y $\sigma_E=67{,}0\,\%$ de la empresa del caso, y el laboratorio devuelve sus activos. **Apuesta antes**: si la acción se vuelve más nerviosa ($\sigma_E=90\,\%$) sin cambiar de precio, ¿qué pasa con el valor de los activos que se deduce?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-2

### Práctica (en la terminal): Calcula la distancia al incumplimiento de American Airlines durante 2020 con su capitalización y su deuda públicas

Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html). El precio sale sin registro del servicio de gráficos de Yahoo. La deuda y las acciones están escritas en el programa, tomadas de los informes que la empresa entrega al regulador estadounidense (formularios 10-K y 10-Q, públicos en EDGAR (*Electronic Data Gathering, Analysis, and Retrieval*, el archivo electrónico de la comisión de valores de ese país, la **SEC** o *Securities and Exchange Commission*)).

1. Activa el entorno y descarga el módulo de datos, que solo se usa si Yahoo falla.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
```

2. Guarda este programa como `kmv_aal.py`.

```
"""Cap. 11: distancia al incumplimiento de American Airlines a fin de cada mes de 2019-12 a 2020-12. Uso: python kmv_aal.py"""
import json
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import optimize, stats

N = stats.norm
# Balance al 31-12-2019 (informe anual 10-K de 2019), millones de dólares: deuda y arrendamientos financieros
CORRIENTE, LARGO = 2_861, 21_454
# Acciones en circulación (millones) según las portadas de los informes 10-Q y 10-K, desde la fecha de cada portada
ACCIONES = {"2019-10-18": 438.1, "2020-02-14": 426.1, "2020-04-24": 422.9,
            "2020-07-17": 508.6, "2020-10-16": 508.6}
R, T = 0.01, 1.0      # tasa libre de riesgo supuesta y horizonte de un año
VENTANA = 63          # días hábiles para la volatilidad de la acción (unos tres meses)
URL = ("https://query1.finance.yahoo.com/v8/finance/chart/AAL"
       "?period1=1546300800&period2=1609459200&interval=1d")

def precios():
    """Cierres diarios 2019-2020. Si Yahoo no responde, usa una serie de sustitución y lo dice."""
    local = Path("aal.csv")
    if local.exists():
        return pd.read_csv(local, index_col=0, parse_dates=True)["cierre"]
    try:
        pedido = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        res = json.load(urllib.request.urlopen(pedido, timeout=30))["chart"]["result"][0]
        fechas = pd.to_datetime(res["timestamp"], unit="s").normalize()
        p = pd.Series(res["indicators"]["quote"][0]["close"], index=fechas, name="cierre").dropna()
        p.to_csv(local)
        return p
    except Exception as error:
        import rf
        print(f"Yahoo no respondió ({error}). SUSTITUTO: índice de EE. UU. del curso, no es American Airlines.")
        d = rf.indices()
        fechas = pd.to_datetime(d.iloc[:, 0])
        sem = pd.Series(d["eeuu"].values, index=fechas)["2019":"2020"]
        return (28.68 * (1 + sem).cumprod()).rename("cierre")

def resolver(E, sE, B):
    """Halla el valor V y la volatilidad s de los activos con las dos ecuaciones de Merton."""
    def ecuaciones(x):
        V, s = x
        d1 = (np.log(V / B) + (R + s * s / 2) * T) / (s * np.sqrt(T))
        d2 = d1 - s * np.sqrt(T)
        return [V * N.cdf(d1) - B * np.exp(-R * T) * N.cdf(d2) - E,
                N.cdf(d1) * V * s - sE * E]
    V, s = optimize.fsolve(ecuaciones, [E + B * np.exp(-R * T), sE * E / (E + B)], xtol=1e-12)
    if max(abs(np.array(ecuaciones([V, s])))) > 1e-6 * E:
        raise RuntimeError("fsolve no convergió")
    d2 = (np.log(V / B) + (R - s * s / 2) * T) / (s * np.sqrt(T))
    return V, s, d2

p = precios()
rend = np.log(p).diff()
paso = 252 if len(p) > 200 else 52            # datos diarios o semanales
ventana = VENTANA if paso == 252 else 13
sE_serie = rend.rolling(ventana).std() * np.sqrt(paso)

puntos = {"toda la deuda": CORRIENTE + LARGO, "punto KMV": CORRIENTE + LARGO / 2}
filas = []
meses = [p[: str(m)].index[-1] for m in pd.period_range("2019-12", "2020-12", freq="M")]
for dia in meses:
    n = [v for f, v in ACCIONES.items() if pd.Timestamp(f) <= dia][-1]
    E, sE = p[dia] * n, sE_serie[dia]
    fila = {"fecha": dia.date(), "precio": p[dia], "patrimonio": E, "sigma_E": sE}
    for nombre, B in puntos.items():
        V, s, dd = resolver(E, sE, B)
        fila[f"V ({nombre})"], fila[f"sigma_V ({nombre})"] = V, s
        fila[f"DD ({nombre})"], fila[f"PD ({nombre})"] = dd, N.cdf(-dd)
    filas.append(fila)
t = pd.DataFrame(filas).set_index("fecha")
print(t[["precio", "patrimonio", "sigma_E", "DD (toda la deuda)", "PD (toda la deuda)",
         "DD (punto KMV)", "PD (punto KMV)"]].round(3).to_string())
print(t[["V (punto KMV)", "sigma_V (punto KMV)"]].round(3).iloc[[0, 3, -1]].to_string())

fig, ejes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
ejes[0].plot(p["2019-12":"2020-12"])
ejes[0].set_ylabel("cierre (dólares)")
for nombre in puntos:
    ejes[1].plot(pd.to_datetime(t.index), t[f"PD ({nombre})"] * 100, marker="o", label=nombre)
ejes[1].set_ylabel("PD a un año (%)")
ejes[1].legend()
plt.tight_layout()
plt.savefig("kmv_aal.png", dpi=120)
plt.show()
```

3. Córrelo.

```
# Windows
python kmv_aal.py

# macOS y Linux
python3 kmv_aal.py
```

**Qué observar:** la acción cierra 2019 en 28,68 dólares y con el punto KMV la DD es 4,38 (PD casi nula). En marzo, con el precio en 12,19 y la volatilidad de la acción en 125 %, la DD cae a 0,26 (PD 40 %); el peor mes es mayo (DD −0,08, PD 53 %; con toda la deuda, 57 %). En diciembre vuelve a 1,87 (PD 3 %) aunque el precio sigue cerca de la mitad: la volatilidad bajó. La empresa no dejó de pagar en 2020 y recibió ayudas públicas por la pandemia: la PD de Merton es neutral al riesgo, usa la deuda de fines de 2019 y no sabe nada de rescates. Prueba `VENTANA = 126`: en marzo la PD baja de 40 % a 18 %, porque la ventana larga tarda en ver la crisis, y en septiembre todavía marca 24 %.

## Modelos de primer paso: Black y Cox y la barrera

Merton solo mira el día $T$. Pero muchos contratos de deuda tienen **cláusulas** (*covenants*) que permiten a los acreedores intervenir antes, si la situación se deteriora. En 1976 Black y Cox propusieron un modelo de **primer paso** (*first-passage model*): la empresa incumple la primera vez que $V_t$ toca una barrera $H$, y también si al vencer no alcanza para pagar $B$. Sea $\tau=\inf\{t:V_t\le H\}$ ese primer instante.

*Diagrama: **Lo que Merton no ve.** Un camino toca la barrera y se recupera; para Merton no pasó nada.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-5))

> **Laboratorio interactivo: Primer paso: simula con semilla trayectorias del valor de los activos con una barrera y compara la PD con la de Merton**
>
> Arranca con la barrera en la deuda. **Apuesta antes** de ver las que tocan: ¿por cuánto se multiplica la PD? Después baja la barrera, cambia las revisiones al año y activa el puente browniano.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-3

La fórmula exacta sale del **principio de reflexión** (*reflection principle*), que para un browniano sin deriva es casi un dibujo.

**Lema 11.6** (reflexión). Sea $W$ un browniano estándar, $\sigma>0$, $a\le0$ y $y\ge a$. Entonces

$$
P\Bigl(\min_{t\le T}\sigma W_t\le a,\ \sigma W_T\ge y\Bigr)=P\bigl(\sigma W_T\le 2a-y\bigr).\tag{11.6}
$$

**Demostración · [Lema 11.6](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-reflexion).** Sea $\tau_a$ el primer instante con $\sigma W=a$, un tiempo de parada. En el suceso $\{\tau_a\le T\}$, el incremento $\sigma(W_T-W_{\tau_a})$ es, por la propiedad fuerte de Markov, independiente del pasado hasta $\tau_a$ y simétrico. Reemplazarlo por su opuesto no cambia las probabilidades: el valor final pasa de $\sigma W_T$ a $2a-\sigma W_T$. Así, $P(\tau_a\le T,\ \sigma W_T\ge y)=P(\tau_a\le T,\ \sigma W_T\le 2a-y)$. Como $2a-y\le a$, terminar en $\sigma W_T\le 2a-y$ obliga, por continuidad, a haber pasado por $a$, y la condición $\tau_a\le T$ sobra. $\blacksquare$

∎

*Diagrama: **Reflejar la cola del camino** después del primer contacto da otro camino igual de probable.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-6))

**Teorema 11.7** (PD de primer paso). Sea $X_t=\ln(V_t/V_0)=mt+\sigma W_t$ con $m=\mu-\sigma^2/2$, $H<V_0$, $H\le B$, $a=\ln(H/V_0)$ y $b=\ln(B/V_0)$. La probabilidad de tocar $H$ antes de $T$ o terminar bajo $B$ es

$$
\text{PD}=\Phi\!\Bigl(\frac{b-mT}{\sigma\sqrt T}\Bigr)+\Bigl(\frac{H}{V_0}\Bigr)^{2m/\sigma^2}\Phi\!\Bigl(\frac{2a-b+mT}{\sigma\sqrt T}\Bigr).\tag{11.7}
$$

**Demostración · [Teorema 11.7](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-primer-paso).** Se parte en dos sucesos disjuntos: $\{X_T<b\}$, cuya probabilidad es el primer término, y $A=\{\min X\le a,\ X_T\ge b\}$. Por el teorema de Girsanov (se cita), la ley de $X$ es la de $\sigma W$ bajo una medida $Q$, ponderada por la densidad $\exp(mX_T/\sigma^2-m^2T/(2\sigma^2))$, que solo depende del valor final. Bajo $Q$, [Lema 11.6](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-reflexion) dice que $Q(\min X\le a,\ X_T\ge y)=Q(X_T\ge y-2a)$, de modo que la densidad de $X_T$ en el suceso es la de $N(0,\sigma^2T)$ evaluada en $y-2a$, que se escribe $\varphi(y-2a)$. Entonces

$$
P(A)=\int_b^\infty \exp\!\Bigl(\frac{my}{\sigma^2}-\frac{m^2T}{2\sigma^2}\Bigr)\varphi(y-2a)\,dy.
$$

El exponente total se reagrupa como $-(y-2a-mT)^2/(2\sigma^2T)+2am/\sigma^2$. La integral es $e^{2am/\sigma^2}$ por la probabilidad de que una $N(2a+mT,\sigma^2T)$ supere $b$, y $e^{2am/\sigma^2}=(H/V_0)^{2m/\sigma^2}$. $\blacksquare$

∎

Con $H=B=100$, $\mu=r$ y los datos del caso, los dos términos son $4{,}88\,\%$ (Merton) y $5{,}02\,\%$: la PD de primer paso es **9,90 %**, 2,03 veces la de Merton. Si la barrera baja a 90 queda en 5,53 %, y a 60 es casi la de Merton. La posición de la barrera, que no se ve en el balance, decide la cifra: es un parámetro que se calibra.

La simulación enseña otra trampa: un camino revisado solo en fechas discretas puede cruzar la barrera entre dos revisiones sin que se note. Con 250 revisiones la PD simulada es 9,07 %; con el **puente browniano** (*Brownian bridge*), que suma la probabilidad de haber cruzado entre dos puntos, 9,80 % (semilla 2026). Los detalles están en [Simulación, cap. 6](https://aaramirez.github.io/mate-simulacion/06-simular-procesos.html).

## Modelos de intensidad: la tasa de riesgo, la función de supervivencia y la PD con intensidad constante y por tramos (el proceso de Poisson está en Procesos estocásticos)

Ahora se abandona el balance. Sea $\tau$ el instante del incumplimiento, una variable positiva con densidad $f$, y $S(t)=P(\tau>t)$ su **función de supervivencia** (*survival function*).

**Definición 11.8** (tasa de riesgo). La **tasa de riesgo** o **intensidad** (*hazard rate*, *default intensity*) es

$$
\lambda(t)=\lim_{h\to0}\frac{P(t<\tau\le t+h\mid\tau>t)}{h}=\frac{f(t)}{S(t)}.\tag{11.8}
$$

$\lambda(t)\,h$ es la probabilidad de incumplir en los próximos $h$ años **si hoy sigue viva**. Es una velocidad, no una probabilidad: puede pasar de 1.

> **Laboratorio interactivo: Supervivencia: mueve la intensidad por tramos y mira la función de supervivencia y la PD acumulada**
>
> Arranca con $\lambda=2\,\%$ en los tres tramos. **Apuesta antes**: con 20 % al año durante cinco años, ¿la PD a 5 años está cerca de 100 %, de 63 % o de 50 %? Después arma una curva que suba y otra que baje.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-4

**Teorema 11.9** (de la intensidad a la supervivencia). Si $S(t)>0$,

$$
S(t)=\exp\!\Bigl(-\int_0^t\lambda(u)\,du\Bigr),\qquad \text{PD}(t)=1-S(t).\tag{11.9}
$$

**Demostración · [Teorema 11.9](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-surv).** Como $S'=-f$, se tiene $(\ln S)'=S'/S=-f/S=-\lambda$. Integrando de 0 a $t$ con $S(0)=1$, $\ln S(t)=-\int_0^t\lambda$. $\blacksquare$

∎

*Diagrama: **De la tasa a la probabilidad**, y de vuelta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-7))

Con $\lambda$ **constante**, $\tau$ es exponencial: $S(t)=e^{-\lambda t}$ y la PD a $t$ años es $1-e^{-\lambda t}$. Es el primer salto de un [proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html), y no tiene memoria: la probabilidad de caer el próximo año es la misma a los diez años que al primero. Con $\lambda=2\,\%$, la de la contraparte del swap del [cap. 14](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html), la PD a un año es 1,98 % y a cinco, 9,52 %.

Con **intensidad por tramos** (*piecewise constant*), $\int\lambda$ es una suma de rectángulos. Con 1 % el primer año, 2 % los años 2 y 3 y 4 % los años 4 y 5: $S(1)=0{,}9900$, $S(3)=0{,}9512$ y $S(5)=0{,}8781$. La PD **marginal** del tramo, $S(3)-S(5)=7{,}31\,\%$, es la de incumplir entre los años 3 y 5 vista desde hoy; la **condicional**, $1-S(5)/S(3)=7{,}69\,\%$, la de quien llega vivo al año 3.

## El triángulo del crédito, diferencial ≈ intensidad × LGD, y la intensidad implícita en los CDS

Un **CDS** (*credit default swap*, permuta de incumplimiento crediticio) es un seguro contra el impago de una empresa, llamada de referencia. El comprador paga cada año el diferencial $s$ sobre un nominal; si la empresa incumple, cobra la **pérdida dado el incumplimiento** (LGD, *loss given default*) por el nominal y deja de pagar.

*Diagrama: **Las dos patas de un CDS**: la prima y la protección. El diferencial justo las iguala.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-8))

> **Laboratorio interactivo: Triángulo del crédito: mueve el diferencial de un CDS y la LGD y mira la intensidad y la PD implícitas**
>
> Arranca en los 150 pb y la LGD de 60 % de la empresa del caso. **Apuesta antes**: si la LGD supuesta baja a 30 % con el mismo diferencial, ¿qué hace la PD a 5 años?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-5

**Teorema 11.10** (triángulo del crédito). Sea $\tau$ exponencial de intensidad $\lambda$, LGD constante y tasa $r$, ambas independientes de $\tau$, y la prima pagada de forma continua hasta $\min(\tau,T)$. El diferencial justo, para cualquier plazo $T$, es

$$
s=\lambda\cdot\text{LGD}.\tag{11.10}
$$

**Demostración · [Teorema 11.10](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-triangulo).** La pata de la prima vale $s\int_0^Te^{-rt}P(\tau>t)\,dt=s\int_0^Te^{-(r+\lambda)t}dt$ por unidad de nominal. La pata de la protección paga LGD en $\tau$ si $\tau\le T$, con densidad $\lambda e^{-\lambda t}$: vale $\text{LGD}\int_0^Te^{-rt}\lambda e^{-\lambda t}dt=\lambda\,\text{LGD}\int_0^Te^{-(r+\lambda)t}dt$. Las integrales son iguales, así que igualar las patas da $s=\lambda\,\text{LGD}$. $\blacksquare$

∎

Con pagos discretos la relación es aproximada: por eso se escribe «≈». Los tres vértices, diferencial, intensidad y LGD, son el **triángulo del crédito** (*credit triangle*): con dos se obtiene el tercero. En la práctica, un CDS cotiza $s$; se **supone** una LGD (60 % es una convención frecuente para deuda sin garantía) y se despeja $\lambda$. Esa $\lambda$ es la **intensidad implícita** (*implied intensity*), neutral al riesgo.

En el caso, $\lambda=0{,}015/0{,}60=2{,}5\,\%$: la PD implícita es 2,47 % a un año y 11,75 % a cinco. ¿No decía Merton 4,88 % a un año? Las dos cifras salen de la misma empresa. El diferencial solo fija el producto PD × LGD: el CDS da 60 % de LGD y una PD menor, mientras que Merton, que calcula su propia pérdida (9,5 %), necesita una PD mayor para llegar apenas a 46,5 pb. El mercado cobra 150: el modelo de Merton, tal como está, explica menos de un tercio.

Con varios plazos se arma una **curva de intensidad por tramos**: se despeja $\lambda$ del primer plazo, luego la del segundo dejando fija la primera, y así sucesivamente (*bootstrapping* de la curva). El [modelo estándar](https://www.cdsmodel.com/) de la **ISDA** (*International Swaps and Derivatives Association*, la asociación del mercado de derivados) trabaja con intensidades constantes entre vencimientos.

## Intensidad estocástica y procesos de Cox, a nivel de idea

Con $\lambda$ determinista, el diferencial de una empresa solo se mueve porque el plazo se acorta. En los mercados sube y baja con las noticias. La salida es que la intensidad sea ella misma aleatoria.

**Definición 11.11** (proceso de Cox). En un **proceso de Cox** (*Cox process*, o Poisson doblemente estocástico) primero se sortea un camino de intensidad $\lambda_t$ y, dado ese camino, el incumplimiento es el primer salto de un Poisson no homogéneo con esa tasa. Entonces $P(\tau>t\mid\lambda)=\exp\bigl(-\int_0^t\lambda_u\,du\bigr)$.

**Proposición 11.12** (supervivencia de Cox)

$$
S(t)=E\Bigl[e^{-\int_0^t\lambda_u du}\Bigr]\ \ge\ e^{-\int_0^tE[\lambda_u]\,du}.\tag{11.11}
$$

**Demostración · [Proposición 11.12](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-cox-s).** La igualdad es la regla de la probabilidad total, promediando sobre los caminos la supervivencia condicional. La desigualdad es la de Jensen: $x\mapsto e^{-x}$ es convexa, así que $E[e^{-\int\lambda}]\ge e^{-E[\int\lambda]}$, y $E\int\lambda=\int E\lambda$. $\blacksquare$

∎

Un ejemplo de juguete: si la economía queda, con igual probabilidad, tranquila ($\lambda=1\,\%$) o en crisis ($\lambda=4\,\%$), la supervivencia a 5 años es $\tfrac12(e^{-0{,}05}+e^{-0{,}20})=0{,}8850$, algo más que la de su intensidad media de 2,5 %, $0{,}8825$. La incertidumbre sobre la intensidad no es lo mismo que la intensidad media.

*Diagrama: **Dos caminos de la intensidad** y la supervivencia que implica cada uno.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-9))

Para $\lambda_t$ se usan procesos que no se vuelven negativos, como el de raíz cuadrada de Cox, Ingersoll y Ross. Lo más útil del proceso de Cox es la dependencia entre deudores: si todas las intensidades dependen de un mismo factor, los incumplimientos se agrupan. El [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html) y el [cap. 13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html) toman la idea por otro camino.

## Estructurales frente a intensidad: por qué Merton subestima los diferenciales de corto plazo

Los dos enfoques se parecen poco en el plazo corto, y ahí se ve lo que cada uno supone.

> **Laboratorio interactivo: Corto plazo: compara la estructura temporal del diferencial en Merton y en un modelo de intensidad cerca del plazo cero**
>
> Arranca en la empresa del caso y una intensidad de 2,5 %. **Apuesta antes**: ¿cuánto vale el diferencial de Merton a un mes? Después baja los activos hasta 90, bajo la deuda.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-6

**Proposición 11.13** (el plazo corto en Merton). Si $V_0>B$, el diferencial de Merton cumple $s(T)\to0$ cuando $T\to0$.

**Demostración · [Proposición 11.13](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-corto).** Por [Proposición 11.4](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-dif), $s=-\ln(1-x)/T$, con $x=\text{PD}\cdot\ell\le\text{PD}=\Phi(-d_2)$. Sea $c=\ln(V_0/B)/(2\sigma)>0$; para $T$ pequeño, $d_2\ge c/\sqrt T$. La cota de la cola normal $\Phi(-z)\le\tfrac12e^{-z^2/2}$, para $z\ge0$, da $x\le\tfrac12e^{-c^2/(2T)}$. Como $-\ln(1-x)\le2x$ si $x\le\tfrac12$, queda $s(T)\le e^{-c^2/(2T)}/T$, que tiende a 0. $\blacksquare$

∎

La razón es la continuidad: el browniano no salta. Si hoy los activos valen 150 y la deuda es 100, caer un tercio en un día es, en este modelo, prácticamente imposible. El mercado, en cambio, cobra diferenciales positivos a plazos cortos aun a empresas sanas, porque las malas noticias llegan de golpe. En un modelo de intensidad, [(11.10)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-triangulo) da $\lambda\,\text{LGD}>0$ desde el primer instante: el incumplimiento es una **sorpresa**.

*Diagrama: **La estructura temporal.** Merton arranca en cero y nunca alcanza la recta plana de 150 pb: su máximo ronda los 108.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-10))

En cifras, para la empresa del caso: a 3 meses Merton da 0,7 pb; a un año, 46,5; a cinco, 107,5. La intensidad de 2,5 % con LGD 60 % da 150 siempre. Los modelos estructurales se han corregido por tres vías: añadir **saltos** al valor de los activos (como en el modelo de Zhou), hacer **incierta la barrera** o suponer que el mercado ve el balance con **ruido**. Duffie y Lando mostraron que, con información incompleta, un modelo estructural se comporta como uno de intensidad: el diferencial de corto plazo deja de ser cero.

|  | Estructural (Merton, Black y Cox) | Intensidad (Jarrow y Turnbull, Cox) |
|---|---|---|
| Explica el porqué del impago | sí, con el balance | no |
| Datos | acción y balance | precios de deuda o CDS |
| Ajusta los precios observados | mal, sobre todo en plazos cortos | por construcción |
| Uso natural | alerta temprana, comparar empresas | valorar derivados de crédito y el riesgo de contraparte |

El [cap. 14](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html) usa la intensidad para el ajuste por riesgo de contraparte, y el [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html) toma de Merton el umbral de cada deudor en una cartera.

> **En la práctica.** Las bibliotecas libres traen las dos piezas: QuantLib construye curvas de intensidad a partir de cotizaciones de CDS y el motor [Open Source Risk Engine](https://www.opensourcerisk.org/) las usa en la valoración. En Python, el sistema de KMV se resuelve con [`scipy.optimize.fsolve`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.fsolve.html), como en la práctica.

## Ejercicios

**Ejercicio 11.1** ★☆☆. Supón que los activos de la empresa del caso tienen una deriva real $\mu=10\,\%$ (dato hipotético). Calcula la DD y la PD reales a un año y compáralas con las neutrales.

**Pista.** Usa [(11.4)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-pd) con $\mu$ en lugar de $r$.

**Solución.** $\text{DD}=(\ln1{,}5+0{,}10-0{,}03125)/0{,}25=1{,}897$ y $\text{PD}=\Phi(-1{,}897)=2{,}89\,\%$, frente a 4,88 % neutral.

**Ejercicio 11.2** ★☆☆. La contraparte del swap tiene $\lambda=2\,\%$. ¿Cuál es la probabilidad de que incumpla en el segundo año, vista desde hoy, y si llega viva al año 1?

**Pista.** Compara $S(1)-S(2)$ con $1-S(2)/S(1)$.

**Solución.** $S(1)-S(2)=e^{-0{,}02}-e^{-0{,}04}=1{,}94\,\%$. Condicionada a llegar viva, $1-e^{-0{,}02}=1{,}98\,\%$, igual que el primer año: la exponencial no tiene memoria.

**Ejercicio 11.3** ★★☆. Verifica con $\text{PD}=4{,}877\,\%$ y $\ell=9{,}512\,\%$ el diferencial de Merton del caso, y calcula el valor medio de los activos cuando la empresa incumple.

**Pista.** Usa [(11.5)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-dif) con $T=1$.

**Solución.** $s=-\ln(1-0{,}04877\cdot0{,}09512)=-\ln(1-0{,}004639)=46{,}5$ pb. El valor medio condicional es $B(1-\ell)=90{,}49$.

**Ejercicio 11.4** ★★☆. Un CDS de 150 pb paga la prima una vez al año, al final, solo si no hubo incumplimiento, y la protección se liquida al final del año del incumplimiento. Demuestra que, con intensidad constante, $s=\text{LGD}(e^{\lambda}-1)$ para cualquier plazo y tasa, y despeja $\lambda$ con LGD 60 %.

**Pista.** Escribe las dos patas como sumas sobre los años $i$ y compara los términos.

**Solución.** La prima vale $s\sum_ie^{-ri}S(i)$ y la protección $\text{LGD}\sum_ie^{-ri}\bigl(S(i-1)-S(i)\bigr)$. Con $S(i)=e^{-\lambda i}$, $S(i-1)-S(i)=S(i)(e^\lambda-1)$, así que las sumas son proporcionales y $s=\text{LGD}(e^\lambda-1)$. Con 150 pb, $\lambda=\ln(1{,}025)=2{,}469\,\%$; con $\lambda=2{,}5\,\%$ el diferencial sería 151,9 pb.

**Ejercicio 11.5** ★★☆. Supón un CDS a 1 año de 100 pb y otro a 3 años de 180 pb, con LGD 60 %, prima continua y tasa cero (datos hipotéticos). Halla $\lambda$ por tramos y la PD a 3 años.

**Pista.** El primer tramo sale del triángulo. Para el segundo, iguala $0{,}018\int_0^3S$ con $0{,}6\,(1-S(3))$ y resuelve numéricamente.

**Solución.** $\lambda_1=0{,}01/0{,}6=1{,}667\,\%$. Con $S(t)=e^{-\lambda_1}e^{-\lambda_2(t-1)}$ para $t>1$, la ecuación da $\lambda_2=3{,}70\,\%$ y $\text{PD}(3)=1-e^{-\lambda_1-2\lambda_2}=8{,}66\,\%$. La segunda intensidad es mayor que $0{,}018/0{,}6=3\,\%$, porque debe compensar el primer año barato.

**Ejercicio 11.6** ★★☆. Demuestra que si $\lambda(t)\to\infty$ cuando $t\to T^-$ pero $\int_0^T\lambda<\infty$, todavía hay probabilidad de sobrevivir hasta $T$. Da un ejemplo.

**Pista.** Mira [(11.9)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-surv).

**Solución.** $S(T)=\exp(-\int_0^T\lambda)>0$ porque la integral es finita. Por ejemplo, $\lambda(t)=1/\sqrt{T-t}$ no está acotada y $\int_0^T\lambda=2\sqrt T$, de modo que $S(T)=e^{-2\sqrt T}>0$.

**Ejercicio 11.7** ★★★. Muestra que con $m=0$ (es decir, $\mu=\sigma^2/2$) y $H=B<V_0$, la PD de primer paso es exactamente el doble de la de Merton.

**Pista.** Sustituye $a=b$ en [(11.7)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-pp).

**Solución.** Con $m=0$ el factor $(H/V_0)^0=1$ y $2a-b=b$, así que los dos términos son $\Phi(b/(\sigma\sqrt T))$. La suma es $2\,\Phi(b/(\sigma\sqrt T))=2\,\text{PD}_{\text{Merton}}$. Es el principio de reflexión sin deriva.

**Ejercicio 11.8** ★★★. Demuestra que si $V_0<B$, el diferencial de Merton tiende a infinito cuando $T\to0$.

**Pista.** ¿A qué tienden PD y $E[V_T D]$?

**Solución.** Cuando $T\to0$, $d_1,d_2\to-\infty$, así que $\text{PD}=\Phi(-d_2)\to1$ y $E[V_TD]=V_0e^{rT}\Phi(-d_1)\to V_0$. Entonces $\text{PD}\cdot\ell\to1-V_0/B>0$ y $s=-\ln(1-\text{PD}\cdot\ell)/T\to-\ln(V_0/B)/0^+=+\infty$.

## Con la IA

### Prompt para la IA: Audita mi PD de Merton

```
Te doy el precio y el número de acciones de una empresa, la volatilidad de su acción, su deuda por plazos y una tasa. Pregúntame de a una lo que falte, resuelve el sistema de dos ecuaciones mostrando cada paso, di si la PD es neutral al riesgo o real y qué supuestos la hacen dudosa. No inventes datos que yo no te haya dado.
```

### Prompt para la IA: Explícame la misma empresa de dos formas

```
Con un diferencial de CDS que te daré, compara lo que dicen un modelo estructural y uno de intensidad sobre la probabilidad de impago, y dime qué información usa cada uno y cuál usarías para cada decisión.
```

## La idea clave

Un modelo estructural dice que la empresa incumple cuando el valor de sus activos no cubre su deuda, y así convierte el precio de la acción en una distancia al incumplimiento. Con primer paso, además, basta tocar una barrera antes del vencimiento. Un modelo de intensidad no explica: describe el incumplimiento como un salto que llega a velocidad $\lambda$, y con el triángulo $s\approx\lambda\cdot\text{LGD}$ se calibra a los precios. El primero da un porqué y falla en el plazo corto; el segundo se ajusta al mercado sin decir qué pasa dentro.

*Un incumplimiento se puede explicar (el valor cae bajo la deuda) o solo describir (llega con una intensidad); el segundo calibra mejor a los precios.*

## Pruébate

### Pruébate

- **¿Qué opción representa el patrimonio en Merton?**
  Respuesta: Una opción de compra sobre los activos con precio de ejercicio igual al nominal de la deuda.
- **¿Qué mide la distancia al incumplimiento?**
  Respuesta: Cuántas desviaciones separan el logaritmo esperado de los activos del logaritmo de la deuda.
- **¿Qué dos datos de mercado usa KMV para deducir los activos?**
  Respuesta: El valor de mercado del patrimonio y la volatilidad de la acción.
- **¿Por qué la PD de primer paso no es menor que la de Merton?**
  Respuesta: Porque agrega los caminos que tocan la barrera y terminan sobre la deuda.
- **¿Qué es la intensidad de incumplimiento?**
  Respuesta: La velocidad de incumplir por unidad de tiempo, condicionada a seguir viva.
- **¿Qué dice el triángulo del crédito?**
  Respuesta: Que el diferencial es aproximadamente la intensidad por la LGD.
- **¿Por qué Merton da diferenciales casi nulos a un mes?**
  Respuesta: Porque el valor de los activos se mueve de forma continua y, lejos de la deuda, no alcanza a cruzarla.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un evento de crédito en un CDS y quién decide que ocurrió?
   Pista: busca «ISDA Credit Derivatives Determinations Committee».
2. ¿Qué es la subasta que fija la recuperación de un CDS?
   Pista: busca «CDS credit event auction».
3. ¿Qué es la prima de riesgo de crédito que separa la PD neutral de la real?
   Pista: busca «credit spread puzzle».
4. ¿Cómo entran los saltos en un modelo estructural?
   Pista: busca «Zhou jump-diffusion default».
5. ¿Qué es la deuda subordinada y por qué su LGD es mayor?
   Pista: busca «seniority recovery rates».

## Para saber más

### Para saber más

- [Merton (1974): On the pricing of corporate debt](https://econpapers.repec.org/RePEc:bla:jfinan:v:29:y:1974:i:2:p:449-70) · el artículo del patrimonio como opción
- [Black y Cox (1976): efectos de las cláusulas de los bonos](https://econpapers.repec.org/RePEc:bla:jfinan:v:31:y:1976:i:2:p:351-67) · el modelo de primer paso
- [Duffie y Singleton (1999): estructura temporal de bonos con riesgo](https://econpapers.repec.org/RePEc:oup:rfinst:v:12:y:1999:i:4:p:687-720) · intensidad y valoración
- [Duffie y Lando (2001): información incompleta](https://econpapers.repec.org/RePEc:ecm:emetrp:v:69:y:2001:i:3:p:633-64) · por qué el corto plazo deja de ser cero
- [Bharath y Shumway (2008): la distancia al incumplimiento](https://econpapers.repec.org/RePEc:oup:rfinst:v:21:y:2008:i:3:p:1339-1369) · qué aporta la DD para predecir
- [Modelo de Merton (Wikipedia)](https://en.wikipedia.org/wiki/Merton_model) · resumen en inglés
- [Modelo estándar de la ISDA para CDS](https://www.cdsmodel.com/) · código abierto de la curva de intensidad
- [Tesoro de EE. UU.: préstamo a American Airlines durante la pandemia](https://home.treasury.gov/system/files/136/American-Airlines-Updated-Transaction-Summary.pdf) · la ayuda pública de 2020 que menciona la práctica
