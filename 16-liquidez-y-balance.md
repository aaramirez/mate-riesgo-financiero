---
titulo: "Riesgo de liquidez y de tasa en el balance: brechas, duración y valor económico"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 16 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Riesgo de liquidez y de tasa en el balance: brechas, duración y valor económico

*Ganar dinero no basta para tener caja, y el margen del año no dice cuánto vale el banco. El balance de Banco Ejemplo, de 2 000 millones de dólares, sirve para las dos preguntas: en qué banda de tiempo puede faltar el efectivo, qué supuesto sobre los depositantes lo decide y cómo un cambio de la curva de tasas toca el margen y el valor económico.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores midieron cuánto puede perder el banco en la mesa, en la cartera de créditos o por un fallo operativo. Este mira el balance entero con dos preguntas. **¿Hay caja cuando hace falta?** Es el **riesgo de liquidez** (*liquidity risk*). **¿Qué pasa si cambian las tasas de interés?** Es el **riesgo de tasa en la cartera bancaria** (IRRBB, *interest rate risk in the banking book*): la que se mantiene para cobrar y pagar, no para negociar.

**Observación 16.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares (M) de activos. **Fausto Arismendi**, su director de riesgos, pide saber cuánto aguanta la caja y qué hace un cambio de tasas; **Nieves Landaeta** dirige la mesa de tesorería. Sus cifras son simuladas y están en [`rf.py`](https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py).

El balance, con su vencimiento contractual, es este:

| activos | M | pasivos y patrimonio | M |
|---|---|---|---|
| caja y reservas | 150 | depósitos a la vista | 800 |
| títulos del Estado | 250 | depósitos a plazo | 700 |
| créditos (empresas 500, consumo 400, hipotecas 600) | 1 500 | mayorista y bonos | 300 |
| otros activos | 100 | patrimonio | 200 |

> **Imagínalo así.** Una familia puede tener una casa que vale mucho más que sus deudas y no llegar a fin de mes, porque la casa no se convierte en dinero el día que vence el recibo. Y puede llegar holgada a fin de mes mientras la casa cambia de valor porque se movieron las tasas hipotecarias. Caja y valor son dos relojes.

## Brechas de liquidez por bandas: flujos contractuales, supuestos de comportamiento y el horizonte de supervivencia

**Definición 16.2** (brecha de liquidez y horizonte de supervivencia). Se divide el tiempo en bandas $j=1,\dots,J$. La **brecha de liquidez** (*liquidity gap*) de la banda es

$$
g_j=\text{entradas de caja}_j-\text{salidas de caja}_j ,
$$

y la **brecha acumulada** es $G_j=\sum_{i\le j}g_i$. El **horizonte de supervivencia** (*survival horizon*) es la primera banda $\tau$ con $G_\tau<0$; si no hay ninguna, se dice que el banco sobrevive todo el período mirado.

Las entradas incluyen la caja inicial, que se cuenta en la primera banda, lo que se venda de los títulos y el capital que devuelven los créditos; las salidas, los depósitos y la deuda que vencen. Se usan solo flujos de principal: los intereses se dejan fuera.

**Observación 16.3** (reprecio no es vencimiento). Un crédito a cinco años con tasa que se ajusta cada trimestre **vence** en cinco años y **se reprecia** en tres meses. La liquidez mira el primer reloj; el margen y el valor, el segundo. En `rf.py` son dos tablas: `VENCIMIENTOS`, por banda de liquidez, y `BALANCE`, por banda de reprecio.

*Diagrama: **Dos relojes para los mismos créditos.** Arriba, en qué banda cambia la tasa de los créditos a empresas; abajo, en qué banda vuelve el capital de todos los créditos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-1))

Lo que complica la brecha es que muchos saldos **no tienen fecha cierta**. Un depósito a la vista puede irse mañana según el contrato, pero la mayoría se queda años. Por eso el cálculo tiene dos capas: el **flujo contractual** y los **supuestos de comportamiento** (*behavioural assumptions*), que dicen qué pasará de verdad. El banco usa tres vistas de sus depósitos a la vista: la contractual (todo sale el primer día), una de calma y una de corrida.

*Diagrama: **De los saldos al horizonte de supervivencia.** El paso de comportamiento es el que se discute.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-2))

> **Laboratorio interactivo: Brechas de liquidez: mueve la corrida, la renovación de créditos y de depósitos a plazo y mira dónde se acaba la caja**
>
> Arranca en calma renovando la mitad de los créditos que vencen: la caja se acaba entre 1 y 3 meses. Prueba cuánto hay que frenar esa renovación para ganar tiempo. **Apuesta antes**: si la corrida llega a su tamaño de diseño (intensidad 1), ¿en qué banda se acaba la caja? Compruébalo, vuelve a frenar la renovación y mira la vista contractual.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-1

Con las cifras del banco, y sin renovar ningún crédito que vence, las tres vistas dan:

| acumulada (M) | 1 día | 2-7 días | 8-30 días | 1-3 meses | 3-6 meses | 6-12 meses | >1 año |
|---|---|---|---|---|---|---|---|
| contractual | −657 | −610 | −530 | −580 | −630 | −630 | 100 |
| calma | 133 | 160 | 200 | 110 | 30 | 0 | 100 |
| corrida | 63 | −30 | −70 | −210 | −320 | −370 | 100 |

*Diagrama: **Las tres vistas acumuladas, sin renovar créditos.** La misma cartera sobrevive más de un año o menos de una semana según lo que se suponga de los depositantes.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-3))

**Proposición 16.4** (supuestos más severos no alargan el horizonte). Sean dos juegos de flujos con brechas $g_j$ y $g'_j$ tales que $G'_j\le G_j$ en todas las bandas. Entonces el horizonte de supervivencia $\tau'$ no es posterior a $\tau$.

**Demostración · [Proposición 16.4](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-horizonte).** Si $\tau$ existe, $G_\tau<0$, luego $G'_\tau\le G_\tau<0$: la primera banda con $G'<0$ es, a lo sumo, $\tau$. Si $\tau$ no existe, no hay nada que probar. $\blacksquare$

∎

Fíjate en la hipótesis: se compara la **acumulada**, no banda por banda. Mover una salida de una banda lejana a una cercana baja $G$ en las bandas intermedias sin cambiar el total, y eso basta para acortar el horizonte.

Ante $G_\tau<0$ el banco tiene tres palancas: más activos líquidos, plazos de financiación más largos o menos créditos nuevos. La corrida es un **escenario de estrés** y no tiene una probabilidad asignada.

## Depósitos sin vencimiento: modelos de decaimiento y de núcleo estable

Los **depósitos sin vencimiento** (NMD, *non-maturity deposits*) son la mayor partida del pasivo y la que menos dice su contrato. El modelo habitual parte el saldo en dos.

**Definición 16.5** (núcleo estable y decaimiento). De un saldo $S_0$, una fracción $1-c$ es **volátil** y sale de inmediato; la fracción $c$ es el **núcleo estable** (*core deposits*) y se va reduciendo según $S(t)=c\,S_0\,e^{-kt}$, con **tasa de decaimiento** (*decay rate*) $k>0$. El saldo que sale entre $t$ y $t+dt$ es $kcS_0e^{-kt}dt$.

En la tabla de reprecio del banco, 120 de los 800 M salen en el primer mes y el núcleo de 680 se reparte hasta los 5 años, con un plazo medio de 2,71 años. Con $c=0{,}85$ y $k=0{,}37$ (es decir, $1/k\approx 2{,}7$ años) el modelo reproduce esas dos cifras. En la práctica $k$ se estima con el historial: la regresión de $\ln S(t)$ contra $t$ da una recta de pendiente $-k$, siempre que las tasas no hayan cambiado mucho en la ventana.

> **Laboratorio interactivo: Depósitos estables: mueve el núcleo y la tasa de decaimiento y mira las bandas y la duración del pasivo**
>
> Arranca en la tabla del banco, con un plazo medio de reprecio de 2,31 años. **Apuesta antes**: si $k$ pasa de 0,37 a 0,74 (los depositantes se van el doble de rápido), ¿el valor presente de lo que el banco les debe baja, queda igual o sube? Mira también cuándo se pasan los topes de Basilea.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-2

**Teorema 16.6** (valor y duración de un depósito que decae). Si el depósito no paga interés y se descuenta a la tasa continua $y>0$, su valor presente (**PV**, *present value*) por unidad de saldo y su duración son

$$
\begin{gathered}\frac{PV}{S_0}=1-c+\frac{ck}{k+y},\\ D=\frac{ck/(k+y)^2}{1-c+ck/(k+y)} .\end{gathered}\tag{16.1}
$$

La duración crece con $c$ y, si $k\ge y$, decrece con $k$.

**Demostración · [Teorema 16.6](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-decaimiento).** El flujo volátil vale $1-c$ (plazo cero). El núcleo vale $\int_0^\infty kce^{-kt}e^{-yt}dt=ck/(k+y)$. La duración es el plazo medio ponderado por valor presente: el numerador es $\int_0^\infty t\,kc\,e^{-(k+y)t}dt=ck/(k+y)^2$ y el denominador, $PV/S_0$. Simplificando,

$$
D=\frac{ck}{(k+y)(k+y-cy)} .
$$

Al crecer $c$ el numerador sube y el factor $k+y-cy$ baja, así que $D$ crece. Para $k$,

$$
\frac{\partial\ln D}{\partial k}=\frac1k-\frac1{k+y}-\frac1{k+y-cy}\le\frac1k-\frac{2}{k+y}=\frac{y-k}{k(k+y)},
$$

porque $k+y-cy\le k+y$. El lado derecho es $\le0$ si $k\ge y$. $\blacksquare$

∎

*Diagrama: **El núcleo que decae.** Los puntos son la tabla del banco; las curvas, el modelo con dos velocidades.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-4))

Con $c=0{,}85$, $k=0{,}37$ e $y=4\,\%$, $D=2{,}04$ años y $PV=0{,}917$ por unidad: la diferencia con 1 es el **valor de la franquicia** (*franchise value*) de tener un fondeo barato que no se va. El supervisor limita estos supuestos. El [método estandarizado del Comité de Basilea](https://www.bis.org/committees/bcbs/basel-framework/standard/srp/31/inforce/2026-01-01/published/2024-07-16) fija, por tipo de depósito, un máximo para la fracción de núcleo y para su plazo medio: 90 % y 5 años en depósitos minoristas transaccionales, 70 % y 4,5 años en minoristas no transaccionales y 50 % y 4 años en mayoristas. Los 85 % del banco caben solo si son transaccionales.

## Brechas de reprecio y la sensibilidad del margen financiero (NII) a un choque de tasas

El **margen financiero** (NII, *net interest income*) es lo que el banco cobra de intereses menos lo que paga. El **valor económico del patrimonio** (EVE, *economic value of equity*) es el valor presente de los activos menos el de los pasivos: cuánto vale hoy todo el balance. Son dos miradas sobre el mismo cambio de tasas, con horizontes distintos.

**Definición 16.7** (brecha de reprecio, NII y EVE). Sea $g_j$ la **brecha de reprecio** (*repricing gap*) de la banda $j$, activos menos pasivos que cambian de tasa en ella, y $t_j$ el punto medio de la banda en años. En el curso, el saldo de cada banda es su valor presente hoy y su flujo cae en $t_j$. Un **choque** $\delta(t)$ suma $\delta(t_j)$ a la tasa cero de la banda. Con un balance constante (cada saldo que vence se renueva), los cambios son

$$
\begin{gathered}\Delta\mathrm{NII}=\sum_j g_j\,\delta(t_j)\,(1-t_j)^+,\\ \Delta\mathrm{EVE}=\sum_j g_j\bigl(e^{-\delta(t_j)\,t_j}-1\bigr).\end{gathered}\tag{16.2}
$$

*Diagrama: **Un balance, un choque y dos cálculos.** El NII mira 12 meses; el EVE, todos los flujos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-5))

La brecha del banco, en M, es:

| banda | ≤1 m | 1-3 m | 3-12 m | 1-2 a | 2-3 a | 3-5 a | 5-10 a | >10 a |
|---|---|---|---|---|---|---|---|---|
| $g_j$ | 135 | 60 | −195 | −30 | −10 | −220 | 240 | 120 |
| acumulada | 135 | 195 | 0 | −30 | −40 | −260 | −20 | 100 |

> **Laboratorio interactivo: NII frente a EVE: sube o baja la curva y mira qué le pasa al margen y al valor**
>
> Arranca sin choque. **Apuesta antes**: con una subida paralela de 200 puntos básicos (pb), ¿qué pasa con el margen de los próximos 12 meses y con el valor económico? Prueba después otros tamaños y el signo contrario; cada punto queda dibujado.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-3

**Proposición 16.8** (de dónde salen las dos fórmulas). Con balance constante y la convención de [Definición 16.7](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-reprecio), las expresiones [(16.2)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-nii-eve) son el cambio de los intereses de los próximos 12 meses y el cambio del valor presente.

**Demostración · [Proposición 16.8](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-formulas).** Para el margen, con balance constante, el saldo $g_j$ gana la tasa vieja hasta $t_j$ y la tasa nueva durante lo que queda del año, $1-t_j$ si $t_j<1$, y nada si $t_j\ge1$. Su interés cambia en $g_j\,\delta(t_j)(1-t_j)^+$; los pasivos restan con el mismo argumento, y sumar da el cambio total. La segunda: el saldo $g_j$ es $CF_je^{-y_jt_j}$, con $CF_j$ su flujo en $t_j$ e $y_j$ la tasa base. Con la tasa $y_j+\delta(t_j)$ pasa a valer $g_je^{-\delta(t_j)t_j}$. $\blacksquare$

∎

Con $+200$ pb paralelos, $\Delta\mathrm{NII}=+2{,}13$ M y $\Delta\mathrm{EVE}=-44{,}13$ M, el 24,5 % del capital de nivel 1 ordinario, **CET1** (*Common Equity Tier 1*), de 180 M. La razón está en los pesos: el margen solo recibe las bandas de menos de un año, que suman 0; pero por los pesos $(1-t_j)$ la suma ponderada es $+106{,}3$. El valor recibe todas, con peso casi $t_j$, y las bandas largas positivas dominan.

*Diagrama: **Qué banda mueve qué.** Arriba, la brecha; abajo, lo que cada banda aporta a los dos cambios.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-6))

**Proposición 16.9** (cuándo se mueven en sentidos opuestos). Para un choque paralelo pequeño $\delta$, $\Delta\mathrm{NII}$ y $\Delta\mathrm{EVE}$ tienen signos opuestos si y solo si $AB>0$, donde $A=\sum_jg_j(1-t_j)^+$ y $B=\sum_jg_jt_j$ se suponen los dos distintos de cero.

**Demostración · [Proposición 16.9](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-signos).** Por [(16.2)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-nii-eve), $\Delta\mathrm{NII}=\delta A$ exactamente. Además $\Delta\mathrm{EVE}(0)=0$ y su derivada en $\delta=0$ es $-\sum_jg_jt_j=-B$, de modo que $\Delta\mathrm{EVE}=-\delta B+o(\delta)$. El producto es $-\delta^2AB+o(\delta^2)$, negativo para $\delta$ pequeño si $AB>0$ y positivo si $AB<0$. $\blacksquare$

∎

En el banco, $A=106{,}3$ y $B=2\,543{,}7$, los dos positivos. Nota que las tasas de los depósitos a la vista no suben en la misma medida que el mercado: la fracción que se traslada se llama **beta de depósitos** (*deposit beta*) y, si es menor que 1, mejora el margen. La tabla ya la incorpora al repartir el núcleo hasta los 5 años.

## Duración y convexidad del balance: la brecha de duración del patrimonio (la duración de un bono está en Matemática financiera)

La **duración** (*duration*) de un flujo de caja es su plazo medio ponderado por valor presente, y la **convexidad** (*convexity*), el promedio de los plazos al cuadrado; ambas se usan aquí con descuento continuo. La duración de un bono y la inmunización están en [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/12-duracion-e-inmunizacion.html). Aquí se aplican al balance completo.

**Definición 16.10** (brecha de duración). Sean $A$ y $L$ los valores presentes de los activos y pasivos sensibles a la tasa, $D_A,D_L$ sus duraciones y $C_A,C_L$ sus convexidades. La **brecha de duración** (*duration gap*) sobre los activos es $(D_A A-D_L L)/A_{\text{total}}$, y $E=A-L$ es el patrimonio sensible.

En el banco: $A=1\,900$, $L=1\,800$, $D_A=2{,}89$, $D_L=1{,}64$, $C_A=24{,}05$ y $C_L=4{,}96$. Sobre los 2 000 M de activos totales, la brecha de duración es 1,27 años.

> **Laboratorio interactivo: Brecha de duración: cambia las duraciones de activos y pasivos y mira el patrimonio ante +200 pb**
>
> Arranca en las duraciones del balance. **Apuesta antes**: si igualas $D_L$ a $D_A$, ¿el patrimonio queda protegido ante +200 pb? Comprueba con el botón y busca después qué $D_L$ deja el cambio en cero.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-4

**Teorema 16.11** (cambio del valor económico por duración y convexidad). Para un choque paralelo $\delta$, con $K_1=D_AA-D_LL$ y $K_2=C_AA-C_LL$,

$$
\begin{gathered}\Delta\mathrm{EVE}=-K_1\,\delta+\tfrac12K_2\,\delta^2+R_3,\\ |R_3|\le\frac{|\delta|^3}{6}\sum_j|g_j|\,t_j^3e^{|\delta|t_j}.\end{gathered}\tag{16.3}
$$

**Demostración · [Teorema 16.11](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-duracion).** $f(\delta)=\Delta\mathrm{EVE}=\sum_jg_j(e^{-\delta t_j}-1)$ es infinitamente derivable, con $f(0)=0$, $f'(0)=-\sum_jg_jt_j$ y $f''(0)=\sum_jg_jt_j^2$. Como $g_j$ es activos menos pasivos de la banda, la primera suma es $D_AA-D_LL=K_1$ y la segunda, $K_2$. El teorema de Taylor con resto de Lagrange da [(16.3)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-taylor) con $R_3=\tfrac{\delta^3}{6}f'''(\xi)$ para un $\xi$ entre 0 y $\delta$, y $f'''(\xi)=-\sum_jg_jt_j^3e^{-\xi t_j}$, cuyo valor absoluto no pasa de $\sum|g_j|t_j^3e^{|\delta|t_j}$. $\blacksquare$

∎

**Corolario 16.12** (inmunizar no es igualar duraciones). El patrimonio es insensible en primer orden si $K_1=0$, es decir, si $D_L=D_A\,A/L$. La **duración del patrimonio** es $D_E=K_1/E$.

**Demostración · [Corolario 16.12](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-inmunizacion).** $K_1=D_AA-D_LL=0$ equivale a $D_L=D_AA/L$. Como $\Delta E/E\approx-K_1\delta/E$, la duración de $E$ es $K_1/E$. $\blacksquare$

∎

Con las cifras del banco, $K_1=2\,544$ y $D_E=25{,}4$ años: un patrimonio de 100 M sensibles se comporta como un bono cupón cero a 25 años. Se inmuniza con $D_L=3{,}06$, no con 2,89. A $+200$ pb la recta da $-50{,}87$ M y la parábola $-43{,}52$; el valor exacto, $-44{,}13$.

*Diagrama: **Recta, parábola y exacto.** La convexidad corrige la recta: en este balance la curva es convexa porque los activos son más largos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-7))

## Sensibilidad del valor económico del patrimonio (EVE) ante choques paralelos y no paralelos de la curva

La curva no sube siempre por igual en todos los plazos. El [estándar de Basilea sobre IRRBB](https://www.bis.org/bcbs/publ/d368.htm) (2016) pide seis escenarios para el EVE. Con $S$ el choque de corto plazo, $L_o$ el de largo y $t$ el plazo en años,

$$
\begin{gathered}\delta_{\text{corto}}(t)=S\,e^{-t/4},\\ \delta_{\text{largo}}(t)=L_o\,(1-e^{-t/4}),\end{gathered}\tag{16.4}
$$

son paralelo al alza y a la baja ($\pm P$), corto al alza y a la baja ($\pm\delta_{\text{corto}}$), **empinamiento** (*steepener*), $-0{,}65|\delta_{\text{corto}}|+0{,}9|\delta_{\text{largo}}|$, y **aplanamiento** (*flattener*), $0{,}8|\delta_{\text{corto}}|-0{,}6|\delta_{\text{largo}}|$. El curso usa los tamaños vigentes para el dólar: $P=200$, $S=300$ y $L_o=225$ pb.

**Observación 16.13** (los tamaños cambian). El Comité [recalibró los choques](https://www.bis.org/bcbs/publ/d578.htm) en julio de 2024, con aplicación desde el 1 de enero de 2026. Para el dólar, la calibración anterior era 200, 300 y 150 pb; la vigente es 200, 300 y **225** pb. El lab de abajo deja comparar las dos.

El supervisor marca un banco como **atípico** (*outlier*) si el peor de los seis escenarios hace perder más del 15 % de su capital de nivel 1. Este curso lo compara con el CET1 (180 M, umbral de 27 M), que no supera al capital de nivel 1: el criterio queda del lado prudente.

> **Laboratorio interactivo: Choques de curva: aplica los seis escenarios regulatorios y mira cuál es el peor para el banco**
>
> Antes de aplicarlos solo se ven las formas de los choques. **Apuesta** cuál hace más daño al valor y cuál al margen, aplica los seis y compáralos después con la calibración anterior (choque largo de 150 pb).
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-5

*Diagrama: **Los seis escenarios y su efecto.** Arriba, la forma de cada choque; abajo, el cambio del EVE (barras) y del NII (cifra).* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-8))

| escenario | ΔEVE (M) | % del CET1 | ΔNII (M) |
|---|---|---|---|
| paralelo al alza | −44,13 | 24,5 | +2,13 |
| paralelo a la baja | +58,93 | — | −2,13 |
| empinamiento | −51,20 | 28,4 | −2,36 |
| aplanamiento | +42,23 | — | +2,82 |
| corto al alza | +4,05 | — | +3,40 |
| corto a la baja | −4,28 | 2,4 | −3,40 |

El peor para el valor es el **empinamiento**: −51,20 M, el 28,4 % del CET1. Para el margen, el peor es el corto a la baja.

¿Por qué el empinamiento hace más daño que el paralelo, si en ninguna banda sube 200 pb? Porque importa **dónde** sube. En las bandas de más de 5 años, con brecha positiva, sube algo menos que el paralelo (141 y 193 pb) y aun así pierde 54,35 M, frente a 64,53. Pero en la banda de 3 a 5 años, con brecha de −220 M, sube solo 56 pb: la ganancia que compensaba la pérdida cae de 16,91 a 4,90 M. Y en los plazos de menos de 3 años las tasas bajan, y lo que aportan esas bandas pasa de +3,49 a −1,75 M. Con la calibración anterior ($L_o=150$) la parte larga subía menos, el empinamiento daba −36,41 M y el peor era el paralelo: la calibración decide cuál manda.

**Proposición 16.14** (los escenarios se combinan en primer orden). Para choques pequeños, $\Delta\mathrm{EVE}\approx-\sum_jg_jt_j\,\delta(t_j)$, lineal en $\delta$. En particular, el efecto del empinamiento es $-0{,}65$ veces el del corto al alza más $0{,}9$ veces el del largo al alza, hasta términos de segundo orden.

**Demostración · [Proposición 16.14](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-linealidad).** $\Delta\mathrm{EVE}(\delta)=\sum_jg_j(e^{-\delta_jt_j}-1)$, con $\delta_j=\delta(t_j)$. Cada término es $-\delta_jt_j+O(\delta_j^2t_j^2)$, de modo que la suma es lineal salvo un resto cuadrático. El empinamiento es la combinación $-0{,}65\,\delta_{\text{corto}}+0{,}9\,\delta_{\text{largo}}$, y la parte lineal respeta la combinación. $\blacksquare$

∎

### Práctica (en la terminal): NII y EVE del Banco Ejemplo con la curva del Tesoro de EE. UU.

Calcula los dos cambios ante +200 pb con la curva publicada del año. Trabaja en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

```
# Windows (PowerShell)
cd $HOME\rfin
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
```

1. Guarda este programa como `balance_tasas.py`.

```
"""Cap. 16: NII y EVE del Banco Ejemplo ante +200 pb con la curva del Tesoro de EE. UU."""
import datetime as dt
import io
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from rf import BALANCE, MEDIO, BANDAS, CET1, curva

URL = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
       "daily-treasury-rates.csv/{a}/all?type=daily_treasury_yield_curve"
       "&field_tdr_date_value={a}&page&_format=csv")
PLAZOS = {"1 Mo": 1/12, "2 Mo": 1/6, "3 Mo": .25, "6 Mo": .5, "1 Yr": 1, "2 Yr": 2,
          "3 Yr": 3, "5 Yr": 5, "7 Yr": 7, "10 Yr": 10, "20 Yr": 20, "30 Yr": 30}

def curva_tesoro():
    """Última curva publicada del año, como tasas continuas en el punto medio de cada banda."""
    anio = dt.date.today().year
    for a in (anio, anio - 1):
        try:
            pet = urllib.request.Request(URL.format(a=a), headers={"User-Agent": "Mozilla/5.0"})
            texto = urllib.request.urlopen(pet, timeout=30).read().decode()
            fila = pd.read_csv(io.StringIO(texto)).iloc[0]
            cols = [c for c in PLAZOS if pd.notna(fila.get(c))]
            y = np.interp(MEDIO, [PLAZOS[c] for c in cols], [fila[c] / 100 for c in cols])
            return 2 * np.log(1 + y / 2), f"Tesoro de EE. UU., {fila['Date']}"
        except Exception as e:
            print("no se pudo leer", a, "-", e)
    return curva(MEDIO), "curva base del curso (sin conexión)"

saldos = {k: np.array(v, float) for k, v in BALANCE.items()}
brecha = sum(saldos.values())
y, fuente = curva_tesoro()
choque = 0.02
peso = np.maximum(1 - MEDIO, 0)

dnii = (brecha * choque * peso).sum()
# convención del capítulo: cada saldo ya es un valor presente
deve_vp = (brecha * (np.exp(-choque * MEDIO) - 1)).sum()
# variante: cada saldo es un pago de principal en el punto medio, descontado con la curva
deve_pago = (brecha * np.exp(-y * MEDIO) * (np.exp(-choque * MEDIO) - 1)).sum()

# empinamiento: bajan las tasas cortas (hasta 300 pb) y suben las largas (hasta 225 pb)
corto, largo = 0.03 * np.exp(-MEDIO / 4), 0.0225 * (1 - np.exp(-MEDIO / 4))
emp = -0.65 * corto + 0.9 * largo
emp_vp = (brecha * (np.exp(-emp * MEDIO) - 1)).sum()
emp_pago = (brecha * np.exp(-y * MEDIO) * (np.exp(-emp * MEDIO) - 1)).sum()

print("curva:", fuente)
print("tasas continuas (%):", np.round(100 * y, 2))
print(f"cambio del NII a 12 meses: {dnii:+.2f} M")
print(f"cambio del EVE (saldo = valor presente): {deve_vp:+.2f} M ({100 * deve_vp / CET1:+.1f} % del CET1)")
print(f"cambio del EVE (saldo = pago descontado): {deve_pago:+.2f} M ({100 * deve_pago / CET1:+.1f} % del CET1)")
print(f"empinamiento (saldo = valor presente): {emp_vp:+.2f} M ({100 * emp_vp / CET1:+.1f} % del CET1)")
print(f"empinamiento (saldo = pago descontado): {emp_pago:+.2f} M ({100 * emp_pago / CET1:+.1f} % del CET1)")

x = np.arange(len(BANDAS))
plt.bar(x - 0.2, brecha * choque * peso, 0.4, label="aporte al NII")
plt.bar(x + 0.2, brecha * np.exp(-y * MEDIO) * (np.exp(-choque * MEDIO) - 1), 0.4, label="aporte al EVE")
plt.xticks(x, BANDAS, rotation=45)
plt.axhline(0, color="black", linewidth=.8)
plt.ylabel("M")
plt.legend()
plt.tight_layout()
plt.savefig("balance_tasas.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python balance_tasas.py

# macOS y Linux
python3 balance_tasas.py
```

**Qué observar:** con el paralelo, el NII sube 2,13 M y el EVE cae en las dos variantes: los dos indicadores se mueven en sentidos opuestos. Pero la cifra del valor depende de la convención. Con la del capítulo son −44,13 M (la curva no interviene); si los saldos fueran pagos descontados con la curva del 24 de diciembre de 2026 serían −20,20 M, un 11,2 % del CET1, por debajo del umbral. El empinamiento, peor en las dos convenciones, da −51,20 M y −28,26 M (15,7 %): sigue pasando el umbral. Con otra fecha las cifras descontadas cambian. Pide siempre qué significa cada saldo antes de creer un EVE.

## Prepagos como opción: la duración efectiva y la convexidad negativa

Quien tiene una hipoteca a tasa fija puede pagarla antes y volver a endeudarse cuando las tasas bajan. Ese **prepago** (*prepayment*) es una opción que el banco vendió: el cliente la ejerce cuando le conviene a él. La duración y la convexidad que la incluyen se llaman **efectivas** (*effective duration*, *effective convexity*): se miden recalculando los flujos, no con la fórmula de un calendario fijo.

**Definición 16.15** (cartera con prepago continuo). Una cartera de saldo $1$ paga cupón continuo $c$ y se prepaga a una tasa $\lambda(y)$ que depende de la tasa de mercado $y$, con $\lambda$ decreciente. El saldo en $t$ es $e^{-\lambda t}$ y el flujo por unidad de tiempo, $(c+\lambda)e^{-\lambda t}$ (interés más principal). Descontado a $y$ vale $V(y)=(c+\lambda(y))/(y+\lambda(y))$, y la **duración efectiva** es $-V'(y)/V(y)$.

El valor sale de $\int_0^\infty(c+\lambda)e^{-(y+\lambda)t}dt$. Es un modelo muy simple: supone que la velocidad de prepago se fija con la tasa de hoy y no cambia después. El banco tiene 600 M en hipotecas; con $c=4{,}5\,\%$, $\lambda=8\,\%$ anual a la tasa de partida y $\lambda(y)=0{,}08\,e^{-\beta(y-c)}$ (con un tope de 60 %). El parámetro $\beta\ge0$ mide cuánto reaccionan los deudores.

> **Laboratorio interactivo: Prepagos: sube la sensibilidad y mira la duración, la convexidad y la asimetría entre ganar y perder**
>
> Arranca sin reacción ($\beta=0$) y a la tasa de partida. **Apuesta antes**: con $\beta=40$, si las tasas bajan 200 pb, ¿la duración efectiva se alarga, queda igual o se acorta? Compara lo que se gana y lo que se pierde.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-6

**Teorema 16.16** (cuándo la convexidad es negativa). Si $\lambda$ es dos veces derivable, en la tasa a la par $y=c$ se tiene $V=1$, $V'(c)=-1/(c+\lambda(c))$ y

$$
V''(c)=\frac{2\,(1+\lambda'(c))}{(c+\lambda(c))^2}.\tag{16.5}
$$

La convexidad es negativa si y solo si $\lambda'(c)<-1$.

**Demostración · [Teorema 16.16](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-convexidad-negativa).** Escribe $V=1+(c-y)\,q(y)$ con $q=1/(y+\lambda(y))$, porque $(c+\lambda)/(y+\lambda)=1+(c-y)/(y+\lambda)$. Entonces $V'=-q+(c-y)q'$ y $V''=-2q'+(c-y)q''$. En $y=c$ se anulan los términos con $(c-y)$: $V'(c)=-q(c)$ y $V''(c)=-2q'(c)$. Como $q'=-(1+\lambda')/(y+\lambda)^2$, resulta [(16.5)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-convex). El signo de $V''(c)$ es el de $1+\lambda'(c)$. $\blacksquare$

∎

A la par, el prepago **no cambia la duración local** ($1/(c+\lambda)=8$ años), pero sí su forma: con $\lambda'(c)=-0{,}08\beta$ la convexidad es negativa a partir de $\beta=12{,}5$. Con $\beta=40$ vale $-281{,}6$. Al bajar las tasas 200 pb, el prepago sube a 17,8 % y la duración efectiva cae a 1,78 años; la ganancia es de 59,1 M, y en una subida igual se pierden 118,9 M. Sin reacción la cartera ganaría 114,3 y perdería 82,8. El banco cede la subida de valor y se queda con la caída.

*Diagrama: **La hipoteca pierde la mitad buena.** La curva con prepago se aplana al bajar las tasas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-9))

En la práctica, la velocidad de prepago se estima con el historial y depende de la tasa, de la antigüedad del préstamo y de la estación del año; los escenarios de Basilea piden moverla con la curva.

## Las razones LCR y NSFR como cocientes ponderados y su sensibilidad a los supuestos

Las brechas de arriba son el modelo propio del banco. El supervisor además exige dos razones fijas. La **razón de cobertura de liquidez** (LCR, *liquidity coverage ratio*) compara los activos líquidos de alta calidad (HQLA, *high-quality liquid assets*) con las salidas netas de 30 días de un estrés. La **razón de fondeo estable neto** (NSFR, *net stable funding ratio*) mira un año. Las dos deben ser al menos 100 %.

**Definición 16.17** (LCR y NSFR)

$$
\begin{gathered}\mathrm{LCR}=\frac{\mathrm{HQLA}}{O-\min(I,\,0{,}75\,O)},\\ \mathrm{NSFR}=\frac{\sum_ia_iF_i}{\sum_kr_kA_k},\end{gathered}\tag{16.6}
$$

con $O=\sum_iw_iB_i$ las salidas (saldo $B_i$ por su factor de retiro $w_i$), $I$ las entradas previstas, $a_i$ el factor de **fondeo estable disponible** (ASF, *available stable funding*) del pasivo $F_i$ y $r_k$ el de **fondeo estable requerido** (RSF, *required stable funding*) del activo $A_k$.

Los factores vienen del [LCR](https://www.bis.org/committees/bcbs/basel-framework/LCR/standard.pdf) y del [NSFR](https://www.bis.org/committees/bcbs/basel-framework/NSF/standard.pdf) de Basilea. El curso usa estos supuestos: HQLA 260; depósitos estables 500 con retiro de 5 %, menos estables 300 con 20 % (el mínimo de Basilea es 10 %), plazo por vencer 60 con 10 %, mayorista 60 con 100 %, líneas comprometidas 300 con 10 %; y entradas de 120 al 50 %. En el NSFR: patrimonio y fondeo de más de un año 100 %, depósitos estables 95 %, menos estables y a plazo de menos de un año 90 %, mayorista de 6 a 12 meses 50 % y de menos de 6 meses 0 %; en los activos, títulos del Estado 5 %, créditos de menos de un año 50 %, de más de un año 85 %, otros activos 100 % y líneas 5 %. El 85 % para todo crédito de más de un año es una simplificación: el NSFR pide 65 % a las hipotecas, y a otros créditos a no financieras, cuya ponderación por riesgo no pasa de 35 %.

*Diagrama: **Dos sumas ponderadas.** Arriba, qué salidas pesan en el LCR; abajo, qué aporta y qué exige fondeo estable.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-10))

Resulta: salidas 181, entradas 60, $\mathrm{LCR}=260/121=214{,}9\,\%$, y $\mathrm{NSFR}=1\,732/1\,192{,}5=145{,}2\,\%$. El NSFR sale de estos saldos (M), cada uno por su factor:

| fondeo disponible | saldo × factor | M | fondeo requerido | saldo × factor | M |
|---|---|---|---|---|---|
| patrimonio | 200 × 100 % | 200 | caja | × 0 % | 0 |
| depósitos estables | 500 × 95 % | 475 | títulos del Estado | 250 × 5 % | 12,5 |
| depósitos menos estables | 300 × 90 % | 270 | créditos de menos de 1 año | 600 × 50 % | 300 |
| plazo de menos de 1 año | 530 × 90 % | 477 | créditos de más de 1 año | 900 × 85 % | 765 |
| plazo de más de 1 año | 170 × 100 % | 170 | otros activos | 100 × 100 % | 100 |
| mayorista de 6 a 12 meses | 20 × 50 % | 10 | líneas comprometidas | 300 × 5 % | 15 |
| mayorista de más de 1 año | 30 × 100 % | 30 |  |  |  |
| bonos | 100 × 100 % | 100 |  |  |  |
| **total** |  | **1 732** | **total** |  | **1 192,5** |

**Proposición 16.18** (cuánto pesa cada supuesto). Con $N=O-\min(I,0{,}75O)$ las salidas netas, si el tope de las entradas no actúa ($I<0{,}75\,O$), $\partial\,\mathrm{LCR}/\partial w_i=-\mathrm{LCR}\cdot B_i/N$; si actúa, $N=0{,}25\,O$ y la derivada es $-\mathrm{LCR}\cdot 0{,}25B_i/N$. En el NSFR, $\partial\,\mathrm{NSFR}/\partial a_i=F_i/\sum_kr_kA_k$.

**Demostración · [Proposición 16.18](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-sensibilidad).** $\mathrm{LCR}=\mathrm{HQLA}/N$, luego $\partial\mathrm{LCR}/\partial w_i=-(\mathrm{HQLA}/N^2)\,\partial N/\partial w_i$. Sin tope, $\partial N/\partial w_i=B_i$; con tope, $0{,}25B_i$. En el NSFR el denominador no depende de $a_i$ y el numerador es lineal en él. $\blacksquare$

∎

Por cada punto que suba el retiro de los depósitos estables, el LCR baja 8,9 puntos; por cada punto de los menos estables, 5,3. Para llevar el LCR al 100 % el retiro estable tendría que pasar de 5 % a 32,8 %. Con 10 % ya queda en 178 %.

Aquí aparece la advertencia del capítulo: **el LCR cumple holgado, pero la corrida del banco se queda sin caja entre 2 y 7 días**. El LCR supone salidas de 181 M en 30 días; la vista de corrida solo de los depósitos a la vista supone 340 M. El 100 % regulatorio es un piso, no un pronóstico. La quiebra de Silicon Valley Bank en 2023, con tasa y liquidez mal gestionadas, está documentada en la [revisión de la Reserva Federal](https://www.federalreserve.gov/publications/review-of-the-federal-reserves-supervision-and-regulation-of-silicon-valley-bank.htm).

> **En la práctica.** Estos cálculos viven en los sistemas de **gestión de activos y pasivos** (ALM, *asset and liability management*) del banco: cargan cada contrato desde los sistemas centrales, generan sus flujos con los supuestos de comportamiento, los reprecian bajo cada curva y arman los reportes para el comité de activos y pasivos y para el supervisor. Hay plataformas comerciales, y proyectos libres como [QuantLib](https://www.quantlib.org/) o el [Open Source Risk Engine](https://github.com/OpenSourceRisk/Engine) sirven para calcular curvas y flujos. Lo difícil no es la aritmética, sino la calidad del dato y la gobernanza de los supuestos.

## Ejercicios

**Ejercicio 16.1** ★☆☆. Con intensidad de corrida 0,5 (a medio camino entre calma y corrida), las brechas acumuladas son 98, 65, 65, −50, −145, −185 y 100. ¿Cuál es el horizonte de supervivencia?

**Pista.** Busca la primera negativa.

**Solución.** La banda de 1 a 3 meses, con −50 M.

**Ejercicio 16.2** ★☆☆. Si los depósitos estables se retiran al 10 %, ¿cuál es el LCR?

**Pista.** Salidas: se suman 25 M más.

**Solución.** $O=206$, $N=206-60=146$, $\mathrm{LCR}=260/146=178\,\%$.

**Ejercicio 16.3** ★☆☆. Calcula la duración y el valor presente por unidad de un depósito con $c=0{,}7$, $k=0{,}5$ e $y=4\,\%$.

**Pista.** Usa [(16.1)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-dep).

**Solución.** $PV=0{,}3+0{,}7\cdot0{,}5/0{,}54=0{,}948$. $D=(0{,}7\cdot0{,}5/0{,}54^2)/0{,}948=1{,}27$ años.

**Ejercicio 16.4** ★★☆. Generaliza la fórmula del NII a un horizonte de $H$ años y calcula el cambio a 2 años ante +200 pb con la brecha del banco.

**Pista.** Un saldo que se reprecia en $t_j<H$ gana la tasa nueva durante $H-t_j$.

**Solución.** Con balance constante, $\Delta\mathrm{NII}_H=\sum_jg_j\delta(t_j)(H-t_j)^+$. Con $H=2$ entran las bandas hasta 1-2 años: $135(1{,}96)+60(1{,}83)-195(1{,}375)-30(0{,}5)=91{,}3$, que por 0,02 da $+1{,}83$ M, menos que la cifra de un año porque la banda de 3 a 12 meses, negativa, pesa más.

**Ejercicio 16.5** ★★☆. Demuestra que si las salidas de una banda se adelantan a una banda anterior, sin cambiar el total, el horizonte de supervivencia no se alarga.

**Pista.** Mira la brecha acumulada antes, entre y después de las dos bandas.

**Solución.** Sea $s>0$ el monto que pasa de la banda $b$ a la banda $a<b$. La brecha acumulada no cambia para $j<a$ ni para $j\ge b$, y baja en $s$ para $a\le j<b$. Luego $G'_j\le G_j$ para todo $j$ y vale [Proposición 16.4](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-horizonte).

**Ejercicio 16.6** ★★☆. Nieves propone un **swap** que paga fija y recibe variable para proteger el valor: suma $N$ M a la banda ≤1 mes y resta $N$ a la de 3 a 5 años. ¿Qué $N$ deja la pérdida del paralelo al alza en el 15 % del CET1? ¿Sirve para el peor escenario? ¿Qué $N$ haría falta si el swap fuera de 5 a 10 años y el objetivo, el empinamiento?

**Pista.** Con el paralelo el swap aporta $N[(e^{-0{,}02\cdot0{,}04}-1)-(e^{-0{,}02\cdot4}-1)]$ al ΔEVE y hay que ganar 17,13 M. Para el segundo, usa los choques de cada banda en $t=0{,}04$ y $t=7{,}5$ y busca ganar 24,20 M.

**Solución.** El aporte es $0{,}0761N$, así que $N=225$ M. El paralelo queda en −27,0 M, pero el empinamiento, que ya era el peor, mejora poco: queda en −46,0 M (25,6 % del CET1), porque a 4 años sube solo 56 pb. Con el swap de 5 a 10 años el empinamiento baja las tasas en $t=0{,}04$ (−191 pb) y las sube 141,5 pb en $t=7{,}5$: el aporte es $0{,}1015N$ y $N=238$ M, con lo que el empinamiento queda en −27,0 M y el paralelo en −11,1 M. El NII ante +200 sube a +6,70 M, así que el margen queda más expuesto a una bajada.

**Ejercicio 16.7** ★★☆. En el modelo de prepago, con $\beta=10$, ¿la convexidad en la par es positiva o negativa? Calcúlala.

**Pista.** $\lambda'(c)=-\beta\lambda(c)$.

**Solución.** $\lambda'(c)=-0{,}8>-1$, así que es positiva: $V''(c)=2(0{,}2)/0{,}125^2=25{,}6$.

**Ejercicio 16.8** ★★★. Demuestra que si $D_A=D_L=D$ y $A>L$, una subida pequeña de tasas reduce el patrimonio, y calcula el efecto de primer orden del banco con $D=2{,}89$ y +200 pb.

**Pista.** Usa [Teorema 16.11](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-duracion).

**Solución.** $K_1=D(A-L)>0$, así que $\Delta E=-K_1\delta+O(\delta^2)<0$ para $\delta>0$ pequeño. Con $D=2{,}8946$ y $A-L=100$: $-289{,}46\cdot0{,}02=-5{,}79$ M.

**Ejercicio 16.9** ★★★. En el modelo de prepago con $\lambda$ constante, demuestra que $V(y)$ es convexa en todo $y>-\lambda$ cuando $c+\lambda>0$, y explica por qué una $\lambda$ variable puede romperlo.

**Pista.** Deriva dos veces $(c+\lambda)/(y+\lambda)$.

**Solución.** $V=(c+\lambda)/(y+\lambda)$, $V''=2(c+\lambda)/(y+\lambda)^3>0$. Si $\lambda$ depende de $y$, aparecen términos con $\lambda'$ y $\lambda''$; a la par, [(16.5)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-convex) muestra que basta $\lambda'(c)<-1$ para que la curvatura cambie de signo.

## Con la IA

### Prompt para la IA: Defiende mis supuestos de balance

```
Te doy mis supuestos de depósitos sin vencimiento (núcleo, decaimiento), de prepago y los resultados de NII y EVE. Actúa como auditor: pregúntame, de una en una, qué evidencia tengo de cada supuesto, qué pasa si se duplica la velocidad de salida y qué escenario de curva no he mirado. No inventes cifras.
```

## La idea clave

Las brechas de liquidez miran cuándo entra y sale la caja; la corrida y el comportamiento de los depositantes deciden el horizonte de supervivencia, no el contrato. El margen mira los 12 meses siguientes y depende de las bandas cortas; el valor económico mira todos los flujos y depende de la duración. Con el balance del Banco Ejemplo, +200 pb suman 2,13 M al margen y restan 44,13 M al valor. Las opciones que el banco vendió, como el prepago, hacen que la sensibilidad cambie con las tasas, y las razones regulatorias son un piso que un escenario propio puede superar.

*El mismo choque de tasas puede subir el margen del año y bajar el valor del banco: hay que mirar los dos.*

## Pruébate

### Pruébate

- **¿Cuál es la diferencia entre una brecha de liquidez y una de reprecio?**
  Respuesta: La primera usa fechas en que entra o sale el dinero; la segunda, fechas en que cambia la tasa.
- **¿Qué es el horizonte de supervivencia?**
  Respuesta: La primera banda con brecha acumulada negativa.
- **¿Por qué el NII ignora las bandas de más de un año?**
  Respuesta: Porque en 12 meses sus saldos no cambian de tasa.
- **¿Igualar las duraciones de activos y pasivos inmuniza el patrimonio?**
  Respuesta: No; hay que igualar $D_AA$ con $D_LL$.
- **¿Por qué el prepago da convexidad negativa?**
  Respuesta: Porque al bajar las tasas se prepaga más y la cartera gana menos de lo que perdería al subir.
- **¿Qué mide el LCR?**
  Respuesta: Los activos líquidos sobre las salidas netas de 30 días de estrés.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se estima la beta de depósitos con datos históricos y por qué cambia de un ciclo de tasas a otro?
   Pista: busca «deposit beta estimation».
2. ¿Qué distingue un activo líquido de nivel 1 de uno de nivel 2 en el LCR?
   Pista: busca «HQLA level 1 level 2».
3. ¿Cómo cubre un banco la tasa con swaps y qué contabilidad de cobertura necesita?
   Pista: busca «macro hedge accounting IRRBB».
4. ¿Qué es la liquidez intradía y por qué no la ve un reporte diario?
   Pista: busca «intraday liquidity Basel».
5. ¿Cómo se modela el prepago con datos de préstamos y qué es la tasa de prepago condicional?
   Pista: busca «conditional prepayment rate».

## Para saber más

### Para saber más

- [Comité de Basilea: Interest rate risk in the banking book (2016)](https://www.bis.org/bcbs/publ/d368.htm) · el estándar con los seis escenarios y el criterio de banco atípico
- [Comité de Basilea: recalibración de los choques (2024)](https://www.bis.org/bcbs/publ/d578.htm) · los tamaños vigentes desde 2026
- [Marco de Basilea: capítulo de IRRBB](https://www.bis.org/committees/bcbs/basel-framework/standard/srp/31/inforce/2026-01-01/published/2024-07-16) · el texto consolidado sobre IRRBB
- [Comité de Basilea: LCR](https://www.bis.org/publ/bcbs238.htm) · activos líquidos y factores de retiro
- [Comité de Basilea: NSFR](https://www.bis.org/bcbs/publ/d295.htm) · factores de fondeo disponible y requerido
- [Convexidad de bonos (Wikipedia)](https://en.wikipedia.org/wiki/Bond_convexity) · duración, convexidad y convexidad negativa, en inglés
- [Curva del Tesoro de EE. UU.](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve) · los datos de la práctica
- [Open Source Risk Engine](https://opensourcerisk.org/) · motor libre de valoración y riesgo
