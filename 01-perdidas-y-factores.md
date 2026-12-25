---
titulo: "Pérdidas, rendimientos y factores de riesgo"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 01 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Pérdidas, rendimientos y factores de riesgo

*La mesa de tesorería de Banco Ejemplo tiene acciones, euros, un bono y opciones vendidas, y el director de riesgos quiere saber cuánto puede perder mañana. Antes de poner una cifra hay que escribir la pérdida como función de unas pocas cosas que se mueven: un precio, un tipo de cambio, una tasa, una volatilidad. El capítulo construye esa función, la aproxima con derivadas y mira cómo se comportan de verdad los factores.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html.

El material de Matemática está en proceso de curado: puede tener errores.

Toda cifra del informe de riesgos de un banco empieza igual: alguien preguntó cuánto puede perderse de aquí a cierto plazo. Para contestar no hace falta predecir el futuro, pero sí escribir **de qué depende** la pérdida. Este capítulo hace ese primer paso, que usan los veinte capítulos que siguen.

**Observación 1.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares de activos. **Fausto Arismendi**, su director de riesgos, hace las preguntas; **Nieves Landaeta** dirige la mesa de tesorería. Todos los montos están en millones de dólares (M) y el año en curso es 2027. Las tablas son simuladas, salvo los índices de EE. UU. y Europa.

> **Imagínalo así.** La cuenta del supermercado. Si quieres saber cuánto puede subir tu cuenta el mes que viene, no adivinas el total: haces la lista de lo que compras y miras qué precios la mueven. Pan, leche y aceite explican casi todo. La pérdida de un banco se trata igual: se escribe en función de unos pocos «precios» que se mueven y de cuánto tiene de cada cosa.

## La variable de pérdida L = −(V(t + Δ) − V(t)) y el horizonte de riesgo (la definición de VaR está en Teoría del riesgo, cap. 18)

Fausto le pide a Nieves la posición de la mesa al cierre de hoy:

| Posición | Detalle | Valor hoy (M) |
|---|---|---|
| Fondo de acciones | 0,4 M de participaciones a 100 dólares | 40,00 |
| Euros | posición en euros, convertida a dólares | 20,00 |
| Bono del Estado | 50 de nominal, cupón anual 4 %, 5 años, tasa 4 % | 50,00 |
| Opciones de compra **vendidas** | 0,6 M de opciones sobre el fondo, ejercicio 105, 3 meses | −1,43 |

La mesa vendió las opciones: las tiene como **pasivo** (algo que debe), y por eso restan. El valor total es

$$
V(t)=40+20+50-1{,}43=108{,}57\ \text{M}.
$$

**Definición 1.2** (pérdida y horizonte de riesgo). Sea $V(t)$ el valor de una cartera en $t$ y $\Delta>0$ un **horizonte de riesgo** (*risk horizon*, horizonte temporal sobre el que se mide). La **pérdida** (*loss*) del periodo es

$$
L_{t+\Delta}=-\bigl(V(t+\Delta)-V(t)\bigr),\tag{1.1}
$$

con las posiciones de $t$ sin cambiar durante el periodo. Es **positiva si se pierde** y negativa si se gana.

Hoy $V(t)$ se conoce; $V(t+\Delta)$ no, así que $L$ es una variable aleatoria. Todo el resto del curso estudia su distribución.

*Diagrama: **La pérdida es un cambio de valor con el signo cambiado.** Lo de hoy es un número; lo del final del horizonte es una variable aleatoria, y la pérdida lo es también.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-1))

El horizonte no es un detalle: depende de cuánto se tarda en salir de la posición o de cada cuánto se reporta.

- **1 día** para los límites de una mesa, que se vigilan a diario.
- **10 días** (dos semanas hábiles) como plazo clásico de la regulación de riesgo de mercado.
- **1 año** para el crédito y el capital (partes 2 y 3 del curso).

Fijar las posiciones durante $\Delta$ es una convención: la mesa puede operar, pero la medida responde «qué pasa si no hago nada». Además, el paso del tiempo cambia el valor por sí solo (un bono devenga cupón, una opción se acerca a su vencimiento). En este capítulo la revaluación es **instantánea**: los factores se mueven hoy, sin que pase el tiempo. El error es pequeño en un día. Con nada más que un día transcurrido, las opciones vendidas de la mesa dejarían una ganancia de 21 000 dólares.

**Observación 1.3** (de la variable a una cifra). Un número como «la pérdida que solo se supera el 1 % de los días» es una **medida de riesgo** (*risk measure*) de $L$. El **valor en riesgo** (VaR, *value at risk*) y sus propiedades están en [Teoría del riesgo, cap. 18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html); allí el nivel se llama $p$ y aquí, $\alpha$. Los [caps. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) y [4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html) lo calculan para esta mesa. Aquí solo se construye $L$.

## Rendimientos simples y logarítmicos: agregación en el tiempo y entre activos

Un precio pasa de $S_{t-1}$ a $S_t$. Hay dos formas habituales de contar el cambio.

**Definición 1.4** (rendimiento simple y logarítmico). El **rendimiento simple** (*simple return*) es $R_t=S_t/S_{t-1}-1$. El **rendimiento logarítmico** (*log return*) es $r_t=\ln(S_t/S_{t-1})=\ln(1+R_t)$.

**Ejemplo 1.5** (ida y vuelta). Un fondo pasa de 100 a 110 y luego a 99. Los rendimientos simples son $+10\,\%$ y $-10\,\%$, que suman cero, pero se perdió un 1 %. Los logarítmicos son $0{,}09531$ y $-0{,}10536$: suman $-0{,}01005=\ln(0{,}99)$, que es exacto.

Para movimientos pequeños los dos casi coinciden: $R=e^r-1\approx r+r^2/2$. La diferencia es $r^2/2$, así que con $r=1\,\%$ vale cinco milésimas de punto porcentual. En una crisis deja de ser despreciable.

Antes de la regla general, prueba los dos casos.

> **Laboratorio interactivo: Simple o logarítmico: ¿cuál se suma en el tiempo y cuál entre activos?**
>
> En el primer modo, mueve el número de días del fondo de la mesa y compara el rendimiento verdadero con la suma de los simples. Después pasa a «entre activos», haz la apuesta y mueve los pesos y los rendimientos.
>
> **Apuesta:** con la mitad en cada activo, uno sube 30 % y el otro baja 30 %. El promedio de sus dos rendimientos logarítmicos, comparado con el rendimiento logarítmico verdadero de la cartera, ¿es…?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-1

**Proposición 1.6** (quién suma dónde). (a) En el tiempo, los logarítmicos suman: $\ln(S_{t+h}/S_t)=\sum_{k=1}^h r_{t+k}$, y los simples se componen: $1+R_{t\to t+h}=\prod_{k=1}^h(1+R_{t+k})$. (b) Entre activos, los simples se promedian con los pesos: si $w_i$ es la fracción del valor de la cartera en el activo $i$ (con $\sum_i w_i=1$, $w_i\ge0$), entonces $R_P=\sum_i w_iR_i$. (c) En cambio, el logarítmico de la cartera **no** es el promedio de los logarítmicos: $\ln(1+R_P)\ge\sum_i w_i\ln(1+R_i)$, con igualdad solo si todos los $R_i$ con $w_i>0$ son iguales.

**Demostración · [Proposición 1.6](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-agregacion).** (a) Como $S_{t+h}/S_t=\prod_{k=1}^h S_{t+k}/S_{t+k-1}$, el primer resultado sale de que el logaritmo de un producto es la suma de logaritmos; el segundo es la misma identidad antes de tomar logaritmos, con $S_{t+k}/S_{t+k-1}=1+R_{t+k}$.

(b) La cartera vale $W$ y en el activo $i$ hay $w_iW$, que al final del periodo vale $w_iW(1+R_i)$. El total es $W\sum_iw_i(1+R_i)=W\bigl(1+\sum_iw_iR_i\bigr)$, porque los pesos suman 1.

(c) El logaritmo es estrictamente cóncavo. Por la desigualdad de Jensen con los pesos $w_i$,

$$
\ln\Bigl(\sum_i w_i(1+R_i)\Bigr)\ge\sum_i w_i\ln(1+R_i),
$$

y la igualdad solo ocurre si $1+R_i$ es constante entre los activos con peso positivo. $\blacksquare$

∎

*Diagrama: **Dos rendimientos, dos usos.** La curva $R=e^r-1$ queda por encima de la recta $R=r$; la regla dice cuál sumar en cada dirección.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-2))

Con las dos reglas: el fondo de la mesa, en 2 000 días, tiene logarítmicos que suman $0{,}4826$, es decir, un rendimiento verdadero de $e^{0{,}4826}-1=62{,}0\,\%$. La suma de los simples daría $66{,}3\,\%$. La diferencia de 4 puntos es puro error de método.

**Observación 1.7** (cuál usa el curso). Los **factores de riesgo de precio** (acciones y divisa) se miden en logarítmicos, porque se agregan en el tiempo. Pero la pérdida de la cartera se calcula revaluando cada posición, así que entre posiciones no hace falta promediar nada: se **suman dinero**, no rendimientos.

## Factores de riesgo y el operador de pérdida: acciones, tipos de cambio, tasas y volatilidades

La mesa tiene muchas posiciones, pero se mueven por pocas causas. Esas causas son los **factores de riesgo** (*risk factors*).

**Definición 1.8** (factores de riesgo y operador de pérdida). Sea $Z_t\in\mathbb R^d$ el vector de factores en $t$ y $V(t)=f(t,Z_t)$, con $f$ la función de valoración. Sea $X_{t+\Delta}=Z_{t+\Delta}-Z_t$ el **cambio de los factores**. Entonces

$$
L_{t+\Delta}=-\bigl(f(t+\Delta,Z_t+X_{t+\Delta})-f(t,Z_t)\bigr).\tag{1.2}
$$

Fijado hoy, $t$ y $Z_t=z$, el **operador de pérdida** (*loss operator*) es la función

$$
l_{[t]}(x)=-\bigl(f(t+\Delta,z+x)-f(t,z)\bigr),\qquad L_{t+\Delta}=l_{[t]}(X_{t+\Delta}).\tag{1.3}
$$

El operador es determinista: solo necesita las posiciones de hoy. Lo aleatorio es $X$. Separar «cuánto vale cada cosa» (la función $l$) de «qué puede pasar» (la distribución de $X$) es la idea central de la parte 1.

La mesa usa cuatro factores. Un **punto básico** (pb, *basis point*) es una centésima de punto porcentual.

| Factor | Qué es | Cómo cambia | Desviación diaria de referencia |
|---|---|---|---|
| Acciones | rendimiento log del fondo, $x_A$ | $S\to Se^{x_A}$ | 1,25 % |
| Divisa | rendimiento log del euro en dólares, $x_D$ | $E\to Ee^{x_D}$ | 0,6 % |
| Tasa | cambio de la tasa del bono, $x_y$ | $y\to y+x_y$ | 6 pb |
| Volatilidad | cambio de la volatilidad implícita, $x_\sigma$ | $\sigma\to\sigma+x_\sigma$ | 0,8 puntos |

La **volatilidad implícita** (*implied volatility*) es la desviación que hace que la fórmula de Black-Scholes reproduzca el precio de una opción en el mercado; el [cap. 19](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html) la estudia a fondo. Los factores se mueven juntos, con correlaciones que el [cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) recoge en una matriz $\Sigma$.

La valoración de cada posición, con $S_0=100$ y $y_0=0{,}04$, es

$$
\begin{aligned}
\text{fondo:}\;&0{,}4\,S_0e^{x_A}, &\text{euros:}\;&20\,e^{x_D},\\
\text{bono:}\;&\sum_{t=1}^{5}\frac{c_t}{(1+y_0+x_y)^t}, &\text{opciones:}\;&-0{,}6\;C\bigl(S_0e^{x_A},\,\sigma_0+x_\sigma\bigr),
\end{aligned}
$$

con $c_t=2$ para $t\le4$, $c_5=52$, $\sigma_0=0{,}20$ y $C(S,\sigma)$ el precio de Black-Scholes de una opción de compra de ejercicio 105 a tres meses con tasa continua 4 % (la fórmula se deduce en el curso de [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html)). La opción usa la tasa de hoy: su exposición a la tasa es pequeña y el modelo la ignora. La función `perdida_mesa` de `rf.py` es exactamente $l_{[t]}$.

*Diagrama: **De la posición al factor.** Cada posición depende de uno o dos factores; el operador los junta en un solo número.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-3))

Con el operador, probar un escenario es cambiar cuatro números. Pruébalo antes de leer más.

> **Laboratorio interactivo: La cartera de la mesa: mueve un factor y mira la pérdida exacta de cada posición y la del total**
>
> Arranca en hoy: V(t) = 108,57 M y L = 0. Haz la apuesta y luego mueve cada factor por separado. Termina con el botón del día de estrés.
>
> **Apuesta antes de mover nada:** el fondo de acciones vale 40 M. Si las acciones suben 10 % y nada más cambia, ¿cuánto gana la mesa entera?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-2

**Ejemplo 1.9** (un día de estrés). Las acciones caen 10 % (en logaritmo), el euro 3 %, la tasa sube 50 pb y la volatilidad, 10 puntos: $x=(-0{,}10;\,-0{,}03;\,0{,}005;\,0{,}10)$. La mesa pierde **4,90 M**: 3,81 del fondo, 0,59 de los euros y 1,10 del bono, menos 0,60 que ganan las opciones vendidas. Es 4,5 % de su valor en un solo día.

## Mapeo de posiciones: bonos en los vértices de la curva y opciones en sus griegas

La mesa real puede tener miles de bonos con pagos en miles de fechas. No se puede tratar cada fecha como un factor. El **mapeo** (*mapping*) de posiciones las reduce a una lista corta.

Para los bonos se eligen unos **vértices** (*vertices* o *key points*, plazos fijos de la curva de tasas, por ejemplo 1, 3 y 5 años) y cada flujo se reparte entre los dos vértices que lo encierran. El [curso de Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/12-duracion-e-inmunizacion.html) define la duración y la convexidad que se usan aquí.

**Definición 1.10** (mapeo de un flujo con valor y duración). Un flujo de valor presente $P$ en la fecha $t$, con vértices $t_1<t<t_2$, se sustituye por un par de flujos de valor presente $P_1$ en $t_1$ y $P_2$ en $t_2$ tales que

$$
P_1+P_2=P,\qquad t_1P_1+t_2P_2=tP.\tag{1.4}
$$

La primera condición conserva el valor y la segunda, la duración de Macaulay.

**Proposición 1.11** (existe y es único). El sistema [(1.4)](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#eq:rf01-mapeo) tiene una sola solución, $P_1=P\,\dfrac{t_2-t}{t_2-t_1}$ y $P_2=P\,\dfrac{t-t_1}{t_2-t_1}$, y los dos valores son positivos.

**Demostración · [Proposición 1.11](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-mapeo-unico).** De la primera ecuación, $P_1=P-P_2$. Sustituyendo en la segunda, $t_1P-t_1P_2+t_2P_2=tP$, es decir, $(t_2-t_1)P_2=(t-t_1)P$. Como $t_2>t_1$ se despeja $P_2$ y de ahí $P_1$. Si $t_1<t<t_2$ y $P>0$, los dos numeradores son positivos. $\blacksquare$

∎

El bono de la mesa tiene flujos en los años 1 a 5. Con los vértices 1, 3 y 5 hay que repartir los de los años 2 y 4. Como la tasa es plana, conservar la duración de Macaulay (4,63 años) conserva también la modificada.

> **Laboratorio interactivo: Mapeo de un bono: reparte sus flujos en los vértices y mira el error cuando la curva se mueve**
>
> Elige los vértices y aplica un choque paralelo (la misma subida en todos los plazos) o un giro de pendiente (los plazos cortos bajan y los largos suben). Haz la apuesta antes de tocar los deslizadores.
>
> **Apuesta:** ¿qué choque engaña más al mapeo: subir toda la curva 100 pb, o girarla (de −50 pb a 1 año a +50 pb a 5 años)?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-3

*Diagrama: **El bono en tres vértices.** El flujo del año 2 se parte a medias entre 1 y 3; el del año 4, entre 3 y 5.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-4))

**Proposición 1.12** (por qué un choque engaña más que otro). Sea $\Delta y_s$ el cambio de la tasa en el plazo $s$ y $y$ la tasa plana de hoy. Al primer orden, el error de reemplazar un flujo por su mapeo es

$$
\text{error}\approx\frac{1}{1+y}\bigl(t_1P_1\,\Delta y_{t_1}+t_2P_2\,\Delta y_{t_2}-tP\,\Delta y_t\bigr).
$$

Si el choque es paralelo ($\Delta y_s=a$), este término es cero y el error es de segundo orden, por convexidad. Si el choque tiene pendiente ($\Delta y_s=a+bs$), en general no es cero.

**Demostración · [Proposición 1.12](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-error-mapeo).** La pérdida de un flujo de valor $P$ a plazo $s$ al subir la tasa en $\Delta y_s$ es $P\bigl[1-\bigl((1+y)/(1+y+\Delta y_s)\bigr)^s\bigr]$, cuya derivada en $\Delta y_s=0$ es $sP/(1+y)$. El error es la pérdida del mapeo menos la del flujo, lo que da la fórmula. Con $\Delta y_s=a+bs$, el paréntesis vale $a(t_1P_1+t_2P_2-tP)+b(t_1^2P_1+t_2^2P_2-t^2P)$. El primer término es cero por [(1.4)](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#eq:rf01-mapeo). Con $\lambda=(t-t_1)/(t_2-t_1)$, el segundo es $bP\bigl[(1-\lambda)t_1^2+\lambda t_2^2-t^2\bigr]$; como $t=(1-\lambda)t_1+\lambda t_2$ y $s\mapsto s^2$ es estrictamente convexa, el corchete es positivo. $\blacksquare$

∎

El mapeo conserva dos números, y con ellos protege de los movimientos que esos dos números describen. Los giros piden más vértices o más condiciones, por ejemplo conservar además la convexidad o la varianza de la pérdida.

Las opciones no se reparten en plazos: se resumen en sus **griegas** (*Greeks*), las derivadas de su precio:

**Definición 1.13** (delta, gamma y vega). La **delta** $\Delta_C=\partial C/\partial S$, la **gamma** $\Gamma=\partial^2C/\partial S^2$ y la **vega** $\nu=\partial C/\partial\sigma$.

Para la opción de la mesa, $\Delta_C=0{,}3677$, $\Gamma=0{,}0377$ y $\nu=18{,}84$ (por unidad de volatilidad). «Mapear a sus griegas» es tratar la opción como $\Delta_C$ unidades del fondo más un término de curvatura y otro de volatilidad. Así, 0,6 M de opciones vendidas compensan parte de las 0,4 M de participaciones: la **exposición neta** a las acciones es

$$
(0{,}4-0{,}6\cdot0{,}3677)\cdot100=17{,}94\ \text{M},
$$

no 40 M. Recuerda que la delta cambia con el precio: esa exposición es válida solo cerca de hoy.

## Linealización por Taylor: la pérdida delta y la pérdida delta-gamma

Revaluar la mesa son unas fórmulas; revaluar miles de opciones exóticas, un millón de veces, es caro. La idea es sustituir $l(x)$ por un polinomio en $x$, construido con las derivadas en $x=0$.

**Definición 1.14** (pérdida delta y delta-gamma). Sea $b$ el vector de las primeras derivadas de $f$ respecto de los factores y $G$ la matriz de las segundas, en $x=0$. La **pérdida delta** (*delta approximation*) es $L^{\delta}=-b^\top x$ y la **pérdida delta-gamma** (*delta-gamma approximation*),

$$
L^{\delta\gamma}=-\bigl(b^\top x+\tfrac12\,x^\top Gx\bigr).\tag{1.5}
$$

> **Laboratorio interactivo: Delta frente a delta-gamma: mueve el subyacente de una opción y compara la pérdida exacta con sus dos aproximaciones**
>
> Arranca sin movimiento. Antes de mover el deslizador, apuesta. Después cambia la variable de la expansión y compara cuál de las dos se comporta mejor en los extremos.
>
> **Apuesta:** la mesa vendió 0,6 M de opciones de compra. Si el subyacente sube 10 %, la pérdida que estima la delta, ¿queda por encima, igual o por debajo de la pérdida exacta?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-4

Para la mesa, en el orden (acciones, divisa, tasa, volatilidad), las sensibilidades en M por unidad de factor son

$$
b=(17{,}94;\;20{,}00;\;-222{,}59;\;-11{,}30),\qquad \operatorname{diag}G=(-208{,}15;\;20{,}00;\;1\,250{,}62;\;0).
$$

Se leen así: un rendimiento de 1 % en las acciones hace ganar unos 0,18 M; una subida de 1 punto porcentual en la tasa hace perder unos 2,23 M. La curvatura de las acciones es **negativa** ($-208$) porque pesa la gamma vendida. El mapa que aquí se usa no incluye las derivadas cruzadas (por ejemplo, entre precio y volatilidad) ni la segunda derivada en volatilidad.

¿Cuánto se puede equivocar un polinomio de Taylor? La respuesta es el resto en forma integral.

**Teorema 1.15** (error de Taylor). Sea $h:\mathbb R\to\mathbb R$ con $n+1$ derivadas continuas. Entonces

$$
h(1)=\sum_{k=0}^{n}\frac{h^{(k)}(0)}{k!}+\int_0^1\frac{(1-s)^n}{n!}\,h^{(n+1)}(s)\,ds,\tag{1.6}
$$

y existe $\theta\in(0,1)$ tal que el resto vale $h^{(n+1)}(\theta)/(n+1)!$.

**Demostración · [Teorema 1.15](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-taylor).** Por inducción sobre $n$. Con $n=0$ es el teorema fundamental del cálculo, $h(1)=h(0)+\int_0^1h'(s)\,ds$. Supón la fórmula para $n-1$, con resto $I_{n-1}=\int_0^1\frac{(1-s)^{n-1}}{(n-1)!}h^{(n)}(s)\,ds$. Integrando por partes con $u=h^{(n)}(s)$ y $dv=\frac{(1-s)^{n-1}}{(n-1)!}ds$, de modo que $v=-(1-s)^n/n!$,

$$
I_{n-1}=\frac{h^{(n)}(0)}{n!}+\int_0^1\frac{(1-s)^n}{n!}h^{(n+1)}(s)\,ds,
$$

que da la fórmula para $n$. Para la segunda parte, sean $m$ y $M$ el mínimo y el máximo de $h^{(n+1)}$ en $[0,1]$. Como el peso $(1-s)^n/n!$ es no negativo y suma $1/(n+1)!$, el resto está entre $m/(n+1)!$ y $M/(n+1)!$; por el teorema del valor intermedio existe $\theta$. $\blacksquare$

∎

**Corolario 1.16** (errores de las dos aproximaciones). Con $h(s)=l(sx)$: el error de la pérdida delta es $\tfrac12x^\top\nabla^2l(\theta x)\,x$ y el de la delta-gamma es $\tfrac16\sum_{ijk}\partial_{ijk}l(\theta' x)\,x_ix_jx_k$ (con las derivadas completas, incluidas las cruzadas), para ciertos $\theta,\theta'\in(0,1)$. En particular, el primero es de orden $\|x\|^2$ y el segundo, de orden $\|x\|^3$.

**Demostración · [Corolario 1.16](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-error-delta).** $h'(s)=\nabla l(sx)^\top x$, $h''(s)=x^\top\nabla^2l(sx)\,x$ y $h'''(s)$ es la suma de las terceras derivadas por $x_ix_jx_k$. Como $l(0)=0$ y $\nabla l(0)=-b$, [Teorema 1.15](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-taylor) con $n=1$ y $n=2$ da las dos afirmaciones. Las derivadas continuas son acotadas cerca de 0, de ahí los órdenes. $\blacksquare$

∎

**Observación 1.17** (el signo del error). El precio de una opción de compra es convexo y creciente en $S$, y $S_0e^{x}$ es convexo en $x$, así que el precio es convexo en $x$. La tangente de una función convexa queda por debajo: quien **vende** opciones pierde al menos lo que dice su delta (la pérdida es $0{,}6\,(C-C_0)$).

*Diagrama: **La tangente y la parábola.** La delta es la recta tangente en el punto de hoy; la delta-gamma, la parábola que además copia la curvatura.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-5))

Para la mesa completa, moviendo solo las acciones (y la última fila, el día de estrés):

| Escenario | Exacta (M) | Delta (M) | Delta-gamma (M) |
|---|---|---|---|
| Acciones −5 % | 1,129 | 0,897 | 1,157 |
| Acciones +5 % | −0,617 | −0,897 | −0,637 |
| Acciones +10 % | −0,641 | −1,794 | −0,753 |
| Estrés del ejemplo | 4,896 | 4,637 | 5,653 |

En la subida del 10 % la delta promete ganar casi 1,8 M y la mesa gana 0,64: la gamma negativa se come la diferencia. En el día de estrés, en cambio, la delta-gamma **se pasa** (5,65 frente a 4,90) y queda más lejos que la delta. Le falta el término cruzado entre precio y volatilidad, pero eso no lo explica todo: al añadirlo da 5,16 M y, con todo el segundo orden, 5,20 M, todavía más lejos que la delta. El resto lo ponen los términos de tercer orden en adelante, que en un choque de este tamaño pesan. Más derivadas no garantizan menos error: el orden $\|x\|^3$ del corolario vale con la matriz completa y para movimientos pequeños.

*Diagrama: **La mesa frente a las acciones.** La curva exacta se separa de la recta delta en los dos extremos, porque la mesa vendió opciones.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-6))

*Diagrama: **El procedimiento de linealización.** Se deriva una vez, se evalúa muchas y se comprueba contra la revaluación completa.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-7))

## Hechos estilizados de los rendimientos: colas pesadas, asimetría y agrupamiento de la volatilidad

Ya tienes $l(x)$. Falta saber cómo se comporta $X$. Los rendimientos financieros repiten tantas regularidades, en mercados y épocas distintas, que se les llama **hechos estilizados** (*stylized facts*). Para nombrarlas hacen falta tres medidas.

**Definición 1.18** (asimetría, curtosis y autocorrelación). Para una variable $X$ de media $\mu$ y varianza $\sigma^2$, la **asimetría** (*skewness*) es $E[(X-\mu)^3]/\sigma^3$ y la **curtosis** (*kurtosis*), $E[(X-\mu)^4]/\sigma^4$. Una normal tiene curtosis 3; la **curtosis en exceso** es la curtosis menos 3. La **autocorrelación** (*autocorrelation*) de rezago $k$ es la correlación entre $X_t$ y $X_{t-k}$ (la estacionariedad y sus propiedades están en [Series de tiempo](https://aaramirez.github.io/mate-series-de-tiempo/01-nociones-basicas.html)).

Una **cola pesada** (*heavy* o *fat tail*) es una probabilidad de valores extremos mucho mayor que la normal, y se nota en una curtosis alta. El laboratorio compara tres series con una normal de igual media y varianza.

> **Laboratorio interactivo: Colas y rachas: compara los rendimientos con una normal de igual varianza en el histograma, el gráfico Q-Q y la autocorrelación de los cuadrados**
>
> Empieza viendo la serie del fondo. Haz la apuesta, recorre las cuatro vistas y cambia de serie; la normal independiente sirve de control.
>
> **Apuesta:** la autocorrelación de orden 1 de los **cuadrados** de los rendimientos del fondo, ¿está cerca de 0, de 0,2 o de 0,8?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-5

El **gráfico Q-Q** (*quantile-quantile plot*) enfrenta los cuantiles observados con los de la normal: si los datos fueran normales, los puntos caerían sobre la diagonal.

*Diagrama: **Colas pesadas.** Con la escala logarítmica se ve que los días a más de 3 desviaciones son mucho más frecuentes que en la normal.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-8))

En el fondo de la mesa, con una desviación diaria de 1,34 %, una normal esperaría unos 5 días de 2 000 a más de 3 desviaciones; hubo 29. A más de 4 desviaciones esperaría 0,13; hubo 12. La curtosis en exceso de los cuatro factores es 8,0, 6,5, 3,8 y 4,1. Los índices reales semanales de EE. UU. y Europa (fuente: biblioteca de datos de Kenneth R. French) lo confirman: curtosis en exceso de 5,7 y 7,3 y asimetría de −0,57 y −0,87. La **asimetría negativa** dice que las caídas grandes son más frecuentes o más hondas que las subidas grandes.

El tercer hecho es el **agrupamiento de la volatilidad** (*volatility clustering*): los días movidos vienen en rachas. Los rendimientos casi no tienen memoria, pero su tamaño sí.

*Diagrama: **El signo no se predice; el tamaño sí.** La autocorrelación de los rendimientos casi siempre cabe en la banda de ruido; la de sus cuadrados no.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-9))

En el fondo, la autocorrelación de rezago 1 es 0,011 en los rendimientos y 0,201 en los cuadrados; en el índice de EE. UU. real, −0,079 y 0,301. La banda de ruido $\pm2/\sqrt n$ es la zona en la que cae casi siempre la autocorrelación de datos independientes.

¿Por qué aparecen juntos las rachas y las colas? Porque mezclar días tranquilos y días agitados produce colas pesadas, aunque cada día por separado sea normal.

**Proposición 1.19** (una volatilidad que cambia engorda las colas). Sea $X=\sigma Z$ con $Z$ normal estándar y $\sigma>0$ aleatoria, independiente de $Z$, con $E[\sigma^4]<\infty$. Entonces la curtosis de $X$ es $3\,E[\sigma^4]/(E[\sigma^2])^2\ge3$, con igualdad solo si $\sigma$ es constante.

**Demostración · [Proposición 1.19](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-mezcla).** $E[X]=E[\sigma]\,E[Z]=0$. Por independencia, $E[X^2]=E[\sigma^2]\,E[Z^2]=E[\sigma^2]$ y $E[X^4]=E[\sigma^4]\,E[Z^4]=3E[\sigma^4]$. El cociente es el de la proposición. Por Jensen con la función cuadrado, $E[\sigma^4]=E[(\sigma^2)^2]\ge(E[\sigma^2])^2$, con igualdad solo si $\sigma^2$ es constante. $\blacksquare$

∎

El [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) modela esa $\sigma_t$ cambiante con **GARCH** (*generalized autoregressive conditional heteroskedasticity*, varianza condicional autorregresiva) y la estima.

### Práctica (en la terminal): Descarga precios públicos de un índice bursátil y de un tipo de cambio y calcula la autocorrelación de los rendimientos logarítmicos y la de sus cuadrados

Creas la carpeta `rfin` del curso, con su entorno virtual de Python, que usan todos los capítulos. Los precios salen sin registro del servicio de gráficos de Yahoo; si falla, el programa usa la tabla simulada de la mesa.

1. Crea la carpeta, el entorno y descarga el módulo de datos del curso.

```
# Windows
mkdir $HOME\rfin
cd $HOME\rfin
python -m venv .venv
.venv\Scripts\activate
pip install numpy scipy pandas matplotlib statsmodels arch
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py

# macOS y Linux
mkdir -p ~/rfin
cd ~/rfin
python3 -m venv .venv
source .venv/bin/activate
pip install numpy scipy pandas matplotlib statsmodels arch
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
```

2. Guarda este programa como `hechos.py`.

```
"""Cap. 1: ¿se correlacionan los rendimientos? ¿Y sus cuadrados? Uso: python hechos.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import rf

SERIES = {"S&P 500": "%5EGSPC", "EUR/USD": "EURUSD%3DX"}

def precios(simbolo):
    """Cierres diarios de los últimos 20 años, desde el servicio de gráficos de Yahoo."""
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?range=20y&interval=1d"
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=30) as respuesta:
        datos = json.load(respuesta)["chart"]["result"][0]
    fechas = pd.to_datetime(datos["timestamp"], unit="s").normalize()
    return pd.Series(datos["indicators"]["quote"][0]["close"], index=fechas).dropna()

def sin_saltos(p, limite=0.03):
    """Quita los cierres que se apartan más de un 3 % de la mediana de sus cinco días vecinos (errores de la fuente)."""
    lejos = (p / p.rolling(5, center=True, min_periods=1).median() - 1).abs() > limite
    print(f"EUR/USD: descarto {lejos.sum()} cierres que saltan y vuelven")
    return p[~lejos]

def rendimientos():
    try:
        p = {nombre: precios(s) for nombre, s in SERIES.items()}
        p["EUR/USD"] = sin_saltos(p["EUR/USD"])
        return {nombre: np.log(x).diff().dropna() for nombre, x in p.items()}
    except Exception as error:
        print("No se pudo descargar:", error)
        print("Uso la tabla simulada de la mesa (rf.mercado()), que necesita rf.py.")
        m = rf.mercado()
        return {"acciones (simulado)": m.acciones, "divisa (simulada)": m.divisa}

series = rendimientos()
fig, ejes = plt.subplots(len(series), 2, figsize=(10, 6), sharex=True, sharey=True)
for fila, (nombre, r) in zip(ejes, series.items()):
    n, extremos = len(r), int((np.abs(r - r.mean()) > 4 * r.std()).sum())
    print(f"\n{nombre}: {n} rendimientos, desviación diaria {100 * r.std():.2f} %, "
          f"días a más de 4 desviaciones: {extremos}")
    for eje, x, titulo in ((fila[0], r, "rendimientos"), (fila[1], r ** 2, "cuadrados")):
        rho = [x.autocorr(k) for k in range(1, 21)]
        eje.bar(range(1, 21), rho)
        eje.axhspan(-2 / np.sqrt(n), 2 / np.sqrt(n), alpha=0.2)
        eje.set_title(f"{nombre}: {titulo}")
        print(f"  autocorrelación de los {titulo:12s} rezagos 1, 2, 5, 10: "
              + "  ".join(f"{rho[k - 1]:+.3f}" for k in (1, 2, 5, 10)))
    print(f"  banda de ruido, ± 2 / raíz(n): {2 / np.sqrt(n):.3f}")
plt.tight_layout()
plt.savefig("hechos.png", dpi=120)
plt.show()
```

3. Córrelo.

```
# Windows
python hechos.py

# macOS y Linux
python3 hechos.py
```

**Qué observar:** la autocorrelación de los cuadrados sale claramente fuera de la banda de ruido y se mantiene positiva muchos rezagos; la de los rendimientos es mucho menor. Con datos de diciembre de 2026, en el S&P 500 los cuadrados dan 0,32, 0,43, 0,32 y 0,25 (rezagos 1, 2, 5 y 10) y en EUR/USD, 0,20, 0,16, 0,14 y 0,13. El S&P muestra además una autocorrelación de rezago 1 de −0,12, fuera de la banda pero pequeña. El filtro importa: Yahoo trae algunos cierres erróneos del euro en 2008, y sin quitarlos la autocorrelación de rezago 1 salta a −0,19 y la de sus cuadrados a 0,49. Mirar los datos antes de modelarlos es parte del trabajo de riesgo. Tus cifras cambian con la fecha.

## Distribución incondicional y condicional de la pérdida

La pregunta «¿cuánto puedo perder mañana?» admite dos respuestas según lo que se sepa.

**Definición 1.20** (distribución incondicional y condicional). La distribución **incondicional** de $L_{t+1}$ es la de un día cualquiera, sin mirar el pasado. La **condicional** es la de $L_{t+1}$ dada la información $\mathcal F_t$ disponible hoy (todo lo observado hasta $t$): $L_{t+1}\mid\mathcal F_t=l_{[t]}(X_{t+1})\mid\mathcal F_t$.

Las dos comparten la misma función $l_{[t]}$; cambia la distribución de $X$. La incondicional se estima mezclando todos los días; la condicional pregunta «¿cómo están los mercados ahora?».

**Proposición 1.21** (varianza total). Si $E[L^2]<\infty$, $\operatorname{Var}(L)=E\bigl[\operatorname{Var}(L\mid\mathcal F)\bigr]+\operatorname{Var}\bigl(E[L\mid\mathcal F]\bigr)$.

**Demostración · [Proposición 1.21](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-varianza-total).** Sea $m=E[L\mid\mathcal F]$. Entonces $E\bigl[(L-E L)^2\bigr]=E\bigl[(L-m)^2\bigr]+E\bigl[(m-EL)^2\bigr]+2E\bigl[(L-m)(m-EL)\bigr]$. El último término es cero: $m-EL$ depende solo de $\mathcal F$ y $E[L-m\mid\mathcal F]=0$. El primer término es $E[\operatorname{Var}(L\mid\mathcal F)]$ por la propiedad de la torre y el segundo es $\operatorname{Var}(m)$, porque $E[m]=EL$. $\blacksquare$

∎

Para un horizonte de un día la media es casi cero, así que la varianza incondicional es, sobre todo, el **promedio de las varianzas condicionales**: calmas y crisis juntas.

El fondo lo muestra. Sus 2 000 días tienen una desviación de 1,34 %. Con ella, una normal diría que caer más de $2{,}3263\cdot1{,}34=3{,}12\,\%$ ocurre un día de cada cien, unas 20 veces; pasó 25 veces, y no repartidas. En los primeros 1 700 días, desviación 1,24 %, fueron 16 (0,9 %); en los 40 días de la crisis simulada (desviación 3,43 %), 5 (12,5 %); en los últimos 260 (1,43 %), 4 (1,5 %).

*Diagrama: **Una cifra para todos los días, o una para cada uno.** La línea incondicional es plana y la crisis la cruza muchas veces; la densidad de la crisis es mucho más ancha.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-10))

¿Cuál usar? La incondicional sirve para preguntas de largo plazo (capital, comparar carteras); la condicional, para los límites de mañana. El [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) enseña a estimar la condicional y el [cap. 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html), a comprobar contra los datos si la cifra era buena.

> **En la práctica.** Los sistemas de riesgo de mercado de un banco tienen este capítulo como arquitectura: un almacén de posiciones, un catálogo de **factores de riesgo** (cientos o miles), una biblioteca de valoración que es el operador de pérdida, y un motor que aplica escenarios. La norma de Basilea para riesgo de mercado ([d457](https://www.bis.org/bcbs/publ/d457.htm)) pide, en su método estándar, sensibilidades delta, vega y curvatura por factor. El cálculo de sensibilidades y valoraciones se hace con bibliotecas como [QuantLib](https://www.quantlib.org/), libre, o con plataformas comerciales; en Python, con NumPy y `pandas`, como aquí.

## Ejercicios

**Ejercicio 1.1** ★☆☆. Un precio pasa de 80 a 92 y luego a 83. Calcula los dos rendimientos simples, los dos logarítmicos y el total, y comprueba cuál suma.

**Pista.** El total es $83/80-1$.

**Solución.** $R_1=15\,\%$, $R_2=-9{,}78\,\%$; su suma, $5{,}22\,\%$, no es el total $3{,}75\,\%$. $r_1=0{,}13976$, $r_2=-0{,}10295$; la suma es $0{,}03681=\ln(83/80)$.

**Ejercicio 1.2** ★☆☆. Una cartera tiene 70 % en A, que rinde $+4\,\%$, y 30 % en B, que rinde $-2\,\%$. Calcula su rendimiento simple, su logarítmico y el promedio de los logarítmicos.

**Pista.** Usa [Proposición 1.6](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-agregacion).

**Solución.** Simple: $0{,}7\cdot4\,\%-0{,}3\cdot2\,\%=2{,}2\,\%$. Logarítmico: $\ln1{,}022=0{,}02176$. Promedio de logarítmicos: $0{,}7\ln1{,}04+0{,}3\ln0{,}98=0{,}02139$, menor, como dice Jensen.

**Ejercicio 1.3** ★☆☆. Calcula la pérdida delta y delta-gamma de la mesa para $x=(-0{,}02;\;0{,}01;\;0{,}001;\;0)$.

**Pista.** $L^\delta=-(17{,}94\,x_A+20\,x_D-222{,}59\,x_y)$; para la delta-gamma resta $\tfrac12\sum_iG_{ii}x_i^2$.

**Solución.** $L^\delta=-(-0{,}3587+0{,}2-0{,}2226)=0{,}3813$ M. El término cuadrático es $\tfrac12(-208{,}15\cdot0{,}0004+20\cdot0{,}0001+1\,250{,}62\cdot10^{-6})=-0{,}0400$, así que $L^{\delta\gamma}=0{,}4213$. La revaluación completa da 0,4196.

**Ejercicio 1.4** ★★☆. Demuestra que para todo $r$ se cumple $R=e^r-1\ge r$, y que $R-r=\tfrac12 r^2e^{\theta r}$ para algún $\theta\in(0,1)$.

**Pista.** Aplica [Teorema 1.15](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-taylor) a $h(s)=e^{sr}$ con $n=1$.

**Solución.** $h(0)=1$, $h'(0)=r$ y $h''(s)=r^2e^{sr}$. El teorema da $e^r=1+r+\tfrac12r^2e^{\theta r}$, que es la igualdad; como el último término es no negativo, $e^r-1\ge r$, con igualdad solo si $r=0$.

**Ejercicio 1.5** ★★☆. Demuestra que con un solo vértice $t_1\ne t$ no se pueden conservar valor y duración, y que con tres vértices $t_1<t_2<t_3$ la solución no es única.

**Pista.** Cuenta ecuaciones e incógnitas.

**Solución.** Con un vértice, $P_1=P$ por el valor y entonces $t_1P=tP$ obliga a $t_1=t$. Con tres hay dos ecuaciones lineales en tres incógnitas; las filas $(1,1,1)$ y $(t_1,t_2,t_3)$ son independientes, así que las soluciones forman una recta. Para elegir una hace falta una tercera condición, por ejemplo la convexidad.

**Ejercicio 1.6** ★★☆. Sea $g$ convexa y creciente y $u$ convexa. Demuestra que $g\circ u$ es convexa, y concluye que el precio de la opción de la mesa es convexo en el rendimiento logarítmico.

**Pista.** Aplica primero la convexidad de $u$ y después la monotonía y la convexidad de $g$.

**Solución.** Para $\lambda\in[0,1]$, $u(\lambda x+(1-\lambda)y)\le\lambda u(x)+(1-\lambda)u(y)$. Como $g$ crece, $g(u(\lambda x+(1-\lambda)y))\le g(\lambda u(x)+(1-\lambda)u(y))$, y por convexidad de $g$ eso es $\le\lambda g(u(x))+(1-\lambda)g(u(y))$. Con $g=C$ (creciente y convexa en $S$) y $u(x)=S_0e^x$, el precio es convexo en $x$.

**Ejercicio 1.7** ★★★. El fondo tiene un 2 % de días con $\sigma=3{,}43\,\%$ y el resto con $\sigma=1{,}24\,\%$ (independientes del signo, con $Z$ normal). Calcula la desviación y la curtosis incondicionales.

**Pista.** Usa [Proposición 1.19](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-mezcla) con $\sigma$ discreta.

**Solución.** En unidades de $(1\,\%)^2$: $E\sigma^2=0{,}98\cdot1{,}531+0{,}02\cdot11{,}772=1{,}736$, así que la desviación es $1{,}32\,\%$. $E\sigma^4=0{,}98\cdot2{,}344+0{,}02\cdot138{,}6=5{,}069$. La curtosis es $3\cdot5{,}069/1{,}736^2=5{,}05$: un 2 % de días agitados basta para casi duplicar el valor normal.

**Ejercicio 1.8** ★★★. Una pérdida $l$ de un solo factor tiene $|l'''(x)|\le K$ en $[-a,a]$. Demuestra que el error de la delta-gamma no pasa de $Ka^3/6$ y explica qué dice sobre el error en la dirección contraria al movimiento.

**Pista.** Usa el resto integral [(1.6)](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#eq:rf01-resto) con $n=2$.

**Solución.** Con $h(s)=l(sx)$, $h'''(s)=l'''(sx)\,x^3$, así que el resto es $\int_0^1\tfrac{(1-s)^2}{2}l'''(sx)\,x^3ds$ y su valor absoluto no pasa de $K|x|^3\int_0^1\tfrac{(1-s)^2}{2}ds=K|x|^3/6\le Ka^3/6$. La cota no dice el signo: el error puede ser a favor o en contra según el signo de $l'''x^3$.

## Con la IA

### Prompt para la IA: Mapea mi cartera

```
Te describo una cartera (posiciones y montos). Ayúdame a escribir sus factores de riesgo y su operador de pérdida: pregúntame una cosa a la vez, señala qué posición depende de qué factor y qué exposiciones estoy ignorando. No inventes cifras.
```

### Prompt para la IA: Revisa mi demostración

```
Voy a demostrar que el promedio ponderado de los rendimientos logarítmicos es menor o igual que el logarítmico de la cartera. Dame solo pistas, señala el paso que falla y no me des la demostración completa hasta que yo lo pida.
```

## La idea clave

La pérdida de una cartera es el cambio de su valor con signo contrario, $L=-(V(t+\Delta)-V(t))$, y se escribe como un operador $l(x)$ de unos pocos cambios de factores. Los rendimientos logarítmicos suman en el tiempo; los simples, entre activos. El mapeo y las derivadas simplifican $l$, con errores que se pueden calcular: la delta, del orden de $\|x\|^2$; la delta-gamma completa, del orden de $\|x\|^3$. Los factores reales tienen colas pesadas, asimetría y rachas, y por eso importa distinguir la distribución incondicional de la condicional.

*Toda medida de riesgo de mercado empieza por escribir la pérdida como función de unos pocos factores.*

## Pruébate

### Pruébate

- **¿Qué signo tiene la pérdida cuando la cartera sube de valor?**
  Respuesta: Negativo: es una ganancia.
- **¿Qué rendimiento se suma a lo largo del tiempo y cuál entre activos?**
  Respuesta: El logarítmico en el tiempo; el simple entre activos.
- **¿Qué separa el operador de pérdida?**
  Respuesta: Cuánto vale cada posición ($l$) de lo que puede pasar ($X$).
- **¿Qué conserva el mapeo de un bono y de qué no protege?**
  Respuesta: Valor presente y duración; no protege de giros de la curva ni del segundo orden.
- **¿Por qué una mesa que vendió opciones gana menos de lo que dice la delta?**
  Respuesta: Porque su gamma es negativa.
- **¿Qué muestra la autocorrelación de los cuadrados?**
  Respuesta: Que los movimientos grandes vienen en rachas, aunque el signo no se prediga.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo mapea RiskMetrics un flujo conservando la varianza en lugar de la duración?
   Pista: busca «RiskMetrics cash flow mapping variance».
2. ¿Qué es el efecto apalancamiento, que relaciona caídas y volatilidad?
   Pista: busca «leverage effect stock volatility».
3. ¿Qué son la vanna y la volga, las derivadas que faltan en la tabla de la mesa?
4. ¿Por qué la volatilidad implícita suele cambiar con el precio de ejercicio de la opción?
   Pista: busca «volatility smile».
5. ¿Qué es un punto de la curva cupón cero y cómo se construye?
   Pista: busca «bootstrapping yield curve».

## Para saber más

### Para saber más

- [Cont: Empirical properties of asset returns: stylized facts and statistical issues](https://econpapers.repec.org/article/tafquantf/v_3a1_3ay_3a2001_3ai_3a2_3ap_3a223-236.htm) · el artículo clásico sobre los hechos estilizados
- [Comité de Basilea: requisitos mínimos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · factores de riesgo y sensibilidades en la norma
- [Kenneth R. French: biblioteca de datos](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) · la fuente de los índices semanales
- [Teorema de Taylor (Wikipedia)](https://en.wikipedia.org/wiki/Taylor%27s_theorem) · las formas del resto, en inglés
- [Griegas (Wikipedia)](https://en.wikipedia.org/wiki/Greeks_%28finance%29) · delta, gamma, vega y las demás
- [pandas: Series.autocorr](https://pandas.pydata.org/docs/reference/api/pandas.Series.autocorr.html) · la función de la práctica
- [QuantLib](https://www.quantlib.org/) · biblioteca libre de valoración
