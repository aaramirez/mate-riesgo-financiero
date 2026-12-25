---
titulo: "Correlación lineal, correlación de rangos y sus límites"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 07 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Correlación lineal, correlación de rangos y sus límites

*Banco Ejemplo resume la relación entre sus factores de riesgo en una tabla de correlaciones. Un número por pareja es cómodo y engaña con facilidad: dos carteras con las mismas marginales y la misma correlación pueden caer juntas con frecuencias muy distintas, hay correlaciones que ninguna pareja de variables puede alcanzar y una matriz escrita a mano puede no existir. El capítulo demuestra qué mide la correlación de Pearson, dónde basta, dónde falla y qué medir en su lugar.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [VaR paramétrico](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) (el **valor en riesgo**, *value at risk*: el cuantil de la pérdida) resume la dependencia entre factores en una matriz de correlaciones. Este capítulo pregunta cuánto cabe en esos números: cuándo lo dicen todo, cuándo mienten y qué otras medidas existen. La respuesta importa porque las pérdidas grandes de un banco casi nunca vienen de un solo factor, sino de varios que se mueven a la vez.

**Observación 7.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio, mediano, de la región. Su mesa de tesorería depende de cuatro factores: las acciones, la divisa, la tasa de interés y la volatilidad implícita. **Fausto Arismendi**, el director de riesgos, pregunta: «¿qué pasa si estas cosas caen juntas?». **Nieves Landaeta**, que dirige la mesa, responde con la tabla de correlaciones.

> **Imagínalo así.** Decir que dos vecinos «suelen salir a la misma hora» resume su costumbre de cualquier martes. No dice si el día del incendio salen los dos a la vez. La correlación resume el martes; el riesgo pregunta por el incendio.

## Correlación lineal: propiedades e invariancia solo ante transformaciones lineales crecientes

La **correlación de Pearson** (*Pearson correlation*) de dos variables con varianzas finitas y positivas es

$$
\rho(X,Y)=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}X\,\operatorname{Var}Y}}=\frac{E[(X-EX)(Y-EY)]}{\sigma_X\sigma_Y} .\tag{7.1}
$$

El numerador promedia el producto de las desviaciones: es positivo cuando las dos variables suelen estar del mismo lado de su media.

*Diagrama: **Lo que suma la covarianza.** Cada semana cae en un cuadrante según el signo de sus dos desviaciones; la correlación de 0,797 dice que dominan las de producto positivo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-1))

**Proposición 7.2** (propiedades de la correlación). (a) $-1\le\rho\le1$. (b) $|\rho|=1$ si y solo si $Y=a+bX$ con $b\ne0$, con probabilidad 1. (c) Para constantes $a,c$ y $b,d\ne0$, $\rho(a+bX,c+dY)=\operatorname{signo}(bd)\,\rho(X,Y)$. (d) Si $X$ e $Y$ son independientes, $\rho=0$.

**Demostración · [Proposición 7.2](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-basicas).** Sean $U=(X-EX)/\sigma_X$ y $V=(Y-EY)/\sigma_Y$, de media 0, varianza 1 y $E[UV]=\rho$. Entonces $0\le E[(U\mp V)^2]=2\mp2\rho$, lo que da (a). Si $\rho=\pm1$, $E[(U\mp V)^2]=0$, así que $V=\pm U$ con probabilidad 1: $Y$ es afín en $X$; el recíproco es un cálculo directo, y eso es (b). Para (c), $a+bX$ tiene desviación $|b|\sigma_X$ y $\operatorname{Cov}(a+bX,c+dY)=bd\operatorname{Cov}(X,Y)$: el cociente es $\rho\,bd/|bd|$. Para (d), la independencia da $E[UV]=E[U]E[V]=0$. $\blacksquare$

∎

La parte (c) es la única invariancia que tiene: cambiar de dólares a euros a una tasa fija, o de fracción a porcentaje, no mueve $\rho$. Cambiar de escala de forma **no lineal** sí.

**Ejemplo 7.3** (una función creciente que baja la correlación). Sea $X\sim N(0,1)$ e $Y=e^{sX}$ con $s>0$. $Y$ está determinada por $X$ y crece con ella: la dependencia es total. Con $E[Xe^{sX}]=s\,e^{s^2/2}$ y $\operatorname{Var}(e^{sX})=e^{s^2}(e^{s^2}-1)$,

$$
\rho(X,e^{sX})=\frac{s}{\sqrt{e^{s^2}-1}} .
$$

Con $s=0{,}5$ es 0,938; con $s=2$ es 0,273.

La correlación mide qué tan cerca están los puntos de una **recta**, no qué tan ligadas están las variables.

## Las distribuciones elípticas, el único mundo donde la correlación lo dice todo

Hay una familia en la que el número sí basta. Las curvas de nivel de una normal multivariante son elipses; lo mismo ocurre en una familia mayor.

**Definición 7.4** (distribución elíptica). El vector $\mathbf X$ de $\mathbb R^d$ es **elíptico** (*elliptical*) si $\mathbf X\overset{d}{=}\boldsymbol\mu+R\,A\,\mathbf S$, donde $\mathbf S$ es uniforme en la esfera unidad de $\mathbb R^d$, $R\ge0$ es un radio aleatorio independiente de $\mathbf S$ y $A$ es una matriz con $AA^\top=\Sigma$.

La [normal](https://aaramirez.github.io/mate-probabilidad/14-normal-multivariante.html) es el caso $R^2\sim\chi^2_d$; la **t de Student multivariante** (*multivariate t*), el caso en que la normal se divide por $\sqrt{W/\nu}$, con $W\sim\chi^2_\nu$. Si $E[R^2]<\infty$, la covarianza es $\Sigma\,E[R^2]/d$, así que la correlación es $\Sigma_{ij}/\sqrt{\Sigma_{ii}\Sigma_{jj}}$, sin importar qué radio se use.

*Diagrama: **Misma forma, distinto radio.** La normal y la t con la misma covarianza tienen las mismas elipses; cambia cuánta probabilidad queda dentro de cada una.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-2))

**Proposición 7.5** (combinaciones lineales de un vector elíptico). Para todo $\mathbf a\in\mathbb R^d$, $\mathbf a^\top\mathbf X\overset{d}{=}\mathbf a^\top\boldsymbol\mu+\sqrt{\mathbf a^\top\Sigma\mathbf a}\;Y_1$, donde $Y_1=R\,S_1$ tiene una ley que no depende de $\mathbf a$.

**Demostración · [Proposición 7.5](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-lineales).** $\mathbf a^\top\mathbf X-\mathbf a^\top\boldsymbol\mu=R\,(A^\top\mathbf a)^\top\mathbf S$. La uniforme en la esfera no cambia con las rotaciones, así que para cualquier vector $\mathbf b$, $\mathbf b^\top\mathbf S$ tiene la ley de $\|\mathbf b\|\,S_1$. Con $\mathbf b=A^\top\mathbf a$, $\|\mathbf b\|^2=\mathbf a^\top\Sigma\mathbf a$. $\blacksquare$

∎

**Corolario 7.6** (VaR en el mundo elíptico). Si $L=\mathbf a^\top\mathbf X$ y $q_\alpha$ es el cuantil $\alpha$ de $Y_1$, entonces $\operatorname{VaR}_\alpha(L)=\mathbf a^\top\boldsymbol\mu+q_\alpha\sqrt{\mathbf a^\top\Sigma\mathbf a}$. Para $\alpha\ge1/2$, $\operatorname{VaR}_\alpha$ es subaditivo sobre las combinaciones de $\mathbf X$.

**Demostración · [Corolario 7.6](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-var-eliptico).** La fórmula sale de [Proposición 7.5](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-lineales) porque el cuantil respeta traslaciones y escalas positivas. Como $\mathbf a\mapsto\|A^\top\mathbf a\|$ es una norma (o seminorma), $\sqrt{(\mathbf a+\mathbf b)^\top\Sigma(\mathbf a+\mathbf b)}\le\sqrt{\mathbf a^\top\Sigma\mathbf a}+\sqrt{\mathbf b^\top\Sigma\mathbf b}$. Por simetría $q_\alpha\ge0$ para $\alpha\ge1/2$, y los términos de la media son lineales. $\blacksquare$

∎

Esto explica por qué el VaR delta-normal del [cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) se arma con una matriz: **fijadas las marginales dentro de la familia**, $\Sigma$ determina la distribución conjunta y el riesgo de cualquier cartera lineal. (El VaR no es subaditivo en general: ver [medidas coherentes](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html).) Dos advertencias. Incluso aquí, correlación cero implica independencia solo en la normal: en la t las componentes sin correlación comparten el divisor $W$ y se agitan juntas. Y los mercados no tienen por qué ser elípticos: las caídas suelen ser más conjuntas que las subidas, y una elipse es simétrica.

## Tres falacias: las marginales y la correlación no fijan la conjunta, no todo ρ en [−1, 1] es alcanzable, correlación cero no es independencia

Fuera del mundo elíptico aparecen tres errores de razonamiento, que Embrechts, McNeil y Straumann ordenaron en un artículo muy citado.

*Diagrama: **Las tres falacias.** Cada pregunta del centro se suele contestar con un «sí» por costumbre; la respuesta es «no».* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-3))

### Falacia 1: con las marginales y ρ ya se sabe todo

Las cuatro nubes del laboratorio tienen marginales normales estándar y la misma correlación de Pearson, 0,7. Se diferencian en **cómo** están unidas las dos variables. Para que las cuatro tengan esa misma correlación de Pearson, el parámetro de cada unión se calibra: $\rho=0{,}7$ en la gaussiana, $\rho=0{,}713$ en la t de 3 grados, $\theta=2{,}135$ en la de Clayton y $\theta=1{,}997$ en la de Gumbel. Las familias se construyen en el [cap. 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html); aquí basta con mirarlas.

> **Laboratorio interactivo: Misma correlación, distinta conjunta: mira cuatro nubes con ρ = 0,7 y cuántas caídas conjuntas extremas tiene cada una**
>
> Solo se ve la nube gaussiana. **Apuesta antes**: ¿cuál de las cuatro tendrá más días en que las dos variables caen a la vez en su peor 1 %? Destapa y luego cambia q a 0,5 %. Cuenta cuánto se desvía cada conteo de lo esperado al cambiar la semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-lab-1

Que existan cuatro nubes distintas ya refuta la primera falacia. Además, hay un ejemplo con demostración corta y para cualquier $\rho$.

**Proposición 7.7** (marginales normales y ρ arbitrario sin normal conjunta). Sea $X\sim N(0,1)$, $c>0$, $Y=X$ si $|X|\le c$ e $Y=-X$ si $|X|>c$. Entonces $Y\sim N(0,1)$, $\rho(c)=1-4\,[c\,\phi(c)+1-\Phi(c)]$ toma todos los valores de $(-1,1)$ y $(X,Y)$ no es normal bivariada.

**Demostración · [Proposición 7.7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-interruptor).** Como $X$ es simétrica y el cambio de signo actúa sobre el conjunto simétrico $\{|X|>c\}$, $P(Y\le y)=P(X\le y)$. Además $\rho=E[XY]=E[X^2;|X|\le c]-E[X^2;|X|>c]=1-2E[X^2;|X|>c]$. Integrando por partes, $\int_c^\infty x^2\phi=c\,\phi(c)+1-\Phi(c)$, y hay dos colas iguales: $E[X^2;|X|>c]=2[c\phi(c)+1-\Phi(c)]$. La función $\rho(c)$ es continua, vale $-1$ en $c=0$ y tiende a 1. Por último, $X+Y=0$ exactamente cuando $|X|>c$ (o $X=0$): $P(X+Y=0)=P(|X|>c)\in(0,1)$, y una combinación lineal de una normal bivariada es normal, que no tiene átomos sin ser constante. $\blacksquare$

∎

Con $\rho=0{,}7$ el corte es $c=2{,}306$: solo el 2,1 % de los días se voltea y ya no hay normal conjunta.

### Falacia 2: cualquier ρ entre −1 y 1 se puede conseguir

Alguien pide simular dos pérdidas lognormales con una correlación de 0,8. ¿Es siempre posible? Los parámetros $\sigma_1$ y $\sigma_2$ son las desviaciones de sus logaritmos.

> **Laboratorio interactivo: Correlación alcanzable: mueve las varianzas de dos lognormales y mira encogerse el intervalo de correlaciones posibles**
>
> Arranca en σ₁ = σ₂ = 1. **Apuesta antes**: con σ₂ = 4, ¿cuál es la mayor correlación posible? Después lleva los deslizadores ahí y busca una correlación que puedas pedir sin que exista.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-lab-2

El intervalo depende de las marginales: la demostración está en la sección siguiente.

### Falacia 3: correlación cero es independencia

> **Laboratorio interactivo: Cero no es independencia: mira una nube con correlación cero en la que una variable determina a la otra**
>
> Con $Y=X^2$, mueve el valor conocido de X y mira lo que queda de Y. Pasa a la tercera forma. **Apuesta antes**: ¿con qué corte c se anula la correlación? Muévelo hasta encontrarlo.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-lab-3

**Ejemplo 7.8** (dependencia total con ρ = 0). Con $X\sim N(0,1)$ e $Y=X^2$, $\operatorname{Cov}(X,Y)=E[X^3]-E[X]E[X^2]=0$, y sin embargo $X$ determina a $Y$. La tercera forma del laboratorio hace algo más sutil: con $c=1{,}538$, $(X,Y)$ tiene marginales normales, correlación cero y $|Y|=|X|$ siempre.

La correlación cero dice que no hay tendencia **lineal**. Para la mesa: que la divisa y la tasa tengan correlación baja no prueba que no se muevan juntas en un mal día.

## Las cotas de Fréchet-Hoeffding y la correlación máxima entre dos lognormales (demostración)

¿Qué tan juntas pueden estar dos variables con marginales $F$ y $G$ dadas? La pregunta tiene respuesta exacta.

**Teorema 7.9** (cotas de Fréchet-Hoeffding). Si $H(x,y)=P(X\le x,Y\le y)$ tiene marginales $F$ y $G$, entonces

$$
\max\{F(x)+G(y)-1,\,0\}\le H(x,y)\le\min\{F(x),G(y)\},\tag{7.2}
$$

y las dos cotas son distribuciones: la de $(F^{-1}(U),G^{-1}(U))$, **comonótona** (*comonotone*), y la de $(F^{-1}(U),G^{-1}(1-U))$, **contramonótona** (*countermonotone*), con $U$ uniforme.

**Demostración · [Teorema 7.9](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-frechet).** La cota superior: $\{X\le x,Y\le y\}$ está contenido en cada uno de los dos sucesos. La inferior: $P(A\cap B)=P(A)+P(B)-P(A\cup B)\ge P(A)+P(B)-1$, y no es negativa. Para alcanzarlas, recuerda que $F^{-1}(u)\le x\iff u\le F(x)$. Entonces $P(F^{-1}(U)\le x,G^{-1}(U)\le y)=P(U\le\min\{F(x),G(y)\})$, que es la cota superior. Y $P(F^{-1}(U)\le x,G^{-1}(1-U)\le y)=P(1-G(y)\le U\le F(x))=\max\{F(x)+G(y)-1,0\}$. $\blacksquare$

∎

Para pasar de cotas sobre $H$ a cotas sobre $\rho$ hace falta escribir la covarianza en función de $H$.

**Lema 7.10** (identidad de Hoeffding). Si $E|XY|$, $E|X|$ y $E|Y|$ son finitas,

$$
\operatorname{Cov}(X,Y)=\int_{-\infty}^\infty\!\!\int_{-\infty}^\infty\big[H(x,y)-F(x)G(y)\big]\,dx\,dy .\tag{7.3}
$$

**Demostración · [Lema 7.10](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-hoeffding).** Sea $(X',Y')$ una copia independiente de $(X,Y)$. Entonces $E[(X-X')(Y-Y')]=2\operatorname{Cov}(X,Y)$. Para reales $a,a'$, $a-a'=\int_{-\infty}^\infty(\mathbf 1\{a'\le x\}-\mathbf 1\{a\le x\})\,dx$. Multiplicando las dos representaciones y tomando esperanza (Fubini vale por las integrabilidades), el integrando es $E[(\mathbf 1\{X'\le x\}-\mathbf 1\{X\le x\})(\mathbf 1\{Y'\le y\}-\mathbf 1\{Y\le y\})]=2H(x,y)-2F(x)G(y)$. Dividir por 2 termina. $\blacksquare$

∎

**Teorema 7.11** (correlaciones extremas). Con marginales dadas y varianzas finitas, el conjunto de correlaciones posibles es un intervalo $[\rho_{\min},\rho_{\max}]$ con $\rho_{\min}<0<\rho_{\max}$ (si las marginales no son degeneradas). El máximo se alcanza en la conjunta comonótona y el mínimo en la contramonótona.

**Demostración · [Teorema 7.11](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-extremos).** Las varianzas están fijas, así que $\rho$ crece con la covarianza, que por [Lema 7.10](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-hoeffding) crece con $H$ punto a punto: [Teorema 7.9](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-frechet) da los extremos. La mezcla de las dos conjuntas extremas con pesos $\lambda$ y $1-\lambda$ tiene las mismas marginales y covarianza lineal en $\lambda$, así que todo valor intermedio se alcanza. Con $H=FG$ (independencia) la covarianza es 0 y ambas cotas la encierran estrictamente. $\blacksquare$

∎

Solo si las marginales son de la **misma familia de posición y escala**, o su reflejo, los extremos valen $\pm1$.

**Teorema 7.12** (dos lognormales). Si $\ln X_1\sim N(0,\sigma_1^2)$ y $\ln X_2\sim N(0,\sigma_2^2)$,

$$
\rho_{\min}=\frac{e^{-\sigma_1\sigma_2}-1}{\sqrt{(e^{\sigma_1^2}-1)(e^{\sigma_2^2}-1)}},\qquad
\rho_{\max}=\frac{e^{\sigma_1\sigma_2}-1}{\sqrt{(e^{\sigma_1^2}-1)(e^{\sigma_2^2}-1)}} .\tag{7.4}
$$

**Demostración · [Teorema 7.12](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-lognormal).** Con $Z$ normal estándar, la pareja comonótona es $(e^{\sigma_1Z},e^{\sigma_2Z})$ y la contramonótona $(e^{\sigma_1Z},e^{-\sigma_2Z})$, porque $\Phi^{-1}(1-U)=-\Phi^{-1}(U)$. Con $E[e^{tZ}]=e^{t^2/2}$: $E[X_1X_2]=e^{(\sigma_1\pm\sigma_2)^2/2}$, $E[X_i]=e^{\sigma_i^2/2}$, así que la covarianza es $e^{(\sigma_1^2+\sigma_2^2)/2}(e^{\pm\sigma_1\sigma_2}-1)$. La varianza de $X_i$ es $e^{\sigma_i^2}(e^{\sigma_i^2}-1)$. Al dividir, la exponencial común se cancela. $\blacksquare$

∎

| $\sigma_1$, $\sigma_2$ | $\rho_{\min}$ | $\rho_{\max}$ |
|---|---|---|
| 1 y 1 | −0,368 | 1 |
| 1 y 2 | −0,090 | 0,666 |
| 1 y 4 | −0,00025 | 0,0137 |

*Diagrama: **Los dos extremos.** A la izquierda, las curvas sobre las que viven las parejas extremas; a la derecha, cómo se cierra el intervalo al separar las dos desviaciones.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-4))

En la última fila las variables son función exacta una de otra y su correlación es casi cero. Un $\rho$ pequeño puede ser el máximo posible.

## Correlación de rangos: la ρ de Spearman y la τ de Kendall

El remedio es medir la dependencia sobre los **órdenes**, no sobre los valores. El **rango** de una observación es su puesto al ordenar la muestra.

**Definición 7.13** (ρ de Spearman y τ de Kendall). La **ρ de Spearman** (*Spearman's rho*) de $X$ e $Y$ continuas es $\rho_S=\rho\big(F(X),G(Y)\big)$. Con $(X',Y')$ copia independiente, la **τ de Kendall** (*Kendall's tau*) es

$$
\tau=P\big[(X-X')(Y-Y')>0\big]-P\big[(X-X')(Y-Y')<0\big].
$$

En una muestra, $\rho_S$ es la correlación de Pearson de los rangos y $\tau$ cuenta pares de observaciones **concordantes** (ambas variables ordenan igual) menos **discordantes**.

*Diagrama: **Contar pares.** Cinco puntos dan diez segmentos: los que suben son concordantes, los que bajan, discordantes.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-5))

> **Laboratorio interactivo: Pearson frente a rangos: aplica una transformación creciente a una variable y mira cuál medida cambia y cuál no**
>
> Son las 1 305 semanas reales de Estados Unidos y Europa (biblioteca de datos de Kenneth R. French). **Apuesta antes**: al pasar el rendimiento de Estados Unidos a $x^3$, ¿cuánto bajan Pearson y la τ? Prueba además $3x+0{,}02$, $-x$ y $e^{kx}$ con $k$ grande.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-lab-4

**Teorema 7.14** (invariancia de los rangos). Si $g$ y $h$ son estrictamente crecientes, $\rho_S(g(X),h(Y))=\rho_S(X,Y)$ y $\tau(g(X),h(Y))=\tau(X,Y)$. Si $g$ es estrictamente decreciente y $h$ creciente, ambas cambian de signo.

**Demostración · [Teorema 7.14](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-invariancia).** Sea $g$ creciente. $P(g(X)\le g(x))=P(X\le x)$, así que la distribución de $g(X)$ evaluada en $g(X)$ es $F(X)$: las variables uniformes de Spearman no cambian. Para Kendall, $g(x)-g(x')$ tiene el signo de $x-x'$, así que los sucesos concordante y discordante son los mismos. Si $g$ decrece, la uniforme pasa de $F(X)$ a $1-F(X)$, lo que cambia el signo de la correlación, y los sucesos concordante y discordante se intercambian. $\blacksquare$

∎

Como consecuencia, las dos valen 1 en la conjunta comonótona y $-1$ en la contramonótona, con cualquier marginal continua, y todo valor intermedio se alcanza: la falacia 2 desaparece. No desaparece la 3: $\tau=0$ tampoco implica independencia (con $Y=X^2$ y $X$ simétrica, $\tau=0$).

¿Cómo se relacionan con $\rho$ cuando la conjunta es normal?

**Lema 7.15** (probabilidad del cuadrante). Si $(Z_1,Z_2)$ es normal estándar bivariada con correlación $\rho$, $P(Z_1>0,Z_2>0)=\tfrac14+\dfrac{\arcsin\rho}{2\pi}$.

**Demostración · [Lema 7.15](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-ortante).** Escribe $Z_1=U$ y $Z_2=\rho U+\sqrt{1-\rho^2}\,V$ con $U,V$ normales independientes, y $(U,V)=r(\cos\theta,\sin\theta)$ con $\theta$ uniforme. Sea $\beta=\arcsin\rho$: entonces $Z_2=r\sin(\theta+\beta)$. Se necesita $\theta\in(-\pi/2,\pi/2)$ y $\theta\in(-\beta,\pi-\beta)$; la intersección es $(-\beta,\pi/2)$, de longitud $\pi/2+\beta$. Dividiendo por $2\pi$ sale el resultado. $\blacksquare$

∎

**Teorema 7.16** (rangos de una normal). Para una normal bivariada con correlación $\rho$,

$$
\tau=\frac2\pi\arcsin\rho,\qquad\rho_S=\frac6\pi\arcsin\frac\rho2 .\tag{7.5}
$$

**Demostración · [Teorema 7.16](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-normal).** Sin perder generalidad, las marginales son estándar. Para $\tau$: $\big((X-X')/\sqrt2,(Y-Y')/\sqrt2\big)$ es normal estándar con correlación $\rho$, y la probabilidad de concordancia es el doble de la de ambas positivas: $\tfrac12+\arcsin\rho/\pi$. Entonces $\tau=2P(\text{conc.})-1=2\arcsin\rho/\pi$. Para Spearman: como $F(X)$ es uniforme de media $1/2$ y varianza $1/12$, $\rho_S=12\,E[F(X)G(Y)]-3$. Con $(X_2,Y_2)$, $(X_3,Y_3)$ copias independientes, $E[F(X)G(Y)]=P(X_2\le X,\;Y_3\le Y)$. El par $(X-X_2,\,Y-Y_3)/\sqrt2$ es normal estándar con correlación $\rho/2$, porque solo $X$ e $Y$ están correlacionadas. Por [Lema 7.15](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-ortante) la probabilidad es $\tfrac14+\arcsin(\rho/2)/2\pi$, y al sustituir sale $\rho_S$. $\blacksquare$

∎

La fórmula de $\tau$ vale para **toda** elíptica continua (Lindskog, McNeil y Schmock), y por eso permite estimar $\rho$ de forma robusta: $\hat\rho=\operatorname{sen}(\pi\hat\tau/2)$. En las semanas reales, Pearson es 0,797, Spearman 0,756 y $\tau$ 0,573; invirtiendo quedan 0,783 (desde $\tau$) y, con la fórmula normal de Spearman, 0,771.

*Diagrama: **De los datos a ρ por rangos.** Dos caminos paralelos; el seno de Kendall vale si la conjunta es elíptica y el de Spearman, solo si es normal (cópula gaussiana).* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-6))

## Coeficientes de dependencia de cola superior e inferior

Lo que preocupa es lo que pasa **lejos**: si una variable tiene un día horrible, ¿qué probabilidad hay de que la otra también?

**Definición 7.17** (dependencia de cola). Con $X\sim F$ e $Y\sim G$ continuas, los coeficientes de **dependencia de cola superior** e **inferior** (*upper and lower tail dependence*) son, si existen,

$$
\lambda_U=\lim_{u\to1^-}P\big(G(Y)>u\mid F(X)>u\big),\qquad\lambda_L=\lim_{u\to0^+}P\big(G(Y)\le u\mid F(X)\le u\big).
$$

Van de 0 a 1 y, como usan las uniformes, no dependen de las marginales. Independencia da 0; comonotonía, 1. Si $\lambda>0$ los extremos tienden a venir en pareja por lejos que se mire; si $\lambda=0$, en el límite vienen solos.

> **Laboratorio interactivo: Dependencia de cola: cuenta en una nube simulada las veces que las dos variables superan su cuantil u a la vez y mira el cociente al acercar u a 1**
>
> Las cuatro conjuntas son las del laboratorio de las nubes. **Apuesta antes**: en la gaussiana con ρ = 0,7, ¿a qué tiende el cociente cuando u se acerca a 1? Después pasa a la t y compara.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-lab-5

**Teorema 7.18** (la normal no tiene dependencia de cola). Si $(X,Y)$ es normal bivariada con correlación $\rho<1$, $\lambda_U=\lambda_L=0$.

**Demostración · [Teorema 7.18](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-gauss-cola).** Con marginales estándar, $u=\Phi(x)$ y el cociente es $P(X>x,Y>x)/P(X>x)$. El suceso del numerador implica $X+Y>2x$, y $X+Y\sim N(0,2+2\rho)$. Entonces

$$
\frac{P(X>x,Y>x)}{P(X>x)}\le\frac{\bar\Phi\big(x\sqrt{2/(1+\rho)}\big)}{\bar\Phi(x)},\qquad\bar\Phi=1-\Phi .
$$

Si $\rho>-1$, el factor $k=\sqrt{2/(1+\rho)}$ es mayor que 1. Como $\bar\Phi(x)\sim\phi(x)/x$, el cociente se comporta como $\frac1k e^{-(k^2-1)x^2/2}\to0$. (Si $\rho=-1$ el numerador es 0.) Por simetría $\lambda_L=\lambda_U$. $\blacksquare$

∎

El límite es 0 aunque $\rho=0{,}99$, pero se alcanza muy despacio. Para la t bivariada con $\nu$ grados de libertad, en cambio,

$$
\lambda=2\,t_{\nu+1}\!\Big(-\sqrt{\tfrac{(\nu+1)(1-\rho)}{1+\rho}}\Big)>0,\tag{7.6}
$$

donde $t_{\nu+1}$ es la función de distribución de una t; se demuestra junto con las cópulas elípticas en el [cap. 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html). Con las cuatro uniones del laboratorio:

| Unión (Pearson 0,7) | P(las dos en su peor 1 %) | P(las dos en su peor 0,1 %) | $\lambda_L$ | $\lambda_U$ |
|---|---|---|---|---|
| gaussiana | 0,267 % | 0,0160 % | 0 | 0 |
| t de 3 grados | 0,476 % | 0,0463 % | 0,46 | 0,46 |
| Clayton | 0,723 % | 0,0723 % | 0,72 | 0 |
| Gumbel | 0,148 % | 0,0057 % | 0 | 0,59 |

*Diagrama: **Hacia dónde va el cociente.** La escala horizontal acerca q a cero: dos curvas se apagan y dos se estabilizan en su λ.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-7))

La cifra del informe, «correlación 0,7», es la misma en las cuatro filas.

## La correlación en las crisis: inestabilidad, estimación robusta y matrices que dejan de ser definidas positivas

Los datos reales muestran que $\rho$ **no es una constante**. Con pesos exponenciales ($\lambda=0{,}94$ semanal; ver [volatilidad condicional](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)), la correlación entre Estados Unidos y Europa era 0,795 a fines de 2006, llegó a 0,953 en 2008-2009, estaba en 0,756 a fines de 2019, subió a 0,952 en 2020 y tocó 0,309 a fines de 2017.

*Diagrama: **Una correlación que se mueve.** Las bandas marcan 2008 y 2020. Fuente: biblioteca de datos de Kenneth R. French.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-8))

Cuidado al concluir. Seleccionar los días de grandes movimientos **sube** la correlación medida aunque la verdadera no cambie, un sesgo que Forbes y Rigobon señalaron al discutir el «contagio» entre mercados.

**Proposición 7.19** (el sesgo de condicionar). Sea $(X,Y)$ normal estándar con correlación $\rho$ y $A$ un conjunto de valores de $X$ con probabilidad positiva. Si $v=\operatorname{Var}(X\mid X\in A)$, la correlación dentro de $\{X\in A\}$ es

$$
\rho_A=\frac{\rho}{\sqrt{\rho^2+(1-\rho^2)/v}} .\tag{7.7}
$$

**Demostración · [Proposición 7.19](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-sesgo).** Escribe $Y=\rho X+\sqrt{1-\rho^2}\,\varepsilon$ con $\varepsilon$ independiente de $X$. Condicionar en $X\in A$ no toca a $\varepsilon$: $\operatorname{Cov}_A(X,Y)=\rho v$ y $\operatorname{Var}_A(Y)=\rho^2v+1-\rho^2$. Luego $\rho_A=\rho v/\sqrt{v(\rho^2v+1-\rho^2)}$, que es [(7.7)](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#eq:rf07-sesgo). $\blacksquare$

∎

Para $A=\{|X|>k\}$, $v=1+k\,\phi(k)/(1-\Phi(k))\ge1$, así que $|\rho_A|\ge|\rho|$.

*Diagrama: **El espejismo.** La correlación verdadera (punteada) no cambia; la medida sobre los días extremos sube con el umbral.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-9))

En los 2 000 días simulados de la mesa, la correlación entre acciones y volatilidad implícita es −0,66 en toda la muestra, −0,76 en los 435 días en que las acciones se mueven más de una desviación y −0,55 en los demás. El modelo que los generó usa la misma correlación en los choques todos los días: la diferencia se explica en gran parte por cómo se eligieron los días. Para concluir que la dependencia cambió hay que comparar con lo que daría una correlación constante.

**Estimar con robustez.** Unos pocos días extremos mueven mucho a Pearson. Alternativas: $\operatorname{sen}(\pi\hat\tau/2)$, el estimador de determinante mínimo (MCD, *minimum covariance determinant*) y la **contracción** (*shrinkage*) de Ledoit y Wolf, que mezcla la matriz muestral $R$ con un objetivo sencillo $T$: $R_\delta=(1-\delta)R+\delta T$, con $0\le\delta\le1$. Si $T$ es definida positiva, $R_\delta$ lo es para $\delta>0$, porque $\mathbf a^\top R_\delta\mathbf a$ es suma de un término no negativo y otro positivo.

### Práctica (en la terminal): Calcula con Python las correlaciones de Pearson, Spearman y Kendall entre dos índices en ventanas móviles de un año

Índices diarios de Estados Unidos (S&P 500) y Alemania (DAX, *Deutscher Aktienindex*, el índice de las mayores empresas cotizadas alemanas) desde el servicio de gráficos de Yahoo, sin registro, agrupados por semana; si no responde, el guion usa los rendimientos reales de Kenneth R. French de `rf.py`. Trabaja en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `correlaciones_moviles.py`.

```
"""Cap. 7: Pearson, Spearman y Kendall entre dos índices en ventanas móviles de un año."""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import rf

SIMBOLOS = {"eeuu": "%5EGSPC", "europa": "%5EGDAXI"}       # S&P 500 (EE. UU.) y DAX (Alemania)

def semanales():
    """Rendimientos semanales desde Yahoo; si no responde, la tabla rf.indices()."""
    try:
        series = {}
        for nombre, simbolo in SIMBOLOS.items():
            url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?range=25y&interval=1d"
            pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            d = json.load(urllib.request.urlopen(pedido, timeout=30))["chart"]["result"][0]
            dias = pd.to_datetime(d["timestamp"], unit="s").normalize()
            series[nombre] = pd.Series(d["indicators"]["quote"][0]["close"], index=dias).dropna()
        precios = pd.DataFrame(series).resample("W-FRI").last().dropna()
        print("Fuente: Yahoo (S&P 500 y DAX, cada uno en su moneda)")
        return precios.pct_change().dropna()
    except Exception as error:
        print("Yahoo no respondió:", error)
        print("Fuente: biblioteca de datos de Kenneth R. French (rf.indices())")
        d = rf.indices()
        return d.set_index(pd.to_datetime(d.pop("semana")))

r = semanales()
x, y = r["eeuu"].to_numpy(), r["europa"].to_numpy()
V = 52                                                      # un año de semanas
filas = [(np.corrcoef(x[i - V:i], y[i - V:i])[0, 1],
          stats.spearmanr(x[i - V:i], y[i - V:i]).statistic,
          stats.kendalltau(x[i - V:i], y[i - V:i]).statistic) for i in range(V, len(r) + 1)]
m = pd.DataFrame(filas, index=r.index[V - 1:], columns=["Pearson", "Spearman", "Kendall"])
m["sen(pi·tau/2)"] = np.sin(np.pi * m["Kendall"] / 2)       # Kendall puesta en la escala de rho

print(f"{len(r)} semanas, del {r.index[0].date()} al {r.index[-1].date()}")
tramos = {"2005-2006": m.loc["2005":"2006"], "2008": m.loc["2008"], "2009": m.loc["2009"], "2017": m.loc["2017"]}
tabla = pd.DataFrame({nombre: t.mean() for nombre, t in tramos.items()})     # media de las ventanas que terminan en el tramo
tabla["desv. de la serie"] = m.std()
tabla["cambio semanal medio"] = m.diff().abs().mean()
print(tabla.round(3).to_string())

ax = m[["Pearson", "Spearman", "Kendall"]].plot(figsize=(10, 4.5), linewidth=1)
ax.axvspan("2008-09-01", "2009-08-31", alpha=0.15, color="red")
ax.set_ylabel("correlación en la ventana de 52 semanas")
plt.tight_layout()
plt.savefig("correlaciones_moviles.png", dpi=120)
plt.show()
```

2. Córrelo.

```
python correlaciones_moviles.py
```

**Qué observar:** con los datos de Yahoo de fines de 2026, las ventanas que terminan en 2005-2006 promedian 0,702 (Pearson), 0,707 (Spearman) y 0,524 (Kendall); las de 2009, que contienen la crisis, 0,918, 0,902 y 0,746. Las que terminan durante 2008 apenas suben, porque todavía arrastran meses tranquilos. En 2017 caen a 0,640, 0,562 y 0,403. Ninguna es claramente la más estable: las desviaciones de las tres series son 0,110, 0,127 y 0,116 (Kendall vive en otra escala; puesta en la de $\rho$, 0,122). Tus cifras cambiarán con la fecha, y con los datos de French los índices son otros.

### Matrices que no existen

Una tabla de correlaciones no es una lista de números sueltos.

**Proposición 7.20** (qué matrices son de correlación). Una matriz simétrica $R$ con unos en la diagonal es de correlación si y solo si es **semidefinida positiva** (*positive semidefinite*): $\mathbf a^\top R\,\mathbf a\ge0$ para todo $\mathbf a$.

**Demostración · [Proposición 7.20](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-psd).** Si $R$ es la correlación de variables estandarizadas $\mathbf Z$, $\mathbf a^\top R\mathbf a=\operatorname{Var}(\mathbf a^\top\mathbf Z)\ge0$. Al revés, si $R$ es semidefinida positiva, existe $A$ con $AA^\top=R$ y $A\mathbf W$, con $\mathbf W$ normal estándar, tiene covarianza $R$. $\blacksquare$

∎

Con tres variables se ve enseguida: si $\rho_{12}=\rho_{13}=0{,}9$ y $\rho_{23}=0$, la menor raíz es −0,273, y la combinación $(-1{,}4;\,1;\,1)$ tiene «varianza» −1,08. En general, $\rho_{23}$ debe estar en $\rho_{12}\rho_{13}\pm\sqrt{(1-\rho_{12}^2)(1-\rho_{13}^2)}$, aquí entre 0,62 y 1 (ejercicio 6).

Esto ocurre cuando las entradas se estiman por separado, con distintas muestras o fechas, o cuando un experto sobrescribe una para un escenario de estrés.

> **Laboratorio interactivo: Reparar una matriz: modifica a mano una correlación de una matriz de 4×4 de la mesa y mira aparecer un autovalor negativo y la matriz definida positiva más cercana**
>
> Arranca en la matriz del banco (acciones, divisa, tasa y volatilidad). **Apuesta antes**: ¿hasta qué valor puede subir la correlación entre divisa y volatilidad, hoy −0,20, sin romper la matriz? Súbela, mira los autovalores y pulsa «Reparar la matriz».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-lab-6

*Diagrama: **Validar y reparar.** El menor autovalor es la prueba; si falla, se proyecta y se vuelve a mirar.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#07-diagrama-10))

La reparación busca la matriz de correlación más cercana en la norma de Frobenius. El algoritmo de Higham alterna dos proyecciones, sobre las matrices semidefinidas positivas (poner a cero los autovalores negativos, o subirlos a un mínimo pequeño) y sobre las de diagonal 1, con la corrección de Dykstra. La salida más simple (recortar autovalores y reescalar la diagonal, propuesta por Rebonato y Jäckel) no da la más cercana: con divisa-volatilidad en 0,6, el menor autovalor es −0,085, Higham queda a 0,1046 de distancia y el recorte a 0,1053. En ese caso, la reparación de Higham mueve sobre todo tres entradas: acciones-volatilidad pasa de −0,70 a −0,653, la propia divisa-volatilidad a 0,557 y acciones-divisa a 0,263. Fausto debe saber que la reparación cambió supuestos que nadie pidió cambiar.

> **En la práctica.** Los sistemas de riesgo estiman matrices de cientos de factores con ventanas o pesos exponenciales y comprueban que sean válidas antes de factorizarlas, porque el [Cholesky de la simulación](https://aaramirez.github.io/mate-simulacion/05-vectores-y-dependencia.html) falla si no lo son. En Python están `scipy.stats.spearmanr` y `kendalltau`, `sklearn.covariance` (contracción y MCD) y `statsmodels.stats.correlation_tools.corr_nearest` (reparación). En los informes conviene acompañar cada correlación con una medida de cola y con un escenario de estrés que la suba. Para muchos factores, los [componentes principales](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html) reducen la matriz sin perder la validez.

## Ejercicios

**Ejercicio 7.1** ★☆☆. Calcula $\tau$ de los puntos $(1,3)$, $(2,1)$, $(3,4)$, $(4,2)$.

**Pista.** Son seis pares: mira el signo del producto de las diferencias en cada uno.

**Solución.** Los signos de $(x_j-x_i)(y_j-y_i)$ son: (1,2) −, (1,3) +, (1,4) −, (2,3) +, (2,4) +, (3,4) −. Tres concordantes y tres discordantes: $\tau=0$.

**Ejercicio 7.2** ★☆☆. Si la divisa se mide en otra unidad, $Y'=1{,}1\,Y+0{,}3$, ¿qué pasa con $\rho(X,Y')$, $\rho_S$ y $\tau$? ¿Y si $Y'=-Y$?

**Pista.** Usa [Proposición 7.2](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-basicas)(c) y [Teorema 7.14](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-invariancia).

**Solución.** Con $1{,}1Y+0{,}3$, creciente y lineal, las tres no cambian. Con $-Y$, las tres cambian de signo.

**Ejercicio 7.3** ★★☆. Calcula $\rho_{\min}$ y $\rho_{\max}$ de dos lognormales con $\sigma_1=\sigma_2=0{,}25$ y compara con $\sigma_1=0{,}2$, $\sigma_2=1$.

**Pista.** Sustituye en [(7.4)](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#eq:rf07-lognormal).

**Solución.** Con $0{,}25$ y $0{,}25$: $[-0{,}939;\,1]$. Con $0{,}2$ y $1$: $[-0{,}685;\,0{,}836]$. Basta que las dos desviaciones difieran para perder el 1.

**Ejercicio 7.4** ★★☆. Con los datos semanales, $\tau=0{,}573$. Estima $\rho$ suponiendo una elíptica y compara la $\tau$ que tendría una normal con $\rho=0{,}797$.

**Pista.** $\hat\rho=\operatorname{sen}(\pi\tau/2)$ y $\tau=\frac2\pi\arcsin\rho$.

**Solución.** $\operatorname{sen}(0{,}900)=0{,}783$. Con $\rho=0{,}797$, $\tau=0{,}587$, algo más que la observada (0,573): las dos estimaciones difieren poco.

**Ejercicio 7.5** ★★☆. Demuestra que si $X$ es simétrica respecto de 0 e $Y=X^2$, entonces $\tau(X,Y)=0$.

**Pista.** Compara el par $(X,Y),(X',Y')$ con $(-X,Y),(-X',Y')$.

**Solución.** $(-X,Y)$ tiene la misma ley que $(X,Y)$, así que $\tau(-X,Y)=\tau(X,Y)$. Por [Teorema 7.14](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-invariancia), $\tau(-X,Y)=-\tau(X,Y)$. Luego $\tau=0$.

**Ejercicio 7.6** ★★★. Demuestra que una matriz $3\times3$ de correlación con $\rho_{12}=a$, $\rho_{13}=b$ exige $ab-\sqrt{(1-a^2)(1-b^2)}\le\rho_{23}\le ab+\sqrt{(1-a^2)(1-b^2)}$.

**Pista.** El determinante de una semidefinida positiva no es negativo, y es un polinomio de grado 2 en $\rho_{23}$.

**Solución.** $\det R=1-a^2-b^2-c^2+2abc$ con $c=\rho_{23}$. $\det R\ge0$ equivale a $(c-ab)^2\le(1-a^2)(1-b^2)$. Que $R$ sea semidefinida positiva exige además $|a|,|b|\le1$, que ya se cumple.

**Ejercicio 7.7** ★★★. Demuestra que si $(X,Y)$ es comonótona y continua, $\lambda_U=\lambda_L=1$, y que si son independientes, ambos son 0.

**Pista.** En el primer caso $F(X)=G(Y)$ con probabilidad 1.

**Solución.** Comonótonas: $F(X)=G(Y)=U$, así que $P(G(Y)>u\mid F(X)>u)=1$, y análogo abajo. Independientes: la probabilidad condicional es $P(G(Y)>u)=1-u\to0$, y abajo $u\to0$.

**Ejercicio 7.8** ★★☆. Con $\rho=0{,}5$ constante, ¿qué correlación se mide usando solo los días con $|X|>2$?

**Pista.** $v=1+2\phi(2)/(1-\Phi(2))$, con $\phi(2)=0{,}0540$ y $1-\Phi(2)=0{,}02275$.

**Solución.** $v=5{,}75$ y $\rho_A=0{,}5/\sqrt{0{,}25+0{,}75/5{,}75}=0{,}811$, sin que nada haya cambiado.

## Con la IA

### Prompt para la IA: Otra pareja de marginales

```
Enséñame las correlaciones máxima y mínima alcanzables entre una exponencial de media 1 y una lognormal con σ = 1, derivando las conjuntas comonótona y contramonótona con la transformación inversa, y comprueba el resultado con una simulación en Python con semilla 2026.
```

### Prompt para la IA: Revisa mi demostración

```
Voy a escribir por qué la normal bivariada no tiene dependencia de cola. Revisa paso a paso, señala el primer salto sin justificar y dame un contraejemplo si alguna desigualdad va al revés.
```

## La idea clave

En una distribución elíptica, las marginales y la matriz de correlación dicen cómo se mueven juntas las variables. Fuera de ella, el mismo ρ admite conjuntas muy distintas, y no todo ρ es alcanzable. Los rangos ($\rho_S$ y $\tau$) no cambian con transformaciones crecientes, y la dependencia de cola mira lo que la correlación no ve: si los extremos llegan juntos. En una crisis, además, la correlación estimada se mueve y una matriz editada a mano puede dejar de ser válida.

*La correlación resume bien la dependencia solo en el mundo elíptico; en las colas hay que medir otra cosa.*

## Pruébate

### Pruébate

- **¿Qué cambios de variable dejan intacta la correlación de Pearson?**
  Respuesta: Solo los lineales: los crecientes la conservan y los decrecientes le cambian el signo.
- **¿Y la τ de Kendall?**
  Respuesta: Cualquier transformación estrictamente creciente de cada variable.
- **Dos lognormales tienen correlación 0,6. ¿Es mucho o poco?**
  Respuesta: Depende: hay que compararla con el máximo de esas marginales, que puede ser menor que 1.
- **¿Qué significa $\lambda_U=0$ con $\rho=0{,}9$?**
  Respuesta: Que, en el límite, un extremo de una variable no hace probable el de la otra, aunque en el centro vayan muy juntas.
- **¿Por qué no basta con ver que la correlación es más alta en los días de grandes movimientos?**
  Respuesta: Porque condicionar en movimientos grandes la sube aunque la dependencia no cambie.
- **¿Cómo sabes que una matriz de correlación es válida?**
  Respuesta: Su menor autovalor no es negativo.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la D de Somers o la γ de Goodman y Kruskal, y cuándo se usan en lugar de la τ?
   Pista: empates en variables ordinales.
2. ¿Cómo se calcula la τ de Kendall en tiempo $O(n\log n)$?
   Pista: algoritmo de Knight y conteo de inversiones.
3. ¿Qué es la correlación de distancia, que sí detecta dependencias no lineales?
   Pista: Székely y Rizzo.
4. ¿Qué fue la corrección de Dykstra y por qué no basta con alternar proyecciones?
   Pista: proyecciones sobre intersecciones de conjuntos convexos.
5. ¿Qué supuestos de correlación usa el método estándar de riesgo de mercado del Comité de Basilea para cubrirse de que suban o bajen?
   Pista: busca «correlation scenarios» en el texto del FRTB (*Fundamental Review of the Trading Book*, la revisión de las reglas de la cartera de negociación).

## Para saber más

### Para saber más

- [Embrechts, McNeil y Straumann, «Correlation and dependence in risk management: properties and pitfalls»](https://people.math.ethz.ch/~embrecht/ftp/pitfalls.pdf) · el artículo de las falacias.
- [Forbes y Rigobon, «No contagion, only interdependence»](https://www.nber.org/papers/w7267) · el sesgo de la correlación en las crisis.
- [Higham, «Computing the nearest correlation matrix»](https://eprints.maths.manchester.ac.uk/232/) · el algoritmo de reparación.
- [scipy.stats.kendalltau](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.kendalltau.html) · la τ con sus correcciones por empates.
- [scikit-learn, estimación de covarianzas](https://scikit-learn.org/stable/modules/covariance.html) · contracción de Ledoit y Wolf y MCD.
- [Biblioteca de datos de Kenneth R. French](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) · los rendimientos reales usados aquí.
