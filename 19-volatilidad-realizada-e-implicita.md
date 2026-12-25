---
titulo: "Volatilidad realizada, volatilidad implícita, superficie y VIX"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 19 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Volatilidad realizada, volatilidad implícita, superficie y VIX

*Hay dos formas de saber cuánto se mueve un mercado: medir lo que hizo, con los precios de cada minuto, o leer lo que cobra quien vende opciones. Este capítulo construye las dos, muestra por qué el ruido y los saltos engañan a la primera y por qué la segunda se resume en una superficie y en un índice como el VIX, y compara ambas.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html.

El material de Matemática está en proceso de curado: puede tener errores.

La mesa de tesorería ha vendido opciones de compra sobre su fondo de acciones. Cobró por ellas un precio que supone una volatilidad del 20 %. Fausto Arismendi quiere saber dos cosas: **cuánto se está moviendo de verdad** el mercado y **qué volatilidad cotiza** hoy quien compra y vende opciones. Las dos se pueden medir, y casi nunca coinciden.

**Observación 19.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa vendió 0,6 M de opciones de compra sobre un fondo de acciones, con ejercicio 105, tres meses y volatilidad del 20 %. Los datos de este capítulo (1 500 días de varianza realizada y una cadena de opciones sobre un índice en 100) son **simulados**.

> **Imagínalo así.** Un meteorólogo puede contar cuántos milímetros llovieron ayer, con un pluviómetro que anota cada minuto. Una aseguradora, en cambio, le pone precio a la lluvia de mañana. La primera cifra es la volatilidad **realizada** (*realized*); la segunda, la **implícita** (*implied*).

## La varianza realizada como suma de rendimientos intradía al cuadrado y su convergencia a la variación cuadrática (demostración en el caso browniano)

El [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) estima la volatilidad con un rendimiento por día. Con precios **intradía** (*intraday*, dentro del mismo día) se puede medir la de **un solo día**. Sea $X_t$ el logaritmo del precio, con

$$
dX_t=\mu\,dt+\sigma(t)\,dW_t,\qquad t\in[0,T],\tag{19.1}
$$

donde $W$ es un [movimiento browniano](https://aaramirez.github.io/mate-procesos-estocasticos/11-movimiento-browniano.html) y $\sigma(t)$, por ahora, una función acotada fija. Se divide el día $[0,T]$ en $n$ intervalos de largo $\Delta=T/n$ y $r_i=X_{i\Delta}-X_{(i-1)\Delta}$ son los rendimientos.

**Definición 19.2** (varianza realizada y varianza integrada). La **varianza realizada** (RV, *realized variance*) es $RV_n=\sum_{i=1}^n r_i^2$. La **varianza integrada** (IV, *integrated variance*) es $IV=\int_0^T\sigma^2(t)\,dt$.

La RV es un número que se calcula; la IV es lo que se quiere saber. Para una difusión, la IV coincide con la **variación cuadrática** (*quadratic variation*) de $X$: el límite de $\sum r_i^2$ cuando la partición se afina.

**Teorema 19.3** (la RV converge a la varianza integrada). Con [(19.1)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-difusion) y $|\sigma(t)|\le M$, $RV_n\to IV$ en $L^2$ cuando $n\to\infty$. Si además $\sigma$ es constante y $\mu=0$, $\operatorname{Var}(RV_n)=2\sigma^4T^2/n$.

La idea: cada $r_i^2$ es ruidoso, pero son muchos, independientes y pequeños.

**Demostración · [Teorema 19.3](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-converge).** Los $r_i$ son independientes y $r_i=\mu\Delta+\sqrt{v_i}\,Z_i$, con $v_i=\int_{(i-1)\Delta}^{i\Delta}\sigma^2$ y $Z_i$ normales estándar. Entonces $\mathbb E[r_i^2]=v_i+\mu^2\Delta^2$ y, al sumar, $\mathbb E[RV_n]=IV+\mu^2T\Delta$. Con $a=\mu\Delta$, $\operatorname{Var}(r_i^2)=\operatorname{Var}(2a\sqrt{v_i}Z_i+v_iZ_i^2)=2v_i^2+4a^2v_i$, porque $\operatorname{Cov}(Z,Z^2)=0$ y $\operatorname{Var}(Z^2)=2$. Como $v_i\le M^2\Delta$,

$$
\operatorname{Var}(RV_n)=\sum_i(2v_i^2+4\mu^2\Delta^2v_i)\le 2M^2\Delta\,IV+4\mu^2\Delta^2IV\to0 .
$$

El sesgo $\mu^2T\Delta$ también tiende a 0, así que $\mathbb E[(RV_n-IV)^2]\to0$. Si $\sigma$ es constante y $\mu=0$, $v_i=\sigma^2T/n$ y $\sum_i 2v_i^2=2\sigma^4T^2/n$. $\blacksquare$

∎

El error relativo es $\sqrt{2/n}$: con 13 rendimientos (cada media hora en una sesión de 6,5 horas) la desviación es el 39 % de la varianza; con 78 (cada cinco minutos), el 16 %; con 390 (cada minuto), el 7 %. En los datos del curso, el primer día tiene $RV=3{,}92\times10^{-5}$, es decir, una volatilidad diaria de 0,63 %; la media de los 1 500 días equivale a un 15,5 % anual.

*Diagrama: **Más puntos, menos error.** A la izquierda, un día muestreado cada media hora; a la derecha, el cociente RV/IV de 200 días se estrecha alrededor de 1 como $\sqrt{2/n}$.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-1))

Si el movimiento fuera exactamente una difusión, lo sensato sería muestrear cada segundo, o cada milésima. Los precios reales no lo son.

## Ruido de microestructura: por qué muestrear cada segundo sesga la varianza realizada, el gráfico de firma y los estimadores de submuestreo y de *kernel*

El precio que se observa no es el precio «verdadero». Se compra al precio de oferta y se vende al de demanda, así que las transacciones **rebotan** entre los dos; los precios se redondean; las órdenes grandes tardan en ejecutarse. Todo eso es el **ruido de microestructura** (*microstructure noise*). Un modelo sencillo: se observa

$$
y_i=x_i+\varepsilon_i,\tag{19.2}
$$

con $x_i$ el logaritmo verdadero en el instante $i\Delta$ y $\varepsilon_i$ errores independientes entre sí y de $x$, de media 0 y varianza $\omega^2$.

> **Laboratorio interactivo: Firma de la volatilidad: apuesta cuánto marca a 1 segundo y mueve la frecuencia de muestreo de 1 segundo a 30 minutos**
>
> La volatilidad verdadera de cada día simulado es del 1 % y el ruido, de 1 punto básico. Apuesta antes de ver la curva. Después mueve el intervalo y el ruido, y mira los estimadores de dos escalas y de *kernel*.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-1

Este gráfico, la RV media frente al intervalo de muestreo, se llama **gráfico de firma** (*signature plot*). Sube hacia la izquierda, y la razón es una línea de álgebra.

**Proposición 19.4** (el sesgo del ruido). Con [(19.2)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-ruido), $\mu=0$ y $\sigma$ constante, $\mathbb E[RV_n]=IV+2n\omega^2$.

**Demostración · [Proposición 19.4](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-sesgo).** El rendimiento observado es $r_i=r_i^*+\varepsilon_i-\varepsilon_{i-1}$, con $r_i^*$ el verdadero. Las tres partes son independientes, así que $\mathbb E[r_i^2]=\mathbb E[r_i^{*2}]+2\omega^2$. Al sumar las $n$ queda $IV+2n\omega^2$. $\blacksquare$

∎

El ruido no depende de $\Delta$, pero se suma una vez **por cada rendimiento**: al afinar la partición, $2n\omega^2$ crece sin tope y la RV mide ruido, no volatilidad. Con $\sigma=1\,\%$ diario y $\omega=1$ pb, a un segundo ($n=23\,400$) el valor esperado es 5,68 veces la IV: una volatilidad aparente de 2,38 %. A cinco minutos ($n=78$) es 1,0156 veces: 1,008 %. De ahí la costumbre de usar cinco minutos.

*Diagrama: **El gráfico de firma en teoría.** Sin ruido es plano; con ruido explota a la izquierda. Más ruido, más pronto.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-2))

Hay un equilibrio. Ignorando términos menores, el error cuadrático medio es $(2n\omega^2)^2+2\sigma^4T^2/n$; derivando e igualando a cero sale $n^\ast=\bigl(\sigma^4T^2/4\omega^4\bigr)^{1/3}$, unos 292 rendimientos con las cifras anteriores, cerca de uno cada 80 segundos. Pero eso desperdicia datos. Hay dos maneras de usarlos todos.

**Dos escalas** (TSRV, *two-scale realized variance*, de Zhang, Mykland y Aït-Sahalia). Se forman $K$ rejillas lentas desplazadas entre sí, se promedian sus RV y se resta el ruido estimado con la rejilla rápida. Si $\overline{RV}$ es ese promedio, con $\bar n=(n-K+1)/K$ rendimientos por rejilla en promedio, el estimador es $\bigl(\overline{RV}-\tfrac{\bar n}{n}RV_n\bigr)/(1-\bar n/n)$, donde el divisor corrige el sesgo en muestras finitas.

**Kernel realizado** (*realized kernel*, de Barndorff-Nielsen, Hansen, Lunde y Shephard). El ruido no solo infla: hace que rendimientos vecinos se correlacionen en negativo. Sean $\gamma_h=\sum_i r_ir_{i-h}$ las autocovarianzas. El más simple de estos estimadores es el de Zhou:

**Proposición 19.5** (sumar la primera autocovarianza quita casi todo el sesgo). En las condiciones de [Proposición 19.4](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-sesgo), $\mathbb E[\gamma_0+2\gamma_1]=IV+2\omega^2$.

**Demostración · [Proposición 19.5](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-zhou).** Como $r_i=r_i^*+\varepsilon_i-\varepsilon_{i-1}$, en $r_ir_{i-1}$ solo sobrevive en esperanza el producto que comparte un mismo error: $\mathbb E[-\varepsilon_{i-1}^2]=-\omega^2$. La suma $\gamma_1$ tiene $n-1$ términos, así que $\mathbb E[2\gamma_1]=-2(n-1)\omega^2$. Sumado a $\mathbb E[\gamma_0]=IV+2n\omega^2$ queda $IV+2\omega^2$. $\blacksquare$

∎

El *kernel* generaliza la idea: $\gamma_0+2\sum_{h=1}^{H}k\!\left(\frac{h-1}{H}\right)\gamma_h$, con $k$ un peso que baja de 1 a 0 (el de **Parzen** es el habitual). Soporta ruido que además está correlacionado en el tiempo.

*Diagrama: **Dos formas de no tirar datos.** Promediar rejillas y restar el ruido, o sumar autocovarianzas con pesos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-3))

## Saltos: la variación bipotencia y la separación entre la parte continua y la de saltos

Una noticia puede mover el precio de golpe. Se añade a [(19.1)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-difusion) una suma de **saltos** (*jumps*) $J_k$. Entonces la variación cuadrática es $IV+\sum_kJ_k^2$: la RV converge a ella, porque el intervalo que contiene un salto aporta $(r+J)^2=r^2+2rJ+J^2$, con $r\to0$. Para el capital interesa distinguir las dos partes: el riesgo continuo y el de los sustos.

La idea de la **variación bipotencia** (BV, *bipower variation*, de Barndorff-Nielsen y Shephard) es no elevar ningún rendimiento al cuadrado, sino multiplicar el tamaño de cada uno por el de su vecino.

> **Laboratorio interactivo: Saltos: siembra un salto en un día simulado con semilla y mira cómo la varianza realizada lo absorbe**
>
> El día tiene 390 rendimientos de un minuto y volatilidad del 1 %. Apuesta qué le pasa a la bipotencia antes de sembrar el salto; después muévelo de minuto y cambia su tamaño.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-2

**Definición 19.6** (variación bipotencia)

$$
BV_n=\frac{\pi}{2}\,\frac{n}{n-1}\sum_{i=2}^{n}|r_i|\,|r_{i-1}| .\tag{19.3}
$$

**Teorema 19.7** (la bipotencia ignora los saltos). Con $\mu=0$ y $\sigma$ constante, sin saltos, $\mathbb E[BV_n]=IV$. Si hay un salto de tamaño fijo $J$ en un intervalo, $\mathbb E[BV_n]-IV\to0$ cuando $n\to\infty$.

La idea: el salto entra en solo dos productos, y en cada uno multiplicado por un rendimiento diminuto.

**Demostración · [Teorema 19.7](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-bvteo).** Sin saltos, $r_i=\sigma\sqrt\Delta\,Z_i$ y $\mathbb E|Z|=\sqrt{2/\pi}$, así que $\mathbb E|r_ir_{i-1}|=\sigma^2\Delta\cdot 2/\pi$. La suma tiene $n-1$ términos: $\mathbb E[BV_n]=\frac\pi2\frac n{n-1}(n-1)\sigma^2\Delta\frac2\pi=\sigma^2T$. Con el salto en el intervalo $j$, cambian a lo sumo los dos productos que contienen $r_j$. En cada uno, $\bigl||r_j+J|-|r_j|\bigr|\le|J|$, y el vecino es independiente, con $\mathbb E|r|=\sigma\sqrt{2\Delta/\pi}$. El cambio en $\mathbb E[BV_n]$ es como mucho $\frac\pi2\frac n{n-1}\cdot2|J|\sigma\sqrt{2\Delta/\pi}$, que tiende a 0 como $\sqrt\Delta$. $\blacksquare$

∎

La diferencia $\max(RV_n-BV_n,0)$ estima la parte de saltos. En el laboratorio, con un salto del 2 % la RV pasa de 1,00 a 5,28 (en $10^{-4}$) y la BV solo va de 1,04 a 1,13. Lo que añade el salto entra por los dos productos vecinos y desaparece despacio, como $1/\sqrt n$. Para decidir si la diferencia es un salto o solo ruido de muestreo existen pruebas formales, también de Barndorff-Nielsen y Shephard.

*Diagrama: **Por qué el producto aguanta.** En los cuadrados, el salto domina todo; en los productos vecinos solo aparece en dos barras pequeñas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-4))

## Pronosticar con la volatilidad realizada: el modelo HAR de Corsi y su comparación con GARCH (GARCH está en el cap. 2)

Con una RV por día, pronosticar se vuelve una regresión, frente al **GARCH** (*generalized autoregressive conditional heteroskedasticity*, varianza condicional autorregresiva) del cap. 2, que solo usa un rendimiento diario. La volatilidad tiene memoria larga, y hay quien negocia a un día, a una semana y a un mes. Corsi propuso usar esas tres escalas: el modelo **HAR** (*heterogeneous autoregressive*, autorregresivo heterogéneo).

**Definición 19.8** (modelo HAR)

$$
RV_{t+1}=\beta_0+\beta_d\,RV_t+\beta_s\,RV_t^{(5)}+\beta_m\,RV_t^{(22)}+e_{t+1},\tag{19.4}
$$

donde $RV_t^{(k)}$ es la media de los últimos $k$ días hasta $t$.

Se estima por [mínimos cuadrados](https://aaramirez.github.io/mate-modelos-lineales/02-modelo-lineal-como-proyeccion.html), sin verosimilitud ni iteraciones. Para un mes se cambia el lado izquierdo por la media de los 22 días siguientes.

**Proposición 19.9** (un AR(22) con pocas cifras). [(19.4)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-har) es un autorregresivo de orden 22 con $\phi_1=\beta_d+\beta_s/5+\beta_m/22$, $\phi_k=\beta_s/5+\beta_m/22$ para $2\le k\le5$ y $\phi_k=\beta_m/22$ para $6\le k\le22$.

**Demostración · [Proposición 19.9](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-ar22).** $RV_t^{(5)}=\frac15\sum_{k=1}^5RV_{t+1-k}$ y $RV_t^{(22)}=\frac1{22}\sum_{k=1}^{22}RV_{t+1-k}$. Sustituyendo y agrupando por retardo salen los $\phi_k$. $\blacksquare$

∎

Con los 1 500 días del curso, la regresión a un día da $\beta_0=0{,}191\times10^{-4}$, $\beta_d=0{,}600$, $\beta_s=0{,}037$, $\beta_m=0{,}162$ y $R^2=0{,}448$.

*Diagrama: **HAR frente a GARCH.** HAR come la RV de cada día; el GARCH solo ve el rendimiento de cierre.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-5))

Para comparar de forma honesta, cada modelo se estima con los primeros 1 000 días y se juzga en los 500 restantes, a un día y a un mes. Se miden dos pérdidas sobre la varianza pronosticada $f$ frente a la realizada $y$: el error cuadrático $(y-f)^2$ y la **QLIKE** (*quasi-likelihood loss*, pérdida de cuasiverosimilitud) $y/f-\ln(y/f)-1$, que castiga más quedarse corto que pasarse.

> **Laboratorio interactivo: HAR frente a GARCH: compara el pronóstico a un día y a un mes de los dos modelos sobre una serie de volatilidad realizada**
>
> Los dos modelos se estimaron con los días 1 a 1 000. Apuesta quién gana antes de ver las curvas y las pérdidas.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-3

| Fuera de muestra | HAR | GARCH(1,1) |
|---|---|---|
| Un día: error cuadrático medio ($\times10^{-8}$) | 0,284 | 0,521 |
| Un día: QLIKE | 0,086 | 0,173 |
| Un mes: error cuadrático medio ($\times10^{-8}$) | 0,160 | 0,188 |
| Un mes: QLIKE | 0,064 | 0,077 |

A un día HAR reduce casi a la mitad las dos pérdidas. A un mes la ventaja se achica: los dos vuelven hacia un nivel medio. El GARCH estimado tiene $\alpha_1=0{,}130$ y $\beta_1=0{,}406$, una persistencia de solo 0,54: con un rendimiento al cuadrado por día, que es una medida muy ruidosa de la varianza, le cuesta seguir los cambios. Dos advertencias: estos datos son simulados, con un componente lento y uno rápido que favorecen a un modelo de varias escalas; y la comparación es justa solo porque ambos miran al mismo objetivo. Los detalles del GARCH están en el [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html).

## La volatilidad implícita: invertir la fórmula de Black-Scholes, existencia y unicidad de la solución (demostración) y el método de Newton con la vega (Black-Scholes está en Finanzas cuantitativas)

Hasta aquí se midió el pasado. El precio de una opción mira al futuro. La fórmula de **Black-Scholes** (ver [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html)) da el precio de una opción de compra europea sobre un activo sin dividendos:

$$
C(\sigma)=S\,\Phi(d_1)-Ke^{-rT}\Phi(d_2),\qquad d_{1,2}=\frac{\ln(S/K)+rT}{\sigma\sqrt T}\pm\frac{\sigma\sqrt T}{2}.\tag{19.5}
$$

Todo se observa menos $\sigma$. La **volatilidad implícita** (IV en inglés, *implied volatility*; aquí $\sigma_{\text{imp}}$ para no confundirla con la varianza integrada) es la que hace $C(\sigma)=P$, el precio de mercado. La derivada respecto de $\sigma$ es la **vega**, $\nu=S\,\varphi(d_1)\sqrt T$, con $\varphi$ la densidad normal.

**Teorema 19.10** (existencia y unicidad de la volatilidad implícita). La ecuación $C(\sigma)=P$ tiene solución $\sigma>0$ si y solo si $\max(S-Ke^{-rT},0)<P<S$, y es única.

La idea: $C$ crece estrictamente de la cota inferior a $S$.

**Demostración · [Teorema 19.10](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-existe).** Como $\nu>0$, $C$ es continua y estrictamente creciente en $\sigma>0$, lo que da la unicidad. Sea $m=\ln(S/K)+rT$. Cuando $\sigma\to0$, $d_1,d_2\to\pm\infty$ según el signo de $m$: si $m>0$, $C\to S-Ke^{-rT}$; si $m<0$, $C\to0$. Si $m=0$, $d_1,d_2\to0$ y $C\to\tfrac12(S-Ke^{-rT})=0$, porque $S=Ke^{-rT}$. Así, $C\to\max(S-Ke^{-rT},0)$. Cuando $\sigma\to\infty$, $d_1\to\infty$ y $d_2\to-\infty$, y $C\to S$. Por el teorema del valor intermedio, $C$ toma cada valor de ese intervalo abierto exactamente una vez, y ninguno fuera. $\blacksquare$

∎

Un precio fuera del intervalo no tiene volatilidad implícita: hay un error en el dato o una oportunidad de arbitraje. En la cadena del curso, con $K=90$ a 23 días la cota inferior es 10,23 y el precio medio 10,33.

Para resolver se usa **Newton**: $\sigma_{k+1}=\sigma_k-\dfrac{C(\sigma_k)-P}{\nu(\sigma_k)}$.

*Diagrama: **Del precio a la volatilidad.** Primero se comprueba que hay solución; después se itera.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-6))

> **Laboratorio interactivo: Invertir Black-Scholes: mueve el precio de una opción y mira las iteraciones de Newton converger a la volatilidad implícita**
>
> Arranca en la opción a 23 días sobre el índice en 100, con ejercicio 100 y precio 2,14. Apuesta qué hace Newton con ejercicio 115 arrancando en 10 %. Luego prueba otros ejercicios y arranques.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-4

Con $K=100$ Newton llega a 20,11 % en tres pasos (la cadena se generó con 20,09 %; la diferencia es el redondeo del precio). Lejos del dinero la vega es casi nula: con $K=115$, un precio supuesto de 0,034 (el de una volatilidad del 25 %, no el de la cadena) y arranque en 10 %, el primer paso lleva a una volatilidad de casi un millón por ciento y el segundo ya no tiene valor. No es que no haya solución; es que la tangente es casi plana. Hay un arranque que no falla:

**Proposición 19.11** (el arranque de Manaster y Koehler). Sea $m=\ln(S/K)+rT$, con $m\ne0$, y $\sigma_c=\sqrt{2|m|/T}$. Si $P$ cumple la condición de [Teorema 19.10](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-existe), Newton desde $\sigma_c$ converge de forma monótona a la solución $\sigma^*$.

**Demostración · [Proposición 19.11](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-arranque).** Derivando la vega, $\partial^2C/\partial\sigma^2=\nu\,d_1d_2/\sigma$, con $d_1d_2=m^2/(\sigma^2T)-\sigma^2T/4$. Es positiva si $\sigma<\sigma_c$ y negativa si $\sigma>\sigma_c$: $C$ es convexa antes de $\sigma_c$ y cóncava después. Sea $f=C-P$ y supón $\sigma^*>\sigma_c$, de modo que $f(\sigma_c)<0$. En la zona cóncava la tangente queda por encima de $f$: $f(\sigma_1)\le f(\sigma_c)+f'(\sigma_c)(\sigma_1-\sigma_c)=0$, así que $\sigma_1\le\sigma^*$, y $\sigma_1>\sigma_c$ porque $f(\sigma_c)<0$. Por inducción, la sucesión crece y no pasa de $\sigma^*$, luego tiene un límite $L$. Como $f'$ está acotada en $[\sigma_c,\sigma^*]$, el paso $-f(\sigma_k)/f'(\sigma_k)\to0$ obliga a $f(L)=0$, y $L=\sigma^*$. Si $\sigma^*<\sigma_c$, el argumento es el mismo en la zona convexa, con la sucesión decreciente. $\blacksquare$

∎

Con $m=0$, $C$ es cóncava en todo $\sigma>0$ y basta un arranque pequeño. Los sistemas suelen combinar Newton con bisección, o usar el método de Brent, como `scipy.optimize.brentq`, que no se sale del intervalo.

La vega también dice cuánto confiar en el resultado. Con $K=90$, la vega es 2,10 (0,021 por punto) y un centavo de error en el precio mueve la volatilidad implícita medio punto; en el dinero, una décima.

## La sonrisa y el sesgo, la estructura temporal y la superficie de volatilidad; condiciones de no arbitraje en calendario y en mariposa

Si Black-Scholes fuera cierto, todas las opciones sobre un mismo activo darían la misma $\sigma_{\text{imp}}$. No la dan. Al dibujarla contra el ejercicio aparece la **sonrisa** (*volatility smile*); si cae de un lado, se llama **sesgo** (*skew*). En índices de acciones, las opciones de venta de ejercicio bajo, que protegen de una caída, son caras. En la cadena del curso a 23 días, la implícita es 32,5 % en $K=80$, 24,8 % en 90, 20,1 % en 100 y 16,6 % cerca de 122.

*Diagrama: **La sonrisa del curso.** Un sesgo marcado, casi igual a 23 y a 37 días.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-7))

La variación con el plazo es la **estructura temporal** (*term structure*), y ejercicio y plazo juntos forman la **superficie de volatilidad** (*volatility surface*). Para trabajar con ella conviene la **varianza total** $w(k,T)=\sigma_{\text{imp}}^2(k,T)\,T$, con $k=\ln(K/F_T)$ y $F_T=Se^{rT}$ el precio a plazo (*forward*). Como el mercado cotiza pocos ejercicios, se interpola, y una interpolación descuidada puede permitir ganar sin riesgo.

> **Laboratorio interactivo: Superficie de volatilidad: recorre precios de ejercicio y vencimientos y mira la sonrisa, el sesgo y dónde una superficie mal interpolada abre un arbitraje de mariposa**
>
> Apuesta primero cuánto retoque hace falta para abrir un arbitraje. Después retoca la curva de 23 días, interpola hasta 37 días en varianza total y prueba a interpolar mal entre ejercicios: con una cotización cada 10, compara la línea recta con los escalones.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-5

**Teorema 19.12** (Breeden y Litzenberger: la mariposa). Si bajo la probabilidad neutral al riesgo $S_T$ tiene densidad $q$ continua, $\dfrac{\partial^2C}{\partial K^2}=e^{-rT}q(K)\ge0$. En particular, para $h>0$, $C(K-h)-2C(K)+C(K+h)\ge0$.

**Demostración · [Teorema 19.12](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-mariposa).** $C(K)=e^{-rT}\int_K^\infty(s-K)\,q(s)\,ds$. Al derivar respecto de $K$, el término del extremo se anula y queda $-e^{-rT}\int_K^\infty q$; al derivar otra vez, $e^{-rT}q(K)$. La diferencia segunda es no negativa porque el pago $(s-K+h)^+-2(s-K)^++(s-K-h)^+$ es un triángulo que nunca es negativo, incluso sin densidad. $\blacksquare$

∎

La cartera comprar-vender dos-comprar es una **mariposa** (*butterfly*). Si su precio fuera negativo, alguien cobraría por recibir un pago que nunca es negativo. En la cadena, la mariposa $99\text{-}100\text{-}101$ vale 0,080; basta subir 0,40 puntos la volatilidad de $K=100$ para que sea negativa. Un punto de error parece poco, pero la mariposa es una diferencia segunda y lo amplifica.

*Diagrama: **La mariposa y su signo.** El pago nunca es negativo, así que el precio tampoco puede serlo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-8))

La otra condición compara plazos.

**Teorema 19.13** (el calendario). Sin dividendos y con tasa constante, la ausencia de arbitraje implica que $w(k,T)$ es no decreciente en $T$ para cada $k$ fijo.

**Demostración · [Teorema 19.13](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-calendario).** Sea $M_T=S_T/F_T$, que bajo la probabilidad neutral al riesgo es una martingala con $\mathbb E[M_T]=1$. El precio normalizado sin descontar es $c(k,T)=\mathbb E[(M_T-e^k)^+]$. Como $x\mapsto(x-e^k)^+$ es convexa, para $T_1<T_2$ la desigualdad de Jensen condicional da $\mathbb E[(M_{T_2}-e^k)^+\mid\mathcal F_{T_1}]\ge(M_{T_1}-e^k)^+$, luego $c(k,T_2)\ge c(k,T_1)$. Por otro lado, $c=\Phi(d_1)-e^k\Phi(d_2)$, con $d_{1,2}=-k/\sqrt w\pm\sqrt w/2$, y su derivada respecto de $\sqrt w$ es $\varphi(d_1)>0$. Si $c$ no decrece en $T$, $w$ tampoco. $\blacksquare$

∎

Romperlo es más difícil: en el dinero hay que subir la curva de 23 días unos 5,5 puntos para que acumule más varianza que la de 37. Un **ajuste SVI** (*stochastic volatility inspired*), que Gatheral y Jacquier estudian con estas dos condiciones, es una forma habitual de obtener superficies sin arbitraje; bibliotecas como **QuantLib** ofrecen superficies e interpoladores.

## La varianza implícita libre de modelo: replicar un contrato de varianza con una franja de opciones fuera del dinero (demostración de Carr y Madan) y la fórmula del VIX

Cada ejercicio da una volatilidad distinta. ¿Cuál es «la» del mercado? Hay una respuesta que no supone Black-Scholes: el precio de un **contrato de varianza** (*variance swap*), que paga la varianza que se realice hasta $T$. Se puede replicar con una franja (*strip*) de opciones **fuera del dinero** (*out of the money*): ventas con ejercicio por debajo de $F$ y compras por encima.

**Lema 19.14** (cualquier pago como una cartera de opciones). Si $f$ es dos veces derivable con $f''$ continua y $F>0$, para todo $S>0$,

$$
\begin{aligned}f(S)={}&f(F)+f'(F)(S-F)\\&+\int_0^F f''(K)(K-S)^+dK+\int_F^\infty f''(K)(S-K)^+dK .\end{aligned}\tag{19.6}
$$

**Demostración · [Lema 19.14](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-descomposicion).** Por Taylor con resto integral, $f(S)-f(F)-f'(F)(S-F)=\int_F^S f''(K)(S-K)\,dK$. Si $S>F$, el integrando es $f''(K)(S-K)^+$ en $(F,\infty)$, que se anula pasado $S$; las opciones de venta con $K<F$ valen 0. Si $S<F$, al invertir los límites queda $\int_S^F f''(K)(K-S)\,dK=\int_0^Ff''(K)(K-S)^+dK$, y las compras valen 0. $\blacksquare$

∎

El pago es una constante, una posición a plazo y **opciones con peso $f''(K)$**.

**Teorema 19.15** (Carr y Madan: la varianza implícita libre de modelo). Sea $dS_t/S_t=r\,dt+\sigma_t\,dW_t$ bajo la probabilidad neutral al riesgo (sin saltos, $\sigma_t$ cualquiera, con $\mathbb E\int_0^T\sigma_t^2dt<\infty$), y $P(K)$, $C(K)$ los precios de venta y compra. Entonces

$$
\frac1T\,\mathbb E\!\int_0^T\sigma_t^2\,dt=\frac{2e^{rT}}{T}\left[\int_0^F\frac{P(K)}{K^2}dK+\int_F^\infty\frac{C(K)}{K^2}dK\right].\tag{19.7}
$$

La idea: el logaritmo del precio guarda la varianza acumulada, y $-\ln$ tiene $f''=1/K^2$.

**Demostración · [Teorema 19.15](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-carrmadan).** Por Itô, $d\ln S=(r-\sigma_t^2/2)\,dt+\sigma_t\,dW_t$. Como $F=S_0e^{rT}$, $\ln(S_T/F)=-\tfrac12\int_0^T\sigma^2dt+\int_0^T\sigma\,dW$, y la integral estocástica tiene esperanza 0. Así, $\mathbb E\int_0^T\sigma^2dt=-2\,\mathbb E\ln(S_T/F)$. Ahora aplica [Lema 19.14](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-descomposicion) con $f(S)=-\ln(S/F)$: $f(F)=0$, $f'(F)=-1/F$ y $f''(K)=1/K^2$. Al tomar esperanza, $\mathbb E[S_T]=F$ anula el término lineal, y $\mathbb E(K-S_T)^+=e^{rT}P(K)$, $\mathbb E(S_T-K)^+=e^{rT}C(K)$. Los intercambios de integral y esperanza valen porque los integrandos son no negativos. $\blacksquare$

∎

*Diagrama: **La réplica.** Sumando opciones con peso $1/K^2$ se reconstruye la curva logarítmica; con ejercicios más juntos, mejor.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-9))

En la práctica los ejercicios son discretos y no hay uno justo en $F$. Se toma $K_0$, el mayor ejercicio que no supera $F$, y se aplica el lema alrededor de $K_0$. Sale un término más, $2[\ln(F/K_0)-(F/K_0-1)]$, que a segundo orden es $-(F/K_0-1)^2$. Esa es la fórmula del **VIX**, el índice de volatilidad de Cboe sobre el S&P 500:

$$
\sigma^2=\frac{2}{T}\sum_i\frac{\Delta K_i}{K_i^2}e^{rT}Q(K_i)-\frac1T\left(\frac F{K_0}-1\right)^2,\tag{19.8}
$$

donde $Q(K_i)$ es el punto medio de la opción fuera del dinero (en $K_0$, el promedio de la venta y la compra), $\Delta K_i$ la mitad de la distancia entre sus vecinos y $F=K^*+e^{rT}(C-P)$, con $K^*$ el ejercicio donde $|C-P|$ es mínimo. Se calcula para dos vencimientos, uno de cada lado de 30 días, se **interpola la varianza total** $T\sigma^2$ y el índice es $100\sqrt{\sigma^2_{30}}$. Las opciones sin precio de compra no entran (y Cboe corta la franja tras dos seguidas sin él).

Con la cadena simulada: a 23 días, $F=100{,}26$, $K_0=100$, 28 opciones y $\sigma=20{,}612\,\%$; a 37 días, $F=100{,}41$, 45 opciones y 21,232 %. El índice a 30 días es **20,997**, por encima de la implícita en el dinero (20,1 %).

> **Laboratorio interactivo: VIX paso a paso: agrega o quita opciones de la franja y mira cómo cambia la varianza implícita y el índice a 30 días**
>
> Empieza con toda la franja. Apuesta qué ala pesa más y luego recorta los extremos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-6

*Diagrama: **El índice, paso a paso.** De los precios medios a un número a 30 días.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-10))

El peso $1/K^2$ y la sonrisa hacen que las ventas de ejercicio bajo pesen mucho: con la franja a 23 días aportan el 47 % de la suma, las compras el 38 % y $K_0$ el 15 %. Cortar las alas subestima la varianza; con ejercicios solo entre 95 y 105, el índice se quedaría en 18,4. Y [(19.7)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-var) supone que no hay saltos: con ellos, la franja y la varianza que se realiza difieren.

### Práctica (en la terminal): Calcula la volatilidad implícita de cada opción de una cadena y reproduce el índice a 30 días

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. No se encontró una cadena de opciones sobre un índice que se descargue gratis y sin registro (la de Cboe respondió «prohibido»), así que se usa la cadena simulada del curso, `rf.opciones()`, con tasa del 4 %.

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

1. Guarda este programa como `vix_cadena.py`.

```
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from scipy.stats import norm
import rf

r = 0.04
o = rf.opciones()                 # cadena simulada del curso, índice en 100
o["medio"] = (o.compra + o.venta) / 2

def precio(S, K, T, sig, tipo):
    d1 = (np.log(S / K) + (r + sig**2 / 2) * T) / (sig * np.sqrt(T))
    d2 = d1 - sig * np.sqrt(T)
    call = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    return call if tipo == "C" else call - S + K * np.exp(-r * T)

def implicita(fila):
    T = fila.dias / 365
    f = lambda s: precio(100, fila.k, T, s, fila.tipo) - fila.medio
    if fila.compra <= 0 or f(0.01) * f(3) > 0:
        return np.nan
    return brentq(f, 0.01, 3)

o["iv"] = [implicita(x) for x in o.itertuples()]

# 1) la sonrisa: opciones fuera del dinero
for dias, g in o.groupby("dias"):
    otm = g[((g.tipo == "P") & (g.k <= 100)) | ((g.tipo == "C") & (g.k > 100))].dropna()
    plt.plot(otm.k, 100 * otm.iv, ".", label=f"{dias} días")
    for k in (90, 100, 110):
        print(f"{dias} días, K={k}: {100 * otm[otm.k == k].iv.iloc[0]:.2f} %")
plt.xlabel("precio de ejercicio"); plt.ylabel("volatilidad implícita (%)"); plt.legend()
plt.savefig("sonrisa.png", dpi=110); plt.show()

# 2) la fórmula del VIX
var = {}
for dias, g in o.groupby("dias"):
    T = dias / 365
    c = g[g.tipo == "C"].set_index("k"); p = g[g.tipo == "P"].set_index("k")
    ks = (c.medio - p.medio).abs().idxmin()
    F = ks + np.exp(r * T) * (c.medio[ks] - p.medio[ks])
    K0 = c.index[c.index <= F].max()
    Q = pd.Series({k: p.medio[k] if k < K0 else c.medio[k] if k > K0 else (p.medio[k] + c.medio[k]) / 2
                   for k in c.index
                   if k == K0 or (p.compra[k] if k < K0 else c.compra[k]) > 0})
    dK = np.gradient(Q.index.to_numpy(float))
    var[T] = 2 / T * np.exp(r * T) * np.sum(dK / Q.index**2 * Q) - (F / K0 - 1)**2 / T
    print(f"{dias} días: F = {F:.2f}, K0 = {K0}, {len(Q)} opciones, volatilidad {100 * np.sqrt(var[T]):.3f} %")

(T1, v1), (T2, v2) = var.items()
T30 = 30 / 365
v30 = (T1 * v1 * (T2 - T30) + T2 * v2 * (T30 - T1)) / (T2 - T1) / T30
print(f"índice a 30 días: {100 * np.sqrt(v30):.3f}  (en el dinero: {100 * o[(o.dias == 37) & (o.k == 100) & (o.tipo == 'C')].iv.iloc[0]:.2f} %)")
```

2. Córrelo.

```
# Windows
python vix_cadena.py

# macOS y Linux
python3 vix_cadena.py
```

3. Si tienes una cadena real en un archivo **CSV** (*comma-separated values*, valores separados por comas) con las columnas `dias, k, tipo, compra, venta`, cámbiala por `rf.opciones()`, ajusta `r`, el precio del índice y el plazo, y compara tu cifra con la publicada.

**Qué observar:** la curva cae de 24,8 % en $K=90$ a 20,1 % en 100 y 17,6 % en 110 (las ventas fuera del dinero son las caras). El índice sale 20,997, casi un punto por encima de la implícita en el dinero. Como la cadena es simulada, no hay un valor publicado con el que compararlo.

## La prima de riesgo de varianza: implícita menos realizada, y su uso como señal de riesgo

La **prima de riesgo de varianza** (VRP, *variance risk premium*) es la diferencia entre la varianza que cotiza el mercado y la que se espera que ocurra:

$$
VRP_t=\sigma^2_{\text{imp},t}-\mathbb E_t\Bigl[\tfrac1T\textstyle\int_t^{t+T}\sigma_s^2ds\Bigr].\tag{19.9}
$$

La primera es neutral al riesgo; la segunda, real, y en la práctica se sustituye por un pronóstico (HAR) o por la realizada posterior. Algunos autores usan el signo contrario: conviene mirarlo antes de comparar cifras. En índices de acciones la diferencia suele ser positiva: quien teme un desplome paga por asegurarse, y quien vende el seguro cobra una prima hasta el día en que el desplome llega. Para la mesa, que **vendió** opciones, es su propio negocio.

**Proposición 19.16** (lo que gana quien vende y cubre). Si se vende una opción al precio de Black-Scholes con $\sigma_{\text{imp}}$, se cubre en continuo con la delta calculada con esa volatilidad y el precio sigue $dS_t=rS_t\,dt+\sigma_tS_t\,dW_t$, la cartera cubierta, de valor $\Pi_t$ y con $\Pi_0=0$ (la prima cobrada paga la cobertura y el resto queda en caja), cambia en

$$
d\Pi_t=r\,\Pi_t\,dt+\tfrac12\,\Gamma_t S_t^2\,(\sigma^2_{\text{imp}}-\sigma_t^2)\,dt ,\tag{19.10}
$$

es decir, $d(e^{-rt}\Pi_t)=e^{-rt}\,\tfrac12\,\Gamma_tS_t^2\,(\sigma^2_{\text{imp}}-\sigma_t^2)\,dt$.

**Demostración · [Proposición 19.16](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-gamma).** La cartera tiene la opción vendida, $\Delta_t=\partial_SC$ unidades del activo y una caja $B_t$ a la tasa $r$: $\Pi=-C+\Delta S+B$, de donde $B=\Pi+C-\Delta S$. Por Itô, $d\Pi=-(\partial_tC\,dt+\Delta\,dS+\tfrac12\Gamma\sigma_t^2S^2dt)+\Delta\,dS+r(\Pi+C-\Delta S)\,dt$. El precio cumple la ecuación de Black-Scholes con $\sigma_{\text{imp}}$: $\partial_tC=rC-rS\Delta-\tfrac12\sigma^2_{\text{imp}}S^2\Gamma$. Al sustituir se cancelan los términos con $dS$, $rC$ y $rS\Delta$ y queda [(19.10)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-gamma); la segunda forma sale de derivar $e^{-rt}\Pi_t$. $\blacksquare$

∎

Con la opción de la mesa, $\tfrac12\Gamma S^2$ por 0,6 M de opciones son 113,0 M por cada unidad de varianza anual. En un día con implícita 20 % y realizada 18 %, gana $113{,}0\cdot(0{,}04-0{,}0324)/252=0{,}0034$ M, unos 3 400 dólares; si la realizada es 30 %, **pierde** unos 22 400. La ganancia es pequeña y frecuente; la pérdida, grande y rara. Esa asimetría es la que hay que vigilar.

Como señal, la prima se sigue junto al VaR: implícitas que suben de golpe anuncian que el mercado teme algo que la ventana histórica todavía no ha visto. No es un pronóstico fiable de cuándo ocurrirá.

### Práctica (en la terminal): Mide la prima de riesgo de varianza del S&P 500 con el VIX publicado

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El guion descarga el historial del VIX de Cboe y los precios del S&P 500 del servicio de gráficos de Yahoo, sin registro.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
```

1. Guarda este programa como `prima_varianza.py`.

```
import io
import json
import urllib.request

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def baja(url):
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(pedido, timeout=60).read()

try:
    vix = pd.read_csv(io.BytesIO(baja("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv")),
                      parse_dates=["DATE"], index_col="DATE").CLOSE
    j = json.loads(baja("https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=20y&interval=1d"))["chart"]["result"][0]
    fechas = pd.to_datetime(j["timestamp"], unit="s").normalize()
    sp = pd.Series(j["indicators"]["quote"][0]["close"], index=fechas).dropna()
    r = np.log(sp).diff()
    # varianza realizada anualizada de los 21 días SIGUIENTES a cada fecha
    realizada = 252 * (r**2).rolling(21).mean().shift(-21)
    d = pd.DataFrame({"implicita": (vix / 100)**2, "realizada": realizada}).dropna()
except Exception as e:
    print("No se pudo descargar:", e)
    print("Vuelve a intentarlo más tarde o usa las cifras del texto.")
    raise SystemExit

prima = d.implicita - d.realizada
vol = 100 * np.sqrt(d)
print(f"{len(d)} días, de {d.index[0].date()} a {d.index[-1].date()}")
print(f"volatilidad media: implícita {vol.implicita.mean():.1f}, realizada {vol.realizada.mean():.1f}")
print(f"prima media de varianza: {prima.mean():.4f}; positiva en el {100 * (prima > 0).mean():.0f} % de los días")
peor = prima.idxmin()
print(f"peor día: {peor.date()}, implícita {vol.implicita[peor]:.1f}, realizada después {vol.realizada[peor]:.1f}")

fig, (a, b) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
a.plot(vol.index, vol.implicita, label="VIX"); a.plot(vol.index, vol.realizada, label="realizada 21 días después")
a.set_ylabel("volatilidad (%)"); a.legend()
b.plot(prima.index, prima); b.axhline(0, color="gray"); b.set_ylabel("prima de varianza")
plt.savefig("prima.png", dpi=110); plt.show()
```

2. Córrelo.

```
# Windows
python prima_varianza.py

# macOS y Linux
python3 prima_varianza.py
```

**Qué observar:** en la ejecución de diciembre de 2026 (5 010 días, de diciembre de 2006 a noviembre de 2026) la implícita media fue 19,7 % y la realizada 16,3 %; la prima salió positiva el 82 % de los días. El peor fue el 26 de febrero de 2020: el VIX cotizaba 27,6 y los 21 días siguientes realizaron 94,4. Tus cifras cambiarán con la fecha. Los días consecutivos comparten ventana, así que no son 5 010 observaciones independientes.

> **En la práctica.** Las mesas y los equipos de riesgo publican a diario la RV (con muestreo de cinco minutos o con *kernels*), la superficie implícita y la prima. Los datos intradía llegan de proveedores de mercado; las superficies se ajustan con bibliotecas como QuantLib y se revisan contra las dos condiciones de no arbitraje; índices como el VIX tienen su metodología publicada.

## Ejercicios

**Ejercicio 19.1** ★☆☆. ¿Cuál es el error relativo (desviación sobre IV) de la RV con datos cada 15 minutos en una sesión de 6,5 horas, sin ruido ni saltos y con $\sigma$ constante?

**Pista.** $n=26$ en $\sqrt{2/n}$.

**Solución.** $\sqrt{2/26}=0{,}277$: el 28 %.

**Ejercicio 19.2** ★☆☆. Con $\sigma=1\,\%$ diario y ruido de 2 pb, ¿qué volatilidad diaria aparente da muestrear cada minuto durante 6,5 horas?

**Pista.** $n=390$ y $\mathbb E[RV]=\sigma^2+2n\omega^2$.

**Solución.** $\sigma^2+2\cdot390\cdot(2\times10^{-4})^2=10^{-4}+0{,}312\times10^{-4}=1{,}312\times10^{-4}$. La raíz es 1,15 %.

**Ejercicio 19.3** ★★☆. Con $\mu=0$, $\sigma$ constante y sin ruido ni saltos, demuestra que la suma $\frac\pi2\sum_{i=2}^n|r_i||r_{i-1}|$, **sin** el factor $n/(n-1)$, tiene esperanza $IV\,(n-1)/n$. ¿Para qué sirve el factor?

**Pista.** Cuenta los términos de la suma.

**Solución.** Cada producto tiene esperanza $\sigma^2\Delta\cdot2/\pi$ y hay $n-1$: la esperanza total es $\frac\pi2(n-1)\sigma^2\Delta\frac2\pi=\sigma^2T\,(n-1)/n$, porque $n\Delta=T$. El factor repone el término que falta.

**Ejercicio 19.4** ★★☆. La opción de compra de 23 días con $K=105$ tiene precio medio 0,40 y vega 6,24 (la de la cadena). Si el precio tiene un error de $\pm0{,}01$, ¿cuánto puede variar la volatilidad implícita?

**Pista.** $\delta\sigma\approx\delta P/\nu$.

**Solución.** $0{,}01/6{,}24=0{,}0016$: 0,16 puntos.

**Ejercicio 19.5** ★★☆. Con $dS/S=r\,dt+\sigma\,dW$ y $\sigma$ constante, comprueba que [(19.7)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-var) da $\sigma^2$ sin usar la cadena: calcula $\mathbb E\ln(S_T/F)$.

**Pista.** $\ln(S_T/F)$ es normal.

**Solución.** $\ln(S_T/F)=-\sigma^2T/2+\sigma W_T$, con esperanza $-\sigma^2T/2$. Entonces $-\frac2T\mathbb E\ln(S_T/F)=\sigma^2$, que por [Lema 19.14](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-descomposicion) es el lado derecho de [(19.7)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-var).

**Ejercicio 19.6** ★★★. Demuestra que si $C(K)$ es la media de $e^{-rT}(S_T-K)^+$, entonces $-e^{-rT}\le\partial C/\partial K\le0$ y úsalo para decir qué precios de $C(95)$ son posibles dado $C(100)$.

**Pista.** $\partial C/\partial K=-e^{-rT}P(S_T>K)$.

**Solución.** La derivada es $-e^{-rT}$ por una probabilidad, que está en $[0,1]$. Integrando de 95 a 100: $C(100)\le C(95)\le C(100)+5e^{-rT}$. Es el no arbitraje de los diferenciales verticales.

**Ejercicio 19.7** ★★★. En el laboratorio HAR, ¿por qué no basta comparar el $R^2$ dentro de muestra de HAR con la verosimilitud del GARCH?

**Pista.** Piensa en qué objetivo mide cada uno y en qué datos.

**Solución.** El $R^2$ mide ajuste de la RV en los mismos datos con que se estimó; la verosimilitud del GARCH mide rendimientos, no RV. Hay que evaluar ambos pronósticos contra el mismo objetivo, con la misma pérdida y fuera de muestra.

## Con la IA

### Prompt para la IA: Revisar mi volatilidad implícita

```
Calculé volatilidades implícitas con brentq y algunas salen como NaN. Ayúdame a ver, opción por opción, si el precio está fuera de la cota inferior o del precio del subyacente, si la compra es cero o si el intervalo de búsqueda es corto. No inventes precios: pídeme los datos.
```

### Prompt para la IA: Otro índice a 30 días

```
Tengo dos vencimientos con varianzas 0,040 a 20 días y 0,050 a 45 días. Guíame para interpolar la varianza total a 30 días, paso a paso, y comprueba cada número antes de darlo.
```

## La idea clave

Con datos intradía la RV estima la variación cuadrática, pero el ruido la infla a frecuencias altas y los saltos se le suman; dos escalas, *kernels* y bipotencia separan cada cosa. Las opciones permiten leer una volatilidad por cada ejercicio y plazo, que forma una superficie sujeta a no arbitraje, y una sola varianza libre de modelo que resume el índice.

*La volatilidad realizada mide lo que pasó con datos finos; la implícita cotiza lo que el mercado teme, y la diferencia entre las dos es una prima por riesgo.*

## Pruébate

### Pruébate

- **¿Por qué la RV no converge a la IV cuando hay ruido, aunque se muestree cada milisegundo?**
  Respuesta: Porque el ruido suma $2\omega^2$ por cada rendimiento: al afinar la partición el sesgo $2n\omega^2$ crece sin tope y la RV mide ruido.
- **¿Qué estima $RV-BV$ y por qué se recorta en cero?**
  Respuesta: Estima la suma de los cuadrados de los saltos. Se recorta porque esa suma no puede ser negativa y, por error de muestreo, la diferencia a veces lo es.
- **¿Qué condición debe cumplir un precio para tener volatilidad implícita?**
  Respuesta: Para una opción de compra sin dividendos, estar entre $\max(S-Ke^{-rT},0)$ y $S$, sin incluir los extremos.
- **¿Por qué en el VIX las ventas fuera del dinero pesan más que las compras?**
  Respuesta: El peso $1/K^2$ es mayor en los ejercicios bajos y, además, por el sesgo las ventas de ejercicio bajo valen más que las compras igual de alejadas.
- **Si la prima de varianza es positiva el 82 % de los días, ¿por qué vender varianza no es dinero gratis?**
  Respuesta: Porque las ganancias son pequeñas y frecuentes y las pérdidas grandes y raras: en febrero de 2020 se cotizaba 27,6 y se realizó 94,4.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el diferencial entre precio de oferta y de demanda y qué determina su tamaño?
   Pista: busca «bid-ask spread inventory and adverse selection».
2. ¿De dónde viene la ventana de Parzen y en qué otra área de la estadística se usa?
   Pista: estimación de densidad espectral.
3. ¿Qué ocurre con la delta y la gamma de una opción el día de su vencimiento?
   Pista: busca «pin risk».
4. ¿Cómo se negocian los futuros sobre el VIX y por qué su curva suele tener pendiente?
   Pista: «VIX futures contango».
5. ¿Qué son los modelos de volatilidad local y estocástica que reproducen una sonrisa?
   Pista: Dupire y Heston.

## Para saber más

### Para saber más

- [Andersen, Bollerslev, Diebold y Labys: modelar y pronosticar la volatilidad realizada](https://www.nber.org/papers/w8160) · versión de trabajo en el NBER (National Bureau of Economic Research, oficina de investigación económica de EE. UU.).
- [Corsi: un modelo simple de memoria larga para la volatilidad realizada](https://econpapers.repec.org/article/oupjfinec/v_3a7_3ay_3a2009_3ai_3a2_3ap_3a174-196.htm) · ficha del artículo del modelo HAR.
- [Barndorff-Nielsen y Shephard: variación potencia y bipotencia](https://econpapers.repec.org/article/oupjfinec/v_3a2_3ay_3a2004_3ai_3a1_3ap_3a1-37.htm) · ficha del artículo, con saltos.
- [Breeden y Litzenberger: precios de estado en los precios de opciones](https://doi.org/10.1086/296025) · el origen de la condición de mariposa.
- [Gatheral y Jacquier: superficies SVI sin arbitraje](https://arxiv.org/abs/1204.0646) · condiciones de mariposa y calendario.
- [Demeterfi, Derman, Kamal y Zou: todo sobre los swaps de volatilidad](https://emanuelderman.com/wp-content/uploads/1999/02/gs-volatility_swaps.pdf) · la réplica con opciones, explicada despacio.
- [Metodología del índice VIX de Cboe](https://cdn.cboe.com/api/global/us_indices/governance/Cboe_Volatility_Index_Mathematics_Methodology.pdf) · la fórmula oficial y sus reglas de selección.
- [Carr y Wu: primas de riesgo de varianza](https://econpapers.repec.org/article/ouprfinst/v_3a22_3ay_3a2009_3ai_3a3_3ap_3a1311-1341.htm) · la medición de la prima en índices y acciones.
- [Documentación de brentq](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html) · el método que usa la práctica.
- [QuantLib](https://www.quantlib.org/) · biblioteca libre de valoración, con superficies de volatilidad.
