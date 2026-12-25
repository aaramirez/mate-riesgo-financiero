---
titulo: "Cópulas: teoría, dependencia de cola y simulación"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 08 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Cópulas: teoría, dependencia de cola y simulación

*Dos carteras pueden tener las mismas pérdidas por separado y la misma correlación de rangos, y aun así caer juntas con frecuencias muy distintas. Una cópula es la pieza que guarda cómo se enlazan las variables, separada de cómo varía cada una. El capítulo demuestra el teorema que permite separarlas, construye las familias más usadas, las estima y las prueba sobre dos índices reales y termina simulando la mesa de Banco Ejemplo con dos dependencias distintas.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html) mostró que un solo número, la correlación, no describe la dependencia: con las mismas marginales y la misma correlación pueden caber conjuntas muy distintas. Este capítulo da el objeto que sí la describe entera. La idea es partir un modelo de varias variables en dos piezas que se eligen por separado: **cómo varía cada una** y **cómo se enlazan**.

**Observación 8.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio, con 2 000 millones de dólares de activos. Su director de riesgos, **Fausto Arismendi**, hace las preguntas, y **Nieves Landaeta** dirige la mesa de tesorería: un fondo de acciones, euros, un bono del Estado y opciones de compra vendidas sobre el fondo. Montos en millones de dólares (M).

> **Imagínalo así.** Una orquesta. La partitura de cada músico dice qué toca cada uno (las marginales); la dirección dice cuándo entran juntos y cuándo se separan (la cópula). Con las mismas partituras, otra dirección produce otra música, y ningún atril por separado permite adivinarlo.

## Definición de cópula y el teorema de Sklar (demostración en el caso continuo)

**Definición 8.2** (cópula). Una **cópula** (*copula*) en dimensión $d$ es la función de distribución de un vector $(U_1,\dots,U_d)$ cuyas marginales son todas uniformes en $[0,1]$. En dimensión 2 se escribe $C(u,v)=P(U\le u,\;V\le v)$.

Por ser una distribución con marginales uniformes, $C$ cumple tres cosas en dimensión 2: $C(u,0)=C(0,v)=0$; $C(u,1)=u$ y $C(1,v)=v$; y el volumen de cualquier rectángulo es no negativo:

$$
C(u_2,v_2)-C(u_1,v_2)-C(u_2,v_1)+C(u_1,v_1)\ge 0,\qquad u_1\le u_2,\ v_1\le v_2 .\tag{8.1}
$$

Esas tres propiedades caracterizan las cópulas en dimensión 2: toda función que las cumple es la distribución de algún par de uniformes.

*Diagrama: **El volumen de un rectángulo.** Se suman las esquinas en diagonal y se restan las otras dos: el resultado es una probabilidad.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-2))

El puente entre una variable cualquiera y una uniforme es su propia función de distribución.

**Lema 8.3** (transformación integral). Si $X$ tiene función de distribución $F$ **continua**, entonces $F(X)$ es uniforme en $(0,1)$. Al revés, si $U$ es uniforme y $F^{-1}(u)=\inf\{x:F(x)\ge u\}$, entonces $F^{-1}(U)$ tiene distribución $F$, sea $F$ continua o no.

**Demostración · [Lema 8.3](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-pit).** Sea $u\in(0,1)$ y $x_u=\sup\{x:F(x)\le u\}$. Como $F$ es continua y no decrece, $F(x_u)=u$ y $\{x:F(x)\le u\}=(-\infty,x_u]$. Así $\{F(X)\le u\}=\{X\le x_u\}$ y $P(F(X)\le u)=F(x_u)=u$. Para la segunda parte, por la continuidad por la derecha de $F$ el ínfimo se alcanza y $F^{-1}(u)\le x$ equivale a $u\le F(x)$. Luego $P(F^{-1}(U)\le x)=P(U\le F(x))=F(x)$. $\blacksquare$

∎

**Teorema 8.4** (Sklar, caso continuo). Sea $H$ la distribución conjunta de $(X_1,X_2)$ con marginales $F_1,F_2$ continuas. Entonces existe **una única** cópula $C$ tal que

$$
H(x_1,x_2)=C\bigl(F_1(x_1),F_2(x_2)\bigr)\quad\text{para todo }(x_1,x_2).\tag{8.2}
$$

Al revés, si $C$ es una cópula y $F_1,F_2$ son distribuciones cualesquiera, el lado derecho define una distribución conjunta con esas marginales.

La idea es que $(F_1(X_1),F_2(X_2))$ tiene marginales uniformes: su distribución es $C$.

**Demostración · [Teorema 8.4](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-sklar).** **Existencia.** Sea $U_i=F_i(X_i)$, uniforme por [Lema 8.3](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-pit), y $C$ la distribución de $(U_1,U_2)$, que es una cópula. Como $F_i$ no decrece, $\{X_i\le x_i\}\subset\{U_i\le F_i(x_i)\}$. La diferencia es $\{X_i>x_i,\;F_i(X_i)\le F_i(x_i)\}$, o sea, $X_i$ cae en un tramo a la derecha de $x_i$ donde $F_i$ es constante, y ese tramo tiene probabilidad 0. Las dos parejas de sucesos coinciden salvo probabilidad nula y

$$
H(x_1,x_2)=P\bigl(U_1\le F_1(x_1),\,U_2\le F_2(x_2)\bigr)=C\bigl(F_1(x_1),F_2(x_2)\bigr).
$$

**Unicidad.** Como $F_i$ es continua, toma todos los valores de $(0,1)$. Entonces [(8.2)](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#eq:rf08-sklar) fija $C(u_1,u_2)$ en todo $(0,1)^2$, y por continuidad de las cópulas (son Lipschitz: $|C(u_2,v)-C(u_1,v)|\le|u_2-u_1|$) también en el borde. **Recíproco.** Sean $(U_1,U_2)$ con distribución $C$ y $X_i=F_i^{-1}(U_i)$. Por [Lema 8.3](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-pit), $X_i$ tiene distribución $F_i$, y $P(X_1\le x_1,X_2\le x_2)=P\bigl(U_1\le F_1(x_1),U_2\le F_2(x_2)\bigr)=C(F_1(x_1),F_2(x_2))$. $\blacksquare$

∎

Con marginales con saltos (un conteo de impagos, por ejemplo) la cópula sigue existiendo, pero **no es única**: solo queda fijada en los valores que toman las $F_i$. Si $H$ tiene densidad, derivando [(8.2)](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#eq:rf08-sklar) se obtiene

$$
h(x_1,x_2)=c\bigl(F_1(x_1),F_2(x_2)\bigr)\,f_1(x_1)\,f_2(x_2),\qquad c=\frac{\partial^2 C}{\partial u\,\partial v}.\tag{8.3}
$$

La **densidad de la cópula** $c$ es el factor por el que la conjunta se aparta de la independencia: con $c\equiv1$, $h=f_1f_2$. Sklar vale en cualquier dimensión, con la misma demostración.

*Diagrama: **Separar y volver a armar.** A la izquierda, una conjunta se parte en tres piezas; a la derecha, tres piezas cualesquiera forman una conjunta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-1))

> **Laboratorio interactivo: Sklar en dos pasos: arma una conjunta eligiendo por separado dos marginales y una cópula, y mira su densidad**
>
> Las cinco cópulas de la lista se definen en las secciones siguientes; aquí basta con que cada una es una forma de enlazar. **Apuesta antes**: si cambias solo una marginal, de normal a exponencial, con la misma cópula y la misma semilla, ¿qué cambia, la τ de Kendall, la correlación de Pearson, las dos o ninguna?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-lab-1

## Invariancia ante transformaciones crecientes y las cópulas de comonotonía, contramonotonía e independencia

La cópula es lo que queda cuando se quitan las escalas. Cambiar de unidades, tomar logaritmos o exponenciales cambia las marginales y deja la cópula igual.

**Teorema 8.5** (invariancia). Sean $X_1,X_2$ con marginales continuas y cópula $C$, y $T_1,T_2$ funciones estrictamente crecientes. Entonces $(T_1(X_1),T_2(X_2))$ tiene la misma cópula $C$.

**Demostración · [Teorema 8.5](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-invariancia).** Sea $Y_i=T_i(X_i)$. Como $T_i$ es estrictamente creciente, $\{Y_i\le T_i(x)\}=\{X_i\le x\}$, de modo que $G_i(T_i(x))=F_i(x)$ con $G_i$ la distribución de $Y_i$. Por tanto $G_i(Y_i)=F_i(X_i)$: los dos vectores de uniformes coinciden y su distribución, la cópula, es la misma. $\blacksquare$

∎

Por eso la τ de Kendall y la ρ_S de Spearman tampoco cambian, mientras que la correlación de Pearson sí (las dos cosas, en el [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html)). La τ, además, se escribe solo con la cópula:

**Proposición 8.6** (la τ es una integral de la cópula). Con marginales continuas, $\tau=4\,E\bigl[C(U,V)\bigr]-1$, con $(U,V)\sim C$.

**Demostración · [Proposición 8.6](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-tau-c).** Sea $(U',V')$ una copia independiente. Con marginales continuas no hay empates, así que $\tau=P(\text{concordantes})-P(\text{discordantes})=2P(\text{concordantes})-1$. Las dos formas de concordar, $(U'<U,V'<V)$ y $(U<U',V<V')$, tienen la misma probabilidad por simetría entre las copias. Luego $\tau=4P(U'<U,V'<V)-1$, y condicionando en $(U,V)$, $P(U'<U,V'<V)=E[C(U,V)]$. $\blacksquare$

∎

Tres cópulas marcan los extremos.

**Definición 8.7** (comonotonía, independencia y contramonotonía). La **independencia** (*independence copula*) es $\Pi(u,v)=uv$. La **comonotonía** (*comonotonicity*) es $M(u,v)=\min(u,v)$, la ley de $(U,U)$: las dos variables suben juntas. La **contramonotonía** (*countermonotonicity*) es $W(u,v)=\max(u+v-1,0)$, la ley de $(U,1-U)$: una sube cuando la otra baja.

**Teorema 8.8** (cotas de Fréchet-Hoeffding). Toda cópula bivariada cumple $W(u,v)\le C(u,v)\le M(u,v)$, y las dos cotas son cópulas.

Son las cotas que el [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html) demuestra para cualquier par de marginales, aquí con marginales uniformes: $M$ es la ley de $(U,U)$ y $W$ la de $(U,1-U)$.

Con $\tau=1$ se llega a $M$ y con $\tau=-1$ a $W$: entre ambos extremos está toda la dependencia posible. En dimensión 3 o más, $M$ sigue siendo una cópula pero la cota inferior ya no lo es (ejercicio 3).

*Diagrama: **Los tres casos extremos.** Cada punto es un par de rangos $(u,v)$.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-3))

Antes de definir las familias, míralas en acción. Las cuatro del laboratorio se ajustan para tener la misma τ de Kendall, con marginales normales estándar: la única diferencia entre ellas es la forma de enlazar.

> **Laboratorio interactivo: Mismas marginales, distinta cópula: cambia entre gaussiana, t, Clayton y Gumbel con la misma τ y mira las colas conjuntas**
>
> **Apuesta antes**: con τ = 0,5, ¿cuál de las cuatro junta más veces las dos variables en la cola de abajo? Luego recorre las cuatro y sube la τ.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-lab-2

## Cópulas elípticas: gaussiana y t, y la dependencia de cola de cada una

Las cópulas **elípticas** (*elliptical copulas*) salen de aplicar Sklar al revés a una distribución elíptica: se toma su conjunta y se le quitan las marginales.

**Definición 8.9** (cópulas gaussiana y t). Con $\Phi_\rho$ la normal bivariada estándar de correlación $\rho$, la **cópula gaussiana** (*Gaussian copula*) es $C_\rho(u,v)=\Phi_\rho\bigl(\Phi^{-1}(u),\Phi^{-1}(v)\bigr)$. La **cópula t** (*t copula*) es $C_{\rho,\nu}(u,v)=t_{\rho,\nu}\bigl(t_\nu^{-1}(u),t_\nu^{-1}(v)\bigr)$, con $t_{\rho,\nu}$ la [t bivariada](https://aaramirez.github.io/mate-probabilidad/14-normal-multivariante.html): $(Z_1,Z_2)/\sqrt{W/\nu}$, con $Z$ normal de correlación $\rho$ y $W\sim\chi^2_\nu$ independiente.

El parámetro $\rho$ no es la correlación de Pearson de los datos (depende de las marginales): es la de las normales de fondo. Para las dos familias, $\tau=\frac{2}{\pi}\arcsin\rho$ (cap. 7). La diferencia entre ellas está en el divisor $\sqrt{W/\nu}$: es **común** a las dos variables, así que un $W$ pequeño las agranda a la vez.

La pregunta de la gestión de riesgos es: si una variable está en su peor uno por ciento, ¿qué probabilidad hay de que la otra también? La respuesta, cuando el porcentaje tiende a cero, es el coeficiente de dependencia de cola.

**Definición 8.10** (dependencia de cola). La **dependencia de cola** (*tail dependence*) inferior y superior de una cópula son, cuando existen los límites,

$$
\lambda_L=\lim_{q\to0^+}\frac{C(q,q)}{q},\qquad\lambda_U=\lim_{q\to1^-}\frac{1-2q+C(q,q)}{1-q}.\tag{8.4}
$$

Son el límite de $P(V\le q\mid U\le q)$ y de $P(V>q\mid U>q)$. Si $\lambda_L=0$, en lo más extremo las dos variables se comportan como asintóticamente independientes.

> **Laboratorio interactivo: Grados de libertad de la t: bájalos y mira aparecer la dependencia de cola que la gaussiana no tiene**
>
> El gráfico muestra $P(V\le q\mid U\le q)$ para colas cada vez más extremas. **Apuesta antes**: con ρ = 0 (variables sin correlación) y ν = 4, ¿la t tiene dependencia de cola positiva o cero? Luego pon ρ = 0, ν = 4 y pulsa «Ver el límite».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-lab-3

**Teorema 8.11** (colas de la gaussiana y de la t). Si $\rho<1$, la cópula gaussiana tiene $\lambda_L=\lambda_U=0$. La cópula t con $\nu$ grados de libertad y $\rho>-1$ tiene

$$
\lambda_L=\lambda_U=2\,t_{\nu+1}\!\left(-\sqrt{\frac{(\nu+1)(1-\rho)}{1+\rho}}\right)>0 .\tag{8.5}
$$

**Demostración · [Teorema 8.11](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-lambda).** Las dos cópulas son intercambiables, así que derivando la diagonal $\frac{d}{dq}C(q,q)=2\,P(V\le q\mid U=q)$. Como $C(q,q)\to0$ cuando $q\to0$, por l'Hôpital $\lambda_L=2\lim_{q\to0}P(V\le q\mid U=q)$ si este límite existe. En términos de $X=\Phi^{-1}(U)$ o $t_\nu^{-1}(U)$, hay que calcular $P(X_2\le x\mid X_1=x)$ con $x\to-\infty$.

El caso gaussiano ($\lambda=0$) está demostrado en el [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html); falta la t.

Se escribe $X_1=Z_1\sqrt{\nu/W}$ y $X_2=\rho X_1+\sqrt{1-\rho^2}\,Z_\perp\sqrt{\nu/W}$, donde $Z_\perp$ es normal independiente de $(Z_1,W)$. La densidad de $W$ dado $X_1=x$ es proporcional a la de $W$ por la de $X_1$ dado $W=w$:

$$
w^{\nu/2-1}e^{-w/2}\cdot\sqrt w\,e^{-x^2w/(2\nu)}=w^{(\nu+1)/2-1}e^{-w(1+x^2/\nu)/2}.
$$

Entonces $W'=W(1+x^2/\nu)$ es $\chi^2_{\nu+1}$ y $\sqrt{\nu/W}=\sqrt{(\nu+x^2)/W'}$. Por tanto

$$
X_2\mid X_1=x\;\overset{d}{=}\;\rho x+\sqrt{\frac{(1-\rho^2)(\nu+x^2)}{\nu+1}}\;T,\qquad T=\frac{Z_\perp}{\sqrt{W'/(\nu+1)}}\sim t_{\nu+1}.
$$

La probabilidad pedida es $t_{\nu+1}\Bigl(x(1-\rho)\big/\sqrt{(1-\rho^2)(\nu+x^2)/(\nu+1)}\Bigr)$. Cuando $x\to-\infty$, $x/\sqrt{\nu+x^2}\to-1$ y el argumento tiende a $-\sqrt{(\nu+1)(1-\rho)/(1+\rho)}$. La cola superior sale por la simetría $X\to-X$. $\blacksquare$

∎

Tres consecuencias. Primera: la gaussiana tiene $\lambda=0$ **aunque $\rho=0{,}99$**; la dependencia se diluye en lo extremo. Segunda: la t tiene $\lambda>0$ aunque $\rho=0$: con $\nu=4$ y $\rho=0$, $\lambda=0{,}0756$, porque el divisor común agranda las dos a la vez. Tercera: $\lambda\to0$ cuando $\nu\to\infty$, que es la gaussiana. La convergencia de la gaussiana a cero es lenta: con $\rho=0{,}5$, $P(V\le q\mid U\le q)$ vale $0{,}244$ con $q=5\,\%$, $0{,}129$ con $q=1\,\%$ y $0{,}054$ con $q=0{,}1\,\%$, mientras la t(4) se queda en $0{,}339$, $0{,}288$ y $0{,}263$.

*Diagrama: **La misma correlación, dos colas.** Las esquinas sombreadas son los eventos «las dos en su 1 % peor o mejor».* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-4))

*Diagrama: **λ de la t.** Cada curva es un número de grados de libertad; la línea discontinua en cero es la gaussiana.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-5))

## Cópulas arquimedianas: Clayton, Gumbel y Frank, su generador y su τ de Kendall

Las elípticas son simétricas: la cola de abajo pesa igual que la de arriba. Muchas dependencias no lo son. Las cópulas **arquimedianas** (*Archimedean copulas*) se construyen con una sola función de una variable.

**Definición 8.12** (cópula arquimediana y generador). Sea $\varphi:(0,1]\to[0,\infty)$ continua, estrictamente decreciente, convexa, con $\varphi(1)=0$ y $\varphi(t)\to\infty$ cuando $t\to0$. La cópula con **generador** (*generator*) $\varphi$ es

$$
C(u,v)=\varphi^{-1}\bigl(\varphi(u)+\varphi(v)\bigr).\tag{8.6}
$$

Que esa fórmula define una cópula en dimensión 2 es el teorema clásico que usa la convexidad. Tres generadores dan las tres familias de referencia:

| familia | $\varphi(t)$ | parámetro |
|---|---|---|
| **Clayton** | $(t^{-\theta}-1)/\theta$ | $\theta>0$ |
| **Gumbel** | $(-\ln t)^\theta$ | $\theta\ge1$ |
| **Frank** | $-\ln\dfrac{e^{-\theta t}-1}{e^{-\theta}-1}$ | $\theta\ne0$ |

Despejando $C$ en [(8.6)](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#eq:rf08-arq) quedan, en orden,

$$
C_{\text{Clayton}}(u,v)=(u^{-\theta}+v^{-\theta}-1)^{-1/\theta},
$$

$$
C_{\text{Gumbel}}(u,v)=\exp\Bigl\{-\bigl[(-\ln u)^\theta+(-\ln v)^\theta\bigr]^{1/\theta}\Bigr\},
$$

$$
C_{\text{Frank}}(u,v)=-\frac1\theta\ln\Bigl(1+\frac{(e^{-\theta u}-1)(e^{-\theta v}-1)}{e^{-\theta}-1}\Bigr).
$$

Gumbel con $\theta=1$ es la independencia; Clayton la alcanza cuando $\theta\to0$. Las tres tienden a $M$ cuando $\theta\to\infty$.

> **Laboratorio interactivo: Generador arquimediano: mueve el parámetro de Clayton y el de Gumbel y mira qué cola se vuelve dependiente en cada una**
>
> Arranca casi en la independencia. **Apuesta antes**: ¿qué θ lleva a 0,5 la dependencia de cola de Clayton abajo, y cuál la de Gumbel arriba? Sube los parámetros, mira en qué esquina se aprieta cada nube y comprueba.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-lab-4

**Proposición 8.13** (colas de las arquimedianas). Clayton tiene $\lambda_L=2^{-1/\theta}$ y $\lambda_U=0$. Gumbel tiene $\lambda_L=0$ y $\lambda_U=2-2^{1/\theta}$. Frank tiene $\lambda_L=\lambda_U=0$.

**Demostración · [Proposición 8.13](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-colas-arq).** **Clayton:** $C(q,q)=(2q^{-\theta}-1)^{-1/\theta}=q\,(2-q^\theta)^{-1/\theta}$, así que $C(q,q)/q\to2^{-1/\theta}$; en la cola de arriba, $C(q,q)$ es derivable en $q=1$ con derivada 2 y $(1-2q+C)/(1-q)\to 2-2=0$. **Gumbel:** $C(q,q)=\exp\{-2^{1/\theta}(-\ln q)\}=q^{2^{1/\theta}}$. Abajo, $C/q=q^{2^{1/\theta}-1}\to0$ si $\theta>1$. Arriba, por l'Hôpital, $\lambda_U=\lim(2-\tfrac{d}{dq}q^{2^{1/\theta}})=2-2^{1/\theta}$. **Frank:** $C(q,q)=\dfrac{\theta q^2}{1-e^{-\theta}}+O(q^3)$, de modo que $C/q\to0$; la cópula de Frank es simétrica respecto del centro, $(U,V)\overset{d}{=}(1-U,1-V)$, así que arriba es igual. $\blacksquare$

∎

Para la τ, la clave es la distribución de la variable $C(U,V)$.

**Teorema 8.14** (τ de una arquimediana (Genest y MacKay)). Si $\varphi$ es derivable en $(0,1)$,

$$
\tau=1+4\int_0^1\frac{\varphi(t)}{\varphi'(t)}\,dt .\tag{8.7}
$$

La idea es calcular $K(t)=P(C(U,V)\le t)$ y usar [Proposición 8.6](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-tau-c).

**Demostración · [Teorema 8.14](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-genest).** Para $t\in(0,1)$ sea $v_t(u)$ la solución de $C(u,v)=t$ cuando $u>t$. Si $u\le t$, entonces $C(u,V)\le u\le t$ siempre; si $u>t$, $C(u,v)\le t$ equivale a $v\le v_t(u)$. Como la derivada $\partial C/\partial u$ es $P(V\le v\mid U=u)$,

$$
K(t)=t+\int_t^1\frac{\partial C}{\partial u}\bigl(u,v_t(u)\bigr)\,du .
$$

Derivando $\varphi(C(u,v))=\varphi(u)+\varphi(v)$ respecto de $u$: $\varphi'(C)\,\partial_uC=\varphi'(u)$. En $(u,v_t(u))$ es $C=t$, luego $\partial_uC=\varphi'(u)/\varphi'(t)$ y la integral es $(\varphi(1)-\varphi(t))/\varphi'(t)=-\varphi(t)/\varphi'(t)$. Así $K(t)=t-\varphi(t)/\varphi'(t)$. Finalmente $E[C(U,V)]=\int_0^1\bigl(1-K(t)\bigr)\,dt=\frac12+\int_0^1\varphi/\varphi'$, y $\tau=4E[C]-1=1+4\int_0^1\varphi/\varphi'$. $\blacksquare$

∎

**Corolario 8.15** (τ de Clayton y de Gumbel). Clayton: $\tau=\theta/(\theta+2)$. Gumbel: $\tau=1-1/\theta$.

**Demostración · [Corolario 8.15](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-tau-arq).** **Clayton:** $\varphi'(t)=-t^{-\theta-1}$, así que $\varphi/\varphi'=-(t-t^{\theta+1})/\theta$ y $\int_0^1=-\frac1\theta\bigl(\frac12-\frac1{\theta+2}\bigr)=-\frac{1}{2(\theta+2)}$. Luego $\tau=1-2/(\theta+2)=\theta/(\theta+2)$. **Gumbel:** $\varphi'(t)=-\theta(-\ln t)^{\theta-1}/t$, así que $\varphi/\varphi'=t\ln t/\theta$ y $\int_0^1 t\ln t\,dt=-\frac14$. Luego $\tau=1-1/\theta$. $\blacksquare$

∎

Para Frank la integral no es elemental: $\tau=1-\frac4\theta\Bigl(1-\frac1\theta\int_0^\theta\frac{t}{e^t-1}\,dt\Bigr)$ (se cita; sale del mismo teorema). Con $\tau=0{,}5$ los parámetros son $\theta=2$ (Clayton, $\lambda_L=0{,}707$), $\theta=2$ (Gumbel, $\lambda_U=0{,}586$), $\theta=5{,}74$ (Frank, sin colas), $\rho=0{,}707$ (gaussiana, sin colas) y la t(4) con el mismo $\rho$, $\lambda=0{,}397$ en las dos colas.

*Diagrama: **La misma τ, cuatro formas.** Fíjate en las esquinas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-6))

## Estimación: método de los momentos con la τ, pseudo verosimilitud e inferencia por marginales

Fausto quiere una cópula para dos índices: el mercado de Estados Unidos y el de Europa, con 1 305 rendimientos semanales de 2000 a 2024 (Fuente: biblioteca de datos de Kenneth R. French). Son datos reales; el resto del caso es simulado. Los índices tienen una τ de Kendall de 0,573 y correlaciones de Pearson 0,797 y de Spearman 0,756. Hay tres caminos.

**Momentos con la τ** (*moment estimator*). Se calcula la τ muestral y se despeja el parámetro: $\hat\rho=\sin(\pi\hat\tau/2)$, $\hat\theta_{\text{Clayton}}=2\hat\tau/(1-\hat\tau)$, $\hat\theta_{\text{Gumbel}}=1/(1-\hat\tau)$. Con $\hat\tau=0{,}573$: $\hat\rho=0{,}783$, $\theta=2{,}685$ (Clayton), $2{,}342$ (Gumbel) y $7{,}252$ (Frank). Es inmediato y no usa marginales, pero solo da un parámetro: la t necesita otro criterio para $\nu$.

**Pseudo verosimilitud** (*maximum pseudo-likelihood*). Se reemplaza cada observación por su rango, dividido por $n+1$ para no tocar el borde:

$$
u_i=\frac{\operatorname{rango}(x_{1i})}{n+1},\quad v_i=\frac{\operatorname{rango}(x_{2i})}{n+1},\qquad\hat\theta=\arg\max_\theta\sum_{i=1}^n\ln c_\theta(u_i,v_i).\tag{8.8}
$$

Esas **pseudo observaciones** (*pseudo-observations*) son una estimación no paramétrica de las marginales. No son independientes entre sí, así que las matrices de errores estándar de la [verosimilitud ordinaria](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html) no valen sin corrección; el estimador sí es consistente.

**Inferencia por marginales** (IFM, *inference functions for margins*). Primero se ajusta una familia a cada marginal, $\hat F_1,\hat F_2$; con $u_i=\hat F_1(x_{1i})$ se maximiza la misma suma. Es eficiente si las marginales están bien, pero un error en ellas se cuela en la cópula.

*Diagrama: **Tres rutas hacia el mismo parámetro.*** ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-8))

> **Laboratorio interactivo: Pseudo observaciones: convierte los rendimientos de dos índices en rangos y compara la nube con las de varias cópulas ajustadas**
>
> Pasa la vista de rendimientos a rangos, y elige la cópula que se simula a la derecha. **Apuesta antes**: ¿cuál de las cuatro tendrá la mayor log-verosimilitud? Mueve después el parámetro a mano y mira caer la verosimilitud.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-lab-5

Ajustando las cinco familias por pseudo verosimilitud, con el **criterio de información de Akaike** (AIC, *Akaike information criterion*), $2k-2\ln\hat L$ ($k$, número de parámetros):

| cópula | parámetro | log-ver. | AIC |
|---|---|---|---|
| t | ρ 0,785; ν 4,26 | 653,3 | −1 302,5 |
| gaussiana | ρ 0,783 | 616,1 | −1 230,2 |
| Gumbel | θ 2,252 | 600,4 | −1 198,7 |
| Frank | θ 7,261 | 563,4 | −1 124,7 |
| Clayton | θ 1,903 | 526,7 | −1 051,4 |

La dependencia de cola que implica cada una, abajo y arriba: t, 0,460 y 0,460; Clayton, 0,695 y 0; Gumbel, 0 y 0,640; gaussiana y Frank, 0 y 0.

La t gana por una diferencia grande de AIC (72 puntos sobre la gaussiana). Sus $4{,}26$ grados de libertad dicen que las colas conjuntas pesan: $\lambda=0{,}46$.

IFM es sensible a las marginales. Con marginales normales (mal ajustadas, porque los rendimientos tienen colas pesadas) la t queda con $\rho=0{,}814$ y $\nu=8{,}3$; con marginales t de Student ($\nu$ cercano a 3,5 y 3,8), $\rho=0{,}786$ y $\nu=4{,}4$. La primera estimación implica una dependencia de cola menor que la que sale sin suponer marginales: unas marginales equivocadas se leen como otra dependencia.

**Observación 8.16** (Una advertencia sobre el tiempo). Sklar y la verosimilitud suponen observaciones independientes entre sí. Los rendimientos tienen rachas de volatilidad ([cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)): se suele estimar a cada serie un modelo **GARCH** (*generalized autoregressive conditional heteroskedasticity*, varianza condicional que depende del pasado) y ajustar la cópula a los residuos estandarizados. Aquí no se hace, así que las cifras mezclan la dependencia de un día con la de los períodos agitados.

*Diagrama: **Ajustar una cópula, de principio a fin.** El paso del filtrado es el de la observación anterior.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-7))

## Bondad de ajuste y elección de la cópula

El AIC ordena candidatas, pero la mejor de una lista mala sigue siendo mala. Hace falta una prueba de **bondad de ajuste** (*goodness of fit*). Una vía es la **transformación de Rosenblatt** (*Rosenblatt transform*): si $(U,V)\sim C$, entonces $E_1=U$ y $E_2=C_{2\mid1}(V\mid U)=\partial C(U,V)/\partial u$ son uniformes **independientes**. Con los datos transformados por la cópula ajustada se mide cuánto se aparta su distribución empírica $D_n$ de la independencia, con la estadística de Cramér-von Mises $S_n=n\int\bigl(D_n(a,b)-ab\bigr)^2\,da\,db$ (Genest, Rémillard y Beaudoin). Como los parámetros se estimaron con los mismos datos, la distribución de $S_n$ no es universal: el valor p sale de un **bootstrap paramétrico** (*parametric bootstrap*): simular muestras de la cópula ajustada, volver a pasar a rangos, reestimar y recalcular $S_n$.

Con 200 réplicas por familia (semilla 2026) sobre los dos índices:

| cópula | $S_n$ | valor crítico 5 % | valor p |
|---|---|---|---|
| t | 0,035 | 0,063 | 0,46 |
| Frank | 0,086 | 0,065 | 0,012 |
| gaussiana | 0,132 | 0,066 | < 0,005 |
| Clayton | 0,237 | 0,069 | < 0,005 |
| Gumbel | 0,273 | 0,071 | < 0,005 |

Solo la t no se rechaza. No significa que sea «la verdadera»: significa que estos datos no permiten distinguirla. Con pocos datos casi todo pasa, y con muchos casi todo se rechaza; por eso, además de la prueba, se mira la cola que importa.

*Diagrama: **La cola que importa.** La **concentración de cola** (*tail concentration function*) es $C(q,q)/q$ abajo y $P(U>q,V>q)/(1-q)$ arriba, empírica y de cada modelo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-9))

En cifras, con $q=5\,\%$ hay 39 semanas con los dos índices en su 5 % peor y 30 con los dos en el mejor. La t espera 35,7 en cada cola; la gaussiana, 31,1; Clayton, 45,4 abajo y 8,7 arriba; Gumbel, 22,2 abajo y 42,5 arriba. Con $q=1\,\%$ se observan 8 y 9 semanas; la independencia daría 0,13, la gaussiana 4,6 y la t 6,5. Ni la gaussiana ni la t llegan a las 8 de abajo, y con tan pocos casos la incertidumbre es grande.

### Práctica (en el navegador): Ajusta con el paquete `copula` de R una cópula gaussiana, una t y una Gumbel a las pseudo observaciones de dos índices

Trabaja en [webR](https://webr.r-wasm.org/latest/), que corre R en el navegador sin instalar ni registrar nada (también sirve R instalado). Los datos son los dos índices del curso, derivados de la biblioteca pública de Kenneth French.

1. Instala el paquete, en la consola de R.

```
install.packages("copula")
```

2. Pega este guion en el editor de webR (o guárdalo como `copulas_indices.R`) y córrelo.

```
# Cap. 8: ajusta tres cópulas a las pseudo observaciones de dos índices (EE. UU. y Europa)
library(copula)

# Fuente: biblioteca de datos de Kenneth R. French (rendimientos semanales 2000-2024)
if (!file.exists("indices.csv"))
  download.file("https://aaramirez.github.io/mate-riesgo-financiero/datos/indices.csv", "indices.csv")
d <- read.csv("indices.csv")
U <- pobs(as.matrix(d[, c("eeuu", "europa")]))   # rangos divididos por n + 1
cat("semanas:", nrow(U), " tau de Kendall:", round(cor(d$eeuu, d$europa, method = "kendall"), 4), "\n")

familias <- list(gaussiana = normalCopula(dim = 2),
                 t = tCopula(dim = 2, df.fixed = FALSE),
                 Gumbel = gumbelCopula(dim = 2))
for (nombre in names(familias)) {
  a <- fitCopula(familias[[nombre]], U, method = "mpl")
  p <- coef(a)
  cop <- a@copula
  cat(sprintf("%-10s parametros: %-18s log-ver: %.2f  AIC: %.1f  lambda (abajo, arriba): %.3f %.3f\n",
              nombre, paste(round(p, 3), collapse = " "), as.numeric(logLik(a)),
              AIC(logLik(a)), lambda(cop)[1], lambda(cop)[2]))
}

png("copulas_indices.png", width = 900, height = 450)
par(mfrow = c(1, 2))
plot(U, pch = 20, cex = .5, xlab = "EE. UU.", ylab = "Europa", main = "pseudo observaciones")
t4 <- fitCopula(familias$t, U, method = "mpl")@copula
set.seed(2026)
plot(rCopula(nrow(U), t4), pch = 20, cex = .5, xlab = "u", ylab = "v", main = "cópula t ajustada (simulada)")
dev.off()
```

**Qué observar:** la salida da log-verosimilitudes de 616,10 (gaussiana), 653,27 (t) y 600,37 (Gumbel), y la t estima 4,257 grados de libertad. Con tan pocos grados de libertad, $\lambda=0{,}46$ en las dos colas: en una semana extrema, el otro índice acompaña casi la mitad de las veces, incluso en el límite. La gaussiana, con casi el mismo $\rho$, pone ese límite en cero. R avisa de que calcula los errores estándar como si $\nu$ fuera fijo: es un aviso, no un error. Cambia `method = "mpl"` por `"itau"` para comparar con los momentos.

## Simular con cópulas: de uniformes dependientes a pérdidas con cualquier marginal (los algoritmos de generación están en Simulación)

El recíproco de Sklar es una receta: simular $(U_1,\dots,U_d)$ de la cópula y aplicar la inversa de cada marginal, $X_j=F_j^{-1}(U_j)$. Los algoritmos para sacar los uniformes están en [Simulación, cap. 5](https://aaramirez.github.io/mate-simulacion/05-vectores-y-dependencia.html); en resumen: gaussiana, Cholesky y $\Phi$; t, además un $\chi^2_\nu$ común y $t_\nu$; Clayton y Frank, la inversa condicional $C_{2\mid1}^{-1}(w\mid u)$; Gumbel, el método de mezcla con una variable estable positiva (Marshall-Olkin).

*Diagrama: **De los uniformes a la cifra.** La dependencia se decide en la caja de la cópula; cada marginal, en la suya.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-diagrama-10))

La mesa de Nieves tiene cuatro factores: acciones, divisa, tasa y volatilidad implícita, con desviaciones diarias de 1,25 %, 0,6 %, 6 puntos básicos y 0,8 puntos. Se simulan con las **mismas marginales normales** y la misma matriz de parámetros, cambiando solo la cópula. La cifra que se compara es el **valor en riesgo** (VaR, *value at risk*), el cuantil de la pérdida ([cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html)). La mesa se revalúa completa ([cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html)).

> **Laboratorio interactivo: Simulación de la cartera: simula con semilla las pérdidas de la mesa con cópula gaussiana y con cópula t y compara el VaR al 99,9 %**
>
> **Apuesta antes**: con la cópula t(4) en lugar de la gaussiana, sin tocar ninguna marginal, ¿cuánto sube el VaR al 99,9 %? Después prueba con ν = 3 y ν = 30.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#08-lab-6

Con un millón de escenarios (semilla 2026):

| cópula | VaR 99 % (M) | VaR 99,9 % (M) |
|---|---|---|
| gaussiana | 0,840 | 1,127 |
| t, $\nu=4$ | 0,880 | 1,291 |

Cambiar la cópula sube el VaR 99 % un 4,8 % y el 99,9 % un 14,6 %. **El cambio crece con el nivel**: es la dependencia de cola. Con otras semillas, el 99,9 % de la t queda entre 1,275 y 1,291, así que la tercera cifra decimal es ruido de simulación. Las marginales, que son el otro origen de colas pesadas, no se tocaron.

El efecto de la cópula no es una propiedad fija: depende de la cartera. En la mesa los factores se compensan en parte (las opciones vendidas pierden cuando sube la volatilidad, que sube al caer las acciones), y por eso el salto es moderado. En una cartera de crédito, donde todos los deudores pierden en la misma dirección, la misma cópula t(4) multiplica el riesgo (lo calcula el [cap. 13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html)). En la agregación de capital entre riesgos ([cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html)) la cópula t también engorda la cola, aunque allí mucho menos; la versión para aseguradoras está en [Teoría del riesgo, cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html).

> **En la práctica.** Los motores de simulación de capital de bancos y aseguradoras separan marginales y dependencia tal como aquí. En R, `copula` y `qrmtools` estiman y simulan cópulas; en Python, `scipy.stats` tiene la t multivariada y `statsmodels` trae un módulo de cópulas. La cópula gaussiana es simple y aparece en muchos modelos de crédito, pero no tiene dependencia de cola (en el extremo, que dos incumplan a la vez se vuelve raro incluso cuando uno ya incumplió): por eso la elección de cópula es una decisión de modelo que se documenta, se prueba y se somete a sensibilidad.

## Ejercicios

**Ejercicio 8.1** ★☆☆. Con las estimaciones de los índices, calcula $\lambda_L$ de la Clayton ($\hat\theta=1{,}903$) y $\lambda_U$ de la Gumbel ($\hat\theta=2{,}252$).

**Pista.** Usa [Proposición 8.13](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-colas-arq).

**Solución.** $\lambda_L=2^{-1/1{,}903}=0{,}695$ y $\lambda_U=2-2^{1/2{,}252}=0{,}640$.

**Ejercicio 8.2** ★☆☆. Con $\hat\tau=0{,}5731$, da los estimadores por momentos de $\rho$ (gaussiana), $\theta$ de Clayton y $\theta$ de Gumbel.

**Pista.** Despeja cada $\tau(\theta)$.

**Solución.** $\rho=\sin(\pi\cdot0{,}5731/2)=0{,}783$; Clayton, $\theta=2\tau/(1-\tau)=2{,}685$; Gumbel, $\theta=1/(1-\tau)=2{,}342$.

**Ejercicio 8.3** ★★☆. Demuestra que $W_3(u_1,u_2,u_3)=\max(u_1+u_2+u_3-2,0)$ no es una cópula calculando el volumen del cubo $[\tfrac12,1]^3$.

**Pista.** El volumen es la suma alternada de $W_3$ en los ocho vértices: signo $+$ con un número par de coordenadas en el extremo inferior.

**Solución.** En los vértices, $W_3$ vale 1 en $(1,1,1)$; $\tfrac12$ en los tres con una coordenada $\tfrac12$; y 0 en los de dos o tres coordenadas $\tfrac12$. El volumen es $1-3\cdot\tfrac12+0-0=-\tfrac12<0$: no es una probabilidad. Por eso no hay contramonotonía de tres variables.

**Ejercicio 8.4** ★★☆. Sea $\hat C(u,v)=u+v-1+C(1-u,1-v)$. Demuestra que es la cópula de $(1-U,1-V)$, con $(U,V)\sim C$, y que $\lambda_U(C)=\lambda_L(\hat C)$.

**Pista.** Calcula $P(1-U\le u,\,1-V\le v)$ por complementos.

**Solución.** $P(1-U\le u,1-V\le v)=P(U\ge1-u,V\ge1-v)=1-(1-u)-(1-v)+C(1-u,1-v)=\hat C(u,v)$ (sin empates, por ser continuas). Luego $\hat C(q,q)/q=(2q-1+C(1-q,1-q))/q$; con $p=1-q$, es $(1-2p+C(p,p))/(1-p)\to\lambda_U(C)$.

**Ejercicio 8.5** ★★☆. Con $\rho=0{,}5$, compara cuántos días de 2 500 (unos diez años) se esperan con las dos variables en su 1 % peor con la gaussiana y con la t(4), usando que $P(V\le0{,}01\mid U\le0{,}01)$ vale $0{,}129$ y $0{,}288$.

**Pista.** Multiplica por 2 500 y por 0,01.

**Solución.** Gaussiana: $2\,500\cdot0{,}01\cdot0{,}129=3{,}2$ días. t(4): $2\,500\cdot0{,}01\cdot0{,}288=7{,}2$ días. Más del doble, con la misma correlación.

**Ejercicio 8.6** ★★☆. Calcula $K(t)=P(C(U,V)\le t)$ para la independencia y comprueba con ella que $\tau=0$.

**Pista.** La independencia tiene generador $\varphi(t)=-\ln t$.

**Solución.** $\varphi'(t)=-1/t$, así que $K(t)=t-\varphi/\varphi'=t-t\ln t$. $E[C]=\int_0^1(1-t+t\ln t)\,dt=1-\tfrac12-\tfrac14=\tfrac14$, y $\tau=4\cdot\tfrac14-1=0$.

**Ejercicio 8.7** ★★★. Demuestra que la ρ de Spearman es $\rho_S=12\int_0^1\!\!\int_0^1 C(u,v)\,du\,dv-3$.

**Pista.** $\rho_S$ es la correlación de $(U,V)$, y $E[UV]=\int\!\!\int P(U>a,V>b)\,da\,db$.

**Solución.** $\operatorname{Var}(U)=1/12$ y $E[U]=1/2$, así que $\rho_S=12E[UV]-3$. Como $UV=\int_0^1\!\int_0^1\mathbf 1\{U>a,V>b\}\,da\,db$, $E[UV]=\int\!\!\int\bigl(1-a-b+C(a,b)\bigr)\,da\,db=\int\!\!\int C$, porque $\int\!\!\int(1-a-b)=0$.

**Ejercicio 8.8** ★★★. Demuestra que para la cópula de Clayton, el inverso de la condicional es $v=\bigl(u^{-\theta}(w^{-\theta/(1+\theta)}-1)+1\bigr)^{-1/\theta}$, y explica cómo se usa para simular.

**Pista.** Deriva $C$ respecto de $u$ y despeja $v$ en $\partial_uC=w$.

**Solución.** $\partial_uC=u^{-\theta-1}\,(u^{-\theta}+v^{-\theta}-1)^{-1/\theta-1}=w$. Entonces $u^{-\theta}+v^{-\theta}-1=(w\,u^{\theta+1})^{-\theta/(1+\theta)}=u^{-\theta}w^{-\theta/(1+\theta)}$, de donde sale la fórmula. Con $U,W$ uniformes independientes, $(U,v(U,W))$ tiene cópula $C$, porque $P(v\le y\mid U=u)=P(W\le\partial_uC(u,y))=\partial_uC(u,y)$.

## Con la IA

### Prompt para la IA: Critica mi elección de cópula

```
Te describo dos variables, sus marginales, la cópula que elegí y por qué. Pregúntame, de a una, lo que falta para saber si la elección se sostiene: qué cola importa, si la dependencia de cola es cero, cómo estimé, qué prueba de bondad usé y qué pasa con otra familia. No inventes cifras.
```

### Prompt para la IA: Otra arquimediana

```
Enséñame la cópula de Joe: su generador, qué cola tiene dependencia y cómo se compara con Gumbel. Pídeme primero que adivine la cola a partir del generador.
```

## La idea clave

El teorema de Sklar separa una conjunta en marginales y cópula, y con marginales continuas la cópula es única y no cambia ante transformaciones crecientes. La gaussiana no tiene dependencia de cola aunque $\rho$ sea alta; la t la tiene aunque $\rho$ sea cero; Clayton la pone abajo, Gumbel arriba y Frank en ninguna parte. La τ no distingue entre ellas, así que la elección se hace con la verosimilitud, una prueba de bondad de ajuste y, sobre todo, mirando la cola que importa. En los índices la t con 4,26 grados de libertad es la única que no se rechaza, y en la mesa sube el VaR 99,9 % de 1,127 a 1,291 M sin tocar ninguna marginal.

*Con una cópula, la dependencia se elige aparte de las marginales, y la cola conjunta depende de esa elección.*

## Pruébate

### Pruébate

- **¿Qué dos piezas separa el teorema de Sklar?**
  Respuesta: Las distribuciones marginales y la cópula, que las enlaza.
- **¿Cuándo es única la cópula?**
  Respuesta: Cuando las marginales son continuas.
- **¿Qué le pasa a la cópula si cambias de unidades o tomas logaritmos?**
  Respuesta: Nada: es invariante ante transformaciones estrictamente crecientes.
- **¿Qué cotas tiene toda cópula bivariada?**
  Respuesta: La contramonotonía $W$ por debajo y la comonotonía $M$ por encima.
- **Con la misma correlación, ¿en qué se distinguen la gaussiana y la t?**
  Respuesta: La t tiene dependencia de cola positiva; la gaussiana, cero.
- **¿Qué aporta IFM y qué arriesga?**
  Respuesta: Eficiencia si las marginales están bien; si no, la cópula se estima sesgada.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es una cópula *vine* y para qué sirve cuando hay muchas variables?
   Pista: busca «pair-copula construction».
2. ¿Qué papel tuvo la cópula gaussiana en la valoración de las **CDO** (*collateralized debt obligation*, obligación de deuda garantizada) antes de 2008?
   Pista: busca «David Li Gaussian copula CDO».
3. ¿Cómo se estima $\lambda_L$ sin suponer ninguna familia?
   Pista: busca «nonparametric tail dependence estimator».
4. ¿Qué es una cópula de supervivencia rotada y cuándo se usa?
   Pista: busca «rotated copula».
5. ¿Qué es una cópula de valores extremos?
   Pista: busca «extreme value copula».

## Para saber más

### Para saber más

- [Cópula (Wikipedia)](https://en.wikipedia.org/wiki/Copula_%28statistics%29) · definición, teorema de Sklar y familias, en inglés
- [Embrechts, McNeil y Straumann: Correlation and dependence in risk management](https://people.math.ethz.ch/~embrecht/ftp/pitfalls.pdf) · las trampas de la correlación y el papel de las cópulas
- [Genest, Rémillard y Beaudoin: Goodness-of-fit tests for copulas](https://doi.org/10.1016/j.insmatheco.2007.10.005) · la revisión de las pruebas de bondad de ajuste
- [Yan: Enjoy the Joy of Copulas](https://www.jstatsoft.org/article/view/v021i04) · el paquete copula de R, por su autor
- [Kojadinovic y Yan: el paquete copula](https://www.jstatsoft.org/article/view/v034i09) · modelar distribuciones multivariantes con marginales continuas en R
- [SciPy: multivariate_t](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.multivariate_t.html) · la t multivariada en Python
