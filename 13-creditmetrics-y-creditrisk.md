---
titulo: "Modelos de cartera: CreditMetrics y CreditRisk+"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 13 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Modelos de cartera: CreditMetrics y CreditRisk+

*Cien créditos pueden perder a la vez porque les pasa algo en común. Dos modelos de la industria escriben ese algo de maneras muy distintas: uno mueve el valor de los activos de cada empresa y cambia su calificación; el otro sube y baja la frecuencia de los incumplimientos, como en un seguro. El capítulo construye los dos, demuestra la recursión que calcula la pérdida sin simular y los enfrenta, con la misma cartera, al modelo de Vasicek.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html) mostró que la pérdida esperada de una cartera es una suma y que la desviación depende de cómo se relacionan los incumplimientos. El [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html) puso un factor común y sacó una fórmula cerrada, válida para carteras enormes e iguales. Falta la cartera real: pocos créditos, muy desiguales, y la pregunta de cuánto puede perder en un mal año.

**Observación 13.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio, con 2 000 millones de dólares de activos. Su director de riesgos, **Fausto Arismendi**, pregunta cuánto puede perder en un año la cartera de 100 créditos a empresas, que suman 500 millones de dólares (M). Cada uno tiene un grado interno de 1 (el mejor) a 5, una **PD** (*probability of default*, probabilidad de incumplimiento), una **LGD** (*loss given default*, parte que se pierde si incumple) del 45 %, una **EAD** (*exposure at default*, exposición al incumplir) y un sector. Todo es simulado.

> **Imagínalo así.** Dos meteorólogos anuncian las inundaciones de un barrio. El primero mide cuánto sube el agua en cada casa según una lluvia que afecta a todas: casa por casa, decide cuál se inunda. El segundo no mira casas: dice cuántas inundaciones habrá, y cambia esa cifra según si el año viene lluvioso o seco. El primero es CreditMetrics; el segundo, CreditRisk+.

## CreditMetrics: umbrales de migración desde la matriz, revaluación por calificación y la distribución del valor de la cartera

**CreditMetrics** es un modelo publicado por J.P. Morgan en 1997. Su unidad de riesgo no es solo el incumplimiento: también cuenta que un deudor **baje de calificación** (*rating downgrade*), porque entonces su deuda vale menos aunque siga pagando. El cálculo tiene tres piezas: la **matriz de migración** (*migration matrix*) del [cap. 9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html), una regla que traduce una variable continua en un grado, y una fórmula que dice cuánto vale cada crédito con cada grado.

*Diagrama: **CreditMetrics de principio a fin.** Los cortes salen de la matriz y no se vuelven a calcular; lo que se repite en cada escenario es la fila de abajo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-1))

La idea de los cortes viene de Merton ([cap. 11](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html)): una empresa tiene activos cuyo valor al cabo del año es aleatorio; si caen mucho, incumple; si caen menos, baja de grado; si suben, mejora. Se toma ese valor, estandarizado, como una normal estándar $A$ y se buscan los puntos de corte que hagan coincidir sus probabilidades con la fila de la matriz.

**Definición 13.2** (umbrales de migración). Sea $(m_{1},\dots,m_{5},m_{D})$ la fila de la matriz del grado de hoy, con $m_D$ la probabilidad de incumplimiento. Los **umbrales de migración** (*migration thresholds*) son, del impago hacia arriba,

$$
z_D=\Phi^{-1}(m_D),\quad z_5=\Phi^{-1}(m_D+m_5),\quad\dots,\quad z_2=\Phi^{-1}(m_D+m_5+\dots+m_2).\tag{13.1}
$$

El destino de la empresa es el impago si $A\le z_D$, el grado $k$ si $z_{k+1}<A\le z_k$ (con $z_6=z_D$ y $z_1=+\infty$).

**Proposición 13.3** (los cortes reproducen la fila). Si $A\sim N(0,1)$, el destino definido en [Definición 13.2](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-cortes) tiene exactamente las probabilidades de la fila.

**Demostración · [Proposición 13.3](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-fila).** $P(A\le z_D)=\Phi(\Phi^{-1}(m_D))=m_D$. Para el grado $k$, $P(z_{k+1}<A\le z_k)=\Phi(z_k)-\Phi(z_{k+1})$, que por construcción es la suma de $m_D,m_5,\dots,m_k$ menos la de $m_D,m_5,\dots,m_{k+1}$, es decir $m_k$. Si una suma acumulada es 0 o 1 el corte es $-\infty$ o $+\infty$ y la igualdad se mantiene. $\blacksquare$

∎

> **Laboratorio interactivo: Umbrales de migración: mira cómo una fila de la matriz se convierte en cortes sobre una normal estándar**
>
> **Apuesta antes**: en el grado 3, ¿dónde cae el corte del impago? Pulsa «Ver los cortes», mueve A para ver a qué grado va y simula empresas para comparar sus frecuencias con la fila.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-lab-1

**Ejemplo 13.4** (la fila del grado 3). Con 0,2 %, 4 %, 88 %, 6 %, 0,8 % y 1 % para los destinos 1 a 5 e impago, los cortes son $z_D=-2{,}326$, $z_5=-2{,}097$, $z_4=-1{,}419$, $z_3=1{,}728$ y $z_2=2{,}878$. Para acabar en impago el valor de los activos tiene que caer más de 2,33 desviaciones.

*Diagrama: **Una fila, seis tramos.** El área de cada tramo de la normal es una casilla de la matriz. El tramo central es ancho; los de los extremos, finos y lejanos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-2))

Falta el precio. Al cabo del año cada crédito se **revalúa** (*revaluation*) con la curva del grado al que llegó: un crédito que baja de grado cobra los mismos cupones, pero sus flujos pendientes se descuentan más caro. En un banco esas curvas salen de los precios de mercado por calificación. Aquí no hay mercado, así que se derivan de la propia matriz y de la curva libre de riesgo del curso, con una convención que hay que declarar: la probabilidad de cobrar el flujo que vence dentro de $s$ años es $1-\mathrm{LGD}\cdot q_g(s)$, donde $q_g(s)$ es la PD acumulada a $s$ años desde el grado $g$ (potencias de la matriz). Es un precio **sin prima de riesgo**: un banco real pagaría algo más de descuento.

Para verlo se usa un bono de ejemplo de 100 de nominal, cupón anual del 5 % y 5 años. Su valor al año, si llega al grado $g$, es el cupón cobrado más los flujos restantes:

$$
V_g=5+\sum_{s=1}^{4}c_s\,\frac{P(0,1+s)}{P(0,1)}\,\bigl(1-0{,}45\,q_g(s)\bigr),\tag{13.2}
$$

con $c_s=5$ los tres primeros años y $105$ el cuarto, y $P(0,t)$ el factor de descuento de la curva base. En el impago se recupera el 55 % del nominal. La cartera entera se trata como 100 bonos así, con la EAD como nominal:

$$
V_{\text{cartera}}=\sum_{i=1}^{100}\frac{\mathrm{EAD}_i}{100}\,V_{G_i},
$$

donde $G_i$ es el grado al que llega el crédito $i$. La pérdida se mide contra el valor esperado: $L=E[V]-V$.

> **Laboratorio interactivo: Revaluación por calificación: mueve la calificación al horizonte de un bono y mira su valor y la distribución del valor de la cartera**
>
> **Apuesta antes**: un bono de grado 3 que baja a grado 4, ¿cuánto vale menos que si se quedara en 3? Luego mueve el destino y, en la cartera, simula 40 000 años.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-lab-2

**Ejemplo 13.5** (el bono de grado 3). Al año vale $106{,}44$ si llega al grado 1, $105{,}90$ al 2, $104{,}37$ si sigue en el 3, $99{,}12$ al 4, $87{,}81$ al 5 y $55$ en impago. El valor esperado desde el 3 es $103{,}50$ y la desviación, $5{,}25$. Ganar un grado aporta un punto y medio; perder dos resta casi 17, y el impago, casi 50: la distribución es **muy asimétrica**.

*Diagrama: **Seis valores posibles.** Cada barra es un destino, con su probabilidad debajo. La barra del impago es la que manda en la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-3))

Para la cartera completa, el valor esperado es $514{,}78$ M (sin ninguna migración sería $519{,}28$). Con $200\,000$ escenarios (NumPy, semilla 2026) y los activos correlacionados como explica la sección siguiente, la desviación es $5{,}79$ M, la pérdida frente a lo esperado al 99 % es $20{,}8$ M y al 99,9 %, $34{,}9$ M.

*Diagrama: **La distribución del valor.** Muy concentrada arriba, con una cola larga a la izquierda: los incumplimientos de los créditos grandes.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-4))

A este cálculo se le llama **modo de migración** (*migration mode*). Contar solo los impagos, ignorando los cambios de grado, es el **modo de incumplimiento** (*default mode*). Es el que se usa en el resto del capítulo para comparar, porque CreditRisk+ solo sabe de impagos.

## Correlación de activos y simulación con cópula gaussiana o t

Los cortes de cada empresa salen de su fila; lo que las une es cómo se mueven juntos los $A_i$. CreditMetrics los enlaza con un **factor sistemático** (*systematic factor*): la economía $Y$, que es buena cuando sube, y un choque propio $\varepsilon_i$,

$$
A_i=\sqrt\rho\,Y+\sqrt{1-\rho}\,\varepsilon_i,\qquad Y,\varepsilon_i\sim N(0,1)\ \text{independientes},\tag{13.3}
$$

de modo que $\operatorname{Corr}(A_i,A_j)=\rho$. Es la **correlación de activos** (*asset correlation*), que no es la correlación de incumplimientos. La cartera de referencia usa $\rho=0{,}15$. Dado $Y=y$, los deudores son independientes y la PD de uno con $p_i$ es la fórmula del [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html):

$$
p_i(y)=\Phi\!\left(\frac{\Phi^{-1}(p_i)-\sqrt\rho\,y}{\sqrt{1-\rho}}\right).\tag{13.4}
$$

Esa estructura (una cópula gaussiana, [cap. 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html)) no tiene dependencia de cola. La alternativa es la cópula **t**: se divide el vector de activos entero por $\sqrt{W/\nu}$, con $W\sim\chi^2_\nu$ común a todos,

$$
A_i=\frac{\sqrt\rho\,Y+\sqrt{1-\rho}\,\varepsilon_i}{\sqrt{W/\nu}},
$$

y se compara con el corte $t_\nu^{-1}(p_i)$ en lugar de $\Phi^{-1}(p_i)$. Un $W$ pequeño agranda las caídas de todas las empresas a la vez.

**Proposición 13.6** (la cópula t conserva la PD de cada crédito). En el modelo t, $P(A_i\le t_\nu^{-1}(p_i))=p_i$ y, dado $(Y,W)=(y,w)$, los incumplimientos son independientes con

$$
p_i(y,w)=\Phi\!\left(\frac{t_\nu^{-1}(p_i)\sqrt{w/\nu}-\sqrt\rho\,y}{\sqrt{1-\rho}}\right).\tag{13.5}
$$

**Demostración · [Proposición 13.6](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-tcond).** El numerador $Z_i=\sqrt\rho\,Y+\sqrt{1-\rho}\,\varepsilon_i$ es $N(0,1)$ e independiente de $W$; luego $Z_i/\sqrt{W/\nu}$ es t con $\nu$ grados de libertad, que es la definición. Por eso $P(A_i\le t_\nu^{-1}(p_i))=p_i$. El suceso $A_i\le t_\nu^{-1}(p_i)$ equivale, con $W=w>0$, a $\varepsilon_i\le\bigl(t_\nu^{-1}(p_i)\sqrt{w/\nu}-\sqrt\rho\,y\bigr)/\sqrt{1-\rho}$. Con $(Y,W)$ fijos solo quedan los $\varepsilon_i$, que son independientes. $\blacksquare$

∎

Simular es inmediato: sortear $Y$ (y $W$), sortear los $\varepsilon_i$, comparar con los cortes y sumar las pérdidas. En modo de incumplimiento, además, el modelo tiene una ventaja: **no hace falta sortear** los créditos. Dado el factor son independientes, así que la distribución condicional de la pérdida es una convolución de cien variables de dos valores, y la total es su promedio sobre $Y$ (y $W$). Si cada pérdida individual $e_i=0{,}45\,\mathrm{EAD}_i$ es múltiplo de $0{,}045$ M, la distribución sale exacta en una malla de ese paso, salvo la integral numérica sobre el factor.

La desviación también se conoce sin simular: $\operatorname{Var}(L)=\sum_ie_i^2p_i(1-p_i)+2\sum_{i<j}e_ie_j\bigl[\Phi_2(\Phi^{-1}(p_i),\Phi^{-1}(p_j);\rho)-p_ip_j\bigr]$, con $\Phi_2$ la normal bivariada (la forma del [cap. 9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html)).

> **Laboratorio interactivo: Gaussiana o t: cambia la cópula de los activos con la misma correlación y mira la cola de pérdidas de la cartera**
>
> **Apuesta antes**: con la t de 4 grados de libertad en lugar de la gaussiana, ¿qué le pasa al percentil 99,9? Pulsa «Comparar» y después mueve ν y ρ.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-lab-3

*Diagrama: **Misma media, otra cola.** El eje vertical es logarítmico: la diferencia se ve donde importa, en las probabilidades de 1 % y 0,1 %.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-5))

Las cifras de referencia, con $200\,000$ escenarios (semilla 2026):

| cópula | media (M) | desviación (M) | percentil 99 (M) | percentil 99,9 (M) |
|---|---|---|---|---|
| gaussiana | 3,33 | 4,51 | 20,25 | 32,4 |
| t, $\nu=4$ | 3,35 | 7,61 | 36,81 | 78,48 |

La pérdida esperada verdadera es $3{,}354$ M en los dos casos (la [Proposición 13.6](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-tcond) conserva cada PD); las medias simuladas difieren por el muestreo. La cola de la t, en cambio, es más de dos veces la de la gaussiana.

**El muestreo tiene su propio error.** El cálculo exacto da, para la gaussiana, desviación $4{,}55$, percentil 99 $20{,}48$ y percentil 99,9 $32{,}85$; para la t(4), $7{,}60$, $36{,}68$ y $78{,}84$. Con ocho semillas distintas, el 99,9 % gaussiano simulado va de $31{,}7$ a $33{,}4$: $200\,000$ escenarios dejan solo unos 200 por encima del cuantil, y los créditos grandes hacen que la distribución salte a escalones. La diferencia entre cópulas es mucho mayor que ese ruido.

Como referencia de magnitud, con dos deudores de PD 1 % la probabilidad de que caigan los dos es $0{,}026\,\%$ con la gaussiana (la independencia daría $0{,}01\,\%$), y la correlación de incumplimientos es $1{,}6\,\%$, diez veces menor que la de activos.

## CreditRisk+: incumplimientos Poisson con intensidad gamma por sector

**CreditRisk+** fue publicado en 1997 por Credit Suisse Financial Products. Tiene la forma de un modelo de seguros: no pregunta por qué una empresa cae, solo **cuántos** incumplimientos hay y **cuánto** pierde cada uno. Cada deudor incumple como un suceso de Poisson ([proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html)) con intensidad pequeña; y para que no sean independientes, esas intensidades dependen de un factor común por sector, aleatorio.

**Definición 13.7** (modelo CreditRisk+ de un sector). Sea $S$ un **factor de sector** (*sector factor*) gamma de media 1 y varianza $\sigma^2$, es decir, con forma y tasa $\alpha=1/\sigma^2$. Dado $S$, los números $N_i$ de incumplimientos de cada crédito son independientes y $N_i\sim\text{Poisson}(\lambda_iS)$. La pérdida, en unidades de un importe $u$, es $L/u=\sum_i\nu_iN_i$, con $\nu_i$ la exposición del crédito en esas unidades.

Se admite $N_i\ge2$, que no tiene sentido para un crédito: es la **aproximación de Poisson** (*Poisson approximation*), buena cuando las PD son pequeñas. Con $p=15\,\%$ la probabilidad de dos o más es $1{,}0\,\%$, y ya se nota. Con varios sectores, los factores son independientes y cada crédito se asigna a uno (o se reparte entre varios con pesos que suman 1).

*Diagrama: **Cómo se arma la pérdida.** Todo el enlace entre deudores pasa por el factor de la izquierda.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-6))

¿Qué número de incumplimientos resulta?

**Teorema 13.8** (la mezcla Poisson-gamma es binomial negativa). Si $\Lambda\sim\text{Gamma}(\alpha,\alpha)$ (media 1) y $N\mid\Lambda\sim\text{Poisson}(\mu\Lambda)$, entonces, con $\delta=\dfrac{\mu}{\alpha+\mu}$,

$$
P(N=n)=\frac{\Gamma(\alpha+n)}{\Gamma(\alpha)\,n!}\,(1-\delta)^\alpha\,\delta^n,\tag{13.6}
$$

la **binomial negativa** (*negative binomial*) de parámetros $\alpha$ y $\delta$.

**Demostración · [Teorema 13.8](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-mezcla).** Condicionando en $\Lambda$, cuya densidad es $\alpha^\alpha x^{\alpha-1}e^{-\alpha x}/\Gamma(\alpha)$,

$$
P(N=n)=\int_0^\infty e^{-\mu x}\frac{(\mu x)^n}{n!}\,\frac{\alpha^\alpha x^{\alpha-1}e^{-\alpha x}}{\Gamma(\alpha)}\,dx
=\frac{\mu^n\alpha^\alpha}{n!\,\Gamma(\alpha)}\int_0^\infty x^{\alpha+n-1}e^{-(\alpha+\mu)x}\,dx .
$$

La integral vale $\Gamma(\alpha+n)/(\alpha+\mu)^{\alpha+n}$. Separando $\alpha^\alpha/(\alpha+\mu)^\alpha=(1-\delta)^\alpha$ y $\mu^n/(\alpha+\mu)^n=\delta^n$ queda [(13.6)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-bn). $\blacksquare$

∎

**Proposición 13.9** (momentos de la pérdida). Con un sector, $E[L]=u\sum_i\lambda_i\nu_i$, $\operatorname{Cov}(N_i,N_j)=\lambda_i\lambda_j\sigma^2$ para $i\ne j$ y

$$
\operatorname{Var}(L)=u^2\sum_i\lambda_i\nu_i^2+\sigma^2\,E[L]^2 .\tag{13.7}
$$

**Demostración · [Proposición 13.9](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-momentos).** $E[L\mid S]=uS\sum_i\lambda_i\nu_i$ y $\operatorname{Var}(L\mid S)=u^2S\sum_i\nu_i^2\lambda_i$, porque dado $S$ los $N_i$ son Poisson independientes. Como $E[S]=1$, la primera igualdad sale al tomar esperanza, y la varianza total es $E[\operatorname{Var}(L\mid S)]+\operatorname{Var}(E[L\mid S])$. Para $i\ne j$, $\operatorname{Cov}(N_i,N_j)=\operatorname{Cov}(\lambda_iS,\lambda_jS)=\lambda_i\lambda_j\sigma^2$, pues la covarianza condicional es cero. $\blacksquare$

∎

El primer término de [(13.7)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-var) es el riesgo propio de cada crédito, que se diversifica; el segundo, el del factor, que no.

La varianza del factor se **calibra**. Para comparar con el modelo gaussiano de la sección anterior, Fausto pide la misma desviación, $4{,}5107$ M (la simulada de referencia). De [(13.7)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-var), con $e_i=\mathrm{LGD}_i\,\mathrm{EAD}_i$ y $\mathrm{EL}$ la **pérdida esperada** (EL, *expected loss*),

$$
\sigma^2=\frac{\operatorname{Var}(L)-\sum_ip_ie_i^2}{\mathrm{EL}^2}=\frac{4{,}5107^2-11{,}165}{3{,}3536^2}=0{,}816 .
$$

> **Laboratorio interactivo: Mezcla gamma: mueve la varianza de la intensidad de un sector y mira aparecer la cola en CreditRisk+**
>
> **Apuesta antes**: sin mezcla ($\sigma^2=0$, todos independientes), ¿qué le pasa al percentil 99,9 del caso? Baja σ² a 0 para comprobarlo y luego súbela. Cambia a tres sectores.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-lab-4

Con $\sigma^2=0{,}816$ y bandas de $0{,}1$ M, el percentil 99 es $20{,}0$ M y el 99,9, $30{,}6$ M. Sin mezcla la desviación es $3{,}34$ M y el 99,9, $20{,}8$ M. Si la cartera se reparte en los **tres sectores** (comercio, construcción y agro), cada uno con su gamma independiente de la misma varianza, la desviación baja a $3{,}79$ M y el 99,9 a $24{,}1$ M: factores distintos se diversifican.

*Diagrama: **Cuántos incumplen.** La mezcla pone más probabilidad en los extremos: más años sin ninguno y más años con muchos, con la misma media.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-7))

## La función generatriz de probabilidades de la pérdida y su recursión de cálculo (el modelo colectivo y Panjer están en Teoría del riesgo, cap. 7)

La **función generatriz de probabilidades** (FGP, *probability generating function*) de una variable entera $X\ge0$ es $G(z)=E[z^X]=\sum_ng_nz^n$, y sus coeficientes $g_n$ son las probabilidades. Es la herramienta que convierte el modelo en un cálculo.

Se agrupan los créditos de cada sector $k$ por su banda: $\mu_k=\sum_{i\in k}\lambda_i$ es la intensidad total y $Q_k(z)=\sum_{i\in k}(\lambda_i/\mu_k)z^{\nu_i}$ la FGP del tamaño de una pérdida, $\pi_j$ su peso en el tamaño $j$.

**Teorema 13.10** (FGP de CreditRisk+). Con sectores independientes, $\alpha_k=1/\sigma_k^2$ y $\delta_k=\mu_k/(\alpha_k+\mu_k)$,

$$
G_{L/u}(z)=\prod_k\left(\frac{1-\delta_k}{1-\delta_kQ_k(z)}\right)^{\alpha_k},\qquad|z|\le1 .\tag{13.8}
$$

**Demostración · [Teorema 13.10](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-fgp).** Dado $S_k$, $E\bigl[z^{\nu_iN_i}\bigr]=\exp\{\lambda_iS_k(z^{\nu_i}-1)\}$ (FGP de Poisson evaluada en $z^{\nu_i}$). Por independencia condicional el producto sobre el sector es $\exp\{\mu_kS_k(Q_k(z)-1)\}$. Ahora se integra respecto de $S_k\sim\text{Gamma}(\alpha_k,\alpha_k)$, cuya transformada es $E[e^{-tS}]=(1+t/\alpha)^{-\alpha}$, con $t=\mu_k(1-Q_k(z))$:

$$
\Bigl(1+\frac{\mu_k(1-Q_k)}{\alpha_k}\Bigr)^{-\alpha_k}=\Bigl(\frac{\alpha_k+\mu_k-\mu_kQ_k}{\alpha_k}\Bigr)^{-\alpha_k}=\Bigl(\frac{1-\delta_kQ_k}{1-\delta_k}\Bigr)^{-\alpha_k}.
$$

Los sectores son independientes, así que la FGP total es el producto. $\blacksquare$

∎

Con un solo sector, $L/u$ es una suma aleatoria de tamaños, $N$ de ellos binomial negativa: el **modelo colectivo** de los seguros. Su recursión, la de Panjer, se demuestra aquí directamente.

**Teorema 13.11** (recursión de CreditRisk+ de un sector). Con $\pi_0=0$ y $m$ el mayor tamaño de banda, las probabilidades de $L/u$ cumplen $g_0=(1-\delta)^\alpha$ y, para $n\ge1$,

$$
g_n=\sum_{j=1}^{\min(n,m)}\delta\left(1+(\alpha-1)\frac{j}{n}\right)\pi_j\,g_{n-j}.\tag{13.9}
$$

**Demostración · [Teorema 13.11](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-recursion).** $g_0=G(0)=(1-\delta)^\alpha$ porque $Q(0)=0$. Derivando $\ln G=\alpha\ln(1-\delta)-\alpha\ln(1-\delta Q)$ se obtiene $G'(z)/G(z)=\alpha\delta Q'(z)/(1-\delta Q(z))$, o sea

$$
G'(z)\,(1-\delta Q(z))=\alpha\delta\,Q'(z)\,G(z).
$$

Se compara el coeficiente de $z^{n-1}$ en los dos lados. A la izquierda, $G'=\sum_nng_nz^{n-1}$ y el producto con $\delta Q$ aporta $\delta\sum_j\pi_j(n-j)g_{n-j}$; queda $ng_n-\delta\sum_j\pi_j(n-j)g_{n-j}$. A la derecha, $Q'G$ aporta $\alpha\delta\sum_jj\pi_jg_{n-j}$. Entonces

$$
ng_n=\delta\sum_j\pi_j\bigl(n-j+\alpha j\bigr)g_{n-j},
$$

que dividido entre $n$ es [(13.9)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-rec). $\blacksquare$

∎

Es la recursión de Panjer de clase $(a,b,0)$ con $a=\delta$ y $b=(\alpha-1)\delta$, que está en [Teoría del riesgo, cap. 7](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html). En el caso, con $u=0{,}1$ M: $\mu=1{,}845$ (algo más que la suma de las PD, $1{,}832$, porque la banda ajusta la intensidad), $\alpha=1{,}225$, $\delta=0{,}601$ y $g_0=0{,}325$, la probabilidad de un año sin pérdidas. El coste es de $O(n\cdot m)$ operaciones, con $m=145$ aquí.

*Diagrama: **Del reparto en bandas al cuantil.** Cada probabilidad nueva usa las anteriores; se para cuando la suma acumulada alcanza el nivel pedido.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-8))

### Práctica (en la terminal): Programa en Python la recursión de CreditRisk+ para una cartera de cien créditos en bandas de exposición y compárala con una simulación de Monte Carlo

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

1. Guarda este programa como `creditrisk_rec.py`.

```
"""Cap. 13: CreditRisk+ por recursión frente a Monte Carlo. Uso: python creditrisk_rec.py"""
import time

import matplotlib.pyplot as plt
import numpy as np

import rf

C = rf.creditos()
p = C.pd.to_numpy()
e = C.ead.to_numpy() * rf.LGD                      # pérdida si incumple (M)
u = 0.1                                            # ancho de banda (M)
nu = np.maximum(np.round(e / u), 1).astype(int)    # exposición en unidades de u
lam = p * e / (nu * u)                             # intensidad que conserva la pérdida esperada
s2 = 0.81634                                       # varianza de la gamma del sector
al, mu = 1 / s2, lam.sum()
delta = mu / (al + mu)
pi = np.bincount(nu, lam) / mu                     # probabilidad de cada banda

t0 = time.perf_counter()
g = np.zeros(2000)
g[0] = (1 - delta) ** al
for n in range(1, len(g)):
    j = np.arange(1, min(n, len(pi) - 1) + 1)
    g[n] = np.sum(delta * (1 + (al - 1) * j / n) * pi[j] * g[n - j])
t_rec = time.perf_counter() - t0

acum = g.cumsum()
exacto = {q: u * np.argmax(acum >= q) for q in (0.99, 0.999)}
print(f"recursión: masa {acum[-1]:.6f}, pérdida esperada {u * g @ np.arange(len(g)):.4f} M, "
      f"99 % {exacto[0.99]:.1f}, 99,9 % {exacto[0.999]:.1f} M en {t_rec:.3f} s")

rng = np.random.default_rng(2026)
for n_sim in (10_000, 100_000, 1_000_000):
    t0 = time.perf_counter()
    loss = np.empty(n_sim)
    for i in range(0, n_sim, 20_000):
        k = min(20_000, n_sim - i)
        S = rng.gamma(al, s2, k)                   # factor del sector, media 1
        N = rng.poisson(lam[None, :] * S[:, None])  # incumplimientos de cada crédito
        loss[i:i + k] = (N @ nu) * u
    t = time.perf_counter() - t0
    q99, q999 = np.quantile(loss, [0.99, 0.999], method="inverted_cdf")
    print(f"Monte Carlo {n_sim:>9}: 99 % {q99:.1f}, 99,9 % {q999:.1f} M en {t:.2f} s")

x = np.arange(len(g)) * u
plt.semilogy(x, 1 - acum, label="recursión")
h = np.sort(loss)
plt.semilogy(h, 1 - np.arange(1, len(h) + 1) / len(h), "--", label="Monte Carlo")
plt.axhline(0.001, color="gray", lw=0.8)
plt.xlim(0, 60)
plt.ylim(1e-5, 1)
plt.xlabel("pérdida (M)")
plt.ylabel("P(pérdida > x)")
plt.legend()
plt.savefig("creditrisk_rec.png", dpi=150)
plt.show()
```

2. Córrelo y compara las cuatro líneas.

```
python creditrisk_rec.py
```

**Qué observar:** la recursión da 99 % de 20,0 M y 99,9 % de 30,6 M en una décima de segundo. El Monte Carlo da 32,4 M con $10\,000$ escenarios, 30,9 con $100\,000$ y 30,7 con un millón, que tarda varios segundos (6 a 8 en la máquina donde se probó). El 99,9 es el que más tarda en asentarse, porque pocos escenarios caen más allá. Los tiempos cambian con cada computadora; los cuantiles, con la misma semilla y versión de NumPy, no.

## Bandas de exposición y estabilidad numérica

La recursión necesita pérdidas **enteras**. Las **bandas de exposición** (*exposure bands*) las redondean a múltiplos de una unidad $u$: $\nu_i=\max(\operatorname{round}(e_i/u),1)$. Si se redondeara solo el tamaño, cambiaría la pérdida esperada, así que se ajusta también la intensidad: $\lambda_i=p_ie_i/(\nu_iu)$.

**Proposición 13.12** (qué conserva el bandeado). Con $\lambda_i=p_ie_i/(\nu_iu)$, la pérdida esperada no cambia para ningún $u$. Si además cada $e_i\ge u/2$, el riesgo propio $u^2\sum_i\lambda_i\nu_i^2$ difiere de $\sum_ip_ie_i^2$ en a lo sumo $\mathrm{EL}\cdot u/2$.

**Demostración · [Proposición 13.12](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-banda).** $u\sum_i\lambda_i\nu_i=\sum_ip_ie_i$, que es la pérdida esperada: la primera parte. Para la segunda, $u^2\sum_i\lambda_i\nu_i^2=\sum_ip_ie_i(\nu_iu)$. Restando $\sum_ip_ie_i^2$ queda $\sum_ip_ie_i(\nu_iu-e_i)$. Si $e_i\ge u/2$, el redondeo cumple $|\nu_iu-e_i|\le u/2$, y la suma está acotada por $(u/2)\sum_ip_ie_i$. $\blacksquare$

∎

Los créditos más chicos que $u/2$ se fuerzan a una banda, y ahí la cota no vale. En la cartera de referencia, el 99,9 % cambia así:

| $u$ (M) | tamaños distintos | desviación (M) | percentil 99,9 (M) |
|---|---|---|---|
| 0,1 | 44 | 4,51 | 30,6 |
| 0,5 | 16 | 4,53 | 30,5 |
| 1 | 11 | 4,50 | 30,0 |
| 2,5 | 5 | 4,73 | 32,5 |
| 5 | 3 | 5,31 | 35,0 |

Hasta $u=1$ la diferencia es pequeña. Con $u=5$ la mayoría de los créditos se redondea hacia arriba, y la desviación y el cuantil se inflan.

*Diagrama: **Ancho de banda y cuantil.** Con bandas finas el resultado casi no cambia; las anchas distorsionan la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-9))

Hay dos peligros numéricos. El primero es el **desbordamiento hacia cero** (*underflow*): con muchos créditos, $g_0=(1-\delta)^\alpha$ (o $e^{-\mu}$ si no hay mezcla) es menor que el menor número en doble precisión, $g_0$ se guarda como 0 y todas las probabilidades salen 0, porque cada una es un múltiplo de las anteriores. El remedio es trabajar con $g_n/g_0$ o con logaritmos y reescalar. El segundo aparece con **varios sectores**: la recursión original escribe $G'/G$ como un cociente de polinomios cuyo denominador tiene coeficientes de los dos signos, y las restas entre números casi iguales acumulan error. Haaf, Reiß y Schoenmakers (2003) proponen un esquema sin restas, que usa las series de [(13.8)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-fgp).

**Teorema 13.13** (recursión con términos no negativos). Sea $h(z)=\ln G(z)=\sum_{n\ge0}h_nz^n$ con $G$ de [(13.8)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-fgp). Entonces $h_n\ge0$ para todo $n\ge1$, y

$$
g_0=e^{h_0},\qquad n\,g_n=\sum_{j=1}^njh_j\,g_{n-j}.\tag{13.10}
$$

**Demostración · [Teorema 13.13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-estable).** $h(z)=\sum_k\alpha_k\bigl[\ln(1-\delta_k)-\ln(1-\delta_kQ_k(z))\bigr]$. Para $|\delta_kQ_k(z)|<1$, $-\ln(1-x)=\sum_{m\ge1}x^m/m$. Cada $Q_k$ tiene coeficientes no negativos, así que sus potencias también, y la suma $\sum_{m}(\delta_kQ_k)^m/m$ aporta solo coeficientes $\ge0$ a $h_n$ con $n\ge1$; multiplicados por $\alpha_k>0$ siguen siéndolo. Por último, $G=e^h$ implica $G'=h'G$; comparando los coeficientes de $z^{n-1}$ se obtiene [(13.10)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-estable). $\blacksquare$

∎

Todos los sumandos de [(13.10)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-estable) son positivos o cero: no hay cancelación. Con un solo sector, [(13.9)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-rec) ya tiene coeficientes no negativos ($n-j+\alpha j\ge0$) y no necesita el cambio.

## Comparación de CreditMetrics, CreditRisk+ y Vasicek con la misma cartera

Gordy (2000) mostró que, bajo la superficie, los dos modelos industriales se parecen: ambos dicen que **dado un factor, los deudores son independientes**. Cambian la ley del factor y la forma en que el factor mueve cada PD.

|  | factor común | PD dado el factor | exposiciones desiguales |
|---|---|---|---|
| CreditMetrics (umbral) | $Y$ normal (más $W$ en la t) | [(13.4)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-pcond) | sí |
| CreditRisk+ | $S$ gamma por sector | $p_iS$ (no acotada) | sí, en bandas |
| Vasicek ([cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)) | $Y$ normal | [(13.4)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-pcond) | no: cartera infinitamente granular |

Vasicek supone que cada crédito es una parte ínfima del total, y entonces la pérdida es la PD condicional promedio por la exposición. ¿Qué es el equivalente granular de CreditRisk+?

**Proposición 13.14** (límite granular de CreditRisk+). Sea la cartera en la que cada crédito se parte en $k$ piezas iguales (misma PD, exposición $e_i/k$), con la misma $S$, y $L_k$ su pérdida. Entonces $L_k/\mathrm{EL}\to S$ en probabilidad cuando $k\to\infty$.

**Demostración · [Proposición 13.14](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-granular).** Cada pieza tiene intensidad $p_i$ y exposición $e_i/k$. Dado $S$, $E[L_k\mid S]=S\sum_ie_ip_i=S\cdot\mathrm{EL}$ y $\operatorname{Var}(L_k\mid S)=S\sum_ik\,p_i(e_i/k)^2=(S/k)\sum_ip_ie_i^2$. Tomando esperanza, $E\bigl[(L_k-S\cdot\mathrm{EL})^2\bigr]=\sum_ip_ie_i^2/k\to0$. Convergencia en media cuadrática implica convergencia en probabilidad, y basta dividir por $\mathrm{EL}$. $\blacksquare$

∎

Así que la versión granular de CreditRisk+ es $\mathrm{EL}\cdot S$: la cola es la de una gamma. La de Vasicek es la de $p(Y)$, con $Y$ normal.

> **Laboratorio interactivo: Tres modelos, una cartera: calibra los tres a la misma pérdida esperada y correlación y compara su cuantil al 99,9 %**
>
> **Apuesta antes**: en el caso (ρ = 0,15, la cartera tal cual), ¿Vasicek granular da un 99,9 % mayor, intermedio o menor que los otros dos? Pulsa «Calcular», y después parte los créditos en piezas y mueve ρ.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-lab-5

Las cifras exactas, sin muestreo, con ρ = 0,15 y la misma pérdida esperada de $3{,}354$ M. CreditRisk+ se calibra a la desviación exacta del modelo gaussiano ($4{,}546$ M), lo que da $\sigma^2=0{,}845$:

| modelo | percentil 99 (M) | percentil 99,9 (M) |
|---|---|---|
| CreditMetrics, gaussiana | 20,47 | 32,85 |
| CreditRisk+, $\sigma^2=0{,}845$ | 20,20 | 30,90 |
| Vasicek granular | 15,60 | 25,42 |
| CreditMetrics, t(4) | 36,68 | 78,84 |

*Diagrama: **Tres colas sobre la misma cartera.** CreditMetrics y CreditRisk+ casi se superponen; Vasicek, que no ve los créditos grandes, queda por debajo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#13-diagrama-10))

**Por qué Vasicek da menos.** El mayor crédito es de 32,2 M y el índice de concentración de **Herfindahl-Hirschman** (*Herfindahl-Hirschman index*, la suma de los cuadrados de las participaciones de cada crédito) es $0{,}021$, como unos 47 créditos iguales. El riesgo propio de cada crédito, que en el límite granular desaparece, sigue ahí. Partiendo cada crédito en piezas, el cálculo exacto del 99,9 % baja:

| piezas por crédito | CreditMetrics | CreditRisk+ |
|---|---|---|
| 1 | 32,85 | 30,90 |
| 4 | 27,22 | 24,30 |
| 10 | 26,14 | 22,95 |
| infinitas | 25,42 | 22,05 |

La fila de una pieza usa $\sigma^2=0{,}845$; la sección de la recursión usaba $0{,}816$, calibrada a la desviación simulada, y daba $30{,}6$ en lugar de $30{,}9$: la calibración es parte del modelo. CreditMetrics converge a Vasicek; CreditRisk+ converge a una gamma de la **misma desviación** y con una cola más corta: $22{,}05$ frente a $25{,}42$ en el 99,9 %. Misma media y misma desviación no bastan para fijar la cola.

**La correlación de incumplimientos no se reparte igual.** En CreditRisk+, $\operatorname{Cov}(N_i,N_j)=p_ip_j\sigma^2$, proporcional a las dos PD, y $\operatorname{Var}(N_i)=p_i+p_i^2\sigma^2$. La tabla compara, para dos deudores del mismo grado con PD $p$, la correlación de los **conteos** en CreditRisk+, $\operatorname{Corr}(N_i,N_j)=p\sigma^2/(1+p\sigma^2)$, con la de los indicadores de incumplimiento en la gaussiana. Con $\sigma^2=0{,}816$ y $\rho=0{,}15$:

| PD | gaussiana | CreditRisk+ |
|---|---|---|
| 0,05 % | 0,22 % | 0,04 % |
| 1 % | 1,60 % | 0,81 % |
| 4 % | 3,61 % | 3,16 % |
| 15 % | 6,91 % | 10,91 % |

CreditRisk+ da poca correlación a los buenos y mucha a los malos. Qué es cierto no lo decide la matemática: hay que mirar datos, y con pocos años de impagos cuesta distinguir las dos formas.

Fausto se queda con tres lecciones. Primera: CreditMetrics y CreditRisk+, calibrados a la misma media y desviación, dan 99,9 % parecidos en esta cartera (32,85 y 30,90). Segunda: la decisión que mueve la cifra es la **cópula**: con la t(4), 78,84. Tercera: una fórmula granular subestima la cola de una cartera concentrada; el [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html) reparte el capital entre negocios, y el [cap. 18](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html) pregunta qué escenario lo rompe.

> **En la práctica.** Los bancos suelen calcular el capital económico de crédito con motores de simulación multifactor, del estilo de CreditMetrics, y usan el modelo de Vasicek por su fórmula para el requerimiento regulatorio **IRB** (*internal ratings-based*, basado en calificaciones internas) ([cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)). CreditRisk+ se prefiere cuando interesa rapidez y exactitud sin simular, en carteras de muchos préstamos pequeños. En R, el paquete `GCPM` implementa estas ideas (el antiguo paquete `CreditMetrics` se archivó en 2022 en CRAN, el repositorio de paquetes de R); el libre Open Source Risk Engine incluye simulación de migraciones sobre carteras. Con cualquier herramienta, hay que documentar la cópula, la calibración de las correlaciones y la semilla, y repetir el cuantil con otra.

## Ejercicios

**Ejercicio 13.1** ★☆☆. Calcula los umbrales de migración de un crédito de grado 1, cuya fila, de los destinos 1 a 5 e impago, es 90 %, 8,5 %, 1,2 %, 0,2 %, 0,05 % y 0,05 %. ¿Cuánto tiene que caer el valor de los activos para que incumpla?

**Pista.** Acumula desde el impago y aplica $\Phi^{-1}$.

**Solución.** $z_D=\Phi^{-1}(0{,}0005)=-3{,}29$, $z_5=\Phi^{-1}(0{,}001)=-3{,}09$, $z_4=\Phi^{-1}(0{,}003)=-2{,}75$, $z_3=\Phi^{-1}(0{,}015)=-2{,}17$ y $z_2=\Phi^{-1}(0{,}10)=-1{,}28$. Incumple si cae más de 3,29 desviaciones.

**Ejercicio 13.2** ★☆☆. Con los valores del bono de ejemplo, ¿cuánto pierde un grado 4 que incumple, comparado con quedarse en 4, y qué probabilidad tiene?

**Pista.** El impago recupera 55; la fila del grado 4 da la probabilidad.

**Solución.** $99{,}12-55=44{,}12$ por cada 100 de nominal, con probabilidad $4\,\%$.

**Ejercicio 13.3** ★★☆. Un sector tiene $\mu=2$ incumplimientos esperados y $\sigma^2=0{,}5$. Calcula $P(N=0)$ con mezcla y compárala con la de Poisson. Halla media y varianza.

**Pista.** $\alpha=2$, $\delta=\mu/(\alpha+\mu)$; usa [(13.6)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-bn) y [(13.7)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-var) con un tamaño.

**Solución.** $\alpha=2$ y $\delta=0{,}5$, así que $P(N=0)=0{,}5^2=0{,}25$, frente a $e^{-2}=0{,}135$. La media es 2 y la varianza $\mu+\sigma^2\mu^2=2+0{,}5\cdot4=4$, el doble que en Poisson.

**Ejercicio 13.4** ★★☆. Dos tamaños de banda, $\nu=1$ con $\pi_1=0{,}5$ y $\nu=2$ con $\pi_2=0{,}5$, y los valores $\alpha=2$, $\delta=0{,}5$. Calcula $g_0$, $g_1$ y $g_2$.

**Pista.** Aplica [(13.9)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-rec) con $n=1$ y $n=2$.

**Solución.** $g_0=0{,}25$. $g_1=\delta(1+1\cdot1)\,\pi_1g_0=0{,}5\cdot2\cdot0{,}5\cdot0{,}25=0{,}125$. $g_2=\delta(1+\tfrac12)\pi_1g_1+\delta(1+1)\pi_2g_0=0{,}5\cdot1{,}5\cdot0{,}5\cdot0{,}125+0{,}5\cdot2\cdot0{,}5\cdot0{,}25=0{,}046875+0{,}125=0{,}171875$.

**Ejercicio 13.5** ★★☆. Demuestra que con dos sectores independientes iguales, cada uno con la mitad de la cartera y la misma $\sigma^2$, el riesgo sistemático de la pérdida tiene la mitad de varianza que con un sector.

**Pista.** Cada sector aporta $\sigma^2(\mathrm{EL}/2)^2$ y las varianzas independientes se suman.

**Solución.** Con un sector el término es $\sigma^2\mathrm{EL}^2$. Con dos, $\sigma^2(\mathrm{EL}/2)^2+\sigma^2(\mathrm{EL}/2)^2=\sigma^2\mathrm{EL}^2/2$. El riesgo propio no cambia.

**Ejercicio 13.6** ★★☆. Sin mezcla, $g_0=e^{-\mu}$. ¿A partir de qué $\mu$ la doble precisión (mínimo positivo aproximado $4{,}9\cdot10^{-324}$) la convierte en 0? ¿Cómo lo evitas?

**Pista.** Toma logaritmos.

**Solución.** $e^{-\mu}<4{,}9\cdot10^{-324}$ cuando $\mu>324\ln10-\ln4{,}9\approx744{,}4$. Se calcula $g_n/g_0$ (con un factor de escala si crece demasiado) y se guarda $\ln g_0=-\mu$ aparte.

**Ejercicio 13.7** ★★★. Demuestra que cuando $\alpha\to\infty$ con $\mu$ fijo, la FGP de [(13.8)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-fgp) (un sector) tiende a la de Poisson compuesta $\exp\{\mu(Q(z)-1)\}$.

**Pista.** Escribe el cociente como $\bigl(1+\mu(1-Q)/\alpha\bigr)^{-\alpha}$.

**Solución.** En la demostración de [Teorema 13.10](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-fgp), $G=\bigl(1+\mu(1-Q)/\alpha\bigr)^{-\alpha}$. Como $(1+x/\alpha)^\alpha\to e^x$, $G\to e^{-\mu(1-Q)}=e^{\mu(Q-1)}$, que corresponde a $\sigma^2\to0$: sin factor común.

**Ejercicio 13.8** ★★★. En el modelo de un factor gaussiano, demuestra que $E[p(Y)]=p$, con $p(y)$ de [(13.4)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-pcond), y deduce que la correlación de incumplimiento entre dos deudores iguales es $(\Phi_2(c,c;\rho)-p^2)/(p(1-p))$, con $c=\Phi^{-1}(p)$.

**Pista.** El suceso $\{A\le c\}$ tiene probabilidad $p$ y, dado $Y$, los dos sucesos son independientes.

**Solución.** $E[p(Y)]=E[P(A\le c\mid Y)]=P(A\le c)=\Phi(c)=p$, porque $A\sim N(0,1)$. Para dos deudores, $P(D_1=1,D_2=1)=E[p(Y)^2]$, y como $(A_1,A_2)$ es normal bivariada con correlación $\rho$, esa probabilidad es $\Phi_2(c,c;\rho)$. La correlación de los indicadores es la covarianza, $\Phi_2-p^2$, entre la varianza $p(1-p)$.

## Con la IA

### Prompt para la IA: Otra fila de la matriz

```
Te doy una fila de una matriz de migración de tres grados más el impago. Pídeme que calcule los umbrales paso a paso, corrige cada paso y, al final, dame un valor de A y pregúntame a qué grado va. No uses datos de ninguna agencia.
```

### Prompt para la IA: Elige el modelo

```
Te describo una cartera (cuántos créditos, lo concentrada que está, qué datos hay de impagos y de calificaciones). Pregúntame, de a una, lo que necesitas para recomendar un modelo de umbral, CreditRisk+ o una fórmula granular, y di qué supuesto de cada uno puede fallar en mi caso.
```

## La idea clave

CreditMetrics mueve los activos de cada empresa y revalúa su deuda según el grado al que llega; CreditRisk+ sortea cuántos incumplimientos hay con una intensidad aleatoria y calcula la pérdida con una recursión, sin simular. Ambos dicen que, dado un factor, los deudores son independientes. Calibrados a la misma media y desviación, dan en esta cartera un 99,9 % parecido; la elección de la cópula lo cambia mucho más, y la fórmula granular no ve la concentración.

*Los modelos de cartera difieren en el mecanismo, pero todos inducen dependencia entre incumplimientos y miden la cola que resulta.*

## Pruébate

### Pruébate

- **¿Qué entra en la revaluación de CreditMetrics además del impago?**
  Respuesta: Los cambios de calificación, que cambian el descuento de los flujos pendientes.
- **¿De dónde salen los cortes sobre la normal?**
  Respuesta: De aplicar la inversa de la normal a las probabilidades acumuladas de la fila de la matriz.
- **¿Qué ley tiene el número de incumplimientos con un factor gamma?**
  Respuesta: Una binomial negativa.
- **¿Por qué se ajusta la intensidad al bandear?**
  Respuesta: Para que la pérdida esperada no cambie al redondear la exposición.
- **¿Cuándo se puede perder la recursión por el redondeo del computador?**
  Respuesta: Cuando $g_0$ se hace cero por ser muy pequeña o cuando hay restas entre números casi iguales, con varios sectores.
- **¿Qué le falta a la fórmula granular en una cartera concentrada?**
  Respuesta: El riesgo propio de los créditos grandes.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un modelo multifactor con factores de país y de industria, y cómo asigna pesos a cada empresa?
   Pista: busca «multi-factor credit portfolio model».
2. ¿Cómo se estima la correlación de activos si no se observan los activos?
   Pista: busca «asset correlation estimation from default data» o «equity correlation proxy».
3. ¿Qué es la contribución al VaR de un crédito en CreditRisk+ y por qué se define como una esperanza condicional?
   Pista: busca «risk contributions CreditRisk+».
4. ¿Qué aporta una aproximación de punto de silla para la cola de CreditRisk+?
   Pista: busca «saddlepoint approximation credit portfolio».
5. ¿Qué es la **concentración de nombre** y cómo se le pone capital en el pilar 2 de Basilea?
   Pista: busca «granularity adjustment».

## Para saber más

### Para saber más

- [CreditMetrics, Technical Document (web de MSCI)](https://www.msci.com/documents/10199/93396227-d449-4229-9143-24a94dab122f) · el documento de J.P. Morgan de 1997, en inglés
- [Gordy: A comparative anatomy of credit risk models](https://www.federalreserve.gov/econres/feds/a-comparative-anatomy-of-credit-risk-models.htm) · CreditMetrics y CreditRisk+ bajo una misma estructura
- [Haaf, Reiß y Schoenmakers: Numerically stable computation of CreditRisk+](https://www.wias-berlin.de/publications/wias-publ/run.jsp?template=abstract&type=Preprint&year=2003&number=846) · la recursión sin restas
- [Kurth y Tasche: Calculating Value-at-Risk contributions in CreditRisk+](https://arxiv.org/abs/cond-mat/0112045) · cómo repartir el cuantil entre los créditos
- [Paquete GCPM de R](https://cran.r-project.org/web/packages/GCPM/index.html) · modelos de cartera con simulación y CreditRisk+
- [Open Source Risk Engine](https://www.opensourcerisk.org/) · motor libre de riesgo, con análisis de crédito
