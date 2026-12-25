---
titulo: "PD, LGD, EAD, pérdida esperada y matrices de migración"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 09 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# PD, LGD, EAD, pérdida esperada y matrices de migración

*Banco Ejemplo presta 500 millones a cien empresas. Antes de preguntar cuánto capital hace falta hay que saber cuánto se espera perder, y para eso se multiplican tres cosas: la probabilidad de que no paguen, la fracción que no se recupera y lo que se deberá en ese momento. El capítulo dice cuándo ese producto es correcto y cuándo se queda corto, y convierte las calificaciones internas en una cadena de Markov que da la probabilidad de incumplimiento a varios años.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores midieron cuánto puede perder la **mesa de tesorería** en un día. Un crédito es otra cosa: casi siempre no pasa nada, y de vez en cuando se pierde una parte grande de lo prestado. La medida de riesgo empieza por describir ese suceso raro y el tamaño del agujero que deja.

**Observación 9.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio, con 2 000 millones de dólares de activos. Su director de riesgos, **Fausto Arismendi**, hace las preguntas. Su cartera de este capítulo son 100 créditos a empresas por 500 millones (M), cada uno con un **grado interno** de 1 (el mejor) a 5 (el peor). Todo es simulado. Montos en M de dólares; horizonte de un año si no se dice otro.

> **Imagínalo así.** Un seguro de incendio para una fila de casas. El riesgo de cada casa se compone de tres preguntas distintas: ¿habrá incendio?, ¿qué parte se quema? y ¿cuánto vale lo que había dentro ese día? Nadie contesta las tres con un solo número, y si los incendios grandes ocurren en los veranos secos, las tres respuestas van juntas.

## La pérdida de un crédito, L = D · LGD · EAD, y la pérdida esperada EL = PD · E[LGD] · EAD bajo independencia

**Definición 9.2** (pérdida de un crédito). La pérdida en el horizonte es

$$
L = D\cdot \mathrm{LGD}\cdot \mathrm{EAD},\tag{9.1}
$$

con tres variables aleatorias: el **indicador de incumplimiento** $D\in\{0,1\}$, con $P(D=1)=\mathrm{PD}$, la **probabilidad de incumplimiento** (*probability of default*); la **pérdida dado el incumplimiento**, $\mathrm{LGD}$ (*loss given default*), la fracción de la exposición que no se recupera, entre 0 y 1; y la **exposición al incumplimiento**, $\mathrm{EAD}$ (*exposure at default*), lo que el deudor debe cuando incumple.

**Incumplimiento** no es una palabra vaga: el marco de Basilea lo define como un deudor que es improbable que pague, o que lleva más de 90 días de atraso en una obligación importante. **PD**, **LGD** y **EAD** son los tres parámetros que ese marco pide a los bancos que estiman sus propios modelos.

*Diagrama: **Del crédito a la pérdida.** La primera bifurcación decide si hay pérdida; la segunda pregunta, cuánta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-1))

**Teorema 9.3** (pérdida esperada bajo independencia). La **pérdida esperada**, $\mathrm{EL}$ (*expected loss*), es la esperanza de $L$. Si $\mathrm{EAD}$ es una constante y $D$ es independiente de $\mathrm{LGD}$, entonces

$$
\mathrm{EL}=E[L]=\mathrm{PD}\cdot E[\mathrm{LGD}]\cdot \mathrm{EAD}.\tag{9.2}
$$

**Demostración · [Teorema 9.3](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-el).** Como $\mathrm{EAD}$ es constante, $E[L]=\mathrm{EAD}\cdot E[D\cdot\mathrm{LGD}]$. Por la independencia, la esperanza del producto es el producto de las esperanzas: $E[D\cdot\mathrm{LGD}]=E[D]\,E[\mathrm{LGD}]$. Como $D$ es un indicador, $E[D]=P(D=1)=\mathrm{PD}$. $\blacksquare$

∎

> **Laboratorio interactivo: Pérdida esperada de la cartera del banco: mueve PD, LGD y EAD de diez créditos y mira la pérdida esperada y la varianza de la pérdida**
>
> Arrancas con los diez primeros créditos de la cartera (48,5 M). **Apuesta antes**: si todas las PD se duplican, ¿la desviación de la pérdida total también se duplica? Luego elige un crédito y cambia sus tres parámetros: fíjate en quién pesa en la varianza.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-lab-1

Con los diez créditos, $\mathrm{EL}=0{,}366$ M. Se suman los diez productos, porque la esperanza es lineal y **no importa** si los incumplimientos están relacionados. Lo que sí depende de la relación es la dispersión.

**Proposición 9.4** (varianza de la pérdida). Con $\mathrm{EAD}$ constante y $D$ independiente de $\mathrm{LGD}$, con $p=\mathrm{PD}$,

$$
\operatorname{Var}(L)=\mathrm{EAD}^2\Bigl(p\,\operatorname{Var}(\mathrm{LGD})+p(1-p)\,E[\mathrm{LGD}]^2\Bigr).\tag{9.3}
$$

Si además los créditos son independientes entre sí, la varianza de la cartera es la suma de las varianzas.

**Demostración · [Proposición 9.4](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-varianza).** $D^2=D$, así que $E[D^2\mathrm{LGD}^2]=p\,E[\mathrm{LGD}^2]=p\bigl(\operatorname{Var}(\mathrm{LGD})+E[\mathrm{LGD}]^2\bigr)$. Se resta $\bigl(p\,E[\mathrm{LGD}]\bigr)^2$ y se multiplica por $\mathrm{EAD}^2$. Para la cartera, las covarianzas entre créditos independientes son cero. $\blacksquare$

∎

Con LGD fija (la varianza de $\mathrm{LGD}$ vale cero), la desviación de los diez créditos es $1{,}048$ M, casi tres veces la pérdida esperada: la distribución es muy asimétrica. Al duplicar las PD, la EL pasa a $0{,}733$ M, justo el doble, y la desviación a $1{,}458$ M, $1{,}39$ veces, porque $p(1-p)$ crece casi como $p$ y la desviación como su raíz. Un solo crédito, el noveno (grado 4, 9,4 M), aporta el 63 % de la varianza. En los cien créditos: $\mathrm{EL}=3{,}354$ M y desviación $3{,}263$ M, con el supuesto, falso en la práctica, de que los incumplimientos son independientes. La dependencia es el tema de los capítulos [12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html) y [13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html).

## La LGD como variable aleatoria: la distribución beta, la LGD en recesión y su correlación con la PD

El banco usa $45\,\%$ de LGD para todos los créditos. Ese número es una media: dos créditos que incumplen rara vez devuelven lo mismo. Se suele modelar con una **beta** (*beta distribution*), que vive en $[0,1]$.

**Definición 9.5** (LGD beta). $\mathrm{LGD}\sim\mathrm{Beta}(a,b)$ tiene densidad proporcional a $x^{a-1}(1-x)^{b-1}$ en $(0,1)$, con media $a/(a+b)$ y varianza $\dfrac{ab}{(a+b)^2(a+b+1)}$.

**Lema 9.6** (parámetros por momentos). Con media $\mu\in(0,1)$ y desviación $s$ tales que $s^2<\mu(1-\mu)$, sea $\nu=\mu(1-\mu)/s^2-1$. La beta con $a=\mu\nu$ y $b=(1-\mu)\nu$ tiene esa media y esa desviación.

**Demostración · [Lema 9.6](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-momentos).** $a+b=\nu$, así que la media es $\mu\nu/\nu=\mu$. La varianza es $\dfrac{\mu(1-\mu)\,\nu^2}{\nu^2(\nu+1)}=\dfrac{\mu(1-\mu)}{\nu+1}=s^2$. $\blacksquare$

∎

**Ejemplo 9.7** (una beta para la cartera). Supongamos (es un supuesto del capítulo) una desviación de la LGD de 25 puntos. Con $\mu=0{,}45$ y $s=0{,}25$: $\nu=2{,}96$, $a=1{,}332$ y $b=1{,}628$. La probabilidad de recuperar menos del 20 % (LGD mayor que 80 %) es $10{,}3\,\%$, y la de recuperar más del 90 %, $8{,}1\,\%$. En los cien créditos, con esta dispersión la desviación de la pérdida sube de $3{,}263$ a $3{,}754$ M; la EL no cambia.

*Diagrama: **La misma media, tres formas.** Con poca dispersión, la LGD se agrupa en el 45 %; con mucha, tiene forma de U y casi todo sale o muy bien o muy mal.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-2))

La dispersión de la LGD no mueve la EL. Lo que sí la mueve es que la LGD **se mueva junto con el incumplimiento**.

> **Laboratorio interactivo: PD y LGD juntas: correlaciona la PD con la LGD en un escenario de recesión y mira cuánto sube la pérdida esperada frente al supuesto de independencia**
>
> Dos estados de la economía: expansión y recesión (probabilidad $q=20\,\%$, supuesto). La PD media y la LGD media **no cambian**. **Apuesta antes** cuánto cambia la EL al subir la PD y la LGD en recesión. Después mueve $q$, la PD de recesión y el salto de la LGD.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-lab-2

**Teorema 9.8** (pérdida esperada con covarianza). Con $\mathrm{EAD}$ constante,

$$
\mathrm{EL}=\mathrm{EAD}\bigl(\mathrm{PD}\,E[\mathrm{LGD}]+\operatorname{Cov}(D,\mathrm{LGD})\bigr)=\mathrm{PD}\cdot E[\mathrm{LGD}\mid D=1]\cdot\mathrm{EAD}.\tag{9.4}
$$

**Demostración · [Teorema 9.8](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-cov).** Por definición, $\operatorname{Cov}(D,\mathrm{LGD})=E[D\cdot\mathrm{LGD}]-E[D]\,E[\mathrm{LGD}]$, y despejando $E[D\cdot\mathrm{LGD}]$ sale la primera igualdad. Para la segunda, $D\cdot\mathrm{LGD}$ vale $\mathrm{LGD}$ si $D=1$ y cero si no: $E[D\cdot\mathrm{LGD}]=P(D=1)\,E[\mathrm{LGD}\mid D=1]$. $\blacksquare$

∎

La segunda forma dice qué LGD hay que estimar: **la de los que incumplen**. La media sobre todos los escenarios no sirve si la LGD es peor cuando hay muchos incumplimientos.

**Corolario 9.9** (dos estados). Si la economía está en recesión con probabilidad $q$ y, dentro de cada estado, $D$ y $\mathrm{LGD}$ son independientes, con PD $p_r,p_e$ y LGD media $l_r,l_e$, entonces

$$
\mathrm{EL}/\mathrm{EAD}=\mathrm{PD}\,\overline{\mathrm{LGD}}+q(1-q)\,(p_r-p_e)(l_r-l_e),\tag{9.5}
$$

con $\mathrm{PD}=qp_r+(1-q)p_e$ y $\overline{\mathrm{LGD}}=ql_r+(1-q)l_e$.

**Demostración · [Corolario 9.9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-estados).** $E[D\cdot\mathrm{LGD}]=qp_rl_r+(1-q)p_el_e$. Al restar $(qp_r+(1-q)p_e)(ql_r+(1-q)l_e)$ y reagrupar, los términos con $p_rl_r$ quedan con $q-q^2=q(1-q)$, los de $p_el_e$ con $(1-q)q$ y los cruzados con $-q(1-q)$. $\blacksquare$

∎

**Ejemplo 9.10** (un crédito de grado 3). PD media 1 %, $q=0{,}2$, PD en recesión $2{,}5$ veces la media y LGD 20 puntos más alta en recesión. Entonces $p_r=2{,}5\,\%$, $p_e=0{,}625\,\%$, $l_r=61\,\%$ y $l_e=41\,\%$. El producto de las medias es $0{,}450\,\%$; la EL verdadera es $0{,}510\,\%$, un $13{,}3\,\%$ más. La LGD media entre quienes incumplen es $51\,\%$, no $45\,\%$. En los cien créditos, la EL pasa de $3{,}354$ a $3{,}801$ M.

*Diagrama: **Recesión y expansión.** El incumplimiento y la pérdida suben juntos, y por eso el producto de los promedios se queda corto.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-3))

Basilea recoge la idea y pide que la estimación propia de LGD refleje condiciones de **recesión económica** (*downturn LGD*) cuando sea necesario para captar el riesgo, y que nunca quede por debajo de la media de largo plazo ponderada por incumplimientos.

## La EAD de las líneas no utilizadas: el factor de conversión de crédito

En un préstamo con cuotas, la deuda al incumplir es conocida. En una **línea de crédito** (*revolving facility*) no: la empresa suele seguir disponiendo cuando las cosas van mal.

**Definición 9.11** (factor de conversión de crédito). Con límite $M$ y saldo dispuesto $B$, el **factor de conversión** $c$, o **CCF** (*credit conversion factor*), es la fracción de lo no dispuesto que habrá salido al incumplir:

$$
\mathrm{EAD}=B+c\,(M-B).\tag{9.6}
$$

*Diagrama: **Lo dispuesto y lo que falta.** El factor de conversión se aplica solo sobre el tramo no usado.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-4))

Con una línea de 2 M, 0,8 M dispuestos y $c=0{,}75$, la EAD es $1{,}7$ M, más del doble del saldo de hoy.

Estimar $c$ es delicado. Se toman líneas que incumplieron y se compara el saldo un año antes con el saldo al incumplir. La tabla usa cinco líneas ficticias, en M:

| Límite | Saldo un año antes | Saldo al incumplir | $c$ de la línea |
|---|---|---|---|
| 1,0 | 0,40 | 0,85 | 0,750 |
| 2,0 | 1,80 | 1,95 | 0,750 |
| 0,5 | 0,10 | 0,35 | 0,625 |
| 3,0 | 1,00 | 2,20 | 0,600 |
| 1,5 | 1,45 | 1,52 | 1,400 |

Hay tres maneras de resumirlas y no coinciden: el promedio de los cinco cocientes, $0{,}825$; la razón entre las sumas $\sum(\mathrm{EAD}-B)/\sum(M-B)$, $0{,}652$; y el ajuste por mínimos cuadrados, $0{,}614$. La última línea tiene apenas 0,05 M sin usar, y su cociente es enorme porque el denominador es casi cero.

**Proposición 9.12** (el CCF de mínimos cuadrados). Con $u_i=M_i-B_i$ y $y_i=\mathrm{EAD}_i-B_i$, el número que minimiza $\sum(y_i-c\,u_i)^2$ es $c^*=\sum u_iy_i/\sum u_i^2$, un promedio de los cocientes $y_i/u_i$ con pesos $u_i^2$.

**Demostración · [Proposición 9.12](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-mc).** La derivada es $-2\sum u_i(y_i-cu_i)$, nula en $c^*$, y la segunda derivada $2\sum u_i^2>0$. Además $c^*=\sum u_i^2\,(y_i/u_i)/\sum u_i^2$. $\blacksquare$

∎

Los pesos $u_i^2$ dan casi todo el voto a las líneas grandes sin usar; el promedio simple se lo da a las casi agotadas. Ninguno es «el» CCF: se elige y se documenta. En el enfoque estándar de Basilea los factores son fijos: **40 %** para los compromisos en general y **10 %** para los que el banco puede cancelar en cualquier momento sin aviso.

## Estructura temporal de la PD: tasas marginales, condicionales y acumuladas, y la pérdida esperada de toda la vida descontada

Un crédito a cinco años puede incumplir en cualquiera de ellos. Sea $\tau$ el año del incumplimiento.

**Definición 9.13** (las tres PD). La **PD acumulada** (*cumulative*) es $F_t=P(\tau\le t)$; la **marginal** (*marginal*) es $m_t=P(\tau=t)$, incumplir justo en el año $t$; la **condicional** (*conditional*) es $h_t=P(\tau=t\mid\tau>t-1)$, la probabilidad de incumplir en el año $t$ **si se llegó vivo** a su comienzo.

> **Laboratorio interactivo: Curva de PD: mueve la PD anual y mira las PD marginales, condicionales y acumuladas a diez años y la pérdida esperada de toda la vida**
>
> La condicional del año 1 es la PD anual, y $g$ la hace crecer ($g>1$) o caer cada año. **Apuesta antes** qué hace la marginal cuando $g=1$. El préstamo es de 10 M, con LGD 45 %, y la EAD no cambia con el tiempo.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-lab-3

**Teorema 9.14** (relaciones entre las PD). Con $S_t=1-F_t$ la probabilidad de supervivencia y $S_0=1$, para $t\ge1$ con $S_{t-1}>0$:

$$
S_t=\prod_{k=1}^{t}(1-h_k),\qquad m_t=S_{t-1}\,h_t=F_t-F_{t-1}.\tag{9.7}
$$

**Demostración · [Teorema 9.14](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-relaciones).** El suceso $\{\tau=t\}$ es la diferencia $\{\tau\le t\}\setminus\{\tau\le t-1\}$, así que $m_t=F_t-F_{t-1}$. Como $\{\tau=t\}\subset\{\tau>t-1\}$, $m_t=P(\tau>t-1)\,P(\tau=t\mid\tau>t-1)=S_{t-1}h_t$. Entonces $S_t=S_{t-1}-m_t=S_{t-1}(1-h_t)$, y aplicando la igualdad desde $S_0=1$ queda el producto. $\blacksquare$

∎

*Diagrama: **Sobrevivir para incumplir.** Cada año la condicional se aplica solo a los que siguen en pie.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-5))

**Corolario 9.15** (PD condicional constante). Si $h_t=p$ para todo $t$, entonces $F_t=1-(1-p)^t$ y $m_t=p(1-p)^{t-1}$, que decrece.

Con $p=1\,\%$: $F_5=4{,}90\,\%$ (no $5\,\%$), $F_{10}=9{,}56\,\%$ y $m_{10}=0{,}914\,\%$.

La **pérdida esperada de toda la vida** (*lifetime expected loss*) suma los años y descuenta cada uno al presente, con tasa $r$:

$$
\mathrm{EL}_{\text{vida}}=\sum_{t=1}^{T}\frac{m_t\cdot \mathrm{LGD}_t\cdot \mathrm{EAD}_t}{(1+r)^t}.\tag{9.8}
$$

**Ejemplo 9.16** (cinco años del préstamo de grado 3). Con 10 M, LGD 45 %, $r=4\,\%$ y PD condicional constante de 1 %: a 12 meses, $0{,}043$ M; a 5 años, $0{,}197$ M; a 10 años, $0{,}350$ M. La norma contable internacional **NIIF 9** (Norma Internacional de Información Financiera; *IFRS 9* en inglés) usa justo estas dos versiones: la pérdida esperada a 12 meses mientras el riesgo no haya subido de forma significativa, y la de toda la vida cuando sí.

## Matrices de migración como cadenas de Markov: la matriz a n años como potencia de la anual (las cadenas están en Procesos estocásticos)

La PD condicional constante es una simplificación gruesa. Un deudor bueno puede bajar de grado, y desde abajo incumplir más fácil. La **matriz de migración** (*migration matrix*) del banco lo recoge: $P_{ij}$ es la probabilidad de pasar en un año del grado $i$ al $j$, y la última columna es el impago.

| De / a | 1 | 2 | 3 | 4 | 5 | impago |
|---|---|---|---|---|---|---|
| **1** | 90,00 | 8,50 | 1,20 | 0,20 | 0,05 | 0,05 |
| **2** | 2,00 | 90,00 | 6,50 | 1,10 | 0,10 | 0,30 |
| **3** | 0,20 | 4,00 | 88,00 | 6,00 | 0,80 | 1,00 |
| **4** | 0,00 | 0,40 | 6,00 | 82,00 | 7,60 | 4,00 |
| **5** | 0,00 | 0,10 | 0,60 | 8,00 | 76,30 | 15,00 |

Los valores son porcentajes; el estado de impago es **absorbente** (*absorbing*): quien cae no sale.

*Diagrama: **La cadena de las calificaciones.** La mayoría se queda donde está; las bajadas encadenadas llevan al impago.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-6))

**Definición 9.17** (cadena de calificación). El grado de una empresa es una **cadena de Markov** (*Markov chain*) homogénea si la distribución del grado del año próximo depende solo del grado actual, y es la misma cada año (ver [cadenas de Markov](https://aaramirez.github.io/mate-procesos-estocasticos/06-cadenas-de-markov.html)).

Por las ecuaciones de Chapman-Kolmogorov, la matriz a $n$ años es la potencia $P^n$, y la PD acumulada del grado $i$ es $F_n(i)=(P^n)_{iI}$, la columna de impago $I$.

> **Laboratorio interactivo: Potencias de la matriz: eleva la matriz de migración anual a n años y mira cómo se llena la columna de incumplimiento y el resto converge**
>
> Con $n=1$ ves la matriz del banco. **Apuesta antes**: con los años, ¿qué hace la PD condicional del grado 1 y la del grado 5? Luego avanza hasta 200 años y mira a dónde va todo.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-lab-4

**Teorema 9.18** (la acumulada crece y todo acaba en impago). Para una matriz anual con impago absorbente: (a) $F_n(i)$ no decrece en $n$; (b) si desde cada grado hay probabilidad positiva de llegar a impago en algún número de pasos, entonces $F_n(i)\to1$.

**Demostración · [Teorema 9.18](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-absorbe).** (a) Como el impago es absorbente, $\{X_n=I\}\subset\{X_{n+1}=I\}$, así que $F_n\le F_{n+1}$. (b) Para cada grado $i$ hay un $k_i$ con $F_{k_i}(i)>0$; con $k=\max k_i$ y $\varepsilon=\min_iF_k(i)$, la parte (a) da $\varepsilon>0$. Por la propiedad de Markov, quien no ha incumplido tras $mk$ años tiene probabilidad de al menos $\varepsilon$ de incumplir en los $k$ siguientes, de modo que $1-F_{mk}(i)\le(1-\varepsilon)^m\to0$. Entre dos múltiplos de $k$, la monotonía cierra el hueco. $\blacksquare$

∎

Las acumuladas del banco, en porcentaje:

| Grado | 1 año | 2 años | 3 años | 5 años | 10 años |
|---|---|---|---|---|---|
| 1 | 0,05 | 0,15 | 0,30 | 0,78 | 3,22 |
| 2 | 0,30 | 0,70 | 1,20 | 2,52 | 7,63 |
| 3 | 1,00 | 2,25 | 3,73 | 7,25 | 17,71 |
| 4 | 4,00 | 8,48 | 13,13 | 22,19 | 40,72 |
| 5 | 15,00 | 26,77 | 36,12 | 49,75 | 68,08 |

La condicional del grado 1 **sube** (0,05 % el primer año, 0,28 % el quinto, 0,65 % el décimo) y la del grado 5 **baja** (15 %, 10,84 %, 7,48 %). Las buenas solo pueden empeorar; las malas que sobreviven suelen haber mejorado. El primer año en que más de la mitad ha incumplido es el 48 para el grado 1 y el 6 para el grado 5.

*Diagrama: **Las curvas de PD acumulada.** La del mejor grado empieza plana y se empina; la del peor, al revés.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-7))

*Diagrama: **De la matriz a la PD de toda la vida.** La potencia da la acumulada; la diferencia, la marginal; el descuento, la pérdida.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-8))

**Ejemplo 9.19** (el préstamo, ahora con migración). Para el mismo préstamo de 5 años y grado 3, las marginales que salen de $P^n$ son $1{,}00$; $1{,}25$; $1{,}48$; $1{,}68$ y $1{,}84\,\%$. La pérdida esperada descontada es $0{,}287$ M, un $46\,\%$ más que los $0{,}197$ M de la PD constante. La cifra de la PD constante no sirve para toda la vida.

### Práctica (en la terminal): Calcula con `numpy.linalg.matrix_power` la PD acumulada a 1, 5 y 10 años de las calificaciones de un estudio público de incumplimientos

La matriz es la tabla 21 del [estudio anual 2019 de S&P Global Ratings](https://www.maalot.co.il/Publications/TS20200504110435.pdf) (emisores corporativos, 1981-2019). La columna **NR** (*not rated*, sin calificación) recoge a quienes dejaron de tenerla. Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
```

1. Guarda este programa como `migracion_sp.py`.

```
"""Cap. 9: PD acumulada a 1, 5 y 10 años con la matriz media de S&P (1981-2019). Uso: python migracion_sp.py"""
import matplotlib.pyplot as plt
import numpy as np

grados = ["AAA", "AA", "A", "BBB", "BB", "B", "CCC/C"]
# filas: grado al empezar el año; columnas: los siete grados, D (impago) y NR (sin calificación al final)
tabla = np.array([
    [87.03, 9.08, .53, .05, .11, .03, .05, 0.00, 3.12],
    [.49, 87.21, 7.74, .48, .05, .06, .02, .02, 3.92],
    [.03, 1.66, 88.42, 5.04, .27, .11, .02, .05, 4.40],
    [.01, .09, 3.37, 86.32, 3.51, .44, .10, .16, 6.00],
    [.01, .03, .11, 4.73, 77.80, 6.57, .54, .61, 9.60],
    [0.00, .02, .07, .16, 4.76, 74.78, 4.47, 3.33, 12.41],
    [0.00, 0.00, .11, .19, .58, 12.96, 43.64, 27.08, 15.45]])

# Quitar NR: repartir su peso en proporción entre las demás y añadir la fila de impago (absorbente)
P = tabla[:, :8] / tabla[:, :8].sum(axis=1, keepdims=True)
P = np.vstack([P, np.eye(8)[7]])

pd_acum = {n: np.linalg.matrix_power(P, n)[:7, 7] for n in range(0, 11)}
print("grado    1 año   5 años  10 años   condicional año 1 y año 10  (todo en %)")
for i, g in enumerate(grados):
    c10 = (pd_acum[10][i] - pd_acum[9][i]) / (1 - pd_acum[9][i])
    print(f"{g:6} {100*pd_acum[1][i]:7.2f} {100*pd_acum[5][i]:7.2f} {100*pd_acum[10][i]:8.2f}"
          f"   {100*pd_acum[1][i]:9.2f} {100*c10:8.2f}")

for i, g in enumerate(grados):
    plt.plot(range(11), [100 * pd_acum[n][i] for n in range(11)], label=g)
plt.xlabel("años")
plt.ylabel("PD acumulada (%)")
plt.legend()
plt.savefig("migracion_sp.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python migracion_sp.py

# macOS y Linux
python3 migracion_sp.py
```

**Qué observar:** AAA pasa de 0,00 % a un año a 0,15 % a cinco y 0,52 % a diez; CCC/C, de 32,02 % a 68,22 % y 77,18 %. La condicional de AAA crece (de 0,00 a 0,09 %) y la de CCC/C se desploma (de 32,02 a 5,11 %): las malas se aplanan. Las cifras de la cadena no son las que el estudio observó a largo plazo: su tabla de incumplimiento acumulado da a diez años 0,70 % para AAA y 50,38 % para CCC/C. Parte de la diferencia viene de cómo se reparte el NR y parte, de que las calificaciones no son una cadena de Markov exacta.

## Estimación por cohortes y por duraciones, y la matriz generadora en tiempo continuo

¿De dónde sale una matriz como la del banco? De historias: qué grado tuvo cada empresa y cuándo cambió. Aquí hay **historias simuladas** de 1 500 empresas durante 10 años.

**Definición 9.20** (cohortes). El método de **cohortes** (*cohort method*) mira el grado al empezar y al terminar cada año y estima $\hat p_{ij}=N_{ij}/N_i$: de los $N_i$ pares empresa-año que empezaron en $i$, cuántos terminaron en $j$.

**Definición 9.21** (duraciones). El método de **duraciones** (*duration method*) mira cada transición con su fecha y el tiempo pasado en cada grado. Supone una cadena en **tiempo continuo** con **matriz generadora** (*generator*) $Q$: $q_{ij}\ge0$ es la intensidad de pasar de $i$ a $j\ne i$, y $q_{ii}=-\sum_{j\ne i}q_{ij}$. La matriz a plazo $t$ es $P(t)=e^{tQ}$ (ver [Markov en tiempo continuo](https://aaramirez.github.io/mate-procesos-estocasticos/09-markov-en-tiempo-continuo.html)).

*Diagrama: **Lo que ve cada método.** Las cohortes pierden lo que pasó entre dos fotos anuales.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-9))

> **Laboratorio interactivo: Cohortes frente a duraciones: estima la matriz con las mismas historias de calificación por los dos métodos y mira la PD de las mejores calificaciones**
>
> Las 1 500 historias son las mismas para los dos métodos. **Apuesta antes** la PD a un año del grado 1 que dan las cohortes. Después reduce la muestra y cambia de semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-lab-5

**Teorema 9.22** (máxima verosimilitud del generador). Con historias completas de una cadena en tiempo continuo, la máxima verosimilitud es

$$
\hat q_{ij}=\frac{N_{ij}(T)}{R_i(T)},\qquad i\ne j,\tag{9.9}
$$

con $N_{ij}(T)$ el número de saltos de $i$ a $j$ y $R_i(T)$ el tiempo total que las empresas pasaron en $i$.

**Demostración · [Teorema 9.22](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-mle).** Un tramo en el grado $i$ de duración $s$ que termina en salto a $j$ tiene densidad $e^{-q_is}\,q_{ij}$, con $q_i=\sum_{j\ne i}q_{ij}$; un tramo censurado al final de la observación aporta $e^{-q_is}$. Multiplicando todos,

$$
\ell(Q)=\sum_{i}\sum_{j\ne i}\bigl(N_{ij}\ln q_{ij}-q_{ij}R_i\bigr).
$$

Cada $q_{ij}$ aparece en un solo término, con derivada $N_{ij}/q_{ij}-R_i$, nula en $N_{ij}/R_i$, y el término es cóncavo. Si $N_{ij}=0$ el máximo está en $q_{ij}=0$. $\blacksquare$

∎

Las cohortes dan PD a un año de $0{,}000$; $0{,}287$; $1{,}047$; $3{,}976$ y $15{,}648\,\%$; las duraciones, $0{,}033$; $0{,}306$; $1{,}125$; $3{,}961$ y $15{,}148\,\%$. El modelo que generó las historias (el logaritmo de la matriz del banco, con los elementos negativos puestos en cero, sin salto directo del grado 1 a impago y con la diagonal recalculada) tiene $0{,}024$; $0{,}299$; $1{,}000$; $3{,}999$ y $15{,}000\,\%$.

El grado 1 salió con **cero** en cohortes: ninguno de sus 1 776 pares empresa-año terminó en impago, lo que se esperaba (con la PD verdadera se esperan $0{,}42$ casos, y la probabilidad de no ver ninguno es del $66\,\%$). Un cero no es una PD de cero.

**Proposición 9.23** (la regla del tres). Si en $n$ ensayos independientes no ocurre ningún impago, la cota superior de confianza del 95 % para la probabilidad $p$ es $1-0{,}05^{1/n}\approx 3/n$.

**Demostración · [Proposición 9.23](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-tres).** La cota es el mayor $p$ compatible con ver cero casos al 5 %: $(1-p)^n=0{,}05$. Luego $p=1-e^{\ln0{,}05/n}$, y como $\ln 0{,}05=-3{,}00$ y $1-e^{-x}\approx x$ para $x$ pequeño, $p\approx3/n$. $\blacksquare$

∎

Para el grado 1 la cota es $0{,}17\,\%$, más de tres veces la PD de la matriz del banco. Las duraciones usan más información: en el grado 1 no hubo ningún salto directo a impago, pero sí saltos a grados intermedios desde los que otros incumplen.

**Teorema 9.24** (si hay un camino, la probabilidad es positiva). Sea $Q$ un generador y $i\ne j$. Si hay un camino $i=k_0,k_1,\dots,k_r=j$ con $q_{k_{s-1}k_s}>0$ en cada paso, entonces $\bigl(e^{tQ}\bigr)_{ij}>0$ para todo $t>0$.

**Demostración · [Teorema 9.24](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-positiva).** Con $c\ge\max_i q_i$, la matriz $A=Q+cI$ no tiene elementos negativos, y $e^{tQ}=e^{-ct}e^{tA}=e^{-ct}\sum_n t^nA^n/n!$. Todos los sumandos son no negativos y $(A^r)_{ij}\ge A_{k_0k_1}\cdots A_{k_{r-1}k_r}>0$. $\blacksquare$

∎

Así, las duraciones dan una PD positiva al grado 1 aunque nadie haya caído directo: basta que algunos bajen a 2 y desde allí otros lleguen al final.

### De la matriz anual al generador

A veces solo se tiene la matriz anual, como las de las agencias, y se quiere $P(t)$ a un mes. Haría falta un $Q$ con $e^{Q}=P$, es decir, el **logaritmo de una matriz** (*matrix logarithm*).

**Proposición 9.25** (el logaritmo por serie). Si $p_{ii}>1/2$ para todo $i$, la serie

$$
\ln P=\sum_{k=1}^{\infty}\frac{(-1)^{k+1}}{k}(P-I)^k\tag{9.10}
$$

converge, $e^{\ln P}=P$, y las filas de $\ln P$ suman cero.

**Demostración · [Proposición 9.25](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-log).** La norma de máximo por filas de $P-I$ es $\max_i 2(1-p_{ii})<1$, así que la serie converge de forma absoluta y $e^{\ln P}=I+(P-I)=P$, por la identidad escalar de series de potencias, válida para una sola matriz. Como las filas de $P$ suman 1, $(P-I)\mathbf1=0$, y por tanto $(P-I)^k\mathbf1=0$ para todo $k\ge1$. $\blacksquare$

∎

Que las filas sumen cero no basta: hace falta que los elementos fuera de la diagonal no sean negativos.

> **Laboratorio interactivo: Matriz generadora: pasa de la matriz anual al generador y mira cuándo el logaritmo de la matriz no da un generador válido**
>
> **Apuesta antes**: ¿el logaritmo de la matriz del banco es un generador? Luego añade un poco de probabilidad en los dos ceros, (4→1) y (5→1), y mira cómo cambia la respuesta. El selector muestra las PD a un mes y a otros plazos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-lab-6

**Corolario 9.26** (cuándo no hay generador). Si $p_{ij}=0$ pero se llega de $i$ a $j$ en varios pasos, ningún generador cumple $e^{Q}=P$.

**Demostración · [Corolario 9.26](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-imposible).** Si $e^Q=P$ con $Q$ generador, un camino de pasos de $P$ da un camino de intensidades positivas de $Q$ (una probabilidad positiva de ir de $a$ a $b$ implica un camino en $Q$). Entonces [Teorema 9.24](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-positiva) da $p_{ij}=(e^Q)_{ij}>0$, contra la hipótesis. $\blacksquare$

∎

Es lo que pasa con la matriz del banco: $p_{41}=0$, pero $4\to3\to1$ es posible. El logaritmo vale $-0{,}000108$ en esa casilla. El cero viene de redondear a cuatro decimales. Con historias de calificación, este problema no aparece: el generador de [Teorema 9.22](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-mle) es válido por construcción. Cuando solo hay la matriz, se **repara**: se ponen en cero los negativos y se compensa en la diagonal. Aquí el error máximo es $0{,}000093$, y las PD a un mes quedan en $0{,}002$; $0{,}022$; $0{,}073$; $0{,}304$ y $1{,}398\,\%$.

*Diagrama: **Del logaritmo al generador.** Se comprueban dos cosas y, si fallan, se repara y se mide cuánto cambió.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-10))

## Cuándo falla Markov: dependencia de la trayectoria y del ciclo económico

La cadena supone dos cosas: que **la historia no importa**, solo el grado de hoy, y que **la matriz es la misma cada año**. Las dos se han puesto a prueba.

**Dependencia de la trayectoria** (*rating momentum*): una empresa que acaba de ser degradada tiende a volver a bajar más que otra del mismo grado que llegó subiendo. Lando y Skødeberg lo encontraron en datos de calificaciones con métodos de tiempo continuo. En nuestras historias simuladas, que son Markov por construcción, no debe aparecer: en el grado 3, la tasa de bajada de quienes llegaron bajando es $9{,}4$ por 100 años-empresa y la de quienes llegaron subiendo, $7{,}4$ (77 y 51 bajadas): la diferencia cabe en el ruido de tan pocos casos. Conviene mirar **grado por grado**: juntando grados, la mezcla de unos con otros puede fabricar un efecto que no existe.

**El ciclo**. Nickell, Perraudin y Varotto mostraron que las transiciones cambian con la fase de la economía: en las recesiones suben las bajadas. Supón que, con probabilidad $q=0{,}2$, un año es de recesión, con bajadas e impago el doble de los de la matriz; la matriz de expansión se elige para que el promedio de ambas sea la matriz del banco.

**Teorema 9.27** (promediar matrices no es elevar el promedio). Sean $P_S$ la matriz del año en el estado $S$ y $\bar P=E[P_S]$. (a) Si los estados de años distintos son independientes, la matriz a $n$ años es $\bar P^{\,n}$. (b) Si el estado persiste (el mismo durante los $n$ años), es $E[P_S^{\,n}]$, que en general difiere de $\bar P^{\,n}$.

**Demostración · [Teorema 9.27](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-ciclo).** (a) La matriz a dos años es $E[P_{S_1}P_{S_2}]$, y por independencia $E[P_{S_1}]\,E[P_{S_2}]=\bar P^{\,2}$; por inducción, igual para $n$. (b) $E[P_S^2]-\bar P^{\,2}=E\bigl[(P_S-\bar P)^2\bigr]$, porque los términos cruzados se cancelan al tomar esperanza. Es una «varianza matricial» que no tiene por qué ser cero. $\blacksquare$

∎

Con el estado fijo, a 5 años las PD quedan en $0{,}97$; $2{,}86$; $7{,}78$; $22{,}18$ y $47{,}21\,\%$, frente a $0{,}78$; $2{,}52$; $7{,}25$; $22{,}19$ y $49{,}75\,\%$ de la cadena. El ciclo persistente **sube** la PD de los buenos y **baja** la de los peores: la mezcla no es una sola cadena. Con un solo estado, el paso de grado a grado ya no es Markov, porque haber bajado informa sobre si hay recesión. Las soluciones usuales añaden el estado de la economía o dividen cada grado según cómo se llegó; las dos hacen la cadena más grande.

> **En la práctica.** Los bancos llaman **PD a través del ciclo** (*through the cycle*) a la que promedia expansiones y recesiones, y **PD puntual** (*point in time*) a la que sigue las condiciones de hoy. El capital regulatorio pide la primera, con una LGD de recesión; la provisión contable bajo NIIF 9 pide una PD que use la información actual y las previsiones. Las mismas historias dan dos matrices distintas según para qué se vayan a usar. En Python, `numpy.linalg.matrix_power` eleva la matriz y `scipy.linalg.logm` y `expm` van y vuelven del generador.

## Ejercicios

**Ejercicio 9.1** ★☆☆. Un crédito de 10 M tiene PD 4 %, LGD 45 % fija y EAD igual al nominal. Calcula EL y la desviación de la pérdida.

**Pista.** $\operatorname{Var}=p(1-p)(\mathrm{LGD}\cdot\mathrm{EAD})^2$.

**Solución.** $\mathrm{EL}=0{,}04\cdot0{,}45\cdot10=0{,}18$ M. $\sigma=4{,}5\sqrt{0{,}04\cdot0{,}96}=0{,}88$ M, casi cinco veces la EL.

**Ejercicio 9.2** ★☆☆. Con $\mu=0{,}30$ y $s=0{,}20$, halla $a$ y $b$ de la beta.

**Pista.** Usa [Lema 9.6](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-momentos).

**Solución.** $\nu=0{,}21/0{,}04-1=4{,}25$, así que $a=1{,}275$ y $b=2{,}975$.

**Ejercicio 9.3** ★☆☆. Con PD condicional constante de 2 %, ¿cuál es la PD acumulada a 3 años y la marginal del año 3?

**Pista.** $F_t=1-(1-p)^t$.

**Solución.** $F_3=1-0{,}98^3=5{,}88\,\%$; $m_3=0{,}02\cdot0{,}98^2=1{,}92\,\%$.

**Ejercicio 9.4** ★★☆. Demuestra que si $D$ y $\mathrm{LGD}$ tienen correlación positiva, la fórmula $\mathrm{PD}\cdot E[\mathrm{LGD}]\cdot\mathrm{EAD}$ subestima la EL, y escribe el error en función de la correlación $\rho$, la desviación $s$ de la LGD y la PD $p$.

**Pista.** $\operatorname{Cov}=\rho\,\sigma_D\,s$ con $\sigma_D=\sqrt{p(1-p)}$.

**Solución.** Por [Teorema 9.8](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-cov), la diferencia es $\mathrm{EAD}\cdot\operatorname{Cov}(D,\mathrm{LGD})=\mathrm{EAD}\cdot\rho\, s\sqrt{p(1-p)}$, positiva si $\rho>0$. Con $p=1\,\%$, $s=0{,}25$ y $\rho=0{,}05$: $0{,}05\cdot0{,}25\cdot0{,}0995=0{,}00124$, un $28\,\%$ de $0{,}0045$. Una correlación pequeña pesa mucho si la PD es baja.

**Ejercicio 9.5** ★★☆. Calcula a mano la PD acumulada a 2 años del grado 4 con la matriz del banco.

**Pista.** $F_2(4)=\sum_k P_{4k}F_1(k)$, con $F_1(I)=1$.

**Solución.** $0{,}004\cdot0{,}003+0{,}06\cdot0{,}01+0{,}82\cdot0{,}04+0{,}076\cdot0{,}15+0{,}04\cdot1=8{,}48\,\%$, como en la tabla.

**Ejercicio 9.6** ★★☆. Demuestra que si $D\sim$ Bernoulli$(p)$ y $\mathrm{LGD}$ es independiente de $D$ con media $\mu$ y desviación $s$, la varianza de $D\cdot\mathrm{LGD}$ es $ps^2+p(1-p)\mu^2$, y úsalo con $p=1\,\%$, $\mu=0{,}45$ y $s=0{,}25$.

**Pista.** Condiciona en $D$ (ley de la varianza total).

**Solución.** $E[\operatorname{Var}(D\,\mathrm{LGD}\mid D)]=p s^2$ y $\operatorname{Var}(E[D\,\mathrm{LGD}\mid D])=\operatorname{Var}(D\mu)=p(1-p)\mu^2$. Con los números, $0{,}01\cdot0{,}0625+0{,}0099\cdot0{,}2025=0{,}00263$: desviación $0{,}0513$.

**Ejercicio 9.7** ★★★. Demuestra que las filas de $e^{tQ}$ suman 1 y que sus elementos no son negativos para $t\ge0$ si $Q$ es generador.

**Pista.** Usa $Q\mathbf1=0$ en la serie, y la descomposición $Q=A-cI$.

**Solución.** $Q\mathbf1=0$ implica $Q^n\mathbf1=0$ para $n\ge1$, así que $e^{tQ}\mathbf1=\mathbf1$. Con $A=Q+cI\ge0$, $e^{tQ}=e^{-ct}\sum t^nA^n/n!$, una suma de matrices no negativas.

**Ejercicio 9.8** ★★★. Una matriz $2\times2$ con impago absorbente tiene PD anual $p$. Calcula su generador y la PD a seis meses.

**Pista.** Con un solo grado vivo, $e^{tQ}$ tiene la primera fila $(e^{-\lambda t},\,1-e^{-\lambda t})$.

**Solución.** $Q=\begin{pmatrix}-\lambda&\lambda\\0&0\end{pmatrix}$ con $1-e^{-\lambda}=p$, así que $\lambda=-\ln(1-p)$. A seis meses, $1-\sqrt{1-p}$, algo más de $p/2$. Es la misma intensidad que usan los modelos del [cap. 11](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html).

## Con la IA

### Prompt para la IA: Critica mis supuestos

```
Te doy una PD, una LGD, una EAD y cómo las estimé. Pregúntame de a una cosa lo que haga falta para saber si puedo multiplicarlas: si hay dependencia entre PD y LGD, qué pasa en una recesión, de dónde sale el CCF y cuántos incumplimientos hay detrás de cada número. No inventes cifras.
```

### Prompt para la IA: Otra matriz

```
Inventa una matriz de migración de tres grados más impago que no tenga generador válido. Pídeme que adivine por qué antes de explicarlo, y luego dime cómo la repararías.
```

## La idea clave

La pérdida de un crédito es $D\cdot\mathrm{LGD}\cdot\mathrm{EAD}$, y su esperanza es el producto de tres medias **solo** si las variables son independientes: si la LGD empeora cuando hay incumplimientos, la EL se queda corta. A varios años, la PD no es la anual repetida: la da una cadena de Markov, $P^n$, con la columna de impago, y se estima mejor con las duraciones que con las cohortes. Cuando la matriz no es de Markov, ni las potencias ni el generador lo arreglan.

*La pérdida esperada es un producto de tres números solo si son independientes; la PD a varios años sale de una cadena de Markov.*

## Pruébate

### Pruébate

- **¿Cuáles son los tres factores de la pérdida de un crédito?**
  Respuesta: El indicador de incumplimiento (PD), la LGD y la EAD.
- **¿Cuándo es $\mathrm{EL}=\mathrm{PD}\cdot E[\mathrm{LGD}]\cdot\mathrm{EAD}$?**
  Respuesta: Cuando la EAD es constante y el incumplimiento es independiente de la LGD.
- **¿Qué es el CCF?**
  Respuesta: La fracción del tramo no dispuesto que habrá salido al incumplir.
- **¿En qué se diferencian la PD marginal y la condicional?**
  Respuesta: La marginal es incumplir en ese año; la condicional, incumplir en ese año si se llegó vivo.
- **¿Por qué las cohortes pueden dar PD cero?**
  Respuesta: Porque solo ven el grado al empezar y terminar cada año y en pocos pares puede no haber ningún impago.
- **¿Cuándo se sabe con seguridad que no existe un generador?**
  Respuesta: Cuando un elemento de la matriz es cero pero se llega a ese estado en varios pasos. Que el logaritmo por la serie tenga intensidades negativas solo dice que ese candidato no sirve.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo estima un banco la LGD de un crédito con garantía hipotecaria?
   Pista: busca «workout LGD» y «market LGD».
2. ¿Qué es una PD «a través del ciclo» calibrada a partir de una «puntual», y qué factor las une?
   Pista: busca «PIT TTC PD conversion».
3. ¿Qué es la censura y el truncamiento en el análisis de supervivencia, y cómo cambian el método de duraciones?
   Pista: busca «Aalen-Johansen estimator».
4. ¿Cómo tratan las agencias las empresas que dejan de tener calificación (NR)?
   Pista: busca «rating withdrawal default rates».
5. ¿Qué método de regularización repara un logaritmo de matriz distinto del ajuste diagonal?
   Pista: busca «Israel Rosenthal Wei generators Markov chains».

## Para saber más

### Para saber más

- [Basilea: CRE32, componentes de riesgo del enfoque basado en calificaciones internas (IRB)](https://www.bis.org/basel_framework/chapter/CRE/32.htm) · PD, LGD, EAD y vencimiento
- [Basilea: CRE36, requisitos mínimos del enfoque IRB](https://www.bis.org/committees/bcbs/basel-framework/81373/chapter.pdf) · la definición de incumplimiento y la LGD de recesión
- [Basilea: CRE20, enfoque estándar](https://www.bis.org/committees/bcbs/basel-framework/81415/chapter.pdf) · los factores de conversión fijos
- [NIIF 9, Instrumentos financieros](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-9-financial-instruments/) · la pérdida crediticia esperada
- [Lando y Skødeberg: analizar transiciones de calificación y la deriva con observaciones continuas](https://doi.org/10.1016/S0378-4266%2801%2900228-X) · duraciones y dependencia de la trayectoria
- [Nickell, Perraudin y Varotto: estabilidad de las transiciones de calificación](https://www.bankofengland.co.uk/working-paper/2001/stability-of-ratings-transitions) · cómo cambian con el ciclo
- [S&P Global Ratings: estudio anual de incumplimiento y transiciones 2019](https://www.maalot.co.il/Publications/TS20200504110435.pdf) · las matrices medias de la práctica
- [SciPy: logaritmo de una matriz](https://docs.scipy.org/doc/scipy/reference/generated/scipy.linalg.logm.html) · el cálculo del generador
