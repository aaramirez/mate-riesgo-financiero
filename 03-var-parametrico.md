---
titulo: "VaR paramétrico: delta-normal y delta-gamma"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 03 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# VaR paramétrico: delta-normal y delta-gamma

*Fausto Arismendi pide una sola cifra: cuánto puede perder mañana la mesa de tesorería de Banco Ejemplo. Si la pérdida es lineal en factores normales, la respuesta es una fórmula. La mesa tiene opciones, colas que quizá no son normales y un horizonte que puede ser de diez días. El capítulo construye la fórmula, mide cuánto falla y la corrige: la t de Student, la forma delta-gamma, Cornish-Fisher, la raíz del tiempo y el reparto del VaR entre posiciones.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html) la mesa se convirtió en una función: se le dan los cambios de cuatro factores y devuelve una pérdida. En el [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) se estimó cuánto se mueven. Falta la pregunta que hace un director de riesgos: **¿qué pérdida se supera solo un día de cada cien?** El VaR **paramétrico** (*parametric VaR*) responde con una fórmula: supone una distribución para los factores, aproxima la cartera por una función sencilla y calcula el cuantil sin ordenar datos ni sortear escenarios.

**Observación 3.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa tiene 40 millones de dólares (M) en un fondo de acciones, 20 M en euros, 50 M nominales en un bono del Estado a 5 años y 0,6 M de opciones de compra vendidas sobre el fondo (ejercicio 105, a 3 meses). Los factores son el rendimiento logarítmico de las acciones y de la divisa, el cambio de la tasa y el de la volatilidad implícita, con la covarianza diaria $\Sigma$ «de calma» del banco. Las cifras salen de datos simulados.

> **Imagínalo así.** Un sastre que corta con molde. No mide cada curva del cuerpo: usa un patrón que casi siempre sirve y ajusta las costuras donde no. La fórmula delta-normal es el molde; la t de Student, la forma delta-gamma y Cornish-Fisher son las costuras.

El **valor en riesgo** (VaR, *value at risk*) de nivel $\alpha$ de una pérdida $L$ es el cuantil $\operatorname{VaR}_\alpha(L)=\inf\{x:P(L\le x)\ge\alpha\}$. El **déficit esperado** (ES, *expected shortfall*) es el promedio de los VaR de nivel superior, $\operatorname{ES}_\alpha=\frac{1}{1-\alpha}\int_\alpha^1\operatorname{VaR}_u\,du$; si $L$ es continua, coincide con $E[L\mid L>\operatorname{VaR}_\alpha]$. El ES se desarrolla en el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html). [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) estudia el VaR como cuantil y llama $p$ al nivel que aquí es $\alpha$. La pérdida es positiva cuando se pierde.

## El VaR y el ES de una pérdida normal y de una t de Student

La distribución más usada para empezar es la normal. Con $\phi$ y $\Phi$ la densidad y la distribución de la normal estándar y $z_\alpha=\Phi^{-1}(\alpha)$:

**Teorema 3.2** (VaR y ES de la normal). Si $L\sim N(\mu,\sigma^2)$, entonces

$$
\operatorname{VaR}_\alpha=\mu+\sigma z_\alpha,\qquad \operatorname{ES}_\alpha=\mu+\sigma\,\frac{\phi(z_\alpha)}{1-\alpha}.\tag{3.1}
$$

**Demostración · [Teorema 3.2](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-normal).** Sea $Z=(L-\mu)/\sigma\sim N(0,1)$. Como $\Phi$ es continua y estrictamente creciente, $P(L\le x)\ge\alpha$ equivale a $\Phi\bigl((x-\mu)/\sigma\bigr)\ge\alpha$, es decir, a $x\ge\mu+\sigma z_\alpha$. Para el ES, $E[L\mid L>\operatorname{VaR}_\alpha]=\mu+\sigma E[Z\mid Z>z_\alpha]$. Como $\phi'(z)=-z\,\phi(z)$,

$$
\int_{z_\alpha}^\infty z\,\phi(z)\,dz=\bigl[-\phi(z)\bigr]_{z_\alpha}^\infty=\phi(z_\alpha),
$$

y $P(Z>z_\alpha)=1-\alpha$. $\blacksquare$

∎

Con $\alpha=0{,}99$, $z_\alpha=2{,}3263$; con $\alpha=0{,}975$, $\phi(z_\alpha)/(1-\alpha)=2{,}3378$. El marco de riesgo de mercado de Basilea sustituyó el VaR por el ES al 97,5 % para captar mejor el riesgo de cola ([d352](https://www.bis.org/bcbs/publ/d352.htm)). En una normal, $\operatorname{ES}_{0{,}975}$ (2,3378 desviaciones) casi iguala a $\operatorname{VaR}_{0{,}99}$ (2,3263); con colas más pesadas puede quedar bastante por encima.

*Diagrama: **VaR y ES en la normal.** Con media cero y la desviación de la mesa (0,341 M), el VaR es una frontera y el ES es un promedio de lo que queda más allá de ella.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-1))

Los rendimientos diarios suelen tener **colas pesadas** (*heavy tails*): días extremos más frecuentes de lo que permite una normal. La alternativa más simple es la **t de Student**, con $\nu$ grados de libertad (*degrees of freedom*): cuanto menor $\nu$, más pesadas las colas. Para comparar con la normal **a igual varianza** hay que achicarla, porque la varianza de una t estándar $T_\nu$ es $\nu/(\nu-2)$ (si $\nu>2$).

**Teorema 3.3** (VaR y ES de la t de Student). Sea $L=\mu+\sigma\sqrt{\tfrac{\nu-2}{\nu}}\,T_\nu$ con $\nu>2$, de modo que $E[L]=\mu$ y $\operatorname{Var}(L)=\sigma^2$. Sean $t=t_\nu^{-1}(\alpha)$ el cuantil y $f_\nu$ la densidad de $T_\nu$. Entonces

$$
\operatorname{VaR}_\alpha=\mu+\sigma\sqrt{\tfrac{\nu-2}{\nu}}\,t,\qquad
\operatorname{ES}_\alpha=\mu+\sigma\sqrt{\tfrac{\nu-2}{\nu}}\,\frac{f_\nu(t)}{1-\alpha}\,\frac{\nu+t^2}{\nu-1}.\tag{3.2}
$$

**Demostración · [Teorema 3.3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-t).** El VaR es inmediato, por ser el cuantil invariante bajo transformaciones crecientes. Para el ES basta calcular $\int_t^\infty x f_\nu(x)\,dx$. La densidad es $f_\nu(x)=c\,(1+x^2/\nu)^{-(\nu+1)/2}$, de donde $f_\nu'(x)=-f_\nu(x)\,\frac{(\nu+1)x}{\nu+x^2}$. Entonces

$$
\frac{d}{dx}\bigl[(\nu+x^2)f_\nu(x)\bigr]=2x f_\nu(x)-(\nu+1)x f_\nu(x)=-(\nu-1)\,x f_\nu(x).
$$

Como $\nu>1$, $(\nu+x^2)f_\nu(x)\to0$ cuando $x\to\infty$, así que $\int_t^\infty x f_\nu=\frac{\nu+t^2}{\nu-1}f_\nu(t)$. Dividiendo por $1-\alpha$ y sumando la escala y la media queda el resultado. $\blacksquare$

∎

Al subir $\nu$, la t tiende a la normal. El laboratorio deja comparar las dos con la desviación de la mesa. Antes de abrir el resultado, apuesta.

> **Laboratorio interactivo: Apuesta y compara la normal con la t de Student a igual varianza: mueve los grados de libertad y el nivel de confianza**
>
> Arranca en ν = 3 y 99 %. Elige una respuesta y, después, mueve α. Sube ν a 30 y mira cómo se acercan. Compara también el ES.
>
> La desviación es la de la mesa, 0,341 M. Pérdida positiva. Cambia α y ν después de apostar.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-1

La respuesta es la parte menos intuitiva del capítulo. Con la varianza fija, «colas más pesadas» significa que la masa se corre hacia el centro y hacia los extremos a la vez: a niveles moderados el VaR de la t es **menor** que el normal y solo lejos, en la cola, lo supera. Con $\nu=3$ el cruce está cerca de $\alpha=0{,}982$; con $\nu=6$, cerca de 0,968. La tabla da el VaR en desviaciones estándar.

| α | normal | t(3) | t(6) | t(10) |
|---|---|---|---|---|
| 0,95 | 1,645 | 1,359 | 1,587 | 1,621 |
| 0,99 | 2,326 | 2,622 | 2,566 | 2,472 |
| 0,999 | 3,090 | 5,897 | 4,252 | 3,706 |

*Diagrama: **Las colas, en escala logarítmica.** La normal cae como una parábola; las t caen como una potencia, mucho más despacio.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-2))

**Ejemplo 3.4** (la mesa con colas pesadas). La desviación de la pérdida de la mesa es 0,341 M. Con normalidad, $\operatorname{VaR}_{0{,}99}=2{,}3263\cdot0{,}341=0{,}794$ M y $\operatorname{ES}_{0{,}99}=2{,}665\cdot0{,}341=0{,}910$ M. Con $t_4$ de la misma varianza, $\operatorname{VaR}_{0{,}99}=2{,}650\cdot0{,}341=0{,}904$ M: 14 % más. Al 99,9 % las cifras son 1,055 M (normal) y 1,732 M ($t_4$).

## El método delta-normal: la pérdida lineal y la forma cuadrática wᵀΣw

El método **delta-normal** (*delta-normal*, o de varianza-covarianza) pone dos supuestos: los cambios de los factores $\mathbf X$ son normales con media cero y covarianza $\Sigma$, y la pérdida es **lineal** en ellos. La linealidad se obtiene de las **deltas** (*delta*), las derivadas del valor respecto de cada factor. En el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html) salió la aproximación $L\approx-\mathbf b^\top\mathbf X$, con $\mathbf b$ el vector de exposiciones:

$$
\mathbf b=(17{,}94;\ 20{,}00;\ -222{,}59;\ -11{,}30).
$$

Las dos primeras son millones expuestos a cada unidad de rendimiento; las dos últimas, millones por unidad de tasa y de volatilidad (1 punto básico, pb, es 0,0001 unidades).

**Teorema 3.5** (VaR delta-normal). Si $\mathbf X\sim N(\mathbf 0,\Sigma)$ y $L=-\mathbf b^\top\mathbf X$, entonces $L\sim N(0,\sigma^2)$ con $\sigma^2=\mathbf b^\top\Sigma\,\mathbf b$, y

$$
\operatorname{VaR}_\alpha=z_\alpha\sqrt{\mathbf b^\top\Sigma\,\mathbf b},\qquad\operatorname{ES}_\alpha=\frac{\phi(z_\alpha)}{1-\alpha}\sqrt{\mathbf b^\top\Sigma\,\mathbf b}.\tag{3.3}
$$

**Demostración · [Teorema 3.5](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-delta).** Una combinación lineal de un vector normal es normal (ver [normal multivariante](https://aaramirez.github.io/mate-probabilidad/14-normal-multivariante.html)), con media $-\mathbf b^\top E[\mathbf X]=0$ y varianza $\mathbf b^\top\operatorname{Cov}(\mathbf X)\,\mathbf b$. El resto es [Teorema 3.2](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-normal) con $\mu=0$. $\blacksquare$

∎

La **forma cuadrática** $\mathbf w^\top\Sigma\mathbf w$ (aquí $\mathbf w=\mathbf b$) es la suma de dieciséis términos $w_iw_j\Sigma_{ij}$: cuatro cuadrados y seis pares contados dos veces. Los pares son la diversificación: un término negativo reduce la varianza y uno positivo la aumenta.

*Diagrama: **Delta-normal en cinco pasos:** de las posiciones a las exposiciones, de ahí a la desviación con $\Sigma$, y de la desviación al cuantil.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-3))

**Ejemplo 3.6** (el VaR de la mesa). Las desviaciones diarias son 1,25 %, 0,6 %, 6 pb y 0,8 puntos, y las correlaciones de acciones con las otras tres son 0,30, 0,25 y −0,70 (entre divisa, tasa y volatilidad: 0,10, −0,20 y −0,20). Con ellas, $\mathbf b^\top\Sigma\mathbf b=0{,}11655$, $\sigma=0{,}3414$ M y $\operatorname{VaR}_{0{,}99}=2{,}3263\cdot0{,}3414=0{,}794$ M; el $\operatorname{ES}_{0{,}975}$ es 0,798 M.

> **Laboratorio interactivo: Delta-normal paso a paso: mueve exposiciones, volatilidad y correlaciones y mira la varianza de la mesa y su VaR**
>
> Arranca en la mesa (VaR 0,794 M). Apuesta sobre la correlación entre las acciones y la volatilidad implícita, habilita el deslizador y muévelo. Lleva la exposición neta a las acciones hasta 0 o negativa y busca dónde el VaR es mínimo.
>
> La correlación se habilita al apostar. La tabla de términos cruzados aparece entonces.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-2

La tabla de términos cuadráticos es lo que hay detrás del número.

*Diagrama: **Los dieciséis sumandos de $\mathbf b^\top\Sigma\mathbf b$.** El color dice si el par agrega o resta riesgo; el más fuerte fuera de la diagonal une acciones y volatilidad.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-4))

El par acciones-volatilidad es **positivo**, aunque la correlación sea negativa: la exposición a las acciones es positiva y la de la volatilidad negativa (con opciones vendidas, una subida de la volatilidad es una pérdida), así que el producto $b_1b_4\rho$ es $(+)(-)(-)>0$. Cuando las acciones caen la volatilidad tiende a subir y las dos cosas duelen a la vez. Sin esa correlación el VaR sería 0,691 M.

**Observación 3.7** (la correlación no decide sola). El signo de un término de diversificación es el de $b_i\,b_j\,\rho_{ij}$, no el de $\rho_{ij}$. Dos factores con correlación negativa pueden aumentar el riesgo si las exposiciones tienen signos opuestos.

## La matriz de covarianzas: estimación, definida positiva y reducción por componentes principales (las componentes están en Análisis multivariante)

Con $d$ factores, $\Sigma$ tiene $d$ varianzas y $d(d-1)/2$ correlaciones: con 4 factores son 10 números; con 500, 125 250. Con datos $\mathbf x_1,\dots,\mathbf x_n$ se estima con

$$
\hat\Sigma=\frac1{n-1}\sum_{t=1}^n(\mathbf x_t-\bar{\mathbf x})(\mathbf x_t-\bar{\mathbf x})^\top .\tag{3.4}
$$

El resultado depende de la ventana. Con `mercado()`, 2 000 días simulados que incluyen una crisis de 40 días, el VaR delta-normal de la mesa sale 0,848 M con todos los días, 1,027 M con los últimos 500, 0,808 M con los últimos 250 y 0,764 M con los primeros 1 700, que no tienen crisis. El banco usa $\Sigma$ de calma (0,794 M). La ventana es una decisión, no un dato. La versión con pesos decrecientes, **EWMA** (*exponentially weighted moving average*, promedio móvil con pesos exponenciales), y los modelos **GARCH** (*generalized autoregressive conditional heteroskedasticity*, varianza condicional que depende de su pasado) están en el [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html).

Para que $\mathbf w^\top\Sigma\mathbf w$ sea una varianza, $\Sigma$ no puede dar números negativos.

**Proposición 3.8** (cuándo la covarianza muestral es definida positiva). $\hat\Sigma$ es **semidefinida positiva** (*positive semidefinite*) siempre. Es **definida positiva** (*positive definite*), es decir, $\mathbf a^\top\hat\Sigma\mathbf a>0$ para todo $\mathbf a\ne\mathbf 0$, si y solo si ninguna combinación $\mathbf a^\top\mathbf x_t$ no nula es constante en la muestra. Si $n\le d$, no lo es.

**Demostración · [Proposición 3.8](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-definida).** Para todo $\mathbf a$, $\mathbf a^\top\hat\Sigma\mathbf a=\frac1{n-1}\sum_t\bigl(\mathbf a^\top(\mathbf x_t-\bar{\mathbf x})\bigr)^2\ge0$. La suma es cero exactamente cuando $\mathbf a^\top\mathbf x_t=\mathbf a^\top\bar{\mathbf x}$ para todo $t$. Las $n$ desviaciones $\mathbf x_t-\bar{\mathbf x}$ suman cero, así que generan un espacio de dimensión a lo sumo $n-1$. Si $n\le d$, esa dimensión es menor que $d$ y hay un $\mathbf a\neq\mathbf 0$ ortogonal a todas. $\blacksquare$

∎

El problema aparece también al **editar** una matriz a mano: en la mesa, la correlación acciones-volatilidad puede ir de −0,99 a 0,79 con las demás fijas; fuera de ese rango no hay ninguna distribución con esas correlaciones, y el VaR podría pedir la raíz de un número negativo. Los sistemas comprueban los autovalores y, si alguno es negativo, «reparan» la matriz (por ejemplo, recortando autovalores).

Cuando los factores son muchos y se mueven juntos, se resumen con **componentes principales** (PCA, *principal component analysis*), que son las direcciones $\mathbf e_j$ de la matriz: $\Sigma\mathbf e_j=\lambda_j\mathbf e_j$ con $\lambda_1\ge\lambda_2\ge\dots$ (la teoría está en [componentes principales](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html)).

**Proposición 3.9** (varianza de la cartera por componentes). Para toda $\mathbf w$, $\mathbf w^\top\Sigma\mathbf w=\sum_{j=1}^d\lambda_j(\mathbf e_j^\top\mathbf w)^2$. Conservar las $k$ primeras da $\sum_{j\le k}\lambda_j(\mathbf e_j^\top\mathbf w)^2\le\mathbf w^\top\Sigma\mathbf w$.

**Demostración · [Proposición 3.9](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-pca).** Como $\Sigma$ es simétrica, $\Sigma=\sum_j\lambda_j\mathbf e_j\mathbf e_j^\top$ con $\mathbf e_j$ ortonormales. Multiplicando por $\mathbf w$ a ambos lados se obtiene la igualdad. Los sumandos omitidos son no negativos porque $\lambda_j\ge0$. $\blacksquare$

∎

La curva de tasas del curso tiene **20 plazos** (vértices), de 3 meses a 30 años. El porcentaje $\sum_{j\le k}\lambda_j/\operatorname{tr}\Sigma$ dice cuánto de la varianza **de la curva** explican $k$ componentes; con tres llega al 99,5 %. Que una cartera pierda poco al usar solo esas tres es otra cuestión, porque depende de $\mathbf w$. Las posiciones del laboratorio son de ensayo.

> **Laboratorio interactivo: Componentes principales de la curva: conserva k componentes y mira cuánto VaR queda para tres posiciones**
>
> Arranca en el bono de la mesa. Apuesta sobre la mariposa (compra el plazo central y vende los extremos) y compruébalo. Compara después las tres posiciones con k = 1, 2 y 3.
>
> Cambios diarios simulados de la curva (1 000 días). Las posiciones de ensayo son ficticias; VaR al 99 % con medias cero.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-3

*Diagrama: **Tres formas de moverse la curva:** subir o bajar entera (nivel), inclinarse (pendiente) y curvarse (curvatura).* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-5))

El bono de la mesa conserva casi todo su VaR (0,334 de 0,336 M) con un solo componente: tiene casi todo en un plazo y se mueve con el nivel. La posición de pendiente (VaR 0,128 M) se queda en 0,002 M con uno y sube a 0,124 M con dos. La mariposa (0,032 M) conserva 0,002 M con uno, 0,014 M con tres y 0,024 M con diez. Explicar el 99,5 % de la curva no garantiza nada sobre una cartera hecha para ser insensible a los primeros componentes: **la reducción se valida contra la cartera**, no solo contra los factores.

## El método delta-gamma: la pérdida como forma cuadrática de normales y su distribución (las formas cuadráticas están en Probabilidad)

Las deltas son la pendiente en el punto de partida. Con opciones, la pendiente cambia al moverse los factores: la **gamma** (*gamma*) es la segunda derivada. El método **delta-gamma** conserva el segundo orden de la expansión de Taylor:

$$
L\approx-\Bigl(\mathbf b^\top\mathbf X+\tfrac12\mathbf X^\top G\,\mathbf X\Bigr),\tag{3.5}
$$

con $G=\operatorname{diag}(-208{,}15;\ 20;\ 1\,250{,}62;\ 0)$ en la mesa. $\mathbf X$ sigue siendo normal, pero $L$ ya no lo es: es una **forma cuadrática** de normales (ver [formas cuadráticas](https://aaramirez.github.io/mate-probabilidad/16-formas-cuadraticas.html)).

El laboratorio compara el delta-normal con la **revaluación completa** (*full revaluation*): sortear escenarios, volver a valorar cada posición y leer el cuantil.

> **Laboratorio interactivo: Delta-gamma a prueba: apuesta sobre el delta-normal y compáralo con la revaluación completa y con Cornish-Fisher**
>
> Arranca con las 0,6 M de opciones vendidas de la mesa. Apuesta antes de ver nada. Después mueve el número de opciones hasta valores negativos (compradas) y sube el nivel a 99,9 %.
>
> 100 000 escenarios de los cuatro factores, normales con la covarianza Σ. Cornish-Fisher se explica en la sección siguiente.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-4

*Diagrama: **La pérdida cuando solo se mueven las acciones.** La recta delta, la parábola delta-gamma y la revaluación completa coinciden cerca de cero y se separan en los extremos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-6))

La recta delta se queda por debajo de las pérdidas en los dos sentidos: ante una caída de 10 %, la mesa pierde 2,59 M y la recta dice 1,79; ante una subida de 10 %, la mesa gana solo 0,64 M y la recta promete 1,79. La razón es la **gamma negativa** (*negative gamma*) de quien ha vendido opciones: la exposición a las acciones crece cuando caen y se reduce cuando suben.

Para calcular la distribución de [(3.5)](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#eq:rf03-dg) se cambia de variables. Sea $\Sigma=CC^\top$ (factorización de Cholesky) y $\mathbf X=C\mathbf Z$ con $\mathbf Z\sim N(\mathbf 0,I)$. La matriz $C^\top GC$ es simétrica: $C^\top GC=P\,\Lambda P^\top$ con $P$ ortogonal y $\Lambda=\operatorname{diag}(\lambda_j)$.

**Teorema 3.10** (forma canónica y momentos de la pérdida delta-gamma). Con $\mathbf Y=P^\top\mathbf Z\sim N(\mathbf 0,I)$ y $\mathbf d=P^\top C^\top\mathbf b$, se tiene $L=-\sum_j\bigl(d_jY_j+\tfrac12\lambda_jY_j^2\bigr)$, y

$$
E[L]=-\tfrac12\operatorname{tr}(G\Sigma),\qquad\operatorname{Var}(L)=\mathbf b^\top\Sigma\,\mathbf b+\tfrac12\operatorname{tr}\bigl((G\Sigma)^2\bigr).\tag{3.6}
$$

**Demostración · [Teorema 3.10](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-canonica).** Sustituyendo, $\mathbf b^\top\mathbf X=\mathbf b^\top CP\mathbf Y=\mathbf d^\top\mathbf Y$ y $\mathbf X^\top G\mathbf X=\mathbf Y^\top P^\top C^\top GCP\mathbf Y=\mathbf Y^\top\Lambda\mathbf Y$. $\mathbf Y$ es normal estándar porque $P$ es ortogonal. Los sumandos son independientes, de modo que media y varianza se suman. Para $Y\sim N(0,1)$: $E[Y^2]=1$, $\operatorname{Var}(Y^2)=E[Y^4]-1=2$ y $\operatorname{Cov}(Y,Y^2)=E[Y^3]=0$. Así

$$
E[L]=-\tfrac12\sum_j\lambda_j,\qquad\operatorname{Var}(L)=\sum_j\Bigl(d_j^2+\tfrac14\lambda_j^2\cdot2\Bigr)=\sum_jd_j^2+\tfrac12\sum_j\lambda_j^2.
$$

Ahora $\sum_j\lambda_j=\operatorname{tr}(C^\top GC)=\operatorname{tr}(GCC^\top)=\operatorname{tr}(G\Sigma)$; $\sum_j\lambda_j^2=\operatorname{tr}\bigl((C^\top GC)^2\bigr)=\operatorname{tr}\bigl((G\Sigma)^2\bigr)$, y $\sum_jd_j^2=\mathbf d^\top\mathbf d=\mathbf b^\top CC^\top\mathbf b=\mathbf b^\top\Sigma\mathbf b$. $\blacksquare$

∎

**Proposición 3.11** (función generatriz de la pérdida). Si $1+s\lambda_j>0$ para todo $j$,

$$
E\bigl[e^{sL}\bigr]=\prod_{j}(1+s\lambda_j)^{-1/2}\exp\!\Bigl(\frac{s^2d_j^2}{2(1+s\lambda_j)}\Bigr).\tag{3.7}
$$

**Demostración · [Proposición 3.11](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-generatriz).** Por independencia basta un sumando: $E[e^{-s(dY+\lambda Y^2/2)}]=\int\frac1{\sqrt{2\pi}}\exp\!\bigl(-\tfrac12(1+s\lambda)y^2-sdy\bigr)dy$. Con $a=1+s\lambda>0$ se completa el cuadrado: $-\tfrac a2y^2-sdy=-\tfrac a2\bigl(y+\tfrac{sd}a\bigr)^2+\tfrac{s^2d^2}{2a}$. La integral gaussiana vale $a^{-1/2}$ y queda el producto. $\blacksquare$

∎

La función generatriz identifica la distribución. Invertirla por Fourier (con la función característica, $s=it$) da el cuantil exacto de la aproximación cuadrática; la inversión se cita, no se desarrolla. En la mesa, los autovalores son $\lambda\approx(-0{,}032;\ 0;\ 0{,}0004;\ 0{,}0007)$: uno negativo domina, y en la pérdida $L=-\sum(\dots)$ produce cola larga hacia las pérdidas.

*Diagrama: **Tres rutas al cuantil delta-gamma** y una referencia que no usa la aproximación.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-7))

## Aproximaciones de Cornish-Fisher y por momentos para el cuantil delta-gamma

Una alternativa barata es usar solo los **momentos**. Los **cumulantes** (*cumulants*) $\kappa_r$ son las derivadas de $\ln E[e^{sL}]$ en $s=0$: $\kappa_1$ es la media y $\kappa_2$ la varianza. El **sesgo** (*skewness*) es $\gamma_1=\kappa_3/\kappa_2^{3/2}$ y la **curtosis en exceso** (*excess kurtosis*) $\gamma_2=\kappa_4/\kappa_2^2$; en una normal ambos son cero.

**Proposición 3.12** (cumulantes de la pérdida delta-gamma). Para $r\ge2$, con $A=G\Sigma$:

$$
\kappa_r=(-1)^r\Bigl[\tfrac{(r-1)!}2\operatorname{tr}(A^r)+\tfrac{r!}2\,\mathbf b^\top\Sigma A^{r-2}\mathbf b\Bigr].\tag{3.8}
$$

**Demostración · [Proposición 3.12](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-cumulantes).** Por [(3.7)](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#eq:rf03-mgf), $\ln E[e^{sL}]=\sum_j\bigl[-\tfrac12\ln(1+s\lambda_j)+\tfrac{s^2d_j^2}{2(1+s\lambda_j)}\bigr]$. Se expande en serie: $-\tfrac12\ln(1+s\lambda)=\sum_{r\ge1}\frac{(-1)^r\lambda^r}{2r}s^r$, y $\frac{s^2d^2}{2(1+s\lambda)}=\frac{d^2}2\sum_{r\ge2}(-\lambda)^{r-2}s^r$. El cumulante $\kappa_r$ es $r!$ por el coeficiente de $s^r$: para $r\ge2$,

$$
\kappa_r=(-1)^r\sum_j\Bigl[\tfrac{(r-1)!}{2}\lambda_j^r+\tfrac{r!}{2}d_j^2\lambda_j^{r-2}\Bigr].
$$

Por último, $\sum_j\lambda_j^r=\operatorname{tr}(A^r)$ y $\sum_jd_j^2\lambda_j^{r-2}=\mathbf b^\top C(C^\top GC)^{r-2}C^\top\mathbf b=\mathbf b^\top\Sigma A^{r-2}\mathbf b$. $\blacksquare$

∎

En la mesa: media 0,0157, desviación 0,3422, sesgo 0,204, curtosis en exceso 0,078.

La forma más simple «por momentos» es una normal con esa media y esa desviación: $0{,}0157+2{,}3263\cdot0{,}3422=0{,}812$ M al 99 %. La **expansión de Cornish-Fisher** corrige además el cuantil con sesgo y curtosis. Con $z=z_\alpha$:

$$
w_\alpha=z+\frac{(z^2-1)\gamma_1}{6}+\frac{(z^3-3z)\gamma_2}{24}-\frac{(2z^3-5z)\gamma_1^2}{36},\qquad\widehat{\operatorname{VaR}}_\alpha=\kappa_1+\sqrt{\kappa_2}\,w_\alpha .\tag{3.9}
$$

Se obtiene invirtiendo la expansión de Edgeworth de la distribución (se cita). Es una serie truncada: no garantiza nada, y con sesgo o curtosis grandes puede dejar de ser creciente en $\alpha$, lo que no tiene sentido para un cuantil.

**Ejemplo 3.13** (Cornish-Fisher al 99 %). Con $z=2{,}3263$, los tres términos son $+0{,}150$ (sesgo), $+0{,}018$ (curtosis) y $-0{,}016$ (sesgo al cuadrado): $w=2{,}479$ y $\operatorname{VaR}=0{,}0157+0{,}3422\cdot2{,}479=0{,}864$ M. La revaluación completa con un millón de escenarios da 0,840 M: Cornish-Fisher se pasa un poco y el delta-normal (0,794) se queda corto.

*Diagrama: **Del delta-normal a Cornish-Fisher, término a término.** El sesgo es la corrección grande.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-8))

| método | VaR 99 % (M) | VaR 99,9 % (M) |
|---|---|---|
| delta-normal | 0,794 | 1,055 |
| delta-gamma simulado | 0,863 | 1,174 |
| delta-gamma Cornish-Fisher | 0,864 | 1,178 |
| revaluación completa | 0,840 | 1,127 |

Delta-gamma se pasa porque Taylor de segundo orden deja fuera términos de tercero y los cruces (por ejemplo, entre precio y volatilidad de la opción). El error de las aproximaciones y el de la revaluación simulada son distintos: el primero no baja por sortear más escenarios.

### Práctica (en la terminal): El VaR de un fondo con opciones vendidas: delta-normal, delta-gamma y revaluación completa

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. Calcularás el VaR al 99 % de la parte de acciones de la mesa (fondo de 40 M con 0,6 M de opciones vendidas), con dos factores, y lo compararás con 10 000 escenarios de revaluación completa.

```
# Windows (PowerShell)
cd $HOME\rfin
.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
```

1. Guarda este programa como `var_opciones.py`.

```
"""Cap. 3: VaR de un fondo de acciones con opciones de compra vendidas. Uso: python var_opciones.py"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import rf

FONDO, N_CALLS = 0.4, 0.6          # millones de participaciones y de opciones vendidas
S0, K, T, R, VOL = rf.S0, rf.K, rf.T_OP, rf.Y0, rf.VOL0
# dos factores: rendimiento log de las acciones y cambio de la volatilidad implícita
SIGMA = rf.SIGMA[np.ix_([0, 3], [0, 3])]
NIVEL = 0.99

delta, gamma, vega = rf.griegas()
b = np.array([(FONDO - N_CALLS * delta) * S0, -N_CALLS * vega])
G = np.diag([(FONDO - N_CALLS * delta) * S0 - N_CALLS * gamma * S0**2, 0.0])

def perdida(x):
    """Revaluación completa (M) de cada escenario."""
    s, v = S0 * np.exp(x[:, 0]), np.maximum(VOL + x[:, 1], 0.01)
    return -FONDO * (s - S0) + N_CALLS * (rf.bs_call(s, K, T, R, v) - rf.bs_call(S0, K, T, R, VOL))

rng = np.random.default_rng(2026)
x = rng.multivariate_normal([0, 0], SIGMA, 10_000)
completa = perdida(x)
aprox = -(x @ b + 0.5 * np.einsum("ij,jk,ik->i", x, G, x))

sd = np.sqrt(b @ SIGMA @ b)
print(f"exposición neta a las acciones: {b[0]:.2f} M;  vega: {b[1]:.2f} M por unidad de volatilidad")
print(f"delta-normal                 {stats.norm.ppf(NIVEL) * sd:.3f} M")
print(f"delta-gamma, 10 000 sorteos  {np.quantile(aprox, NIVEL):.3f} M")
print(f"revaluación completa         {np.quantile(completa, NIVEL):.3f} M")

plt.hist(completa, bins=60, density=True, alpha=0.6, label="revaluación completa")
u = np.linspace(completa.min(), completa.max(), 300)
plt.plot(u, stats.norm.pdf(u, 0, sd), label="delta-normal")
plt.axvline(np.quantile(completa, NIVEL), color="black", label="VaR completo")
plt.axvline(stats.norm.ppf(NIVEL) * sd, color="black", linestyle=":", label="VaR delta-normal")
plt.xlabel("pérdida de un día (M)")
plt.legend()
plt.savefig("var_opciones.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python var_opciones.py

# macOS y Linux
python3 var_opciones.py
```

3. Cambia `N_CALLS` a `-0.6` (opciones compradas) y vuelve a correr.

**Qué observar:** con las opciones vendidas, el delta-normal da 0,686 M, delta-gamma 0,776 M y la revaluación completa 0,749 M. Con gamma negativa, el delta-normal se equivoca **por debajo**; delta-gamma corrige de más. El histograma tiene la cola de pérdidas más larga que la normal. Con las opciones compradas el error cambia de sentido. `np.quantile` interpola entre observaciones, así que difiere un poco del cuantil empírico del curso.

## Escalado temporal: la regla de la raíz del tiempo, sus supuestos y cuándo falla

Los límites se fijan a un día, pero vender la mesa puede tardar diez. La salida habitual es la **regla de la raíz del tiempo** (*square-root-of-time rule*): multiplicar el VaR diario por $\sqrt h$.

**Proposición 3.14** (regla de la raíz). Si las pérdidas diarias $L_1,\dots,L_h$ son independientes, normales, de media cero y la misma varianza $\sigma^2$, entonces $\operatorname{VaR}_\alpha(L_1+\dots+L_h)=\sqrt h\,\operatorname{VaR}_\alpha(L_1)$.

**Demostración · [Proposición 3.14](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-raiz).** Una suma de normales independientes es normal, con media 0 y varianza $h\sigma^2$. Su cuantil es $z_\alpha\sqrt h\,\sigma$ y $z_\alpha\sigma$ es el VaR de un día. $\blacksquare$

∎

La prueba usa cuatro cosas: **independencia**, **normalidad**, **media cero** y **varianza constante**. La última es la que la volatilidad en rachas del [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) rompe. En el laboratorio las acciones siguen un GARCH(1,1), $\sigma^2_{t+1}=\omega+\alpha_1r_t^2+\beta_1\sigma_t^2$, con varianza de largo plazo $\omega/(1-\alpha_1-\beta_1)$; se conoce la volatilidad de mañana y la pregunta es qué pasa con la suma de $h$ días.

> **Laboratorio interactivo: La raíz del tiempo a prueba: un GARCH con semilla, en calma o tras un choque**
>
> Arranca con persistencia 0,90 y volatilidad de mañana igual a la de largo plazo. Apuesta, mira el factor 2 y luego sube la persistencia a 0,98. Baja el factor a 0,5 (calma).
>
> Acciones con GARCH(1,1) normal: α₁ = 0,095, varianza de largo plazo 1,82 (%²), como en el cap. 2. 60 000 trayectorias; VaR al 99 %, en % de la posición.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-5

*Diagrama: **Cuándo la raíz se queda corta.** Por encima de la línea la regla subestima; por debajo, sobreestima.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-9))

En calma ($\text{factor}<1$) la varianza **sube** hacia su nivel de largo plazo y la raíz se queda corta. Tras un choque la varianza baja, lo que empuja hacia «se pasa»; pero la suma de rendimientos con volatilidad aleatoria tiene colas más pesadas que una normal, lo que empuja al otro lado. Con persistencia 0,90 y factor 2 gana la reversión y el cociente es 0,90; con 0,98, la varianza tarda tanto en volver que gana la cola (1,02). No hay un signo general. Otros supuestos que fallan:

- **Autocorrelación.** Si las pérdidas tienen media cero, varianza $\sigma^2$ y $\operatorname{Cov}(L_i,L_j)=\sigma^2\rho^{|i-j|}$, entonces $\operatorname{Var}\bigl(\sum_{i\le h}L_i\bigr)=\sigma^2\Bigl[h+2\sum_{k=1}^{h-1}(h-k)\rho^k\Bigr]$, porque hay $h$ varianzas y $h-k$ pares a distancia $k$, contados dos veces. Con $h=10$ y $\rho=0{,}1$ la desviación es 3,46 veces la diaria, no 3,16; con $\rho=-0{,}1$, 2,89.
- **Media.** El término $\mu h$ escala con $h$, no con $\sqrt h$; a un día es despreciable, a un año no.
- **No linealidad.** La cartera se revalúa con los movimientos de diez días, no con los de uno. Si se multiplica $\Sigma$ por 10 y se revalúa la mesa completa, el VaR 99 % sale cerca de 2,87 M; el delta-normal escalado da 2,51 M y la raíz aplicada a la revaluación diaria, 2,66 M. El efecto de la gamma **no** escala con $\sqrt h$: en [(3.6)](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#eq:rf03-momentos), la media crece como $h$.
- **Liquidez.** Cada posición puede tardar distinto en venderse; el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html) lo trata con horizontes de liquidez.

## VaR marginal, incremental y por componentes en el caso normal

Fausto no pregunta solo cuánto se puede perder, sino **de dónde sale**. Con $L=\sum_iL_i$ y la cartera normal, hay tres medidas:

**Definición 3.15** (VaR marginal, incremental y por componentes). Sea $\mathbf w$ el vector de exposiciones y $\operatorname{VaR}(\mathbf w)=z_\alpha\sqrt{\mathbf w^\top\Sigma\mathbf w}$. El **VaR marginal** (*marginal VaR*) de la exposición $i$ es $\partial\operatorname{VaR}/\partial w_i$; el **VaR por componentes** (*component VaR*) es $C_i=w_i\,\partial\operatorname{VaR}/\partial w_i$; el **VaR incremental** (*incremental VaR*) de una posición es el VaR con ella menos el VaR sin ella.

**Teorema 3.16** (los componentes suman). Si $\sigma=\sqrt{\mathbf w^\top\Sigma\mathbf w}>0$, entonces

$$
\frac{\partial\operatorname{VaR}}{\partial w_i}=z_\alpha\frac{(\Sigma\mathbf w)_i}{\sigma},\qquad\sum_iC_i=\operatorname{VaR}(\mathbf w).\tag{3.10}
$$

**Demostración · [Teorema 3.16](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-euler).** Como $\Sigma$ es simétrica, $\partial(\mathbf w^\top\Sigma\mathbf w)/\partial w_i=2(\Sigma\mathbf w)_i$, y por la regla de la cadena $\partial\sigma/\partial w_i=(\Sigma\mathbf w)_i/\sigma$. Entonces $\sum_iC_i=\frac{z_\alpha}{\sigma}\sum_iw_i(\Sigma\mathbf w)_i=\frac{z_\alpha}{\sigma}\,\mathbf w^\top\Sigma\mathbf w=z_\alpha\sigma$. $\blacksquare$

∎

Es el teorema de Euler: $\sigma(\lambda\mathbf w)=\lambda\sigma(\mathbf w)$, así que la función es homogénea de grado 1 y la suma de $w_i$ por su derivada la reconstruye. Cuando los $w_i$ son posiciones enteras (un vector de exposiciones por posición $p$), se define $C_p=z_\alpha\,\mathbf w_p^\top\Sigma\mathbf w/\sigma$ y la suma también vale. La asignación de capital por contribuciones está en el [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html).

> **Laboratorio interactivo: VaR por componentes: agrega, quita o escala posiciones y mira que las contribuciones suman el VaR total**
>
> Arranca con la mesa completa. Apuesta antes de ver el reparto. Después desmarca o escala posiciones, mira cómo cambia el reparto de las demás y compara componente con incremental.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-6

*Diagrama: **El VaR repartido entre factores.** La cascada llega a 0,794 M; los VaR aislados sumarían 1,322 M.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-10))

Por factor, los componentes son 0,443 (acciones), 0,157 (divisa), 0,043 (tasa) y 0,151 (volatilidad), y suman 0,794. Los VaR **aislados** (solo un factor) son 0,522, 0,279, 0,311 y 0,210 y suman 1,322: la diferencia es la diversificación. Por **posición**:

| posición | aislado | componente | incremental |
|---|---|---|---|
| fondo de acciones | 1,163 | 0,989 | 0,151 |
| euros | 0,279 | 0,157 | 0,116 |
| bono del Estado | 0,311 | 0,043 | −0,017 |
| opciones vendidas | 0,517 | −0,394 | −0,440 |
| suma | 2,270 | 0,794 | −0,190 |

Las opciones tienen componente negativo: compensan parte del fondo. El bono tiene componente **positivo** e incremental **negativo**: a los niveles actuales agrega un poco de riesgo en el margen, pero quitarlo entero sube el VaR, porque sus términos cruzados restan. El componente describe el margen; el incremental, una decisión grande, y **no suman** el total.

**Corolario 3.17** (la cobertura que minimiza el riesgo). Si $\Sigma$ es definida positiva, la exposición $w_i$ que minimiza $\operatorname{VaR}(\mathbf w)$ con las demás fijas es $w_i^\star=-\sum_{j\ne i}\Sigma_{ij}w_j/\Sigma_{ii}$, y ahí su componente es cero.

**Demostración · [Corolario 3.17](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-cobertura).** $\mathbf w^\top\Sigma\mathbf w$ como función de $w_i$ es una parábola con coeficiente $\Sigma_{ii}>0$. Su mínimo anula la derivada $2(\Sigma\mathbf w)_i=0$, que da $w_i^\star$. Ahí $\partial\operatorname{VaR}/\partial w_i=0$, así que $C_i=0$. $\blacksquare$

∎

En la mesa, la exposición neta a las acciones que minimiza el VaR es −5,27 M, con un VaR de 0,419 M.

> **En la práctica.** Los sistemas de riesgo calculan cada día el VaR con la matriz de covarianzas de sus factores, y el reporte no muestra solo el total: muestra los componentes por mesa o por factor, para saber qué cambió y dónde cubrir. El método delta-normal es rápido y barato; para libros con opciones se usan delta-gamma o la revaluación completa (ver el [cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html)). Bibliotecas abiertas como `scipy` (cuantiles, t), `numpy` (matrices, autovalores) y, para revaluar instrumentos, QuantLib o el **ORE** (*Open Source Risk Engine*, motor de riesgo de código abierto) hacen estas piezas. El marco de riesgo de mercado de Basilea, la **FRTB** (*Fundamental Review of the Trading Book*, revisión de la cartera de negociación), usa el ES y horizontes de liquidez; ver el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html).

## Ejercicios

**Ejercicio 3.1** ★☆☆. Calcula el VaR delta-normal de la mesa al 95 % y al 99,9 % con $\sigma=0{,}3414$ M.

**Pista.** $z_{0{,}95}=1{,}6449$ y $z_{0{,}999}=3{,}0902$.

**Solución.** $1{,}6449\cdot0{,}3414=0{,}562$ M y $3{,}0902\cdot0{,}3414=1{,}055$ M.

**Ejercicio 3.2** ★☆☆. El VaR diario al 99 % de una posición lineal es 0,794 M. Bajo la regla de la raíz, ¿cuánto es a 10 días? Di qué supuestos usaste.

**Pista.** Multiplica por $\sqrt{10}=3{,}162$.

**Solución.** $0{,}794\cdot3{,}162=2{,}511$ M, con pérdidas independientes, normales, de media cero, varianza constante y cartera lineal.

**Ejercicio 3.3** ★★☆. Demuestra que el VaR delta-normal de una cartera de dos posiciones no supera la suma de sus VaR aislados.

**Pista.** Compara $a^2+b^2+2\rho ab$ con $(a+b)^2$, donde $a,b$ son las desviaciones de cada posición.

**Solución.** $\sigma^2=a^2+b^2+2\rho ab\le a^2+b^2+2ab=(a+b)^2$ porque $\rho\le1$ y $a,b\ge0$. Multiplicando por $z_\alpha>0$ (con $\alpha>1/2$) se obtiene la desigualdad. Con $\Sigma$ general vale por la desigualdad triangular de la norma $\|\mathbf w\|_\Sigma$.

**Ejercicio 3.4** ★★☆. Demuestra que $\operatorname{ES}_\alpha\ge\operatorname{VaR}_\alpha$ para la normal, y calcula la razón al 99 %.

**Pista.** El ES es el promedio de $\operatorname{VaR}_u$ para $u\ge\alpha$.

**Solución.** $\operatorname{VaR}_u=\mu+\sigma z_u$ es creciente en $u$, así que su promedio en $[\alpha,1]$ no es menor que $\operatorname{VaR}_\alpha$. Con $\mu=0$, la razón es $\phi(z_{0{,}99})/(0{,}01\cdot z_{0{,}99})=2{,}665/2{,}326=1{,}146$.

**Ejercicio 3.5** ★★☆. Para la mesa, ¿cuánto baja el VaR si se redujera un 1 % la exposición a la divisa? Usa el VaR marginal $0{,}00785$ M por millón.

**Pista.** El cambio es aproximadamente el marginal por el cambio de la exposición.

**Solución.** El cambio de exposición es $-0{,}2$ M y $\Delta\operatorname{VaR}\approx0{,}00785\cdot(-0{,}2)=-0{,}0016$ M, unos 1 570 dólares. La aproximación es de primer orden.

**Ejercicio 3.6** ★★★. Demuestra que para $L=-\tfrac12\lambda Y^2$ con $\lambda<0$ e $Y\sim N(0,1)$, $\operatorname{VaR}_\alpha=\tfrac12|\lambda|\,\chi^2_{1,\alpha}$, y compáralo con la normal con la misma media y varianza al 99 %.

**Pista.** $Y^2\sim\chi^2_1$; la media de $L$ es $-\lambda/2$ y la varianza $\lambda^2/2$.

**Solución.** $L=\tfrac{|\lambda|}2Y^2$, una transformación creciente de $Y^2$, así que el VaR es $\tfrac{|\lambda|}2\chi^2_{1,\alpha}$, con $\chi^2_{1,0{,}99}=6{,}635$: $3{,}317|\lambda|$. La normal con media $|\lambda|/2$ y desviación $|\lambda|/\sqrt2$ da $|\lambda|(0{,}5+2{,}3263\cdot0{,}7071)=2{,}145|\lambda|$: se queda muy corta. El sesgo es $\sqrt8$.

**Ejercicio 3.7** ★★★. Demuestra que, con $\mathbf X$ normal de media cero, $E\bigl[-w_iX_i\mid L=\operatorname{VaR}_\alpha\bigr]=C_i$, donde $L=-\mathbf w^\top\mathbf X$.

**Pista.** El par $(-w_iX_i,L)$ es normal bivariado; usa la esperanza condicional lineal.

**Solución.** $\operatorname{Cov}(-w_iX_i,L)=w_i(\Sigma\mathbf w)_i$ y $\operatorname{Var}(L)=\sigma^2$, así que $E[-w_iX_i\mid L=\ell]=\frac{w_i(\Sigma\mathbf w)_i}{\sigma^2}\ell$. Con $\ell=z_\alpha\sigma$ queda $z_\alpha w_i(\Sigma\mathbf w)_i/\sigma=C_i$.

**Ejercicio 3.8** ★☆☆. Con 500 factores, ¿cuántos parámetros tiene $\Sigma$? ¿Puede ser definida positiva la covarianza muestral con 250 días?

**Pista.** Cuenta varianzas y pares.

**Solución.** $500+500\cdot499/2=125\,250$. No: por [Proposición 3.8](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-definida), con $n=250\le d=500$ no es definida positiva.

## Con la IA

### Prompt para la IA: Audita mi VaR paramétrico

```
Te doy las exposiciones, la covarianza, el nivel y el horizonte con que calculé un VaR. Haz de auditor: pregúntame, de a una, qué supuesto de linealidad, normalidad e independencia estoy usando, cómo lo comprobé y qué pasa con las posiciones no lineales. Pídeme los números y no inventes los tuyos.
```

### Prompt para la IA: Otro ejercicio delta-gamma

```
Inventa una cartera de una acción con opciones compradas o vendidas, con datos ficticios, y guíame paso a paso hasta el VaR delta-gamma por Cornish-Fisher. No me des el resultado hasta que yo proponga el mío.
```

## La idea clave

Si la pérdida es lineal en factores normales, el VaR es un múltiplo de la desviación estándar, $z_\alpha\sqrt{\mathbf b^\top\Sigma\mathbf b}$; todo lo demás es corrección. Las colas pesadas cambian el multiplicador y no siempre hacia arriba; las opciones piden la forma delta-gamma y Cornish-Fisher o la revaluación; el horizonte pide revisar los supuestos de la raíz; y las contribuciones de Euler dicen dónde está el riesgo.

*Si la pérdida es lineal en factores normales, el VaR es un múltiplo de la desviación estándar; todo lo demás es corrección.*

## Pruébate

### Pruébate

- **¿Qué dos supuestos hace el método delta-normal?**
  Respuesta: Factores normales y pérdida lineal en ellos.
- **¿Puede una correlación negativa aumentar el VaR?**
  Respuesta: Sí: el término es $2b_ib_j\Sigma_{ij}$; con exposiciones de signo opuesto resulta positivo.
- **¿Qué pierde el delta-normal con opciones vendidas?**
  Respuesta: La curvatura (gamma negativa): subestima la pérdida en movimientos grandes.
- **¿Para qué sirven sesgo y curtosis?**
  Respuesta: Para corregir el cuantil de la forma delta-gamma sin simular.
- **¿Qué suman los componentes del VaR y qué no suman los incrementales?**
  Respuesta: Los componentes suman el VaR total; los incrementales, no.
- **¿Cuándo vale la raíz del tiempo?**
  Respuesta: Con pérdidas independientes, normales, de media cero, varianza constante y cartera lineal.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la expansión de Edgeworth, de la que sale Cornish-Fisher?
   Pista: busca «Edgeworth series».
2. ¿Por qué con factores elípticos el VaR es subaditivo, si en general no lo es?
   Pista: busca «elliptical distributions value-at-risk subadditivity».
3. ¿Qué es la contracción (*shrinkage*) de una covarianza y cuándo conviene?
   Pista: busca «Ledoit-Wolf shrinkage».
4. ¿Cómo se invierte numéricamente una función característica?
   Pista: busca «Gil-Pelaez inversion».
5. ¿Cómo aproxima el método del punto de silla el cuantil de una forma cuadrática de normales?
   Pista: busca «saddlepoint approximation delta-gamma».

## Para saber más

### Para saber más

- [Value at risk (Wikipedia)](https://en.wikipedia.org/wiki/Value_at_risk) · definición, métodos y críticas, en inglés
- [Distribución t de Student (Wikipedia)](https://en.wikipedia.org/wiki/Student%27s_t-distribution) · densidad, momentos y colas, en inglés
- [Expansión de Cornish-Fisher (Wikipedia)](https://en.wikipedia.org/wiki/Cornish%E2%80%93Fisher_expansion) · la fórmula y sus límites, en inglés
- [Teorema de Euler de funciones homogéneas (Wikipedia)](https://en.wikipedia.org/wiki/Euler%27s_theorem_on_homogeneous_functions) · la base del reparto por componentes
- [Hendricks: Evaluation of value-at-risk models using historical data](https://econpapers.repec.org/RePEc:fip:fednep:y:1996:i:apr:p:39-69:n:v.2no.1) · compara métodos de VaR con datos reales
- [Comité de Basilea: requisitos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · el marco que usa el ES y horizontes de liquidez
- [SciPy: stats.t](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html) · cuantiles y densidad de la t
- [NumPy: multivariate_normal](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.multivariate_normal.html) · para sortear los factores
