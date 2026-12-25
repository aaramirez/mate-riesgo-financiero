---
titulo: "Volatilidad condicional: EWMA y GARCH"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 02 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Volatilidad condicional: EWMA y GARCH

*La volatilidad de los mercados llega en rachas: a un día agitado le suelen seguir otros. Este capítulo estima la volatilidad de mañana con la información de hoy, con el promedio exponencial (EWMA), con GARCH y sus versiones asimétricas, y con covarianzas que cambian en el tiempo, y lo aplica a la mesa de tesorería del Banco Ejemplo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html.

El material de Matemática está en proceso de curado: puede tener errores.

Fausto Arismendi quiere saber cuánto puede moverse **mañana** el fondo de acciones de la mesa. Puede mirar la desviación de los últimos ocho años, que da 1,34 % al día, o mirar lo que pasó la semana pasada. Si la semana fue agitada, las dos respuestas no coinciden, y la segunda suele acertar más.

**Observación 2.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa tiene un fondo de acciones de 40 M (millones de dólares). Sus 2 000 rendimientos diarios son **simulados** e incluyen una crisis de 40 días que empieza el día 1 701. La pérdida de la cartera está en el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html).

> **Imagínalo así.** El pronóstico del tiempo. Para saber si mañana lloverá no basta con el promedio anual de lluvia: pesa mucho que hoy esté lloviendo. Pero tampoco se puede suponer que la tormenta durará para siempre; a la larga, el tiempo vuelve a lo normal.

En todo el capítulo $r_t$ es el rendimiento del día $t$, $\mathcal F_t$ la información disponible al cierre del día $t$ y

$$
\sigma^2_{t+1}=\operatorname{Var}(r_{t+1}\mid\mathcal F_t)
$$

la **varianza condicional** (*conditional variance*): la de mañana, sabiendo lo de hoy. La **volatilidad** (*volatility*) es su raíz. La varianza **incondicional** es la de siempre, sin mirar el pasado reciente.

## Volatilidad histórica con ventana móvil y su efecto fantasma

El estimador más simple toma los últimos $m$ días y promedia sus cuadrados (con media cero, que a un día es una aproximación razonable):

$$
\hat\sigma^2_{t+1}=\frac1m\sum_{k=0}^{m-1}r_{t-k}^2 .\tag{2.1}
$$

Es la **ventana móvil** (*rolling window*). Todos los días de la ventana pesan lo mismo, $1/m$, y los anteriores no pesan nada. Ese corte brusco trae un problema.

**Proposición 2.2** (lo que hace la ventana al avanzar un día)

$$
\hat\sigma^2_{t+2}-\hat\sigma^2_{t+1}=\frac{r_{t+1}^2-r_{t+1-m}^2}{m}.\tag{2.2}
$$

**Demostración · [Proposición 2.2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-fantasma).** Las dos sumas de [(2.1)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ventana) comparten los $m-1$ términos $r_t^2,\dots,r_{t-m+2}^2$. Al restarlas solo quedan el que entra, $r_{t+1}^2$, y el que sale, $r_{t+1-m}^2$, ambos divididos entre $m$. $\blacksquare$

∎

El estimador se mueve tanto por **el día que entra** como por **el día que sale**, que ocurrió hace $m$ días y no dice nada del presente. Es el **efecto fantasma** (*ghost effect*). En la mesa, con $m=250$, el día 1 729 las acciones cayeron un 12,2 %. La volatilidad estimada subió de golpe y se quedó arriba 250 días; cuando ese día salió de la ventana, bajó de 1,71 % a 1,53 % de un día para otro, sin que en el mercado hubiera pasado nada.

*Diagrama: **El fantasma.** Ventana de 60 y de 250 días alrededor de la crisis. La corta reacciona y olvida rápido; la larga se queda arriba y luego cae de escalón en escalón.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-1))

Elegir $m$ es un dilema. Una ventana corta reacciona, pero es ruidosa; una larga es estable, pero tarda en enterarse de un cambio y arrastra fantasmas.

## EWMA: la recursión, el factor λ y su relación con un GARCH integrado

La salida más usada es no cortar el pasado, sino **desvanecerlo**. El **promedio móvil ponderado exponencialmente** (EWMA, *exponentially weighted moving average*) se calcula con una recursión:

**Definición 2.3** (EWMA de la varianza). Para un factor $\lambda\in(0,1)$,

$$
\sigma^2_{t+1}=\lambda\,\sigma^2_t+(1-\lambda)\,r_t^2 .\tag{2.3}
$$

La varianza de mañana es un promedio entre la que se tenía para hoy y lo que hoy se vio. Basta guardar un número: no hace falta conservar la historia. El documento técnico de **RiskMetrics** (J.P. Morgan, 1996) propuso $\lambda=0{,}94$ para datos diarios y $0{,}97$ para mensuales, y esa es la referencia de este curso.

**Proposición 2.4** (EWMA es un promedio con pesos geométricos). Iterando [(2.3)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ewma) desde $\sigma^2_1$,

$$
\sigma^2_{t+1}=(1-\lambda)\sum_{k=0}^{t-1}\lambda^k r_{t-k}^2+\lambda^t\sigma^2_1,
$$

los pesos (incluido el del valor inicial) suman 1, y en una historia infinita la **edad media** del dato es $\lambda/(1-\lambda)$ días.

**Demostración · [Proposición 2.4](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pesos).** La fórmula se prueba por inducción: para $t=1$ es la definición; si vale en $t-1$, al multiplicarla por $\lambda$ y sumar $(1-\lambda)r_t^2$ se obtiene la de $t$. La suma de pesos es $(1-\lambda)\sum_{k=0}^{t-1}\lambda^k+\lambda^t=(1-\lambda^t)+\lambda^t=1$. Con $t\to\infty$ el dato de antigüedad $k$ pesa $(1-\lambda)\lambda^k$ y la edad media es $(1-\lambda)\sum_k k\lambda^k=(1-\lambda)\dfrac{\lambda}{(1-\lambda)^2}=\dfrac{\lambda}{1-\lambda}$. $\blacksquare$

∎

Para $\lambda=0{,}94$ la edad media es de 15,7 días; la de una ventana de 250 días es $(m-1)/2=124{,}5$.

> **Laboratorio interactivo: Mueve λ y mira cómo reacciona la volatilidad estimada a un choque y cuánto tarda en olvidarlo**
>
> Arriba, las acciones de la mesa: EWMA frente a la ventana. Abajo, el experimento de un solo choque en un mercado en calma. **Apuesta antes** de ver la curva. Después lleva λ a 0,97 y a 0,99, y mira qué le pasa a la ventana el día en que el choque sale.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-1

El tiempo en que el exceso de varianza que dejó un choque se reduce a la mitad es la **semivida** (*half-life*). Como el exceso se multiplica por $\lambda$ cada día, la semivida $k$ cumple $\lambda^k=1/2$, es decir, $k=\ln(1/2)/\ln\lambda$: unos **11,2 días** con $\lambda=0{,}94$, 22,8 con $0{,}97$ y 69 con $0{,}99$. EWMA no tiene fantasmas: olvida de forma suave.

*Diagrama: **Dos formas de repartir el peso.** La ventana da el mismo peso a los días de dentro y nada a los de fuera; EWMA baja sin saltos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-2))

### La relación con un GARCH integrado

Si se escribe $r_t=\sigma_tz_t$ con $z_t$ independientes, de media 0 y varianza 1, la recursión [(2.3)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ewma) es el caso particular $\omega=0$, $\alpha_1=1-\lambda$, $\beta_1=\lambda$ del modelo de la sección siguiente. Como $\alpha_1+\beta_1=1$, se dice que es un **GARCH integrado** (IGARCH, *integrated GARCH*). Sirve muy bien para **filtrar** datos reales, pero como **generador** de datos es extraño.

**Proposición 2.5** (el EWMA como modelo se apaga). Sean $z_t$ independientes, con la misma distribución, de media 0 y varianza 1, con $P(z^2\neq1)>0$, y $\sigma^2_{t+1}=\sigma^2_t\,(\lambda+(1-\lambda)z_t^2)$ con $\sigma^2_1>0$. Entonces $\mathbb E[\sigma^2_t]=\sigma^2_1$ para todo $t$, pero $\sigma^2_t\to0$ casi seguramente.

**Demostración · [Proposición 2.5](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-igarch0).** Sea $A_t=\lambda+(1-\lambda)z_t^2>0$. Como $\sigma^2_t=\sigma^2_1\prod_{s<t}A_s$ y los $A_s$ son independientes con $\mathbb E[A_s]=1$, la esperanza es $\sigma^2_1$. Además $\ln\sigma^2_t=\ln\sigma^2_1+\sum_{s<t}\ln A_s$, un paseo al azar. $A_s$ no es constante, así que por la desigualdad de Jensen (estricta) $\mathbb E[\ln A_s]<\ln\mathbb E[A_s]=0$. Por la ley fuerte de los grandes números, $\frac1t\ln\sigma^2_t\to\mathbb E[\ln A]<0$, de modo que $\ln\sigma^2_t\to-\infty$. $\blacksquare$

∎

La media se mantiene porque unas pocas trayectorias rarísimas se hacen enormes, mientras casi todas se hunden. Por eso EWMA es una buena receta para estimar y un mal modelo del mercado.

## El modelo GARCH(1,1): condición de estacionariedad, varianza incondicional y persistencia (demostración); la estacionariedad y los ARMA están en Series de tiempo

Engle propuso en 1982 el modelo **ARCH** (*autoregressive conditional heteroskedasticity*, heterocedasticidad condicional autorregresiva) y Bollerslev lo generalizó en 1986 a **GARCH** (*generalized ARCH*). La idea: la varianza de mañana mezcla un nivel fijo, el choque de hoy y la varianza de hoy. La estacionariedad y los procesos **ARMA** (*autoregressive moving average*, autorregresivos de medias móviles) se estudian en [Series de tiempo](https://aaramirez.github.io/mate-series-de-tiempo/01-nociones-basicas.html).

**Definición 2.6** (GARCH(1,1)). Sea $\varepsilon_t=r_t-\mu$ con $\varepsilon_t=\sigma_tz_t$, donde los $z_t$ son independientes e idénticamente distribuidos, con media 0 y varianza 1, y

$$
\sigma^2_{t+1}=\omega+\alpha_1\varepsilon_t^2+\beta_1\sigma_t^2,\qquad\omega>0,\ \alpha_1,\beta_1\ge0 .\tag{2.4}
$$

*Diagrama: **La recursión.** El choque de hoy entra por $\alpha_1$, la memoria por $\beta_1$, y $\omega$ impide que la varianza se apague.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-3))

La suma $\phi=\alpha_1+\beta_1$ es la **persistencia** (*persistence*): cuánto de un susto sigue vivo al día siguiente, en promedio.

**Teorema 2.7** (estacionariedad y varianza incondicional). El GARCH(1,1) tiene una solución estacionaria con varianza finita si y solo si $\alpha_1+\beta_1<1$, y en ese caso

$$
V=\operatorname{Var}(\varepsilon_t)=\frac{\omega}{1-\alpha_1-\beta_1}.\tag{2.5}
$$

**Demostración · [Teorema 2.7](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-estacionario).** **Necesidad.** Si hay una solución estacionaria con $v=\mathbb E[\sigma^2_t]<\infty$, como $z_t$ es independiente de $\sigma_t$, $\mathbb E[\varepsilon_t^2]=\mathbb E[\sigma^2_t]\,\mathbb E[z_t^2]=v$. Tomando esperanza en [(2.4)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-garch), $v=\omega+(\alpha_1+\beta_1)v$, o sea $v(1-\alpha_1-\beta_1)=\omega>0$. Como $v>0$, debe ser $\alpha_1+\beta_1<1$ y $v=V$.

**Suficiencia.** Como $\varepsilon_t^2=\sigma_t^2z_t^2$, la recursión es $\sigma^2_{t+1}=\omega+(\alpha_1z_t^2+\beta_1)\sigma^2_t$. Al iterarla hacia el pasado sugiere definir

$$
\sigma^2_t=\omega\Bigl(1+\sum_{k\ge1}\prod_{i=1}^{k}(\alpha_1z_{t-i}^2+\beta_1)\Bigr).
$$

Todos los términos son no negativos y, por independencia, la esperanza del producto $k$-ésimo es $(\alpha_1+\beta_1)^k$. Por convergencia monótona, $\mathbb E[\sigma^2_t]=\omega\sum_{k\ge0}\phi^k=V<\infty$, así que la serie es finita casi seguramente y cumple la recursión. Por ser la misma función de los $z$ anteriores para cada $t$, $\sigma_t$ y $\varepsilon_t=\sigma_tz_t$ son estacionarios, con media 0 y varianza $V$, y además $\mathbb E[\varepsilon_t\varepsilon_{t+k}]=\mathbb E[\varepsilon_t\sigma_{t+k}]\,\mathbb E[z_{t+k}]=0$ para $k\ge1$. $\blacksquare$

∎

Los rendimientos no se correlacionan, pero **no son independientes**: sus cuadrados sí se correlacionan, y esa es la agrupación de la volatilidad.

**Proposición 2.8** (los cuadrados siguen un ARMA(1,1)). Con $v_t=\varepsilon_t^2-\sigma_t^2$, que tiene media condicional cero, $\varepsilon^2_{t+1}=\omega+(\alpha_1+\beta_1)\varepsilon^2_t+v_{t+1}-\beta_1v_t$.

**Demostración · [Proposición 2.8](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-arma).** Sustituye $\sigma_t^2=\varepsilon_t^2-v_t$ y $\sigma_{t+1}^2=\varepsilon_{t+1}^2-v_{t+1}$ en [(2.4)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-garch) y despeja. Además $\mathbb E[v_{t+1}\mid\mathcal F_t]=\sigma_{t+1}^2\,\mathbb E[z^2-1]=0$. $\blacksquare$

∎

Así, si además $\mathbb E[\varepsilon_t^4]<\infty$ (para que exista), la autocorrelación de $\varepsilon_t^2$ se desvanece al ritmo $\phi^k$, como en un [ARMA](https://aaramirez.github.io/mate-series-de-tiempo/05-arma.html).

**Proposición 2.9** (el GARCH crea colas pesadas). Si $z_t$ es normal y $(\alpha_1+\beta_1)^2+2\alpha_1^2<1$, la curtosis de $\varepsilon_t$ es

$$
\kappa=3\,\frac{1-(\alpha_1+\beta_1)^2}{1-(\alpha_1+\beta_1)^2-2\alpha_1^2}\ge3 .\tag{2.6}
$$

**Demostración · [Proposición 2.9](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-curtosis).** Sean $v=V$, $s=\mathbb E[\sigma_t^4]$ y $A_t=\alpha_1z_t^2+\beta_1$, con $\mathbb E[A_t]=\phi$ y $\mathbb E[A_t^2]=3\alpha_1^2+2\alpha_1\beta_1+\beta_1^2=\phi^2+2\alpha_1^2$. Primero, $s<\infty$: en la serie $\sigma^2_t=\omega\bigl(1+\sum_{k\ge1}\prod_{i=1}^kA_{t-i}\bigr)$ los factores son independientes, así que la norma $\|Y\|_2=\sqrt{\mathbb E[Y^2]}$ del producto $k$-ésimo es $(\mathbb E[A^2])^{k/2}$. Por la desigualdad de Minkowski y la convergencia monótona, $\|\sigma^2_t\|_2\le\omega\sum_{k\ge0}(\mathbb E[A^2])^{k/2}$, que es finita porque $\mathbb E[A^2]<1$. Ahora, elevando $\sigma^2_{t+1}=\omega+A_t\sigma^2_t$ al cuadrado y tomando esperanzas, $s=\omega^2+2\omega\phi v+(\phi^2+2\alpha_1^2)s$. Como $\omega=(1-\phi)v$, queda $s\,(1-\phi^2-2\alpha_1^2)=\omega^2+2\omega\phi v=v^2(1-\phi^2)$. Por último, $\mathbb E[\varepsilon^4]=\mathbb E[z^4]\,s=3s$ y $\kappa=3s/v^2$. $\blacksquare$

∎

Aunque los choques sean normales, los rendimientos tienen colas más pesadas que la normal.

> **Laboratorio interactivo: Mueve ω, α₁ y β₁ y mira las rachas de volatilidad, la varianza de largo plazo y qué pasa cuando α₁ + β₁ llega a 1**
>
> Arranca con los valores estimados sobre las acciones de la mesa. **Apuesta antes** de poner la suma en 1. Prueba también α₁ grande con β₁ pequeño, y al revés.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-2

Con $\alpha_1+\beta_1=1$ el teorema no da varianza finita, pero eso no significa que la serie explote. Nelson demostró en 1990 que el GARCH(1,1) con $\omega>0$ tiene una solución **estacionaria en sentido estricto** (la misma distribución en todo momento, aunque sin varianza finita) si y solo si $\mathbb E[\ln(\alpha_1z^2+\beta_1)]<0$. Por Jensen, eso se cumple en $\alpha_1+\beta_1=1$ y hasta un poco más allá. Con $\omega=0$, en cambio, la serie se apaga, como en [Proposición 2.5](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-igarch0).

## Estimación por cuasi máxima verosimilitud con errores normales y t

Hay que estimar $\mu,\omega,\alpha_1,\beta_1$. Se usa la [máxima verosimilitud](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html): para cada valor de los parámetros se **filtra** la serie, es decir, se calcula $\sigma^2_t$ día por día, y se suma la log-densidad de cada rendimiento. Con choques normales,

$$
\ell(\theta)=-\frac12\sum_{t=1}^{n}\Bigl[\ln(2\pi)+\ln\sigma^2_t(\theta)+\frac{\varepsilon_t^2(\theta)}{\sigma^2_t(\theta)}\Bigr].\tag{2.7}
$$

Si los choques no son normales y aun así se maximiza [(2.7)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ll), se habla de **cuasi máxima verosimilitud** (QMLE, *quasi-maximum likelihood*). Sigue siendo útil, y la razón es esta.

**Proposición 2.10** (la cuasi verosimilitud normal apunta a la varianza correcta). Si $\mathbb E[\varepsilon\mid\mathcal F]=0$ y $\mathbb E[\varepsilon^2\mid\mathcal F]=\sigma^2>0$, la función $g(h)=\mathbb E\bigl[-\ln h-\varepsilon^2/h\mid\mathcal F\bigr]$, con $h>0$ conocido con la información de $\mathcal F$, se maximiza en $h=\sigma^2$, sea cual sea la distribución de $\varepsilon$.

**Demostración · [Proposición 2.10](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-qmle).** $g(h)=-\ln h-\sigma^2/h$ y $g'(h)=(\sigma^2-h)/h^2$, positiva si $h<\sigma^2$ y negativa si $h>\sigma^2$. El máximo está en $h=\sigma^2$. $\blacksquare$

∎

Bollerslev y Wooldridge mostraron en 1992 que, si la media y la varianza condicionales están bien especificadas, la cuasi máxima verosimilitud es consistente bajo condiciones de regularidad, aunque haya que usar **errores estándar robustos**; el resultado se cita, no se prueba aquí.

Los rendimientos financieros suelen tener choques más extremos que los normales. La alternativa es la **t de Student** con $\nu>2$ grados de libertad, reescalada a varianza 1, $z=\sqrt{(\nu-2)/\nu}\,T_\nu$. Entonces $\nu$ se estima junto con lo demás y entra la densidad $f(\varepsilon_t)=f_\nu\bigl(\varepsilon_t/(\sigma_tq)\bigr)/(\sigma_tq)$, con $q=\sqrt{(\nu-2)/\nu}$.

*Diagrama: **Cómo se estima un GARCH.** Datos, distribución del choque, filtrado, maximización y revisión de los residuos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-4))

> **Laboratorio interactivo: Mueve α₁ y β₁ sobre una serie simulada y mira la superficie de la log-verosimilitud y su máximo**
>
> La serie se simula con $\omega=0{,}03$, $\alpha_1=0{,}09$ y $\beta_1=0{,}88$. Para dibujarla en dos dimensiones, $\omega$ se fija en cada punto para que la varianza de largo plazo sea la de la muestra (*variance targeting*). **Apuesta antes** qué forma tiene la zona buena, y luego compara 250 con 2 000 días.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-3

Sobre los 2 000 rendimientos de las acciones de la mesa (en porcentaje) la estimación da:

| Modelo | μ | ω | α₁ | β₁ | ν | log-verosimilitud | α₁+β₁ | σ de largo plazo |
|---|---|---|---|---|---|---|---|---|
| GARCH normal | 0,040 | 0,036 | 0,095 | 0,886 |  | −3 151,09 | 0,9805 | 1,349 % |
| GARCH t | 0,032 | 0,037 | 0,086 | 0,894 | 6,1 | −3 109,53 | 0,9797 | 1,344 % |

La t gana 41,6 unidades de log-verosimilitud con un solo parámetro más: los choques de estos datos tienen colas pesadas. La persistencia, $\alpha_1+\beta_1$, queda cerca de 0,98.

*Diagrama: **La verosimilitud de la mesa.** Las curvas de nivel son elipses estrechas en diagonal: los datos fijan bien la suma $\alpha_1+\beta_1$ y bastante peor cómo se reparte.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-5))

Estimar no basta: hay que **revisar**. Si el modelo es bueno, los **residuos estandarizados** $\hat z_t=\hat\varepsilon_t/\hat\sigma_t$ deben parecer independientes y con la distribución supuesta.

*Diagrama: **¿Normales o t?** Los residuos de la mesa contra los cuantiles de cada modelo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-6))

La curtosis de los rendimientos es 11,0 (una normal tiene 3); la de los residuos del GARCH t baja a 4,5. La volatilidad cambiante explica buena parte de las colas; el resto lo ponen los choques. La autocorrelación de los cuadrados cae de 0,20 a 0,03.

*Diagrama: **Las rachas antes y después.** La banda marca el ruido esperable en una serie independiente.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-7))

## Pronóstico de la varianza a h días y la estructura temporal de la volatilidad

Un banco no solo pregunta por mañana. Para un horizonte de diez días hace falta la varianza esperada de cada uno de ellos.

> **Laboratorio interactivo: Elige el horizonte y mira la volatilidad pronosticada volver a su nivel de largo plazo a la velocidad que fija α₁ + β₁**
>
> Usa el GARCH t de la mesa, con su largo plazo de 1,344 %. **Apuesta antes** de ver la curva y compara después una partida tras un choque con otra en calma.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-4

**Teorema 2.11** (pronóstico a h días). Si $\phi=\alpha_1+\beta_1<1$ y $V$ es la varianza de [(2.5)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-V), para todo $h\ge1$

$$
\mathbb E\bigl[\sigma^2_{t+h}\mid\mathcal F_t\bigr]=V+\phi^{\,h-1}\bigl(\sigma^2_{t+1}-V\bigr).\tag{2.8}
$$

**Demostración · [Teorema 2.11](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pronostico).** Por inducción en $h$. Con $h=1$ es inmediato, pues $\sigma^2_{t+1}$ se conoce en $t$. Para $h\ge2$, $\sigma^2_{t+h}=\omega+(\alpha_1z^2_{t+h-1}+\beta_1)\sigma^2_{t+h-1}$, y $z_{t+h-1}$ es independiente de $\sigma_{t+h-1}$ y de $\mathcal F_t$, así que

$$
\mathbb E[\sigma^2_{t+h}\mid\mathcal F_t]=\omega+\phi\,\mathbb E[\sigma^2_{t+h-1}\mid\mathcal F_t].
$$

Como $\omega=(1-\phi)V$, restando $V$ queda $\mathbb E[\sigma^2_{t+h}\mid\mathcal F_t]-V=\phi\,\bigl(\mathbb E[\sigma^2_{t+h-1}\mid\mathcal F_t]-V\bigr)$, y la hipótesis de inducción completa la prueba. $\blacksquare$

∎

**Corolario 2.12** (la varianza de h días). Si además $\mu=0$, la varianza de la suma $r_{t+1}+\dots+r_{t+h}$ condicional a $\mathcal F_t$ es

$$
\sum_{k=1}^{h}\mathbb E[\sigma^2_{t+k}\mid\mathcal F_t]=hV+(\sigma^2_{t+1}-V)\,\frac{1-\phi^h}{1-\phi}.\tag{2.9}
$$

**Demostración · [Corolario 2.12](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-acumulada).** Para $i<j$, $\mathbb E[\varepsilon_{t+i}\varepsilon_{t+j}\mid\mathcal F_t]=\mathbb E[\varepsilon_{t+i}\sigma_{t+j}\mid\mathcal F_t]\,\mathbb E[z_{t+j}]=0$, de modo que la varianza de la suma es la suma de las varianzas. Sumando [(2.8)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-pron) desde $h=1$ queda la serie geométrica. $\blacksquare$

∎

La curva de la volatilidad según el horizonte es la **estructura temporal de la volatilidad** (*volatility term structure*). Baja si hoy hay más agitación que de costumbre y sube si hay calma. En EWMA ($\omega=0$, $\phi=1$) es **plana**: todos los días se pronostican igual que mañana. Para la **volatilidad** acumulada, la regla de la raíz del tiempo, que multiplica por $\sqrt h$, solo es exacta en ese caso o cuando $\sigma^2_{t+1}=V$. Para el VaR no basta, porque la suma de varios días no tiene la misma forma de distribución que un día; el [cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) la pone a prueba.

*Diagrama: **Tres partidas, un destino.** Cuanto más lejos del largo plazo se empieza, más se tarda en llegar.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-8))

Al cierre de la muestra el GARCH t pronostica 1,307 % para mañana y 1,313 % para el día 10: casi plano, porque ya está cerca del largo plazo. La volatilidad acumulada a 10 días es 4,143 %, frente a 4,010 % de EWMA, que parte de su propio 1,268 %.

### Práctica (en la terminal): Estima un GARCH(1,1) con errores t con `arch` (o `rugarch` en R) y compara su pronóstico con el de EWMA

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El guion descarga los precios del S&P 500 del servicio de gráficos de Yahoo; si falla, usa las acciones de la mesa, por eso hace falta `rf.py`.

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

1. Guarda este programa como `garch_pronostico.py`.

```
"""Cap. 2: GARCH(1,1) con errores t frente a EWMA(0,94), pronóstico a diez días. Uso: python garch_pronostico.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from arch import arch_model

URL = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=5y&interval=1d"

def rendimientos():
    """Rendimientos log diarios del S&P 500 en %; si la descarga falla, las acciones de la mesa."""
    try:
        pedido = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        d = json.load(urllib.request.urlopen(pedido, timeout=30))["chart"]["result"][0]
        precios = pd.Series(d["indicators"]["quote"][0]["close"],
                            index=pd.to_datetime(d["timestamp"], unit="s").date).dropna()
        return 100 * np.log(precios).diff().dropna(), "S&P 500"
    except Exception as e:
        import rf
        print("No se pudo descargar (", type(e).__name__, "): uso las acciones de la mesa, rf.mercado()")
        return 100 * rf.mercado()["acciones"], "acciones de la mesa (simuladas)"

r, nombre = rendimientos()
print(f"{nombre}: {len(r)} rendimientos, hasta {r.index[-1]}")

res = arch_model(r, mean="Constant", vol="GARCH", p=1, q=1, dist="t").fit(disp="off")
mu, om, a, b, nu = res.params
print(f"omega={om:.4f}  alfa1={a:.4f}  beta1={b:.4f}  nu={nu:.2f}")
largo = np.sqrt(om / (1 - a - b))
print(f"persistencia {a + b:.4f}; volatilidad diaria de largo plazo {largo:.3f} %")

H = 250
garch = np.sqrt(res.forecast(horizon=H, reindex=False).variance.values[-1])

# EWMA con lambda = 0,94: la varianza de mañana; el pronóstico es plano
h = r.iloc[0] ** 2
for x in r:
    h = 0.94 * h + 0.06 * x * x
ewma = np.sqrt(h)

for d in (1, 5, 10):
    print(f"día {d:3d}: GARCH {garch[d - 1]:.3f} %   EWMA {ewma:.3f} %")
print(f"volatilidad acumulada a 10 días: GARCH {np.sqrt((garch[:10] ** 2).sum()):.3f} %"
      f"   EWMA {np.sqrt(10) * ewma:.3f} %")
print(f"día 250: GARCH {garch[-1]:.3f} %   EWMA {ewma:.3f} %")

dias = np.arange(1, H + 1)
plt.plot(dias, garch, label="GARCH(1,1) t")
plt.axhline(ewma, linestyle="--", color="C1", label="EWMA 0,94")
plt.axhline(largo, linestyle=":", color="C2", label="largo plazo")
plt.xlabel("días hacia delante")
plt.ylabel("volatilidad diaria (%)")
plt.title(nombre)
plt.legend()
plt.savefig("pronostico.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python garch_pronostico.py

# macOS y Linux
python3 garch_pronostico.py
```

3. Quien prefiera R puede instalar el paquete con `install.packages("rugarch")` y correr este guion sobre las acciones de la mesa. En webR no funciona (falta un paquete del que depende), así que necesita R instalado; este guion no se probó al escribir el capítulo.

```
library(rugarch)
url <- "https://aaramirez.github.io/mate-riesgo-financiero/datos/mercado.csv"
r <- 100 * read.csv(url)$acciones
spec <- ugarchspec(variance.model = list(model = "sGARCH", garchOrder = c(1, 1)),
                   mean.model = list(armaOrder = c(0, 0)), distribution.model = "std")
fit <- ugarchfit(spec, r)
print(round(coef(fit), 4))
f <- ugarchforecast(fit, n.ahead = 10)
h <- r[1]^2
for (x in r) h <- 0.94 * h + 0.06 * x^2
cat("largo plazo:", round(sqrt(uncvariance(fit)), 3), "%\n")
cat("GARCH días 1 y 10:", round(as.numeric(sigma(f))[c(1, 10)], 3), "%\n")
cat("EWMA 0,94:", round(sqrt(h), 3), "%\n")
```

**Qué observar:** GARCH vuelve hacia su varianza de largo plazo y EWMA se queda en el último valor. Con los cinco años que terminan el 24 de diciembre de 2026, la persistencia es 0,983 y el largo plazo 1,205 % al día; GARCH pronostica 1,352 % para mañana, 1,331 % a diez días y 1,207 % a 250, mientras EWMA repite 1,478 %. Tus cifras cambiarán con la fecha. Cambia `range=5y` por `range=10y`: la persistencia sube a 0,999 y el largo plazo se dispara (cerca de 3,9 %). Cuando $\alpha_1+\beta_1$ se acerca a 1, $V=\omega/(1-\alpha_1-\beta_1)$ es casi imposible de estimar.

## Asimetría: el efecto apalancamiento y GJR-GARCH

En las acciones una caída suele subir la volatilidad más que una subida del mismo tamaño. Se llama **efecto apalancamiento** (*leverage effect*): una explicación es que, al bajar el precio, la empresa queda más endeudada en relación con su valor, y por eso más arriesgada (hay otras). El GARCH simétrico no puede verlo, porque usa $\varepsilon_t^2$. Glosten, Jagannathan y Runkle propusieron en 1993 sumar un término solo cuando el choque es negativo: el **GJR-GARCH** (*Glosten-Jagannathan-Runkle GARCH*, por las iniciales de sus autores), o **GJR** (las mismas iniciales) para abreviar.

**Definición 2.13** (GJR-GARCH(1,1))

$$
\sigma^2_{t+1}=\omega+\bigl(\alpha_1+\gamma\,\mathbf 1\{\varepsilon_t<0\}\bigr)\varepsilon_t^2+\beta_1\sigma^2_t,\tag{2.10}
$$

con $\omega>0$ y $\alpha_1,\gamma,\beta_1\ge0$.

La curva de $\sigma_{t+1}$ en función del rendimiento de hoy es la **curva de impacto de la noticia** (*news impact curve*).

**Proposición 2.14** (estacionariedad del GJR). Si $z_t$ es simétrico, hay varianza incondicional finita si y solo si $\alpha_1+\gamma/2+\beta_1<1$, y vale $\omega/(1-\alpha_1-\gamma/2-\beta_1)$.

**Demostración · [Proposición 2.14](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-gjrest).** La recursión es $\sigma^2_{t+1}=\omega+A_t\sigma^2_t$ con $A_t=\alpha_1z_t^2+\gamma z_t^2\mathbf 1\{z_t<0\}+\beta_1$. Por simetría, $\mathbb E[z^2\mathbf 1\{z<0\}]=\mathbb E[z^2\mathbf 1\{z>0\}]$, y los dos suman $\mathbb E[z^2]=1$ (el punto $z=0$ no aporta), así que cada uno vale $1/2$ y $\mathbb E[A_t]=\alpha_1+\gamma/2+\beta_1$. El resto es la prueba de [Teorema 2.7](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-estacionario) con ese valor en lugar de $\phi$. $\blacksquare$

∎

> **Laboratorio interactivo: Compara la respuesta de GARCH y de GJR-GARCH a una caída y a una subida del mismo tamaño**
>
> Los dos modelos usan los parámetros estimados con errores t sobre las acciones de la mesa. **Apuesta antes** qué pasa con una subida.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-5

| Modelo (errores t) | ω | α₁ | γ | β₁ | ν | log-verosimilitud | persistencia | σ de largo plazo |
|---|---|---|---|---|---|---|---|---|
| GARCH | 0,037 | 0,086 |  | 0,894 | 6,1 | −3 109,53 | 0,9797 | 1,344 % |
| GJR-GARCH | 0,035 | 0,044 | 0,075 | 0,900 | 6,2 | −3 104,71 | 0,9812 | 1,361 % |

Con el GJR una caída pesa $\alpha_1+\gamma=0{,}119$ y una subida solo $\alpha_1=0{,}044$. Como los dos modelos están anidados, se comparan con la [razón de verosimilitudes](https://aaramirez.github.io/mate-inferencia/08-razon-de-verosimilitudes.html): $2(\ell_{\text{GJR}}-\ell_{\text{G}})=9{,}6$. Como la definición exige $\gamma\ge0$, la hipótesis $\gamma=0$ está en el borde y la distribución de referencia no es la $\chi^2_1$ sino la mezcla $\tfrac12\chi^2_0+\tfrac12\chi^2_1$: el valor p es cerca de 0,001 (con la $\chi^2_1$ saldría 0,002, un valor conservador). La asimetría es real en estos datos. Aquí se puede decir por qué: la serie se **simuló** con un GJR de $\alpha_1=0{,}03$, $\gamma=0{,}09$ y $\beta_1=0{,}90$, con una crisis sembrada aparte, y la estimación recupera algo parecido.

*Diagrama: **La curva de impacto de la noticia.** Desde una volatilidad de 1,344 %, el GJR castiga más las caídas y menos las subidas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-9))

## Covarianzas condicionales: EWMA multivariante, DCC y la condición de matriz definida positiva

La cartera tiene varios factores, y lo que importa es su matriz de covarianzas $\Sigma_t$. La versión multivariante de EWMA es la más simple:

$$
\Sigma_{t+1}=\lambda\,\Sigma_t+(1-\lambda)\,\mathbf r_t\mathbf r_t^\top .\tag{2.11}
$$

Toda matriz de covarianzas debe ser **definida positiva** (*positive definite*): $w^\top\Sigma w>0$ para todo $w\neq0$. Si no, habría una cartera con varianza negativa.

**Proposición 2.15** (el EWMA multivariante conserva la definida positividad). Si $\Sigma_1$ es definida positiva y $\lambda\in(0,1)$, todas las $\Sigma_t$ de [(2.11)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-mewma) lo son.

**Demostración · [Proposición 2.15](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pd).** Por inducción: para $w\ne0$, $w^\top\Sigma_{t+1}w=\lambda\,w^\top\Sigma_tw+(1-\lambda)(w^\top\mathbf r_t)^2\ge\lambda\,w^\top\Sigma_tw>0$. $\blacksquare$

∎

El mismo $\lambda$ para todas las entradas es esencial. Si cada entrada usa su propio factor (porque se estima cada varianza y cada covarianza por separado), la garantía se pierde. Con $\Sigma_t=\begin{pmatrix}1&0{,}9\\0{,}9&1\end{pmatrix}$, un día sin movimiento, $\lambda=0{,}5$ en las varianzas y $\lambda=0{,}99$ en la covarianza dan $\begin{pmatrix}0{,}5&0{,}891\\0{,}891&0{,}5\end{pmatrix}$, con autovalores $-0{,}391$ y $1{,}391$: no es una covarianza. El [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html) muestra cómo reparar una matriz así.

El modelo de **correlación condicional dinámica** (DCC, *dynamic conditional correlation*), de Engle (2002), separa volatilidades y correlaciones.

**Definición 2.16** (DCC(1,1)). Con $D_t$ la diagonal de las volatilidades de un GARCH por serie y $\mathbf z_t=D_t^{-1}\boldsymbol\varepsilon_t$, sea $\bar Q$ la correlación muestral de los $\mathbf z_t$ y, con $a,b\ge0$ y $a+b<1$,

$$
Q_{t+1}=(1-a-b)\,\bar Q+a\,\mathbf z_t\mathbf z_t^\top+b\,Q_t,\qquad Q_1=\bar Q,\tag{2.12}
$$

$$
R_t=\operatorname{diag}(Q_t)^{-1/2}\,Q_t\,\operatorname{diag}(Q_t)^{-1/2},\qquad\Sigma_t=D_tR_tD_t .
$$

**Proposición 2.17** (el DCC es definido positivo). Si $\bar Q$ es definida positiva y las volatilidades son positivas, $\Sigma_t$ es definida positiva y $R_t$ tiene unos en la diagonal.

**Demostración · [Proposición 2.17](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-dccpd).** $Q_1=\bar Q$ es definida positiva. Si $Q_t$ lo es, $w^\top Q_{t+1}w=(1-a-b)\,w^\top\bar Qw+a(w^\top\mathbf z_t)^2+b\,w^\top Q_tw>0$, porque el primer término es positivo y los otros dos no son negativos. Por tanto $\operatorname{diag}(Q_t)$ es positiva, y con $E=\operatorname{diag}(Q_t)^{-1/2}$ invertible, $w^\top R_tw=(Ew)^\top Q_t(Ew)>0$; su entrada $ii$ es $Q_{ii}/Q_{ii}=1$. Lo mismo con $D_t$ da $\Sigma_t$. $\blacksquare$

∎

El DCC se estima en dos pasos: primero los GARCH y después $a$ y $b$ sobre los residuos.

*Diagrama: **El DCC.** Volatilidades por un lado, correlaciones por otro, y al final se vuelven a juntar.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-10))

> **Laboratorio interactivo: Mira la correlación EWMA entre dos índices subir en las crisis de 2008 y 2020**
>
> Son rendimientos semanales reales de Estados Unidos y Europa. **Apuesta antes** y avanza después hasta 2009 y 2020. Prueba con otro λ.
>
> Rendimientos semanales reales, 2000-2024. Fuente: biblioteca de datos de Kenneth R. French.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-6

La correlación EWMA pasa de 0,795 al final de 2006 a un máximo de 0,953 en 2008-2009, baja a 0,756 al final de 2019 y vuelve a 0,952 en 2020; su mínimo, 0,309, es del final de 2017. Un DCC estimado sobre las mismas series ($a=0{,}015$, $b=0{,}959$) da una curva mucho más suave: su máximo es 0,806 en 2008-2009 y 0,854 en 2020. Los dos son «la» correlación de cada semana según un modelo distinto: la elección importa, y el [cap. 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html) enseña a ponerla a prueba con las pérdidas.

> **En la práctica.** EWMA está en muchos sistemas de riesgo por su sencillez: un número guardado por factor. GARCH se estima en Python con `arch`, en R con `rugarch`, y con las funciones de series de tiempo de las plataformas comerciales de riesgo de mercado; el DCC, en R con `rmgarch`. Las covarianzas condicionales alimentan el VaR paramétrico ([cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html)) y la simulación histórica filtrada ([cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html)). La volatilidad medida con datos de alta frecuencia y la implícita en las opciones se ven en el [cap. 19](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html).

## Ejercicios

**Ejercicio 2.1** ★☆☆. Calcula la semivida y la edad media de EWMA con $\lambda=0{,}97$.

**Pista.** Semivida $\ln(1/2)/\ln\lambda$; edad media $\lambda/(1-\lambda)$.

**Solución.** Semivida $=0{,}6931/0{,}03046=22{,}8$ días; edad media $=0{,}97/0{,}03=32{,}3$ días.

**Ejercicio 2.2** ★☆☆. Con el GARCH t de la mesa ($\omega=0{,}03671$, $\alpha_1=0{,}08613$, $\beta_1=0{,}89357$, en %²), calcula la persistencia y la volatilidad de largo plazo.

**Pista.** Usa [(2.5)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-V).

**Solución.** $\phi=0{,}9797$, $V=0{,}03671/0{,}0203=1{,}808$, y $\sqrt V=1{,}344\,\%$.

**Ejercicio 2.3** ★☆☆. Con $\sigma^2_{t+1}=4$ (%²), $V=1{,}808$ y $\phi=0{,}9797$, ¿cuánto es la volatilidad pronosticada para el día 20?

**Pista.** $h=20$ en [(2.8)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-pron).

**Solución.** $\phi^{19}=0{,}677$, así que la varianza es $1{,}808+0{,}677\cdot2{,}192=3{,}29$ y la volatilidad $1{,}81\,\%$.

**Ejercicio 2.4** ★★☆. Con la volatilidad de mañana 1,307 % y $V=1{,}8074$, $\phi=0{,}97969$, comprueba la volatilidad acumulada a 10 días del texto y compárala con $\sqrt{10}\cdot1{,}307$.

**Pista.** Usa [(2.9)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-acum).

**Solución.** $\sigma^2_{t+1}-V=1{,}7075-1{,}8074=-0{,}0999$ y $(1-\phi^{10})/(1-\phi)=9{,}13$. La varianza de 10 días es $18{,}074-0{,}0999\cdot9{,}13=17{,}16$, con raíz 4,14 %. La regla de la raíz da $4{,}13$: casi igual, porque se parte cerca de $V$.

**Ejercicio 2.5** ★★☆. Demuestra que si $0\le\beta_1<1$, el GARCH(1,1) cumple $\sigma^2_{t+1}=\dfrac{\omega}{1-\beta_1}+\alpha_1\sum_{k\ge0}\beta_1^k\varepsilon^2_{t-k}$, suponiendo que $\beta_1^n\sigma^2_{t-n}\to0$. ¿Qué peso tiene cada cuadrado pasado?

**Pista.** Sustituye $\sigma^2_t$ por su propia recursión $n$ veces.

**Solución.** Iterando $n$ veces, $\sigma^2_{t+1}=\omega(1+\beta_1+\dots+\beta_1^{n-1})+\alpha_1\sum_{k<n}\beta_1^k\varepsilon^2_{t-k}+\beta_1^n\sigma^2_{t-n+1}$. Al tender $n$ a infinito queda la fórmula. El cuadrado de hace $k$ días pesa $\alpha_1\beta_1^k$: como en EWMA, pesos geométricos, más un nivel fijo.

**Ejercicio 2.6** ★★☆. Calcula la curtosis que [(2.6)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-curtosis) da al GARCH normal de la mesa ($\alpha_1=0{,}09492$, $\beta_1=0{,}88558$) y compárala con la muestral, 11,0.

**Pista.** Verifica antes la condición.

**Solución.** $\phi^2+2\alpha_1^2=0{,}9614+0{,}0180=0{,}979<1$, y $\kappa=3(1-0{,}9614)/(1-0{,}9794)\approx5{,}6$. El modelo con choques normales explica colas pesadas, pero no tanto como las observadas: los choques también las tienen.

**Ejercicio 2.7** ★★★. Sea $\alpha_1+\beta_1=1$ con $\alpha_1>0$ y $P(z^2\ne1)>0$. Demuestra que $\mathbb E[\ln(\alpha_1z^2+\beta_1)]<0$ e interpreta el resultado.

**Pista.** Jensen con el logaritmo, que es estrictamente cóncavo.

**Solución.** Sea $A=\alpha_1z^2+\beta_1$, con $\mathbb E[A]=1$ y no constante. Por Jensen estricta, $\mathbb E[\ln A]<\ln\mathbb E[A]=0$. Por el criterio de Nelson, con $\omega>0$ el proceso es estrictamente estacionario aunque su varianza sea infinita.

**Ejercicio 2.8** ★★★. Con un GJR y $z$ simétrico, demuestra que $\mathbb E[\sigma^2_{t+h}\mid\mathcal F_t]=V+\psi^{h-1}(\sigma^2_{t+1}-V)$ con $\psi=\alpha_1+\gamma/2+\beta_1<1$.

**Pista.** Repite [Teorema 2.11](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pronostico) con $\mathbb E[A_t]=\psi$.

**Solución.** Como $\sigma^2_{t+h}=\omega+A_{t+h-1}\sigma^2_{t+h-1}$ y $A_{t+h-1}$ es independiente de $\sigma_{t+h-1}$ y de $\mathcal F_t$, con $\mathbb E[A]=\psi$ (prueba de [Proposición 2.14](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-gjrest)), la esperanza cumple $m_h=\omega+\psi m_{h-1}$. Con $\omega=(1-\psi)V$, $m_h-V=\psi(m_{h-1}-V)$ e $m_1=\sigma^2_{t+1}$.

## Con la IA

### Prompt para la IA: Otro pronóstico

```
Tengo un GARCH(1,1) con omega 0,02, alfa 0,05 y beta 0,93 (en %²) y la varianza de mañana es 3. Ayúdame a calcular la varianza pronosticada a 5 y 30 días, paso a paso, y comprueba cada cifra con la fórmula cerrada antes de darla.
```

### Prompt para la IA: Revisar mi estimación

```
Te pego la salida de un ajuste GARCH con errores t. Dime si la persistencia, los grados de libertad y los residuos sugieren algún problema, qué supuesto habría que revisar y cómo comprobarlo en Python con arch.
```

## La idea clave

EWMA lo hace con un solo número y olvida de forma suave. GARCH añade un nivel de largo plazo al que la volatilidad vuelve, a la velocidad $\alpha_1+\beta_1$; el GJR distingue caídas de subidas, y las versiones multivariantes hacen lo mismo con las correlaciones, sin dejar de producir matrices válidas.

*La volatilidad de mañana se estima mejor con la de hoy que con el promedio de los últimos años.*

## Pruébate

### Pruébate

- **¿Por qué una ventana móvil puede bajar la volatilidad en un día en que no pasó nada?**
  Respuesta: Porque sale de la ventana un día agitado de hace $m$ días y el promedio cae de golpe.
- **¿Qué parámetros convierten un GARCH(1,1) en EWMA?**
  Respuesta: $\omega=0$, $\alpha_1=1-\lambda$ y $\beta_1=\lambda$.
- **Con $\alpha_1+\beta_1=0{,}95$, ¿la volatilidad vuelve al largo plazo antes o después que con 0,99?**
  Respuesta: Antes: el exceso de varianza esperado se reduce a la mitad en unos 13,5 días, frente a unos 69.
- **¿Qué muestra la autocorrelación de los cuadrados de los residuos si el modelo es bueno?**
  Respuesta: Casi nada: queda dentro de la banda de ruido, sin rachas sin explicar.
- **¿Por qué es peligroso usar un factor distinto en cada entrada de la covarianza?**
  Respuesta: La matriz puede dejar de ser definida positiva y dar carteras con varianza negativa.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué hace el método de Nelder-Mead, que se usa a menudo para maximizar una verosimilitud sin derivadas?
   Pista: busca «método del simplex de descenso».
2. ¿Cómo se calculan los errores estándar robustos de Bollerslev y Wooldridge?
   Pista: el estimador «sándwich».
3. ¿Qué contrasta la prueba de Ljung-Box aplicada a los cuadrados de los residuos?
   Pista: autocorrelaciones acumuladas.
4. ¿Por qué los precios de cierre «ajustados» de una acción difieren de los publicados el mismo día?
   Pista: dividendos y divisiones de acciones.
5. ¿Qué otras variantes de GARCH usan el logaritmo de la varianza y qué ganan con ello?
   Pista: EGARCH, de Nelson.

## Para saber más

### Para saber más

- [Engle (1982), el modelo ARCH](https://doi.org/10.2307/1912773) · el artículo original, en Econometrica.
- [Bollerslev (1986), el modelo GARCH](https://doi.org/10.1016/0304-4076%2886%2990063-1) · la generalización, en Journal of Econometrics.
- [Documento técnico de RiskMetrics](https://www.msci.com/documents/10199/5915b101-4206-4ba0-aee2-3449d5c7e95a) · el EWMA de la industria, cuarta edición (1996).
- [Premio de Ciencias Económicas 2003: nota de prensa](https://www.nobelprize.org/prizes/economic-sciences/2003/press-release/) · el premio a Engle por los modelos ARCH.
- [Documentación de arch](https://arch.readthedocs.io/en/stable/univariate/introduction.html) · modelos de volatilidad univariante en Python.
- [El paquete rugarch](https://cran.r-project.org/package=rugarch) · GARCH univariante en R, en CRAN (Comprehensive R Archive Network), el repositorio de paquetes.
- [El paquete rmgarch](https://cran.r-project.org/package=rmgarch) · GARCH multivariante, incluido el DCC.
- [V-Lab de la Universidad de Nueva York](https://vlab.stern.nyu.edu/) · volatilidades y correlaciones estimadas a diario con modelos GARCH.
