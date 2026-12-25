---
titulo: "Elasticidad de la demanda y optimización de precios con restricciones en banca y seguros"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 21 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Elasticidad de la demanda y optimización de precios con restricciones en banca y seguros

*Banco Ejemplo sabe medir la probabilidad de que un cliente no pague. Falta la última decisión: a qué tasa ofrecerle el crédito. Una tasa alta deja más margen y menos clientes; una baja, al revés. El capítulo estima cuánto responde cada cliente al precio, explica por qué los datos de siempre pueden engañar, calcula el precio que maximiza el margen ajustado por riesgo y lo somete a las restricciones de volumen, de pérdida esperada, de equidad y de la regulación.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los veinte capítulos anteriores midieron pérdidas: en la mesa, en los créditos, en las operaciones, en el balance. El último usa esas medidas para **decidir**. La **probabilidad de incumplimiento** (PD, *probability of default*) del [cap. 10](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html), la **pérdida dado el incumplimiento** (LGD, *loss given default*) del [cap. 9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html) y el costo de fondeo (aquí un dato; el balance que lo genera está en el [cap. 16](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html)) entran en una sola cuenta: el precio.

**Observación 21.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares de activos; **Fausto Arismendi**, su director de riesgos, pregunta a qué tasa conviene ofrecer un crédito de consumo de 10 000 dólares a un año. La aseguradora **Seguros Ejemplo**, también ficticia, quiere fijar la prima anual de su póliza de auto. Los datos son simulados y están en [`rf.py`](https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py).

> **Imagínalo así.** Un puesto de jugos a la salida del metro. Si sube el precio, gana más por vaso y vende menos vasos. La pregunta es cuál precio deja más dinero al final del día. Un banco tiene además una complicación: algunos clientes no devuelven el vaso.

## Elasticidad precio de la demanda: definición, elasticidad constante y la regla del margen inverso a la elasticidad (demostración)

Sea $Q(p)$ la cantidad que se vende al precio $p$ (vasos, créditos, pólizas). Lo que importa no es cuántas unidades se pierden al subir el precio, sino qué **fracción** de ellas se pierde por cada fracción de subida.

**Definición 21.2** (elasticidad precio de la demanda). Si $Q>0$ es derivable, la **elasticidad precio de la demanda** (*price elasticity of demand*) en $p$ es

$$
\varepsilon(p)=\frac{p\,Q'(p)}{Q(p)}=\frac{d\ln Q}{d\ln p}.\tag{21.1}
$$

Como la demanda baja al subir el precio, $\varepsilon<0$. La demanda es **elástica** si $|\varepsilon|>1$ e **inelástica** si $|\varepsilon|<1$.

Una elasticidad de −2 quiere decir que un 1 % más de precio quita cerca de un 2 % de las ventas. El ingreso $pQ(p)$ tiene derivada $Q(p)\,(1+\varepsilon)$: subir el precio aumenta el ingreso solo si la demanda es inelástica.

**Teorema 21.3** (la regla del margen inverso a la elasticidad). Sea $c>0$ el costo por unidad y $\pi(p)=(p-c)\,Q(p)$ la ganancia. Si $\pi$ alcanza un máximo en un $p^*>c$, entonces

$$
\frac{p^*-c}{p^*}=\frac{1}{|\varepsilon(p^*)|},\tag{21.2}
$$

y en particular $|\varepsilon(p^*)|>1$. Si la elasticidad es constante, $Q(p)=Ap^{-\eta}$ con $\eta>0$, el máximo existe solo si $\eta>1$ y es $p^*=\eta c/(\eta-1)$.

La idea: en el máximo, lo que se gana por unidad extra de precio se compensa con las ventas que se pierden.

**Demostración · [Teorema 21.3](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-inverso).** En un máximo interior la derivada se anula: $\pi'(p^*)=Q(p^*)+(p^*-c)\,Q'(p^*)=0$. Dividiendo por $Q(p^*)$ y multiplicando por $p^*$, $p^*+(p^*-c)\,\varepsilon(p^*)=0$, es decir, $(p^*-c)/p^*=-1/\varepsilon(p^*)$. El lado izquierdo es menor que 1, luego $|\varepsilon|>1$.

Con $Q=Ap^{-\eta}$, la derivada es $\pi'(p)=Ap^{-\eta-1}\bigl[(1-\eta)p+\eta c\bigr]$. Si $\eta>1$, el corchete es positivo antes de $p^*=\eta c/(\eta-1)$ y negativo después: es el único máximo. Si $\eta\le1$, el corchete es positivo para todo $p>0$, la ganancia crece siempre y no hay máximo. $\blacksquare$

∎

Por ejemplo, con costo $c=8$ y elasticidad 2,1, el precio es $2{,}1\cdot8/1{,}1=15{,}27$. El cociente de [(21.2)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-lerner) es el **índice de Lerner** (*Lerner index*), que mide el poder de fijar precio.

*Diagrama: **Elasticidad constante.** Con elasticidad mayor que 1 hay un precio que maximiza la ganancia; con menor que 1, el modelo dice «sube siempre», y eso delata al modelo antes que al mercado.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-1))

## Demanda de un crédito o de una póliza como elección binaria: el modelo logit de aceptación y su elasticidad (la regresión logística está en Modelos lineales)

Cada cliente recibe una oferta con una tasa $r$ (en %) y la acepta o no. Supón que el atractivo de aceptar es $U=a-br+e$, donde $a$ resume lo que no es la tasa, $b>0$ es la **sensibilidad al precio** y $e$ es un término aleatorio logístico; acepta si $U>0$.

**Definición 21.4** (modelo logit de aceptación). La **probabilidad de aceptación** (*take-up probability*) es

$$
\begin{gathered}P(r)=\Lambda(a-br)\\ =\frac{1}{1+e^{-(a-br)}},\\ b>0,\end{gathered}\tag{21.3}
$$

donde $\Lambda$ es la función logística. Este es el **modelo logit** (*logit model*). Su estimación por máxima verosimilitud es la [regresión logística](https://aaramirez.github.io/mate-modelos-lineales/11-regresion-logistica-y-glm.html).

Banco Ejemplo usa $a=4{,}2$ y $b=0{,}30$ por punto de tasa. Con esas cifras, a 14 % acepta exactamente la mitad.

> **Laboratorio interactivo: Curva de aceptación: mueve los coeficientes del logit y la tasa ofrecida y mira la probabilidad de aceptación y la elasticidad en cada punto**
>
> **Apuesta antes**: de 14 a 15 % la tasa sube un 7 % en proporción. ¿En qué proporción cae la probabilidad de aceptar? Después sube $b$ y mira qué le pasa a la elasticidad.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-lab-1

**Proposición 21.5** (la elasticidad del logit). En el modelo [(21.3)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-logit), $P'(r)=-bP(1-P)$ y la elasticidad es

$$
\varepsilon(r)=-b\,r\,\bigl(1-P(r)\bigr).\tag{21.4}
$$

Su valor absoluto crece estrictamente con $r>0$, de 0 a infinito.

**Demostración · [Proposición 21.5](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-elast-logit).** Como $\Lambda'=\Lambda(1-\Lambda)$, la regla de la cadena da $P'=-bP(1-P)$. Entonces $\varepsilon=rP'/P=-br(1-P)$. Para $r>0$, $br$ y $1-P(r)$ son positivos y crecientes, así que su producto crece; tiende a 0 en $r=0$ y a infinito cuando $r\to\infty$. $\blacksquare$

∎

A 14 % la elasticidad es $-0{,}30\cdot14\cdot0{,}5=-2{,}1$: la demanda es elástica. A 12 % es −1,28 y a 16 %, −3,10. No es constante: el mismo punto de más cuesta más clientes cuando la tasa ya es alta.

*Diagrama: **Dos curvas del mismo modelo.** La probabilidad cae en forma de S; la elasticidad crece sin parar. La elasticidad vale 1 en 11,16 %: por debajo, subir la tasa aumentaría el ingreso aun sin mirar costos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-2))

## Logit multinomial entre productos o competidores: la independencia de alternativas irrelevantes y sus límites

El cliente no elige entre «sí» y «no» a secas: compara con otras ofertas. Con $J$ ofertas y la opción de no tomar el crédito, la utilidad de cada una es $U_j=V_j+e_j$, con $V_0=0$ para no tomarlo, y elige la mayor.

**Teorema 21.6** (el logit multinomial). Si los $e_j$ son independientes con distribución de Gumbel, $F(e)=\exp(-e^{-e})$, entonces la probabilidad de elegir $j$ es

$$
P_j=\frac{e^{V_j}}{\sum_{k}e^{V_k}} .\tag{21.5}
$$

**Demostración · [Teorema 21.6](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-multinomial).** Se elige $j$ si $e_k<e_j+V_j-V_k$ para todo $k\ne j$. Condicionando en $e_j=e$,

$$
\begin{gathered}P_j=\int_{-\infty}^{\infty}f(e)\\ \times\prod_{k\ne j}F(e+V_j-V_k)\,de,\\ f(e)=e^{-e}F(e).\end{gathered}
$$

El integrando es $e^{-e}\exp\bigl(-e^{-e}S_j\bigr)$, con $S_j=\sum_ke^{-(V_j-V_k)}$ (el término $k=j$ es el 1 que aporta $f$). Con $t=e^{-e}$, $dt=-e^{-e}de$ y $P_j=\int_0^\infty e^{-tS_j}dt=1/S_j$, que es [(21.5)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-multi). $\blacksquare$

∎

Con dos opciones ($j=1$ y no tomarlo) se recupera el logit binario con $V_1=a-br$. Para la comparación, pon $V_j=4{,}2-0{,}30\,r_j$ y tres ofertas: Banco Ejemplo a 14 %, un competidor A a 13,5 % y un competidor B a 16 % (cifras supuestas). Quedan 26,9 %, 31,3 % y 14,8 %; sin crédito, 26,9 %.

**Proposición 21.7** (independencia de alternativas irrelevantes). En el logit multinomial, $P_j/P_k=e^{V_j-V_k}$ no depende de las demás ofertas. Si $V_j=a_j-br_j$, la elasticidad cruzada de $P_k$ respecto de la tasa de $j\ne k$ es $br_jP_j$, la **misma para todo** $k$.

**Demostración · [Proposición 21.7](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-iia).** El cociente sale de dividir [(21.5)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-multi) para $j$ y para $k$: el denominador se cancela. Para la elasticidad, $\ln P_k=V_k-\ln\sum_me^{V_m}$, y al derivar respecto de $r_j$ queda $\partial\ln P_k/\partial r_j=-e^{V_j}(-b)/\sum_me^{V_m}=bP_j$. Multiplicando por $r_j$ sale $br_jP_j$, que no depende de $k$. $\blacksquare$

∎

Es la **independencia de alternativas irrelevantes** (IIA, *independence of irrelevant alternatives*). Cómoda para estimar, y a veces absurda. Si aparece una copia exacta de A, el logit quita a todos la misma fracción: Banco Ejemplo pasa de 26,9 a 20,5 %, A de 31,3 a 23,8 % (igual que su copia) y «sin crédito» de 26,9 a 20,5 %. En la realidad la copia debería robar sobre todo a A.

*Diagrama: **Una copia que no debería pesar tanto.** Con la copia de A, los demás pierden en la misma proporción.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-3))

Las salidas habituales son el **logit anidado** (*nested logit*), que agrupa ofertas parecidas en nidos, y el **logit mixto** (*mixed logit*), que deja variar $b$ entre clientes.

## Endogeneidad del precio: por qué los datos históricos sesgan la elasticidad, experimentos aleatorios de precio y variables instrumentales

Lo natural es ajustar el logit a las ofertas pasadas. El banco tiene 8 000: en 5 000 la tasa la puso el proceso de siempre y en 3 000 se sorteó entre 9 y 20 %. En el modelo que generó los datos, la sensibilidad verdadera es la misma, $b=0{,}30$.

> **Laboratorio interactivo: Sesgo por endogeneidad: compara la elasticidad estimada con precios históricos y con un experimento aleatorio sobre los mismos clientes simulados con semilla**
>
> **Apuesta antes** el signo y el tamaño del coeficiente de la tasa con precios históricos. Después pon en cero la subida de tasa por urgencia y mira qué cambia.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-lab-2

Con las ofertas del banco, un logit con la tasa y la PD da un coeficiente **positivo**, $+0{,}139$ (error estándar 0,016), en el histórico, y $-0{,}256$ (0,013) en el experimento. Según los datos viejos, subir la tasa atraería clientes y el margen no tendría tope. El motivo es la **endogeneidad** (*endogeneity*): el precio depende de algo que también mueve la demanda y que no está en los datos. Aquí es la **urgencia**: quien la tiene recibe una tasa más alta y acepta más.

*Diagrama: **Por qué los datos viejos mienten.** El camino por la urgencia se suma al efecto de la tasa. El sorteo corta la flecha que llega a la tasa.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-4))

*Diagrama: **Las 8 000 ofertas, por tramos de tasa.** El tamaño del punto crece con el número de ofertas; los tramos con menos de 40 no se dibujan.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-5))

La versión **probit** (*probit model*: error normal en vez de logístico, con $\Phi$ en lugar de $\Lambda$) da el sesgo exacto.

**Teorema 21.8** (el sesgo de un precio endógeno). Sea $y=1$ si $\alpha-\beta r+\gamma u+e>0$, con $e\sim N(0,1)$ independiente de $(r,u)$, y $u\mid r\sim N(\kappa(r-\mu),\tau^2)$. Entonces

$$
\begin{gathered}P(y=1\mid r)=\Phi(z),\\ z=\\ \frac{\alpha+(\gamma\kappa-\beta)\,r-\gamma\kappa\mu}{\sqrt{1+\gamma^2\tau^2}}.\end{gathered}\tag{21.6}
$$

**Demostración · [Teorema 21.8](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-sesgo).** Dado $r$, la suma $\gamma u+e$ es normal con media $\gamma\kappa(r-\mu)$ y varianza $1+\gamma^2\tau^2$. Entonces $P(y=1\mid r)$ es la probabilidad de que esa normal supere $-(\alpha-\beta r)$; al estandarizar queda [(21.6)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-sesgo). $\blacksquare$

∎

El estimador no converge a $-\beta$ sino a $(\gamma\kappa-\beta)/\sqrt{1+\gamma^2\tau^2}$. Hay dos efectos:

- **El sesgo** $\gamma\kappa$: si el precio sube con la urgencia ($\kappa>0$) y la urgencia sube la aceptación ($\gamma>0$), el coeficiente se corre hacia arriba y puede cambiar de signo.
- **La atenuación** $1/\sqrt{1+\gamma^2\tau^2}$: existe **aun con el precio sorteado** ($\kappa=0$), porque lo no observado dispersa las respuestas.

En el logit la fórmula es aproximada: se usa reemplazando $\tau$ por $c\,\tau$ con $c=16\sqrt3/(15\pi)\approx0{,}588$. Con las cifras del generador ($\beta=0{,}30$, $\gamma=0{,}9$, $\kappa=0{,}5$, $\tau^2=0{,}2$ en el histórico; $\kappa=0$, $\tau^2=1$ en el experimento) se predice $+0{,}146$ y $-0{,}265$, cerca de lo estimado. Que el experimento dé −0,256 y no −0,30 no es un error: es la sensibilidad **promedio** de clientes distintos, que es la que sirve para fijar un precio común a ellos.

### Experimentos e instrumentos

El remedio directo es el **experimento aleatorio de precio** (*randomized price experiment*): sortear la tasa dentro de límites aceptables, con un número de ofertas suficiente y una regla escrita. La alternativa es una **variable instrumental** (*instrumental variable*): algo que mueve el precio y no la demanda por ningún otro camino, por ejemplo un descuento de campaña asignado sin mirar al cliente.

**Proposición 21.9** (el estimador con un instrumento). Si $y=\alpha-\beta r+w$, con $\operatorname{Cov}(z,w)=0$ y $\operatorname{Cov}(z,r)\ne0$, entonces

$$
-\beta=\frac{\operatorname{Cov}(z,y)}{\operatorname{Cov}(z,r)} .\tag{21.7}
$$

**Demostración · [Proposición 21.9](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-instrumento).** $\operatorname{Cov}(z,y)=-\beta\operatorname{Cov}(z,r)+\operatorname{Cov}(z,w)$ y el último término es cero. $\blacksquare$

∎

En el logit se usa la **función de control** (*control function*): se regresa la tasa sobre el instrumento y las variables observadas y se agrega el residuo al logit, para que absorba la parte de la tasa que viene de lo no observado. En una simulación propia de 20 000 ofertas con un descuento sorteado, el logit corriente da $-0{,}05$ y la función de control, $-0{,}29$. La teoría de los instrumentos está en [Econometría](https://aaramirez.github.io/mate-econometria/07-variables-instrumentales.html).

## El precio óptimo de un cliente: margen ajustado por riesgo (PD, LGD y costo de fondeo, o siniestralidad esperada) por probabilidad de aceptación, y la condición de primer orden en el logit (demostración)

Para un crédito a un año, con PD, LGD $\ell=0{,}5$ y costo de fondeo y operación $f=6$ puntos: si paga, el banco cobra $r$; si no, pierde $\ell$ del capital y no cobra interés. El margen esperado, en puntos sobre el monto, es

$$
\begin{gathered}m(r)=(1-\mathrm{PD})\,r\\ {}-100\,\mathrm{PD}\,\ell-f\\ =(1-\mathrm{PD})(r-r_0),\\ r_0=\frac{100\,\mathrm{PD}\,\ell+f}{1-\mathrm{PD}},\end{gathered}\tag{21.8}
$$

con $r_0$ la **tasa de equilibrio** (*break-even rate*). Un punto de 10 000 dólares son 100 dólares. Lo que el banco optimiza es el margen por oferta: margen por aceptado **por** probabilidad de aceptar,

$$
\pi(r)=m(r)\,P(r).
$$

Para la póliza, $m(p)=p-C$, con $C=360$ dólares la **siniestralidad esperada** (el costo de siniestros que se espera pagar).

*Diagrama: **Del experimento al precio.** Cada paso tiene su capítulo: el riesgo, el logit, la optimización y las reglas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-6))

> **Laboratorio interactivo: Margen por probabilidad: mueve el precio de un crédito y mira la curva del margen esperado y su máximo, que cambia con la PD del cliente**
>
> Primero busca a mano la mejor tasa para PD 3 %. **Apuesta antes**: si la PD pasa a 10 %, la tasa de equilibrio sube 4,5 puntos. ¿Cuánto sube la tasa óptima?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-lab-3

**Teorema 21.10** (el precio óptimo en el logit). Con $P(r)=\Lambda(a-br)$ y $\mathrm{PD}<1$, $\pi$ tiene un único máximo $r^*>r_0$, solución de

$$
r^*-r_0=\frac{1}{b\,\bigl(1-P(r^*)\bigr)},\tag{21.9}
$$

que en forma cerrada es

$$
\begin{gathered}r^*=r_0+\frac{1+W(z)}{b},\\ z=e^{\,a-br_0-1},\end{gathered}\tag{21.10}
$$

donde $W$ es la función de Lambert, la inversa de $x\mapsto xe^x$ para $x\ge0$. Además $\pi$ crece antes de $r^*$ y decrece después.

**Demostración · [Teorema 21.10](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-optimo).** Derivando y usando $P'=-bP(1-P)$,

$$
\begin{gathered}\pi'(r)=(1-\mathrm{PD})\,P(r)\\ \times\bigl[1-b\,(r-r_0)\,(1-P(r))\bigr].\end{gathered}
$$

Sea $g$ el corchete. Si $r\le r_0$, $g\ge1>0$. Si $r>r_0$, $r-r_0$ y $1-P$ son positivos y crecientes, así que $g$ decrece estrictamente, desde $1$ en $r_0$ hasta $-\infty$. Hay un único cero, con $\pi'>0$ antes y $\pi'<0$ después, y es [(21.9)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-foc).

Como $1/(1-P)=1+e^{a-br}$, la condición es $b(r-r_0)=1+e^{a-br}$. Con $v=b(r-r_0)-1$, queda $v=e^{a-br_0-1-v}$, es decir, $ve^v=e^{a-br_0-1}$, de donde $v=W(e^{a-br_0-1})$. $\blacksquare$

∎

Es la regla del margen inverso escrita para el logit: $(r^*-r_0)/r^*=1/|\varepsilon(r^*)|$.

**Corolario 21.11** (cuánto del costo pasa al precio)

$$
\begin{gathered}\frac{dr^*}{dr_0}=1-P(r^*)\\ \in(0,1).\end{gathered}\tag{21.11}
$$

**Demostración · [Corolario 21.11](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-traslado).** Deriva $b(r^*-r_0)=1+e^{a-br^*}$ respecto de $r_0$: $b(r^{*\prime}-1)=-be^{a-br^*}r^{*\prime}$, de donde $r^{*\prime}=1/(1+e^{a-br^*})=1-P(r^*)$. $\blacksquare$

∎

Para los cuatro tipos de cliente del capítulo:

| PD | $r_0$ (%) | $r^*$ (%) | aceptación | margen por aceptado (puntos) | margen por oferta (dólares) |
|---|---|---|---|---|---|
| 1 % | 6,57 | 13,63 | 52,8 % | 6,99 | 369,07 |
| 3 % | 7,73 | 14,20 | 48,5 % | 6,28 | 304,29 |
| 5 % | 8,95 | 14,86 | 43,6 % | 5,61 | 244,82 |
| 10 % | 12,22 | 16,94 | 29,3 % | 4,24 | 124,31 |

El banco no traslada todo el riesgo: entre PD 3 y 10 %, el equilibrio sube 4,49 puntos y la tasa, 2,73. El resto lo absorbe el margen, porque cobrarlo ahuyentaría demasiados clientes.

*Diagrama: **Cuatro clientes, cuatro máximos.** Con más PD la curva baja y su cima se corre a la derecha, menos de lo que sube el costo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-7))

Con el logit **estimado** en el experimento ($b=0{,}256$), el óptimo para PD 3 % sería 14,61 %, y con las cifras verdaderas daría 303,13 dólares, apenas 1 menos que el máximo: la cima es plana. Con el logit histórico no hay óptimo, y «subir a 26 %» dejaría 47,13 dólares: el error está en el signo.

## Optimización de la cartera con restricciones: volumen mínimo, siniestralidad o pérdida esperada máxima, multiplicadores de Lagrange y su lectura como precio sombra (demostración de las condiciones de Karush-Kuhn-Tucker)

Fausto no quiere el óptimo de cada cliente por separado: tiene una meta de colocación, un límite de pérdida y una tasa máxima. Con $n_i$ ofertas a clientes del tipo $i$, $P_i(r_i)$ su aceptación y $c_i=100\,\mathrm{PD}_i\,\ell$ su pérdida esperada en puntos, el problema es maximizar $\sum_in_im_i(r_i)P_i(r_i)$ con

$$
\begin{gathered}\sum_in_iP_i\ge V,\\ \sum_in_iP_i\,(c_i-\bar c)\le0,\\ r_i\le\bar r ,\end{gathered}\tag{21.12}
$$

es decir, al menos $V$ créditos aceptados, pérdida esperada media de los aceptados no mayor que $\bar c$ y tasa máxima $\bar r$.

Toma cuatro tipos de cliente, los de la tabla, con 1 000 ofertas cada uno. Sin restricciones aceptan 1 742 y el margen es 1 042 492 dólares.

> **Laboratorio interactivo: Precio sombra: fija una meta de volumen y mira cómo baja el precio óptimo y cuánto margen cuesta cada unidad adicional de la restricción**
>
> **Apuesta antes**: para colocar más, ¿a qué cliente conviene bajarle más la tasa? Luego baja la tasa máxima y mira qué pasa con el multiplicador.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-lab-4

### Las condiciones de Karush-Kuhn-Tucker

Son las condiciones **KKT** (Karush-Kuhn-Tucker). Escribe un problema general: maximizar $f(x)$ con $g_i(x)\le0$, $i=1,\dots,k$, en $\mathbb R^n$, con funciones de derivada continua. Una restricción está **activa** en $x$ si $g_i(x)=0$.

**Teorema 21.12** (Karush-Kuhn-Tucker). Sea $x^*$ un máximo local factible en el que los gradientes de las restricciones activas son linealmente independientes. Entonces existen **multiplicadores de Lagrange** (*Lagrange multipliers*) $\lambda_i\ge0$ con

$$
\begin{gathered}\nabla f(x^*)\\ =\sum_i\lambda_i\nabla g_i(x^*),\\ \lambda_i\,g_i(x^*)=0\ \ \forall i.\end{gathered}\tag{21.13}
$$

Si además $f$ es cóncava y las $g_i$ convexas, un punto factible que cumple [(21.13)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-kkt) es un máximo **global**.

La idea: en vez de prohibir salir de la región, se castiga salir cada vez más fuerte y se mira el límite.

**Demostración · [Teorema 21.12](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-kkt).** Sea $B$ una bola cerrada centrada en $x^*$ donde $x^*$ maximiza $f$ entre los factibles, y $g_i^+=\max(g_i,0)$. Para cada entero $k$ sea $x_k$ un máximo en $B$ de

$$
\begin{gathered}F_k(x)=f(x)\\ -\frac k2\sum_i g_i^+(x)^2\\ -\frac12\|x-x^*\|^2,\end{gathered}
$$

que existe porque $B$ es compacta. Como $F_k(x_k)\ge F_k(x^*)=f(x^*)$, el castigo $\frac k2\sum g_i^+(x_k)^2\le f(x_k)-f(x^*)$ está acotado, así que $g_i^+(x_k)\to0$. Si $\bar x$ es un punto límite de $x_k$, es factible, y al pasar al límite en $F_k(x_k)\ge f(x^*)$ queda $f(\bar x)-\frac12\|\bar x-x^*\|^2\ge f(x^*)\ge f(\bar x)$. Luego $\bar x=x^*$: $x_k\to x^*$.

Para $k$ grande, $x_k$ está en el interior de $B$ y $\nabla F_k(x_k)=0$ ($g_i^{+2}$ tiene derivada continua):

$$
\begin{gathered}\nabla f(x_k)-(x_k-x^*)\\ =\sum_i\mu_i^k\,\nabla g_i(x_k),\\ \mu_i^k=k\,g_i^+(x_k)\ge0 .\end{gathered}
$$

Las restricciones inactivas en $x^*$ tienen $g_i(x_k)<0$, así que $\mu_i^k=0$. Sea $J_k$ la matriz cuyas columnas son los gradientes activos en $x_k$: por la independencia lineal en $x^*$ y la continuidad, tiene rango completo para $k$ grande, y $\mu^k=(J_k^\top J_k)^{-1}J_k^\top\bigl(\nabla f(x_k)-(x_k-x^*)\bigr)$. El lado derecho converge; su límite $\lambda\ge0$ cumple [(21.13)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-kkt).

Suficiencia: si $x$ es factible, la concavidad de $f$ y la convexidad de las $g_i$ dan

$$
\begin{gathered}f(x)-f(x^*)\\ \le\nabla f(x^*)^\top(x-x^*)\\ =\sum_i\lambda_i\nabla g_i(x^*)^\top(x-x^*)\\ \le\sum_i\lambda_i\bigl(g_i(x)-g_i(x^*)\bigr)\le0,\end{gathered}
$$

porque $\lambda_ig_i(x^*)=0$ y $g_i(x)\le0$. $\blacksquare$

∎

**Proposición 21.13** (el problema de precios es cóncavo en la aceptación). Con $q_i=P_i(r_i)$ como variable, el objetivo de [(21.12)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-cartera) es estrictamente cóncavo y las tres restricciones son lineales en $q$.

**Demostración · [Proposición 21.13](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-concava).** La tasa es $r_i(q)=(a_i-\ln\frac{q}{1-q})/b_i$. El término del cliente es $(1-\mathrm{PD}_i)\,q\,(r_i(q)-r_{0i})$. Derivando dos veces $q\,r_i(q)$ queda $-1/\bigl(b_iq(1-q)^2\bigr)<0$, y el resto es lineal. Las dos primeras restricciones son lineales en $q$; $r_i\le\bar r$ equivale a $q_i\ge P_i(\bar r)$. $\blacksquare$

∎

Por eso lo que cumple las condiciones es el óptimo global. Sean $\lambda$ el multiplicador del volumen y $\nu$ el de la pérdida. Reuniendo los términos del cliente $i$ en el lagrangiano,

$$
\begin{gathered}P_i\,(1-\mathrm{PD}_i)\,(r_i-\tilde r_{0i}),\\ \tilde r_{0i}=r_{0i}-\frac{\lambda-\nu\,(c_i-\bar c)}{1-\mathrm{PD}_i},\end{gathered}\tag{21.14}
$$

donde $\tilde r_{0i}$ es el **equilibrio ajustado**. Es el problema de un solo cliente con otra tasa de equilibrio: su solución es la de [(21.10)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-lambert) con ese valor, recortada a $\bar r$. La meta de volumen **abarata** a cada cliente en $\lambda/(1-\mathrm{PD}_i)$ puntos; el límite de pérdida encarece a los de pérdida mayor que $\bar c$ y abarata a los demás. Como el traslado es $1-P$, mayor en quien acepta poco, la tasa del cliente de más PD es la que más baja. Aquí $\lambda$ va en puntos: los 96 dólares de la tabla son $\lambda=0{,}96$.

**Proposición 21.14** (el multiplicador es el precio sombra). Sea $V^*(s)$ el máximo de $f$ con $g_i(x)\le s_i$, y supón que la solución $x(s)$ y los multiplicadores son derivables cerca de $s=0$ con el mismo conjunto activo. Entonces $\partial V^*/\partial s_i=\lambda_i$.

**Demostración · [Proposición 21.14](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-sombra).** $V^*(s)=f(x(s))$, así que $\partial V^*/\partial s_i=\nabla f^\top\partial x/\partial s_i=\sum_j\lambda_j\nabla g_j^\top\partial x/\partial s_i$. Para una activa, $g_j(x(s))=s_j$, de donde $\nabla g_j^\top\partial x/\partial s_i$ vale 1 si $j=i$ y 0 si no; las inactivas tienen $\lambda_j=0$. $\blacksquare$

∎

El multiplicador es el **precio sombra** (*shadow price*): lo que cuesta, en margen, pedir una unidad más.

| meta | tasas (PD 1, 3, 5, 10 %) | $\lambda$ (dólares por aceptado) | margen que cuesta |
|---|---|---|---|
| sin meta (1 742) | 13,63 · 14,20 · 14,86 · 16,94 | 0 | 0 |
| 1 900 | 13,18 · 13,71 · 14,31 · 16,21 | 96 | 7 557 |
| 2 000 | 12,91 · 13,40 · 13,97 · 15,75 | 160 | 20 346 |
| 2 200 | 12,36 · 12,80 · 13,29 · 14,85 | 296 | 65 736 |

Colocar 258 créditos más (un 15 %) cuesta un 2 % del margen, pero cada crédito adicional sale más caro que el anterior. Con un límite de pérdida de 1,8 % (sin límite es 2,04 %) sale $\nu=0{,}75$: la tasa del cliente de PD 10 % sube a 18,97 %, la del de PD 1 % baja a 13,18 %, se aceptan 1 652 y el margen es 1 027 534.

*Diagrama: **El costo de la meta.** La pendiente de la curva en cada punto es, con signo contrario, el multiplicador.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-8))

### Práctica (en la terminal): Simula en Python una cartera de solicitantes de crédito con PD y sensibilidad al precio distintas, estima un logit de aceptación con `statsmodels` y resuelve con `scipy.optimize.minimize` las tasas que maximizan el margen ajustado por riesgo con una meta de volumen y una tasa máxima

Trabaja en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `precios_cartera.py`.

```
"""Cap. 21: logit de aceptación y tasas óptimas con meta de volumen y tasa máxima."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import optimize

from rf import CREDITO

LGD, FONDEO = CREDITO["lgd"], CREDITO["fondeo"]     # 0,5 y 6 puntos
L = lambda x: 1 / (1 + np.exp(-x))
rng = np.random.default_rng(2026)

def solicitantes(n):
    """PD de cada uno y canal: en línea (1) compara más que oficina (0)."""
    pd_ = np.clip(rng.beta(1.6, 38, n), 0.003, 0.15)
    linea = (rng.random(n) < 0.5).astype(int)
    return pd.DataFrame({"pd": pd_, "linea": linea})

# 1) experimento: la tasa se sortea, así no depende de nada del cliente
d = solicitantes(20_000)
d["tasa"] = rng.uniform(9, 22, len(d))
sens = np.where(d["linea"] == 1, 0.40, 0.22)                      # sensibilidad verdadera
eta = np.where(d["linea"] == 1, 5.6, 3.4) - sens * d["tasa"] + 12 * (d["pd"] - 0.04)
d["acepta"] = (rng.random(len(d)) < L(eta)).astype(int)

# 2) logit de aceptación: el canal cambia la constante y la pendiente
d["tasa_linea"] = d["tasa"] * d["linea"]
X = sm.add_constant(d[["tasa", "linea", "tasa_linea", "pd"]])
m = sm.Logit(d["acepta"], X).fit(disp=0)
print(m.params.round(4).to_string())

# 3) cartera nueva de 200 solicitantes con sus coeficientes estimados
c = solicitantes(200)
p = m.params
a = (p["const"] + p["linea"] * c["linea"] + p["pd"] * c["pd"]).to_numpy()
b = -(p["tasa"] + p["tasa_linea"] * c["linea"]).to_numpy()
pdc = c["pd"].to_numpy()

def aceptacion(r):
    return L(a - b * r)

def margen(r):                                   # margen esperado total, en dólares
    return float((100 * ((1 - pdc) * r - 100 * pdc * LGD - FONDEO) * aceptacion(r)).sum())

def grad_margen(r):
    q = aceptacion(r)
    m_ = (1 - pdc) * r - 100 * pdc * LGD - FONDEO
    return 100 * ((1 - pdc) * q - m_ * b * q * (1 - q))

def resolver(meta, rmax):
    cons = []
    if meta:
        cons = [{"type": "ineq", "fun": lambda r: aceptacion(r).sum() - meta,
                 "jac": lambda r: -b * aceptacion(r) * (1 - aceptacion(r))}]
    s = optimize.minimize(lambda r: -margen(r) / 1000, np.full(len(c), 13.0), jac=lambda r: -grad_margen(r) / 1000,
                          method="SLSQP", bounds=[(6, rmax)] * len(c), constraints=cons,
                          options={"maxiter": 500, "ftol": 1e-12})
    assert s.success, s.message
    return s.x

RMAX = 17.0
libre = resolver(0, 30.0)
con_tope = resolver(0, RMAX)
META = round(aceptacion(con_tope).sum() + 10)
r = resolver(META, RMAX)

def multiplicador(r, rmax):
    """λ de la meta de volumen, leído en los clientes que no tocan la tasa máxima."""
    q = aceptacion(r)
    libres = (r < rmax - 1e-6) & (r > 6 + 1e-6)
    lam = (1 - pdc) / (b * (1 - q)) - ((1 - pdc) * r - 100 * pdc * LGD - FONDEO)
    return 100 * np.median(lam[libres])

for nombre, x, tope in (("sin restricciones", libre, 30.0), ("con tasa máxima", con_tope, RMAX),
                        ("tasa máxima y meta", r, RMAX)):
    print(f"{nombre:20s} aceptados {aceptacion(x).sum():6.1f}  margen {margen(x):9,.0f}  "
          f"tasa media {x.mean():5.2f}  en el tope {int((x > tope - 1e-6).sum())}")

lam = multiplicador(r, RMAX)
extra = (margen(resolver(META - 1, RMAX)) - margen(resolver(META + 1, RMAX))) / 2
print(f"meta: {META} aceptados; multiplicador lambda = {lam:.1f} dólares de margen por aceptado adicional")
print(f"comprobación: (margen con {META - 1} - margen con {META + 1}) / 2 = {extra:.1f} dólares")
c["tasa"] = r
c["en_tope"] = r > RMAX - 1e-6
print(c.groupby(["linea", "en_tope"]).agg(clientes=("pd", "size"), pd_media=("pd", "mean"), tasa=("tasa", "mean")).round(4))

metas = np.arange(round(aceptacion(con_tope).sum()), round(aceptacion(con_tope).sum()) + 31, 3)
plt.figure(figsize=(8, 3.6))
plt.subplot(1, 2, 1)
plt.scatter(100 * c["pd"], r, c=c["linea"], s=14)
plt.axhline(RMAX, color="black", linestyle=":")
plt.xlabel("PD (%)")
plt.ylabel("tasa óptima (%)")
plt.subplot(1, 2, 2)
plt.plot(metas, [margen(resolver(k, RMAX)) / 1000 for k in metas])
plt.xlabel("meta de aceptados")
plt.ylabel("margen (miles de dólares)")
plt.tight_layout()
plt.savefig("precios_cartera.png", dpi=120)
plt.show()
```

2. Córrelo (tarda unos 20 segundos).

```
# Windows
python precios_cartera.py

# macOS y Linux
python3 precios_cartera.py
```

**Qué observar:** el multiplicador de la meta de volumen y qué clientes quedan en la tasa máxima. Los coeficientes estimados quedan cerca de los del generador (pendiente 0,22 en oficina y 0,40 en línea). Con tasa máxima de 17 %, 36 clientes tocan el tope; al pedir 109 aceptados bajan a 20, casi todos de oficina (19 con PD media 8,3 %) y solo uno en línea: quien compara poco y tiene PD alta es el que el banco querría cobrar más. El multiplicador, 153,4 dólares, coincide con lo que cae el margen por cada unidad que sube la meta.

## Equidad: prohibición de variables protegidas, discriminación indirecta por variables sustitutas y medidas de paridad (la equidad en modelos de aprendizaje automático está en IA responsable)

Una **variable protegida** (*protected attribute*) es una característica que la ley no deja usar para el precio o la decisión, como el sexo o el origen. En los seguros de la Unión Europea (UE), el Tribunal de Justicia resolvió en 2011 (caso *Test-Achats*, C-236/09) que el sexo no puede diferenciar primas ni prestaciones desde el 21 de diciembre de 2012. La prohibición de usar la variable no basta.

Banco Ejemplo supone dos grupos de igual tamaño y PD 3 %: el A compara más ($b=0{,}36$) y el B, menos ($b=0{,}24$). Una **variable sustituta** (*proxy variable*), como el barrio, está correlacionada $\rho$ con el grupo.

> **Laboratorio interactivo: Equidad a prueba: quita la variable protegida, deja una sustituta correlacionada y mira la diferencia de precio entre grupos que sobrevive**
>
> Arranca usando el grupo. **Apuesta antes**: con $\rho=0{,}5$, ¿qué parte de la diferencia sobrevive al quitarlo? Prueba después sin sustituta y con $\rho$ cerca de 1.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-lab-5

Es **discriminación indirecta** (*indirect discrimination*): el modelo no ve el grupo pero lo reconstruye a través de otra variable. Para una respuesta lineal hay una fórmula exacta.

**Teorema 21.15** (lo que sobrevive al quitar la variable protegida). Sea $G$ binaria con $P(G=1)=g\in(0,1)$, $Z$ cualquier conjunto de variables y un valor $v=\alpha+\gamma G$ que solo depende del grupo. El mejor predictor sin $G$ es $\hat v(Z)=E[v\mid Z]$, y

$$
\begin{gathered}E[\hat v\mid G=1]\\ {}-E[\hat v\mid G=0]=\gamma\,\eta^2,\\ \eta^2=\frac{\operatorname{Var}(E[G\mid Z])}{\operatorname{Var}G} .\end{gathered}\tag{21.15}
$$

**Demostración · [Teorema 21.15](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-sustituta).** Sea $h=E[G\mid Z]$, de modo que $\hat v=\alpha+\gamma h$ y $E[h]=g$. Como $h$ es función de $Z$, $E[hG]=E[h\,E[G\mid Z]]=E[h^2]$. Entonces $E[h\mid G=1]=E[h^2]/g$ y $E[h\mid G=0]=(g-E[h^2])/(1-g)$. La resta es $(E[h^2]-g^2)/\bigl(g(1-g)\bigr)=\operatorname{Var}h/\operatorname{Var}G$. $\blacksquare$

∎

El número $\eta^2$ es la **razón de correlación**: cuánto del grupo se adivina con $Z$. Para una sustituta binaria simétrica es $\rho^2$. Sirve para cualquier número de variables, y muchas variables inocentes juntas pueden adivinar el grupo casi por completo.

El precio óptimo no es lineal en lo que se predice, así que la regla es aproximada: con grupo, 12,54 % al A y 16,81 % al B (4,27 puntos de diferencia); con la sustituta y $\rho=0{,}5$ quedan 1,26 puntos, el 29 % (frente a $\rho^2=25\,\%$); con $\rho=0{,}8$, 2,93, el 69 %. Sin grupo ni sustituta, todos pagan 15,07 % y el margen por oferta baja de 336,74 a 309,21 dólares. Pero el precio común tampoco es neutro: acepta el 22,7 % del grupo A y el 64,2 % del B.

*Diagrama: **La brecha que sobrevive.** La curva del precio recalculado queda algo por encima del cuadrado de la correlación.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-9))

### Medidas de paridad

**Definición 21.16** (tres medidas de paridad). **Paridad de precio**: $E[r\mid G=1]=E[r\mid G=0]$. **Paridad de acceso**: igual proporción de aceptados en los dos grupos. **Paridad condicional**: $E[r\mid X,G=1]=E[r\mid X,G=0]$, con $X$ las variables de riesgo que se consideran legítimas (PD, plazo, garantía).

No pueden cumplirse todas a la vez salvo en casos particulares: en el ejemplo, igualar el precio separa las tasas de acceso. Elegir cuál importa es una decisión. Una propuesta para seguros (Lindholm, Richman, Tsanakas y Wüthrich, 2022) es el **precio sin discriminación** (*discrimination-free price*): estimar el costo $\mu(X,G)$ **con** el grupo y promediarlo con la distribución del grupo en la cartera, $\mu^*(X)=\sum_g\mu(X,g)\,P(G=g)$, sin usar $X$ para adivinarlo. Si el costo solo depende de $G$, $\mu^*$ es constante. Para aplicarlo hay que observar $G$ al construir el modelo, aunque luego no se use para cobrar. La equidad en modelos de decisión está en [IA responsable](https://aaramirez.github.io/ia-responsable/02-sesgo-y-equidad.html).

## Restricciones regulatorias: tasas máximas, prohibición de cobrar más en la renovación que a un cliente nuevo y topes de dispersión de precios como restricciones del problema

Las reglas entran en el problema como restricciones, y cada una tiene su multiplicador: el costo en margen de cumplirla.

**Tasa máxima.** Muchos países fijan un tope legal. Como $\pi$ sube hasta $r^*$ y baja después ([Teorema 21.10](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-optimo)), con $r\le\bar r$ el óptimo es $\min(r^*,\bar r)$; y si $\bar r<r_0$ conviene **no prestar**. Para PD 10 %, con $r_0=12{,}22\,\%$: un tope de 16 % deja 120,48 dólares por oferta, uno de 14 %, 80, y uno de 12 % saca a ese cliente del mercado. El tope protege el precio de quien consigue crédito y puede dejar sin él al más riesgoso.

**Renovación.** Las aseguradoras sabían que quien renueva compara menos, y le subían la prima cada año (*price walking*). Seguros Ejemplo estima una retención $\Lambda(6{,}5-0{,}010\,p)$ en las renovaciones y captación $\Lambda(8-0{,}020\,p)$ en los clientes nuevos, con el mismo costo de 360 dólares.

> **Laboratorio interactivo: Regla de renovación: activa la prohibición de cobrar más al cliente que renueva y mira el nuevo precio óptimo y la pérdida de margen de la cartera de seguros**
>
> **Apuesta antes**: ¿qué le pasa a la prima de los clientes nuevos al activar la regla? Luego cambia cuántos nuevos hay por cada renovación.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-lab-6

**Proposición 21.17** (la regla aprieta y los precios se juntan). Sean $\pi_R,\pi_N$ ganancias que crecen estrictamente antes de sus óptimos $p_R^*>p_N^*$ y decrecen estrictamente después, y $\delta\in[0,p_R^*-p_N^*)$. Un máximo de $\pi_R(p_R)+w\,\pi_N(p_N)$, con $w>0$ y $p_R-p_N\le\delta$, cumple $p_R=p_N+\delta$ y $p_N\in[p_N^*,p_R^*-\delta]$. En particular, con $\delta=0$, la prima común está entre las dos óptimas.

**Demostración · [Proposición 21.17](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-renovacion).** Si $p_R-p_N<\delta<p_R^*-p_N^*$, entonces $p_R<p_R^*$ o $p_N>p_N^*$. Mover un poco ese precio hacia su óptimo sigue siendo factible y gana estrictamente: contradicción. Luego $p_R=p_N+\delta$. Si $p_N<p_N^*$, entonces $p_R<p_N^*+\delta<p_R^*$ y subir los dos a la vez gana en ambos términos; el caso $p_N>p_R^*-\delta$ es simétrico. $\blacksquare$

∎

Sin regla: 609,67 dólares a las renovaciones (retiene el 59,9 %) y 434,89 a los nuevos (capta el 33,2 %). Con la prohibición y un nuevo por renovación, la prima única es 598,38: los renovados pagan 11 dólares menos y los nuevos, **163 más**. El margen por pareja baja de 174,56 a 153,71, un 11,9 %, y la captación cae al 1,9 %. La prima única queda cerca de la de renovación porque allí está casi todo el margen. Con cuatro nuevos por renovación, baja a 482,42. Las dos ganancias son de la forma de [Teorema 21.10](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-optimo), así que la proposición se aplica.

*Diagrama: **Dos cimas y una sola prima.** El máximo de la suma queda entre las dos cimas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#21-diagrama-10))

En el Reino Unido, la FCA (*Financial Conduct Authority*, la autoridad de conducta financiera) exige desde el 1 de enero de 2022 que el precio de renovación de un seguro de hogar o de auto no supere el precio equivalente para un cliente nuevo por el mismo canal (documento PS21/5).

**Topes de dispersión.** Una regla puede limitar la diferencia entre precios, $\max_ip_i-\min_ip_i\le\delta$. La proposición dice qué pasa con dos grupos: el tope se alcanza y los dos precios se mueven hacia adentro. Con $\delta=0$ se recupera el precio único. Ese tope es lineal en los precios, no en las aceptaciones: con muchos grupos hay que comprobar que el máximo es global.

> **En la práctica.** Los motores de precios de bancos y aseguradoras encadenan el modelo de riesgo, el de aceptación y un optimizador con las restricciones del negocio y de la ley, y vigilan con experimentos continuos que la elasticidad no haya cambiado. Se construyen con `statsmodels` y `scikit-learn` para los modelos y con `scipy.optimize` o solucionadores de optimización para la cartera, o se compran como plataformas comerciales de precios. La gestión en la empresa está en [Riesgos en banca y seguros](https://aaramirez.github.io/riesgos-en-banca-y-seguros/temario.html).

## Ejercicios

**Ejercicio 21.1** ★☆☆. Con $a=4{,}2$, $b=0{,}30$, calcula la aceptación y la elasticidad a 16 % y di qué hace un 1 % más de tasa.

**Pista.** $P=\Lambda(a-br)$ y [(21.4)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-elast).

**Solución.** $P=\Lambda(-0{,}6)=0{,}354$ y $\varepsilon=-0{,}30\cdot16\cdot0{,}646=-3{,}10$. Un 1 % más de tasa (16,16 %) quita cerca de un 3,1 % de los que aceptan.

**Ejercicio 21.2** ★☆☆. Un cliente tiene PD 5 %. Calcula $r_0$ y comprueba con [(21.9)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-foc) que $r^*=14{,}86$.

**Pista.** $c=100\,\mathrm{PD}\,\ell=2{,}5$ puntos.

**Solución.** $r_0=(2{,}5+6)/0{,}95=8{,}95$. En $r=14{,}86$, $P=\Lambda(4{,}2-4{,}458)=0{,}436$ y $1/(b(1-P))=1/(0{,}30\cdot0{,}564)=5{,}91$, que es $14{,}86-8{,}95$.

**Ejercicio 21.3** ★★☆. Con demanda de elasticidad constante $Q=Ap^{-\eta}$, demuestra qué hace el ingreso $pQ(p)$ al subir $p$ según $\eta$.

**Pista.** Deriva $Ap^{1-\eta}$.

**Solución.** La derivada es $A(1-\eta)p^{-\eta}$: positiva si $\eta<1$, cero si $\eta=1$ y negativa si $\eta>1$. El ingreso crece, es constante o decrece, respectivamente.

**Ejercicio 21.4** ★★☆. Demuestra que en el óptimo del logit $|\varepsilon(r^*)|=r^*/(r^*-r_0)$ y calcula el caso de PD 3 %.

**Pista.** Combina [(21.4)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-elast) con [(21.9)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-foc).

**Solución.** $|\varepsilon|=br^*(1-P)$ y $b(1-P)=1/(r^*-r_0)$, así que $|\varepsilon|=r^*/(r^*-r_0)$. Con $r^*=14{,}20$ y $r_0=7{,}73$ sale 2,20.

**Ejercicio 21.5** ★★☆. En el ejemplo de tres ofertas, el competidor B se retira. ¿Qué participación queda a Banco Ejemplo? Compara con lo que implica la IIA.

**Pista.** Divide la participación anterior por $1-P_B$.

**Solución.** $26{,}9/(1-0{,}148)=31{,}6\,\%$. Todos los que quedan, incluida la opción «sin crédito», suben en la misma proporción.

**Ejercicio 21.6** ★★☆. El banco quiere cargar al precio el capital del crédito: supón un capital de 8 % del monto con un costo de 12 % (como en el [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html)). Para PD 3 %, ¿cómo cambian $r_0$ y $r^*$?

**Pista.** El costo del capital se suma a $f$.

**Solución.** Son $0{,}12\cdot8=0{,}96$ puntos, así que $r_0=7{,}73+0{,}96/0{,}97=8{,}72$. De [(21.10)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-lambert), $r^*=14{,}73\,\%$ y la aceptación 44,5 %: sube 0,53 puntos, cerca de lo que predice el traslado: $(1-P)\cdot0{,}99\approx0{,}51$.

**Ejercicio 21.7** ★★☆. Con $g=1/2$ y una sustituta binaria con $P(Z=G)=(1+\rho)/2$, demuestra que $\eta^2=\rho^2$.

**Pista.** Calcula $E[G\mid Z]$ en los dos valores de $Z$.

**Solución.** Por simetría, $E[G\mid Z]$ vale $(1\pm\rho)/2$, con probabilidad 1/2 cada uno. Su varianza es $\rho^2/4$ y la de $G$, $1/4$: el cociente es $\rho^2$.

**Ejercicio 21.8** ★★★. Demuestra que $\ln\pi(r)$ es cóncava en $r>r_0$ y deduce de otra forma que el máximo es único.

**Pista.** $\ln\pi=\ln(1-\mathrm{PD})+\ln(r-r_0)+\ln P(r)$.

**Solución.** La segunda derivada de $\ln(r-r_0)$ es $-1/(r-r_0)^2<0$. Además $(\ln P)'=-b(1-P)$ y $(\ln P)''=bP'=-b^2P(1-P)<0$. La suma es estrictamente cóncava, tiende a $-\infty$ en $r_0$ y en el infinito, así que tiene un solo máximo, y $\ln$ no cambia dónde está.

**Ejercicio 21.9** ★★★. Demuestra que si $f$ es cóncava y las $g_i$ convexas, $V^*(s)=\max\{f(x):g(x)\le s\}$ es cóncava en $s$. ¿Qué dice del precio sombra de una meta?

**Pista.** Mezcla dos soluciones óptimas.

**Solución.** Sean $x_1,x_2$ óptimas para $s_1,s_2$ y $x_t=tx_1+(1-t)x_2$. Por convexidad, $g(x_t)\le ts_1+(1-t)s_2$; por concavidad, $V^*(ts_1+(1-t)s_2)\ge f(x_t)\ge tV^*(s_1)+(1-t)V^*(s_2)$. Entonces la derivada de $V^*$ es decreciente: cada unidad adicional de holgura vale menos, o sea que cada unidad adicional **exigida** cuesta más. Es lo que muestra la tabla de metas.

**Ejercicio 21.10** ★★☆. Con $\nu=0{,}75$ y $\bar c=1{,}8$, ¿cuánto cambia el equilibrio ajustado de los clientes de PD 1 % y 10 %?

**Pista.** [(21.14)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-ajustado) con $\lambda=0$; $c_i=50\,\mathrm{PD}_i$ en puntos.

**Solución.** El ajuste es $+\nu(c_i-\bar c)/(1-\mathrm{PD}_i)$. Para PD 1 %, $0{,}75\cdot(0{,}5-1{,}8)/0{,}99=-0{,}98$ puntos. Para PD 10 %, $0{,}75\cdot(5-1{,}8)/0{,}9=+2{,}67$. Las tasas pasan de 13,63 a 13,18 y de 16,94 a 18,97.

## Con la IA

### Prompt para la IA: Audita mi experimento de precios

```
Quiero sortear tasas para estimar la elasticidad de un crédito. Te cuento el rango, el tamaño de muestra y los grupos. Pregúntame, de una en una, qué puede romper la aleatorización, qué clientes quedan fuera, qué límites éticos y legales tengo y cómo sabré que la muestra basta. No inventes cifras.
```

### Prompt para la IA: Busca la discriminación indirecta

```
Te doy la lista de variables de mi modelo de precios. Para cada una, pregúntame si podría ser sustituta de una variable protegida, cómo lo mediría con datos y qué paridad de las tres (precio, acceso o condicional) sería la relevante.
```

## La idea clave

La elasticidad dice cuánto se pierde de demanda por subir el precio, y solo se estima bien si el precio no se decidió mirando algo que también mueve la demanda. El precio óptimo de un cliente iguala el margen que se gana por cada aceptado con la pérdida de clientes, $r^*-r_0=1/(b(1-P))$. Las metas y los límites de la cartera se traducen en un costo ajustado por cliente, y sus multiplicadores dicen cuánto cuestan. La equidad y la ley son restricciones: quitar una variable no las cumple por sí solo.

Fin del curso: en el precio, la PD, la LGD, el capital y el fondeo dejan de ser informes y pasan a ser una tasa que alguien acepta o rechaza.

*El mejor precio no es el más alto ni el más competitivo: es el que iguala el margen marginal con la pérdida de clientes, dentro de lo que la equidad y la regulación permiten.*

## Pruébate

### Pruébate

- **¿Por qué en el óptimo la demanda debe ser elástica?**
  Respuesta: Porque el margen relativo $(p-c)/p$ es menor que 1 y es igual a $1/|\varepsilon|$.
- **¿Qué significa la IIA?**
  Respuesta: Que el cociente de dos participaciones no depende de las demás ofertas.
- **¿Por qué el logit de datos históricos puede salir con la tasa positiva?**
  Respuesta: Porque la tasa se fijó mirando algo no observado, como la urgencia, que también sube la aceptación.
- **¿Cuánto del aumento de costo pasa al precio en el logit?**
  Respuesta: La fracción $1-P(r^*)$.
- **¿Qué mide el multiplicador de la meta de volumen?**
  Respuesta: El margen que cuesta un aceptado adicional.
- **¿Por qué quitar la variable protegida no basta?**
  Respuesta: Porque las sustitutas la reconstruyen; en el caso lineal sobrevive una fracción $\eta^2$ de la brecha.
- **¿Qué pasa con la prima de nuevos si se prohíbe cobrar más al renovar?**
  Respuesta: Sube, hasta igualarse con la de renovación.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la selección adversa en el precio de un crédito y por qué haría depender la PD de la tasa?
   Pista: busca «adverse selection loan pricing».
2. ¿Qué es un sistema de precios de transferencia de fondos y de dónde sale el costo de fondeo de cada crédito?
   Pista: busca «funds transfer pricing».
3. ¿Cómo se estima un logit mixto con coeficientes aleatorios?
   Pista: mira el libro de Train.
4. ¿Qué son los algoritmos de bandido para experimentar con precios sin perder tanto margen?
   Pista: busca «multi-armed bandit pricing».
5. ¿Cuántas ofertas hacen falta para estimar la sensibilidad con un error dado?
   Pista: busca «power analysis logistic regression».

## Para saber más

### Para saber más

- [Kenneth Train: Discrete Choice Methods with Simulation](https://eml.berkeley.edu/books/choice2.html) · libro en línea sobre logit, logit anidado y mixto, y endogeneidad
- [Daniel McFadden: conferencia Nobel](https://www.nobelprize.org/prizes/economic-sciences/2000/mcfadden/lecture/) · el origen de los modelos de elección discreta
- [Índice de Lerner (Wikipedia)](https://en.wikipedia.org/wiki/Lerner_index) · el margen relativo y el poder de mercado, en inglés
- [Independencia de alternativas irrelevantes (Wikipedia)](https://en.wikipedia.org/wiki/Independence_of_irrelevant_alternatives) · el ejemplo del bus rojo y el bus azul, en inglés
- [Boyd y Vandenberghe: Convex Optimization](https://web.stanford.edu/~boyd/cvxbook/) · dualidad y condiciones KKT, libro libre
- [statsmodels: Logit](https://www.statsmodels.org/stable/generated/statsmodels.discrete.discrete_model.Logit.html) · la estimación de la práctica
- [SciPy: método SLSQP](https://docs.scipy.org/doc/scipy/reference/optimize.minimize-slsqp.html) · optimización con restricciones
- [Lindholm, Richman, Tsanakas y Wüthrich: Discrimination-free insurance pricing](https://openaccess.city.ac.uk/id/eprint/26658) · el precio que no adivina la variable protegida
- [Tribunal de Justicia de la UE: nota sobre Test-Achats](https://curia.europa.eu/jcms/upload/docs/application/pdf/2011-03/cp110012en.pdf) · primas sin distinción de sexo, en inglés
- [FCA: PS21/5](https://www.fca.org.uk/publication/policy/ps21-5.pdf) · la regla británica sobre precios de renovación
- [Reglamento B de la ley de igualdad de crédito de EE. UU.](https://www.consumerfinance.gov/rules-policy/regulations/1002/) · variables protegidas en el crédito
- [Econometría: variables instrumentales](https://aaramirez.github.io/mate-econometria/07-variables-instrumentales.html) · la teoría de los instrumentos
