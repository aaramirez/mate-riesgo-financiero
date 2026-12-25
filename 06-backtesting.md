---
titulo: "Backtesting de VaR y de expected shortfall"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 06 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Backtesting de VaR y de expected shortfall

*Cada tarde, la mesa de Banco Ejemplo publica cuánto puede perder mañana con 99 % de confianza. A la mañana siguiente se sabe lo que perdió. Con 500 de esas parejas, ¿está bien el modelo? El capítulo convierte la pregunta en pruebas estadísticas: cuántas veces lo superaron las pérdidas, si esos días vienen juntos, qué zona del semáforo de Basilea le toca, cuántos años de datos hacen falta para descubrir un mal modelo y cómo se prueba el *expected shortfall*.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html.

El material de Matemática está en proceso de curado: puede tener errores.

Un modelo de riesgo hace una afirmación que se puede comprobar: «la pérdida de mañana supera esta cifra solo 1 de cada 100 veces». El **backtesting** (*backtesting*, validación retrospectiva) compara esas afirmaciones, hechas antes, con lo que pasó después. No juzga si la teoría es elegante, sino si las sorpresas ocurrieron con la frecuencia y el ritmo anunciados.

**Observación 6.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa tiene acciones, euros, un bono y opciones vendidas, y cada día calcula su **VaR** (*value at risk*, valor en riesgo) al 99 % y su **ES** (*expected shortfall*, pérdida media en la cola) al 97,5 % por [simulación histórica y filtrada](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html). La tabla `rf.backtest()` guarda los últimos 500 días (simulados): la pérdida de cada día, en millones, y las cifras que se publicaron la víspera.

> **Imagínalo así.** Un meteorólogo que anuncia «10 % de lluvia» cien días distintos acierta si llovió en unos 10 de ellos. Si llovió en 40, falla. Y contar aciertos no es la única forma de ponerlo a prueba.

## La sucesión de excepciones como ensayos de Bernoulli

**Definición 6.2** (excepción). Sea $L_t$ la pérdida del día $t$ y $\operatorname{VaR}_{\alpha,t}$ la cifra calculada con la información disponible al cierre de $t-1$. La **excepción** (*exception* o *violation*) del día $t$ es el indicador

$$
I_t=\mathbf 1\{L_t>\operatorname{VaR}_{\alpha,t}\}.\tag{6.1}
$$

El número de excepciones en $n$ días es $X=\sum_{t=1}^n I_t$.

Una pérdida igual al VaR no cuenta. El cuantil del curso con $n$ datos es la pérdida de lugar $\lfloor n(1-\alpha)\rfloor$ de mayor a menor, como en el [cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html). Si el modelo es correcto, la sucesión $I_1,I_2,\dots$ tiene una forma muy precisa.

*Diagrama: **El backtest paso a paso.** La cifra de riesgo se publica antes de conocer la pérdida; después solo se anota un 0 o un 1, y sobre esa sucesión se hacen tres preguntas distintas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-1))

**Teorema 6.3** (las excepciones de un modelo correcto). Sea $\mathcal F_{t-1}$ la información al cierre de $t-1$. Supón que $\operatorname{VaR}_{\alpha,t}$ es conocido en $\mathcal F_{t-1}$, que la distribución condicional de $L_t$ dado $\mathcal F_{t-1}$ es continua y que el modelo es correcto, $P(L_t>\operatorname{VaR}_{\alpha,t}\mid\mathcal F_{t-1})=1-\alpha=p$. Entonces $I_1,\dots,I_n$ son independientes y Bernoulli $(p)$, y $X$ es Binomial $(n,p)$.

**Demostración · [Teorema 6.3](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-bernoulli).** Por hipótesis, $E[I_t\mid\mathcal F_{t-1}]=p$, una constante. Además, $I_1,\dots,I_{t-1}$ son conocidas en $\mathcal F_{t-1}$. Sea $i_1,\dots,i_n\in\{0,1\}$ y $q(1)=p$, $q(0)=1-p$. Condicionando en $\mathcal F_{n-1}$,

$$
P(I_1=i_1,\dots,I_n=i_n)=E\bigl[\mathbf 1\{I_1=i_1,\dots,I_{n-1}=i_{n-1}\}\,P(I_n=i_n\mid\mathcal F_{n-1})\bigr]=q(i_n)\,P(I_1=i_1,\dots,I_{n-1}=i_{n-1}).
$$

Repitiendo $n$ veces, $P(I_1=i_1,\dots,I_n=i_n)=\prod_t q(i_t)$: independencia y la misma ley. La suma de $n$ Bernoulli $(p)$ independientes es binomial. $\blacksquare$

∎

Es el mismo patrón que una moneda cargada que sale cara con probabilidad $p$, sin memoria. Vale aunque la volatilidad cambie todos los días, porque el VaR correcto cambia con ella. La hipótesis fuerte está en «con la información de la víspera»: un modelo que reacciona tarde la viola.

*Diagrama: **Cada día, una moneda.** Los unos deberían aparecer como gotas sueltas: pocos y sin patrón.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-2))

**Ejemplo 6.4** (cuántas esperar). Con $p=0{,}01$ y $n=500$, $E[X]=5$ y la desviación es $\sqrt{np(1-p)}=2{,}22$. Ver 3 o 7 no sorprende a nadie. En un año de 250 días, un modelo correcto no tiene ninguna excepción con probabilidad $0{,}99^{250}=8{,}1\,\%$.

> **Laboratorio interactivo: Excepciones en vivo: recorre dos años de pérdidas de la mesa contra su VaR**
>
> La pantalla empieza en el día 0. **Apuesta antes**: el VaR histórico al 99 % debería superarse unas 5 veces en 500 días, pero ¿cómo caerán? Después pulsa «Recorrer» o mueve el día. La zona del semáforo se explica más abajo: verde, hasta 4 excepciones en 250 días; amarilla, de 5 a 9; roja, 10 o más. Cambia luego al modelo filtrado.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-1

> **Imagínalo así.** Las excepciones son como los reclamos de un seguro: no basta saber cuántos hubo en el año si todos llegaron la misma semana. Una prueba que solo cuenta es un contador; hace falta otra que mire el calendario.

## La prueba de cobertura incondicional de Kupiec por razón de verosimilitudes

La primera pregunta es «¿la fracción de excepciones es la anunciada?». Es la **cobertura incondicional** (*unconditional coverage*): incondicional porque no mira cuándo ocurren. Bajo independencia con probabilidad $\pi$ desconocida, la verosimilitud es $\ell(\pi)=\ln\bigl[\pi^X(1-\pi)^{n-X}\bigr]$, y la hipótesis es $H_0:\pi=p$. La herramienta general, la **LR** (*likelihood ratio*, [razón de verosimilitudes](https://aaramirez.github.io/mate-inferencia/08-razon-de-verosimilitudes.html)), se estudia en Inferencia estadística.

**Teorema 6.5** (estadístico de Kupiec). Con $\hat\pi=X/n$ (y la convención $0\ln0=0$), la razón de verosimilitudes es

$$
\mathrm{LR}_{uc}=-2\ln\frac{p^X(1-p)^{n-X}}{\hat\pi^X(1-\hat\pi)^{n-X}}
=2n\Bigl[\hat\pi\ln\frac{\hat\pi}{p}+(1-\hat\pi)\ln\frac{1-\hat\pi}{1-p}\Bigr],\tag{6.2}
$$

y bajo $H_0$, $\mathrm{LR}_{uc}\to\chi^2_1$ en distribución cuando $n\to\infty$.

La idea: $\mathrm{LR}_{uc}$ es cuánto cae la log-verosimilitud al imponer el $p$ del modelo, y cerca del máximo esa caída es casi una parábola, o sea, un cuadrado de una normal.

**Demostración · [Teorema 6.5](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-kupiec).** **Fórmula.** La derivada de $\ell$ es $X/\pi-(n-X)/(1-\pi)$, se anula en $\hat\pi=X/n$ y la segunda derivada es negativa: es el máximo (en $X=0$ o $X=n$ el máximo está en el borde, con la convención dicha). Entonces $\mathrm{LR}_{uc}=2[\ell(\hat\pi)-\ell(p)]$, y agrupando términos sale [(6.2)](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#eq:rf06-lruc).

**Distribución.** Sea $f(\pi)=\pi\ln\frac{\pi}{p}+(1-\pi)\ln\frac{1-\pi}{1-p}$, de modo que $\mathrm{LR}_{uc}=2n\,f(\hat\pi)$. Se tiene $f(p)=0$, $f'(\pi)=\ln\frac{\pi(1-p)}{p(1-\pi)}$, que vale 0 en $p$, y $f''(\pi)=\frac{1}{\pi(1-\pi)}$. Cuando $0<\hat\pi<1$, el teorema de Taylor con resto de Lagrange da $f(\hat\pi)=\frac{(\hat\pi-p)^2}{2\,\xi(1-\xi)}$ con $\xi$ entre $p$ y $\hat\pi$. Por tanto

$$
\mathrm{LR}_{uc}=\Bigl(\frac{\sqrt n(\hat\pi-p)}{\sqrt{p(1-p)}}\Bigr)^2\frac{p(1-p)}{\xi(1-\xi)}.
$$

Por la ley de los grandes números, $\hat\pi\to p$ en probabilidad, así que $\xi\to p$ y el segundo factor tiende a 1; la probabilidad de $X\in\{0,n\}$ tiende a 0. Por el teorema central del límite, $\sqrt n(\hat\pi-p)/\sqrt{p(1-p)}\to Z\sim N(0,1)$. Por Slutsky y la continuidad del cuadrado, $\mathrm{LR}_{uc}\to Z^2\sim\chi^2_1$. $\blacksquare$

∎

Se rechaza al 5 % si $\mathrm{LR}_{uc}>3{,}84$. La prueba es de dos lados: la estadística no distingue un modelo que se queda corto de uno que se pasa.

> **Laboratorio interactivo: Kupiec: mueve el número de excepciones y mira el estadístico, el valor p y la región de rechazo**
>
> Arranca en el caso del primer año: 5 excepciones en 250 días. La gráfica solo marca los valores que has probado. **Apuesta antes**: ¿con qué números de excepciones en un año se rechaza el modelo? Prueba con los deslizadores y después pulsa «Ver toda la región».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-2

*Diagrama: **La caída de la log-verosimilitud**, con 8 excepciones en 250 días. El estadístico es el doble de la distancia vertical entre el máximo y el valor en el $p$ del modelo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-3))

*Diagrama: **Lo que no se rechaza.** Con un año, casi cualquier frecuencia entre 0,4 % y 2,4 % pasa. La banda se estrecha despacio.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-4))

La $\chi^2$ es una aproximación y aquí los conteos son pequeños: el tamaño real de la prueba (la probabilidad de rechazar un modelo correcto) es 9,5 % con 250 días y 7,1 % con 500, no 5 %. Se puede calcular exacto sumando la binomial sobre la región de rechazo.

En el banco, el VaR histórico tiene **5 excepciones en 500 días**, justo el 1 %: $\hat\pi=p$ y $\mathrm{LR}_{uc}=0$, el mejor resultado posible. El filtrado tiene 3 ($\mathrm{LR}_{uc}=0{,}94$, valor $p$ 0,33). Fausto Arismendi puede decir que ambos modelos pasan. La cobertura incondicional no ha dicho nada sobre el calendario.

## La prueba de independencia de Christoffersen con una cadena de Markov de dos estados, y la de cobertura condicional

Un modelo correcto no solo acierta el total: las excepciones no deben anunciarse unas a otras. **Christoffersen** (1998) propone comparar contra una **cadena de Markov** (*Markov chain*) de dos estados, en la que la probabilidad de excepción de hoy depende de si ayer la hubo. La teoría de las cadenas está en [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/06-cadenas-de-markov.html).

*Diagrama: **La alternativa.** Dos probabilidades: excepción tras un día normal y excepción tras otra excepción. Si son iguales, no hay memoria.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-5))

Con $n_{ij}$ el número de días en que se pasó del estado $i$ al $j$, la verosimilitud de la cadena, condicionada al primer día, es

$$
(1-\pi_{01})^{n_{00}}\,\pi_{01}^{n_{01}}\,(1-\pi_{11})^{n_{10}}\,\pi_{11}^{n_{11}} .\tag{6.3}
$$

**Teorema 6.6** (independencia y cobertura condicional). El máximo de [(6.3)](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#eq:rf06-cadena) se alcanza en $\hat\pi_{01}=\frac{n_{01}}{n_{00}+n_{01}}$ y $\hat\pi_{11}=\frac{n_{11}}{n_{10}+n_{11}}$. Con $\hat\pi=\frac{n_{01}+n_{11}}{n_{00}+n_{01}+n_{10}+n_{11}}$, la razón de verosimilitudes $\mathrm{LR}_{ind}$ de $H_0:\pi_{01}=\pi_{11}$ tiene asintóticamente distribución $\chi^2_1$, y para la hipótesis de **cobertura condicional** (*conditional coverage*), $\pi_{01}=\pi_{11}=p$,

$$
\mathrm{LR}_{cc}=\mathrm{LR}_{uc}+\mathrm{LR}_{ind}\ \to\ \chi^2_2 ,\tag{6.4}
$$

donde $\mathrm{LR}_{uc}$ se calcula sobre las mismas transiciones.

**Demostración · [Teorema 6.6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-christoffersen).** La verosimilitud es el producto de dos factores binomiales, uno que solo depende de $\pi_{01}$ (con $n_{00}+n_{01}$ ensayos) y otro de $\pi_{11}$ (con $n_{10}+n_{11}$): cada uno se maximiza con su frecuencia relativa, como en [Teorema 6.5](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-kupiec). Bajo $\pi_{01}=\pi_{11}=\pi$ la verosimilitud es $(1-\pi)^{n_{00}+n_{10}}\pi^{n_{01}+n_{11}}$, máxima en $\hat\pi$. Sea $\ell_1$ el máximo libre, $\ell_0$ el de la igualdad y $\ell_p$ el valor en $p$. Entonces

$$
\mathrm{LR}_{cc}=2(\ell_1-\ell_p)=2(\ell_1-\ell_0)+2(\ell_0-\ell_p)=\mathrm{LR}_{ind}+\mathrm{LR}_{uc}.
$$

Las distribuciones asintóticas son las del teorema de Wilks para cadenas de Markov con probabilidades interiores (se cita): $\mathrm{LR}_{ind}$ impone una restricción y $\mathrm{LR}_{cc}$ dos. $\blacksquare$

∎

Las transiciones son $n-1$, no $n$: al sumar las dos cifras publicadas de un informe puede haber una diferencia mínima en los decimales.

> **Laboratorio interactivo: Agrupamiento: dos modelos con el mismo número de excepciones, repartidas o juntas**
>
> El modelo A tiene sus 5 excepciones repartidas; el B las tiene como el banco, en un racimo de 38 días. **Apuesta antes**: ¿la prueba de Christoffersen distingue los dos? Pulsa «Probar» y luego pon algunas excepciones de B en días seguidos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-3

En el banco, para el VaR histórico las transiciones son $n_{00}=489$, $n_{01}=5$, $n_{10}=5$ y $n_{11}=0$: $\mathrm{LR}_{ind}=0{,}101$ (valor $p$ 0,75), y $\mathrm{LR}_{cc}=0{,}101$ con dos grados de libertad (valor $p$ 0,95). Kupiec y Christoffersen aprueban el modelo **con la mejor nota posible**.

La razón es que la cadena de primer orden solo pregunta si una excepción sigue a otra **al día siguiente**. Con pocas excepciones, $n_{11}$ es casi siempre 0, y el racimo de 38 días, con días normales entre medio, pasa inadvertido.

### Práctica (en la terminal): Programa en Python las pruebas de Kupiec y de Christoffersen sobre el VaR histórico al 99 % de un índice público, en ventanas de 250 días

Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El programa baja 20 años de precios del S&P 500 del servicio de gráficos de Yahoo; si falla, usa las acciones simuladas de `rf.mercado()` y lo dice.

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

1. Guarda este programa como `backtest_indice.py`.

```
"""Cap. 6: pruebas de Kupiec y de Christoffersen sobre el VaR histórico al 99 % de un índice. Uso: python backtest_indice.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

URL = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=20y&interval=1d"

def datos():
    """Pérdidas diarias (positivas si el índice cae) como fracción."""
    try:
        pet = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        r = json.load(urllib.request.urlopen(pet, timeout=30))["chart"]["result"][0]
        p = pd.Series(r["indicators"]["quote"][0]["close"],
                      index=pd.to_datetime(r["timestamp"], unit="s").normalize()).dropna()
        return -p.pct_change().dropna(), "S&P 500, Yahoo"
    except Exception as e:
        import rf
        print("No se pudo descargar:", e, "-> uso rf.mercado() (datos simulados)")
        m = rf.mercado()
        return -np.expm1(m["acciones"]).set_axis(m["dia"]), "acciones simuladas de rf.mercado()"

def xl(k, q):
    return k * np.log(q) if k else 0.0

def kupiec(I, p=0.01):
    n, x = len(I), int(I.sum())
    return -2 * (xl(n - x, 1 - p) + xl(x, p) - xl(n - x, 1 - x / n) - xl(x, x / n))

def christoffersen(I):
    a, b = I[:-1], I[1:]
    n00, n01, n10, n11 = [int(((a == i) & (b == j)).sum()) for i in (0, 1) for j in (0, 1)]
    pi = (n01 + n11) / len(a)
    p0 = n01 / max(n00 + n01, 1)
    p1 = n11 / max(n10 + n11, 1)
    l0 = xl(n00 + n10, 1 - pi) + xl(n01 + n11, pi)
    l1 = xl(n00, 1 - p0) + xl(n01, p0) + xl(n10, 1 - p1) + xl(n11, p1)
    return -2 * (l0 - l1), n11

L, fuente = datos()
W = 250
# VaR del día t: la 2.ª mayor de las 250 pérdidas anteriores (el cuantil del curso), sin mirar el día t
var = L.rolling(W).apply(lambda v: np.sort(v)[-int(W * 0.01)], raw=True).shift(1)
ok = var.notna()
L, var = L[ok], var[ok]
I = (L > var).to_numpy().astype(int)
crit = stats.chi2.ppf(0.95, 1)
li, n11 = christoffersen(I)
print(f"{fuente}: {len(I)} días, del {L.index[0]:%Y-%m-%d} al {L.index[-1]:%Y-%m-%d}" if hasattr(L.index[0], "year") else f"{fuente}: {len(I)} días")
print(f"excepciones: {I.sum()} ({100 * I.mean():.2f} %), esperadas {0.01 * len(I):.1f}; dos seguidas: {n11}")
print(f"toda la muestra: Kupiec {kupiec(I):.2f} (p = {stats.chi2.sf(kupiec(I), 1):.4f}), "
      f"Christoffersen {li:.2f} (p = {stats.chi2.sf(li, 1):.4f})")

filas = []
for t in range(W, len(I) + 1):
    v = I[t - W:t]
    filas.append((L.index[t - 1], v.sum(), kupiec(v), christoffersen(v)[0]))
m = pd.DataFrame(filas, columns=["fin", "x", "kupiec", "indep"]).set_index("fin")
rk, ri = m.kupiec > crit, m.indep > crit
print(f"ventanas de {W} días: {len(m)}; con x >= 10 (roja): {100 * (m.x >= 10).mean():.1f} %; "
      f"con x >= 5 (amarilla o roja): {100 * (m.x >= 5).mean():.1f} %")
print(f"Kupiec rechaza en {100 * rk.mean():.1f} % de las ventanas (de ellas, {int((rk & (m.x == 0)).sum())} por tener cero excepciones)")
print(f"Christoffersen rechaza en {100 * ri.mean():.1f} %")
print("peor ventana:", m.x.idxmax(), "con", m.x.max(), "excepciones")

fig, ax = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
ax[0].plot(L.index, 100 * L, lw=0.5, label="pérdida")
ax[0].plot(L.index, 100 * var, lw=1, label="VaR 99 %")
ax[0].plot(L.index[I == 1], 100 * L[I == 1], "o", ms=3, label="excepción")
ax[0].set_ylabel("% del índice")
ax[0].legend()
ax[1].plot(m.index, m.kupiec, label="Kupiec")
ax[1].plot(m.index, m.indep, label="independencia")
ax[1].axhline(crit, ls=":", color="k", label="crítico 5 %")
ax[1].set_ylabel("LR en los últimos 250 días")
ax[1].legend()
plt.tight_layout()
plt.savefig("backtest_indice.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python backtest_indice.py

# macOS y Linux
python3 backtest_indice.py
```

**Qué observar:** en la corrida del 25 de diciembre de 2026 (4 780 días, desde diciembre de 2007) hubo 51 excepciones, un 1,07 % frente a 47,8 esperadas: Kupiec no rechaza (LR 0,21). Christoffersen sí (LR 24,58): 7 veces hubo dos excepciones seguidas. En ventanas de 250 días, Kupiec rechaza en el 48 % de ellas, muchas por **tener cero excepciones** (1 534 de las 4 531 ventanas): tras una crisis, el VaR histórico queda enorme y luego sobra. El resultado cambia con la fecha; mira en la gráfica en qué períodos falla y por cuál de las dos pruebas.

## Pruebas de duración entre excepciones

Para ver racimos sin días consecutivos, se miden las **duraciones** (*durations*), los días entre una excepción y la siguiente: $D_i=t_i-t_{i-1}$.

**Proposición 6.7** (las duraciones de un modelo correcto). Bajo las hipótesis de [Teorema 6.3](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-bernoulli), $D$ es geométrica, $P(D=d)=p(1-p)^{d-1}$, y no tiene memoria: $P(D>s+d\mid D>s)=P(D>d)$. La **tasa de riesgo** $P(D=d\mid D\ge d)$ es constante e igual a $p$.

**Demostración · [Proposición 6.7](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-geometrica).** Tras una excepción, $D=d$ significa $d-1$ ceros seguidos de un uno, de probabilidad $(1-p)^{d-1}p$ por independencia. Entonces $P(D>d)=(1-p)^d$, y $P(D>s+d\mid D>s)=(1-p)^{s+d}/(1-p)^s=(1-p)^d$. Por último, $P(D=d\mid D\ge d)=p(1-p)^{d-1}/(1-p)^{d-1}=p$. $\blacksquare$

∎

Christoffersen y Pelletier (2004) prueban esa falta de memoria con la distribución continua análoga a la geométrica, la exponencial, contenida en la familia de **Weibull** con densidad $f(d)=a^b\,b\,d^{b-1}e^{-(ad)^b}$. Con $b=1$ es exponencial; con $b<1$ el riesgo de una nueva excepción es alto justo después de una (racimos); con $b>1$ crece con el tiempo (excepciones demasiado regulares). La primera y la última duración de la muestra están **censuradas** (se sabe solo que superan cierto número de días) y entran a la verosimilitud con la función de supervivencia $e^{-(ad)^b}$. El estadístico es $\mathrm{LR}_{dur}=2[\ell(\hat a,\hat b)-\ell(\hat a_0,1)]$.

*Diagrama: **El banco, día a día.** La franja marca el racimo del primer año; después, más de un año sin nada.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-6))

*Diagrama: **Tres ritmos.** El parámetro $b$ dice si el riesgo de otra excepción baja, se mantiene o sube con los días.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-7))

**Ejemplo 6.8** (el banco en duraciones). Las excepciones del VaR histórico caen en los días 205, 211, 229, 239 y 242 de los 500. Las duraciones son $205^*$, 6, 18, 10, 3 y $258^*$ (con asterisco las censuradas). El ajuste da $\hat b=0{,}42$ y $\mathrm{LR}_{dur}=6{,}36$. Con la $\chi^2_1$, el valor $p$ sería 0,012.

Con tan pocas duraciones, la $\chi^2$ no es fiable: al simular 10 000 sucesiones de un modelo correcto (entre las que tienen al menos dos excepciones), rechaza el 12 % de las veces en lugar del 5 %. Lo correcto es el **valor p de Monte Carlo**, la fracción de simulaciones con un estadístico al menos tan alto: 0,035. Sigue rechazando. El modelo filtrado, con duraciones 205, 24, 188 y 83, da $\mathrm{LR}_{dur}=0{,}05$. La prueba de duración ve lo que Kupiec y Christoffersen no vieron.

## El semáforo de Basilea: las zonas como cuantiles de una binomial y el multiplicador de capital

El Comité de Basilea no usa una prueba de hipótesis con un solo umbral, sino tres zonas sobre el último año. Con $F(x)=P(X\le x)$ para $X\sim$ Binomial $(n,p)$, la zona de un conteo $x$ es **verde** si $F(x)<0{,}95$, **amarilla** (en el texto de 2019, *amber*) si $0{,}95\le F(x)<0{,}9999$ y **roja** si $F(x)\ge0{,}9999$. La consecuencia es un **multiplicador** (*multiplication factor*) sobre el capital de mercado.

**Proposición 6.9** (las fronteras son cuantiles). La zona amarilla empieza en el menor $x$ con $F(x)\ge0{,}95$, el cuantil $0{,}95$ de la binomial, y la roja en el cuantil $0{,}9999$. Para un modelo correcto, la probabilidad de caer fuera del verde no supera el 5 % más la masa del punto de corte.

**Demostración · [Proposición 6.9](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-zonas).** $F$ es creciente en $x$, así que $\{x:F(x)\ge c\}$ es una semirrecta cuyo primer entero es el cuantil $c$ por definición. Sea $a$ el cuantil $0{,}95$. Entonces $P(X\ge a)=1-F(a-1)$ y $F(a-1)<0{,}95$, por lo que $P(X\ge a)>0{,}05$; y $P(X>a)=1-F(a)\le0{,}05$. De ahí, $P(X\ge a)=P(X>a)+P(X=a)\le 0{,}05+P(X=a)$. $\blacksquare$

∎

> **Laboratorio interactivo: Semáforo: mueve el nivel de confianza y la ventana y mira cómo cambian los cortes**
>
> Arranca en el caso: 99 % y 250 días, con las 5 excepciones del primer año. **Apuesta antes**: con 500 días, ¿la zona amarilla empieza en el doble? Mueve después el nivel del VaR.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-4

*Diagrama: **Zonas y recargos.** Arriba, la binomial de un modelo correcto en 250 días; abajo, el recargo según las excepciones, en 1996 y en 2019.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-8))

Con 250 días al 99 % salen las zonas oficiales: verde de 0 a 4 ($F(4)=89{,}22\,\%$), amarilla de 5 a 9 ($F(5)=95{,}88\,\%$) y roja desde 10. Un modelo correcto cae fuera del verde el 10,8 % de las veces y en la roja el 0,025 %. El multiplicador cambió con las reglas:

| excepciones | 0-4 | 5 | 6 | 7 | 8 | 9 | 10+ |
|---|---|---|---|---|---|---|---|
| marco de 1996 (base 3) | 3,00 | 3,40 | 3,50 | 3,65 | 3,75 | 3,85 | 4,00 |
| revisión de 2019 (base 1,5) | 1,50 | 1,70 | 1,76 | 1,83 | 1,88 | 1,92 | 2,00 |

La segunda fila es la de **MAR32** (el capítulo 32 de las normas de [riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) del Comité), dentro de la revisión conocida como **FRTB** (*Fundamental Review of the Trading Book*). En ella el capital de modelos internos se calcula con el ES, pero la prueba del banco en su conjunto sigue contando excepciones del VaR al 99 %; las mesas además se vigilan al 97,5 % y al 99 %. El supervisor puede sumar un recargo cualitativo.

En el banco, el **primer año** tiene 5 excepciones: **zona amarilla**, con multiplicador 1,70 en lugar de 1,50 (13 % más capital sobre esa parte). El segundo año tiene 0: verde. En una ventana móvil de 250 días, el VaR histórico estuvo en amarillo en 205 de las 251 ventanas. Las zonas, evaluadas año por año, ven lo que el total de dos años esconde. El filtrado, con 2 y 1, nunca salió del verde.

## Potencia de las pruebas: cuántos años de datos hacen falta para rechazar un mal modelo

Aprobar una prueba no demuestra que el modelo sea bueno. La **potencia** (*power*) es la probabilidad de rechazar cuando el modelo es malo. Si la probabilidad verdadera de excepción es $p_1\ne p$, $X$ es Binomial $(n,p_1)$ (suponiendo independencia), y la potencia es exactamente

$$
\Pi(n,p_1)=\sum_{x:\ \mathrm{LR}_{uc}(x)>3{,}84}\binom nx p_1^x(1-p_1)^{n-x}.\tag{6.5}
$$

> **Laboratorio interactivo: Potencia: elige la probabilidad verdadera de excepción de un modelo malo y los días de datos**
>
> Arranca en $p_1=2\,\%$ (el doble de lo anunciado) y 250 días. **Apuesta antes**: ¿cuántos días hacen falta para que la prueba lo rechace 8 de cada 10 veces? Pulsa después «Ver la curva de potencia».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-5

*Diagrama: **Potencia contra datos.** Los dientes vienen de que la región de rechazo solo cambia en enteros.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-9))

Las cifras son duras. Si $p_1=2\,\%$, la potencia es 24,3 % con un año, 54,4 % con dos, 78,2 % con cuatro y 95,8 % con ocho; llega al 80 % por primera vez hacia $n=1\,015$ y se mantiene desde $n=1\,180$. Con $p_1=3\,\%$ basta con unos 300 a 380 días, y con $p_1=1{,}5\,\%$ hacen falta casi 16 años. El semáforo, con cinco o más excepciones en un año, detiene un modelo de 2 % el 56 % de las veces y uno de 3 % el 87 %, a costa de acusar en falso el 10,8 %.

Ninguna prueba resuelve esto: a 99 % hay muy poca información en la cola. Por eso los bancos miran además el 97,5 %, el calendario de las excepciones y su tamaño. Elegir la prueba después de ver los datos, o probar muchas hasta que una rechace, invalida los valores $p$: es el tema del [cap. 20](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html).

## Pruebas para el ES: los estadísticos de Acerbi y Székely y la prueba de residuos de McNeil y Frey

El [*expected shortfall*](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html) promedia la cola: no basta contar excepciones, hay que medir cuánto se perdió en ellas. El cap. 5 muestra que el ES no tiene función de puntuación propia; aun así se puede probar. Sea $\alpha=0{,}975$, y $\operatorname{VaR}_t$ y $\operatorname{ES}_t$ las cifras publicadas para el día $t$. Acerbi y Székely (2014) proponen dos estadísticos, escritos aquí en la convención de pérdidas (positivo es peor; el artículo usa el signo contrario):

$$
Z_1=\frac{1}{X}\sum_{t:I_t=1}\frac{L_t}{\operatorname{ES}_t}-1,\qquad
Z_2=\sum_{t=1}^n\frac{L_t\,I_t}{n(1-\alpha)\operatorname{ES}_t}-1 .\tag{6.6}
$$

$Z_1$ mira solo los días con excepción (¿se perdió en ellos lo que se anunció?). $Z_2$ mira a la vez cuántas hubo y cuánto se perdió.

**Proposición 6.10** (media cero bajo el modelo correcto). Si la distribución condicional de $L_t$ es la que se declaró, continua, entonces $E[Z_2]=0$, y $E[Z_1\mid X>0]=0$ si las pérdidas son independientes entre días. Además $Z_2=\frac{X}{n(1-\alpha)}(1+Z_1)-1$.

**Demostración · [Proposición 6.10](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-z2).** Para una distribución continua, $\operatorname{ES}_t=E[L_t\mid L_t>\operatorname{VaR}_t]$ y $P(L_t>\operatorname{VaR}_t)=1-\alpha$ (condicionando en $\mathcal F_{t-1}$), así que $E[L_tI_t\mid\mathcal F_{t-1}]=(1-\alpha)\operatorname{ES}_t$. Al dividir por $\operatorname{ES}_t$ y sumar los $n$ días, $E\sum L_tI_t/\operatorname{ES}_t=n(1-\alpha)$, y $E[Z_2]=0$. Para $Z_1$: dado el conjunto de días con $I_t=1$ (no vacío), cada pérdida de esos días tiene media condicional $\operatorname{ES}_t$ por independencia, de modo que el promedio de $L_t/\operatorname{ES}_t$ vale 1 en media; $Z_1$ tiene media 0 en cada conjunto y, promediando, dado $X>0$. La identidad sale de $\sum L_tI_t/\operatorname{ES}_t=X(1+Z_1)$. $\blacksquare$

∎

La distribución de $Z$ bajo el modelo no es conocida en forma cerrada: se obtiene **simulando** con la distribución que el modelo usó cada día.

*Diagrama: **Probar el ES por simulación.** Lo que el modelo predijo genera historias alternativas; el valor observado se compara con ellas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-10))

La prueba de **McNeil y Frey** (2000) usa los **residuos de excedencia**: en cada día con excepción, $(L_t-\operatorname{ES}_t)/\sigma_t$, donde $\sigma_t$ es una escala del día. Si el ES es correcto, esos residuos tienen media cero.

**Proposición 6.11** (residuos de excedencia). Bajo el modelo correcto, $E\Bigl[\dfrac{L_t-\operatorname{ES}_t}{\sigma_t}\Bigm|L_t>\operatorname{VaR}_t,\ \mathcal F_{t-1}\Bigr]=0$ para cualquier escala $\sigma_t>0$ conocida en $\mathcal F_{t-1}$.

**Demostración · [Proposición 6.11](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-mf).** $\sigma_t$ y $\operatorname{ES}_t$ salen de la esperanza por ser conocidas en $\mathcal F_{t-1}$, y $E[L_t\mid L_t>\operatorname{VaR}_t,\mathcal F_{t-1}]=\operatorname{ES}_t$. $\blacksquare$

∎

Como no se conoce la distribución de los residuos, se usa un **bootstrap** (*bootstrap*, remuestreo) unilateral, con los residuos centrados.

> **Laboratorio interactivo: ES a prueba: siembra una cola más pesada que la del modelo y mira qué prueba la detecta**
>
> El modelo cree que la pérdida es normal; la verdad es una t de Student escalada para que su VaR al 97,5 % sea el mismo. Así, el número de excepciones esperado es exacto y solo falla el tamaño de la cola. **Apuesta antes**: con $\nu=3$ y un año, ¿qué prueba la detecta más a menudo? Pulsa «Simular» y sube los días y $\nu$.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-6

En el ejercicio del laboratorio, $Z_2$ ve el problema que Kupiec al 97,5 % no puede ver (su número de excepciones es correcto). Kupiec al 99 %, donde la cola ya difiere, detecta parecido con muchos días. Ninguna tiene mucha potencia: probar el ES pide años.

Para el banco, se necesita también el VaR al 97,5 %, que no está en la tabla: se calcula como la 12.ª mayor de cada ventana de 500 (aquí el ES de la tabla promedia las 13 mayores; con 12, como en el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html), sale algo más alto). Con $\operatorname{VaR}_t$ como escala $\sigma_t$, los resultados son:

| 500 días | histórico | filtrado |
|---|---|---|
| excepciones al 97,5 % (esperadas 12,5) | 12 (8 + 4) | 6 (3 + 3) |
| $Z_1$; $Z_2$ (valor $p$ simulado) | 0,36; 0,30 (0,13) | 0,25; −0,40 (0,87) |
| $Z_2$ del primer año (valor $p$) | 1,11 (0,007) | −0,29 (0,68) |
| McNeil y Frey: media de residuos (valor $p$) | 0,45 (0,13) | 0,31 (0,14) |

El valor $p$ de $Z_2$ sale de 20 000 historias en las que la pérdida de cada día se sortea de la ventana con la que se calculó su riesgo, que es la distribución que la simulación histórica predice. Con los dos años juntos, el histórico no se rechaza; con el primer año solo, sí, con fuerza. El filtrado pasa, pero tiene menos excepciones de las que debería (Kupiec al 97,5 %: LR 4,28, valor $p$ 0,039): se protege de más.

> **En la práctica.** Los bancos con modelos internos de mercado hacen el backtest todos los días, con pérdidas «reales» y con pérdidas hipotéticas (las posiciones de la víspera congeladas), documentan cada excepción y reportan su número al supervisor. Las aseguradoras comparan su capital de un año con lo observado, con muchos menos datos, y por eso se apoyan en pruebas de la distribución completa. En el software, R tiene `rugarch` (prueba de VaR y de duración) y `esback` (pruebas del ES); en Python se programan con NumPy y SciPy, como aquí.

## Ejercicios

**Ejercicio 6.1** ★☆☆. Una mesa tiene 8 excepciones en 250 días con un VaR al 99 %. Calcula $\mathrm{LR}_{uc}$ y decide al 5 %.

**Pista.** $\hat\pi=0{,}032$ en [(6.2)](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#eq:rf06-lruc).

**Solución.** $\mathrm{LR}_{uc}=2\cdot250\,[0{,}032\ln 3{,}2+0{,}968\ln(0{,}968/0{,}99)]=7{,}73>3{,}84$: se rechaza (valor $p$ 0,005).

**Ejercicio 6.2** ★☆☆. ¿En qué zona cae el primer año del VaR histórico del banco, y cuánto cambia el multiplicador respecto del verde en la revisión de 2019?

**Pista.** Cinco excepciones en 250 días.

**Solución.** Amarilla, con 1,70 en lugar de 1,50: el capital ligado al multiplicador sube $0{,}2/1{,}5=13{,}3\,\%$.

**Ejercicio 6.3** ★☆☆. Con las transiciones del banco, $(489,5,5,0)$, calcula $\hat\pi_{01}$, $\hat\pi_{11}$ y $\hat\pi$, y explica por qué $\mathrm{LR}_{ind}$ es tan chico.

**Pista.** $\hat\pi_{01}=n_{01}/(n_{00}+n_{01})$.

**Solución.** $\hat\pi_{01}=5/494=0{,}01012$, $\hat\pi_{11}=0/5=0$, $\hat\pi=5/499=0{,}01002$. Los modelos libre y restringido predicen casi lo mismo, porque con solo 5 excepciones no sorprende que ninguna siga a otra (la probabilidad sería $0{,}99^5=0{,}95$): $\mathrm{LR}_{ind}=0{,}101$.

**Ejercicio 6.4** ★★☆. Demuestra que $\mathrm{LR}_{uc}=0$ si y solo si $X=np$, y que es estrictamente positivo en otro caso.

**Pista.** Estudia la función $f$ de la demostración de [Teorema 6.5](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-kupiec).

**Solución.** $f''>0$ en $(0,1)$, así que $f$ es estrictamente convexa; $f(p)=0$ y $f'(p)=0$, luego $p$ es su único mínimo y $f(\pi)>0$ para $\pi\ne p$ (incluidos los bordes, por continuidad y monotonía). Como $\mathrm{LR}_{uc}=2nf(X/n)$, vale 0 solo si $X/n=p$.

**Ejercicio 6.5** ★★☆. Demuestra que si $D$ toma valores en $\{1,2,\dots\}$ y no tiene memoria, es geométrica.

**Pista.** Sea $S(d)=P(D>d)$. La falta de memoria dice $S(s+d)=S(s)S(d)$.

**Solución.** Con $s=1$: $S(d+1)=S(1)S(d)$, y por inducción $S(d)=S(1)^d$. Con $q=S(1)=1-p$, $P(D=d)=S(d-1)-S(d)=q^{d-1}(1-q)=p(1-p)^{d-1}$.

**Ejercicio 6.6** ★★☆. Comprueba con [Proposición 6.10](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-z2) los $Z_2$ del VaR histórico: para los 500 días, $X=12$ y $Z_1=0{,}355$; para el primer año, $X=8$ y $Z_1=0{,}650$.

**Pista.** $n(1-\alpha)$ es 12,5 y 6,25.

**Solución.** $\frac{12}{12{,}5}(1{,}355)-1=0{,}301$ y $\frac{8}{6{,}25}(1{,}650)-1=1{,}11$. Las dos cosas que mide $Z_2$ se ven en los factores: cuántas excepciones ($X/n(1-\alpha)$) y cuán grandes ($1+Z_1$).

**Ejercicio 6.7** ★★★. Con $p=0{,}01$, ¿desde qué $n$ rechaza Kupiec un modelo que no tuvo ninguna excepción?

**Pista.** Con $X=0$, $\mathrm{LR}_{uc}=-2n\ln(1-p)$.

**Solución.** Con $\hat\pi=0$, $\mathrm{LR}_{uc}=2n\ln\frac{1}{0{,}99}=0{,}0201\,n$. Supera 3,84 cuando $n>191{,}1$, o sea desde $n=192$. Un VaR demasiado prudente también falla la prueba.

**Ejercicio 6.8** ★★★. Bajo $H_0$ y dado $X=5$, los días de excepción son uniformes entre los subconjuntos de 5 de los 500. ¿Cuál es la probabilidad de que caigan en una ventana de 38 días (máximo menos mínimo a lo sumo 37)? ¿Sirve como valor $p$?

**Pista.** Cuenta según el primer día $m$: se eligen 4 más entre los siguientes $\min(37,500-m)$.

**Solución.** Hay $\sum_{m=1}^{500}\binom{\min(37,500-m)}{4}=463\binom{37}{4}+\binom{37}{5}=31\,014\,732$ conjuntos, sobre $\binom{500}{5}$: probabilidad $1{,}2\times10^{-4}$. Es una prueba condicional válida solo si el ancho se fija antes de ver los datos. Elegir 38 porque es el del banco infla la evidencia: habría que corregir por todas las anchuras que se podrían haber mirado.

## Con la IA

### Prompt para la IA: Audita mi backtest

```
Te doy las excepciones de un VaR: el nivel, la ventana, cuántas y en qué días cayeron. Haz de validador: calcula Kupiec y Christoffersen paso a paso, di en qué zona del semáforo queda y señala qué no pueden ver esas pruebas con mis datos. Pregunta antes de suponer cómo se calculó el VaR. No inventes cifras.
```

### Prompt para la IA: Más potencia

```
Explícame con un ejemplo de una t de Student por qué dos modelos pueden tener la misma cobertura al 97,5 % y ES muy distintos, y ayúdame a diseñar en Python una simulación que mida cuántos años harían falta para separarlos.
```

## La idea clave

El backtest reduce el modelo a una sucesión de ceros y unos. Kupiec pregunta cuántas veces; Christoffersen, si vienen pegadas; la duración, si vienen en racimo aunque no sean consecutivas; el semáforo, cuánto castigo de capital merece el último año; las pruebas del ES, cuánto dolió. En Banco Ejemplo el VaR histórico tiene exactamente el 1 % de excepciones y, a la vez, cinco en 38 días y ninguna el año siguiente: aprobarlo o no depende de qué prueba se mire. Y aprobar no es demostrar: con un año de datos, un modelo que se queda corto en el doble pasa tres de cada cuatro veces.

*Un modelo de riesgo no se valida por lo razonable de su teoría, sino contando cuántas veces y cuándo lo sorprendieron las pérdidas.*

## Pruébate

### Pruébate

- **¿Cuántas excepciones se esperan en 250 días con un VaR al 99 %?**
  Respuesta: 2,5.
- **¿Qué pregunta responde Kupiec?**
  Respuesta: Si la fracción de excepciones es la que el modelo anunció.
- **¿Por qué un modelo puede pasar Christoffersen con un racimo de excepciones?**
  Respuesta: Porque la cadena solo mira si hubo excepción el día anterior.
- **¿Qué distribución tienen las duraciones de un modelo correcto?**
  Respuesta: Geométrica, sin memoria.
- **¿Dónde empieza la zona roja con 250 días al 99 %?**
  Respuesta: En 10 excepciones.
- **¿Qué mide $Z_2$ que no mide Kupiec?**
  Respuesta: El tamaño de las pérdidas en las excepciones, además de su número.
- **¿Qué es la potencia de una prueba?**
  Respuesta: La probabilidad de rechazar un modelo que de verdad está mal.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo cambia una prueba de backtesting cuando se cuenta que los parámetros del modelo se estimaron?
   Pista: busca «Escanciano Olmo estimation risk backtesting».
2. ¿Qué es la prueba de atribución de ganancias y pérdidas (**PLA**, *profit and loss attribution*) del FRTB?
   Pista: busca «profit and loss attribution test MAR32».
3. ¿Qué es la prueba de cuantil dinámico de Engle y Manganelli?
   Pista: busca «dynamic quantile test CAViaR».
4. ¿Qué es la prueba de Berkowitz sobre la distribución completa de predicción?
   Pista: busca «Berkowitz density forecast test».
5. ¿Qué es la prueba del ES basada en las excedencias acumuladas?
   Pista: busca «Du Escanciano backtesting expected shortfall».

## Para saber más

### Para saber más

- [Kupiec: Techniques for verifying the accuracy of risk measurement models](https://ideas.repec.org/p/fip/fedgfe/95-24.html) · la prueba de cobertura, documento de la Reserva Federal
- [Christoffersen: Evaluating Interval Forecasts](https://ideas.repec.org/a/ier/iecrev/v39y1998i4p841-62.html) · cobertura condicional e independencia
- [Christoffersen y Pelletier: Backtesting Value-at-Risk, a duration-based approach](https://ideas.repec.org/p/cir/cirwor/2003s-05.html) · las pruebas de duración
- [Acerbi y Székely: Backtesting Expected Shortfall](https://www.msci.com/documents/1296102/1636401/risk1214msci.pdf) · los estadísticos Z, artículo de Risk
- [McNeil y Frey: Estimation of tail-related risk measures](https://ideas.repec.org/a/eee/empfin/v7y2000i3-4p271-300.html) · los residuos de excedencia
- [Comité de Basilea: marco de backtesting de 1996](https://www.bis.org/publ/bcbs22.htm) · el semáforo original
- [Comité de Basilea: requisitos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · la revisión de 2019
- [Paquete esback de R](https://CRAN.R-project.org/package=esback) · pruebas del ES en R
