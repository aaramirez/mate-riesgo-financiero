---
titulo: "Expected shortfall: estimación, error y horizonte"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 05 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Expected shortfall: estimación, error y horizonte

*Fausto Arismendi, director de riesgos de Banco Ejemplo, ya tiene un VaR de la mesa y pregunta qué pasa cuando se supera. El capítulo responde con el *expected shortfall* al 97,5 %: lo calcula en forma cerrada, lo estima con datos, mide su error, lo reparte entre posiciones, lo alarga a horizontes de liquidez y muestra por qué no se puede comprobar como un VaR.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html.

El material de Matemática está en proceso de curado: puede tener errores.

El VaR al 99 % de la mesa dice cuánto se pierde en el peor día de cada cien, pero nada de lo que ocurre ese día. Dos carteras con el mismo VaR pueden tener colas muy distintas: una pierde poco más cuando se pasa, otra pierde diez veces más. El ***expected shortfall*** (**ES**, déficit esperado) es el promedio de lo que ocurre más allá, y es la medida que el Comité de Basilea adoptó para el riesgo de mercado en su método de modelos internos.

**Observación 5.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio mediano, con 2 000 millones de dólares de activos; montos en millones de dólares (M). **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería: un fondo de acciones de 40 M, 20 M en euros, un bono de 50 M y 0,6 millones de opciones de compra vendidas. La pérdida $L$ es positiva cuando se pierde. Los datos son simulados.

> **Imagínalo así.** Un parte de incendios que solo dijera «en el 99 % de los años el daño no pasó de 100» no sirve para dimensionar la reserva: falta saber si el año que se pasa se quema una casa o el barrio entero. El VaR es el umbral; el ES es el daño medio cuando se cruza.

## El ES como integral del cuantil (la definición y la coherencia están en Teoría del riesgo, cap. 19)

La definición y la demostración de que el ES es **coherente** están en [Teoría del riesgo, cap. 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html). Allí el nivel se llama $p$; aquí es $\alpha$. Con $q_u=\operatorname{VaR}_u(L)$ el cuantil de nivel $u$:

**Definición 5.2** (expected shortfall). Para $E|L|<\infty$ y $\alpha\in(0,1)$,

$$
\operatorname{ES}_\alpha(L)=\frac{1}{1-\alpha}\int_\alpha^1 q_u\,du .\tag{5.1}
$$

Es un promedio de cuantiles, todos los de la cola, con el mismo peso. Lo que sigue lo convierte en una esperanza, que es lo que se puede simular.

**Teorema 5.3** (el ES como umbral más exceso medio). Sea $q=q_\alpha$. Entonces

$$
\operatorname{ES}_\alpha(L)=q+\frac{E[(L-q)^+]}{1-\alpha},\tag{5.2}
$$

y, si la distribución de $L$ es continua, $\operatorname{ES}_\alpha=E[L\mid L>q]$. Además, $\operatorname{ES}_\alpha\ge q_\alpha$ y, donde $q_\alpha$ es continuo en $\alpha$,

$$
\frac{d\,\operatorname{ES}_\alpha}{d\alpha}=\frac{\operatorname{ES}_\alpha-q_\alpha}{1-\alpha}\ge0 .\tag{5.3}
$$

**Demostración · [Teorema 5.3](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-integral).** Sea $U$ uniforme en $(0,1)$: la variable $q_U$ tiene la distribución de $L$, así que $E[(L-q)^+]=\int_0^1(q_u-q)^+du$. Como $q_u$ es no decreciente, $(q_u-q)^+=0$ para $u\le\alpha$ y $(q_u-q)^+=q_u-q$ para $u>\alpha$. Luego $E[(L-q)^+]=\int_\alpha^1 q_u\,du-(1-\alpha)q$; al dividir por $1-\alpha$ y sumar $q$ sale [(5.2)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-exceso). Si la distribución es continua, $P(L>q)=1-\alpha$ y $E[(L-q)^+]=(1-\alpha)\,(E[L\mid L>q]-q)$, que da la segunda fórmula. La desigualdad $\operatorname{ES}_\alpha\ge q_\alpha$ es inmediata porque $E[(L-q)^+]\ge0$. Para la derivada, se escribe $(1-\alpha)\operatorname{ES}_\alpha=\int_\alpha^1q_u\,du$ y se deriva: $-\operatorname{ES}_\alpha+(1-\alpha)\operatorname{ES}'_\alpha=-q_\alpha$. $\blacksquare$

∎

En las 2 000 pérdidas de la mesa (con la posición de hoy), el VaR 97,5 % es 0,690 M y el ES 97,5 % es 1,047 M.

*Diagrama: **El ES es una altura media.** La curva es el cuantil $q_u$ de las pérdidas de la mesa. El VaR es su altura en 0,975; el ES, la altura media de ahí a 1.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-1))

> **Laboratorio interactivo: VaR frente a ES: arrastra la cola de la distribución de pérdidas y mira cómo el VaR casi no se mueve y el ES sí**
>
> La curva es la pérdida delta-normal de la mesa; el punto rojo es un desastre que ocurre con probabilidad pequeña y que se puede arrastrar (el VaR es al 99 % y el ES al 97,5 %: a niveles distintos, uno puede quedar por encima del otro). **Antes de moverlo, apuesta**: si el desastre pasa de 1 a 10 M, ¿cuánto suben el VaR 99 % y el ES 97,5 %? Luego sube su probabilidad por encima del 1 % y mira qué le pasa al VaR.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-1

Con probabilidad 0,5 %, menor que el 1 % que el VaR 99 % deja fuera, el tamaño del desastre no mueve el VaR: agregarlo lo sube de 0,794 a 0,879 M, y allí se queda, esté a 1 o a 10 M. El ES sí ve el tamaño, porque su peso dentro de la cola de 2,5 % es $0{,}005/0{,}025=20\,\%$ y la pérdida entra multiplicada por ese peso. Cuando la probabilidad pasa del 1 %, el VaR salta de golpe hasta el desastre.

## Fórmulas cerradas del ES normal, t y delta-normal

Para algunas distribuciones la integral [(5.1)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-es) se calcula a mano.

**Teorema 5.4** (ES normal, t y delta-normal). Sea $\phi$ y $\Phi$ la densidad y la distribución normal estándar y $z_\alpha=\Phi^{-1}(\alpha)$.

1. Si $L\sim N(\mu,\sigma^2)$, $\operatorname{ES}_\alpha=\mu+\sigma\,\dfrac{\phi(z_\alpha)}{1-\alpha}$.
2. Si $T$ es $t$ de Student con $\nu>1$ grados, densidad $f_\nu$ y $t_\alpha$ su cuantil, $\operatorname{ES}_\alpha(T)=\dfrac{f_\nu(t_\alpha)}{1-\alpha}\cdot\dfrac{\nu+t_\alpha^2}{\nu-1}$. Para una pérdida de media $\mu$ y desviación $\sigma$ con $\nu>2$, se multiplica por $\sigma\sqrt{(\nu-2)/\nu}$ y se suma $\mu$.
3. Delta-normal: si $L=-b^\top\mathbf X$ con $\mathbf X\sim N(0,\Sigma)$, $\operatorname{ES}_\alpha=\dfrac{\phi(z_\alpha)}{1-\alpha}\sqrt{b^\top\Sigma b}$.

**Demostración · [Teorema 5.4](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cerradas).** (1) Basta $\mu=0,\sigma=1$, pues el ES es invariante por traslación y homogéneo. La distribución es continua, así que $\operatorname{ES}=\frac1{1-\alpha}\int_{z_\alpha}^\infty x\phi(x)\,dx$. Como $\phi'(x)=-x\phi(x)$, la integral es $\phi(z_\alpha)$.

(2) Sea $g(x)=-\frac{\nu+x^2}{\nu-1}f_\nu(x)$. Como $f_\nu(x)=c\,(1+x^2/\nu)^{-(\nu+1)/2}$, se tiene $f'_\nu(x)=-\frac{(\nu+1)x}{\nu+x^2}f_\nu(x)$, y entonces $g'(x)=-\frac{2x-(\nu+1)x}{\nu-1}f_\nu(x)=x f_\nu(x)$. Además $g(x)\to0$ cuando $x\to\infty$ porque $(\nu+x^2)f_\nu(x)$ decae como $x^{1-\nu}$ y $\nu>1$. Por tanto $\int_{t_\alpha}^\infty x f_\nu(x)\,dx=-g(t_\alpha)$, que es la fórmula. La $t$ con varianza uno es $T\sqrt{(\nu-2)/\nu}$, de donde sale el factor.

(3) $-b^\top\mathbf X$ es normal de media cero y varianza $b^\top\Sigma b$: se aplica (1). $\blacksquare$

∎

Para la mesa, $\sigma_L=\sqrt{b^\top\Sigma b}=0{,}3414$ M, de modo que

$$
\operatorname{ES}_{0{,}975}=2{,}3378\cdot0{,}3414=0{,}798,\qquad\operatorname{ES}_{0{,}99}=2{,}6652\cdot0{,}3414=0{,}910 .
$$

El primero casi iguala el VaR 99 % (0,794 M): $2{,}3378$ frente a $2{,}3263$. Con carteras casi normales, pasar del VaR 99 % al ES 97,5 % que adoptó Basilea casi no cambia la cifra.

> **Laboratorio interactivo: Normal frente a t: mueve los grados de libertad y mira la razón ES/VaR, que en la normal es casi fija**
>
> La figura compara las dos distribuciones con la misma varianza, la de la mesa. **Antes de bajar ν, apuesta**: con ν = 3 y nivel 99 %, ¿el ES es 1,2, 1,5 o 2 veces el VaR? Compruébalo y mueve después el nivel.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-2

| al mismo 99 % | $\nu=3$ | $\nu=4$ | $\nu=6$ | $\nu=10$ | normal |
|---|---|---|---|---|---|
| ES / VaR | 1,542 | 1,393 | 1,283 | 1,217 | 1,146 |
| ES 97,5 % / VaR 99 % | 1,110 | 1,066 | 1,036 | 1,020 | 1,005 |

La segunda fila es la que importa para el capital: con colas de $t_4$, el ES 97,5 % pide un 6,6 % más que el VaR 99 %; con normales, un 0,5 % más.

**Proposición 5.5** (a qué tiende la razón). Cuando $\alpha\to1$, $\operatorname{ES}_\alpha/\operatorname{VaR}_\alpha\to1$ para la normal y $\to\nu/(\nu-1)$ para la $t_\nu$ con $\nu>1$.

**Demostración · [Proposición 5.5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-limite).** Para la normal, por [Teorema 5.4](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cerradas) la razón es $\phi(z)/((1-\Phi(z))\,z)$ con $z=z_\alpha\to\infty$; la regla de L'Hôpital aplicada a $1-\Phi(z)$ entre $\phi(z)/z$ da $(1-\Phi(z))\sim\phi(z)/z$, así que la razón tiende a 1. Para la $t$, con $t=t_\alpha\to\infty$, se compara $1-F_\nu(t)$ con $t f_\nu(t)/\nu$. La derivada del primero es $-f_\nu$; la del segundo, $(f_\nu+tf'_\nu)/\nu=f_\nu\,(1+tf'_\nu/f_\nu)/\nu$, y $tf'_\nu/f_\nu=-\frac{(\nu+1)t^2}{\nu+t^2}\to-(\nu+1)$. El cociente de derivadas, $-f_\nu\big/\bigl[f_\nu(1+tf'_\nu/f_\nu)/\nu\bigr]$, tiende a $-\nu/(-\nu)=1$, de modo que $1-\alpha=1-F_\nu(t)\sim tf_\nu(t)/\nu$. Sustituyendo en la razón, $\frac{f_\nu(t)(\nu+t^2)}{(1-\alpha)(\nu-1)t}\sim\frac{\nu(\nu+t^2)}{(\nu-1)t^2}\to\frac{\nu}{\nu-1}$. $\blacksquare$

∎

*Diagrama: **La razón ES/VaR según el nivel.** Las líneas punteadas son los límites $\nu/(\nu-1)$. La normal baja hacia 1; las $t$ no.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-2))

## Estimadores empíricos del ES y su varianza asintótica, comparada con la del VaR

Con $n$ pérdidas, el curso estima el VaR con la que ocupa el lugar $k=\lfloor n(1-\alpha)\rfloor$ de mayor a menor. El **estimador empírico del ES** es el promedio de esas $k$ mayores:

$$
\widehat{\operatorname{ES}}_\alpha=\frac1k\sum_{i=1}^{k}L_{[i]},\qquad L_{[1]}\ge L_{[2]}\ge\dots\tag{5.4}
$$

Si $n(1-\alpha)$ no es entero, la integral exacta del cuantil empírico añade una fracción de la siguiente observación. Con 500 días y $\alpha=0{,}975$, $n(1-\alpha)=12{,}5$: el promedio de las 12 mayores es 1,409 M y la integral exacta, 1,379 M. El curso usa las $k$ mayores, así que las cifras coinciden con las del [cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html). Con ventanas de 250, 500, 1 000 y 2 000 días el ES 97,5 % es 0,911, 1,409, 1,122 y 1,047 M.

*Diagrama: **Dónde mira cada estimador.** El VaR usa una sola observación; el ES reparte el peso en las $k$ mayores.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-3))

¿Cuál se equivoca más? Para saberlo se necesita la varianza del estimador con muchas observaciones. La del cuantil es un resultado de [estadísticos de orden](https://aaramirez.github.io/mate-inferencia/10-estadisticos-de-orden-y-distribucion-empirica.html), que aquí se cita: si $L$ tiene densidad $f$ positiva en $q$,

$$
\sqrt n\,(\hat q-q)\to N\!\left(0,\ \frac{\alpha(1-\alpha)}{f(q)^2}\right).\tag{5.5}
$$

**Teorema 5.6** (varianza asintótica del ES empírico). Sean las pérdidas independientes, con distribución continua, $E[L^2]<\infty$, $f(q)>0$ y $\hat q$ el cuantil empírico. El estimador $\widehat{\operatorname{ES}}=\hat q+\frac{1}{n(1-\alpha)}\sum(L_i-\hat q)^+$ cumple

$$
\sqrt n\,\bigl(\widehat{\operatorname{ES}}-\operatorname{ES}\bigr)\to N\!\left(0,\ \frac{\operatorname{Var}\bigl[(L-q)^+\bigr]}{(1-\alpha)^2}\right),\qquad\frac{\operatorname{Var}[(L-q)^+]}{(1-\alpha)^2}=\frac{v+\alpha\,m^2}{1-\alpha},\tag{5.6}
$$

con $v=\operatorname{Var}(L\mid L>q)$ y $m=\operatorname{ES}-q$.

**Demostración · [Teorema 5.6](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-asintotica).** Sea $F_n$ la distribución empírica y $G_n(c)=c+\frac1{n(1-\alpha)}\sum(L_i-c)^+$, así que $\widehat{\operatorname{ES}}=G_n(\hat q)$. Salvo en los puntos observados, $G_n'(c)=1-\frac{1-F_n(c)}{1-\alpha}=\frac{F_n(c)-\alpha}{1-\alpha}$ y $G_n$ es continua, luego $G_n(\hat q)-G_n(q)=\int_q^{\hat q}\frac{F_n(t)-\alpha}{1-\alpha}dt$. Como $F_n$ es monótona, $|F_n(t)-\alpha|$ entre $q$ y $\hat q$ no supera $\max\{|F_n(q)-\alpha|,\ |F_n(\hat q)-\alpha|\}$. El primero es $O_p(n^{-1/2})$ por el teorema central del límite binomial; el segundo, como mucho $1/n$ por la continuidad (sin empates). Además $|\hat q-q|=O_p(n^{-1/2})$ por [(5.5)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-avar-var). Así la integral es $O_p(1/n)$ y

$$
\widehat{\operatorname{ES}}=q+\frac{1}{n(1-\alpha)}\sum(L_i-q)^++o_p(n^{-1/2}).
$$

El promedio es de variables independientes, idénticamente distribuidas, de media $E[(L-q)^+]=(1-\alpha)m$ por [Teorema 5.3](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-integral) y varianza finita: el teorema central del límite da la primera fórmula. Para la segunda, $E[((L-q)^+)^2]=(1-\alpha)(v+m^2)$, y restando $(1-\alpha)^2m^2$ queda $(1-\alpha)(v+\alpha m^2)$. $\blacksquare$

∎

El término $\operatorname{Var}(L\mid L>q)$ crece con las colas pesadas, y deja de existir si la cola no tiene segundo momento.

> **Laboratorio interactivo: Error del estimador: repite con semilla la estimación del VaR al 99 % y del ES al 97,5 % y compara la dispersión de los dos**
>
> Cada clic toma 1 000 muestras, estima las dos medidas en cada una y dibuja los cocientes con su valor verdadero. **Antes de pulsar, apuesta** cuál de las dos se dispersa más en proporción a su valor. Prueba varias distribuciones antes de decidir.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-3

Los errores relativos con 500 días, por las fórmulas de arriba, son estos.

| error estándar ÷ valor | normal | $t_{10}$ | $t_6$ | $t_4$ | $t_3$ |
|---|---|---|---|---|---|
| VaR 99 % | 7,2 % | 9,4 % | 11,2 % | 13,7 % | 16,5 % |
| ES 97,5 % | 6,1 % | 8,5 % | 10,6 % | 14,4 % | 20,3 % |
| ES 99 % | 7,7 % | 11,5 % | 15,1 % | 21,4 % | 31,0 % |

Al mismo nivel (99 %), el ES tiene más error que el VaR, mucho más con colas pesadas; y el ES 97,5 % es más preciso que el VaR 99 % solo si la cola es ligera. Comparar un ES 97,5 % con un VaR 99 % no es comparar «el mismo» punto: el ES usa 2,5 % de las observaciones y el VaR depende de la densidad en un punto del 1 %. Con la normal, 4 000 muestras simuladas de 500 días confirman las fórmulas: 7,4 % y 6,2 %.

*Diagrama: **Error relativo por distribución.** El orden entre los dos estimadores se invierte al engrosar la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-4))

En la serie de la mesa, el error estándar asintótico del ES 97,5 % con 2 000 días es 0,107 M, un 10 % de 1,047. Con una sola serie no hay que suponer una distribución: basta el [*bootstrap*](https://aaramirez.github.io/mate-inferencia/12-remuestreo.html).

## El ES con la cola de Pareto generalizada (los excesos sobre un umbral están en Teoría del riesgo, cap. 16)

El ES empírico al 99,9 % con 2 000 días es el promedio de dos observaciones. Para extrapolar se modela la cola: por el teorema de Pickands, Balkema y de Haan ([Teoría del riesgo, cap. 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html)), los **excesos** sobre un umbral alto $u$ se parecen a una **Pareto generalizada** (**GPD**, *generalized Pareto distribution*) con índice de cola $\xi$ y escala $\beta$.

**Proposición 5.7** (VaR y ES de la cola de Pareto). Si $P(L-u>y\mid L>u)=(1+\xi y/\beta)^{-1/\xi}$ y $p_u=P(L>u)$, entonces para $1-\alpha<p_u$, $\xi\ne0$ y $\xi<1$,

$$
q_\alpha=u+\frac{\beta}{\xi}\left[\left(\frac{p_u}{1-\alpha}\right)^{\xi}-1\right],\qquad\operatorname{ES}_\alpha=\frac{q_\alpha+\beta-\xi u}{1-\xi}.\tag{5.7}
$$

**Demostración · [Proposición 5.7](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-gpd).** Para $x>u$, $P(L>x)=p_u\,(1+\xi(x-u)/\beta)^{-1/\xi}$. Igualar a $1-\alpha$ y despejar da $q_\alpha$. Sea $\beta_q=\beta+\xi(q_\alpha-u)$. Por la estabilidad del umbral, $P(L>q_\alpha+y)/P(L>q_\alpha)=\bigl(\tfrac{1+\xi(q_\alpha+y-u)/\beta}{1+\xi(q_\alpha-u)/\beta}\bigr)^{-1/\xi}=(1+\xi y/\beta_q)^{-1/\xi}$: el exceso sobre $q_\alpha$ es GPD$(\xi,\beta_q)$. Para $\xi<1$, su media es $\int_0^\infty(1+\xi y/\beta_q)^{-1/\xi}dy=\beta_q/(1-\xi)$. La distribución de $L$ es continua en la cola, así que $\operatorname{ES}_\alpha=q_\alpha+\beta_q/(1-\xi)=(q_\alpha+\beta-\xi u)/(1-\xi)$. $\blacksquare$

∎

Si $\xi\ge1$, el promedio de la cola diverge y el ES no existe.

*Diagrama: **Del dato al ES con cola de Pareto.** Elegir el umbral es la decisión que más pesa.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-5))

En las 2 000 pérdidas de la mesa, con el umbral en el cuantil 95 % ($u=0{,}527$, 100 excesos), la máxima verosimilitud (`scipy.stats.genpareto`, con su parámetro `c` igual a $\xi$) da $\xi=0{,}297$ y $\beta=0{,}201$.

| nivel | VaR de Pareto | ES de Pareto | ES empírico (pérdidas usadas) |
|---|---|---|---|
| 97,5 % | 0,682 | 1,033 | 1,047 (50) |
| 99 % | 0,942 | 1,403 | 1,421 (20) |
| 99,9 % | 2,014 | 2,930 | 4,044 (2) |

*Diagrama: **La cola observada y la ajustada.** Coinciden en la zona con datos; más allá, la curva extrapola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-6))

> **Laboratorio interactivo: Cola de Pareto: mueve el umbral y el índice de cola y mira el ES extrapolado frente al empírico**
>
> El laboratorio ajusta la escala $\beta$ para el $\xi$ que elijas. **Antes de moverlo, apuesta** qué hace el ES al 99,9 % si $\xi$ pasa de 0,30 a 0,60. Después mueve el umbral y mira cuánto cambia el ajuste.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-4

### Práctica (en la terminal): El ES al 97,5 % de la mesa, empírico y con Pareto, con intervalos *bootstrap*

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `es_pareto.py`.

```
"""Cap. 5: ES de la mesa, empírico y con Pareto generalizada, con intervalos bootstrap."""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import rf

UMBRAL, B = 0.95, 1000

def es_empirico(x, alfa):
    k = int(np.floor(len(x) * (1 - alfa) + 1e-9))        # las k mayores pérdidas
    return np.sort(x)[-k:].mean()

def es_pareto(x, alfa):
    u = np.quantile(x, UMBRAL)
    excesos = x[x > u] - u
    xi, _, beta = stats.genpareto.fit(excesos, floc=0)
    cola = len(excesos) / len(x)                          # P(L > u)
    var = u + beta / xi * ((cola / (1 - alfa)) ** xi - 1)
    es = (var + beta - xi * u) / (1 - xi) if xi < 1 else np.inf   # con xi >= 1 no hay ES
    return es, xi

perdidas = rf.perdida_mesa(rf.mercado()[rf.FACTORES].to_numpy())
rng = np.random.default_rng(2026)
for n, alfa in ((2000, 0.975), (500, 0.975), (2000, 0.999)):
    x = perdidas[-n:]
    muestras = rng.choice(x, size=(B, n), replace=True)
    emp = np.array([es_empirico(m, alfa) for m in muestras])
    ajustes = np.array([es_pareto(m, alfa) for m in muestras])
    par, xis = ajustes[:, 0], ajustes[:, 1]
    print(f"--- últimos {n} días, nivel {alfa}")
    for nombre, centro, replicas in (("empírico", es_empirico(x, alfa), emp), ("Pareto  ", es_pareto(x, alfa)[0], par)):
        bajo, alto = np.percentile(replicas, [2.5, 97.5], method="nearest")
        print(f"ES {nombre}: {centro:.3f} M   intervalo 95 %: {bajo:.3f} a {alto:.3f}   ancho {alto - bajo:.3f}")
    bajo, alto = np.percentile(xis, [2.5, 97.5])
    print(f"xi ajustado: {es_pareto(x, alfa)[1]:.3f}   (95 % de las réplicas entre {bajo:.2f} y {alto:.2f})")
    print(f"réplicas sin ES (xi >= 1): {np.mean(np.isinf(par)):.1%}")
    if (n, alfa) == (2000, 0.975):
        plt.hist(emp, bins=40, alpha=0.6, label="empírico")
        plt.hist(par, bins=40, alpha=0.6, label="Pareto generalizada")
        plt.xlabel("ES 97,5 % (M)")
        plt.ylabel("réplicas bootstrap")
        plt.legend()
        plt.savefig("es_bootstrap.png", dpi=120)
plt.show()
```

2. Córrelo (tarda alrededor de un minuto).

```
# Windows
python es_pareto.py

# macOS y Linux
python3 es_pareto.py
```

**Qué observar:** con 2 000 días al 97,5 % los dos intervalos son casi iguales (anchos 0,432 el empírico y 0,447 el de Pareto): donde hay datos, modelar la cola no afina. Con 500 días, $\xi$ se estima tan mal que un 11,8 % de las réplicas no tiene ES y el intervalo de Pareto no se cierra. Al 99,9 % el empírico parece más estrecho (3,66 contra 5,19), pero ninguna réplica puede pasar de la mayor pérdida observada: estrecho no quiere decir correcto. El histograma queda en `es_bootstrap.png`.

## Contribuciones al ES y su estimación por simulación

Si la pérdida es una suma $L=\sum_iL_i$ (por posición o por negocio), Nieves quiere saber cuánto del ES viene de cada parte. La **contribución al ES** (*ES contribution*) de la parte $i$ es su pérdida promedio en los días de cola.

**Definición 5.8** (contribución al ES). Para $L$ con distribución continua y $q=q_\alpha(L)$,

$$
\operatorname{ES}_\alpha^{(i)}=E[L_i\mid L>q].\tag{5.8}
$$

**Teorema 5.9** (las contribuciones suman, y en el caso normal son proporcionales a la covarianza). (a) $\sum_i\operatorname{ES}_\alpha^{(i)}=\operatorname{ES}_\alpha(L)$. (b) Si $(L_1,\dots,L_d)$ es normal de media cero, $\operatorname{ES}_\alpha^{(i)}=\dfrac{\operatorname{Cov}(L_i,L)}{\operatorname{Var}(L)}\operatorname{ES}_\alpha(L)$.

**Demostración · [Teorema 5.9](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-contrib-normal).** (a) Linealidad de la esperanza condicionada: $\sum_iE[L_i\mid L>q]=E[L\mid L>q]=\operatorname{ES}_\alpha$. (b) Sea $\beta_i=\operatorname{Cov}(L_i,L)/\operatorname{Var}(L)$ y $e_i=L_i-\beta_iL$. Entonces $\operatorname{Cov}(e_i,L)=0$, y como $(e_i,L)$ es conjuntamente normal, $e_i$ es independiente de $L$. Por eso $E[L_i\mid L>q]=\beta_i E[L\mid L>q]+E[e_i]=\beta_i\operatorname{ES}_\alpha$. $\blacksquare$

∎

Para el delta-normal de la mesa, por factor, $\operatorname{ES}^{(i)}=b_i(\Sigma b)_i\,\phi(z_\alpha)/((1-\alpha)\sigma_L)$: 0,445 acciones, 0,158 divisa, 0,043 tasa y 0,152 volatilidad, que suman 0,798. Cada factor por separado daría 0,524, 0,281, 0,312 y 0,211 (suman 1,329): la diversificación la ve la contribución, no el ES aislado. Que estas contribuciones sean las derivadas del ES respecto del tamaño de cada posición es el principio de Euler del [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html).

**Con simulación** no hace falta normalidad: se revalúa completa la cartera en muchos escenarios, se toman los de pérdida total mayor y se promedia cada posición en ellos. Con un millón de escenarios normales, la mesa tiene ES 97,5 % de 0,845 M, con estas contribuciones:

| posición | acciones | divisa | bono | opciones vendidas | total |
|---|---|---|---|---|---|
| un millón de escenarios normales | 1,012 | 0,151 | 0,032 | −0,351 | 0,845 |
| 2 000 días observados | 1,223 | 0,199 | 0,033 | −0,408 | 1,047 |

Las opciones vendidas **restan** riesgo: los días de cola son sobre todo de caída de las acciones, y entonces las opciones de compra pierden valor, lo que favorece a quien las vendió. Visto por factor, la volatilidad suma riesgo; visto por posición, las opciones lo restan. No se contradicen: responden preguntas distintas.

*Diagrama: **Quién pone cuánto en la cola.** Arriba por posición, abajo por factor. Una contribución puede ser negativa.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-7))

El error de estimación baja como $1/\sqrt n$. Con 10 000 escenarios, repetidos 400 veces, las contribuciones tienen desviaciones de 0,020, 0,007, 0,009 y 0,008 M. Son promedios de solo 250 escenarios de cola, así que, cuando una posición es pequeña, el error puede ser mayor que ella. La [reducción de varianza](https://aaramirez.github.io/mate-simulacion/09-reduccion-de-varianza.html) es el remedio habitual.

## Horizontes de liquidez: el ES escalado por grupos de factores y calibrado a un período de estrés

Diez días no bastan para cerrar todas las posiciones: unas se venden rápido y otras no. El **horizonte de liquidez** (*liquidity horizon*) es el tiempo que se supone necesario para salir de la exposición a un factor. El **FRTB** (*Fundamental Review of the Trading Book*, la revisión del libro de negociación) del Comité de Basilea parte del ES 97,5 % a 10 días y agrega, en cascada, los factores de horizonte más largo (en el capítulo 33 de las normas de riesgo de mercado de Basilea, sobre modelos internos, conocido como [**MAR33** (*market risk*, riesgo de mercado)](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/33/inforce/2023-01-01/published/2020-06-05)).

Sean $LH_1=10<LH_2<\dots$ los horizontes y $Q_j$ el conjunto de factores con horizonte de al menos $LH_j$. Sea $\operatorname{ES}(Q_j)$ el ES a 10 días moviendo solo esos factores, con los demás quietos. Entonces

$$
\operatorname{ES}^{LH}=\sqrt{\sum_{j}\left[\operatorname{ES}(Q_j)\sqrt{\frac{LH_j-LH_{j-1}}{10}}\right]^2},\qquad LH_0=0 .\tag{5.9}
$$

**Proposición 5.10** (cuándo la cascada es exacta). Supongamos que la pérdida es lineal en los factores, que sus cambios en periodos disjuntos son normales, independientes, de media cero y misma covarianza, y que la exposición a un factor de horizonte $LH$ se cierra justo en $LH$. Entonces [(5.9)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-cascada) es el ES exacto de la pérdida total.

**Demostración · [Proposición 5.10](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cascada).** Entre $LH_{j-1}$ y $LH_j$ solo siguen abiertos los factores de $Q_j$. La pérdida de ese tramo, de duración $(LH_j-LH_{j-1})/10$ períodos de 10 días, es normal de media cero y desviación $\sigma(Q_j)\sqrt{(LH_j-LH_{j-1})/10}$, donde $\sigma(Q_j)$ es la desviación a 10 días moviendo solo $Q_j$. Los tramos son independientes, así que la varianza total es la suma de las de cada tramo. El ES de una normal de media cero es $k\sigma$, con $k=\phi(z_\alpha)/(1-\alpha)$ ([Teorema 5.4](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cerradas)), y $\operatorname{ES}(Q_j)=k\,\sigma(Q_j)$. Multiplicar por $k$ la raíz de la suma de varianzas da [(5.9)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-cascada). $\blacksquare$

∎

Fuera de esos supuestos es una regla del regulador y no una identidad. El curso usa una asignación propia, **distinta de la de la norma**: acciones y tasa 10 días, divisa 20 y volatilidad 60. Los ES base a 10 días del delta-normal son 2,524 M (todos los factores), 1,213 M (divisa y volatilidad) y 0,669 M (volatilidad). El total es 3,103 M.

*Diagrama: **La cascada.** Cada escalón añade solo los factores que aún no se han cerrado, durante el tiempo que les falta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-8))

> **Laboratorio interactivo: Horizontes de liquidez: asigna los factores de la mesa a horizontes de 10, 20 y 60 días y mira cómo se compone el ES total**
>
> Arranca en la asignación del curso (3,103 M). **Antes de probar, apuesta**: si todo se asigna a 60 días excepto la tasa, que se queda en 10, ¿el ES total es menor, igual o mayor que con todo a 60?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-5

**Observación 5.11** (más horizonte no es siempre más ES). Con todos los factores a 10 días el total es 2,524 M, y con todos a 60, 6,182 M. Pero la tasa compensa parte del riesgo de los demás factores (su exposición tiene signo contrario), de modo que sacarla del grupo lento **sube** el ES a 6,295 M. Una cartera cubierta puede ser más arriesgada cuando las coberturas se cierran antes que lo cubierto.

**La calibración a estrés** evita que el capital sea bajo por haber medido en un año tranquilo. El FRTB pide el ES de un **período de estrés**, de 12 meses, calculado con un conjunto reducido de factores con historia larga y escalado por cuánto añaden los demás hoy:

$$
\operatorname{ES}=\operatorname{ES}_{R,S}\times\max\!\left(\frac{\operatorname{ES}_{F,C}}{\operatorname{ES}_{R,C}},\,1\right),\tag{5.10}
$$

donde $F$ es el conjunto completo, $R$ el reducido, $S$ el período de estrés y $C$ el actual. El reducido debe explicar al menos el 75 % del ES completo, promediado en las últimas 12 semanas (aquí se comprueba en un solo día).

Con la mesa, tomando como reducido acciones, divisa y tasa (sin volatilidad), con revaluación completa y ventanas de 250 días (1 día de horizonte, el promedio de las 6 mayores pérdidas), el ES actual completo es 0,911 M y el reducido 0,823 M (explica el 90 %). El peor período de estrés son los días 1 689 a 1 938, que contienen la crisis simulada: $\operatorname{ES}_{R,S}=1{,}813$ M, y el ES calibrado es $1{,}813\times1{,}107\approx2{,}008$ M (el producto se hace sin redondear).

*Diagrama: **Calibrar a estrés.** El período difícil se busca con pocos factores y después se corrige por los que faltan.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-9))

## Elicitabilidad: por qué el ES no tiene una función de puntuación propia y el par (VaR, ES) sí

¿Cómo se comparan dos modelos que predicen la misma medida? Con una **función de puntuación** (*scoring function*) $S(x,y)$: castiga el pronóstico $x$ cuando ocurre $y$. Una medida $T$ es **elicitable** (*elicitable*) si existe $S$ tal que, para toda distribución de $Y$ de una clase, $T$ es el único minimizador de $x\mapsto E\,S(x,Y)$. Entonces el mejor modelo es el de menor puntuación media.

**Teorema 5.12** (el VaR es elicitable). Con $S(x,y)=(\mathbf 1\{y\le x\}-\alpha)(x-y)$ y $E|Y|<\infty$, todo cuantil $q_\alpha$ minimiza $E\,S(x,Y)$; si $F$ crece estrictamente en $q_\alpha$, es el único.

**Demostración · [Teorema 5.12](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-var-elicitable).** Para cada $y$, $S(\cdot,y)$ es continua y lineal a tramos con derivada $\mathbf 1\{y\le x\}-\alpha$, así que $S(x,y)-S(q,y)=\int_q^x(\mathbf 1\{y\le t\}-\alpha)\,dt$. Al tomar esperanza, $E\,S(x,Y)-E\,S(q,Y)=\int_q^x(F(t)-\alpha)\,dt$. Si $x>q$, el integrando es no negativo para $t\ge q$; si $x<q$, es negativo para $t<q$ y la integral orientada vuelve a ser positiva. En ambos casos la diferencia es $\ge0$, y estrictamente si $F$ crece en $q$. $\blacksquare$

∎

**Teorema 5.13** (una medida elicitable tiene conjuntos de nivel convexos). Si $T$ es elicitable y $T(F_1)=T(F_2)=t$, entonces $T(\lambda F_1+(1-\lambda)F_2)=t$ para $0<\lambda<1$.

**Demostración · [Teorema 5.13](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-niveles).** Para $x\ne t$, $E_{F_k}S(x,Y)>E_{F_k}S(t,Y)$ para $k=1,2$. La esperanza bajo la mezcla es la combinación convexa de las dos, así que $E_{\lambda}S(x,Y)=\lambda E_{F_1}S(x,Y)+(1-\lambda)E_{F_2}S(x,Y)>E_\lambda S(t,Y)$. Luego $t$ es el único minimizador de la mezcla. $\blacksquare$

∎

**Corolario 5.14** (el ES no es elicitable). No existe ninguna función de puntuación cuyo minimizador sea $\operatorname{ES}_\alpha$ para todas las distribuciones.

**Demostración · [Corolario 5.14](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-es-no).** Basta un contraejemplo a [Teorema 5.13](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-niveles), con $\alpha\ge1/3$. Sea $A$ la pérdida segura de 1, y $B$ la que vale 2 con probabilidad $(1-\alpha)/2$ y 0 en otro caso. Las dos tienen $\operatorname{ES}_\alpha=1$: la cola de $B$ tiene la mitad de su masa en 2 y la mitad en 0. La mezcla a partes iguales vale 2 con probabilidad $(1-\alpha)/4$, 1 con probabilidad $1/2$ y 0 en otro caso. La cola de masa $1-\alpha$ toma $(1-\alpha)/4$ en 2 y los $3(1-\alpha)/4$ restantes en 1, de modo que su ES es $(2\cdot\tfrac14+1\cdot\tfrac34)=1{,}25\ne1$. $\blacksquare$

∎

Aun así, el ES se puede evaluar junto con el VaR.

**Teorema 5.15** (el par (VaR, ES) es elicitable). Sea $G(e)=\ln(1+e^{e})$, $\sigma(e)=G'(e)=1/(1+e^{-e})\in(0,1)$ y

$$
S(v,e,y)=\frac{(\mathbf 1\{y\le v\}-\alpha)(v-y)}{1-\alpha}+\sigma(e)\left(e-v-\frac{(y-v)^+}{1-\alpha}\right)-G(e).\tag{5.11}
$$

Para $Y$ integrable con distribución continua y creciente en $q=q_\alpha$, $E\,S(v,e,Y)$ se minimiza solo en $(v,e)=(q,\operatorname{ES}_\alpha)$.

**Demostración · [Teorema 5.15](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-par).** Sea $R(v)=v+E(Y-v)^+/(1-\alpha)$. La derivada de $R$ es $(F(v)-\alpha)/(1-\alpha)$, la de la puntuación de cuantil esperada es $F(v)-\alpha$; por tanto $E[(\mathbf 1\{Y\le v\}-\alpha)(v-Y)]/(1-\alpha)=R(v)+K$, con $K$ constante. Entonces $E\,S(v,e,Y)=R(v)+K+\sigma(e)(e-R(v))-G(e)$. El mínimo de $R$ es $R(q)=\operatorname{ES}_\alpha$ por [Teorema 5.3](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-integral); escríbase $R(v)=\operatorname{ES}+\Delta$, con $\Delta\ge0$. Restando el valor en $(q,\operatorname{ES})$:

$$
E\,S(v,e,Y)-E\,S(q,\operatorname{ES},Y)=\bigl[G(\operatorname{ES})-G(e)-\sigma(e)(\operatorname{ES}-e)\bigr]+\Delta\,\bigl(1-\sigma(e)\bigr).
$$

El corchete es no negativo porque $G$ es estrictamente convexa, y solo se anula si $e=\operatorname{ES}$. El segundo término es no negativo porque $\sigma<1$, y solo se anula si $\Delta=0$, es decir, $v=q$. $\blacksquare$

∎

Esto es un caso de la familia de puntuaciones de Fissler y Ziegel. La puntuación depende de la unidad de medida, y hay otras elecciones de $G$ más apropiadas según la escala. No hace falta elicitabilidad para probar un modelo de ES: las pruebas del [cap. 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html) lo hacen de otro modo.

*Diagrama: **Lo que una puntuación puede y no puede elegir.** El VaR es un mínimo; el ES no, porque mezclar pérdidas con el mismo ES cambia el ES.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-10))

> **En la práctica.** Un sistema de riesgo de mercado calcula cada día el ES 97,5 % con sus escalones de liquidez, para la cartera entera y por mesa, lo compara con el calibrado a estrés y reporta las contribuciones. En Python se hace con NumPy, SciPy y `pandas`; en R, paquetes como [`qrmtools`](https://cran.r-project.org/package=qrmtools) traen estimadores de VaR y ES. El motor libre [Open Source Risk Engine](https://www.opensourcerisk.org/) calcula valoraciones y medidas de riesgo de derivados.

## Ejercicios

**Ejercicio 5.1** ★☆☆. Con $\sigma_L=0{,}3414$ M, calcula el ES 97,5 % y 99 % de la mesa, y el cociente ES/VaR al 99 %.

**Pista.** $\phi(z_{0{,}975})/0{,}025=2{,}3378$ y $\phi(z_{0{,}99})/0{,}01=2{,}6652$.

**Solución.** $0{,}798$ M y $0{,}910$ M. El VaR 99 % es $2{,}3263\sigma_L=0{,}794$, y el cociente, $1{,}146$.

**Ejercicio 5.2** ★☆☆. Con 200 pérdidas y $\alpha=0{,}975$, las seis mayores son 3,2; 2,5; 2,1; 1,8; 1,6 y 1,5. Calcula el VaR y el ES con la convención del curso.

**Pista.** $k=\lfloor 200\cdot 0{,}025\rfloor$.

**Solución.** $k=5$: el VaR es la quinta mayor, $1{,}6$, y el ES el promedio de las cinco, $(3{,}2+2{,}5+2{,}1+1{,}8+1{,}6)/5=2{,}24$.

**Ejercicio 5.3** ★★☆. Demuestra que si $\operatorname{ES}_\alpha=\operatorname{VaR}_\alpha$ para un $\alpha$, entonces $L$ no toma valores mayores que $\operatorname{VaR}_\alpha$.

**Pista.** Usa [(5.2)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-exceso).

**Solución.** $\operatorname{ES}=q+E(L-q)^+/(1-\alpha)$, así que la igualdad equivale a $E(L-q)^+=0$. Una variable no negativa de esperanza cero es cero casi seguro: $P(L>q)=0$.

**Ejercicio 5.4** ★★☆. Para $L$ exponencial de media 1 y $n$ observaciones, halla el error estándar asintótico del VaR y del ES al 99 %, en proporción a su valor, con $n=1\,000$.

**Pista.** $q=-\ln(1-\alpha)$, $f(q)=1-\alpha$, y $(L-q)^+$ tiene un átomo en 0: calcula sus dos primeros momentos.

**Solución.** La varianza del VaR es $\alpha/(n(1-\alpha))=99/1\,000$, con desviación $0{,}315$ sobre $q=4{,}605$: 6,8 %. Con $E(L-q)^+=1-\alpha$ y $E[((L-q)^+)^2]=2(1-\alpha)$, la varianza de [(5.6)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-avar-es) es $(1+\alpha)/(1-\alpha)=199$, y el error $\sqrt{199/1\,000}=0{,}446$ sobre $\operatorname{ES}=q+1=5{,}605$: 8,0 %.

**Ejercicio 5.5** ★★☆. En el delta-normal de la mesa, $b_{\text{divisa}}=20$ y $(\Sigma b)_{\text{divisa}}=0{,}001152$. Calcula la contribución de la divisa al ES 97,5 % y compárala con su ES aislado, $20\cdot0{,}006\cdot2{,}3378$.

**Pista.** Contribución $=b_i(\Sigma b)_i\,\phi(z)/((1-\alpha)\sigma_L)$.

**Solución.** $20\cdot0{,}001152/0{,}3414=0{,}0675$, por $2{,}3378$, $0{,}158$ M. El aislado es $0{,}281$ M: un 44 % de él se diversifica.

**Ejercicio 5.6** ★★☆. Las categorías de MAR33 dan 10 días a las acciones de gran capitalización, a la tasa en dólares y a los pares de divisas principales, y 20 días a la volatilidad de acciones de gran capitalización. Con esa asignación para la mesa, calcula el ES con horizontes, sabiendo que el ES base de todos los factores es 2,524 M y el de solo volatilidad, 0,669 M.

**Pista.** Hay dos escalones: todos los factores (10 días) y la volatilidad (10 días más).

**Solución.** $\sqrt{2{,}524^2+0{,}669^2}=2{,}611$ M. Es menos que los 3,103 del curso, que asigna horizontes más largos.

**Ejercicio 5.7** ★★★. Demuestra que, si $n(1-\alpha)=k$ es entero y no hay empates, el mínimo en $c$ de $c+\frac1{n(1-\alpha)}\sum(L_i-c)^+$ es el promedio de las $k$ mayores, y que se alcanza en todo un intervalo.

**Pista.** Estudia la pendiente entre dos observaciones consecutivas.

**Solución.** Entre observaciones, la pendiente es $1-\#\{L_i>c\}/k$: negativa si hay más de $k$ por encima, positiva si hay menos, y cero si hay exactamente $k$, es decir, en $[L_{[k+1]},L_{[k]}]$. Ahí, $c+\frac1k\sum_{i\le k}(L_{[i]}-c)=\frac1k\sum_{i\le k}L_{[i]}$.

**Ejercicio 5.8** ★★★. En [Teorema 5.15](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-par), ¿por qué no puede tomarse $G(e)=e^2/2$? Da una situación en la que la puntuación esperada no se minimice en $(q,\operatorname{ES}_\alpha)$.

**Pista.** Con $\sigma(e)=e$, el segundo término es $\Delta(1-e)$.

**Solución.** Con $G(e)=e^2/2$ el corchete vale $(\operatorname{ES}-e)^2/2$ y la diferencia de puntuaciones es $(\operatorname{ES}-e)^2/2+\Delta\,(1-e)$. El segundo término es negativo si $e>1$ y $v\ne q$. Con $\operatorname{ES}=5$, $e=5$ y $\Delta=1$ la diferencia es $-4<0$: conviene mentir sobre el VaR. Hace falta que el factor del primer término supere a $G'(e)$, lo que exige $G'$ acotada.

## Con la IA

### Prompt para la IA: Audita mi cifra de ES

```
Te doy un ES (nivel, horizonte, método, ventana de datos y tamaño de la cola). Pregúntame, de a una, lo que falta para saber si se puede creer: cuántas observaciones quedan en la cola, el error estándar, los supuestos sobre la cola, si se calibró a estrés y cómo se reparte entre posiciones. No inventes cifras.
```

## La idea clave

El ES es el promedio de los cuantiles de la cola: el VaR más el exceso medio. Con normales es $\phi(z_\alpha)/(1-\alpha)$ desviaciones, y al 97,5 % casi coincide con el VaR 99 %; con colas pesadas se separa de él. Se estima con las pérdidas más grandes, que son pocas, y su varianza depende de cuánto varían esas pérdidas. La cola de Pareto extrapola donde no hay datos, al precio de estimar $\xi$. Las contribuciones reparten el total y pueden ser negativas. Los horizontes de liquidez y el estrés lo alargan y lo endurecen. No tiene puntuación propia, pero el par (VaR, ES) sí.

*El ES mira toda la cola, pero se estima con pocas observaciones: su precio es más error estadístico.*

## Pruébate

### Pruébate

- **¿Qué promedia el ES?**
  Respuesta: Los cuantiles de nivel mayor que $\alpha$, o sea, las pérdidas por encima del VaR (si la distribución es continua).
- **¿Por qué un desastre de probabilidad 0,5 % no cambia el VaR 99 %?**
  Respuesta: Porque queda dentro del 1 % que el VaR deja fuera, sin fijar su valor.
- **¿Qué observaciones usa el ES empírico?**
  Respuesta: Las $\lfloor n(1-\alpha)\rfloor$ mayores pérdidas.
- **¿Cuándo no existe el ES de una cola de Pareto?**
  Respuesta: Cuando $\xi\ge1$.
- **¿Las contribuciones al ES pueden ser negativas?**
  Respuesta: Sí, en una posición que gana cuando la cartera pierde.
- **¿Qué significa que el ES no es elicitable?**
  Respuesta: Que no hay una puntuación que lo tenga como único minimizador.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el cargo por riesgo de impago que el FRTB suma al ES?
   Pista: busca «FRTB default risk charge».
2. ¿Qué es un factor de riesgo no modelizable y cómo se le asigna capital?
   Pista: busca «non-modellable risk factors».
3. ¿Qué son los expectiles y en qué se parecen al VaR?
   Pista: busca «expectiles risk measure».
4. ¿Qué son las medidas de riesgo espectrales?
   Pista: busca «spectral risk measures Acerbi».
5. ¿Qué es el *bootstrap* por bloques y por qué importa con pérdidas en rachas?
   Pista: busca «block bootstrap time series».

## Para saber más

### Para saber más

- [Acerbi y Tasche: On the coherence of Expected Shortfall](https://arxiv.org/abs/cond-mat/0104295) · la definición correcta con átomos y su coherencia
- [Rockafellar y Uryasev: Optimization of Conditional Value-at-Risk](https://sites.math.washington.edu/~rtr/papers/rtr179-CVaR1.pdf) · el ES como problema de mínimo
- [Gneiting: Making and Evaluating Point Forecasts](https://arxiv.org/abs/0912.0902) · elicitabilidad y por qué el ES no la tiene
- [Fissler y Ziegel: Higher order elicitability and Osband's principle](https://arxiv.org/abs/1503.08123) · el par (VaR, ES)
- [Nolde y Ziegel: Elicitability and backtesting](https://arxiv.org/abs/1608.05498) · qué cambia para la regulación bancaria
- [Comité de Basilea: MAR33, cálculo del capital por modelos internos](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/33/inforce/2023-01-01/published/2020-06-05) · ES 97,5 %, horizontes de liquidez y calibración a estrés
- [SciPy: genpareto](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genpareto.html) · la parametrización de Python
- [Expected shortfall (Wikipedia)](https://en.wikipedia.org/wiki/Expected_shortfall) · resumen y fórmulas, en inglés
