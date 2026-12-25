---
titulo: "Agregación de riesgos y asignación de capital"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 17 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Agregación de riesgos y asignación de capital

*Banco Ejemplo calcula por separado el capital de mercado, de crédito y operacional, y los tres suman 146 millones. ¿Necesita los 146? Depende de si las tres malas noticias llegan juntas, y para eso hay que decir cómo se mueve cada una con las otras. Este capítulo agrega los riesgos con una matriz de correlación, con una cópula y sin suponer ninguna dependencia, y después reparte el total entre tesorería, empresas y personas para ver quién gana lo que cuesta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores midieron los riesgos uno por uno: el mercado de la mesa ([caps. 3 a 5](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html)), el crédito de la cartera ([caps. 12 y 13](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)), el operacional ([cap. 15](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html)). Un consejo de administración pregunta otras dos cosas: **¿cuánto capital necesita todo el banco?** y **¿cuánto de ese capital consume cada negocio?** La primera es la **agregación de riesgos** (*risk aggregation*); la segunda, la **asignación de capital** (*capital allocation*).

**Observación 17.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares (M) de activos. **Fausto Arismendi**, su director de riesgos, recibe tres cifras de **capital económico aislado** (*standalone economic capital*), la pérdida a un año que no se supera con 99,9 % de confianza, medida sobre su media: mercado 30 M, crédito 90 M y operacional 26 M. Son **montos dados** para este capítulo: no salen de los cálculos de los demás. Los datos están en [`rf.py`](https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py).

> **Imagínalo así.** Tres hermanos comparten un fondo para imprevistos. Si cada uno ahorrara para su peor mes por separado, juntarían más de lo que hace falta, porque rara vez les va mal a los tres a la vez. Pero si trabajan en la misma empresa, el mal mes llega junto y el ahorro desaparece. Y quien menos pone en riesgo al fondo debería pagar menos por él.

En este capítulo, $L_i$ es la pérdida **no esperada** del riesgo $i$ (pérdida menos su media, en M), $S=\sum_iL_i$, y $\alpha$ el nivel de confianza ([Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) lo llama $p$). El VaR (*value at risk*, valor en riesgo) es el cuantil $\alpha$ de la pérdida, y el ES (*expected shortfall*, déficit esperado) la media de las pérdidas más allá de él ([cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html)).

*Diagrama: **El recorrido.** Primero se juntan los tres riesgos en un total; después se reparte el total entre los negocios.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-1))

## Sumar los VaR: la cota comonótona y el beneficio de diversificación

La regla más simple es sumar: $30+90+26=146$ M. ¿Qué supone? Que los tres riesgos se mueven como uno solo.

**Definición 17.2** (comonotonía y beneficio de diversificación). Las pérdidas $L_1,\dots,L_d$ son **comonótonas** (*comonotonic*) si existe una uniforme $U$ tal que $L_i=F_i^{-1}(U)$ para todo $i$, con $F_i^{-1}$ el cuantil de la marginal $i$: todas crecen juntas, sin excepción. Para una medida de riesgo $r$, el **beneficio de diversificación** (*diversification benefit*) es

$$
\mathcal D=\sum_{i=1}^dr(L_i)-r\Bigl(\sum_{i=1}^dL_i\Bigr).
$$

**Teorema 17.3** (el VaR es aditivo para pérdidas comonótonas). Si $L_1,\dots,L_d$ son comonótonas, $\operatorname{VaR}_\alpha\bigl(\sum_iL_i\bigr)=\sum_i\operatorname{VaR}_\alpha(L_i)$, es decir, $\mathcal D=0$. Lo mismo vale para el ES.

**Demostración · [Teorema 17.3](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-suma).** Sea $g(u)=\sum_iF_i^{-1}(u)$. Cada cuantil es no decreciente y continuo por la izquierda, luego $g$ también. Para una función así, $g(U)\le g(\alpha)$ siempre que $U\le\alpha$, de modo que $P(g(U)\le g(\alpha))\ge\alpha$. Si $y<g(\alpha)$, la continuidad por la izquierda da un $u<\alpha$ con $g(u)>y$, así que $P(g(U)\le y)\le u<\alpha$. Por tanto el cuantil $\alpha$ de $g(U)$ es $g(\alpha)=\sum_i\operatorname{VaR}_\alpha(L_i)$. El ES es el promedio de $\operatorname{VaR}_u$ para $u\in(\alpha,1)$, y el promedio de una suma es la suma de los promedios. $\blacksquare$

∎

*Diagrama: **Comonotonía.** Los tres riesgos siguen al mismo $U$ y sus cuantiles se apilan nivel a nivel.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-2))

«Comonótona» es la dependencia positiva más fuerte que existe, así que a menudo se llama a 146 M la **cota comonótona**. ¿Es el peor caso posible? Para el ES sí, porque es subaditivo (lo demuestra la [coherencia](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html)). Para el VaR la respuesta está más adelante, en la sección del reordenamiento, donde se puede apostar antes de verla.

Hay una práctica regulatoria que coincide con la suma: en Basilea III, el requerimiento mínimo suma los activos ponderados por riesgo de crédito, de mercado y operacional, sin reducción por diversificación entre ellos ([capítulo sobre activos ponderados del marco de Basilea](https://www.bis.org/committees/bcbs/basel-framework/standard/rbc/20/inforce/2023-01-01/published/2020-11-26)). La agregación con correlaciones pertenece al capital económico que el banco calcula para sí mismo.

## Agregación con una matriz de correlación entre riesgos: la fórmula de la raíz cuadrada y sus supuestos

Casi nunca los tres riesgos se mueven como uno. Lo habitual es resumir su relación en una matriz $R$ de correlaciones y combinar los capitales aislados con una raíz.

**Definición 17.4** (fórmula de la raíz cuadrada). Con $k=(k_1,\dots,k_d)^\top$ los capitales aislados y $R=(\rho_{ij})$ una matriz de correlación,

$$
K_{\text{agr}}=\sqrt{k^\top Rk}=\sqrt{\sum_{i,j}\rho_{ij}k_ik_j}.\tag{17.1}
$$

El banco usa $\rho=0{,}5$ entre mercado y crédito, y $0{,}2$ de cada uno con operacional. Con $k=(30,90,26)$ resulta $k^\top Rk=13\,624$ y $K_{\text{agr}}=116{,}72$ M: un beneficio de diversificación de 29,28 M, el 20,1 % de la suma.

> **Laboratorio interactivo: Diversificación: mueve las correlaciones entre mercado, crédito y operacional y mira el capital total frente a la suma**
>
> Arranca en la matriz del banco. **Apuesta antes**: si subes en 0,25 una sola correlación, ¿cuál encarece más el capital? Elige y pulsa «Comprobar la apuesta». Lleva las tres a 1 y luego prueba con valores muy distintos, como 1, 1 y −0,3.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-1

**Teorema 17.5** (la raíz es exacta para pérdidas normales conjuntas). Sea $L=(L_1,\dots,L_d)$ normal multivariante de media 0 y correlación $R$, $\alpha>\tfrac12$ y $k_i=\operatorname{VaR}_\alpha(L_i)$. Entonces $\operatorname{VaR}_\alpha(S)=\sqrt{k^\top Rk}$, y lo mismo ocurre con el ES.

**Demostración · [Teorema 17.5](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-exacta).** Sea $\sigma_i$ la desviación de $L_i$. Entonces $k_i=\sigma_i z_\alpha$ con $z_\alpha=\Phi^{-1}(\alpha)>0$. La suma es normal de media 0 y varianza $\mathbf 1^\top\Sigma\mathbf 1=\sum_{i,j}\rho_{ij}\sigma_i\sigma_j$. Luego $\operatorname{VaR}_\alpha(S)=z_\alpha\sqrt{\sum\rho_{ij}\sigma_i\sigma_j}=\sqrt{\sum\rho_{ij}k_ik_j}$. Para el ES cambia $z_\alpha$ por $\phi(z_\alpha)/(1-\alpha)$, que también es común a todos los $i$. $\blacksquare$

∎

El mismo argumento vale para las distribuciones **elípticas** (como la t multivariante), y está demostrado en [Teoría del riesgo, cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html). Fuera de ellas, la fórmula es una convención. Sus supuestos son: (1) marginales y conjunta elípticas, o al menos todos los cuantiles proporcionales a la desviación; (2) $\rho_{ij}$ son correlaciones lineales, que no describen la dependencia en la cola ([cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html)); (3) los $k_i$ son de la misma confianza, horizonte y definición.

*Diagrama: **La raíz es un teorema del coseno.** Dos riesgos se suman como vectores cuyo ángulo es $\arccos\rho$.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-3))

| supuesto de dependencia | capital total (M) | diversificación |
|---|---|---|
| comonótonos ($\rho=1$) | 146,00 | 0 |
| matriz del banco | 116,72 | 29,28 |
| independientes ($\rho=0$) | 98,37 | 47,63 |

La matriz tiene que ser **semidefinida positiva** (ningún vector $a$ puede dar $a^\top Ra<0$, porque sería una varianza negativa). La del banco lo es: sus valores propios son 0,50, 0,87 y 1,63.

## Agregación con cópulas: simular las pérdidas de cada riesgo con su marginal y juntarlas (la agregación del capital de solvencia de una aseguradora está en Teoría del riesgo, cap. 20)

Una **cópula** (*copula*) es la función que une marginales en una distribución conjunta ([cap. 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html)). Con ella cada riesgo conserva su forma y la dependencia se elige aparte. El capítulo usa estas tres marginales, **supuestas para el ejemplo**, escaladas para que cada una tenga $\operatorname{VaR}_{99{,}9\,\%}$ igual a su capital:

| riesgo | forma de la pérdida | capital (M) |
|---|---|---|
| mercado | t de Student con 4 grados de libertad | 30 |
| crédito | la de Vasicek con **PD** (*probability of default*, probabilidad de incumplimiento) del 2 % y $\rho=0{,}15$ ([cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)) | 90 |
| operacional | lognormal con $\sigma=1{,}5$ | 26 |

Cada pérdida se centra en su media.

*Diagrama: **Agregar con una cópula.** Seis pasos, repetidos para cada año simulado.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-4))

*Diagrama: **Tres colas distintas con el mismo cuantil en una de cada mil.** Lo que pasa más allá no lo dice el capital aislado.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-5))

La cópula **t** se obtiene dividiendo las normales correlacionadas por un mismo $\sqrt{W/\nu}$, con $W$ una chi-cuadrado de $\nu$ grados de libertad: cuando $W$ sale pequeña, los tres riesgos se vuelven extremos a la vez. Eso es **dependencia de cola** (*tail dependence*), que la cópula gaussiana no tiene. En las dos se usa $R$ como parámetro de la cópula.

> **Laboratorio interactivo: Raíz cuadrada frente a cópula: compara la agregación con matriz de correlación y con una cópula t cuando las marginales tienen colas pesadas**
>
> **Apuesta antes** con la cópula gaussiana: ¿el 99,9 % simulado queda encima o debajo de la raíz? Pulsa «Simular»; después cambia a la t y baja los grados de libertad. Son 200 000 años por clic, con semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-2

Con un millón de años por caso, promediando cinco simulaciones:

| cópula | VaR 99,9 % (M) | ES 99,9 % (M) |
|---|---|---|
| gaussiana | 106,3 | 130,4 |
| t con $\nu=10$ | 111,1 | 139,3 |
| t con $\nu=4$ | 116,7 | 152,4 |
| t con $\nu=3$ | 119,3 | 155,0 |

Tres lecturas. Con la gaussiana, la raíz **sobra** en 10 M: las marginales no son normales y, además, la correlación lineal de las pérdidas es menor que el parámetro (0,42 entre mercado y crédito, 0,10 con operacional); con esas correlaciones la raíz daría 112,2 M. Con $\nu=4$ la simulación cae casi sobre los 116,7 de la raíz: es una coincidencia de esta combinación, no una propiedad. Y la cola más allá (el ES) se aleja mucho más que el VaR: la elección de la cópula pesa sobre todo en lo que no se observa. Con los datos de un banco es casi imposible distinguir $\nu=4$ de $\nu=10$, y ahí está la mitad del riesgo de modelo de este cálculo.

## Cotas para el VaR de una suma con dependencia desconocida: el algoritmo de reordenamiento

¿Y si no se sabe nada de la dependencia, solo las tres marginales? Entonces se busca el **peor VaR** (*worst VaR*) posible, el máximo de $\operatorname{VaR}_\alpha(S)$ entre todas las formas de unir esas marginales, y el mejor.

La idea para calcularlo: el peor VaR solo depende de la cola superior de cada riesgo. Se discretiza el tramo $(\alpha,1)$ en $N$ puntos por marginal y se arma una matriz de $N$ filas y $d$ columnas. Cada fila es un año malo posible; permutar una columna cambia **quién va con quién** sin tocar las marginales. Se quiere que la fila más pequeña sea lo más grande posible.

> **Laboratorio interactivo: Peor caso: corre el algoritmo de reordenamiento y mira qué le pasa al VaR de la suma**
>
> La matriz arranca ordenada de forma comonótona: la fila menor suma 146. **Apuesta antes**: ¿puede el VaR 99,9 % de la suma pasar de 146 M con otra dependencia? Reordena una columna cada vez, o hasta que no cambie, y sube $N$.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-3

**Definición 17.6** (algoritmo de reordenamiento). El **algoritmo de reordenamiento** (RA, *rearrangement algorithm*) repite, columna por columna: ordena la columna $j$ **al revés** que la suma de las otras columnas (el valor mayor de $j$ va con la fila que tiene la menor suma de las demás), hasta que ninguna columna cambie. El resultado aproxima el peor VaR con la menor suma de fila.

*Diagrama: **El algoritmo.** El bucle repite hasta que la matriz no cambia.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-6))

*Diagrama: **Cinco puntos de cola.** La misma columna de números, repartida de otra manera, sube la menor suma.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-7))

**Proposición 17.7** (el ES marginal acota el peor VaR). Para cualquier dependencia entre $L_1,\dots,L_d$ con media finita, $\operatorname{VaR}_\alpha(S)\le\sum_i\operatorname{ES}_\alpha(L_i)$.

**Demostración · [Proposición 17.7](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-cota-es).** El ES es el promedio de los VaR de niveles $u>\alpha$, así que $\operatorname{VaR}_\alpha(S)\le\operatorname{ES}_\alpha(S)$. El ES es subaditivo, luego $\operatorname{ES}_\alpha(S)\le\sum_i\operatorname{ES}_\alpha(L_i)$. $\blacksquare$

∎

Con las tres marginales del capítulo, $\alpha=99{,}9\,\%$ y $N=100\,000$, el RA da **185,08 M**: un 27 % más que la suma. La cota de la proposición es 193,5 M. Ningún supuesto de correlación lo ve: el peor caso no es «todo junto», sino una dependencia negativa en la parte de la cola que apila las pérdidas grandes de unos riesgos con las pequeñas de otros. El RA da un valor alcanzable, no una demostración de que sea el máximo; con pocas columnas como aquí es muy preciso, y con muchas puede quedarse en un óptimo local. La teoría está en el trabajo de [Embrechts, Puccetti y Rüschendorf](https://doi.org/10.1016/j.jbankfin.2013.03.014), y en R la función `RA()` del paquete [`qrmtools`](https://cran.r-project.org/package=qrmtools) lo implementa.

El **mejor VaR** usa el mismo reordenamiento sobre el resto de cada marginal, el tramo $(0,\alpha)$, y busca que la fila **mayor** sea lo más pequeña posible. Aquí da **46,6 M**: con $N=10^6$ queda entre 46,55 y 46,57 según los puntos de la discretización. Es menos que los 90 M del crédito solo, porque los peores años del crédito pueden coincidir con grandes ganancias de mercado.

Un intervalo así no sirve para pedir capital: es la anchura de la incertidumbre. Los datos de un banco no suelen permitir decidir dónde, entre 46,6 (mejor caso) y 185 (peor), cae su cifra; los 106 de la cópula gaussiana son una elección dentro de él.

## Asignación de capital: proporcional, incremental y de Euler

Ahora el total se reparte entre los negocios. El banco modela la pérdida anual de tesorería, empresas y personas como normal, con desviaciones 8, 15 y 12 M y correlaciones 0,3 (tesorería–empresas), 0,2 (tesorería–personas) y 0,6 (empresas–personas). Son otros **montos dados**: no se derivan de los 146 M por riesgo, así que los dos totales no tienen por qué coincidir. Con $\alpha=99{,}9\,\%$, $z_\alpha=3{,}0902$ y $w_i$ el tamaño de cada negocio ($w_i=1$ hoy),

$$
r(w)=z_\alpha\sqrt{w^\top Cw},\qquad C_{ij}=\sigma_i\sigma_j\rho_{ij},\tag{17.2}
$$

el capital del banco es $r(1,1,1)=85{,}16$ M y el aislado de cada negocio, $z_\alpha\sigma_i$: 24,72, 46,35 y 37,08 M.

**Definición 17.8** (tres reglas de asignación). Sea $K=r(w)$ el total y $k_i=r(w_ie_i)$ el aislado, con $e_i$ el vector que vale 1 en $i$ y 0 en lo demás.

- **Proporcional** (*pro rata*): $A_i=K\,k_i/\sum_jk_j$.
- **Incremental** (*incremental*): $A_i=K-r(w-w_ie_i)$, lo que se ahorraría si el negocio $i$ desapareciera.
- **De Euler** (*Euler allocation*): $A_i=w_i\,\partial r/\partial w_i$, el coste de la última unidad del negocio multiplicado por su tamaño.

> **Laboratorio interactivo: Tres reglas de asignación: compara la proporcional, la incremental y la de Euler para los mismos negocios y mira cuál premia la diversificación**
>
> Solo se ven el total y los capitales aislados. **Apuesta antes**: con Euler, ¿qué negocio recibe la mayor rebaja (en %) frente a su capital aislado? Pulsa «Repartir», mueve la correlación entre empresas y personas y mira la columna «suma».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-4

Con los datos del banco:

| regla | tesorería | empresas | personas | suma |
|---|---|---|---|---|
| aislado | 24,72 | 46,35 | 37,08 | 108,16 |
| proporcional | 19,46 | 36,50 | 29,20 | 85,16 |
| incremental | 10,42 | 36,65 | 26,44 | 73,51 |
| Euler | 13,37 | 41,38 | 30,41 | 85,16 |

*Diagrama: **El mismo total, repartido de tres maneras.** La proporcional rebaja igual a todos; Euler, más a quien menos se mueve con el resto.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-8))

La proporcional cumple la suma pero no distingue: rebaja un 21,3 % a todos, aunque tesorería esté poco correlacionada. La incremental sí distingue, pero suma 73,51: quedan 11,65 M sin dueño. Euler suma exactamente y rebaja a tesorería un 45,9 %, a personas un 18,0 % y a empresas un 10,7 %. La sección siguiente explica por qué.

## El teorema de Euler para medidas homogéneas de grado uno y las contribuciones al VaR y al ES (demostración)

**Definición 17.9** (homogeneidad de grado uno). Una función $r:\mathbb R^d_+\to\mathbb R$ es **homogénea de grado uno** (*positively homogeneous*) si $r(tw)=t\,r(w)$ para todo $t>0$: si se duplica todo el banco, se duplica su riesgo. El VaR y el ES de $\sum_iw_iX_i$ lo son.

**Teorema 17.10** (Euler). Si $r$ es homogénea de grado uno y diferenciable en $w$, entonces $r(w)=\sum_iw_i\,\partial r/\partial w_i(w)$.

**Demostración · [Teorema 17.10](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-euler).** Sea $h(t)=r(tw)$ para $t>0$. Por homogeneidad, $h(t)=t\,r(w)$, así que $h'(1)=r(w)$. Por la regla de la cadena, $h'(1)=\nabla r(w)\cdot w=\sum_iw_i\,\partial_ir(w)$. Las dos expresiones son iguales. $\blacksquare$

∎

Así, las contribuciones de Euler suman el total **siempre**, sin ajustes. En el caso de [(17.2)](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#eq:rf17-r) se calculan a mano: $\partial_ir=z_\alpha(Cw)_i/\sqrt{w^\top Cw}$. Con $w=(1,1,1)$, $Cw=(119{,}2;\,369;\,271{,}2)$, $w^\top Cw=759{,}4$, y salen 13,37, 41,38 y 30,41.

> **Laboratorio interactivo: Euler en vivo: cambia el peso de cada negocio y mira que las contribuciones de Euler suman el capital total**
>
> **Apuesta antes**: si el tamaño de tesorería se duplica y los otros dos quedan igual, ¿su contribución crece menos del doble, justo el doble o más? Pulsa «Duplicar tesorería», y luego multiplica los tres por 2.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-5

*Diagrama: **Tres pendientes.** La curva es el capital al variar tesorería; Euler usa la tangente, la incremental la cuerda desde cero y la suma de aislados, una recta más empinada.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-9))

Las derivadas también son medias condicionales, lo que permite estimarlas sin fórmulas.

**Teorema 17.11** (contribución al VaR). Sea $S(w)=\sum_iw_iX_i$ con densidad conjunta de $X$ continua, $q(w)=\operatorname{VaR}_\alpha(S(w))$ y $f_{S}(q)>0$. Si se puede derivar bajo la integral, entonces

$$
\frac{\partial q}{\partial w_i}=E\bigl[X_i\mid S(w)=q(w)\bigr].\tag{17.3}
$$

**Demostración · [Teorema 17.11](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-contrib-var).** Basta probarlo para $i=1$. Escribe $S=wX+Y$, con $X=X_1$, $w=w_1$ e $Y$ el resto, y $f(x,y)$ su densidad. El cuantil cumple $\int\!\int_{-\infty}^{q(w)-wx}f(x,y)\,dy\,dx=\alpha$. Derivando respecto de $w$:

$$
\int f\bigl(x,q-wx\bigr)\,\bigl(q'(w)-x\bigr)\,dx=0,
$$

de donde $q'(w)=\int x f(x,q-wx)\,dx\big/\int f(x,q-wx)\,dx$. El denominador es $f_S(q)$, y el cociente es la definición de $E[X\mid S=q]$. $\blacksquare$

∎

**Corolario 17.12** (contribución al ES). Con las mismas hipótesis, $\displaystyle\frac{\partial}{\partial w_i}\operatorname{ES}_\alpha(S(w))=E\bigl[X_i\mid S(w)\ge\operatorname{VaR}_\alpha(S(w))\bigr]$.

**Demostración · [Corolario 17.12](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-contrib-es).** $\operatorname{ES}_\alpha=\frac1{1-\alpha}\int_\alpha^1q_u(w)\,du$. Derivando dentro de la integral y usando [Teorema 17.11](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-contrib-var), $\partial_i\operatorname{ES}_\alpha=\frac1{1-\alpha}\int_\alpha^1E[X_i\mid S=q_u]\,du$. Con el cambio $u=F_S(s)$, $du=f_S(s)\,ds$, queda $\frac1{1-\alpha}\int_{q_\alpha}^\infty E[X_i\mid S=s]f_S(s)\,ds=E[X_i\mid S\ge q_\alpha]$. $\blacksquare$

∎

Para una normal, $E[X_i\mid S=q]=\mu_i+\frac{\operatorname{Cov}(X_i,S)}{\operatorname{Var}S}(q-\mu_S)$, y con medias 0 se recupera $z_\alpha(Cw)_i/\sqrt{w^\top Cw}$.

Falta explicar por qué Euler «premia la diversificación». La clave es la **subaditividad**: con la desviación, el ES o el VaR de pérdidas elípticas, $r$ es convexa, además de homogénea.

**Proposición 17.13** (incremental ≤ Euler ≤ aislado). Si $r$ es convexa, homogénea de grado uno y diferenciable en $w$, entonces $K-r(w-w_ie_i)\le w_i\,\partial_ir(w)\le r(w_ie_i)$.

**Demostración · [Proposición 17.13](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-orden).** La convexidad dice que la función está por encima de sus planos tangentes: $r(v)\ge r(w)+\nabla r(w)\cdot(v-w)$, y por [Teorema 17.10](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-euler), $r(w)=\nabla r(w)\cdot w$, así que $r(v)\ge\nabla r(w)\cdot v$. Con $v=w_ie_i$ sale la segunda desigualdad. Con $v=w-w_ie_i$, $r(w-w_ie_i)\ge r(w)-w_i\partial_ir(w)$, que es la primera. $\blacksquare$

∎

Por eso las contribuciones de Euler nunca superan el capital aislado, y las incrementales suman **a lo sumo** el total. Cuando $r$ no es convexa (el VaR de colas muy pesadas), pueden fallar las dos cosas: es otra razón para calcular contribuciones con el ES. El [artículo de Tasche](https://arxiv.org/abs/0708.2542) reúne la teoría.

## Estimar contribuciones por simulación y la rentabilidad ajustada por riesgo (RAROC)

Con muestras, la contribución al ES es un promedio sencillo:

1. Simula $n$ años con las tres pérdidas y su total $S$.
2. Ordena por $S$ y toma los $\lfloor n(1-\alpha)\rfloor$ peores.
3. La contribución de $i$ es la media de $L_i$ en esos años. Suman el ES total por construcción.

La del VaR es más difícil: el condicional $S=q$ casi no tiene observaciones, así que se promedia una franja alrededor de $q$ y el error es grande. Por eso se usa el ES, o se suaviza con un **núcleo** (*kernel*): un peso que decae al alejarse de $q$.

*Diagrama: **La contribución es una media en la cola.** Se miran los años con la pérdida total más grande y se promedia en ellos cada riesgo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-10))

Con el capital asignado se mide la rentabilidad. La **rentabilidad ajustada por riesgo** (**RAROC**, *risk-adjusted return on capital*) es

$$
\mathrm{RAROC}_i=\frac{\mu_i}{A_i},\tag{17.4}
$$

con $\mu_i$ el resultado anual ajustado por la pérdida esperada y $A_i$ el capital asignado. Se compara con el **costo del capital** (*cost of capital*) $h$: si $\mathrm{RAROC}_i>h$, el negocio crea valor; su **beneficio económico** (*economic profit*) es $\mu_i-hA_i$. El banco estima $\mu=(3;\,4{,}5;\,6)$ M y exige $h=12\,\%$.

> **Laboratorio interactivo: RAROC: asigna el capital con Euler y mira qué negocio crea valor y cuál lo destruye**
>
> **Apuesta antes**: con Euler, ¿qué negocio no llega al 12 %? Pulsa «Calcular». Cambia a capital aislado, sube el costo del capital y achica empresas: ¿qué pasa con el RAROC del banco?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-6

Con Euler, tesorería rinde un 22,4 %, personas un 19,7 % y empresas un 10,9 %; el banco, 15,85 % ($13{,}5/85{,}16$). Empresas es la única que no paga su capital: pierde 0,47 M de beneficio económico, y eso que aporta 4,5 M de resultado. Con la regla proporcional empresas saldría al 12,3 % y pasaría el listón: **la regla de asignación decide el veredicto**. Con el capital aislado, tesorería queda apenas por encima (12,1 %) y empresas en 9,7 %.

**Teorema 17.14** (Euler es compatible con la mejora del RAROC). Sean $\mu_i>0$ el resultado por unidad de tamaño del negocio $i$, $M(w)=\sum_iw_i\mu_i$ y $\mathrm{RAROC}(w)=M(w)/r(w)$, con $\partial_ir(w)>0$. Entonces $\partial\,\mathrm{RAROC}/\partial w_i>0$ si y solo si $\mu_i/\partial_ir(w)>\mathrm{RAROC}(w)$, es decir, si el RAROC de Euler del negocio supera al del banco.

**Demostración · [Teorema 17.14](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-compatible).** Por la regla del cociente, $\partial_i\mathrm{RAROC}=(\mu_i\,r-M\,\partial_ir)/r^2=\frac{\partial_ir}{r}\bigl(\mu_i/\partial_ir-M/r\bigr)$. Como $r>0$ y $\partial_ir>0$, el signo es el del paréntesis. Y $\mu_i/\partial_ir=w_i\mu_i/(w_i\partial_ir)$ es el RAROC del negocio con capital de Euler. $\blacksquare$

∎

Achicar empresas un 10 % sube el RAROC del banco de 15,85 % a 16,10 %. Ojo: la comparación correcta para **mejorar el RAROC** es contra el RAROC del banco; para **crear valor**, contra $h$. Empresas falla en las dos, pero un negocio entre 12 % y 15,85 % crearía valor y bajaría el promedio al crecer.

### Práctica (en la terminal): ES total y contribuciones de Euler con una cópula t

Simula las tres pérdidas del banco con marginales distintas y calcula el ES al 99 % y lo que aporta cada riesgo. Trabaja en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `agregacion.py`.

```
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from rf import CAPITAL, CORR_RIESGOS, RIESGOS, vasicek_cuantil

n, nu, alfa = 500_000, 4, 0.99
rng = np.random.default_rng(2026)

# cópula t: normales correlacionadas divididas por una chi-cuadrado común
z = rng.standard_normal((n, 3)) @ np.linalg.cholesky(CORR_RIESGOS).T
t = z / np.sqrt(rng.chisquare(nu, n) / nu)[:, None]
u = stats.t.cdf(t, nu)

# marginales: t(4) para mercado, forma de Vasicek para crédito, lognormal para operacional
crudo = np.column_stack([
    stats.t.ppf(u[:, 0], 4),
    vasicek_cuantil(u[:, 1], 0.02, 0.15),
    np.exp(1.5 * stats.norm.ppf(u[:, 2]))])
media = np.array([0, 0.02, np.exp(1.5**2 / 2)])
q999 = np.array([stats.t.ppf(0.999, 4), vasicek_cuantil(0.999, 0.02, 0.15),
                 np.exp(1.5 * stats.norm.ppf(0.999))])
L = (crudo - media) * CAPITAL / (q999 - media)   # pérdida no esperada, en M

S = L.sum(axis=1)
k = int(n * (1 - alfa))
peores = np.argsort(S)[::-1][:k]          # el 1 % de años con mayor pérdida total
es_total = S[peores].mean()
contrib = L[peores].mean(axis=0)          # contribución de Euler: E[L_i | S en la cola]
aislado = np.array([np.sort(L[:, i])[::-1][:k].mean() for i in range(3)])

print(f"VaR 99 % total: {np.sort(S)[::-1][k - 1]:.1f} M   ES 99 % total: {es_total:.1f} M")
print(f"{'riesgo':12s} {'ES aislado':>10s} {'Euler':>7s} {'Euler/aislado':>14s}")
for i, nombre in enumerate(RIESGOS):
    print(f"{nombre:12s} {aislado[i]:10.1f} {contrib[i]:7.1f} {contrib[i] / aislado[i]:14.2f}")
print(f"{'suma':12s} {aislado.sum():10.1f} {contrib.sum():7.1f}")

x = np.arange(3)
plt.bar(x - 0.2, aislado, 0.4, label="ES aislado")
plt.bar(x + 0.2, contrib, 0.4, label="contribución de Euler")
plt.xticks(x, RIESGOS)
plt.ylabel("M")
plt.legend()
plt.savefig("agregacion.png")
plt.show()
```

2. Ejecútalo (tarda unos 20 segundos):

```
python agregacion.py
```

El programa imprime un VaR 99 % de 60,4 M y un ES 99 % de 84,7 M, y esta tabla:

| riesgo | ES aislado | Euler | Euler / aislado |
|---|---|---|---|
| mercado | 21,7 | 14,4 | 0,66 |
| crédito | 66,7 | 64,0 | 0,96 |
| operacional | 15,8 | 6,3 | 0,40 |
| suma | 104,3 | 84,7 |  |

**Qué observar:** qué riesgo aporta una contribución más cercana a su ES aislado. Es crédito (0,96): domina la cola del total, así que casi no se diversifica. Cambia `nu` a 30 y compara las proporciones.

> **En la práctica.** En un banco, estas cuentas viven en el motor de **capital económico**: recibe las distribuciones de pérdidas de los sistemas de mercado, crédito y operacional, las junta con la dependencia elegida por un comité y devuelve contribuciones por negocio para el presupuesto, los límites y los precios ([cap. 21](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html)). El reto es menos la fórmula que el acuerdo: qué matriz, qué marginales y quién paga. El informe del Foro Conjunto (*Joint Forum*) sobre [agregación de riesgos](https://www.bis.org/publ/joint25.htm) y el del Comité de Basilea sobre [capital económico](https://www.bis.org/publ/bcbs152.htm) describen las prácticas y sus debilidades. Para seguir en la empresa, ver [Gestión de riesgos](https://aaramirez.github.io/gestion-de-riesgos/temario.html).

## Ejercicios

**Ejercicio 17.1** ★☆☆. Calcula el capital total del banco si $\rho$ entre mercado y crédito es 0,8 y las otras dos siguen en 0,2.

**Pista.** Solo cambia el término $2\rho_{12}k_1k_2$ de [(17.1)](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#eq:rf17-raiz).

**Solución.** $k^\top Rk=13\,624+2\cdot0{,}3\cdot2\,700=15\,244$, así que $K=123{,}5$ M.

**Ejercicio 17.2** ★☆☆. Calcula las contribuciones de Euler por tipo de riesgo con la matriz del banco.

**Pista.** $A_i=k_i(Rk)_i/K_{\text{agr}}$.

**Solución.** $Rk=(80{,}2;\,110{,}2;\,50)$, y $A=(20{,}61;\,84{,}97;\,11{,}14)$ M, que suman 116,72.

**Ejercicio 17.3** ★☆☆. El negocio de personas pide 3 M más de resultado sin cambiar el riesgo. ¿Cuánto cambia el RAROC del banco?

**Pista.** Solo cambia el numerador.

**Solución.** $(13{,}5+3)/85{,}16=19{,}4\,\%$, desde 15,85 %.

**Ejercicio 17.4** ★★☆. Demuestra que $\sqrt{k^\top Rk}\le\sum_ik_i$ si $k_i\ge0$ y $|\rho_{ij}|\le1$, y di cuándo hay igualdad.

**Pista.** Expande $(\sum k_i)^2$.

**Solución.** $(\sum k_i)^2-k^\top Rk=\sum_{i,j}(1-\rho_{ij})k_ik_j\ge0$. Hay igualdad si $\rho_{ij}=1$ para todo par con $k_ik_j>0$.

**Ejercicio 17.5** ★★☆. Demuestra que $\partial K_{\text{agr}}/\partial\rho_{12}=k_1k_2/K_{\text{agr}}$ y úsalo para aproximar el efecto de subir 0,25 cada correlación del banco.

**Pista.** Deriva la raíz; $\rho_{12}$ aparece dos veces.

**Solución.** $\partial K^2/\partial\rho_{12}=2k_1k_2$, así que $\partial K/\partial\rho_{12}=k_1k_2/K$. Con $0{,}25$: mercado–crédito $0{,}25\cdot2\,700/116{,}72=5{,}78$ (exacto 5,65), mercado–operacional 1,67 (1,66) y crédito–operacional 5,01 (4,91).

**Ejercicio 17.6** ★★☆. Con los negocios del banco, ¿cuál es el capital si tesorería desaparece? Verifica la contribución incremental.

**Pista.** Quita la fila y la columna de tesorería.

**Solución.** $r=3{,}0902\sqrt{225+144+216}=74{,}74$ M, y $85{,}16-74{,}74=10{,}42$.

**Ejercicio 17.7** ★★☆. Aplica [Teorema 17.14](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-compatible): ¿conviene crecer personas, cuyo RAROC de Euler es 19,73 %?

**Pista.** Compara con 15,85 %.

**Solución.** Sí: su RAROC supera el del banco, así que una pequeña expansión lo sube. Cuando crece mucho, su contribución por unidad también sube y la ventaja se reduce.

**Ejercicio 17.8** ★★★. Demuestra que, en el caso $r(w)=z\sqrt{w^\top Cw}$ con $C$ semidefinida positiva, $r$ es convexa.

**Pista.** $\sqrt{w^\top Cw}$ es la norma euclídea de $C^{1/2}w$.

**Solución.** $r(w)=z\lVert C^{1/2}w\rVert$. Una norma cumple la desigualdad triangular y es homogénea, así que $r(tu+(1-t)v)\le t\,r(u)+(1-t)\,r(v)$.

**Ejercicio 17.9** ★★★. Sea $d=2$ con $L_1,L_2$ uniformes en $(0,1)$. Halla el peor $\operatorname{VaR}_\alpha$ de la suma y compáralo con la suma de los VaR.

**Pista.** Acopla al revés una cola algo más ancha: $L_2=1+\alpha-\varepsilon-L_1$ cuando $L_1>\alpha-\varepsilon$.

**Solución.** La suma de los VaR es $2\alpha$. Toma $L_2=L_1$ si $L_1\le\alpha-\varepsilon$ y $L_2=1+\alpha-\varepsilon-L_1$ en otro caso; las dos siguen siendo uniformes. La suma vale $1+\alpha-\varepsilon$ con probabilidad $1-\alpha+\varepsilon$ y queda por debajo de ese valor en el resto, así que $\operatorname{VaR}_\alpha(S)=1+\alpha-\varepsilon$. Con $\varepsilon\to0$ se llega a $1+\alpha>2\alpha$. La cota de [Proposición 17.7](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-cota-es) da $2\cdot(1+\alpha)/2=1+\alpha$: el peor VaR la iguala.

## Con la IA

### Prompt para la IA: Cuestiona mi agregación

```
Te doy mis capitales por riesgo, mi matriz de correlación y mis contribuciones por negocio. Actúa como validador independiente: pregúntame, de una en una, de dónde sale cada correlación, qué pasa con una cópula de cola pesada y qué negocio cambia de signo en el RAROC si cambio la regla de asignación. No inventes cifras.
```

## La idea clave

Sumar los capitales aislados supone que todo sale mal a la vez; la raíz cuadrada exige elipticidad; la cópula deja elegir las colas, y el peor caso puede pasar de la suma. Repartir es otra decisión: la regla proporcional no ve la diversificación, la incremental no suma y la de Euler reparte el total sin sobrar ni faltar. Con el Banco Ejemplo, Euler dice que empresas no paga su capital (10,9 % frente a 12 %) y tesorería sí.

*Las contribuciones de Euler reparten el capital total de forma que suman exactamente y premian a quien diversifica.*

## Pruébate

### Pruébate

- **¿Cuándo es exacta la fórmula de la raíz cuadrada?**
  Respuesta: Cuando las pérdidas son elípticas (por ejemplo, normales conjuntas) con medias centradas y los capitales usan el mismo nivel.
- **¿El VaR de la suma puede superar la suma de los VaR?**
  Respuesta: Sí, con ciertas dependencias o colas pesadas; el ES no.
- **¿Por qué la asignación incremental no suma el total?**
  Respuesta: Porque mide lo que se ahorra al quitar un negocio entero, y con subaditividad esos ahorros suman menos que el total.
- **¿Qué es la contribución de un negocio al ES?**
  Respuesta: La media de su pérdida en los años en que la pérdida total supera su VaR.
- **¿Contra qué se compara el RAROC para saber si crear valor?**
  Respuesta: Contra el costo del capital.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué pide el pilar 2 del marco de Basilea al banco sobre su capital económico?
   Pista: busca «internal capital adequacy assessment process».
2. ¿Cómo valida un banco su modelo de capital económico si casi no tiene datos de la cola?
   Pista: busca «economic capital model validation».
3. ¿Qué es el costo del capital y cómo lo estima un banco (por ejemplo, con el modelo de valoración de activos de capital)?
   Pista: busca «cost of equity banks».
4. ¿Qué son las cópulas jerárquicas o anidadas para agregar muchos riesgos?
   Pista: busca «hierarchical Archimedean copulas aggregation».
5. ¿Cómo se usa el valor de Shapley para asignar capital y en qué se diferencia de Euler?
   Pista: busca «Shapley value capital allocation».

## Para saber más

### Para saber más

- [Tasche: Capital Allocation to Business Units and Sub-Portfolios: the Euler Principle](https://arxiv.org/abs/0708.2542) · la teoría y la estimación de las contribuciones
- [Embrechts, Puccetti y Rüschendorf: Model uncertainty and VaR aggregation](https://doi.org/10.1016/j.jbankfin.2013.03.014) · el reordenamiento y las cotas
- [Algoritmo de reordenamiento](https://sites.google.com/site/rearrangementalgorithm/) · artículos y código del algoritmo
- [Joint Forum: Developments in Modelling Risk Aggregation](https://www.bis.org/publ/joint25.htm) · cómo agregan bancos y aseguradoras
- [Comité de Basilea: capital económico, prácticas y problemas](https://www.bis.org/publ/bcbs152.htm) · los supuestos que se discuten
- [Paquete qrmtools de R](https://cran.r-project.org/package=qrmtools) · RA(), alloc_np() y agregación
- [Teoría del riesgo, cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html) · la fórmula estándar de Solvencia II
