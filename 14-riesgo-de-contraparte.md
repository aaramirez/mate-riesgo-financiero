---
titulo: "Riesgo de contraparte: exposición futura y CVA"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 14 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Riesgo de contraparte: exposición futura y CVA

*Banco Ejemplo tiene un swap de tasa a cinco años. Hoy vale cero: nadie le debe nada a nadie. Pero mañana las tasas se mueven y el contrato pasa a valer a favor de una parte o de la otra. Si le toca al banco cobrar y la otra parte quiebra, pierde lo que valía. El capítulo trata esa pérdida posible como un proceso que evoluciona: sus perfiles de exposición, cómo la reducen la compensación y las garantías y cuánto cuesta, en dólares, el riesgo de que la contraparte no pague.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html.

El material de Matemática está en proceso de curado: puede tener errores.

En un préstamo, lo que se puede perder está casi decidido el primer día: el monto y sus intereses. En un derivado no. El **riesgo de contraparte** (*counterparty credit risk*) es el riesgo de que la otra parte de un contrato incumpla antes de su vencimiento cuando el contrato vale a favor propio. Cuánto vale depende de lo que haga el mercado, que todavía no se sabe. El precio de ese riesgo se llama **CVA** (*credit valuation adjustment*, ajuste de valoración por riesgo de crédito), y a él llega el capítulo.

**Observación 14.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa contrató un **swap** (*swap*, permuta) de tasa de interés: durante 5 años el banco **paga** una tasa fija y **recibe** la tasa variable sobre un **nocional** (*notional*, monto de referencia que no se intercambia) de 10 millones de dólares (M), con pagos anuales. La tasa corta sigue el modelo de **Vasicek** (un proceso que vuelve hacia su media) con velocidad de reversión $\kappa=0{,}30$, media $\theta=4\,\%$, valor inicial $r_0=4\,\%$ y volatilidad $\sigma=1{,}2\,\%$. La contraparte es una empresa con intensidad de incumplimiento del 2 % anual (de ella sale la **PD**, *probability of default*, probabilidad de incumplimiento) y **LGD** (*loss given default*, pérdida dado el incumplimiento) del 60 %. Todo es simulado.

> **Imagínalo así.** Prestar una bicicleta a un amigo es un riesgo de un monto conocido: la bicicleta. Apostar con él por el marcador de un partido es otra cosa: antes del final no se sabe si te deberá algo ni cuánto, y solo te preocupa su bolsillo cuando vas ganando.

## La exposición como parte positiva del valor: E(t) = max(V(t), 0)

Si la contraparte quiebra en el instante $t$, hay dos casos. Si el contrato vale $V(t)>0$ para el banco, el banco es acreedor y cobra solo una parte: pierde una fracción de $V(t)$. Si vale $V(t)<0$, el banco es deudor: paga lo que debe a la quiebra y **no gana** con el incumplimiento ajeno. La pérdida posible tiene, pues, una sola cara.

**Definición 14.2** (exposición). Sea $V(t)$ el valor de las operaciones para el banco en el instante $t$ (positivo si a él le deben). La **exposición** (*exposure*) es

$$
E(t)=\max\bigl(V(t),0\bigr)=V(t)^+ .\tag{14.1}
$$

Si $D(t)$ es el factor de descuento de $t$ a hoy, la **exposición descontada** es $D(t)E(t)$.

$V(t)$ es una variable aleatoria para cada $t>0$, así que $E(t)$ es un **proceso estocástico**. Lo mismo que se hizo con la pérdida en el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html) (escribirla como función de unos factores de riesgo) se hace aquí, pero en muchas fechas futuras a la vez.

*Diagrama: **El valor y su parte positiva.** Arriba, una trayectoria esquemática de $V(t)$: cambia de signo. Abajo, la exposición: el mismo trazo cuando es positivo y cero cuando es negativo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-1))

**Proposición 14.3** (la exposición tiene piso). Para todo $t$, $E[E(t)]\ge\max\bigl(E[V(t)],0\bigr)$. Además, $E(t)=V(t)+\bigl(-V(t)\bigr)^+$.

**Demostración · [Proposición 14.3](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-jensen).** La segunda identidad es inmediata: si $V\ge0$, el segundo sumando es 0; si $V<0$, vale $-V$ y la suma es 0. Como $E(t)\ge V(t)$ y $E(t)\ge0$, tomando esperanzas $E[E(t)]\ge E[V(t)]$ y $E[E(t)]\ge0$. $\blacksquare$

∎

Por eso un contrato puede tener valor esperado cero, o negativo, y exposición esperada positiva. Con la función convexa $x\mapsto x^+$, la incertidumbre por sí sola crea riesgo: cuanto más se dispersa $V(t)$, mayor es la media de su parte positiva.

El cálculo completo, de los contratos a un precio para el riesgo de crédito, tiene siempre los mismos pasos.

*Diagrama: **De la exposición al CVA.** Se simulan los factores, se revalúa cada operación en cada fecha futura, se toma la parte positiva y se le aplican la compensación y las garantías. Con el resultado se calculan los perfiles y el ajuste por riesgo de crédito.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-2))

## Perfiles de exposición: esperada (EE), positiva esperada efectiva (EEPE) y potencial futura (PFE)

Un proceso tiene, en cada fecha, una distribución entera. Se resume con curvas en $t$, los **perfiles de exposición** (*exposure profiles*).

**Definición 14.4** (EE, PFE, EPE y EEPE). La **EE** (*expected exposure*, exposición esperada) es $\mathrm{EE}(t)=E[E(t)]$. La **PFE** (*potential future exposure*, exposición potencial futura) de nivel $q$ es el cuantil $q$ de $E(t)$. La **EPE** (*expected positive exposure*, exposición positiva esperada) es el promedio en el tiempo de la EE. La **EE efectiva** (*effective EE*) es $\mathrm{EE}^{\mathrm{ef}}(t)=\max_{s\le t}\mathrm{EE}(s)$, y la **EEPE** (*effective expected positive exposure*) es el promedio en el tiempo de la EE efectiva durante el primer año (o hasta el vencimiento, si es antes).

La EE responde «¿cuánto me deberían, en promedio, si la contraparte falla en $t$?» y la PFE, «¿cuánto me podrían deber en un caso malo?». La PFE se usa para los **límites** por contraparte; la EE, para poner precio y para el capital. La EE efectiva evita que la exposición parezca bajar solo porque unas operaciones vencen pronto y después se renuevan.

*Diagrama: **La EE y la PFE en una fecha.** Los escenarios con $V<0$ suman cero a la EE. La PFE mira la cola derecha.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-3))

Cuando $V(t)$ es normal hay fórmulas cerradas, que sirven de referencia para cualquier simulación.

**Proposición 14.5** (exposición de un valor normal). Si $V\sim N(\mu,s^2)$ con $s>0$, entonces

$$
E[V^+]=\mu\,\Phi\!\Bigl(\frac{\mu}{s}\Bigr)+s\,\phi\!\Bigl(\frac{\mu}{s}\Bigr),\qquad
\mathrm{PFE}_q=\max(\mu+s\,z_q,\,0),\tag{14.2}
$$

donde $z_q=\Phi^{-1}(q)$.

**Demostración · [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal).** Sea $V=\mu+sZ$ con $Z$ normal estándar y $a=\mu/s$. Entonces $V>0$ si y solo si $Z>-a$, y

$$
E[V^+]=\int_{-a}^{\infty}(\mu+sz)\phi(z)\,dz=\mu\,P(Z>-a)+s\int_{-a}^{\infty}z\,\phi(z)\,dz .
$$

Como $\phi'(z)=-z\phi(z)$, la última integral vale $\phi(-a)=\phi(a)$, y $P(Z>-a)=\Phi(a)$. Para la PFE, $x\mapsto x^+$ es creciente y continua, así que el cuantil de $V^+$ es la parte positiva del cuantil de $V$. $\blacksquare$

∎

En particular, con $\mu=0$, $E[V^+]=s/\sqrt{2\pi}\approx0{,}399\,s$: la exposición esperada de un contrato «a la par» es proporcional a la **desviación** de su valor.

*Diagrama: **Del perfil a la EEPE** (valores ficticios). La EE efectiva es el máximo acumulado; la EEPE, su promedio del primer año.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-4))

**Ejemplo 14.6** (la EEPE del swap del banco). La EE simulada del swap en los cuatro primeros trimestres es 0,0398; 0,0593; 0,0765 y 0,0922 M. Es creciente, así que la EE efectiva coincide con ella, y

$$
\mathrm{EEPE}=\tfrac14(0{,}0398+0{,}0593+0{,}0765+0{,}0922)=0{,}0670\text{ M}.
$$

En el **método de modelos internos** (IMM, *internal models method*) de Basilea la exposición al incumplimiento es $\mathrm{EAD}=\alpha\cdot\mathrm{EEPE}$ con $\alpha=1{,}4$: aquí $0{,}0937$ M, menos del 1 % del nocional.

## Perfiles de un swap y de un forward con fórmulas cerradas y por simulación

Un **bono cupón cero** (*zero-coupon bond*) paga 1 en la fecha $T$; su precio hoy es $P(0,T)$ (ver [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/12-duracion-e-inmunizacion.html) para el descuento). En el modelo de Vasicek,

$$
dr_t=\kappa(\theta-r_t)\,dt+\sigma\,dW_t,\tag{14.3}
$$

el precio a plazo $\tau$ tiene forma cerrada (se cita): $P(r,\tau)=\exp\bigl(A(\tau)-B(\tau)r\bigr)$, con $B(\tau)=(1-e^{-\kappa\tau})/\kappa$ y $A(\tau)=(B-\tau)\bigl(\theta-\tfrac{\sigma^2}{2\kappa^2}\bigr)-\tfrac{\sigma^2B^2}{4\kappa}$. La tasa es normal, y el paso de $t$ a $t+\Delta$ se simula sin error de discretización:

$$
r_{t+\Delta}=\theta+(r_t-\theta)e^{-\kappa\Delta}+\sigma\sqrt{\tfrac{1-e^{-2\kappa\Delta}}{2\kappa}}\;Z .\tag{14.4}
$$

El proceso $W_t$ es un [movimiento browniano](https://aaramirez.github.io/mate-procesos-estocasticos/11-movimiento-browniano.html). Este modelo de tasas de 1977 no es el «Vasicek» de la cartera de créditos del [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html), que es otro modelo del mismo autor. En este capítulo se toma como medida de valoración la misma con que se simula.

**Proposición 14.7** (valor del swap). Sea $K$ la tasa fija, $N$ el nocional y $T_1<\dots<T_n$ las fechas de pago anuales. En $t\in[T_{k-1},T_k)$, con $L$ la tasa variable fijada en $T_{k-1}$ para el período en curso, el swap que paga fija vale

$$
V(t)=N\Bigl[(1+L)P(t,T_k)-P(t,T_n)-K\sum_{i=k}^{n}P(t,T_i)\Bigr].\tag{14.5}
$$

Justo después del pago de $T_k$, $V(T_k)=N\bigl[1-P(T_k,T_n)-K\sum_{i=k+1}^nP(T_k,T_i)\bigr]$. La tasa que hace $V(0)=0$ es $K=(1-P(0,T_n))/\sum_iP(0,T_i)$.

**Demostración · [Proposición 14.7](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-swap).** La pata variable paga $L_i=1/P(T_{i-1},T_i)-1$ en $T_i$. Con 1 en $T_{i-1}$ se compra la cantidad $1/P(T_{i-1},T_i)$ de bonos que vencen en $T_i$, que entrega $1+L_i$: se cobra $L_i$ y queda 1 para repetir. Por tanto, después del pago de $T_k$, recibir las variables que faltan vale lo mismo que tener 1 hoy y devolverlo en $T_n$: $1-P(t,T_n)$. Entre dos pagos, el pago en curso $1+L$ (cobro y principal en $T_k$) vale $(1+L)P(t,T_k)$, y de ahí se resta el principal final. La pata fija paga $K$ en cada $T_i$ restante. La resta es [(14.5)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-swap), y $V(0)=0$ da $K$. $\blacksquare$

∎

Con los datos del banco, $P(0,5)=0{,}8197$, $\sum P(0,i)=4{,}4436$ y $K=4{,}0586\,\%$. El perfil sale de simular $r$ en cada trimestre, calcular [(14.5)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-swap) y promediar. Con 100 000 trayectorias queda la tabla de referencia; el laboratorio usa 4 000.

> **Laboratorio interactivo: Perfil de un swap: simula con semilla trayectorias de tasas y mira la EE y la PFE al 97,5 % subir y bajar con los pagos**
>
> Antes de mirar las curvas, **apuesta** en qué momento la exposición esperada es la mayor. Después cambia la volatilidad y la reversión a la media, y pulsa «Otra semilla».
>
> Los puntos verdes solo aparecen con el caso (σ = 1,2 %, κ = 0,30, semilla 2026). Cada trayectoria es una historia posible de las tasas.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-1

El perfil sube, cae de golpe en cada pago y termina en cero. En los pagos, el banco cobra y paga en efectivo el cupón del año, y lo que quedaba por cobrar desaparece del valor. El máximo de la referencia es 0,1165 M en $t=1{,}75$, justo antes del pago del año 2; justo después, en $t=2$, la EE baja a 0,0993 M. En las fechas de pago hay además una fórmula cerrada.

**Teorema 14.8** (exposición del swap en una fecha de pago). Sea $m$ la media y $s^2$ la varianza de $r_{T_k}$. Como el valor de [(14.5)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-swap) justo después del pago es creciente en $r$, hay un único $r^\star$ con $V(r^\star)=0$. Si $c_i=K$ para $i<n$, $c_n=1+K$, $\tau_i=T_i-T_k$ y $A_i=A(\tau_i)$, $B_i=B(\tau_i)$, entonces

$$
\mathrm{EE}(T_k)=N\Bigl[\Phi\!\Bigl(\frac{m-r^\star}{s}\Bigr)-\sum_{i>k}c_i\,e^{A_i-B_im+\frac12B_i^2s^2}\,\Phi\!\Bigl(\frac{m-B_is^2-r^\star}{s}\Bigr)\Bigr].\tag{14.6}
$$

**Demostración · [Teorema 14.8](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-ee-swap).** El valor es $V(r)=N\bigl[1-\sum_{i>k}c_ie^{A_i-B_ir}\bigr]$ con $c_i>0$ y $B_i>0$, así que es creciente en $r$, tiende a $-\infty$ cuando $r\to-\infty$ y a $N$ cuando $r\to\infty$: hay un único cero $r^\star$, y $V^+=V\cdot\mathbf 1\{r>r^\star\}$. Sea $r=m+sZ$ y $a=(r^\star-m)/s$. El término constante da $P(Z>a)=\Phi(-a)$. Para cada exponencial, completando el cuadrado,

$$
E\bigl[e^{-B(m+sZ)}\mathbf 1\{Z>a\}\bigr]=e^{-Bm}\int_a^\infty e^{-Bsz}\phi(z)\,dz=e^{-Bm+\frac12B^2s^2}\int_a^\infty\phi(z+Bs)\,dz,
$$

y la última integral es $\Phi(-a-Bs)$, que es el argumento de la fórmula. $\blacksquare$

∎

**Corolario 14.9** (la exposición descontada es una opción sobre un swap). La exposición descontada esperada $\mathrm{EE}^\ast(T_k)=E[D(T_k)V(T_k)^+]$ es el precio de una **swaption** (*swaption*, opción de entrar en el swap) que vence en $T_k$. Es $P(0,T_k)$ por [(14.6)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-eeswap) con la media $m$ reemplazada por $m-\frac{\sigma^2}{2\kappa^2}(1-e^{-\kappa T_k})^2$.

**Demostración · [Corolario 14.9](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-swaption).** El pago de una swaption pagadora en $T_k$ es $V(T_k)^+$, así que su precio es $E[D(T_k)V(T_k)^+]$. Al cambiar a la medida en que el bono que vence en $T_k$ es el numerario, $E[D(T_k)X]=P(0,T_k)\,E^{T_k}[X]$, y en Vasicek $r_{T_k}$ sigue siendo normal con la misma varianza y la media desplazada que se indica (se cita el cambio de medida). Se aplica el teorema con esa media. $\blacksquare$

∎

**Ejemplo 14.10** (cerrada contra simulación). En $T_2$: $r^\star=3{,}985\,\%$ y $s=1{,}295$ puntos porcentuales. La fórmula da $\mathrm{EE}(2)=0{,}0990$ M y $\mathrm{EE}^\ast(2)=0{,}0899$ M; la simulación, 0,0993 y 0,0903. En $T_4$ salen 0,0515 (simulado 0,0514). La fórmula comprueba el simulador.

¿Por qué la curva del swap sube y luego baja? Hay dos fuerzas opuestas: cuanto más lejos está la fecha, más se han podido mover las tasas; pero quedan menos pagos que valorar.

*Diagrama: **Dos fuerzas.** En un modelo de juguete, la dispersión de la tasa crece como $\sqrt t$, los pagos que faltan bajan en línea recta y el producto de ambos tiene un máximo interior.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-6))

**Proposición 14.11** (la joroba de un swap). Si $V(t)=c\,(T-t)\,\sigma\sqrt t\,Z$ con $Z$ normal estándar y $c>0$, entonces $\mathrm{EE}(t)=c\,\sigma(T-t)\sqrt t/\sqrt{2\pi}$, y es máxima en $t=T/3$.

**Demostración · [Proposición 14.11](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-jorobita).** Por [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal) con $\mu=0$, $\mathrm{EE}(t)=s(t)/\sqrt{2\pi}$ con $s(t)=c\sigma(T-t)\sqrt t$. La derivada de $f(t)=(T-t)\sqrt t=T t^{1/2}-t^{3/2}$ es $f'(t)=\frac{T}{2}t^{-1/2}-\frac32t^{1/2}=\frac{T-3t}{2\sqrt t}$, positiva antes de $T/3$ y negativa después. $\blacksquare$

∎

Con $T=5$ el juguete predice 1,67 años, cerca del 1,75 simulado. En el swap real la tasa además revierte a su media y el pico cae justo antes de un pago.

Para comparar, el banco tiene un **forward** (*forward*, contrato a plazo) de divisas: compra 10 M de euros a plazo a un precio fijado hoy. Si las tasas en ambas monedas son iguales (4 %) y el tipo de cambio $S_t$ es un movimiento browniano geométrico con volatilidad $\sigma_S$ anual, el precio a la par es $S_0$ y $V(t)=N e^{-r(T-t)}(S_t/S_0-1)$ con $S_t/S_0=\exp(-\tfrac12\sigma_S^2t+\sigma_SW_t)$. Con la volatilidad del curso (0,6 % diario por $\sqrt{252}$), $\sigma_S=9{,}52\,\%$.

> **Laboratorio interactivo: Forward frente a swap: compara los dos perfiles de exposición y mira por qué uno crece hasta el vencimiento y el otro no**
>
> **Apuesta antes**: con el mismo nocional y la misma contraparte, ¿cuánto mayor es la exposición del forward? Después cambia la volatilidad del euro y el plazo.
>
> El forward es por 10 M de euros contratado a la par; el swap es el del caso, sin cambios. Los deslizadores solo mueven el forward.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-2

**Proposición 14.12** (perfil de un forward). Con las hipótesis anteriores,

$$
\begin{aligned}
\mathrm{EE}(t)&=N e^{-r(T-t)}\bigl[2\Phi\bigl(\tfrac{\sigma_S\sqrt t}{2}\bigr)-1\bigr],\\
\mathrm{PFE}_q(t)&=Ne^{-r(T-t)}\bigl(e^{-\frac12\sigma_S^2t+\sigma_S\sqrt t\,z_q}-1\bigr)^+,
\end{aligned}\tag{14.7}
$$

y ambas crecen con $t$ para $t\in(0,T]$ (la PFE, si $z_q>\sigma_S\sqrt T$).

**Demostración · [Proposición 14.12](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-forward).** Sea $M=e^{-v^2/2+vZ}$ con $v=\sigma_S\sqrt t$, de media 1. $M>1$ si $Z>v/2$, y $E[M\mathbf 1\{Z>v/2\}]=\int_{v/2}^\infty e^{-v^2/2+vz}\phi(z)\,dz=\int_{v/2}^\infty\phi(z-v)\,dz=\Phi(v/2)$, mientras $P(Z>v/2)=1-\Phi(v/2)$. La resta es $E[(M-1)^+]=2\Phi(v/2)-1$. Multiplicar por el factor de descuento da la EE, y como la función de $M$ es creciente, el cuantil de $V^+$ es el de arriba. Para la monotonía: $e^{-r(T-t)}$ y $2\Phi(\sigma_S\sqrt t/2)-1$ crecen con $t$; en la PFE el exponente $-\frac12v^2+vz_q$ crece con $v$ mientras $v<z_q$. $\blacksquare$

∎

*Diagrama: **Dos formas de perfil.** El forward no tiene pagos intermedios: su riesgo se acumula hasta el final. El swap amortiza a cada pago.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-5))

La EE máxima del forward es 0,848 M, 7,3 veces la del swap, y su PFE al 97,5 % llega a 4,84 M. Dos causas: el euro se mueve más, en términos relativos al valor del contrato, que la curva de tasas sobre un swap (cuyo valor depende de diferencias de puntos porcentuales por unos pocos años), y en el forward no se devuelve nada antes del final.

## Compensación (netting): el máximo de la suma frente a la suma de los máximos

Con la misma contraparte hay muchas operaciones. Si quiebra, ¿se suman sus valores positivos o sus valores netos? Depende de un contrato. La **compensación** (*netting*) es el derecho a tratar todas las operaciones cubiertas como una sola: lo que se debe en unas se descuenta de lo que se cobra en otras. Se pacta en un **acuerdo marco**, como el de [ISDA](https://en.wikipedia.org/wiki/ISDA_Master_Agreement) (**ISDA**, *International Swaps and Derivatives Association*, asociación internacional de swaps y derivados), y el conjunto de operaciones cubierto es un **netting set** (*netting set*).

**Teorema 14.13** (compensar nunca aumenta la exposición). Para valores $V_1,\dots,V_n$,

$$
\Bigl(\sum_{i=1}^nV_i\Bigr)^{+}\le\sum_{i=1}^nV_i^+,\tag{14.8}
$$

con igualdad si y solo si todos los $V_i\ge0$ o todos los $V_i\le0$. En consecuencia, la EE compensada no supera la suma de las EE.

**Demostración · [Teorema 14.13](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-netting).** Como $V_i\le V_i^+$, $\sum V_i\le\sum V_i^+$, y el lado derecho es $\ge0$, así que también acota a la parte positiva. Para la igualdad, escribe $V_i=V_i^+-V_i^-$ con $V_i^-=(-V_i)^+$. Sea $P=\sum V_i^+$ y $M=\sum V_i^-$, ambos $\ge0$. Entonces $(\sum V_i)^+=(P-M)^+$, que vale $P$ solo si $M=0$ o $P=0$: es decir, ningún valor negativo, o ninguno positivo. Para la EE se toman esperanzas en [(14.8)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-netting). $\blacksquare$

∎

Cuánto ayuda depende de la **correlación** entre las operaciones. Si todas suben y bajan juntas y en el mismo sentido, no hay nada que compensar.

> **Laboratorio interactivo: Compensación: agrega operaciones con la misma contraparte y mira la exposición compensada frente a la suma de las brutas según la correlación**
>
> Cada operación tiene un valor normal de media cero. **Apuesta antes** cuánto queda al compensar 10 operaciones sin correlación; luego mueve $n$ y $\rho$, incluida la correlación negativa.
>
> Cada operación tiene un valor normal de media cero y desviación 1. Con ρ negativa el mínimo posible es −1/(n − 1).
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-3

**Proposición 14.14** (la razón de compensación). Si $(V_1,\dots,V_n)$ es normal de media cero, con la misma desviación $s$ y la misma correlación $\rho\ge-1/(n-1)$ entre cada par, la EE compensada dividida por la suma de las EE es

$$
\frac{E\bigl[(\sum V_i)^+\bigr]}{\sum E[V_i^+]}=\sqrt{\frac{1+(n-1)\rho}{n}} .\tag{14.9}
$$

**Demostración · [Proposición 14.14](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-razon).** La suma es normal de media cero y varianza $ns^2+n(n-1)\rho s^2=ns^2(1+(n-1)\rho)$, no negativa por la cota de $\rho$. Por [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal), su EE es $s\sqrt{n(1+(n-1)\rho)}/\sqrt{2\pi}$, y la suma de las EE individuales es $ns/\sqrt{2\pi}$. La razón es la de arriba. $\blacksquare$

∎

Con $\rho=0$ la razón es $1/\sqrt n$: el beneficio crece despacio. Con $\rho$ positiva el límite, para $n$ grande, es $\sqrt\rho$: por muchas operaciones que se agreguen, no baja de ahí.

**Ejemplo 14.15** (dos swaps). El banco contrata además, con la misma contraparte, un swap a 3 años por 6 M en el sentido contrario (cobra fija a 4,0693 %). Al año, la EE del primero es 0,0922 M y la del segundo 0,0368 M: la suma bruta es 0,1290 M, pero la compensada es 0,0554 M, un 43 % de la bruta. En este modelo de un solo factor, los dos valores tienen correlación $-1$ a un año. En la realidad hay varios factores de la curva y la correlación no es perfecta.

*Diagrama: **Bruta frente a compensada al año 1.** La compensación solo existe si el acuerdo la permite en la quiebra.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-7))

## Garantías y período de margen de riesgo

La segunda defensa es el **colateral** o **garantía** (*collateral*): efectivo o títulos que la parte deudora entrega a la otra, según un anexo al acuerdo marco. Los parámetros principales son el **umbral** (*threshold*) $H$, la exposición que se tolera sin pedir nada, y el **importe mínimo de transferencia** (*minimum transfer amount*), que evita mover sumas pequeñas. En una garantía unilateral que protege al banco, si la garantía recibida es $C(t)$,

$$
E_c(t)=\bigl(V(t)-C(t)\bigr)^+ .\tag{14.10}
$$

**Proposición 14.16** (garantía sin desfase). Si la garantía se entrega al instante, $C(t)=(V(t)-H)^+$, entonces $E_c(t)=\min\bigl(V(t)^+,H\bigr)$.

**Demostración · [Proposición 14.16](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-umbral).** Si $V\le H$, $C=0$ (pues $H\ge0$) y $E_c=V^+$, que no supera $H$: es $\min(V^+,H)$. Si $V>H$, $C=V-H$ y $E_c=(V-(V-H))^+=H=\min(V^+,H)$. $\blacksquare$

∎

En la práctica hay desfase. Se piden garantías en fechas fijadas, la contraparte deja de entregarlas antes de declararse en quiebra, y cerrar las posiciones toma tiempo. El **período de margen de riesgo** (MPoR, *margin period of risk*) es el plazo $\delta$ entre la última garantía que se recibió y el momento en que las operaciones se cierran o reemplazan. Entonces $C(t)=(V(t-\delta)-H)^+$.

> **Laboratorio interactivo: Garantías: mueve el umbral y el período de margen y mira el perfil colateralizado**
>
> El swap del caso, con garantías unilaterales a favor del banco. **Apuesta antes**: con umbral cero y 10 días hábiles de margen, ¿qué exposición queda? Luego mueve $H$ y $\delta$.
>
> La contraparte entrega la parte del valor que supere H. El banco recibe la del valor de δ días atrás. Un día hábil es 1/252 de año. Cálculo con 2 000 trayectorias y puntos mensuales.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-4

*Diagrama: **El período de margen.** La garantía refleja el valor de hace $\delta$ días. Lo que se mueva desde entonces queda sin cubrir.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-8))

**Proposición 14.17** (cota con período de margen). Con $C(t)=(V(t-\delta)-H)^+$, se cumple $E_c(t)\le H+\bigl(V(t)-V(t-\delta)\bigr)^+$. Si además $H=0$ y $V(t-\delta)\ge0$, entonces $E_c(t)=(V(t)-V(t-\delta))^+$; y si $V$ es un movimiento browniano de volatilidad $s_V$, $E[(V(t)-V(t-\delta))^+]=s_V\sqrt{\delta}/\sqrt{2\pi}$.

**Demostración · [Proposición 14.17](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-mpor).** Como $C\ge V(t-\delta)-H$, se tiene $V(t)-C(t)\le V(t)-V(t-\delta)+H\le H+(V(t)-V(t-\delta))^+$, y el lado derecho es $\ge0$: acota también a $E_c$. Con $H=0$ y $V(t-\delta)\ge0$, $C=V(t-\delta)$. El incremento del browniano es normal $N(0,s_V^2\delta)$, y [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal) da el último valor. $\blacksquare$

∎

Con $H=0$ la exposición no es cero: es la del movimiento durante el período de margen, que crece como $\sqrt\delta$. En el swap, con 40 000 trayectorias y los 19 trimestres de $t=0{,}25$ a $4{,}75$:

| umbral $H$ | margen $\delta$ (días hábiles) | EE media (M) |
|---|---|---|
| sin garantías | — | 0,0833 |
| 0 | 0 | 0 |
| 0 | 10 | 0,0061 |
| 0 | 40 | 0,0130 |
| 0,05 | 0 | 0,0226 |
| 0,2 | 10 | 0,0599 |

Cuadruplicar $\delta$ de 10 a 40 días multiplica la exposición por 2,1, cerca del $\sqrt4=2$ que predice la raíz. Basilea fija **mínimos** para el MPoR en los capítulos de riesgo de crédito de su marco, que se citan como **CRE** (*credit risk*): 10 días hábiles en operaciones bilaterales con margen diario; con márgenes menos frecuentes, 9 días más el período entre márgenes; y 20 para conjuntos de compensación de más de 5 000 operaciones no compensadas centralmente o con garantías ilíquidas ([CRE52](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/52/inforce/2023-01-01/published/2020-06-05)). Con una **cámara de compensación central** (*central counterparty*, CCP) las reglas son otras.

## El CVA como valor esperado descontado de la pérdida por incumplimiento: CVA ≈ LGD · Σ EE(tᵢ) · PD(tᵢ₋₁, tᵢ)

El **ajuste de valoración por riesgo de crédito** (CVA, *credit valuation adjustment*) es lo que vale hoy la pérdida esperada por el incumplimiento de la contraparte. Se resta del valor libre de riesgo del contrato. Con la contraparte que incumple en el instante $\tau$,

$$
\mathrm{CVA}=E\bigl[\mathrm{LGD}\cdot D(\tau)\,V(\tau)^+\,\mathbf 1\{\tau\le T\}\bigr].\tag{14.11}
$$

**Teorema 14.18** (CVA con exposición e incumplimiento independientes). Si LGD es constante y $\tau$ es independiente del proceso $(V,D)$, con distribución $F(t)=P(\tau\le t)$ y supervivencia $S=1-F$, entonces

$$
\mathrm{CVA}=\mathrm{LGD}\int_{(0,T]}\mathrm{EE}^\ast(t)\,dF(t)\approx \mathrm{LGD}\sum_{i=1}^m\mathrm{EE}^\ast(t_i)\,\bigl[S(t_{i-1})-S(t_i)\bigr],\tag{14.12}
$$

con $\mathrm{EE}^\ast(t)=E[D(t)V(t)^+]$ y una partición $0=t_0<\dots<t_m=T$.

**Demostración · [Teorema 14.18](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-cva).** Condicionando en $\tau=t$, la independencia permite calcular $E[D(t)V(t)^+\mid\tau=t]=E[D(t)V(t)^+]=\mathrm{EE}^\ast(t)$. Integrando sobre la ley de $\tau$, restringida a $(0,T]$, sale la integral (la positividad permite intercambiar el orden, por Tonelli). La suma es su aproximación con la función escalonada que en cada tramo $(t_{i-1},t_i]$ toma el valor $\mathrm{EE}^\ast(t_i)$, pues $\int_{(t_{i-1},t_i]}dF=S(t_{i-1})-S(t_i)$. $\blacksquare$

∎

$\mathrm{PD}(t_{i-1},t_i)=S(t_{i-1})-S(t_i)$ es la probabilidad de incumplir en el tramo (no la condicionada a haber sobrevivido). Con intensidad constante $\lambda$, $S(t)=e^{-\lambda t}$; la [supervivencia y la intensidad](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html) son del cap. 11, donde también se ve cómo sacarlas de un diferencial de crédito. Con el triángulo del crédito, $\lambda\cdot\mathrm{LGD}$ es un diferencial: aquí, 120 puntos básicos (pb) al año.

Con el swap: $\lambda=2\,\%$, $\mathrm{LGD}=60\,\%$, tramos trimestrales y la EE descontada al final de cada uno. El resultado es

$$
\mathrm{CVA}=4\,048{,}51\text{ dólares}.
$$

Es el 0,04 % del nocional, o, como prima anual corriente (dividiendo por la anualidad $\sum_iP(0,i)=4{,}4436$), unos 0,91 pb al año sobre el nocional. Con la EE del inicio del tramo saldría 4 028 y con la media de los extremos, 4 038: la elección pesa poco con 20 tramos. Olvidar el descuento sí pesa: 4 538 dólares.

> **Laboratorio interactivo: CVA: combina el perfil de exposición con una curva de PD de la contraparte y mira el CVA y qué tramo de plazo lo produce**
>
> Arranca en el caso: 4 048,51 dólares. **Apuesta antes**: si la intensidad de la contraparte crece del 1 % al 5 %, ¿qué año produce más CVA? Luego prueba curvas invertidas y propias.
>
> La exposición descontada EE* es la del curso (100 000 trayectorias). Elige tu apuesta para cambiar la curva.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-5

*Diagrama: **Aporte de cada año al CVA** con intensidad plana. El máximo de la exposición, poco antes del año 2, se traslada al aporte.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-9))

El CVA pesa dos cosas en cada fecha: cuánto se debería y con qué probabilidad falla la otra parte. Con una curva de PD invertida (una contraparte en apuros hoy) el riesgo se concentra al principio. Lo que hay aquí es el CVA **unilateral**: solo cuenta el incumplimiento de la contraparte. El del propio banco da el **DVA** (*debit valuation adjustment*), que tiene sentido contable y es polémico: el banco gana cuando su propio crédito empeora.

### Práctica (en la terminal): Simula en Python la exposición de un swap de tasa fija a cinco años y calcula su EE, su PFE y un CVA con intensidad constante

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. Usa `rf.SWAP` para los datos del contrato.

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

1. Guarda este programa como `swap_exposicion.py`.

```
"""Cap. 14: exposición de un swap con tasa corta de Vasicek, EE, PFE y CVA. Uso: python swap_exposicion.py"""
import matplotlib.pyplot as plt
import numpy as np

import rf

S = rf.SWAP
ka, th, sg, r0, noc = S["kappa"], S["theta"], S["sigma"], S["r0"], S["nocional"]
N_TRAY, DT, PASOS = 100_000, 0.25, 20

def bono(r, t):
    """Precio de un bono cupón cero a plazo t con tasa corta r (Vasicek)."""
    b = (1 - np.exp(-ka * t)) / ka
    return np.exp((b - t) * (th - sg**2 / (2 * ka**2)) - sg**2 * b**2 / (4 * ka) - b * r)

K = (1 - bono(r0, 5)) / sum(bono(r0, i) for i in range(1, 6))     # tasa fija par
rng = np.random.default_rng(2026)
r = np.full(N_TRAY, r0)
integral = np.zeros(N_TRAY)                  # para descontar: exp(-integral de r)
L = np.full(N_TRAY, 1 / bono(r0, 1) - 1)     # tasa variable ya fijada del primer año
t, ee, pfe, ee_desc = [0.0], [0.0], [0.0], [0.0]

for i in range(1, PASOS + 1):
    ahora = i * DT
    # paso exacto del proceso de Ornstein-Uhlenbeck
    nueva = th + (r - th) * np.exp(-ka * DT) + sg * np.sqrt((1 - np.exp(-2 * ka * DT)) / (2 * ka)) * rng.standard_normal(N_TRAY)
    integral += (r + nueva) / 2 * DT
    r = nueva
    if i % 4 == 0 and ahora < 5:             # fecha de pago: se fija la variable del año siguiente
        L = 1 / bono(r, 1) - 1
    if ahora < 5:
        nx = i // 4 + 1                      # próximo pago
        V = noc * ((1 + L) * bono(r, nx - ahora) - bono(r, 5 - ahora)
                   - K * sum(bono(r, j - ahora) for j in range(nx, 6)))
    else:
        V = np.zeros(N_TRAY)
    E = np.maximum(V, 0)
    t.append(ahora)
    ee.append(E.mean())
    pfe.append(np.quantile(E, 0.975))
    ee_desc.append((np.exp(-integral) * E).mean())

t, ee, pfe, ee_desc = map(np.array, (t, ee, pfe, ee_desc))
pd_tramo = np.exp(-S["lam"] * t[:-1]) - np.exp(-S["lam"] * t[1:])
cva = S["lgd"] * np.sum(ee_desc[1:] * pd_tramo)

print(f"tasa fija par: {100 * K:.4f} %")
print(f"EE máxima:  {ee.max():.4f} M en t = {t[ee.argmax()]:.2f} años")
print(f"PFE máxima: {pfe.max():.4f} M en t = {t[pfe.argmax()]:.2f} años")
print(f"EE media del primer año (EPE): {ee[1:5].mean():.4f} M")
print(f"CVA: {cva * 1e6:,.2f} dólares")

plt.plot(t, ee, "o-", label="EE")
plt.plot(t, pfe, "s-", label="PFE 97,5 %")
plt.xlabel("años")
plt.ylabel("millones de dólares")
plt.legend()
plt.tight_layout()
plt.savefig("exposicion_swap.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python swap_exposicion.py

# macOS y Linux
python3 swap_exposicion.py
```

**Qué observar:** tasa par 4,0586 %, EE máxima 0,1165 M y PFE máxima 0,5608 M, ambas en $t=1{,}75$, EPE del primer año 0,0670 M y CVA 4 048,51 dólares. Mira en qué año está el pico y cómo cae el perfil en cada pago. Cambia `S["sigma"]` o el número de trayectorias y compara.

El **capital por riesgo de CVA** existe aparte del capital por incumplimiento, porque el precio del CVA cambia antes de que nadie quiebre. El Comité de Basilea señaló en 2011 que, en la crisis de 2007-2009, [cerca de dos tercios](https://www.bis.org/press/p110601.htm) de las pérdidas por riesgo de contraparte fueron ajustes de CVA y solo un tercio incumplimientos reales. Desde 2023 el marco tiene un enfoque básico (**BA-CVA**, *basic approach*), el de partida, y uno estándar (**SA-CVA**, *standardised approach*) que requiere aprobación del supervisor; están en el capítulo **MAR50** (*market risk*, riesgo de mercado) ([MAR50](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/50/inforce/2023-01-01/published/2020-07-08)).

## Riesgo de correlación adversa (wrong-way risk) y el multiplicador α de Basilea

El teorema anterior pide independencia. La **correlación adversa** (WWR, *wrong-way risk*) es lo que pasa cuando la exposición es alta justo cuando la contraparte está más cerca de incumplir. La favorable (*right-way risk*) es lo contrario. Basilea distingue el riesgo **general**, cuando la probabilidad de incumplimiento se correlaciona con factores de mercado, y el **específico**, cuando la propia naturaleza de la operación ata la exposición al incumplimiento de esa contraparte ([CRE50.35 y 50.36](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/50/inforce/2019-12-15/published/2024-07-05)). Un ejemplo del segundo: un banco compra protección contra la quiebra de una empresa a otra del mismo grupo.

Para ver el efecto se ata el instante de incumplimiento al factor de la exposición sin cambiar su distribución. Sea $Z_t=(r_t-E[r_t])/\mathrm{sd}(r_t)$ y $A=-\rho Z_t+\sqrt{1-\rho^2}\,\varepsilon$, con $\varepsilon$ normal estándar independiente. Se toma $\tau\le t$ cuando $A\le\Phi^{-1}(F(t))$, como en la [cópula gaussiana](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html). Con $\rho>0$, una tasa alta (que favorece al banco, que paga fija) adelanta el incumplimiento.

> **Laboratorio interactivo: Correlación adversa: correlaciona la exposición con la PD de la contraparte y mira subir el CVA**
>
> **Apuesta antes**: con correlación 0,5 entre la tasa y el incumplimiento, ¿cuánto cambia el CVA de 4 048,51 dólares, si la PD de cada trimestre es la misma? Luego recorre $\rho$ de $-0{,}9$ a $0{,}9$.
>
> La probabilidad de incumplir en cada trimestre se mueve con la tasa de ese momento, sin cambiar su promedio. La razón CVA(ρ)/CVA(0) se simula con 4 000 trayectorias y se aplica a la cifra del curso.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-6

**Proposición 14.19** (la PD se conserva). Para cada trimestre $(a,b]$ se asigna, dado $Z_b=z$, la probabilidad

$$
p(z)=\Phi\!\Bigl(\frac{\Phi^{-1}(F(b))+\rho z}{\sqrt{1-\rho^2}}\Bigr)-\Phi\!\Bigl(\frac{\Phi^{-1}(F(a))+\rho z}{\sqrt{1-\rho^2}}\Bigr),\tag{14.13}
$$

y entonces $E[p(Z_b)]=F(b)-F(a)$. El CVA es $\mathrm{LGD}\sum_iE\bigl[D(t_i)V(t_i)^+\,p_i(Z_{t_i})\bigr]$.

**Demostración · [Proposición 14.19](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-wwr).** Para una constante $c$, dado $Z=z$, $P(-\rho Z+\sqrt{1-\rho^2}\varepsilon\le c\mid Z=z)=\Phi\bigl((c+\rho z)/\sqrt{1-\rho^2}\bigr)$. Como $-\rho Z+\sqrt{1-\rho^2}\varepsilon$ es normal estándar (varianza $\rho^2+1-\rho^2=1$), al promediar sobre $Z$ se obtiene $\Phi(c)$. Con $c=\Phi^{-1}(F(b))$ y $c=\Phi^{-1}(F(a))$ y restando sale $F(b)-F(a)$. La fórmula del CVA es la de [(14.11)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-cva) condicionada a $Z_{t_i}$ en cada tramo. $\blacksquare$

∎

La cópula se aplica fecha por fecha al factor de ese momento: es una simplificación, no un modelo conjunto de la trayectoria entera. Con 100 000 trayectorias, el CVA pasa de 4 049 dólares ($\rho=0$) a 9 575 con $\rho=0{,}5$ (2,4 veces), a 14 067 con $\rho=0{,}8$ y baja a 802 con $\rho=-0{,}5$.

*Diagrama: **CVA y correlación.** La PD es la misma en toda la curva; solo cambia en qué escenarios cae el incumplimiento.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-10))

Capturar la correlación adversa exactamente, con toda la cartera y todas las contrapartes, es difícil. Basilea usa un atajo: en el método de modelos internos, $\mathrm{EAD}=\alpha\cdot\mathrm{EEPE}$ con $\alpha=1{,}4$. El supervisor puede exigir más (por baja granularidad, exposiciones altas a la correlación adversa general, o fuerte correlación entre los valores de mercado de las contrapartes) y un banco puede estimar el suyo, con un mínimo de 1,2 y aprobación ([CRE53.14 a 53.16](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/53/inforce/2023-01-01/published/2020-06-05)). El método estándar para la exposición, **SA-CCR** (*standardised approach for counterparty credit risk*), usa $\mathrm{EAD}=1{,}4\,(\mathrm{RC}+\mathrm{PFE})$, con **RC** (*replacement cost*, costo de reemplazo) y la PFE de ese método (CRE52).

**Proposición 14.20** (por qué α sería 1). Sea una cartera de $n$ contrapartes con pérdidas $\mathrm{LGD}_i\,E_i\,D_i$, donde dado el factor sistemático $Y$ los pares $(E_i,D_i)$ son independientes entre sí, las exposiciones $E_i$ son independientes de $Y$ y de los $D_i$, $P(D_i=1\mid Y)=p_i(Y)$, y ninguna contraparte pesa más que una fracción $O(1/n)$ del total. Entonces, cuando $n\to\infty$, la pérdida dividida por el total converge a la misma que con exposiciones deterministas $E[E_i]$: el capital calculado con EPE no subestima y $\alpha=1$.

**Demostración · [Proposición 14.20](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-alfa).** Dado $Y$, $L_n=\sum w_iE_iD_i$ con $w_i=O(1/n)$ (suponiendo $E_i$ de varianza acotada). Su media condicional es $\sum w_i\,E[E_i]\,p_i(Y)$, por la independencia de $E_i$ y $D_i$, y su varianza condicional es a lo sumo $\sum w_i^2E[E_i^2]=O(1/n)$. Por la desigualdad de Chebyshev, $L_n$ menos su media condicional tiende a 0 en probabilidad, y esa media es exactamente la pérdida condicional de una cartera de exposiciones $E[E_i]$. $\blacksquare$

∎

Las hipótesis que fallan explican el $\alpha>1$: hay pocas contrapartes grandes, las exposiciones dependen de los mismos factores que los incumplimientos (correlación adversa) y varían a la vez (correlacionadas entre sí).

> **En la práctica.** Los bancos calculan estos perfiles con **motores de exposición** que simulan todos los factores de mercado y revalúan la cartera en cientos de fechas. El proyecto libre [Open Source Risk Engine](https://opensourcerisk.org/) (**ORE**, motor de riesgo de código abierto), construido sobre [QuantLib](https://www.quantlib.org/), lo hace con ficheros de cartera y de mercado; las plataformas comerciales de riesgo de contraparte hacen lo mismo. Las operaciones compensadas en una CCP reducen la exposición bilateral, pero la trasladan a la cámara, que pide márgenes iniciales y de variación.

## Ejercicios

**Ejercicio 14.1** ★☆☆. Un contrato vale hoy, para el banco, $-0{,}3$ M, y en un año $V\sim N(-0{,}3;\,0{,}5^2)$. Calcula la EE y la PFE al 97,5 % a un año.

**Pista.** Usa [(14.2)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-normal) con $\mu/s=-0{,}6$: $\Phi(-0{,}6)=0{,}2743$, $\phi(0{,}6)=0{,}3332$, $z_{0{,}975}=1{,}960$.

**Solución.** $\mathrm{EE}=-0{,}3\cdot0{,}2743+0{,}5\cdot0{,}3332=0{,}0843$ M. $\mathrm{PFE}=-0{,}3+0{,}5\cdot1{,}960=0{,}68$ M. El valor esperado es negativo y la exposición esperada, positiva.

**Ejercicio 14.2** ★☆☆. Tres operaciones valen hoy 0,4, $-0{,}7$ y 0,2 M. ¿Cuál es la exposición con y sin compensación? ¿Y si el signo de la segunda se invierte?

**Pista.** Compara $(\sum V_i)^+$ con $\sum V_i^+$.

**Solución.** Con compensación $(0{,}4-0{,}7+0{,}2)^+=0$; sin ella $0{,}6$ M. Con $+0{,}7$, todos son positivos: $1{,}3$ M en ambos casos (igualdad de [Teorema 14.13](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-netting)).

**Ejercicio 14.3** ★★☆. Con $\mathrm{EE}^\ast$ constante $e$ en $[0,T]$ e intensidad constante $\lambda$, demuestra que $\mathrm{CVA}=\mathrm{LGD}\,e\,(1-e^{-\lambda T})$. Evalúalo con $e=0{,}08$ M, $T=5$ y los datos del banco.

**Pista.** La integral de $dF$ en $(0,T]$ es $F(T)$.

**Solución.** Por [(14.12)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-suma), $\mathrm{CVA}=\mathrm{LGD}\,e\int_0^TdF=\mathrm{LGD}\,e\,F(T)$ con $F(T)=1-e^{-\lambda T}=0{,}0952$. Sale $0{,}6\cdot0{,}08\cdot0{,}0952=0{,}00457$ M, unos 4 570 dólares, del orden del CVA del swap.

**Ejercicio 14.4** ★★☆. En el juguete de [Proposición 14.11](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-jorobita), ¿dónde está el máximo si la amortización es cuadrática, $V=c(T-t)^2\sigma\sqrt t\,Z$?

**Pista.** Deriva $(T-t)^2\sqrt t$.

**Solución.** $f'(t)=(T-t)\bigl[-2\sqrt t+\frac{T-t}{2\sqrt t}\bigr]=(T-t)\frac{T-5t}{2\sqrt t}$, que se anula en $t=T/5$ dentro de $(0,T)$: cuanto antes se amortiza, antes llega el pico.

**Ejercicio 14.5** ★★☆. Demuestra que, con un importe mínimo de transferencia $M$ y sin desfase, si la garantía que se entrega es $C=(V-H)^+$ cuando ese exceso supera $M$ y $C=0$ si no, entonces $E_c\le H+M$.

**Pista.** Distingue si $(V-H)^+>M$.

**Solución.** Si $(V-H)^+>M$, se entrega todo y $E_c=\min(V^+,H)\le H$ por [Proposición 14.16](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-umbral). Si no, $C=0$ y $E_c=V^+$ con $V-H\le M$, es decir, $V\le H+M$: $E_c\le H+M$.

**Ejercicio 14.6** ★★★. Demuestra que si la exposición descontada es independiente de $\tau$ y $\mathrm{EE}^\ast$ es creciente, la suma con $\mathrm{EE}^\ast(t_i)$ (al final del tramo) sobrestima el CVA y la del inicio lo subestima.

**Pista.** En cada tramo compara $\mathrm{EE}^\ast(t)$ con sus extremos e integra contra $dF$.

**Solución.** Si es creciente, $\mathrm{EE}^\ast(t_{i-1})\le\mathrm{EE}^\ast(t)\le\mathrm{EE}^\ast(t_i)$ en $(t_{i-1},t_i]$. Integrando contra $dF\ge0$ y sumando, la integral queda entre las dos sumas. En el swap la EE no es monótona, y por eso las dos cifras (4 048 y 4 028) no acotan el valor exacto.

**Ejercicio 14.7** ★★★. Sean $(Z,W)$ normales estándar con correlación $\rho$ y $g$ una función creciente y derivable. Demuestra que $E[g(Z)\,\mathbf 1\{W\ge-c\}]$ crece con $\rho$, y explica qué dice sobre el CVA acumulado hasta $b$ cuando la exposición crece con el factor.

**Pista.** Usa la identidad de Price (se cita): $\frac{\partial}{\partial\rho}E[g(Z)h(W)]=E[g'(Z)h'(W)]$.

**Solución.** La identidad, con $h(w)=\mathbf 1\{w\ge-c\}$ (su derivada es la masa puntual en $-c$), da $\frac{\partial}{\partial\rho}E[g(Z)h(W)]=\phi(-c)\,E[g'(Z)\mid W=-c]\ge0$ porque $g'\ge0$. Con $W=-A$ y $c=\Phi^{-1}(F(b))$, $\{W\ge-c\}=\{\tau\le b\}$: si $g(z)=E[D\,V^+\mid Z=z]$ crece, la exposición esperada en los escenarios con incumplimiento hasta $b$ crece con $\rho$. Para un tramo $(a,b]$ es una resta de dos términos así y la monotonía no está garantizada.

## Con la IA

### Prompt para la IA: Revisa mi perfil de exposición

```
Te describo un contrato (tipo, nocional, plazo, pagos, factor de riesgo, contraparte, garantías) y el perfil de EE y PFE que obtuve. Hazme de validador: pregúntame, de a una, por los supuestos (medida de probabilidad, pagos intermedios, compensación, período de margen, descuento, dependencia entre exposición e incumplimiento) y dime qué prueba de sentido harías. No inventes cifras.
```

## La idea clave

La exposición de un derivado es $E(t)=V(t)^+$, un proceso estocástico cuyos resúmenes son la EE, la PFE y la EEPE. En un swap sube y baja con la dispersión de la tasa y los pagos que quedan; en un forward crece hasta el final. La compensación nunca aumenta la exposición, las garantías dejan la del período de margen, y el CVA es la integral de la EE descontada contra la probabilidad de incumplir, salvo que la exposición y el incumplimiento vayan juntos: la correlación adversa lo multiplica.

*En un derivado, lo que se puede perder no es un número sino un proceso, y el riesgo es su parte positiva.*

## Pruébate

### Pruébate

- **¿Por qué la exposición no puede ser negativa?**
  Respuesta: Porque si el contrato vale en contra del banco y la contraparte quiebra, el banco igual debe pagarlo: no gana nada.
- **¿Para qué sirve la PFE y para qué la EE?**
  Respuesta: La PFE, para límites; la EE, para precio (CVA) y capital.
- **¿Qué distingue la EEPE de la EPE?**
  Respuesta: La EEPE usa la EE efectiva (máximo acumulado) en el primer año.
- **¿Cuándo no ayuda la compensación?**
  Respuesta: Cuando todas las operaciones tienen el mismo signo, o no hay acuerdo que la haga exigible en quiebra.
- **¿Qué exposición queda con umbral cero y margen de 10 días?**
  Respuesta: La del movimiento del valor durante esos 10 días.
- **¿Qué supone $\mathrm{CVA}=\mathrm{LGD}\sum\mathrm{EE}^\ast\cdot\mathrm{PD}$?**
  Respuesta: LGD constante e independencia entre exposición e incumplimiento.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el margen inicial y en qué se diferencia del margen de variación?
   Pista: busca «initial margin variation margin uncleared derivatives».
2. ¿Qué es el FVA, el ajuste por el costo de fondeo, y por qué generó debate?
   Pista: busca «funding valuation adjustment debate».
3. ¿Qué es una cláusula de cierre anticipado por cambio de calificación y qué riesgo crea para la contraparte que rebaja?
   Pista: busca «rating trigger collateral».
4. ¿Cómo se calcula la exposición futura con menos simulaciones usando regresión (least squares Monte Carlo)?
   Pista: busca «American Monte Carlo exposure».
5. ¿Qué pasa con las operaciones de un banco si quiebra una cámara de compensación central?
   Pista: busca «CCP default waterfall».

## Para saber más

### Para saber más

- [Comité de Basilea: CRE53, método de modelos internos para el riesgo de contraparte](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/53/inforce/2023-01-01/published/2020-06-05) · EE efectiva, EEPE y el multiplicador α
- [Comité de Basilea: CRE52, método estándar SA-CCR](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/52/inforce/2023-01-01/published/2020-06-05) · la exposición al incumplimiento sin modelo propio y los mínimos del período de margen
- [Comité de Basilea: MAR50, capital por riesgo de CVA](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/50/inforce/2023-01-01/published/2020-07-08) · los enfoques básico y estándar
- [Credit valuation adjustment (Wikipedia)](https://en.wikipedia.org/wiki/Credit_valuation_adjustment) · definición y fórmulas, en inglés
- [Vasicek model (Wikipedia)](https://en.wikipedia.org/wiki/Vasicek_model) · el proceso de la tasa corta y el precio del bono
- [Jamshidian's trick (Wikipedia)](https://en.wikipedia.org/wiki/Jamshidian%27s_trick) · cómo descomponer una swaption en opciones sobre bonos
- [Open Source Risk Engine](https://opensourcerisk.org/) · motor libre de exposición y de ajustes de valoración como el CVA (la familia XVA, X-value adjustments)
