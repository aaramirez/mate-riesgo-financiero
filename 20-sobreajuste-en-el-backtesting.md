---
titulo: "Sobreajuste en el backtesting de estrategias: sesgo de selección, deflated Sharpe ratio y validación con purga"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 20 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Sobreajuste en el backtesting de estrategias: sesgo de selección, deflated Sharpe ratio y validación con purga

*La mesa de Banco Ejemplo trae una estrategia con un Sharpe anual de 1,5 en cinco años de datos simulados. Suena muy bien, hasta que alguien pregunta cuántas variantes se probaron antes de dar con ella: fueron cien. El capítulo convierte esa pregunta en estadística: el error del Sharpe cuando los rendimientos no son normales, lo que alcanza la mejor de muchas estrategias sin habilidad, el *deflated Sharpe ratio*, la probabilidad de sobreajuste, las fugas de información y la validación con purga, y las pruebas múltiples.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html.

El material de Matemática está en proceso de curado: puede tener errores.

Quien prueba cien ideas sobre la misma historia y se queda con la mejor no ha hecho un experimento: ha hecho cien y ha contado solo uno. El **sobreajuste** (*overfitting*) es ajustar una regla al ruido de los datos en lugar de a algo que vaya a repetirse. Este capítulo mide cuánto engaña y cómo descontarlo.

**Observación 20.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Nieves Landaeta** dirige la mesa de tesorería y **Fausto Arismendi** es el director de riesgos. Nieves propone una estrategia con un Sharpe anual de 1,5 medido en 1 250 días, asimetría −0,5 y curtosis 6 (no en exceso). Fausto pregunta cuántas variantes se probaron: 100. Todas las cifras son inventadas.

## El *backtest* de una estrategia como prueba de hipótesis, y en qué se diferencia del *backtesting* de un modelo de riesgo

Un **backtest** (*backtest*, simulación histórica de una regla) aplica hoy una regla de compra y venta a precios pasados y mide qué habría ganado. La pregunta útil no es «¿ganó?», sino «¿ganaría una regla sin ninguna habilidad lo mismo, solo por azar?». Eso es una prueba de hipótesis: la **hipótesis nula** $H_0$ es que el rendimiento medio de la regla, por encima de la tasa libre de riesgo, es cero o negativo.

> **Imagínalo así.** Un tirador dispara a una pared y después pinta la diana alrededor del agujero más bonito. Cada disparo es real; lo falso es decir que apuntó ahí. El registro de todos los disparos es lo único que permite juzgarlo.

El [backtesting del capítulo 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html) es otra cosa. Allí el modelo de riesgo se fija **antes** y cada día hace una afirmación que se compara con lo que pasó. Aquí la misma historia sirve para inventar la regla, elegirla y evaluarla. La diferencia cambia la distribución del estadístico: no es la de una prueba, sino la del máximo de muchas.

**Definición 20.2** (registro de pruebas). Sean $N$ reglas distintas evaluadas sobre los mismos $T$ períodos, con rendimientos en exceso $r_{n,t}$. El **registro de pruebas** (*trials log*) es la tabla $T\times N$ de todos esos rendimientos, incluidas las reglas descartadas. La **estrategia seleccionada** es la que maximiza el criterio, por ejemplo el Sharpe.

**Ejemplo 20.3** (la tabla de Nieves). La mesa probó 100 variantes (ventanas, umbrales, activos). Se evalúa la ganadora, pero la prueba de hipótesis correcta se hace sobre la pregunta «¿el máximo de 100 puede llegar a 1,5 sin habilidad?».

*Diagrama: **Dos backtests distintos.** Arriba, un modelo fijado de antemano; abajo, una búsqueda que se repite sobre la misma historia.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-1))

## La razón de Sharpe y su error estándar con rendimientos no normales: el efecto de la asimetría y la curtosis

**Definición 20.4** (razón de Sharpe). Con rendimientos en exceso $r_t$ de media $\mu$ y desviación $\sigma>0$ por período, la **razón de Sharpe** (*Sharpe ratio*) es $\mathrm{SR}=\mu/\sigma$ y su estimador es $\widehat{\mathrm{SR}}=\bar r/s$, con $\bar r$ la media y $s$ la desviación muestrales. Con $q$ períodos al año y rendimientos independientes, la anualizada es $\mathrm{SR}\sqrt q$.

El estimador es un cociente de dos cosas que se calculan con los mismos datos, y por eso tiene ruido propio. Antes de la fórmula, mira cuánto cambia ese ruido cuando los rendimientos tienen colas. La **asimetría** $\gamma_3$ (*skewness*) mide si las caídas grandes son más frecuentes que las subidas grandes; la **curtosis** $\gamma_4$ (*kurtosis*), cuánto pesan las colas (3 en la normal).

> **Laboratorio interactivo: Sharpe con colas: mueve la asimetría y la curtosis de los rendimientos y mira ensancharse el intervalo de confianza del Sharpe**
>
> Arranca en el caso de la mesa (1,5 anual, cinco años de días, $\gamma_3=-0{,}5$, $\gamma_4=6$). **Apuesta antes**: con $\gamma_3=-2$, $\gamma_4=12$ y datos **mensuales**, ¿cuánto crece el error estándar frente al de rendimientos normales? Al elegir tu apuesta se activan la frecuencia y los dos momentos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-1

**Teorema 20.5** (distribución asintótica del Sharpe (Mertens)). Sean $r_1,\dots,r_T$ independientes, con la misma distribución, $E[r^4]<\infty$, asimetría $\gamma_3$ y curtosis $\gamma_4$. Entonces

$$
\begin{gathered}\sqrt T\,(\widehat{\mathrm{SR}}-\mathrm{SR})\to N(0,F)\\F=1-\gamma_3\,\mathrm{SR}+\frac{\gamma_4-1}{4}\,\mathrm{SR}^2\end{gathered}\tag{20.1}
$$

en distribución.

La idea: $\widehat{\mathrm{SR}}$ es una función suave de la media y la varianza muestrales, y ambas son casi normales.

**Demostración · [Teorema 20.5](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-mertens).** Sean $X_t=r_t-\mu$ y $\hat v=\frac1T\sum(r_t-\bar r)^2=\frac1T\sum X_t^2-\bar X^2$. Como $\sqrt T\,\bar X$ está acotada en probabilidad, $\sqrt T\,\bar X^2\to0$ en probabilidad y

$$
\sqrt T\begin{pmatrix}\bar r-\mu\\ \hat v-\sigma^2\end{pmatrix}=\frac{1}{\sqrt T}\sum_{t=1}^T\begin{pmatrix}X_t\\ X_t^2-\sigma^2\end{pmatrix}+o_P(1).
$$

Los vectores de la suma son independientes, centrados y con varianza finita porque $E[X^4]<\infty$. Por el teorema central del límite multivariante, el lado izquierdo tiende a $N(0,V)$ con

$$
V=\begin{pmatrix}\sigma^2&\mu_3\\\mu_3&\mu_4-\sigma^4\end{pmatrix},\qquad \mu_k=E[X^k].
$$

Sea $g(m,v)=m/\sqrt v$, diferenciable en $(\mu,\sigma^2)$. Por el teorema de Taylor, $g(\bar r,\hat v)-g(\mu,\sigma^2)=\nabla g^\top(\bar r-\mu,\hat v-\sigma^2)+o_P(T^{-1/2})$, y por Slutsky el límite es $N(0,\nabla g^\top V\nabla g)$ (el **método delta**). Aquí $\nabla g=\bigl(1/\sigma,\,-\mu/(2\sigma^3)\bigr)^\top$, así que

$$
\nabla g^\top V\nabla g=1-\frac{\mu\,\mu_3}{\sigma^4}+\frac{\mu^2(\mu_4-\sigma^4)}{4\sigma^6}=1-\mathrm{SR}\,\gamma_3+\frac{\mathrm{SR}^2}{4}(\gamma_4-1).
$$

Usar $s$ (con $T-1$) en lugar de $\sqrt{\hat v}$ no cambia el límite. $\blacksquare$

∎

**Corolario 20.6** (Lo, rendimientos normales). Si además $r_t$ es normal ($\gamma_3=0$, $\gamma_4=3$), la varianza asintótica es $1+\mathrm{SR}^2/2$.

**Demostración · [Corolario 20.6](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-lo).** Sustituye en [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens): $1-0+\tfrac{3-1}{4}\mathrm{SR}^2=1+\mathrm{SR}^2/2$. $\blacksquare$

∎

El artículo de Lo llegó a esta fórmula para rendimientos independientes; Mertens observó que el caso general necesita la asimetría y la curtosis. El error estándar que se usa en la práctica es

$$
\widehat{\mathrm{se}}=\sqrt{\frac{1-\hat\gamma_3\widehat{\mathrm{SR}}+\frac{\hat\gamma_4-1}{4}\widehat{\mathrm{SR}}^2}{T-1}},\tag{20.2}
$$

en unidades **por período**. Para anualizarlo se multiplica por $\sqrt q$.

**Ejemplo 20.7** (el Sharpe de la mesa). Por día, $\widehat{\mathrm{SR}}=1{,}5/\sqrt{252}=0{,}09449$. El factor es $1+0{,}0472+0{,}0112=1{,}0584$ y $\widehat{\mathrm{se}}=\sqrt{1{,}0584/1\,249}=0{,}02911$, o $0{,}4621$ anual. El intervalo del 95 % va de $0{,}59$ a $2{,}41$. Cinco años de datos diarios no permiten decir si el Sharpe verdadero es 0,6 o 2,4. Con rendimientos normales el error sería $0{,}450$: con datos diarios las colas pesan poco, porque $\mathrm{SR}$ por período es pequeño.

*Diagrama: **Misma media, misma varianza, distinta cola.** A la izquierda, dos rendimientos que el Sharpe no distingue. A la derecha, lo que la cola añade al error según el Sharpe por período.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-2))

La independencia también importa. Si los rendimientos están autocorrelacionados (activos poco líquidos, valoraciones suavizadas), multiplicar por $\sqrt q$ es un error.

**Proposición 20.8** (anualizar con autocorrelación). Si $r_t$ es estacionario con media $\mu$, desviación $\sigma$ y autocorrelaciones $\rho_k$, el Sharpe de la suma de $q$ períodos es

$$
\mathrm{SR}_q=\frac{q}{\sqrt{q+2\sum_{k=1}^{q-1}(q-k)\rho_k}}\,\mathrm{SR}.\tag{20.3}
$$

**Demostración · [Proposición 20.8](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-anual).** La suma $S_q=\sum_{t=1}^q r_t$ tiene media $q\mu$ y varianza $\sum_{t,u}\sigma^2\rho_{|t-u|}$, con $\rho_0=1$. Hay $q$ pares con $t=u$ y $2(q-k)$ pares a distancia $k$, así que $\operatorname{Var}S_q=\sigma^2\bigl[q+2\sum(q-k)\rho_k\bigr]$. Divide la media entre la desviación. $\blacksquare$

∎

Con $\rho_k=0$ sale $\sqrt q\,\mathrm{SR}$; con autocorrelación positiva, la anualización ingenua infla la cifra.

**Definición 20.9** (Sharpe probabilístico). El **PSR** (*probabilistic Sharpe ratio*) de referencia $\mathrm{SR}^*$ (por período) es

$$
\mathrm{PSR}(\mathrm{SR}^*)=\Phi\Bigl(\frac{(\widehat{\mathrm{SR}}-\mathrm{SR}^*)\sqrt{T-1}}{\sqrt{1-\hat\gamma_3\widehat{\mathrm{SR}}+\frac{\hat\gamma_4-1}{4}\widehat{\mathrm{SR}}^2}}\Bigr).\tag{20.4}
$$

Lo propusieron Bailey y López de Prado. Es uno menos el valor p de la prueba $H_0:\mathrm{SR}\le\mathrm{SR}^*$, leído como confianza en que el Sharpe verdadero supera $\mathrm{SR}^*$; no es una probabilidad bayesiana. Para la mesa, $\mathrm{PSR}(0)=0{,}99941$: evaluada **sola**, la estrategia parece indiscutible.

## Sesgo de selección: el máximo esperado del Sharpe de N estrategias sin habilidad y el *backtest* mínimo

Si 100 reglas no saben nada, sus Sharpe estimados se reparten alrededor de cero. La mayor de ellas no está cerca de cero. Este es el **sesgo de selección** (*selection bias*): elegir por un resultado hace que ese resultado sobreestime lo que vendrá.

> **Laboratorio interactivo: Mil estrategias al azar: genera con semilla estrategias sin habilidad y mira el Sharpe de la mejor crecer con el número de pruebas**
>
> **Apuesta antes**: con 100 estrategias sin habilidad y cinco años de días (1 250), ¿cuánto tendrá la mejor? Pulsa el botón y mueve $N$ hasta 1 000; con otra semilla cambia la historia.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-2

Bajo la nula $\mathrm{SR}=0$ el factor de [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens) vale 1, sea cual sea la cola: cada $\widehat{\mathrm{SR}}_n$ es aproximadamente $N(0,1/T)$. Así que basta estudiar el máximo de normales estándar.

**Proposición 20.10** (densidad del máximo). Si $Z_1,\dots,Z_N$ son independientes $N(0,1)$ y $M_N=\max Z_n$, entonces $M_N$ tiene densidad $N\,\phi(z)\,\Phi(z)^{N-1}$ y

$$
E[M_N]=\int_{-\infty}^{\infty}z\,N\phi(z)\,\Phi(z)^{N-1}\,dz .\tag{20.5}
$$

En particular $E[M_2]=1/\sqrt\pi$.

**Demostración · [Proposición 20.10](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-maximo).** $M_N\le z$ equivale a que las $N$ sean $\le z$, y por independencia $P(M_N\le z)=\Phi(z)^N$. Derivando sale la densidad, y la esperanza es su integral (existe porque $|M_N|\le\sum|Z_n|$). Para $N=2$, integra por partes con $\phi'(z)=-z\phi(z)$:

$$
E[M_2]=2\int z\phi(z)\Phi(z)\,dz=2\int\phi(z)^2\,dz=\frac{1}{\pi}\int e^{-z^2}dz=\frac1{\sqrt\pi}.\ \blacksquare
$$

∎

*Diagrama: **El máximo de N.** Al crecer $N$, la distribución del mejor Sharpe sin habilidad se desplaza a la derecha y se angosta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-3))

Los [estadísticos de orden](https://aaramirez.github.io/mate-inferencia/10-estadisticos-de-orden-y-distribucion-empirica.html) y los [valores extremos](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) dan una aproximación cerrada.

**Teorema 20.11** (límite del máximo normal). Sean $b_N=\Phi^{-1}(1-1/N)$ y $a_N=\Phi^{-1}(1-1/(Ne))-b_N$. Entonces $P\bigl((M_N-b_N)/a_N\le x\bigr)\to\exp(-e^{-x})$, la ley de Gumbel.

La idea: cerca de $u$ grande, la cola normal decae como una exponencial de tasa $u$.

**Demostración · [Teorema 20.11](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-gumbel).** La razón de Mills da $\bar\Phi(u)=1-\Phi(u)\sim\phi(u)/u$. Entonces, para $x$ fijo,

$$
\frac{\bar\Phi(u+x/u)}{\bar\Phi(u)}\sim\frac{\phi(u+x/u)}{\phi(u)}\cdot\frac{u}{u+x/u}=e^{-x-x^2/(2u^2)}\cdot\frac{u}{u+x/u}\to e^{-x}.
$$

Toma $u=b_N$, con $N\bar\Phi(b_N)=1$. Como $\bar\Phi(b_N+a_N)=e^{-1}\bar\Phi(b_N)$ y la razón anterior es decreciente en $x$ y tiende a $e^{-x}$, necesariamente $a_Nb_N\to1$. Luego $N\bar\Phi(b_N+a_Nx)\to e^{-x}$ y

$$
P(M_N\le b_N+a_Nx)=\Bigl(1-\frac{N\bar\Phi(b_N+a_Nx)}{N}\Bigr)^N\to\exp(-e^{-x}).\ \blacksquare
$$

∎

La media de la ley de Gumbel es la **constante de Euler-Mascheroni** $\gamma\approx0{,}5772$. Que la esperanza del máximo normalizado tienda a ella se cita (Pickands, convergencia de momentos). De ahí la aproximación de Bailey y López de Prado:

$$
E[M_N]\approx z_N=(1-\gamma)\,\Phi^{-1}\Bigl(1-\frac1N\Bigr)+\gamma\,\Phi^{-1}\Bigl(1-\frac1{Ne}\Bigr).\tag{20.6}
$$

El valor exacto de [(20.5)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-emax) para $N=100$ es 2,5076 y la aproximación da 2,5306. En Sharpe anual con $T=1\,250$ días, se multiplica por $\sqrt{252/T}$: el umbral de la mesa es $1{,}136$. La mejor de 100 reglas sin habilidad **espera** un Sharpe de 1,14.

*Diagrama: **Cuánto espera la mejor sin saber nada.** Exacto, aproximación y la cota $\sqrt{2\ln N}$; a la derecha, en Sharpe anual.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-4))

Dándole la vuelta sale el **backtest mínimo** (*minimum backtest length*, MinBTL). Con $y$ años de datos, el Sharpe anual de una regla sin habilidad tiene desviación cercana a $1/\sqrt y$; para que la mejor no alcance en promedio un Sharpe anual $S$ hacen falta, como mínimo,

$$
y_{\min}=\Bigl(\frac{z_N}{S}\Bigr)^2<\frac{2\ln N}{S^2}.\tag{20.7}
$$

Para $S=1$, 45 pruebas independientes necesitan unos 5 años (la cifra que dan Bailey y sus coautores) y 100, unos 6,4. No es suficiente para confiar: es solo lo mínimo.

Las pruebas rara vez son independientes. Con correlación común la corrección es exacta.

**Proposición 20.12** (pruebas equicorreladas). Sean $Z_n=\sqrt\rho\,W+\sqrt{1-\rho}\,\varepsilon_n$ con $W,\varepsilon_1,\dots,\varepsilon_N$ independientes $N(0,1)$ y $0\le\rho<1$. Cada $Z_n$ es $N(0,1)$, la correlación entre dos es $\rho$ y

$$
E\bigl[\max_nZ_n\bigr]=\sqrt{1-\rho}\;E[M_N].\tag{20.8}
$$

**Demostración · [Proposición 20.12](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-equi).** La varianza es $\rho+1-\rho=1$ y $\operatorname{Cov}(Z_i,Z_j)=\rho$. Como $\sqrt\rho\,W$ es común, $\max Z_n=\sqrt\rho\,W+\sqrt{1-\rho}\max\varepsilon_n$. Se toma la esperanza y $E[W]=0$. $\blacksquare$

∎

Con $\rho=0{,}5$, la mejor de 100 espera $\sqrt{0{,}5}=71\,\%$ de lo que esperaría si fueran independientes.

## El *deflated Sharpe ratio* de Bailey y López de Prado: el Sharpe probabilístico con el umbral corregido por el número efectivo de pruebas

**Definición 20.13** (deflated Sharpe ratio). El **DSR** (*deflated Sharpe ratio*, Sharpe deflactado) es $\mathrm{DSR}=\mathrm{PSR}(\mathrm{SR}_0)$ con el umbral

$$
\mathrm{SR}_0=\sqrt{V}\,z_N,\tag{20.9}
$$

donde $V$ es la varianza de los Sharpe (por período) de las $N$ pruebas y $z_N$ está en [(20.6)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-zn).

El umbral es lo que se esperaría del máximo sin habilidad. $N$ es el número **efectivo** de pruebas: variantes casi idénticas cuentan menos. Los autores proponen como aproximación $\hat N=\hat\rho+(1-\hat\rho)M$, con $M$ pruebas y $\hat\rho$ la correlación media, y advierten sus límites (la correlación mide solo la dependencia lineal, y con $M>T$ su estimación misma puede estar sobreajustada). Comparada con la [(20.8)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-equi) para $\rho=0{,}5$ y $M=100$, la regla ($\hat N=50{,}5$) deja el 90 % del máximo, no el 71 %: es prudente. Ojo: si $V$ se mide entre pruebas correlacionadas, ya viene reducida en $1-\rho$; no descuentes la correlación dos veces.

*Diagrama: **Del registro de pruebas al DSR.** Dos ramas: los momentos de la ganadora y el umbral que impone la búsqueda.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-5))

> **Laboratorio interactivo: *Deflated Sharpe*: ingresa el Sharpe observado, la longitud del *backtest* y el número de pruebas y mira la probabilidad de que la habilidad sea real**
>
> Arranca en el caso: 1,5 anual, 1 250 días, $\gamma_3=-0{,}5$, $\gamma_4=6$ y 100 pruebas. **Apuesta antes**: ¿cuántos días harían falta para pasar el 95 % con esas 100 pruebas? Pulsa «Calcular», mueve $T$ para comprobarlo y, con 1 250 días, baja $N$ hasta encontrar dónde pasa. Aquí $V=1/T$, la varianza bajo la nula, porque no se guardaron los Sharpe de las pruebas.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-3

**Ejemplo 20.14** (la estrategia de la mesa, deflactada). $\mathrm{SR}_0=2{,}5306/\sqrt{1\,250}=0{,}07158$ por día ($1{,}136$ anual). Con [(20.2)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-se), $\mathrm{DSR}=\Phi\bigl((0{,}09449-0{,}07158)/0{,}02911\bigr)=\Phi(0{,}787)=0{,}784$. Con 10 pruebas sería $0{,}957$; con 1 000, $0{,}533$. Ya con 12 pruebas cae bajo 0,95. Fausto no aprueba la estrategia: no dice que no sirva, dice que estos datos no lo demuestran.

¿Cuántos datos habrían bastado? Contra una referencia $\mathrm{SR}^*$ fija, $\mathrm{PSR}(\mathrm{SR}^*)\ge0{,}95$ exige $T\ge1+F\,\bigl(z_{0{,}95}/(\widehat{\mathrm{SR}}-\mathrm{SR}^*)\bigr)^2$, con $F$ el factor de [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens): es la **longitud mínima del historial** (*minimum track record length*). Contra cero bastan 322 días. Con 100 pruebas la referencia no es fija: el umbral $\mathrm{SR}_0=z_N/\sqrt T$ también baja al crecer $T$, porque con más datos la mejor regla sin habilidad llega menos lejos. Al resolver $\mathrm{DSR}\ge0{,}95$ con los dos efectos a la vez salen 1 998 días (unos 8 años), si el Sharpe y los momentos no cambiaran.

## La probabilidad de sobreajuste del *backtest* (PBO) con validación cruzada combinatoria simétrica

El DSR pregunta si la ganadora supera lo que daría el azar. La **PBO** (*probability of backtest overfitting*, probabilidad de sobreajuste) pregunta otra cosa: ¿la que gana con unos datos sigue siendo buena con otros?

**Definición 20.15** (validación combinatoria simétrica y PBO). La **CSCV** (*combinatorially symmetric cross-validation*, validación cruzada combinatoria simétrica) parte el registro $T\times N$ en $S$ bloques consecutivos ($S$ par). Para cada uno de los $\binom{S}{S/2}$ conjuntos $J$ de la mitad de los bloques (**dentro de la muestra**, *in-sample*), con el complemento como **fuera** (*out-of-sample*): (1) se elige $n^*$ de mayor Sharpe dentro; (2) se calcula su puesto $r$ entre los $N$ fuera (1 el peor) y $\omega=r/(N+1)$; (3) se toma el logit $\lambda=\ln\frac{\omega}{1-\omega}$. La **PBO** estimada es la fracción de particiones con $\lambda\le0$, o sea, con la elegida en la mediana o bajo ella.

*Diagrama: **CSCV con cuatro bloques.** Cada partición deja la mitad dentro y la mitad fuera; el orden dentro de cada bloque se conserva.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-6))

> **Laboratorio interactivo: PBO: divide el *backtest* en bloques y mira con qué frecuencia la mejor estrategia dentro de la muestra queda bajo la mediana fuera de ella**
>
> **Apuesta antes**: si ninguna estrategia tiene habilidad, ¿cuánto da el PBO promediado sobre muchas historias? Calcula una historia, cambia la semilla, promedia muchas y luego dale habilidad a una.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-4

**Teorema 20.16** (PBO sin habilidad). Si las filas del registro son independientes e idénticamente distribuidas, las $N$ columnas son intercambiables y no hay empates, entonces para cada partición el puesto $r$ de $n^*$ es uniforme en $\{1,\dots,N\}$ y

$$
\begin{gathered}E[\mathrm{PBO}]=P\Bigl(r\le\tfrac{N+1}{2}\Bigr)\\=\tfrac12\quad(N \text{ par}).\end{gathered}\tag{20.10}
$$

**Demostración · [Teorema 20.16](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-pbo).** Fija $J$. Las filas de fuera son independientes de las de dentro, de modo que, condicionando en los datos de dentro (que fijan $n^*$), las columnas de fuera siguen siendo intercambiables: cada una ocupa cada puesto con probabilidad $1/N$. En particular lo hace $n^*$. Como $\omega\le\tfrac12$ equivale a $r\le(N+1)/2$, esa probabilidad es $\lfloor(N+1)/2\rfloor/N$. La PBO es el promedio de estos indicadores sobre las particiones, y la linealidad de la esperanza da el resultado, aunque las particiones estén correlacionadas. $\blacksquare$

∎

Un PBO cercano a 0,5 dice que la elección no informa nada. Pero en la simulación del curso, con 20 reglas sin habilidad y $S=8$, el 90 % central de las historias va de 0,19 a 0,83: **un solo PBO es un estimador ruidoso**. Además, dentro de una misma historia, lo que una regla gana de más en los bloques de dentro tiende a ser lo que le falta fuera (la suma es fija), así que la nube «dentro contra fuera» suele bajar.

## Fugas de información en series financieras: etiquetas que se solapan en el tiempo y por qué la validación cruzada clásica las ignora

Para validar un clasificador se usa la **validación cruzada** (*cross-validation*): se parte la muestra en $K$ pliegues (**K-fold**), se entrena con $K-1$ y se prueba con el que falta. Supone que las observaciones son independientes. En finanzas la etiqueta suele ser «¿sube en los próximos $h$ días?», y entonces dos días vecinos comparten casi todo su futuro. La **fuga de información** (*information leakage*) es que algo de la prueba se cuele en el entrenamiento.

*Diagrama: **Etiquetas solapadas.** Cada observación mira $h=5$ rendimientos hacia delante; las vecinas comparten cuatro.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-7))

> **Imagínalo así.** Un examen en el que las preguntas de práctica son las mismas con otro orden de palabras. El alumno aprueba sin saber la materia: la nota mide la memoria, no el aprendizaje.

> **Laboratorio interactivo: Fuga visible: compara el error de un modelo sin habilidad con validación cruzada clásica y con purga y mira desaparecer el falso acierto**
>
> Los rendimientos son puro azar. El modelo mira los 60 días anteriores y vota con sus 5 vecinos más parecidos. **Apuesta antes**: con $h=10$, ¿cuánto acierta con K pliegues barajados? Valida, mueve $h$ y cambia la semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-5

¿Por qué? Si el modelo encuentra en el entrenamiento el día vecino de cada día de prueba, copia su respuesta.

**Proposición 20.17** (acuerdo de etiquetas vecinas). Sean $r_t$ independientes $N(0,\sigma^2)$, $S_t=r_{t+1}+\dots+r_{t+h}$ y $1\le k<h$. Entonces $\operatorname{Corr}(S_t,S_{t+k})=\rho=(h-k)/h$ y

$$
\begin{gathered}P\bigl(\operatorname{signo}S_t=\operatorname{signo}S_{t+k}\bigr)\\=\frac12+\frac{\arcsin\rho}{\pi}.\end{gathered}\tag{20.11}
$$

**Demostración · [Proposición 20.17](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-arcsin).** Las sumas comparten $h-k$ sumandos, así que $\operatorname{Cov}=(h-k)\sigma^2$ y cada varianza es $h\sigma^2$: sale $\rho$. El par estandarizado tiene la ley de $(X,\rho X+\sqrt{1-\rho^2}\,Y)$ con $X,Y$ independientes $N(0,1)$. El vector $(X,Y)$ tiene ángulo uniforme en $[0,2\pi)$. La condición «ambos positivos» es $\cos\theta>0$ y $\cos(\theta-\arccos\rho)>0$: un arco de longitud $\pi-\arccos\rho$. Por simetría, «ambos negativos» mide lo mismo, y la probabilidad de signos iguales es $(\pi-\arccos\rho)/\pi=\tfrac12+\arcsin\rho/\pi$. $\blacksquare$

∎

Con $h=10$ y $k=1$, $\rho=0{,}9$ y los signos coinciden el 85,6 % de las veces, sin que exista señal alguna. Con $k=5$, el 66,7 %. Los pliegues **barajados** ponen a los vecinos a ambos lados. Los bloques consecutivos sin barajar fugan solo en los bordes (por eso en la simulación quedan cerca de la purga), y ese borde pesa más cuanto más larga es la etiqueta y más cortos los bloques. Con una sola historia las cifras se mueven varios puntos: mira varias semillas.

## Validación cruzada con purga y embargo, y la validación cruzada combinatoria purgada

La cura de López de Prado es quitar del entrenamiento lo que toca la prueba. La observación $i$ tiene atributos hasta la fecha $i$ y etiqueta formada con $r_{i+1},\dots,r_{i+h}$. **Purgar** (*purging*) es eliminar las observaciones de entrenamiento cuya etiqueta usa algún rendimiento de una etiqueta de prueba. El **embargo** elimina además unas pocas después del bloque de prueba, porque los atributos de esos días miran hacia atrás y ven lo que ocurrió durante la prueba.

> **Laboratorio interactivo: Purga y embargo: mueve la duración de las etiquetas y el embargo y mira qué observaciones de entrenamiento se eliminan alrededor de cada bloque de prueba**
>
> **Apuesta antes**: con $h=10$, $e=5$ y $K=5$ sobre 100 observaciones, ¿qué parte del entrenamiento pierde un pliegue del medio? Aplica y mueve los tres.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-6

**Proposición 20.18** (purga de un bloque contiguo). Sea el bloque de prueba $\{a,\dots,b\}$. Una observación de entrenamiento $i$ comparte algún rendimiento con alguna etiqueta de prueba si, y solo si, $a-h+1\le i\le b+h-1$. Al quitar además las $e$ siguientes a $b+h-1$, se eliminan como mucho $2(h-1)+e$ observaciones fuera del bloque.

**Demostración · [Proposición 20.18](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-purga).** Las etiquetas de prueba usan los rendimientos $a+1,\dots,b+h$. La de $i$ usa $i+1,\dots,i+h$. Dos intervalos de enteros se cortan si cada inicio es menor o igual que el otro final: $i+1\le b+h$ y $a+1\le i+h$, o sea, $i\le b+h-1$ e $i\ge a-h+1$. Fuera del bloque quedan las $h-1$ de antes, las $h-1$ de después y las $e$ del embargo; en los extremos de la muestra pueden ser menos. $\blacksquare$

∎

*Diagrama: **Purga y embargo en la línea de tiempo.** El entrenamiento pierde una franja a cada lado y otra más después.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-8))

**Ejemplo 20.19** (lo que cuesta). Con $n=100$, $h=10$, $e=5$ y $K=5$, un bloque interior tiene 80 observaciones candidatas y pierde $9+9+5=23$, el 28,75 %. Es el precio de una estimación sin fuga; con etiquetas largas y muestra corta, puede dejar muy poco.

La validación con purga sigue dando **un** resultado por observación. La **validación cruzada combinatoria purgada** (**CPCV**, *combinatorial purged cross-validation*) toma $k$ de los $N$ grupos como prueba en cada partición y reensambla varios **caminos** (*paths*) completos de backtest.

**Proposición 20.20** (particiones y caminos). Hay $\binom Nk$ particiones, cada grupo está en prueba en $\binom{N-1}{k-1}=\frac kN\binom Nk$ de ellas, y con esas apariciones se forman $\frac kN\binom Nk$ caminos, cada uno con una predicción por grupo.

**Demostración · [Proposición 20.20](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-cpcv).** Elegir las pruebas es elegir $k$ grupos de $N$. Si el grupo $g$ está, faltan $k-1$ de los otros $N-1$; la identidad $\binom{N-1}{k-1}=\frac kN\binom Nk$ sale de escribir los factoriales. Numera las apariciones de cada grupo de 1 a ese número $\varphi$. El camino $j$ toma, de cada grupo, su $j$-ésima aparición: todos los grupos tienen exactamente $\varphi$, así que hay $\varphi$ caminos y cada aparición se usa una vez. $\blacksquare$

∎

Con $N=6$ y $k=2$ hay 15 particiones y 5 caminos, es decir, una distribución de Sharpe fuera de la muestra en lugar de un solo número.

*Diagrama: **CPCV con seis grupos.** El número de cada celda indica a qué camino va esa predicción.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-9))

### Práctica (en la terminal): Simula cien estrategias sin habilidad sobre el índice S&P 500, calcula el DSR de la mejor y valida un clasificador con y sin purga

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El guion usa precios públicos de Yahoo; si fallan, usa `rf.mercado()`, simulado, y lo dice.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
pip install scikit-learn

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
pip install scikit-learn
```

1. Guarda este programa como `sobreajuste.py`.

```
"""Cien estrategias sin habilidad y un clasificador con fuga. Uso: python sobreajuste.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import kurtosis, norm, skew
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import KFold
from sklearn.neighbors import KNeighborsClassifier

import rf

try:
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=20y&interval=1d"
    pedido = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    d = json.load(urllib.request.urlopen(pedido, timeout=30))
    p = np.array([v for v in d["chart"]["result"][0]["indicators"]["quote"][0]["close"] if v], float)
    r, fuente = np.diff(np.log(p)), "S&P 500, Yahoo"
except Exception as e:
    r, fuente = rf.mercado().acciones.to_numpy(), f"rf.mercado(), simulado (falló la descarga: {e})"
T = len(r)
print(f"{fuente}: {T} rendimientos diarios")

# 1. cien estrategias que deciden comprar o vender a cara o cruz cada 10 días
rng = np.random.default_rng(2026)
pos = np.repeat(rng.choice([-1.0, 1.0], size=(T // 10 + 1, 100)), 10, axis=0)[:T]
g = pos * r[:, None]
sr = g.mean(0) / g.std(0, ddof=1)              # Sharpe diario de cada una
i = sr.argmax()
x, s = g[:, i], sr[i]
g3, g4 = skew(x), kurtosis(x, fisher=False)
se = np.sqrt((1 - g3 * s + (g4 - 1) / 4 * s**2) / (T - 1))
n, ge = 100, 0.5772156649
s0 = sr.std(ddof=1) * ((1 - ge) * norm.ppf(1 - 1 / n) + ge * norm.ppf(1 - 1 / (n * np.e)))
a = np.sqrt(252)
print(f"mejor: Sharpe anual {s * a:.3f}, asimetría {g3:.2f}, curtosis {g4:.1f}")
print(f"PSR(0) = {norm.cdf(s / se):.4f}")
print(f"umbral sin habilidad (anual) = {s0 * a:.3f}")
print(f"DSR = {norm.cdf((s - s0) / se):.4f}")

# 2. ¿sube o baja en los próximos 10 días? Atributos: solo el pasado
L, h, emb, K = 60, 10, 10, 5
ind = np.arange(L, T - h)
X = np.array([[r[t - L:t].sum(), r[t - L:t].std()] for t in ind])
y = np.array([r[t:t + h].sum() > 0 for t in ind])
X = (X - X.mean(0)) / X.std(0)
m = len(y)

def exactitud(pliegues):
    """Exactitud balanceada: media de los aciertos en las subidas y en las bajadas (sin habilidad, 0,5)."""
    pred = np.zeros(m, bool)
    for ent, pru in pliegues:
        pred[pru] = KNeighborsClassifier(1).fit(X[ent], y[ent]).predict(X[pru])
    return balanced_accuracy_score(y, pred)

def purgados(h, emb):
    for pru in np.array_split(np.arange(m), K):
        ini, fin = pru[0], pru[-1]
        t = np.arange(m)
        yield t[(t <= ini - h) | (t >= fin + h + emb)], pru

barajada = exactitud(KFold(K, shuffle=True, random_state=2026).split(X))
bloques = exactitud(KFold(K).split(X))
purga = exactitud(purgados(h, emb))
print(f"KFold barajado:            {barajada:.3f}")
print(f"KFold por bloques:         {bloques:.3f}")
print(f"con purga y embargo:       {purga:.3f}")
print("sin habilidad:             0.500")

fig, (e1, e2) = plt.subplots(1, 2, figsize=(11, 4))
e1.hist(sr * a, bins=20)
e1.axvline(s * a, color="red", label="la mejor")
e1.axvline(s0 * a, color="black", linestyle="--", label="umbral")
e1.set_title("Sharpe anual de 100 estrategias sin habilidad")
e1.legend()
e2.bar(["barajado", "bloques", "con purga"], [barajada, bloques, purga])
e2.axhline(0.5, color="black", linestyle="--")
e2.set_ylim(0.4, barajada + 0.05)
e2.set_title("Exactitud balanceada de la validación")
plt.tight_layout()
plt.savefig("sobreajuste.png", dpi=110)
plt.show()
```

2. Ejecútalo.

```
python sobreajuste.py
```

Con los datos descargados al escribir el capítulo (5 030 rendimientos diarios) la salida fue:

```
S&P 500, Yahoo: 5030 rendimientos diarios
mejor: Sharpe anual 0.475, asimetría 0.37, curtosis 15.3
PSR(0) = 0.9835
umbral sin habilidad (anual) = 0.510
DSR = 0.4385
KFold barajado:            0.592
KFold por bloques:         0.498
con purga y embargo:       0.497
sin habilidad:             0.500
```

**Qué observar:** la mejor de las 100 reglas al azar tiene $\mathrm{PSR}(0)=0{,}98$, que se diría significativo, pero su DSR es 0,44: está por debajo de lo que el azar ya daba (un umbral anual de 0,51). El clasificador aparenta 0,59 de exactitud balanceada con pliegues barajados; con purga y embargo cae a 0,50, que es no saber nada. Las cifras cambian con la fecha de los datos.

## Pruebas múltiples: Bonferroni, Holm y la tasa de falsos descubrimientos, y el umbral t de Harvey, Liu y Zhu

Con $m$ hipótesis y pruebas al 5 %, aunque todas las nulas sean ciertas, la probabilidad de al menos un falso positivo (la **FWER**, *family-wise error rate*) es, si son independientes, $1-0{,}95^m$: 99,4 % con $m=100$. Hay que subir la vara.

**Teorema 20.21** (Bonferroni). Rechazar $H_i$ cuando $p_i\le\alpha/m$ controla $\mathrm{FWER}\le\alpha$, con cualquier dependencia.

**Demostración · [Teorema 20.21](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-bonferroni).** Sea $I_0$ el conjunto de las nulas ciertas, con $|I_0|=m_0$, y $P(p_i\le u)\le u$ para ellas. Por la desigualdad de la unión, $P(\exists i\in I_0:p_i\le\alpha/m)\le m_0\alpha/m\le\alpha$. $\blacksquare$

∎

**Teorema 20.22** (Holm). Ordena $p_{(1)}\le\dots\le p_{(m)}$ y rechaza en orden mientras $p_{(k)}\le\alpha/(m-k+1)$; al primer fallo, para. Controla $\mathrm{FWER}\le\alpha$ con cualquier dependencia.

**Demostración · [Teorema 20.22](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-holm).** Sea $k_0$ el puesto de la primera nula cierta que se ordena. Antes de ella hay solo falsas, así que $k_0\le m-m_0+1$. Si se rechaza alguna nula cierta, se rechaza la de puesto $k_0$, y entonces $p_{(k_0)}\le\alpha/(m-k_0+1)\le\alpha/m_0$. Por tanto el suceso implica que alguna nula cierta tiene $p_i\le\alpha/m_0$, de probabilidad $\le\alpha$ por la unión. $\blacksquare$

∎

Holm rechaza todo lo que rechaza Bonferroni y a veces más. Cuando se prueban muchas señales, controlar que no haya **ni un** error es demasiado exigente; la **tasa de falsos descubrimientos** (**FDR**, *false discovery rate*) controla la proporción esperada de errores entre los rechazos.

**Teorema 20.23** (Benjamini y Hochberg). El procedimiento de Benjamini y Hochberg (BH) es este. Sea $k^*=\max\{k:p_{(k)}\le\alpha k/m\}$ y recházense las $k^*$ menores. Si los $p_i$ de las nulas ciertas son uniformes e independientes entre sí y de los demás, $\mathrm{FDR}=E\bigl[V/\max(R,1)\bigr]\le\alpha m_0/m\le\alpha$, con $V$ los rechazos falsos y $R$ los totales.

La idea: al poner $p_i=0$ la decisión sobre $i$ no cambia el número de rechazos cuando $i$ ya se rechazaba.

**Demostración · [Teorema 20.23](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-bh).** Sea $i\in I_0$ y $R_i$ el número de rechazos que daría el procedimiento poniendo $p_i=0$; no depende de $p_i$. Si $H_i$ se rechaza, bajar $p_i$ a 0 no cambia el conjunto de rechazos, así que $R=R_i$. Además, $\{H_i$ rechazada, $R=k\}=\{p_i\le\alpha k/m,\ R_i=k\}$. Por la independencia,

$$
E\Bigl[\frac{\mathbf 1\{H_i \text{ rechazada}\}}{\max(R,1)}\Bigr]=\sum_{k=1}^m\frac1kP\Bigl(p_i\le\frac{\alpha k}m\Bigr)P(R_i=k)\le\frac\alpha m\sum_kP(R_i=k)\le\frac\alpha m.
$$

Sumando sobre las $m_0$ nulas ciertas sale $\mathrm{FDR}\le\alpha m_0/m$. $\blacksquare$

∎

**Ejemplo 20.24** (diez variantes de una señal). Diez variantes (valores $t$ ilustrativos de 3,25 a −0,40) dan valores p unilaterales $0{,}0006$, $0{,}0016$, $0{,}0035$, $0{,}0082$, $0{,}0179$, $0{,}0359$, $0{,}115$, … Sin corregir pasan 6; con Bonferroni ($0{,}005$), 3; con Holm, 3; con BH, 5.

*Diagrama: **Tres varas para los mismos diez valores p.** La recta de BH sube con el puesto; Bonferroni es plana.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-10))

Harvey, Liu y Zhu revisaron cientos de factores publicados que dicen explicar rendimientos y concluyeron que un factor nuevo debe superar una vara mucho más alta: un estadístico $t$ **mayor que 3,0**, no que 2. En la mesa, $t=\widehat{\mathrm{SR}}/\widehat{\mathrm{se}}=3{,}25$: pasa el 3, pero con 100 pruebas Bonferroni exige $t>3{,}29$ (valor p bajo $0{,}0005$; el suyo es $0{,}00059$). Con 10 pruebas habría pasado (exige $2{,}58$). El mismo resultado cambia de significado según cuántas veces se intentó.

> **En la práctica.** Antes de aprobar una estrategia se piden cuatro cosas: el registro de todas las pruebas (idealmente automático, con cada ejecución guardada), el DSR con ese $N$, la validación con purga y embargo, y un período nunca tocado. En tecnología, `scikit-learn` trae `KFold` y `TimeSeriesSplit` (con un parámetro `gap`), pero no una validación purgada con etiquetas solapadas: se programa como en la práctica. `statsmodels` (`multipletests`) y `scipy` (`false_discovery_control`) hacen las correcciones múltiples. Las plataformas de investigación de estrategias guardan cada experimento; lo que no se registra no se puede descontar.

## Ejercicios

**Ejercicio 20.1** ★☆☆. Para la estrategia de la mesa, calcula el estadístico $t$ con [(20.2)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-se) y el valor p unilateral.

**Pista.** $t=\widehat{\mathrm{SR}}/\widehat{\mathrm{se}}$ en unidades diarias.

**Solución.** $t=0{,}09449/0{,}02911=3{,}25$ y $p=1-\Phi(3{,}25)=0{,}00059$.

**Ejercicio 20.2** ★☆☆. La misma estrategia se mide con 60 meses en lugar de 1 250 días (mismo Sharpe anual, $\gamma_3$ y $\gamma_4$). Calcula el error estándar anual.

**Pista.** El Sharpe por mes es $1{,}5/\sqrt{12}$.

**Solución.** $\mathrm{SR}=0{,}433$, factor $1+0{,}217+0{,}234=1{,}451$, $\widehat{\mathrm{se}}=\sqrt{1{,}451/59}=0{,}1568$ al mes, $0{,}543$ al año.

**Ejercicio 20.3** ★★☆. Demuestra que el factor de [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens) nunca es negativo y deduce que $\gamma_4\ge\gamma_3^2+1$.

**Pista.** Calcula la varianza de $Z-\tfrac s2Z^2$ con $Z$ estandarizada.

**Solución.** $\operatorname{Var}(Z-\tfrac s2Z^2)=1-s\,E[Z^3]+\tfrac{s^2}4(E[Z^4]-1)=1-s\gamma_3+\tfrac{s^2}4(\gamma_4-1)\ge0$ para todo $s$. Como polinomio en $s$, su discriminante es $\gamma_3^2-(\gamma_4-1)\le0$.

**Ejercicio 20.4** ★★☆. Demuestra que $E[M_N]\le\sqrt{2\ln N}$.

**Pista.** Usa la desigualdad de Jensen sobre $e^{tM_N}$.

**Solución.** Para $t>0$, $e^{tE[M_N]}\le E[e^{tM_N}]\le\sum_nE[e^{tZ_n}]=Ne^{t^2/2}$. Luego $E[M_N]\le\ln N/t+t/2$. El mínimo está en $t=\sqrt{2\ln N}$ y vale $\sqrt{2\ln N}$.

**Ejercicio 20.5** ★★☆. Recalcula el umbral y el DSR de la mesa si las 100 pruebas fueran equicorreladas con $\rho=0{,}5$ y $V=1/T$.

**Pista.** El umbral se multiplica por $\sqrt{1-\rho}$.

**Solución.** $\mathrm{SR}_0=0{,}07158\sqrt{0{,}5}=0{,}05061$ ($0{,}803$ anual) y $\mathrm{DSR}=\Phi((0{,}09449-0{,}05061)/0{,}02911)=0{,}934$. Sigue bajo 0,95.

**Ejercicio 20.6** ★☆☆. Con $h=20$ y embargo de 10, ¿cuántas observaciones pierde como mucho un bloque interior?

**Pista.** [Proposición 20.18](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-purga).

**Solución.** $2\cdot19+10=48$.

**Ejercicio 20.7** ★★☆. ¿Cuánto vale $E[\mathrm{PBO}]$ sin habilidad si $N$ es impar? ¿Por qué importa poco cuando $N$ es grande?

**Pista.** La mediana es un puesto entero.

**Solución.** $P(r\le(N+1)/2)=(N+1)/(2N)$, porque se cuenta la mediana. Tiende a $1/2$.

**Ejercicio 20.8** ★★★. Si las $m$ pruebas son independientes y todas las nulas ciertas, halla el nivel individual que da exactamente $\mathrm{FWER}=\alpha$ (Šidák) y compáralo con Bonferroni para $m=100$.

**Pista.** $\mathrm{FWER}=1-(1-u)^m$.

**Solución.** $u=1-(1-\alpha)^{1/m}=0{,}000513$ frente a $0{,}0005$ de Bonferroni. Por Bernoulli, $(1-\alpha/m)^m\ge1-\alpha$, así que Šidák nunca es más estricto; la ganancia es mínima.

## Con la IA

### Prompt para la IA: Audita mi búsqueda

```
Te voy a describir cómo busqué una estrategia: cuántas variantes probé, sobre qué datos, cómo elegí y cómo validé. Haz de revisor escéptico: estima el número efectivo de pruebas, dime dónde puede haber fugas de información y qué necesitas para calcular el deflated Sharpe. No des por buena ninguna cifra que no te haya dado.
```

### Prompt para la IA: Fugas, con otro ejemplo

```
Explícame la fuga por etiquetas solapadas con un ejemplo que no sea financiero (sensores o salud) y ayúdame a escribir en Python una validación con purga y embargo, probándola con datos puramente aleatorios.
```

## La idea clave

Buscar es probar muchas veces, y el mejor de muchos resultados es alto por construcción. El error del Sharpe depende de la cola; el máximo sin habilidad crece como $\sqrt{2\ln N}$; el DSR compara contra ese máximo; la PBO pregunta si la ganadora aguanta fuera; la purga y el embargo evitan que la prueba se cuele en el entrenamiento; Bonferroni, Holm y BH ajustan la vara. En Banco Ejemplo, un Sharpe de 1,5 que sería indiscutible solo deja de serlo cuando se sabe que hubo cien intentos.

*Un backtest es una prueba de hipótesis repetida muchas veces: sin corregir por el número de intentos y sin purgar las fugas, el mejor resultado es casi siempre suerte.*

## Pruébate

### Pruébate

- **¿Qué distingue este backtest del backtesting de un VaR?**
  Respuesta: Aquí la misma historia sirve para elegir y para evaluar; allí el modelo se fija antes.
- **¿Qué vale la varianza asintótica del Sharpe con rendimientos normales?**
  Respuesta: $1+\mathrm{SR}^2/2$.
- **¿Qué signo de asimetría ensancha el intervalo con Sharpe positivo?**
  Respuesta: La negativa.
- **¿Qué necesita el DSR además de los datos de la ganadora?**
  Respuesta: El número efectivo de pruebas y la varianza de sus Sharpe.
- **¿Qué PBO esperas si la elección no informa nada?**
  Respuesta: 0,5.
- **¿Qué quita la purga?**
  Respuesta: Las observaciones de entrenamiento cuya etiqueta comparte rendimientos con las de prueba.
- **¿Qué controla BH que no controla Bonferroni?**
  Respuesta: La proporción esperada de falsos descubrimientos.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el **sesgo de supervivencia** (*survivorship bias*) en una base de precios?
   Pista: busca «survivorship bias delisted stocks».
2. ¿Qué es el preregistro de una investigación y cómo se aplicaría a una mesa?
   Pista: busca «preregistration research».
3. ¿Cuál es la diferencia entre «White's reality check» y la prueba de habilidad predictiva superior (SPA, *superior predictive ability*) de Hansen?
   Pista: busca «superior predictive ability test».
4. ¿Qué costos de transacción y de impacto de mercado suele omitir un backtest?
   Pista: busca «market impact implementation shortfall».
5. ¿Qué es un **walk-forward** y qué pierde frente a CPCV?
   Pista: busca «walk-forward validation trading».

## Para saber más

### Para saber más

- [Lo: The Statistics of Sharpe Ratios](https://ideas.repec.org/a/taf/ufajxx/v58y2002i4p36-52.html) · el error estándar del Sharpe y la anualización
- [Bailey y López de Prado: The Sharpe Ratio Efficient Frontier](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf) · el Sharpe probabilístico y la longitud mínima
- [Bailey y López de Prado: The Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf) · el umbral por número de pruebas
- [Bailey, Borwein, López de Prado y Zhu: Pseudo-mathematics and financial charlatanism](https://www.davidhbailey.com/dhbpapers/backtest-pseudo.pdf) · el backtest mínimo
- [Bailey y coautores: The Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) · CSCV y la PBO
- [Harvey, Liu y Zhu: … and the Cross-Section of Expected Returns](https://ideas.repec.org/a/oup/rfinst/v29y2016i1p5-68..html) · el umbral de 3,0
- [scikit-learn: validación cruzada](https://scikit-learn.org/stable/modules/cross_validation.html) · KFold y divisiones para series de tiempo
- [SciPy: control de falsos descubrimientos](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.false_discovery_control.html) · Benjamini y Hochberg en Python
