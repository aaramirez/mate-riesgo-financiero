---
titulo: "VaR histórico, filtrado y Monte Carlo"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 04 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# VaR histórico, filtrado y Monte Carlo

*¿Cuánto puede perder mañana la mesa de Banco Ejemplo si no se supone que los rendimientos son normales? Con los últimos 500 días la respuesta es 1,22 millones de dólares al 99 %. Pero la cifra depende de cuántos días se miran, de cuánto pesa cada uno y de si se ajustan a la volatilidad de hoy. El capítulo construye la simulación histórica y sus variantes, la simulación de Monte Carlo con revaluación completa, el error de cada una y cómo reducirlo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) calculó el [**valor en riesgo**](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) (VaR, *value at risk*) suponiendo una distribución para los factores. Aquí se abandona la fórmula. Hay dos rutas: **dejar que la historia diga qué escenarios son posibles** o **sortearlos con un modelo** y revaluar la cartera en cada uno.

**Observación 4.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región. La mesa de tesorería que dirige **Nieves Landaeta** tiene un fondo de acciones (40 millones de dólares, M), 20 M en euros, un bono del Estado de 50 M de nominal y 0,6 M de opciones de compra vendidas sobre el fondo. **Fausto Arismendi**, director de riesgos, quiere saber cuánto puede perder mañana. Los 2 000 días de los cuatro factores (acciones, divisa, tasa y volatilidad implícita) son simulados. La pérdida de cada día se calcula revaluando la posición de hoy con los cambios de ese día, como en el [capítulo 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html): positiva si se pierde. Todo nivel de confianza se escribe $\alpha$ (Teoría del riesgo lo llama $p$).

> **Imagínalo así.** Para saber cuánto puede llover mañana puedes mirar el diario del pluviómetro y ver qué tan alta fue la lluvia en los peores días, o construir un modelo del clima y simular miles de mañanas. El diario no inventa nada, pero solo contiene lo que ya pasó. El modelo puede imaginar lo que nunca pasó, pero solo tan bien como esté construido.

Los tres procedimientos del capítulo comparten la última parte, revaluar la mesa y leer un cuantil; difieren en de dónde salen los escenarios.

*Diagrama: **Tres formas de llegar al VaR.** La histórica usa los cambios tal como ocurrieron, la filtrada los ajusta a la volatilidad de hoy y Monte Carlo los sortea de un modelo. Cada una apoya su resultado en un supuesto distinto.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-1))

## Simulación histórica: el cuantil empírico y su intervalo de confianza con estadísticos de orden (están en Inferencia estadística)

**Definición 4.2** (simulación histórica). Sean $\mathbf X_{t-n+1},\dots,\mathbf X_t$ los cambios de los factores de los últimos $n$ días y $\ell$ la función de pérdida de la cartera de hoy. La **simulación histórica** (*historical simulation*) toma las pérdidas hipotéticas $L_s=\ell(\mathbf X_s)$ como muestra de la pérdida de mañana. Con las pérdidas ordenadas de mayor a menor, $L_{[1]}\ge L_{[2]}\ge\dots\ge L_{[n]}$, el **VaR histórico** del curso es $L_{[k]}$ con $k=\lfloor n(1-\alpha)\rfloor$ (al menos 1).

Con 500 días y $\alpha=0{,}99$, $k=5$: el VaR es la quinta mayor pérdida, $1{,}221$ M. El [capítulo 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html) promedia además lo que hay más allá.

No todas las bibliotecas usan la misma regla. `np.quantile` interpola entre dos observaciones y da $1{,}182$ M con estos datos. Ninguna está «mal»; lo que sí importa es decir cuál se usa. Una **excepción** es un día con pérdida **mayor** que el VaR.

*Diagrama: **Las 500 pérdidas y su cola.** El VaR es la frontera de la zona sombreada. La pérdida más grande está lejísimos: el día 1 729 la mesa habría perdido 5,01 M, más del triple de la segunda peor de la ventana.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-2))

### ¿Cuánto puede equivocarse ese número?

El VaR histórico es una estimación hecha con muy pocos datos: con 500 días solo quedan cuatro pérdidas por encima. Para medir su error hay un truco que no supone nada sobre la distribución. Si $q_\alpha$ es el cuantil **verdadero** y las pérdidas son independientes, cada una lo supera con probabilidad $1-\alpha$. El número de pérdidas que lo superan es entonces una binomial, y de ella salen los rangos del intervalo. (Los [estadísticos de orden](https://aaramirez.github.io/mate-inferencia/10-estadisticos-de-orden-y-distribucion-empirica.html) se estudian en Inferencia estadística.)

> **Laboratorio interactivo: Intervalo del cuantil: mira estrecharse la banda de confianza del VaR histórico al 99 % con el tamaño de la muestra, y cuánto más ancha es al 99,9 %**
>
> Arranca en los últimos 1 000 días. Antes de cambiar el nivel, apuesta: al 99,9 %, ¿la banda es el doble de ancha, diez veces o ni siquiera tiene extremo superior? Después compara con la muestra simulada, donde el cuantil verdadero se conoce.
>
> Cada fila es un tamaño de muestra; la resaltada es la elegida. El nivel 99,9 % y las muestras de menos de 1 000 días se activan al apostar.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-1

**Proposición 4.3** (intervalo del cuantil con estadísticos de orden). Sean $L_1,\dots,L_n$ independientes con distribución continua y $q_\alpha$ su cuantil. Sea $N$ el número de pérdidas mayores o iguales que $q_\alpha$. Entonces $N\sim\text{Binomial}(n,1-\alpha)$ y, para $1\le a<b\le n$,

$$
P\bigl(L_{[b]}<q_\alpha\le L_{[a]}\bigr)=P(a\le N<b).\tag{4.1}
$$

**Demostración · [Proposición 4.3](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-intervalo).** Como la distribución es continua, $P(L_i\ge q_\alpha)=1-F(q_\alpha)=1-\alpha$, e independiente entre observaciones; por eso $N$ es binomial. La $a$-ésima mayor pérdida cumple $L_{[a]}\ge q_\alpha$ exactamente cuando hay al menos $a$ pérdidas $\ge q_\alpha$, es decir, $N\ge a$. Y $L_{[b]}<q_\alpha$ exactamente cuando hay menos de $b$ pérdidas $\ge q_\alpha$, es decir, $N<b$. La intersección de ambos sucesos es $\{a\le N<b\}$. $\blacksquare$

∎

Se eligen $a$ y $b$ como los cuantiles 0,025 y 0,975 de la binomial. Con $n=1\,000$ y $\alpha=0{,}99$, $N$ tiene media 10, $a=4$, $b=17$ y la probabilidad es del 96,4 % (el 95 % pedido no se alcanza exactamente porque $N$ es entera). Con los últimos 1 000 días del caso, el intervalo va de $0{,}786$ a $1{,}333$ M, y el punto es $1{,}023$ M.

*Diagrama: **De la binomial a los rangos.** La altura de cada barra es la probabilidad de que $N$ pérdidas superen el cuantil verdadero. Las barras verdes juntan 96,4 %; sus bordes dan las posiciones 4 y 17 de las pérdidas ordenadas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-3))

El intervalo es válido bajo **independencia**. En los mercados las pérdidas grandes llegan en rachas y el error real es mayor.

## El tamaño de la ventana: sesgo frente a varianza

La **ventana** (*window*) es la cantidad de días $n$ que se miran. Una ventana corta reacciona rápido y se apoya en pocos datos; una larga promedia épocas distintas, así que responde a la pregunta «cuánto se perdía en general» y no «cuánto se puede perder ahora». Antes de ver la teoría, muévela.

> **Laboratorio interactivo: Ventana histórica: mueve la ventana de 250 a 1000 días y mira el VaR saltar cuando un día extremo entra y sale de ella**
>
> La crisis simulada ocurre entre los días 1 701 y 1 740, y el día 1 729 la mesa habría perdido 5,01 M. Apuesta: con ventana de 250 días, cuando ese día sale de la ventana, ¿cuánto cae el VaR? Después mueve la ventana y el día.
>
> La ventana se mueve con el día. Elige primero tu apuesta para mover los controles; el botón alterna entre el último día que incluye la pérdida grande y el primero que no.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-2

El resultado sorprende la primera vez: el VaR no sabe **cuánto** perdió un día, solo cuántos días perdieron más que el umbral.

**Proposición 4.4** (un día mueve el cuantil a lo sumo un puesto). Sea $y$ la muestra que se obtiene al añadir un valor $z$, de cualquier tamaño, a la muestra $x$ de $n$ valores. Para $2\le k\le n$, $x_{[k]}\le y_{[k]}\le x_{[k-1]}$.

**Demostración · [Proposición 4.4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-un-dia).** Como $y$ contiene a $x$, la $k$-ésima mayor de $y$ no puede ser menor que la de $x$: hay al menos $k$ valores de $y$ no menores que $x_{[k]}$. Por el otro lado, en $x$ hay a lo sumo $k-2$ valores mayores estrictamente que $x_{[k-1]}$; añadir $z$ agrega a lo sumo uno, así que en $y$ hay a lo sumo $k-1$ y por tanto $y_{[k]}\le x_{[k-1]}$. $\blacksquare$

∎

Una pérdida de 5 o de 500 M movería el VaR lo mismo. Por eso, cuando los 5,01 M salen de la ventana de 250, el VaR solo baja de $1{,}503$ a $1{,}353$ M. Y por eso el VaR da **saltos** fechados: sube cuando entra un día grande y baja, sin motivo en el mercado de ese momento, $n$ días después (el **efecto fantasma** del [capítulo 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)).

*Diagrama: **Tres ventanas sobre los mismos días.** La de 250 sube y baja a saltos, la de 1 000 casi no se entera de la crisis. Al cierre del día 2 000 dan 1,054, 1,221 y 1,023 M (250, 500 y 1 000 días), y la de 2 000 da 0,959 M.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-4))

¿Cuál es la correcta? Con datos reales no hay respuesta: el cuantil verdadero no se observa. En una **simulación** sí, y ahí se ve el dilema. El **error cuadrático medio** de un estimador se descompone en $\text{sesgo}^2+\text{varianza}$. Con días independientes e idénticos no hay sesgo por cambios de régimen: el error baja al crecer $n$. Con volatilidad en racimos, el cuantil de mañana cambia de un día a otro y **ninguna ventana lo sigue**.

*Diagrama: **El experimento.** Se simulan 120 000 días con un **GARCH**(1,1) (*generalized autoregressive conditional heteroskedasticity*, un modelo en el que la volatilidad de hoy depende de la sorpresa y la volatilidad de ayer; [capítulo 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)) de parámetros parecidos a los del fondo y se compara cada estimación con el cuantil verdadero del día siguiente. Con independencia el error cae de 0,46 a 0,09; con GARCH se queda entre 0,77 y 0,89 en las ventanas del dibujo (0,91 con 300 días): ninguna baja de ahí.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-5))

La línea discontinua del dibujo anticipa la solución: ajustar la historia a la volatilidad de hoy. Antes, una solución intermedia.

## Ponderación por antigüedad de Boudoukh, Richardson y Whitelaw

La ponderación **BRW** (iniciales de Boudoukh, Richardson y Whitelaw, 1998) parte de una idea: no tratar igual al día de ayer y al de hace dos años: cada día pesa menos cuanto más viejo es.

**Definición 4.5** (ponderación BRW). Con $\lambda\in(0,1)$ y $i=0$ para el día más reciente, el día de antigüedad $i$ recibe

$$
w_i=\frac{\lambda^i(1-\lambda)}{1-\lambda^n},\qquad i=0,\dots,n-1,\tag{4.2}
$$

que suman 1. Se ordenan las pérdidas de mayor a menor y se acumulan sus pesos: el VaR es la $k^*$-ésima mayor, con $k^*$ el mayor $k$ tal que el peso de las $k$ mayores no supera $1-\alpha$ (al menos 1).

Con pesos iguales, $1/n$, se recupera $k^*=\lfloor n(1-\alpha)\rfloor$, la convención del curso.

> **Laboratorio interactivo: Pesos por antigüedad: mueve el factor de decaimiento y mira cuánto pesa la crisis de hace más de un año en el VaR de hoy**
>
> La crisis está a 260 días o más del día 2 000 (algo más de un año hábil). Apuesta: con λ = 0,99, ¿cuánto pesan en total sus 40 días? Con λ = 1 todos pesan igual y el VaR es el histórico simple.
>
> La barra es el peso del día en la ventana de 500. La tabla acumula los pesos de las mayores pérdidas hasta pasar el 1 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-3

*Diagrama: **Los pesos según la antigüedad.** Cada curva reparte 100 % entre los 500 días. Cuanto menor es λ, más se concentran en los últimos días y menos cuenta la banda de la crisis.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-6))

**Proposición 4.6** (días efectivos y límite). (a) Cuando $\lambda\to1$, $w_i\to1/n$. (b) El **número efectivo de días**, $n_{\text{ef}}=1/\sum w_i^2$, vale

$$
n_{\text{ef}}=\frac{(1+\lambda)(1-\lambda^n)}{(1-\lambda)(1+\lambda^n)}\xrightarrow[n\to\infty]{}\frac{1+\lambda}{1-\lambda}.
$$

**Demostración · [Proposición 4.6](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-nef).** (a) $w_i=\lambda^i\big/\sum_{j=0}^{n-1}\lambda^j$; cuando $\lambda\to1$ el numerador tiende a 1 y el denominador a $n$. (b) $\sum_i w_i^2=\frac{(1-\lambda)^2}{(1-\lambda^n)^2}\sum_{i=0}^{n-1}\lambda^{2i}=\frac{(1-\lambda)^2}{(1-\lambda^n)^2}\cdot\frac{1-\lambda^{2n}}{1-\lambda^2}$. Como $1-\lambda^{2n}=(1-\lambda^n)(1+\lambda^n)$ y $1-\lambda^2=(1-\lambda)(1+\lambda)$, queda $\sum w_i^2=\frac{(1-\lambda)(1+\lambda^n)}{(1+\lambda)(1-\lambda^n)}$, cuyo inverso es la fórmula; como $\lambda^n\to0$, el límite es $(1+\lambda)/(1-\lambda)$. $\blacksquare$

∎

Con $\lambda=0{,}99$ los 500 días valen como 196 días iguales; con $0{,}97$, como 66. La **vida media**, los días que tarda el peso en reducirse a la mitad, es $\ln 0{,}5/\ln\lambda$: 69 con $0{,}99$ y 23 con $0{,}97$.

| $\lambda$ | 1 | 0,999 | 0,995 | 0,99 | 0,97 |
|---|---|---|---|---|---|
| VaR 99 % (M), día 2 000 | 1,221 | 1,333 | 1,221 | 1,054 | 0,628 |
| peso de la crisis | 8,0 % | 7,7 % | 5,4 % | 2,4 % | 0,03 % |

El VaR no es monótono en $\lambda$: al cambiar los pesos cambia qué pérdida cruza el 1 % acumulado. Elegir $\lambda$ es elegir cuánta memoria se quiere, y esa elección se valida contando excepciones ([capítulo 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html)).

## Simulación histórica filtrada: el reescalado por volatilidad de Hull y White y el *bootstrap* de los residuos de un GARCH

La ponderación cambia **cuánto pesa** cada día, pero no **qué tan grande** es. La **simulación histórica filtrada** (FHS, *filtered historical simulation*) cambia el tamaño: un movimiento de 2 % en un mes tranquilo equivale a algo mucho mayor en un mes agitado. El **reescalado de Hull y White** (1998) divide cada cambio por la volatilidad de aquel día y lo multiplica por la de hoy:

$$
\tilde X_{j,s}=X_{j,s}\,\frac{\sigma_{j,t+1}}{\sigma_{j,s}},\qquad s=t-n+1,\dots,t .\tag{4.3}
$$

Aquí $\sigma_{j,s}$ es la volatilidad del factor $j$ prevista para el día $s$ con información anterior, y $\sigma_{j,t+1}$ la de mañana. En el curso se estima con **EWMA** (*exponentially weighted moving average*, promedio con pesos exponenciales) de $\lambda=0{,}94$ sobre cada factor ([capítulo 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)); también sirve un GARCH.

**Proposición 4.7** (qué estima el reescalado). Sea $\mathbf X_s=D_s\mathbf Z_s$, con $D_s$ diagonal de volatilidades positivas conocidas un día antes y $\mathbf Z_s$ vectores independientes, con la misma distribución $F_Z$, cada uno independiente del pasado. Sean $\tilde{\mathbf X}_s=D_{t+1}D_s^{-1}\mathbf X_s$ los cambios reescalados de los últimos $n$ días. Entonces la distribución empírica de los $\tilde{\mathbf X}_s$ converge uniformemente, en probabilidad cuando $n\to\infty$, a la distribución de $\mathbf X_{t+1}$ condicionada a la información hasta $t$.

**Demostración · [Proposición 4.7](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-hw-valido).** Por álgebra, $\tilde{\mathbf X}_s=D_{t+1}D_s^{-1}D_s\mathbf Z_s=D_{t+1}\mathbf Z_s$. Dada la información hasta $t$, $D_{t+1}$ es una constante conocida y $\mathbf Z_{t+1}$ es independiente del pasado, así que $P(\mathbf X_{t+1}\le\mathbf x\mid\mathcal F_t)=F_Z(D_{t+1}^{-1}\mathbf x)$, con las desigualdades componente a componente. Como $D_{t+1}$ es diagonal y positiva, $\tilde{\mathbf X}_s\le\mathbf x$ equivale a $\mathbf Z_s\le D_{t+1}^{-1}\mathbf x$: la fracción de escenarios reescalados bajo $\mathbf x$ es $F_{Z,n}(D_{t+1}^{-1}\mathbf x)$, donde $F_{Z,n}$ es la distribución empírica de los $n$ residuos. La distancia entre las dos no supera $\sup_{\mathbf z}|F_{Z,n}(\mathbf z)-F_Z(\mathbf z)|$, que tiende a 0 por el teorema de Glivenko-Cantelli. $\blacksquare$

∎

La proposición dice qué se está suponiendo: la volatilidad puede cambiar, pero la **forma** de los residuos y su dependencia entre factores, no. Como se reescala la fila entera, las correlaciones de los residuos se conservan sin estimar una matriz. Visto desde hoy, cada $\tilde{\mathbf X}_s$ es un número ya conocido, no un sorteo de mañana: lo que aproxima la ley de mañana es el conjunto, y solo con ventanas largas. Además, la proposición usa las volatilidades verdaderas. En la práctica se estiman, y si el modelo de volatilidad es malo, los residuos no se parecen entre sí y el método hereda el error.

> **Laboratorio interactivo: Filtrado por volatilidad: compara el VaR histórico simple y el filtrado en la semana posterior a un choque**
>
> Arranca en el día 2 000 (el simple es 1,221 M y el filtrado 1,083 M: hoy hay menos volatilidad que en el promedio de la ventana). Apuesta: en la semana que sigue al día 1 729, ¿el filtrado es parecido al simple, una vez y media o el triple?
>
> Cada VaR usa los 500 días anteriores al día que pronostica. La gráfica muestra 61 días alrededor del elegido.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-4

*Diagrama: **Dos VaR en la crisis.** El filtrado reacciona en días; el simple se queda casi plano y deja pasar pérdidas. Entre los días 1 701 y 1 740 el simple tiene 4 excepciones y el filtrado 2.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-7))

### Más de un día: *bootstrap* de los residuos de un GARCH

Para un horizonte de $h$ días no basta con sumar, porque la volatilidad del día 2 depende de lo que pase el día 1. **Barone-Adesi, Giannopoulos y Vosper** (1999) simulan la recursión: se sortea con reemplazo una fila de residuos (el [*bootstrap*](https://aaramirez.github.io/mate-inferencia/12-remuestreo.html)), se multiplica por la volatilidad vigente, se actualiza la volatilidad con el GARCH y se repite.

*Diagrama: **La filtrada paso a paso.** La rama izquierda es el reescalado de un día; la derecha recorre $h$ días actualizando la volatilidad antes de cada sorteo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-8))

Con un GARCH(1,1) normal de media cero ajustado por factor a los 2 000 días (para el fondo, $\alpha_1=0{,}094$ y $\beta_1=0{,}886$) y 200 000 trayectorias de residuos sorteados, el VaR al 99 % es $0{,}969$ M a un día y $3{,}161$ M a diez. Escalar el de un día por $\sqrt{10}$ daría $3{,}066$: aquí la regla de la raíz se queda un poco corta, y no tiene por qué acertar (el [capítulo 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) la pone a prueba).

### Práctica (en la terminal): Tres VaR históricos sobre tres activos: ¿cuál reacciona primero a una crisis?

Calculas el VaR al 99 % de una cartera equiponderada de tres fondos cotizados (acciones de EE. UU., bonos largos del Tesoro y oro) por simulación histórica simple, ponderada por antigüedad y filtrada con un GARCH. Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `var_tres.py`.

```
"""Cap. 4: VaR 99 % de una cartera equiponderada de tres activos por tres métodos. Uso: python var_tres.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from arch import arch_model

import rf

ACTIVOS = ["SPY", "TLT", "GLD"]          # acciones de EE. UU., bonos largos del Tesoro y oro
VENTANA, LAM, ALFA = 500, 0.99, 0.99

def cierres(simbolo):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?range=20y&interval=1d"
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=30) as resp:
        r = json.load(resp)["chart"]["result"][0]
    fechas = pd.to_datetime(r["timestamp"], unit="s").normalize()
    return pd.Series(r["indicators"]["adjclose"][0]["adjclose"], index=fechas, name=simbolo)

try:
    precios = pd.concat([cierres(s) for s in ACTIVOS], axis=1).dropna()
    rend = np.log(precios / precios.shift()).dropna()
    print("precios públicos:", rend.index[0].date(), "a", rend.index[-1].date())
    inicio_crisis = rend.index.searchsorted(pd.Timestamp("2020-02-20"))
except Exception as error:               # sin red o sin servicio: datos del curso
    print("no se pudo descargar (", error, "); se usan los datos simulados del curso")
    m = rf.mercado()
    rend = pd.DataFrame({"acciones": m.acciones, "divisa": m.divisa, "bono": -4.45 * m.tasa})
    inicio_crisis = 1700

x = rend.to_numpy()
n, k = x.shape
pesos = np.full(k, 1 / k)

def perdida(esc):                        # pérdida de 1 dólar repartido en partes iguales
    return -(np.expm1(esc) @ pesos)

# volatilidad GARCH de cada activo: parámetros estimados solo con datos previos a la crisis
sigma = np.zeros((n, k))
for j in range(k):
    y = 100 * x[:, j]
    ajuste = arch_model(y[:inicio_crisis], mean="Zero", rescale=False).fit(disp="off")
    completo = arch_model(y, mean="Zero", rescale=False).fix(ajuste.params)
    sigma[:, j] = completo.conditional_volatility / 100
z = x / sigma

filas = []
for t in range(VENTANA, n):              # VaR para el día t con los días anteriores
    w = slice(t - VENTANA, t)
    p = perdida(x[w])
    simple = np.sort(p)[-int(VENTANA * (1 - ALFA) + 1e-9)]
    peso = LAM ** np.arange(VENTANA - 1, -1, -1)
    peso /= peso.sum()
    orden = np.argsort(-p)
    q = max(np.searchsorted(np.cumsum(peso[orden]), 1 - ALFA + 1e-12, side="right"), 1)
    ponderado = p[orden[q - 1]]
    filtrado = np.sort(perdida(z[w] * sigma[t]))[-int(VENTANA * (1 - ALFA) + 1e-9)]
    filas.append((rend.index[t], perdida(x[t]), simple, ponderado, filtrado))
v = pd.DataFrame(filas, columns=["dia", "perdida", "simple", "antigüedad", "filtrada"]).set_index("dia")

i = inicio_crisis - VENTANA
base = v.iloc[i - 1][["simple", "antigüedad", "filtrada"]]
print("VaR en % el día anterior a la crisis:", (100 * base).round(2).to_dict())
for col in base.index:
    sube = np.nonzero(v[col].iloc[i:].to_numpy() > 1.25 * base[col])[0]
    print(f"{col:11s} supera en 25 % ese nivel tras {sube[0] if len(sube) else 'más de ' + str(n - inicio_crisis)} días;"
          f" máximo en los 60 días: {100 * v[col].iloc[i:i + 60].max():.2f} %")
tramo = v.iloc[i - 40:i + 100]
for col in ["simple", "antigüedad", "filtrada"]:
    print(f"excepciones de {col:11s} en los 100 días de crisis: {(v.perdida.iloc[i:i + 100] > v[col].iloc[i:i + 100]).sum()}")

tramo[["perdida", "simple", "antigüedad", "filtrada"]].plot(figsize=(10, 5))
plt.ylabel("pérdida (fracción de la cartera)")
plt.xlabel("")
plt.tight_layout()
plt.savefig("var_tres.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python var_tres.py

# macOS y Linux
python3 var_tres.py
```

3. Cambia `LAM` a 0.97 y a 0.995 y compara los días de reacción.

**Qué observar:** con los datos de diciembre de 2026, el día antes del 20 de febrero de 2020 el VaR era 0,98 % (simple), 1,00 % (antigüedad) y 0,87 % (filtrado). Para superar ese nivel en 25 %, el filtrado tardó 3 días, el ponderado 4 y el simple 18; en los 100 días siguientes tuvieron 3, 4 y 8 excepciones. Fíjate en el final del tramo: el ponderado sigue en su máximo meses después, porque los días de la crisis siguen siendo los peores de la ventana. Los parámetros del GARCH se estiman solo con datos anteriores a la crisis. Si no hay red, el programa usa los datos simulados del curso y lo dice; tus cifras variarán con la fecha.

## Monte Carlo: generar factores con Cholesky o con cópulas y revaluar la cartera (la generación está en Simulación)

La **simulación de Monte Carlo** elige un modelo para $\mathbf X$, sortea muchos escenarios y revalúa. Sirve cuando no hay fórmula (opciones, horizontes, colas) y puede imaginar escenarios que la historia no contiene.

**Definición 4.8** (VaR por Monte Carlo). Con escenarios $\mathbf X^{(1)},\dots,\mathbf X^{(n)}$ sorteados del modelo y $L^{(i)}=\ell(\mathbf X^{(i)})$, el VaR simulado es el cuantil empírico $L_{[k]}$ de esas pérdidas, con $k=\lfloor n(1-\alpha)\rfloor$.

Para factores normales correlacionados se usa la **descomposición de Cholesky** (*Cholesky decomposition*) $\Sigma=AA^\top$ con $A$ triangular inferior.

**Proposición 4.9** (correlacionar normales). Si $\mathbf Z$ tiene componentes $N(0,1)$ independientes y $\Sigma=AA^\top$, entonces $\mathbf X=A\mathbf Z$ es normal de media cero y covarianza $\Sigma$.

**Demostración · [Proposición 4.9](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-cholesky).** Una transformación lineal de un vector normal es normal. $E[A\mathbf Z]=AE[\mathbf Z]=0$ y $\operatorname{Cov}(A\mathbf Z)=A\,I\,A^\top=\Sigma$. $\blacksquare$

∎

Con la covarianza «de calma» del [capítulo 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html), en la mesa $A$ tiene en la primera columna $(0{,}0125,\ 0{,}0018,\ 0{,}00015,\ -0{,}0056)$: con un shock común, cuando las acciones caen, la volatilidad sube. Si las marginales no son normales se usa una **cópula** (*copula*): se sortean uniformes dependientes y se aplica a cada una su cuantil marginal ([capítulo 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html); la generación se estudia en [Simulación](https://aaramirez.github.io/mate-simulacion/05-vectores-y-dependencia.html)).

*Diagrama: **Monte Carlo de principio a fin.** El ciclo termina cuando el error estándar es suficiente; si no, se agregan escenarios o se usan técnicas de reducción de varianza.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-9))

Con un millón de escenarios y **revaluación completa** (*full revaluation*: cada opción y el bono se vuelven a valorar), el VaR es $0{,}840$ M al 99 % y $1{,}127$ M al 99,9 %. Está por debajo de los 1,221 M del histórico porque la covarianza de calma no incluye la crisis que sí está en la historia: el modelo responde a una pregunta distinta.

## El error de Monte Carlo en un cuantil y cuántos escenarios hacen falta

Cada semilla da otra cifra. ¿Cuánta diferencia cabe esperar y cómo baja con $n$?

> **Laboratorio interactivo: Monte Carlo que converge: aumenta el número de escenarios y mira el VaR estabilizarse y su error estándar bajar como 1/√n**
>
> El VaR del modelo es 0,8398 M. Apuesta: ¿cuántos escenarios hacen falta para que el error estándar baje de 0,01 M? Prueba también varias semillas con pocos escenarios.
>
> El eje horizontal es logarítmico. Elige tu apuesta para mover n.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-5

**Teorema 4.10** (varianza asintótica del cuantil). Sean $L_1,L_2,\dots$ independientes con distribución $F$, derivable en el cuantil $q=F^{-1}(\alpha)$ con densidad $f(q)>0$. Sea $\hat q_n=L_{(k_n)}$ (la $k_n$-ésima de menor a mayor) con $k_n-n\alpha$ acotado. Entonces

$$
\sqrt n\,(\hat q_n-q)\ \xrightarrow{d}\ N\!\Bigl(0,\ \frac{\alpha(1-\alpha)}{f(q)^2}\Bigr).\tag{4.4}
$$

**Demostración · [Teorema 4.10](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-cuantil).** Fija $x$. El evento $\{\hat q_n\le q+x/\sqrt n\}$ ocurre si y solo si al menos $k_n$ observaciones no superan $q+x/\sqrt n$. Su número $M_n$ es Binomial($n,p_n$) con $p_n=F(q+x/\sqrt n)$, y por la derivabilidad, $p_n=\alpha+f(q)x/\sqrt n+o(n^{-1/2})$. Así,

$$
P\bigl(\sqrt n(\hat q_n-q)\le x\bigr)=P\!\left(\frac{M_n-np_n}{\sqrt{np_n(1-p_n)}}\ge\frac{k_n-np_n}{\sqrt{np_n(1-p_n)}}\right).
$$

El lado izquierdo de la desigualdad converge en distribución a $N(0,1)$ aunque $p_n$ cambie con $n$: es el teorema de Berry-Esseen, cuya cota depende de $p_n(1-p_n)$, que tiende a $\alpha(1-\alpha)>0$. El lado derecho converge a $-f(q)x/\sqrt{\alpha(1-\alpha)}$, porque $k_n-np_n=(k_n-n\alpha)-f(q)x\sqrt n+o(\sqrt n)$ y el primer término está acotado. La probabilidad tiende entonces a $1-\Phi\bigl(-f(q)x/\sqrt{\alpha(1-\alpha)}\bigr)=\Phi\bigl(xf(q)/\sqrt{\alpha(1-\alpha)}\bigr)$, la función de distribución de la normal del enunciado. $\blacksquare$

∎

El **error estándar** (*standard error*) es, entonces, aproximadamente

$$
\operatorname{se}(\hat q_n)\approx\frac{\sqrt{\alpha(1-\alpha)}}{f(q)\sqrt n}.\tag{4.5}
$$

La densidad $f(q)$ no se conoce; aquí se estima con la simulación grande: $0{,}0699$ al 99 % y $0{,}0090$ al 99,9 % (por millón de dólares de pérdida).

| escenarios $n$ | se del VaR 99 % (M) | se del VaR 99,9 % (M) |
|---|---|---|
| 1 000 | 0,045 | 0,111 |
| 10 000 | 0,014 | 0,035 |
| 100 000 | 0,0045 | 0,011 |

Para bajar el error al 99 % hasta 0,01 M hacen falta unos 20 200 escenarios; hasta 0,001 M, unos dos millones: **diez veces menos error cuesta cien veces más escenarios**. Al 99,9 % el error es 2,5 veces mayor, porque la densidad en el cuantil es mucho más pequeña. La misma fórmula dice cuán inexacto es el VaR **histórico** de 500 días, con $f$ estimada en la historia. El error de **modelo**, en cambio, no baja con $n$. Más sobre análisis de resultados en [Simulación](https://aaramirez.github.io/mate-simulacion/08-analisis-de-resultados.html).

## Reducción de varianza para la cola: muestreo de importancia y variables de control con la aproximación delta-gamma

Casi todos los escenarios de Monte Carlo caen lejos de la cola: al 99 % solo 1 de cada 100 cuenta. La [reducción de varianza](https://aaramirez.github.io/mate-simulacion/09-reduccion-de-varianza.html) saca más información de cada escenario. Se trabaja sobre $p(x)=P(L>x)$, porque el error del cuantil es el error de $p$ dividido por $f(x)$.

El **muestreo de importancia** (*importance sampling*) sortea $\mathbf Z$ con la media desplazada a $\theta$, donde las pérdidas grandes son frecuentes, y corrige cada escenario con un peso.

> **Laboratorio interactivo: Muestreo de importancia: desplaza la distribución de muestreo hacia la cola y mira cuántos escenarios menos hacen falta para el mismo error**
>
> Arranca sin desplazar (Monte Carlo corriente). Apuesta: en el mejor desplazamiento, ¿cuántas veces menos escenarios hacen falta? Después activa la variable de control.
>
> La media de los factores se corre en la dirección que más hace perder a la mesa. Cada escenario de la cola entra con su peso.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-6

**Proposición 4.11** (muestreo de importancia con media desplazada). Sean $\mathbf Z\sim N(0,I_d)$, $\mathbf Y\sim N(\theta,I_d)$ y $w(\mathbf y)=\exp(-\theta^\top\mathbf y+\tfrac12|\theta|^2)$. Para toda $g$ integrable, $E[g(\mathbf Z)]=E[g(\mathbf Y)\,w(\mathbf Y)]$. Además, si $g=1_{\{u^\top\mathbf z>c\}}$ con $|u|=1$ y $\theta=m\,u$,

$$
E\bigl[g(\mathbf Y)w(\mathbf Y)^2\bigr]=e^{m^2}\,\Phi(-c-m).\tag{4.6}
$$

**Demostración · [Proposición 4.11](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-is).** La densidad de $\mathbf Y$ es $\varphi_\theta(\mathbf y)=(2\pi)^{-d/2}e^{-|\mathbf y-\theta|^2/2}$ y $\varphi_0(\mathbf y)/\varphi_\theta(\mathbf y)=\exp(-\theta^\top\mathbf y+|\theta|^2/2)=w(\mathbf y)$; entonces $E[g(\mathbf Y)w(\mathbf Y)]=\int g\,w\,\varphi_\theta=\int g\,\varphi_0=E[g(\mathbf Z)]$. Para el segundo momento, $\int g\,w^2\varphi_\theta=\int g\,w\,\varphi_0$, y $w(\mathbf y)\varphi_0(\mathbf y)=(2\pi)^{-d/2}e^{|\theta|^2}e^{-|\mathbf y+\theta|^2/2}$, es decir, $e^{|\theta|^2}$ veces la densidad de $N(-\theta,I_d)$. Su probabilidad de $\{u^\top\mathbf y>c\}$ es la de $N(-m,1)>c$, o sea $\Phi(-c-m)$. $\blacksquare$

∎

El estimador sigue siendo **insesgado** para cualquier $\theta$; lo que cambia es la varianza, $E[gw^2]-p^2$. Para una pérdida lineal, el óptimo queda cerca de $m=c$: la media de muestreo se pone **en el umbral**. Para la mesa se toma la dirección de la pérdida delta, $u=-A^\top b/|A^\top b|$, y $m=x/\sigma_\delta$, donde $\sigma_\delta=0{,}3414$ M es la desviación de la pérdida delta. Al 99 %, $m=2{,}46$. La revaluación sigue siendo completa: la linealización solo sirve para **elegir** el desplazamiento.

*Diagrama: **La misma pérdida, muestreada de dos maneras.** Con la media desplazada cerca de la mitad de los escenarios cae en la cola en lugar del 1 %, y cada uno entra con un peso menor que uno.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-10))

### Variable de control

Una **variable de control** (*control variate*) es otra cantidad, correlacionada con la que se quiere estimar y con media conocida. Aquí, el indicador de que la pérdida **delta-gamma** supera el umbral.

**Proposición 4.12** (coeficiente óptimo de control). Sean $G$ el estimando y $C$ con $E[C]=\mu_C$ conocida. Para $\hat p_\beta=\overline G-\beta(\overline C-\mu_C)$, $E[\hat p_\beta]=E[G]$ y la varianza es mínima con $\beta^*=\operatorname{Cov}(G,C)/\operatorname{Var}(C)$, donde vale $\operatorname{Var}(G)(1-\rho^2)/n$.

**Demostración · [Proposición 4.12](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-control).** Como $E[\overline C]=\mu_C$, el término añadido tiene media cero. $n\operatorname{Var}(\hat p_\beta)=\operatorname{Var}(G)-2\beta\operatorname{Cov}(G,C)+\beta^2\operatorname{Var}(C)$, una parábola convexa en $\beta$ con mínimo en $\beta^*$. Al sustituirlo queda $\operatorname{Var}(G)-\operatorname{Cov}^2/\operatorname{Var}(C)=\operatorname{Var}(G)(1-\rho^2)$. $\blacksquare$

∎

Para usarlo hace falta $\mu_C=P(L^{\delta\gamma}>x)$. La pérdida delta-gamma no tiene un cuantil cerrado, pero es barata: no necesita revaluar. Aquí se obtiene con cuatro millones de escenarios (1,169 % al 99 %); también se puede invertir su transformada ([formas cuadráticas](https://aaramirez.github.io/mate-probabilidad/16-formas-cuadraticas.html)). Cuántos escenarios menos hacen falta, respecto de Monte Carlo sin ayudas:

| técnica | umbral 99 % | umbral 99,9 % |
|---|---|---|
| control lineal (delta, media exacta) | 3,3 | 2,0 |
| control delta-gamma | 6,7 | 3,7 |
| muestreo de importancia | 36 | 240 |
| importancia y control delta-gamma | 104 | 383 |

La importancia gana más cuanto más rara es la cola; el control, al revés, porque el indicador delta-gamma se parece cada vez menos al verdadero (correlación 0,92 al 99 % y 0,85 al 99,9 %). Combinados, superan a cada técnica por separado en ambos niveles.

> **En la práctica.** Los bancos calculan el VaR de mercado cada noche, por lo general con simulación histórica o Monte Carlo. El estándar de riesgo de mercado del Comité de Basilea, conocido como **FRTB** (*Fundamental Review of the Trading Book*), mide con *expected shortfall* (**ES**, el promedio de la cola) al 97,5 % y calibra a un periodo de tensión ([documento d457](https://www.bis.org/bcbs/publ/d457.htm)). En Python, `numpy` y `scipy` bastan para los tres métodos, y `arch` ofrece el pronóstico por [*bootstrap*](https://arch.readthedocs.io/en/latest/univariate/forecasting.html). El [Open Source Risk Engine](https://www.opensourcerisk.org/) es un motor libre construido sobre QuantLib.

## Ejercicios

**Ejercicio 4.1** ★☆☆. Con 750 días y $\alpha=0{,}99$, ¿qué posición ocupa el VaR histórico de la convención del curso? ¿Cuántas pérdidas quedan por encima?

**Pista.** $k=\lfloor750\cdot0{,}01\rfloor$.

**Solución.** $k=\lfloor7{,}5\rfloor=7$: la 7.ª mayor, con 6 pérdidas estrictamente mayores si no hay empates.

**Ejercicio 4.2** ★☆☆. Con $\lambda=0{,}98$ y una ventana muy larga, calcula la vida media y el número efectivo de días.

**Pista.** Usa [Proposición 4.6](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-nef).

**Solución.** Vida media $\ln0{,}5/\ln0{,}98=34{,}3$ días; $n_{\text{ef}}\approx(1+0{,}98)/(1-0{,}98)=99$.

**Ejercicio 4.3** ★★☆. Un día de hace un año el fondo cayó 2 % cuando su volatilidad diaria era 1 %. Hoy es 2,5 %. ¿Qué cambio entra en el VaR filtrado? Si el día que hoy se pronostica tiene volatilidad igual a la de aquel día, ¿qué pasa?

**Pista.** Ecuación [(4.3)](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#eq:rf04-hw).

**Solución.** $-2\,\%\cdot2{,}5/1=-5\,\%$. Si las volatilidades coinciden, el factor es 1 y el cambio entra sin modificación.

**Ejercicio 4.4** ★★☆. Demuestra que si las volatilidades son constantes en el tiempo, la simulación filtrada y la simple dan el mismo VaR, sea cual sea la función de pérdida.

**Pista.** ¿Cuánto vale $D_{t+1}D_s^{-1}$?

**Solución.** Si $D_s=D$ para todo $s$, $D_{t+1}D_s^{-1}=I$ y $\tilde{\mathbf X}_s=\mathbf X_s$. Los escenarios son los mismos, por lo que las pérdidas y su cuantil coinciden.

**Ejercicio 4.5** ★★☆. ¿Cuántos escenarios hacen falta para un error estándar de 0,005 M en el VaR al 99 % de la mesa? Usa $\operatorname{se}=0{,}045$ con 1 000.

**Pista.** El error va como $1/\sqrt n$.

**Solución.** $n=1\,000\,(0{,}045/0{,}005)^2=81\,000$.

**Ejercicio 4.6** ★★★. ¿Cuál es el menor $n$ para que exista extremo superior (finito) del intervalo de [Proposición 4.3](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-intervalo) con probabilidad de fallo por ese lado de 2,5 %, al 99 % y al 99,9 %?

**Pista.** El extremo superior es $L_{[a]}$ con $a\ge1$: falla si $N=0$.

**Solución.** Se necesita $P(N=0)=\alpha^n\le0{,}025$, es decir, $n\ge\ln0{,}025/\ln\alpha$. Al 99 %: $367{,}04$, así que $n=368$. Al 99,9 %: $3\,687{,}0$, así que $n=3\,688$.

**Ejercicio 4.7** ★★★. Demuestra que en [(4.6)](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#eq:rf04-is), para $c>0$, el segundo momento es menor con $m=c$ que sin desplazar, y que el factor de mejora, $p(1-p)$ dividido por $E[gw^2]-p^2$, crece sin límite cuando $c\to\infty$.

**Pista.** Con $m=c$, $E[gw^2]=e^{c^2}\Phi(-2c)$. Usa $\Phi(-x)\approx\varphi(x)/x$.

**Solución.** Sin desplazar, $E[gw^2]=p=\Phi(-c)$. Con $m=c$, $e^{c^2}\Phi(-2c)=E[g(\mathbf Z)e^{-c\,u^\top\mathbf Z+c^2/2}]$, y en el suceso $u^\top\mathbf Z>c$ el peso es menor que $e^{-c^2/2}<1$, así que es menor que $p$. Asintóticamente, $E[gw^2]\approx e^{c^2}\varphi(2c)/(2c)=e^{-c^2}/(2c\sqrt{2\pi})$ y $p\approx e^{-c^2/2}/(c\sqrt{2\pi})$. Entonces $p^2\approx e^{-c^2}/(2\pi c^2)$ es menor que $E[gw^2]$ por un factor del orden de $c$, y $p(1-p)/E[gw^2]\approx 2e^{c^2/2}\to\infty$.

## Con la IA

### Prompt para la IA: Audita mi simulación histórica

```
Te describo cómo calculo un VaR (ventana, convención de cuantil, ponderación, modelo de volatilidad, horizonte, revaluación). Hazme preguntas de a una para encontrar el supuesto más débil, y propón una prueba concreta con datos para comprobarlo. No inventes cifras.
```

## La idea clave

La simulación histórica no supone normalidad, pero supone algo más fuerte: que la ventana elegida representa al mañana. La ponderación BRW y el reescalado de Hull y White son formas de hacer que la ventana se parezca más al día de hoy, una cambiando los pesos y otra los tamaños. Monte Carlo cambia ese supuesto por el del modelo: gana escenarios y pierde la garantía de que ocurrieron. En todos los casos la cifra lleva un error, que se mide con estadísticos de orden o con $\sqrt{\alpha(1-\alpha)}/(f(q)\sqrt n)$ y que la reducción de varianza achica en la cola.

*La simulación histórica no supone normalidad, pero supone algo más fuerte: que la ventana elegida representa al mañana.*

## Pruébate

### Pruébate

- **¿Qué es el VaR histórico de 500 días al 99 % en este curso?**
  Respuesta: La quinta mayor de las 500 pérdidas de la cartera de hoy.
- **¿Por qué una pérdida enorme no multiplica el VaR?**
  Respuesta: El cuantil solo cuenta cuántas pérdidas superan el umbral; un día lo mueve a lo sumo un puesto.
- **¿Qué se ajusta con la ponderación por antigüedad y qué con la filtrada?**
  Respuesta: La primera cambia el peso de cada día; la segunda, el tamaño de su cambio.
- **¿Cómo baja el error de Monte Carlo en un cuantil?**
  Respuesta: Como $1/\sqrt n$.
- **¿Qué hace el muestreo de importancia y qué garantiza el peso?**
  Respuesta: Muestrea donde está la cola; el peso mantiene el estimador insesgado.
- **¿Qué no arregla ninguna simulación?**
  Respuesta: Un modelo equivocado o una ventana que no representa al mañana.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el estimador de Harrell-Davis de un cuantil y en qué se diferencia del cuantil empírico?
   Pista: busca «Harrell-Davis quantile estimator».
2. ¿Qué son las secuencias de baja discrepancia (Sobol) y por qué convergen distinto de Monte Carlo?
   Pista: busca «quasi-Monte Carlo Sobol sequence».
3. ¿En qué consiste el muestreo estratificado sobre la aproximación delta-gamma?
   Pista: busca «stratified sampling value at risk».
4. ¿Qué es CAViaR y por qué estima el cuantil sin estimar la distribución?
   Pista: busca «conditional autoregressive value at risk».
5. ¿Qué es la simulación histórica ponderada por correlación y qué añade al reescalado por volatilidad?
   Pista: busca «correlation weighted historical simulation».

## Para saber más

### Para saber más

- [Boudoukh, Richardson y Whitelaw: The Best of Both Worlds](https://pages.stern.nyu.edu/~rwhitela/papers/hybrid%20risk98.pdf) · la ponderación por antigüedad
- [Historia de la simulación histórica filtrada](http://filteredhistoricalsimulation.com/history-of-fhs.php) · sitio de los autores del método, con sus artículos
- [Pritsker: The Hidden Dangers of Historical Simulation](https://www.federalreserve.gov/pubs/feds/2001/200127/200127abs.html) · cuándo y por qué responde tarde
- [Hendricks: Evaluation of Value-at-Risk Models Using Historical Data](https://www.newyorkfed.org/medialibrary/media/research/epr/96v02n1/9604hend.pdf) · comparación empírica de métodos
- [Glasserman, Heidelberger y Shahabuddin: importancia y estratificación para el VaR](https://business.columbia.edu/sites/default/files-efs/pubfiles/1394/Glasserman_importance_sampling_and_strat.pdf) · la versión delta-gamma del muestreo de importancia
- [Comité de Basilea: requisitos mínimos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · el marco que sustituye el VaR por el ES
- [arch: pronósticos](https://arch.readthedocs.io/en/latest/univariate/forecasting.html) · simulación y bootstrap con GARCH en Python
