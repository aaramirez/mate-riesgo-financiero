---
titulo: "Pruebas de estrés: escenarios, modelos satélite y estrés inverso"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 18 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Pruebas de estrés: escenarios, modelos satélite y estrés inverso

*Un valor en riesgo (VaR) al 99 % dice cuánto se pierde en un mal día corriente. No dice qué pasa con el banco en una recesión, cuando los incumplimientos se disparan, las correlaciones cambian y el capital que hay que tener sube al mismo tiempo que se gasta. Este capítulo lleva a Banco Ejemplo por esa cadena, de las variables macro al ratio de capital, y le da la vuelta a la pregunta: en lugar de elegir un escenario y medir la pérdida, fija la pérdida que no se puede tolerar y busca el escenario más creíble que la provoca.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores midieron riesgos con probabilidades: un cuantil de pérdidas de mercado, una distribución de incumplimientos, un capital agregado en el [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html). Todos dependen de una muestra y de un modelo, y los dos suelen fallar justo cuando más importan. La **prueba de estrés** (*stress test*) pregunta otra cosa: **si ocurre esto, ¿qué le pasa al banco?** No necesita saber con qué probabilidad ocurre «esto», aunque conviene saber si es creíble.

**Observación 18.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares (M) de activos. **Fausto Arismendi**, su director de riesgos, pide saber qué escenario pondría el capital bajo el mínimo; **Nieves Landaeta** dirige la mesa de tesorería. El banco tiene 180 M de capital de nivel 1 ordinario, **CET1** (*Common Equity Tier 1*), y 1 350 M de **APR** (*RWA, risk-weighted assets*, activos ponderados por riesgo): un ratio de 13,33 %. Las cifras son simuladas y están en [`rf.py`](https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py).

> **Imagínalo así.** Antes de abrir un puente no se calcula solo el tráfico típico: se cargan camiones encima y se mide cuánto se dobla. Y, al revés, el ingeniero quiere saber **qué carga lo rompería** y si esa carga es de las que pueden llegar a verse en esa carretera. La primera pregunta es un escenario; la segunda, el estrés inverso.

*Diagrama: **La cadena del estrés.** Un escenario tiene una parte macroeconómica, que mueve la cartera de créditos, y una parte de mercado, que revalúa la mesa. Todo termina en el ratio de capital. Cada flecha es un modelo, y cada modelo se puede discutir.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-1))

## Sensibilidad, escenarios históricos e hipotéticos: qué mide cada uno

Hay tres formas de estresar una posición, y contestan preguntas distintas.

**Definición 18.2** (tres pruebas). Sea $L(\mathbf x)$ la pérdida de una cartera ante el cambio $\mathbf x$ de sus factores de riesgo. Un **análisis de sensibilidad** (*sensitivity analysis*) evalúa $L$ moviendo **un factor** y dejando los demás quietos. Un **escenario histórico** (*historical scenario*) evalúa $L$ en un $\mathbf x$ que ya ocurrió. Un **escenario hipotético** (*hypothetical scenario*) evalúa $L$ en un $\mathbf x$ elegido por juicio experto, haya ocurrido o no.

Aplicadas a la mesa del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con revaluación completa e instantánea (los factores son el rendimiento logarítmico de las acciones y del euro, el cambio de la tasa del bono y el de la volatilidad implícita):

| prueba | cambio de los factores | pérdida (M) |
|---|---|---|
| sensibilidad a acciones | −0,10 | 2,59 |
| sensibilidad al euro | −0,10 | 1,90 |
| sensibilidad a la tasa | +100 pb (puntos básicos) | 2,16 |
| sensibilidad a la volatilidad | +5 puntos | 0,57 |
| histórico: el peor día de la serie (el 1 729) | (−12,2 %; −5,7 %; +16 pb; +5,9 puntos) | 5,01 |
| hipotético | (−10 %; −3 %; +50 pb; +10 puntos) | 4,90 |

*Diagrama: **La misma mesa, tres lentes.** Las barras azules aíslan un factor; la roja repite un día que ya pasó; la verde es una historia construida.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-2))

La sensibilidad sirve para saber **de qué depende** la cartera y para poner límites, pero ningún mercado mueve un solo factor. El escenario histórico es creíble porque ocurrió, pero el próximo desastre puede tener otra forma, y la cartera de hoy quizá no existía entonces. El hipotético puede incorporar lo que nunca pasó, a cambio de una objeción permanente: «¿por qué ese y no otro?». El resto del capítulo contesta esa objeción con dos herramientas: una medida de plausibilidad y el estrés inverso.

Ninguno de los tres es un VaR. El **valor en riesgo** ([cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html)) al 99 % a un día es 0,794 M con la normal; el hipotético de 4,90 M es seis veces esa cifra y no contradice nada, porque no dice con qué frecuencia ocurre.

## Modelos satélite: de las variables macro a la PD y la LGD por regresión (la regresión está en Modelos lineales; los vectores autorregresivos, en Econometría)

Un escenario macro dice «el producto cae 2 % y el desempleo sube a 11 %». La cartera de créditos no entiende ese idioma: entiende **PD** (*probability of default*, probabilidad de incumplimiento) y **LGD** (*loss given default*, pérdida dado el incumplimiento). El puente es un **modelo satélite** (*satellite model*): una regresión, separada del modelo macro, que traduce las variables del escenario a los parámetros de riesgo.

**Definición 18.3** (satélite logístico). Sea $p_t\in(0,1)$ la tasa de incumplimiento anualizada del trimestre $t$ y $\mathbf s_t$ las variables macro. El satélite logístico supone

$$
\ln\frac{p_t}{1-p_t}=\beta_0+\boldsymbol\beta^\top\mathbf s_t+\varepsilon_t .\tag{18.1}
$$

Se estima por [mínimos cuadrados](https://aaramirez.github.io/mate-modelos-lineales/02-modelo-lineal-como-proyeccion.html) sobre el **logit** $y_t=\ln(p_t/(1-p_t))$.

La transformación logit evita que un escenario extremo produzca una PD negativa o mayor que 1. El banco tiene 60 trimestres simulados con el crecimiento del **PIB** (*GDP, gross domestic product*, producto interno bruto), el desempleo, la tasa de interés y la tasa de incumplimiento (`rf.macro()`), con dos recesiones. Prueba primero con una sola variable.

> **Laboratorio interactivo: Modelo satélite: ajusta la tasa de incumplimiento sobre el crecimiento del PIB y mira la PD estresada**
>
> Arranca con una curva plana. Mueve la ordenada y la pendiente para acercarla a los puntos. **Apuesta antes de ajustar**: si el PIB pasa de +3 % a −3 %, ¿por cuánto se multiplica la PD? Después pulsa «Ajustar» y mira el efecto de otros escenarios de PIB.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-lab-1

Con las tres variables el ajuste es

$$
\begin{aligned}
\ln\frac{p}{1-p}={}&-4{,}654-0{,}113\,\mathrm{PIB}\\
&+0{,}104\,\mathrm{desempleo}+0{,}074\,\mathrm{tasa},
\end{aligned}
$$

con errores estándar 0,113, 0,008, 0,009 y 0,010, y $R^2=0{,}948$ (con solo el PIB, $R^2=0{,}820$). Los signos son los esperados: menos producto, más desempleo y tasas más altas traen más incumplimientos. Un $R^2$ así de alto es cortesía de los datos simulados; con datos reales hay rezagos, rupturas y pocas recesiones para estimar.

*Diagrama: **Observado y ajustado.** Las dos bandas sombreadas son las recesiones sembradas. El ajuste se gana casi todo en ellas: sin recesiones en la muestra, no habría con qué estimar.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-3))

**Proposición 18.4** (el satélite multiplica los momios). Si el escenario pasa de $\mathbf s$ a $\mathbf s+\Delta$, los **momios** (*odds*) $o=p/(1-p)$ se multiplican por $e^{\boldsymbol\beta^\top\Delta}$. Si además $\boldsymbol\beta^\top\Delta>0$, la PD se multiplica por un factor mayor que 1 y menor que $e^{\boldsymbol\beta^\top\Delta}$.

**Demostración · [Proposición 18.4](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-momios).** De [(18.1)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-logit) sin el error, $\ln o=\beta_0+\boldsymbol\beta^\top\mathbf s$, luego $\ln o'-\ln o=\boldsymbol\beta^\top\Delta$. Sea $m=e^{\boldsymbol\beta^\top\Delta}>1$. Con $p=o/(1+o)$,

$$
\frac{p'}{p}=\frac{mo}{1+mo}\cdot\frac{1+o}{o}=\frac{m(1+o)}{1+mo}.
$$

El numerador menos el denominador es $m-1>0$, así que $p'/p>1$; y como $1+o<1+mo$, el cociente es menor que $m$. $\blacksquare$

∎

Un punto más de desempleo multiplica los momios por $e^{0{,}104}=1{,}11$, y un punto menos de PIB, por $1{,}12$. Con PD pequeñas, momios y probabilidad casi coinciden.

Dos advertencias. La regresión estima una asociación, no una causa. Y el satélite mira cada trimestre por separado: para que las variables macro tengan dinámica propia y coherente entre sí se usa un [vector autorregresivo](https://aaramirez.github.io/mate-econometria/11-var-y-johansen.html).

### La LGD: cuando no hay datos, un modelo declarado

`rf.macro()` no trae recuperaciones, así que no hay regresión de LGD posible. Banco Ejemplo usa la función de Frye y Jacobs, que ata la LGD de un año a la tasa de incumplimiento de ese año sin parámetros nuevos: necesita la PD media (2,39 %, la de los 60 trimestres), la LGD media (45 %) y una correlación de activos $\varrho=0{,}15$ (la de la cartera de referencia del [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)).

**Definición 18.5** (LGD de Frye y Jacobs). Sea $\bar p$ la PD media, $\bar\ell$ la LGD media y $EL=\bar p\,\bar\ell$ la **EL** (*expected loss*, pérdida esperada). En un año con tasa de incumplimiento $p$, la LGD es

$$
\begin{gathered}
\ell(p)=\frac{\Phi\bigl(\Phi^{-1}(p)-k\bigr)}{p},\\
k=\frac{\Phi^{-1}(\bar p)-\Phi^{-1}(EL)}{\sqrt{1-\varrho}} .
\end{gathered}\tag{18.2}
$$

Aquí $k=0{,}347$, y la tasa de pérdida del año es $p\,\ell(p)=\Phi(\Phi^{-1}(p)-k)$. A la PD media la función da 41,9 %, no 45 %: la media de 45 % está ponderada por los incumplimientos, que se concentran en los años malos.

**Proposición 18.6** (la pérdida crece más que proporcionalmente). Si $k>0$, la elasticidad de la tasa de pérdida $p\,\ell(p)$ respecto de $p$ es mayor que 1, y $\ell(p)$ es creciente.

**Demostración · [Proposición 18.6](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-amplifica).** Sean $z=\Phi^{-1}(p)$ y $h(z)=\phi(z)/\Phi(z)$. La elasticidad es $\dfrac{d\ln\Phi(z-k)}{d\ln\Phi(z)}=\dfrac{h(z-k)}{h(z)}$. Basta que $h$ sea decreciente. Derivando, con $\phi'=-z\phi$, $h'(z)=-h(z)\,(z+h(z))$. Si $z\ge0$, $z+h(z)>0$. Si $z<0$, para $t<z$ es $t/z>1$, así que

$$
\Phi(z)=\int_{-\infty}^{z}\phi(t)\,dt<\int_{-\infty}^{z}\frac{t}{z}\,\phi(t)\,dt=\frac{\phi(z)}{-z},
$$

es decir $h(z)>-z$. En los dos casos $h'<0$, así que $h(z-k)>h(z)$. Elasticidad mayor que 1 significa que $\ell(p)=p\,\ell(p)/p$ crece. $\blacksquare$

∎

## Estresar una matriz de correlación sin perder la definida positiva

En una crisis las correlaciones cambian, y Fausto quiere imponerlo: «supón que divisa, tasa y volatilidad se mueven juntas». El problema, que el [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html) presenta, es que no cualquier tabla de números entre −1 y 1 es una matriz de correlación: debe ser **semidefinida positiva** (*positive semidefinite*), o alguna cartera tendría varianza negativa.

La matriz de calma de la mesa (acciones, divisa, tasa, volatilidad) es `rf.RHO`, con −0,70 entre acciones y volatilidad. Editar un bloque a mano puede chocar con las entradas que no se tocan.

*Diagrama: **Estresar y verificar.** La prueba es el menor autovalor. Hay una vía que nunca falla: mezclar con otra matriz que ya sea válida.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-4))

> **Laboratorio interactivo: Correlaciones de crisis: sube las correlaciones de un bloque y mira la matriz perder la definida positiva**
>
> Arranca en la matriz original. **Apuesta antes**: si impones la misma correlación ρ entre divisa, tasa y volatilidad, ¿desde qué ρ deja de ser una matriz de correlación? Mueve ρ, cambia de bloque y prueba la reparación.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-lab-2

Con $\rho=0{,}6$ en ese bloque el menor autovalor es −0,15.

*Diagrama: **Antes, estresada y reparada.** La reparación cambia entradas que nadie pidió cambiar, como la de acciones con volatilidad.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-5))

**Teorema 18.7** (mezclar correlaciones). Si $R$ y $R_c$ son matrices de correlación y $\lambda\in[0,1]$, entonces $R_\lambda=(1-\lambda)R+\lambda R_c$ es de correlación. Si $R$ es definida positiva y $\lambda<1$, $R_\lambda$ también lo es.

**Demostración · [Teorema 18.7](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-mezcla).** $R_\lambda$ es simétrica y su diagonal es $(1-\lambda)+\lambda=1$. Para todo $\mathbf a$,

$$
\mathbf a^\top R_\lambda\mathbf a=(1-\lambda)\,\mathbf a^\top R\,\mathbf a+\lambda\,\mathbf a^\top R_c\,\mathbf a\ge0,
$$

suma de dos términos no negativos. Si $R$ es definida positiva, $\lambda<1$ y $\mathbf a\ne0$, el primero es estrictamente positivo. $\blacksquare$

∎

Por ejemplo, con una matriz de crisis válida (acciones-divisa 0,6, acciones-tasa 0,4, acciones-volatilidad −0,85, divisa-tasa 0,3, divisa-volatilidad −0,5, tasa-volatilidad −0,4; menor autovalor 0,14), $\lambda=1$ sube el VaR delta-normal al 99 % de 0,794 a 0,823 M, y toda mezcla intermedia es válida. Es la forma recomendable: se discute la matriz de crisis entera, una sola vez, y no hay que reparar nada.

Cuando el supuesto viene como edición de entradas, hay que reparar. El paso central es este.

**Teorema 18.8** (la semidefinida positiva más cercana). Sea $A=Q\Lambda Q^\top$ simétrica, con $Q$ ortogonal y $\Lambda=\operatorname{diag}(\lambda_i)$. Entre las matrices semidefinidas positivas $B$, la que minimiza la norma de Frobenius $\|A-B\|_F$ es $A_+=Q\,\operatorname{diag}(\max(\lambda_i,0))\,Q^\top$, y la distancia mínima es $\bigl(\sum_{\lambda_i<0}\lambda_i^2\bigr)^{1/2}$.

**Demostración · [Teorema 18.8](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-recorte).** La norma de Frobenius no cambia al multiplicar por matrices ortogonales. Con $C=Q^\top BQ$, que es semidefinida positiva si y solo si $B$ lo es,

$$
\|A-B\|_F^2=\|\Lambda-C\|_F^2=\sum_i(\lambda_i-c_{ii})^2+\sum_{i\ne j}c_{ij}^2\ge\sum_i(\lambda_i-c_{ii})^2 .
$$

Como $c_{ii}=\mathbf e_i^\top C\,\mathbf e_i\ge0$, cada término es al menos $\min(\lambda_i,0)^2$. La cota se alcanza con $C=\operatorname{diag}(\max(\lambda_i,0))$, y solo con ella. $\blacksquare$

∎

$A_+$ ya no tiene unos en la diagonal. Reescalarla (lo que hace el laboratorio) da una matriz de correlación válida pero no la más cercana; para eso está el algoritmo de Higham del [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html). Fíjate además en el resultado: con la matriz reparada la desviación de la mesa **baja** de 0,341 a 0,313 M. Un estrés de correlaciones no sube el riesgo por sí solo: depende de los signos de las posiciones.

## Plausibilidad de un escenario: la distancia de Mahalanobis y las regiones elípticas de confianza

Perder 5 M con un escenario imposible no informa de nada. Hace falta medir cuán lejos está un escenario de lo corriente, teniendo en cuenta que unos factores se mueven más que otros y que algunos van juntos.

**Definición 18.9** (distancia de Mahalanobis). Sea $\Sigma$ definida positiva la covarianza de los factores y $\boldsymbol\mu$ su media. La **distancia de Mahalanobis** (*Mahalanobis distance*) del escenario $\mathbf x$ es

$$
d(\mathbf x)=\sqrt{(\mathbf x-\boldsymbol\mu)^\top\Sigma^{-1}(\mathbf x-\boldsymbol\mu)} .\tag{18.3}
$$

Con un solo factor es el número de desviaciones estándar. Para los movimientos diarios de la mesa se toma $\boldsymbol\mu=0$ y la covarianza de `rf.SIGMA`.

> **Laboratorio interactivo: Plausibilidad: mueve un escenario en el plano de dos factores y mira su distancia y la elipse de probabilidad**
>
> Hay dos escenarios marcados, A (acciones −3 %, euro −1 %) y B (acciones −2,2 %, euro +1,2 %). **Apuesta antes**: ¿cuál es menos plausible? Después arrastra tu propio escenario y busca otros con la misma distancia.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-lab-3

**Teorema 18.10** (regiones elípticas). Si $\mathbf X\sim N(\boldsymbol\mu,\Sigma)$ en $\mathbb R^n$ con $\Sigma$ definida positiva, entonces $d(\mathbf X)^2\sim\chi^2_n$, y la elipsoide $\{d(\mathbf x)\le r\}$ tiene probabilidad $F_{\chi^2_n}(r^2)$. Además $d$ no cambia si los factores se transforman por $\mathbf Y=M\mathbf X+\mathbf c$ con $M$ invertible.

**Demostración · [Teorema 18.10](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-ji).** Sea $\Sigma=AA^\top$ y $\mathbf Z=A^{-1}(\mathbf X-\boldsymbol\mu)$, que es [normal estándar](https://aaramirez.github.io/mate-probabilidad/14-normal-multivariante.html) en $\mathbb R^n$. Entonces $d(\mathbf X)^2=\mathbf Z^\top A^\top(AA^\top)^{-1}A\mathbf Z=\mathbf Z^\top\mathbf Z$, suma de $n$ cuadrados de normales estándar independientes. Para la invariancia, $\mathbf Y$ tiene media $M\boldsymbol\mu+\mathbf c$ y covarianza $M\Sigma M^\top$, y con $\mathbf v=\mathbf x-\boldsymbol\mu$

$$
(M\mathbf v)^\top(M\Sigma M^\top)^{-1}(M\mathbf v)=\mathbf v^\top M^\top M^{-\top}\Sigma^{-1}M^{-1}M\mathbf v=\mathbf v^\top\Sigma^{-1}\mathbf v.\qquad\blacksquare
$$

∎

La invariancia dice que da igual medir las acciones en porcentaje o en dólares. Con $n=2$, $F_{\chi^2_2}(r^2)=1-e^{-r^2/2}$, la fórmula que usa el laboratorio. A igual $r$, la probabilidad encerrada **baja** al crecer la dimensión: con 2 factores, $r=3$ encierra el 98,9 %; con 4, solo el 93,9 %. Comparar distancias entre problemas de distinto tamaño no tiene sentido sin decir $n$.

Un experto rara vez especifica todos los factores. Dice «las acciones caen 10 %», y hay que decidir qué hacen los demás. Ponerlos en cero no es neutral.

**Teorema 18.11** (completar un escenario parcial). Parte $\mathbf X=(\mathbf X_1,\mathbf X_2)$, normal de media cero y covarianza definida positiva con bloques $\Sigma_{ij}$. Entre los escenarios con $\mathbf x_1$ fijado, la distancia de Mahalanobis es mínima en $\mathbf x_2=\Sigma_{21}\Sigma_{11}^{-1}\mathbf x_1=E[\mathbf X_2\mid\mathbf X_1=\mathbf x_1]$, y vale $\sqrt{\mathbf x_1^\top\Sigma_{11}^{-1}\mathbf x_1}$.

**Demostración · [Teorema 18.11](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-completar).** Sean $B=\Sigma_{21}\Sigma_{11}^{-1}$ y $\mathbf U=\mathbf X_2-B\mathbf X_1$. Se tiene $\operatorname{Cov}(\mathbf U,\mathbf X_1)=\Sigma_{21}-B\Sigma_{11}=0$, así que $(\mathbf X_1,\mathbf U)$ tiene covarianza diagonal por bloques, con bloques $\Sigma_{11}$ y $S=\Sigma_{22}-B\Sigma_{12}$. Por la invariancia de [Teorema 18.10](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-ji),

$$
d(\mathbf x)^2=\mathbf x_1^\top\Sigma_{11}^{-1}\mathbf x_1+(\mathbf x_2-B\mathbf x_1)^\top S^{-1}(\mathbf x_2-B\mathbf x_1).
$$

$S$ es definida positiva, así que el segundo término es no negativo y se anula solo en $\mathbf x_2=B\mathbf x_1$. Como $\mathbf U$ es independiente de $\mathbf X_1$ (normales no correlacionadas), $E[\mathbf X_2\mid\mathbf X_1=\mathbf x_1]=B\mathbf x_1$. $\blacksquare$

∎

*Diagrama: **Completar un escenario.** La recta azul pasa por los puntos donde la línea vertical de cada caída de las acciones toca la elipse más pequeña.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-6))

En la mesa, con las acciones en −0,10, el completado es euro −1,44 %, tasa −12 pb y volatilidad +4,48 puntos, y $d=8$: las mismas 8 desviaciones que la caída de las acciones sola. La pérdida sube de 2,59 a 2,85 M.

## Estrés inverso como problema de optimización: el escenario más plausible que lleva el capital bajo el mínimo (los multiplicadores de Lagrange están en Cálculo en varias variables)

Los escenarios anteriores van de la causa al daño. El **estrés inverso** (*reverse stress testing*) va del daño a la causa.

**Definición 18.12** (problema de estrés inverso). Fijada una pérdida $\ell$ que no se tolera, el escenario de estrés inverso es

$$
\begin{gathered}
\mathbf x^*=\arg\min_{\mathbf x}\ d(\mathbf x)^2\\
\text{sujeto a}\quad L(\mathbf x)\ge\ell .
\end{gathered}\tag{18.4}
$$

«El capital baja del mínimo» es una condición de este tipo. En Banco Ejemplo el mínimo que se usa aquí es 7 % de CET1 sobre APR: el 4,5 % del [requisito de Basilea](https://www.bis.org/committees/bcbs/basel-framework/standard/rbc/20/inforce/2023-01-01/published/2020-11-26) más el [colchón de conservación](https://www.bis.org/committees/bcbs/basel-framework/standard/rbc/30/inforce/2019-12-15/published/2019-12-15) de 2,5 %. Con APR fijos, el banco puede perder $180-0{,}07\cdot1\,350=85{,}5$ M antes de cruzarlo.

La mesa sola no llega a esa cifra, así que el capital se rompe por el crédito (se verá al final). Para ver la geometría se usa un objetivo que sí está a su alcance: **perder 1 M en un día** con dos factores, acciones y euro. Si la pérdida es lineal, $L(\mathbf x)=\mathbf w^\top\mathbf x$, con $\mathbf w=-\mathbf b$ de las sensibilidades del [cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html): $\mathbf w=(-17{,}94;\,-20)$ M. La condición $L=1$ es una recta en el plano, y hay infinitos escenarios sobre ella.

> **Laboratorio interactivo: Estrés inverso: busca sobre la curva de pérdida fija el punto más cercano en distancia de Mahalanobis**
>
> Cada punto de la curva roja pierde 1 M. Muévete sobre ella buscando la distancia más pequeña y compara con lo que elegiría un experto. **Apuesta antes de revelar**: ¿qué composición tiene el escenario más plausible? Cambia después a revaluación completa.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-lab-4

## Solución cerrada en el caso lineal y gaussiano, y búsqueda numérica en el no lineal

**Teorema 18.13** (estrés inverso lineal y gaussiano). Sea $\mathbf X\sim N(0,\Sigma)$ con $\Sigma$ definida positiva, $L=\mathbf w^\top\mathbf X$ con $\mathbf w\ne0$ y $\ell>0$. El problema [(18.4)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-inverso) tiene solución única,

$$
\begin{gathered}
\mathbf x^*=\frac{\ell\,\Sigma\mathbf w}{\mathbf w^\top\Sigma\mathbf w},\\
d^*=\frac{\ell}{\sqrt{\mathbf w^\top\Sigma\mathbf w}} .
\end{gathered}\tag{18.5}
$$

Además $\mathbf x^*=E[\mathbf X\mid L=\ell]$ y $P(L\ge\ell)=1-\Phi(d^*)$.

**Demostración · [Teorema 18.13](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-cerrada).** En el borde $\mathbf w^\top\mathbf x=\ell$, los [multiplicadores de Lagrange](https://aaramirez.github.io/mate-calculo-varias-variables/) piden $2\Sigma^{-1}\mathbf x=\lambda\mathbf w$, es decir $\mathbf x=\tfrac\lambda2\Sigma\mathbf w$; la restricción da $\tfrac\lambda2=\ell/\mathbf w^\top\Sigma\mathbf w$. Que es el mínimo global, también entre los que pierden **más** que $\ell$, sale de Cauchy-Schwarz: con $\Sigma=AA^\top$,

$$
\ell\le\mathbf w^\top\mathbf x=(A^\top\mathbf w)^\top(A^{-1}\mathbf x)\le\sqrt{\mathbf w^\top\Sigma\mathbf w}\;d(\mathbf x),
$$

con las dos igualdades solo si $\mathbf w^\top\mathbf x=\ell$ y $A^{-1}\mathbf x$ es múltiplo de $A^\top\mathbf w$: el punto hallado. Para la media condicional, $(\mathbf X,L)$ es normal con $\operatorname{Cov}(\mathbf X,L)=\Sigma\mathbf w$ y $\operatorname{Var}L=\mathbf w^\top\Sigma\mathbf w$, así que $E[\mathbf X\mid L=\ell]=\Sigma\mathbf w\,\ell/\mathbf w^\top\Sigma\mathbf w$. Por último, $L/\sqrt{\mathbf w^\top\Sigma\mathbf w}$ es normal estándar. $\blacksquare$

∎

Con las cifras de la mesa, $\mathbf x^*=$ (acciones −4,02 %; euro −1,39 %) y $d^*=3{,}52$. Un experto que solo movía las acciones habría elegido −5,58 %, con $d=4{,}68$; solo el euro, −5,00 %, con $d=8{,}74$. El más plausible **reparte** el daño según $\Sigma\mathbf w$: cada factor se mueve en proporción a su covarianza con la pérdida.

Observa las dos probabilidades. La de perder 1 M o más es $1-\Phi(3{,}52)=0{,}022\,\%$. La de caer **fuera** de la elipse que toca la recta es $e^{-3{,}52^2/2}=0{,}21\,\%$, diez veces mayor: fuera de la elipse hay muchos escenarios que no pierden 1 M, por ejemplo grandes subidas. No las confundas al informar.

*Diagrama: **La elipse que crece hasta tocar la pérdida.** Recta azul: pérdida lineal. Curva roja: con las opciones revaluadas. El punto de contacto es el escenario de estrés inverso.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-7))

**Proposición 18.14** (el punto no depende de la cola). Si la densidad de $\mathbf X$ es $g(d(\mathbf x)^2)$ con $g$ estrictamente decreciente, el escenario de **máxima densidad** con $L(\mathbf x)\ge\ell$ es el mismo que minimiza $d$, sea cual sea $g$.

**Demostración · [Proposición 18.14](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-eliptico).** Como $g$ es estrictamente decreciente, $g(d(\mathbf x)^2)\ge g(d(\mathbf y)^2)$ equivale a $d(\mathbf x)\le d(\mathbf y)$. Maximizar la densidad sobre un conjunto es minimizar $d$ sobre él. $\blacksquare$

∎

La t de Student multivariante es de este tipo: cambiar la normal por una cola pesada no mueve el escenario, solo su probabilidad.

### El caso no lineal

Con las opciones vendidas, $L$ ya no es lineal. No hay fórmula, pero sí una condición que la solución debe cumplir.

**Proposición 18.15** (condición de primer orden). Sea $L$ continuamente derivable, $\ell>L(0)$ y $\mathbf x^*$ un mínimo local de $d^2$ (con $\boldsymbol\mu=0$) sobre $\{L\ge\ell\}$ con $\nabla L(\mathbf x^*)\ne0$. Entonces $L(\mathbf x^*)=\ell$ y existe $\kappa\ge0$ con $\mathbf x^*=\kappa\,\Sigma\,\nabla L(\mathbf x^*)$.

**Demostración · [Proposición 18.15](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-kkt).** $\mathbf x^*\ne0$ porque $L(0)<\ell$. Si fuera $L(\mathbf x^*)>\ell$, por continuidad los puntos $(1-t)\mathbf x^*$ con $t>0$ pequeño seguirían en el conjunto y tendrían $d$ menor: contradicción. Luego la restricción está activa y el teorema de los multiplicadores da $2\Sigma^{-1}\mathbf x^*=\lambda\nabla L(\mathbf x^*)$. Si $\lambda<0$, moverse en la dirección $-\mathbf x^*$ cambia $L$ en $-\nabla L^\top\mathbf x^*\,t=-(2/\lambda)\,d^2t>0$ a primer orden, así que se seguiría en el conjunto con $d$ menor: contradicción. Basta tomar $\kappa=\lambda/2$. $\blacksquare$

∎

La condición es la de la fórmula lineal con $\mathbf w$ reemplazado por el gradiente en el propio punto. No garantiza que el mínimo sea global: hay que optimizar desde **varios puntos de partida**. Con revaluación completa, el escenario de la mesa que pierde 1 M es (acciones −3,66 %; euro −1,08 %), con $d=3{,}08$: más plausible que el lineal, porque las opciones vendidas tienen gamma negativa y las caídas y subidas hacen más daño del que dice la recta. Con los cuatro factores, la solución completa es (−3,05 %; −0,89 %; +2 pb; +1,57 puntos) y $d=2{,}75$: en esta mesa, la tasa y la volatilidad abren un camino más corriente hacia la misma pérdida.

*Diagrama: **Del umbral al escenario.** El último paso importa: un punto sin historia económica que lo explique no convence a nadie.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-8))

### Práctica (en la terminal): Estrés inverso de la mesa con `scipy.optimize.minimize`, contra la fórmula cerrada

Resuelves [(18.4)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-inverso) con dos factores, lineal y con revaluación completa. Trabaja en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `estres_inverso.py`.

```
"""Cap. 18: estrés inverso de la mesa en dos factores (acciones y euro). Uso: python estres_inverso.py"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize

from rf import SIGMA, delta_gamma, perdida_mesa

PERDIDA = 1.0                      # millones: la pérdida que se quiere provocar
S = SIGMA[:2, :2]                  # covarianza diaria de acciones y euro
Si = np.linalg.inv(S)
b, _ = delta_gamma()
w = -b[:2]                         # pérdida lineal = w·x

def d2(x):
    return x @ Si @ x

def lineal(x):
    return w @ x

def completa(x):
    return perdida_mesa(np.r_[x, 0.0, 0.0])[0]

def inverso(perdida):
    mejor = None
    for x0 in ([-0.05, 0.0], [0.0, -0.05], [-0.03, -0.03]):     # varios puntos de partida
        r = optimize.minimize(d2, x0, method="SLSQP", options={"ftol": 1e-14}, bounds=[(-0.5, 0.5)] * 2,
                              constraints={"type": "eq", "fun": lambda x: perdida(x) - PERDIDA})
        if r.success and (mejor is None or r.fun < mejor.fun):
            mejor = r
    return mejor.x, np.sqrt(mejor.fun)

cerrada = PERDIDA * S @ w / (w @ S @ w)
print("fórmula cerrada  ", np.round(100 * cerrada, 3), "%   d =", round(PERDIDA / np.sqrt(w @ S @ w), 4))
for nombre, f in (("lineal numérico", lineal), ("revaluación    ", completa)):
    x, d = inverso(f)
    print(f"{nombre}  ", np.round(100 * x, 3), "%   d =", round(d, 4), "  pérdida =", round(f(x), 4))

x_num, _ = inverso(lineal)
print("cociente x*/(S w):", np.round(x_num / (S @ w), 6))

x = np.linspace(-0.09, 0.02, 200)
plt.plot(100 * x, 100 * (PERDIDA - w[0] * x) / w[1], label="pérdida lineal = 1 M")
t = np.linspace(0, 2 * np.pi, 200)
elipse = PERDIDA / np.sqrt(w @ S @ w) * np.linalg.cholesky(S) @ np.vstack([np.cos(t), np.sin(t)])
plt.plot(100 * elipse[0], 100 * elipse[1], label="elipse tangente")
plt.plot(*(100 * cerrada), "ko", label="escenario más plausible")
plt.xlabel("acciones (%)")
plt.ylabel("euro (%)")
plt.axis([-9, 3, -6, 4])
plt.legend()
plt.savefig("estres_inverso.png", dpi=120)
plt.show()
```

2. Ejecútalo.

```
python estres_inverso.py
```

3. Cambia `PERDIDA` a 2 y compara las dos soluciones.

**Qué observar:** las dos componentes de `x*/(S w)` son iguales (12,37, que es $1/\mathbf w^\top\Sigma\mathbf w$): la solución apunta en la dirección $\Sigma\mathbf w$. La cerrada y la numérica dan (−4,025 %; −1,390 %) con $d=3{,}5177$; la revaluación completa, (−3,66 %; −1,08 %) con $d=3{,}08$.

## Proyectar balance, pérdidas y capital a tres años, y combinar el estrés con probabilidades

Una prueba de estrés de solvencia no es un golpe de un día: es una trayectoria. Banco Ejemplo proyecta tres años con supuestos simples y **declarados**:

- el balance es constante y no hay dividendos ni impuestos;
- el satélite de tres variables se aplica a toda la cartera de créditos, 1 500 M, con la LGD de [(18.2)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-frye);
- el ingreso antes de pérdidas de crédito es $P=29{,}6$ M al año: los 13,5 M de resultado ajustado por pérdida esperada de los negocios más la pérdida esperada a la PD media;
- los APR cambian solo por la cartera de empresas (500 M), con la función $K$ de la fórmula **IRB** (*internal ratings-based*, basada en calificaciones internas) del [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html), desde la PD de referencia $p_0=2{,}25\,\%$ (la del escenario medio), con la LGD fija en 45 % y vencimiento efectivo $M=2{,}5$ años;
- el escenario de mercado golpea la mesa una vez, el año 1.

**Definición 18.16** (recursión del capital). Con $p_t$ la PD del año $t$ según el satélite y $M_t$ la pérdida de la mesa,

$$
\begin{gathered}
C_t=C_{t-1}+P-p_t\,\ell(p_t)\,E-M_t,\\
W_t=W_0+12{,}5\,E_e\,\bigl[K(p_t)-K(p_0)\bigr],\\
\text{ratio}_t=C_t/W_t,
\end{gathered}\tag{18.6}
$$

con $C_0=180$, $W_0=1\,350$, $E=1\,500$ y $E_e=500$ M.

Las trayectorias (PIB, desempleo y tasa, en %) son estas; la histórica repite los doce trimestres 21 a 32 de la serie, en promedios anuales, y las demás son hipótesis del banco.

| trayectoria | año 1 | año 2 | año 3 | golpe a la mesa |
|---|---|---|---|---|
| base | 2,5 · 7,8 · 4,7 | igual | igual | ninguno |
| adversa | 0 · 8,5 · 6 | 1 · 9 · 5,5 | 2 · 8,5 · 5 | la mitad del hipotético |
| histórica | −1,9 · 8,6 · 5,9 | 0,5 · 10,6 · 5,4 | 2,8 · 9,3 · 5,6 | el peor día |
| severa | −2,5 · 10 · 6,5 | −1 · 11 · 6 | 1 · 10 · 5,5 | el hipotético |

> **Laboratorio interactivo: Escenario macro: mueve desempleo, tasas y tipo de cambio y mira cómo suben las PD y cambia el ratio año a año**
>
> Arranca en la trayectoria base. **Apuesta antes**: con la severa, ¿cuál es el ratio CET1 más bajo de los tres años? Luego construye la tuya con los deslizadores y busca cuánto hay que forzarla para cruzar el 7 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-lab-5

| ratio CET1 (%) | hoy | año 1 | año 2 | año 3 |
|---|---|---|---|---|
| base | 13,33 | 14,49 | 15,65 | 16,80 |
| adversa | 13,33 | 12,91 | 13,71 | 15,01 |
| histórica | 13,33 | 11,90 | 12,32 | 13,86 |
| severa | 13,33 | 10,84 | 10,69 | 11,72 |

*Diagrama: **Cuatro trayectorias y el mínimo.** Ninguna cruza el 7 %. Eso no dice que el banco esté a salvo: dice que hay que buscar más lejos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-9))

En la severa la PD pasa de 2,25 % a 5,50 % en el año 1 y las pérdidas de crédito suman 96,7 M en tres años. Mira cuál es el eslabón que más pesa.

> **Laboratorio interactivo: Del escenario al capital: encadena escenario, satélite, PD, pérdidas y capital y mira en qué eslabón amplifica más**
>
> Arranca en la severa con LGD fija, APR fijos y sin la mesa. **Apuesta antes**: en el año 1, ¿qué eslabón quita más puntos de ratio: la LGD que sube, los APR que suben o la pérdida de la mesa? Enciende los tres y cambia la severidad y el año.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-lab-6

**Proposición 18.17** (más PD, menos ratio). Sean $\ell(p)$ como en [(18.2)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-frye) y $K$ no decreciente en el intervalo de las PD consideradas. Si $C_t>0$ y $W_t>0$, el ratio del año $t$ es estrictamente decreciente en cada $p_s$, $s\le t$.

**Demostración · [Proposición 18.17](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-monotonia).** De [(18.6)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-capital), $C_t=C_0+\sum_{s\le t}\bigl(P-E\,p_s\ell(p_s)-M_s\bigr)$, y por [Proposición 18.6](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-amplifica) $p\,\ell(p)$ es estrictamente creciente: al subir $p_s$, $C_t$ baja. $W_t$ depende solo de $p_t$ y no decrece con ella. Un numerador positivo que baja, dividido por un denominador positivo que no baja, baja. $\blacksquare$

∎

La hipótesis sobre $K$ importa: la fórmula IRB es creciente en las PD de este capítulo, pero a PD muy altas deja de serlo, porque el capital cubre la pérdida **inesperada**.

### El estrés inverso del capital

Ahora sí: el escenario macro más plausible que, repetido tres años, deja el ratio en 7 % al final del tercero. Es [(18.4)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-inverso) con tres variables, la media y la covarianza de los 60 trimestres y la recursión [(18.6)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-capital) como restricción (sin golpe a la mesa), resuelto numéricamente desde varios puntos.

| cadena | $d$ | PD | PIB | desempleo | tasa |
|---|---|---|---|---|---|
| LGD y APR sensibles | 3,52 | 7,1 % | −3,7 | 12,4 | 5,0 |
| LGD y APR fijos | 4,13 | 8,6 % | −4,7 | 13,2 | 5,1 |

Ese escenario está fuera de lo visto: la PD más alta de la muestra es 5,75 %. Y la segunda fila muestra el valor de modelar la amplificación: quien la ignora cree que hace falta un escenario mucho más lejano. La distancia se mide contra la distribución de **un trimestre**; sostener ese nivel tres años es bastante menos probable, así que $d$ sirve para comparar escenarios, no como probabilidad.

### Combinar el estrés con probabilidades

El VaR ignora el escenario y el escenario ignora la probabilidad. Se pueden unir dando al escenario una probabilidad subjetiva $\pi$ y mezclando: con probabilidad $1-\pi$ rige el modelo, con distribución $F_0$, y con $\pi$ ocurre la pérdida $L_s$.

**Teorema 18.18** (VaR de la mezcla). Sea $F(x)=(1-\pi)F_0(x)+\pi\,\mathbf 1\{x\ge L_s\}$, con $F_0$ continua, estrictamente creciente y menor que 1, y $L_s\ge q_0(\alpha)$, donde $q_0=F_0^{-1}$. Entonces $\operatorname{VaR}_\alpha=L_s$ si $\pi\ge1-\alpha$, y $\operatorname{VaR}_\alpha=\min\{q_0\bigl(\alpha/(1-\pi)\bigr),L_s\}$ si $\pi<1-\alpha$.

**Demostración · [Teorema 18.18](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-mezcla-var).** $\operatorname{VaR}_\alpha$ es el menor $x$ con $F(x)\ge\alpha$. Para $x<L_s$, $F(x)\ge\alpha$ equivale a $F_0(x)\ge\alpha/(1-\pi)$. En $x=L_s$, como $F_0(L_s)\ge\alpha$, es $F(L_s)\ge(1-\pi)\alpha+\pi\ge\alpha$, así que el VaR no pasa de $L_s$. Si $\pi\ge1-\alpha$, $\alpha/(1-\pi)\ge1$ y ningún $x<L_s$ cumple. Si $\pi<1-\alpha$, el primer $x$ que cumple es $q_0(\alpha/(1-\pi))$ cuando es menor que $L_s$; si no, $L_s$. $\blacksquare$

∎

Con la mesa (normal de desviación 0,341 M) y el hipotético ($L_s=4{,}90$ M), el VaR al 99 % es 0,82 M con $\pi=0{,}2\,\%$, 0,88 con 0,5 %, 1,05 con 0,9 % y **4,90** con 1 % o más.

*Diagrama: **El salto.** El VaR casi no ve el escenario hasta que su probabilidad llega a $1-\alpha$; entonces lo ve entero. El **ES** (*expected shortfall*, pérdida media de la cola), que promedia más allá del VaR, lo nota desde antes.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-10))

El salto es un argumento para informar el escenario **junto** al VaR y no dentro de él: la cifra mezclada depende críticamente de un $\pi$ que nadie sabe estimar.

> **En la práctica.** **Dónde vive esto.** Los supervisores publican sus escenarios y corren pruebas sobre los bancos grandes: la [Reserva Federal](https://www.federalreserve.gov/supervisionreg/stress-tests-capital-planning.htm) de EE. UU. y la [Autoridad Bancaria Europea](https://www.eba.europa.eu/risk-and-data-analysis/risk-analysis/eu-wide-stress-testing) tienen sus ejercicios. El Comité de Basilea fija [principios](https://www.bis.org/bcbs/publ/d450.htm) sobre gobierno, datos y modelos. Por dentro, la cadena es un flujo automatizado: una base de escenarios versionada, satélites en Python o R, un motor que revalúa carteras (el libre [Open Source Risk Engine](https://opensourcerisk.org/) es un ejemplo; hay plataformas comerciales) y reportes que permiten rastrear cada cifra hasta su supuesto.

## Ejercicios

**Ejercicio 18.1** ★☆☆. Con las sensibilidades lineales, $\mathbf w$ de la tasa es 222,6 M por unidad. ¿Cuánto pierde la mesa si la tasa sube 50 pb? Compara con la revaluación completa, 1,097 M.

**Pista.** 50 pb es 0,005.

**Solución.** $222{,}6\cdot0{,}005=1{,}11$ M. La revaluación da un poco menos, 1,10 M, porque la convexidad del bono favorece a quien lo tiene.

**Ejercicio 18.2** ★☆☆. Calcula la PD del primer año de la trayectoria severa (PIB −2,5, desempleo 10, tasa 6,5).

**Pista.** Suma el índice y aplica $p=1/(1+e^{-\eta})$.

**Solución.** $\eta=-4{,}654+0{,}283+1{,}045+0{,}481=-2{,}844$ y $p=5{,}50\,\%$.

**Ejercicio 18.3** ★☆☆. ¿Qué tasa de pérdida y qué LGD da la función de Frye y Jacobs con $p=8\,\%$?

**Pista.** $\Phi^{-1}(0{,}08)=-1{,}405$ y $k=0{,}347$.

**Solución.** $\Phi(-1{,}752)=3{,}99\,\%$ de tasa de pérdida, y $\ell=3{,}99/8=49{,}9\,\%$.

**Ejercicio 18.4** ★★☆. ¿Cómo cambian $\mathbf x^*$, $d^*$ y la probabilidad de perder $\ell$ o más si se duplica $\ell$? Calcula para la mesa con 2 M.

**Pista.** Usa [(18.5)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-cerrada).

**Solución.** $\mathbf x^*$ y $d^*$ se duplican: (−8,05 %; −2,78 %) y $d^*=7{,}04$. La probabilidad no se duplica: pasa a $1-\Phi(7{,}04)\approx10^{-12}$, una cifra que la normal no puede sostener.

**Ejercicio 18.5** ★★☆. Demuestra que si $R$ es $3\times3$ con $\rho_{12}=a$, $\rho_{13}=b$ y $|a|,|b|<1$, los valores de $c=\rho_{23}$ que la hacen de correlación forman el intervalo $ab\pm\sqrt{(1-a^2)(1-b^2)}$.

**Pista.** Usa el complemento de Schur respecto de la primera variable.

**Solución.** $R$ es semidefinida positiva si y solo si lo es $S=\Sigma_{22}-\mathbf v\mathbf v^\top$, con $\mathbf v=(a,b)$: $S$ tiene diagonal $1-a^2,\,1-b^2>0$ y fuera $c-ab$. Es semidefinida positiva si y solo si su determinante no es negativo: $(c-ab)^2\le(1-a^2)(1-b^2)$.

**Ejercicio 18.6** ★★☆. Sea $L(x)=x^2$ con $X\sim N(0,1)$. Resuelve el estrés inverso para $\ell=9$ y explica qué le pasaría a un optimizador con un solo punto de partida.

**Pista.** Hay dos soluciones.

**Solución.** $x^*=\pm3$, ambas con $d=3$. Un arranque positivo llega a $+3$ y no informa que $-3$ es igual de plausible. Además $E[X\mid L=9]=0$, que ni siquiera pierde: el teorema de la media condicional es solo lineal.

**Ejercicio 18.7** ★★★. Demuestra que si $L$ no depende de los factores nuevos, añadirlos al problema de estrés inverso lineal y gaussiano no cambia $d^*$, y da sus valores en el óptimo. ¿Qué pasa si $L$ sí depende de ellos?

**Pista.** Para la primera parte usa [Teorema 18.11](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-completar); para la segunda, mira $\mathbf w^\top\Sigma\mathbf w$.

**Solución.** Si $L$ depende solo de $\mathbf x_1$, para cada $\mathbf x_1$ la menor distancia se obtiene con $\mathbf x_2=\Sigma_{21}\Sigma_{11}^{-1}\mathbf x_1$ y vale la de $\mathbf x_1$ con $\Sigma_{11}$: el problema es el mismo y los factores nuevos toman su media condicional. Si $L$ depende de ellos, $d^*$ puede bajar o subir. Con $\mathbf w=(1,0)$ al principio y $(1,-1)$ después, varianzas 1 y correlación $\rho$, $\mathbf w^\top\Sigma\mathbf w$ pasa de 1 a $2-2\rho$: si $\rho>0{,}5$ el factor nuevo cubre la posición y $d^*$ sube.

**Ejercicio 18.8** ★★★. Con $\alpha=0{,}99$, ¿desde qué $\pi$ supera el VaR de la mezcla a $1{,}5\,q_0(0{,}99)$ para $L_0$ normal centrada, si $L_s$ es muy grande?

**Pista.** Despeja $\pi$ de $\Phi^{-1}\bigl(0{,}99/(1-\pi)\bigr)=1{,}5\cdot2{,}326$.

**Solución.** $1{,}5\cdot2{,}326=3{,}490$ y $\Phi(3{,}490)=0{,}999758$. Entonces $1-\pi=0{,}99/0{,}999758$ y $\pi=0{,}976\,\%$: casi $1-\alpha$. Antes de ese punto el VaR apenas se mueve.

## Con la IA

### Prompt para la IA: Critica mi escenario de estrés

```
Te doy un escenario macro a tres años y la cartera. Actúa como revisor independiente: señala incoherencias entre variables (por ejemplo, producto que cae sin que suba el desempleo), qué canales de pérdida no estoy mirando y qué historia económica lo haría creíble. Haz las preguntas de una en una y no inventes cifras.
```

### Prompt para la IA: Revisa mi estrés inverso

```
Tengo la covarianza de mis factores, la función de pérdida y la solución numérica. Ayúdame a comprobar la condición x = κΣ∇L en la solución, a proponer otros puntos de partida y a encontrar si hay varios mínimos locales.
```

## La idea clave

La sensibilidad dice de qué depende la cartera; el escenario histórico, qué habría pasado; el hipotético, qué pasaría si. El satélite traduce la macro a PD y LGD, y el capital sale de una cadena en la que cada eslabón puede amplificar. La distancia de Mahalanobis mide cuán raro es un escenario, y con ella se le da la vuelta a la pregunta: en el caso lineal y gaussiano la respuesta es $\mathbf x^*=\ell\,\Sigma\mathbf w/\mathbf w^\top\Sigma\mathbf w$.

*El estrés inverso no pregunta cuánto se pierde en un escenario, sino cuál es el escenario más plausible que causa una pérdida dada.*

## Pruébate

### Pruébate

- **¿Qué distingue una sensibilidad de un escenario?**
  Respuesta: La sensibilidad mueve un solo factor; el escenario, un conjunto coherente.
- **¿Qué es un modelo satélite?**
  Respuesta: Una regresión que traduce variables macro a parámetros de riesgo como la PD.
- **¿Por qué mezclar dos matrices de correlación es seguro?**
  Respuesta: La mezcla conserva la semidefinida positiva y la diagonal de unos.
- **¿Qué ley sigue $d^2$ si los factores son normales?**
  Respuesta: Una ji cuadrada con tantos grados de libertad como factores.
- **¿En qué dirección está el escenario de estrés inverso lineal?**
  Respuesta: En la de $\Sigma\mathbf w$.
- **¿Cuándo el VaR de la mezcla salta al escenario?**
  Respuesta: Cuando su probabilidad llega a $1-\alpha$.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el colchón anticíclico de capital y cuándo se activa?
   Pista: busca «countercyclical capital buffer».
2. ¿Cómo entran varios escenarios ponderados en la provisión por pérdida esperada de la norma **NIIF** 9 (*IFRS*, *International Financial Reporting Standards*, Normas Internacionales de Información Financiera)?
   Pista: busca «IFRS 9 multiple economic scenarios».
3. ¿Qué es una regresión espuria entre series macro y cómo se detecta?
   Pista: busca «cointegración».
4. ¿Cómo se construye una red bayesiana de eventos para asignar probabilidades a escenarios?
   Pista: busca «Bayesian network stress testing».
5. ¿Qué es un efecto de segunda ronda en una prueba de estrés del sistema financiero?
   Pista: busca «second round effects fire sales».

## Para saber más

### Para saber más

- [Comité de Basilea: Stress testing principles (2018)](https://www.bis.org/bcbs/publ/d450.htm) · los principios vigentes para bancos y supervisores
- [Breuer y otros: How to Find Plausible, Severe, and Useful Stress Scenarios](https://www.ijcb.org/journal/ijcb09q3a7.htm) · plausibilidad, escenarios parciales y búsqueda del peor caso
- [Frye y Jacobs: Credit Loss and Systematic LGD](https://www.chicagofed.org/-/media/others/people/research-resources/frye-jon/credit-loss-and-systematic-lgd-frye-jacobs-100611-pdf.pdf) · la función de LGD del capítulo
- [Distancia de Mahalanobis (Wikipedia)](https://en.wikipedia.org/wiki/Mahalanobis_distance) · definición y propiedades, en inglés
- [Higham, «Computing the nearest correlation matrix»](https://eprints.maths.manchester.ac.uk/232/) · la reparación exacta
- [scipy.optimize.minimize](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize.html) · el optimizador de la práctica
