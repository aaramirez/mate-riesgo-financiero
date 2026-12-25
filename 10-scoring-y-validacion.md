---
titulo: "Scoring de crédito: regresión logística, discriminación, calibración y estabilidad"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 10 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Scoring de crédito: regresión logística, discriminación, calibración y estabilidad

*Banco Ejemplo aprueba créditos de consumo con una tarjeta de puntos. El modelo ordena bien en la muestra de prueba, con un Gini de 0,48, pero en los últimos seis meses predice un 5,9 % de malos y aparecen un 4,4 %, y los solicitantes ya no se parecen a los de antes. El capítulo construye la tarjeta, del peso de la evidencia a los puntos, y la somete a tres pruebas distintas: si ordena, si acierta el nivel y si la población sigue siendo la misma.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html.

El material de Matemática está en proceso de curado: puede tener errores.

Cada vez que alguien pide un préstamo de consumo, un programa lee unos pocos datos y contesta en segundos. Detrás hay un **modelo de puntuación** o ***scoring*** (*credit scoring*): una función que convierte las características del solicitante en una **probabilidad de incumplimiento**, PD (*probability of default*), y esa PD en puntos. La PD de una empresa que ya está en la cartera y su uso en la pérdida esperada son el tema del [cap. 9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html); aquí se estima la de una persona que todavía no es cliente y se comprueba que la estimación sirva.

**Observación 10.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Fausto Arismendi** es su director de riesgos. La tabla `rf.solicitudes()` guarda 12 000 créditos de consumo de 24 meses (datos simulados): edad, ingreso mensual en dólares, antigüedad en el empleo, **uso** de la línea de crédito en por ciento, número de **moras** previas y si el crédito resultó **malo** (no se pagó). El modelo se ajusta con los meses 1 a 12, se prueba con los meses 13 a 18 y se vigila en los meses 19 a 24.

> **Imagínalo así.** Un médico que estima el riesgo de infarto con la edad, la presión y el colesterol. Se le pueden pedir tres cosas distintas: que ponga a los pacientes en el orden correcto, que cuando diga «10 %» le pase a 10 de cada 100, y que su regla siga valiendo cuando cambian los pacientes que llegan al consultorio. Puede cumplir una y fallar las otras.

*Diagrama: **De la solicitud a la tarjeta de puntos.** Se ajusta con una ventana, se prueba en otra posterior con tres preguntas, se fija el punto de corte y se vuelve a mirar cada mes. En el diagrama, WoE (*weight of evidence*, peso de la evidencia) e IV (*information value*, valor de información) resumen cada variable; AUC (*area under the curve*, área bajo la curva) mide esa área bajo la curva ROC (*receiver operating characteristic*), que cruza la TPR (*true positive rate*, fracción de verdaderos positivos) con la FPR (*false positive rate*, fracción de falsos positivos); el Gini sale del AUC, y están además el KS (*Kolmogorov-Smirnov*, estadístico de Kolmogórov-Smirnov) y el PSI (*population stability index*, índice de estabilidad de la población).* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-1))

## Variables en tramos, peso de la evidencia (WoE) y valor de información (IV)

Las tarjetas de puntos clásicas no meten la variable continua tal cual: la cortan en **tramos** (*bins*) y asignan a cada tramo un número. Así la relación puede no ser lineal, los valores extremos no arrastran el ajuste y la tabla se explica a un cliente. El número que resume cada tramo es el **peso de la evidencia** (*weight of evidence*, WoE).

**Definición 10.2** (peso de la evidencia y valor de información). Sea una variable cortada en tramos $j=1,\dots,k$. Sean $g_j$ y $b_j$ los buenos y los malos del tramo, $G=\sum_j g_j$ y $B=\sum_j b_j$. El WoE del tramo y el **valor de información** (*information value*, IV) de la variable son

$$
w_j=\ln\frac{g_j/G}{b_j/B},\qquad \mathrm{IV}=\sum_{j=1}^k\Bigl(\frac{g_j}{G}-\frac{b_j}{B}\Bigr)w_j .\tag{10.1}
$$

Un WoE positivo dice que el tramo tiene menos malos que el promedio; uno negativo, más. Como $w_j=\ln(g_j/b_j)-\ln(G/B)$, es la diferencia entre el logaritmo de la razón buenos a malos del tramo y el de toda la muestra. (Algunos textos usan la razón invertida; cambia el signo.)

> **Laboratorio interactivo: Tramos y WoE: mueve los cortes de una variable continua y mira el WoE de cada tramo y el IV total**
>
> **Apuesta antes**: ¿qué variable separa mejor a buenos y malos, el uso de la línea o el ingreso? Arranca con el uso y cuatro tramos cortados en 20, 40 y 60 %. Cambia los cortes, la variable y el número de tramos. Luego mira qué hace el IV cuando agregas un corte sin mover los demás.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-lab-1

*Diagrama: **El WoE del uso de la línea** con cortes en 20, 40 y 60 %. Más uso, más riesgo, y la relación baja de forma pareja: es la señal de que los tramos tienen sentido.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-2))

**Proposición 10.3** (el IV no es negativo y no baja al partir un tramo). Con $g_j,b_j>0$ se tiene $\mathrm{IV}\ge0$, con igualdad solo si $g_j/G=b_j/B$ en todos los tramos. Además, si un tramo se parte en dos, el IV no disminuye.

**Demostración · [Proposición 10.3](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-iv).** Sean $p_j=g_j/G$ y $q_j=b_j/B$, dos distribuciones sobre los tramos. Cada sumando es $(p_j-q_j)\ln(p_j/q_j)$, y $(x-y)\ln(x/y)\ge0$ para $x,y>0$ porque $x-y$ y $\ln(x/y)$ tienen el mismo signo; vale 0 solo si $x=y$. Para la segunda parte, escribe $\mathrm{IV}=\sum p_j\ln(p_j/q_j)+\sum q_j\ln(q_j/p_j)$. La **desigualdad de la suma logarítmica** (*log sum inequality*) dice que, para $a_1,a_2,c_1,c_2>0$, $a_1\ln\frac{a_1}{c_1}+a_2\ln\frac{a_2}{c_2}\ge(a_1+a_2)\ln\frac{a_1+a_2}{c_1+c_2}$: es la convexidad de $x\ln x$ aplicada a los puntos $a_i/c_i$ con pesos $c_i/(c_1+c_2)$. Aplicada con $(a,c)=(p,q)$ y con $(q,p)$, el tramo partido aporta al menos lo que aportaba junto. $\blacksquare$

∎

Por eso un IV alto con muchos tramos en la muestra de ajuste no prueba nada: partir más siempre lo sube, aunque sea ruido. En este caso, el uso tiene IV 0,166 con un corte en 40, 0,241 con tres y 0,273 con cinco. Como regla de oficio de la industria, sin base teórica, un IV menor que 0,02 no aporta, entre 0,1 y 0,3 es medio y mayor que 0,3 es fuerte.

**Proposición 10.4** (una regresión sobre el WoE). Si la única variable del modelo logístico es el WoE del tramo, $\operatorname{logit}P(\text{malo})=\beta_0+\beta_1w$, y hay al menos dos WoE distintos, la estimación de máxima verosimilitud es $\hat\beta_0=\ln(B/G)$ y $\hat\beta_1=-1$.

**Demostración · [Proposición 10.4](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-woe-logit).** La verosimilitud depende de $\beta$ a través de la probabilidad $\pi_j$ de cada tramo. Sin restricciones, cada $\pi_j$ que maximiza $b_j\ln\pi_j+g_j\ln(1-\pi_j)$ es la tasa observada $b_j/(g_j+b_j)$, es decir, $\operatorname{logit}\pi_j=\ln(b_j/g_j)=\ln(B/G)-w_j$. Esos valores los alcanza la recta con $\beta_0=\ln(B/G)$ y $\beta_1=-1$. Alcanza el máximo sin restricciones, así que es el máximo, y es único porque con dos WoE distintos la recta está determinada. $\blacksquare$

∎

Por eso se dice que el WoE «ya viene en escala logit»: con varias variables en WoE, los coeficientes se desvían de −1, sobre todo cuando unas repiten la información de otras.

## La regresión logística para la PD y la escala de puntos de la tarjeta (la teoría del modelo está en Modelos lineales)

El modelo que usa el banco es la **regresión logística** (*logistic regression*):

$$
\mathrm{PD}(x)=\frac1{1+e^{-\eta(x)}},\qquad\eta(x)=\beta_0+\beta^\top x .\tag{10.2}
$$

Su estimación por máxima verosimilitud, sus errores estándar y sus pruebas están en [Modelos lineales](https://aaramirez.github.io/mate-modelos-lineales/11-regresion-logistica-y-glm.html). El banco ajusta aquí las variables en forma continua, sin tramos: $\ln(\text{ingreso}/1\,200)$, la antigüedad truncada en 15 años, el uso menos 40, las moras y la edad menos 40. Con los 6 073 créditos de los meses 1 a 12, de los que 220 (3,62 %) fueron malos:

| término | coeficiente | error estándar |
|---|---|---|
| constante | −3,3282 | 0,125 |
| $\ln(\text{ingreso}/1\,200)$ | −0,8347 | 0,141 |
| antigüedad (hasta 15 años) | −0,1082 | 0,019 |
| uso − 40 | 0,0222 | 0,0035 |
| moras | 0,5979 | 0,083 |
| edad − 40 | −0,0099 | 0,0058 |

Cada mora multiplica las **odds** de ser malo (razón $\mathrm{PD}/(1-\mathrm{PD})$) por $e^{0{,}5979}=1{,}818$; diez puntos más de uso, por 1,249; el doble de ingreso, por $2^{-0{,}8347}=0{,}561$. La edad aporta poco (valor p 0,089).

**Proposición 10.5** (el modelo acierta la media de entrenamiento). Con constante en el modelo, la PD media de los datos de ajuste es igual a la tasa de malos observada en ellos.

**Demostración · [Proposición 10.5](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-media).** La derivada de la log-verosimilitud respecto de $\beta_0$ es $\sum_i(y_i-\mathrm{PD}_i)$, y se anula en el máximo. $\blacksquare$

∎

Aquí las dos valen 3,6226 %. Ese acierto no dice nada de otra muestra, y es lo que habrá que medir.

### De la PD a los puntos

Un analista no quiere leer un 1,84 %. La **tarjeta de puntos** (*scorecard*) reescribe el logit en una escala lineal en el logaritmo de las odds de ser **bueno**. Se elige una convención con dos números: aquí, 600 puntos a 50 buenos por cada malo y **PDO** (*points to double the odds*, puntos que duplican las odds) igual a 20.

**Proposición 10.6** (la escala de puntos). Sean $\text{odds}_b=(1-\mathrm{PD})/\mathrm{PD}=e^{-\eta}$ y $S=O+F\ln\text{odds}_b$, con $F=\mathrm{PDO}/\ln2$ y $O=S_0-F\ln o_0$, donde $S_0$ puntos corresponden a las odds $o_0$. Entonces (a) $S=S_0$ si $\text{odds}_b=o_0$; (b) duplicar las odds suma exactamente PDO puntos; (c) $S=(O-F\beta_0)-\sum_kF\beta_kx_k$: cada variable aporta sus puntos por separado.

**Demostración · [Proposición 10.6](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-puntos).** (a) $S=S_0-F\ln o_0+F\ln o_0=S_0$. (b) $S(2\,\text{odds}_b)-S(\text{odds}_b)=F\ln2=\mathrm{PDO}$. (c) $\ln\text{odds}_b=-\eta=-\beta_0-\sum_k\beta_kx_k$; se multiplica por $F$ y se suma $O$. $\blacksquare$

∎

Con $\mathrm{PDO}=20$, $S_0=600$ y $o_0=50$: $F=28{,}854$ y $O=487{,}12$.

*Diagrama: **Puntos y PD.** Los saltos iguales de puntos multiplican las odds por un factor fijo, así que la PD baja cada vez más despacio en puntos porcentuales.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-3))

**Ejemplo 10.7** (dos solicitantes). **Solicitante A**: ingreso 1 200, 6 años de antigüedad, uso 40 %, sin moras, 40 años. $\eta=-3{,}3282-0{,}1082\cdot6=-3{,}977$, PD 1,84 % y $S=601{,}9$ puntos. **Solicitante B**: ingreso 800, 1 año, uso 80 %, 2 moras, 28 años. $\eta=-0{,}894$, PD 29,0 % y $S=512{,}9$. Respecto de la base de 583,15 puntos ($O-F\beta_0$), B pierde 34,5 por las moras, 25,6 por el uso, 9,8 por el ingreso y 3,4 por la edad, y gana 3,1 por la antigüedad.

En la muestra de prueba la mediana es 593 puntos; el 10 % más bajo tiene menos de 559 y el más alto, más de 628.

## Discriminación: la curva ROC, el AUC como probabilidad de ordenar bien un par y el Gini

**Discriminar** es ordenar: que los malos tengan PD más alta que los buenos. No importa todavía el valor de la PD. Con un **umbral** $u$, se rechaza si la puntuación $s$ (aquí la PD) supera $u$.

**Definición 10.8** (TPR, FPR y curva ROC). Sean $S_1$ la puntuación de un malo tomado al azar y $S_0$ la de un bueno. La **TPR** (*true positive rate*, fracción de verdaderos positivos) es $\mathrm{TPR}(u)=P(S_1>u)$ y la **FPR** (*false positive rate*, fracción de falsos positivos), $\mathrm{FPR}(u)=P(S_0>u)$. La **curva ROC** (*receiver operating characteristic*, característica operativa del receptor) une los puntos $(\mathrm{FPR}(u),\mathrm{TPR}(u))$ al variar $u$. El **AUC** es el área bajo ella y el **Gini** es $2\,\mathrm{AUC}-1$.

> **Laboratorio interactivo: Curva ROC: mueve el umbral sobre las distribuciones de buenos y malos y mira recorrerse la curva y el área bajo ella**
>
> Con los 2 994 créditos de la muestra de prueba. **Apuesta antes**: para atrapar 8 de cada 10 malos, ¿qué fracción de los buenos hay que rechazar? Baja el umbral poco a poco y mira qué par de fracciones deja cada uno.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-lab-2

*Diagrama: **Cuatro casillas.** El umbral parte cada distribución en dos. Los pedazos que quedan del lado equivocado son los dos errores, y no se pueden reducir los dos a la vez moviéndolo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-4))

**Teorema 10.9** (el AUC es la probabilidad de ordenar bien un par). Sean $S_1$ y $S_0$ independientes. La curva ROC, completada con segmentos entre sus puntos consecutivos, tiene área

$$
\mathrm{AUC}=P(S_1>S_0)+\tfrac12P(S_1=S_0).\tag{10.3}
$$

**Demostración · [Teorema 10.9](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-auc).** Caso finito (todo conjunto de puntuaciones observadas lo es): sean $s_1<\dots<s_m$ los valores posibles. Al bajar el umbral de justo por encima de $s_i$ a justo por debajo, la FPR sube en $f_i=P(S_0=s_i)$ y la TPR en $t_i=P(S_1=s_i)$, desde $P(S_1>s_i)$. El segmento entre esos dos puntos encierra un trapecio de base $f_i$ y alturas $P(S_1>s_i)$ y $P(S_1>s_i)+t_i$, de área $f_i\bigl[P(S_1>s_i)+\tfrac12t_i\bigr]$. Sumando en $i$,

$$
\mathrm{AUC}=\sum_iP(S_0=s_i)P(S_1>s_i)+\tfrac12\sum_iP(S_0=s_i)P(S_1=s_i),
$$

y por independencia son $P(S_1>S_0)+\tfrac12P(S_1=S_0)$. Si $S_0$ tiene densidad $f_0$ y $S_1$ también es continua, $\mathrm{AUC}=\int\mathrm{TPR}(u)\,f_0(u)\,du=\int P(S_1>u)f_0(u)\,du=P(S_1>S_0)$. $\blacksquare$

∎

**Corolario 10.10** (el AUC solo ve el orden). Si $h$ es estrictamente creciente, $h(S)$ tiene la misma curva ROC, el mismo AUC, Gini y KS que $S$.

**Demostración · [Corolario 10.10](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-invariante).** $h(S_1)>h(S_0)$ si y solo si $S_1>S_0$, y el conjunto de pares $(\mathrm{FPR},\mathrm{TPR})$ es el mismo con los umbrales $h(u)$. $\blacksquare$

∎

Pasar de PD a puntos ($S$ decrece con la PD, así que se cambia el sentido del rechazo) no cambia el AUC. Tampoco sumar una constante al logit, que es justo lo que cambia el nivel de las PD: [Corolario 10.10](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-invariante) dice que la discriminación **no puede** detectar un modelo que acierta el orden y falla el nivel.

> **Laboratorio interactivo: AUC como probabilidad: toma pares al azar de un bueno y un malo y mira la fracción bien ordenada converger al AUC**
>
> **Apuesta antes**: ¿cuántos pares hay que sortear para que la fracción bien ordenada quede a menos de 0,01 del AUC de la muestra, 19 de cada 20 veces? Sortea de a uno al principio y después de a mil. Cambia la semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-lab-3

En una muestra, el AUC es el **estadístico de Mann-Whitney** dividido por el número de pares.

**Proposición 10.11** (el AUC por rangos). Si $R_1$ es la suma de los rangos de los $n_1$ malos (rango 1 la PD más baja, promediando empates) y hay $n_0$ buenos,

$$
\widehat{\mathrm{AUC}}=\frac{R_1-n_1(n_1+1)/2}{n_1n_0}.\tag{10.4}
$$

**Demostración · [Proposición 10.11](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-rangos).** Cada malo de rango $r$ tiene por debajo $r-1$ observaciones (con empates, medias). De ellas, las que son malos suman, entre todos los malos, $n_1(n_1-1)/2$ pares. Entonces $\sum(r-1)-n_1(n_1-1)/2=R_1-n_1(n_1+1)/2$ cuenta los pares malo-bueno bien ordenados, con medio por empate, y se divide por $n_1n_0$. $\blacksquare$

∎

Con $n_1=98$ y $n_0=2\,896$ hay 283 808 pares, pero la información la limitan los 98 malos. El error estándar de Hanley y McNeil (1982), una aproximación, da 0,029 para el AUC de prueba: entre 0,68 y 0,80 es compatible con los datos.

*Diagrama: **Dos curvas del mismo modelo.** En prueba el AUC es 0,740 (Gini 0,479); en los meses 19 a 24, 0,691 (Gini 0,381). En entrenamiento era 0,745.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-5))

| muestra | créditos | malos | tasa | AUC | Gini | KS |
|---|---|---|---|---|---|---|
| entrenamiento (1-12) | 6 073 | 220 | 3,62 % | 0,7446 | 0,4893 | 0,3879 |
| prueba (13-18) | 2 994 | 98 | 3,27 % | 0,7396 | 0,4791 | 0,3891 |
| nueva (19-24) | 2 933 | 129 | 4,40 % | 0,6907 | 0,3814 | 0,2848 |

¿Se gastó el modelo? Las tablas son simuladas, así que se puede preguntar al generador: la PD **verdadera** de cada crédito (el logit con que se crearon los datos) obtiene AUC 0,749 en la muestra de prueba y 0,693 en la nueva. La caída del Gini está en la población, no en los coeficientes: ni el modelo perfecto ordena mejor a estos solicitantes.

## El estadístico de Kolmogórov-Smirnov y la curva CAP

El **KS** (*Kolmogorov-Smirnov statistic*, estadístico de Kolmogórov-Smirnov) es la mayor separación entre las distribuciones acumuladas de buenos y malos:

$$
\mathrm{KS}=\max_u\bigl|F_0(u)-F_1(u)\bigr|=\max_u\bigl|\mathrm{TPR}(u)-\mathrm{FPR}(u)\bigr| .\tag{10.5}
$$

La igualdad sale de $F_k(u)=1-P(S_k>u)$. Es la mayor distancia vertical entre la curva ROC y la diagonal. En la muestra de prueba vale 0,389, en una PD de 3,93 %, donde se atrapa el 68,4 % de los malos con el 29,5 % de los buenos. Es un solo punto de la curva; el AUC los resume todos.

La **curva CAP** (*cumulative accuracy profile*) ordena a los solicitantes del peor al mejor y dibuja qué fracción de los malos hay en la primera fracción $x$ de solicitantes. El **índice de precisión** (*accuracy ratio*, AR) es el área entre la CAP y la diagonal dividida por la de un modelo perfecto.

**Teorema 10.12** (el AR es el Gini). Si $\pi$ es la fracción de malos, con la CAP trazada a tramos rectos, $\mathrm{AR}=2\,\mathrm{AUC}-1$.

**Demostración · [Teorema 10.12](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-ar).** A umbral $u$, la fracción rechazada es $x=\pi\,\mathrm{TPR}+(1-\pi)\,\mathrm{FPR}$ y la de malos capturados $y=\mathrm{TPR}$. El área bajo la CAP es $\int y\,dx=\pi\int\mathrm{TPR}\,d\mathrm{TPR}+(1-\pi)\int\mathrm{TPR}\,d\mathrm{FPR}=\frac\pi2+(1-\pi)\,\mathrm{AUC}$, porque la regla del trapecio es exacta en segmentos. El modelo perfecto captura todos los malos en la primera fracción $\pi$: su área es $1-\pi/2$. Entonces

$$
\mathrm{AR}=\frac{\pi/2+(1-\pi)\mathrm{AUC}-1/2}{(1-\pi/2)-1/2}=\frac{(1-\pi)(\mathrm{AUC}-1/2)}{(1-\pi)/2}=2\,\mathrm{AUC}-1.\qquad\blacksquare
$$

∎

*Diagrama: **KS y CAP.** A la izquierda, dónde se separan más las dos acumuladas. A la derecha, el 20 % de peor PD contiene el 51 % de los malos de la muestra de prueba.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-6))

**Proposición 10.13** (KS y AUC se acotan). Siempre $\mathrm{AUC}\le1-\frac12(1-\mathrm{KS})^2$. Si además la curva ROC es cóncava, $\mathrm{AUC}\ge\frac{1+\mathrm{KS}}2$, es decir, $\mathrm{Gini}\ge\mathrm{KS}$.

**Demostración · [Proposición 10.13](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-cotas).** Por [(10.5)](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#eq:rf10-ks), la curva está bajo $y=\min(1,x+\mathrm{KS})$; el área bajo esa poligonal es 1 menos el triángulo de lado $1-\mathrm{KS}$. Si es cóncava y pasa por $(f,f+\mathrm{KS})$, queda sobre los segmentos de $(0,0)$ a ese punto y de él a $(1,1)$, cuya área es $\frac12f(f+\mathrm{KS})+\frac12(1-f)(f+\mathrm{KS}+1)=\frac{1+\mathrm{KS}}2$. $\blacksquare$

∎

Con $\mathrm{KS}=0{,}389$ las cotas son 0,695 y 0,813, y el AUC (0,740) está entre ellas. Una curva ROC cóncava es la de una PD bien ordenada: su pendiente en cada punto es la razón de densidades de malos a buenos, que debe bajar al subir en la curva.

### Práctica (en la terminal): Ajusta una regresión logística sobre los créditos alemanes de la Universidad de California en Irvine y mide AUC, Gini, KS y PSI

Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El conjunto *German Credit* tiene 1 000 solicitudes de un banco alemán, con 30 % marcadas como malas; el programa lo baja del repositorio de la **UCI** (Universidad de California en Irvine), sin registro.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
```

1. Guarda este programa como `german_credit.py`.

```
"""Cap. 10: tarjeta de puntos con German Credit (UCI). Uso: python german_credit.py"""
import io
import urllib.request
import zipfile
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import stats

URL = "https://archive.ics.uci.edu/static/public/144/statlog+german+credit+data.zip"
COLS = ["cuenta", "plazo", "historial", "destino", "monto", "ahorro", "empleo", "cuota", "estado_sexo", "garante",
        "residencia", "propiedad", "edad", "otras_cuotas", "vivienda", "creditos", "trabajo", "dependientes", "telefono", "extranjero", "clase"]

archivo = Path("german.data")
if not archivo.exists():
    pedido = urllib.request.Request(URL, headers={"User-Agent": "curso-riesgo"})
    with zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(pedido, timeout=60).read())) as z:
        archivo.write_bytes(z.read("german.data"))
d = pd.read_csv(archivo, sep=r"\s+", header=None, names=COLS)
d["malo"] = (d.clase == 2).astype(int)          # 1 = bueno, 2 = malo

# variables elegidas (sin sexo ni nacionalidad: no deberían decidir un crédito)
CATEGORICAS = ["cuenta", "historial", "destino", "ahorro", "empleo", "propiedad", "otras_cuotas", "vivienda"]
NUMERICAS = ["plazo", "monto", "cuota", "edad"]
VARIABLES = CATEGORICAS + NUMERICAS

orden = np.random.default_rng(2026).permutation(len(d))
tr, te = d.iloc[orden[:700]], d.iloc[orden[700:]]

def ajusta(variables, datos):
    terminos = [f"C({v})" if v in CATEGORICAS else v for v in variables]
    return smf.logit("malo ~ " + " + ".join(terminos), data=datos).fit(disp=0)

def auc(y, q):
    r = stats.rankdata(q)
    n1 = y.sum()
    return (r[y == 1].sum() - n1 * (n1 + 1) / 2) / n1 / (len(y) - n1)

def resumen(y, q, nombre):
    a = auc(y.to_numpy(), q.to_numpy())
    k = stats.ks_2samp(q[y == 1], q[y == 0]).statistic
    print(f"{nombre:14s} n={len(y)}  malos={y.mean():.1%}  AUC={a:.3f}  Gini={2 * a - 1:.3f}  KS={k:.3f}")

modelo = ajusta(VARIABLES, tr)
p_tr, p_te = modelo.predict(tr), modelo.predict(te)
resumen(tr.malo, p_tr, "entrenamiento")
resumen(te.malo, p_te, "prueba")

# cuánto pesa cada variable: caída de 2 log-verosimilitud al quitarla (LR y valor p)
print("\nvariable        LR     gl   valor p")
filas = []
for v in VARIABLES:
    sin = ajusta([u for u in VARIABLES if u != v], tr)
    lr = 2 * (modelo.llf - sin.llf)
    gl = modelo.df_model - sin.df_model
    filas.append((lr, int(gl), v))
for lr, gl, v in sorted(filas, reverse=True):
    print(f"{v:13s} {lr:6.1f} {gl:5d}   {stats.chi2.sf(lr, gl):.2g}")

# PSI de la puntuación entre la primera y la segunda mitad del archivo (deciles de la primera)
p = modelo.predict(d)
cortes = np.quantile(p[:500], np.arange(0.1, 1, 0.1))
q = [np.bincount(np.searchsorted(cortes, p[i:i + 500]), minlength=10) / 500 for i in (0, 500)]
psi = ((q[1] - q[0]) * np.log(q[1] / q[0])).sum()
print(f"\nPSI entre las dos mitades: {psi:.4f}")

plt.hist([p_te[te.malo == 0], p_te[te.malo == 1]], bins=20, density=True, label=["buenos", "malos"])
plt.xlabel("PD estimada (muestra de prueba)")
plt.ylabel("densidad")
plt.legend()
plt.savefig("german.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python german_credit.py

# macOS y Linux
python3 german_credit.py
```

**Qué observar:** en entrenamiento, AUC 0,826, Gini 0,653 y KS 0,523; en prueba, 0,786, 0,572 y 0,494. El Gini cae 0,08 fuera de muestra: con 700 créditos y unas 30 columnas, parte de lo aprendido era ruido. La variable que más pesa es el estado de la cuenta corriente (**LR**, *likelihood ratio* o razón de verosimilitudes, de 44,3 con 3 grados de libertad), seguida del destino del crédito y del historial; la edad casi no aporta. El PSI entre mitades da 0,072: bajo el umbral usual de 0,10, aunque con 500 por mitad ya se esperan unos 0,036 sin ningún cambio (lo verás en la sección de estabilidad). La documentación del conjunto pide cobrar 5 veces más aprobar un malo que rechazar un bueno, que es el tema del punto de corte.

## Calibración: de la puntuación a la PD, la prueba binomial por grado, Hosmer-Lemeshow y la calibración al ciclo

**Calibrar** es que la PD sea la frecuencia: de 100 créditos con PD 5 %, que unos 5 salgan malos. La prueba más usada agrupa los créditos en **grados** (*rating grades*) y compara, en cada uno, los malos observados $D_g$ con $n_g\,\mathrm{PD}_g$.

**Definición 10.14** (prueba binomial por grado). Bajo $H_0$: «los $n_g$ créditos del grado incumplen de forma independiente con probabilidad $\mathrm{PD}_g$», $D_g\sim\text{Binomial}(n_g,\mathrm{PD}_g)$. El **valor p** bilateral es la probabilidad bajo $H_0$ de los resultados no más probables que el observado.

> **Laboratorio interactivo: Calibración: desplaza todas las PD del modelo y mira que el AUC no cambia y la prueba binomial por grado sí**
>
> Con la muestra de prueba y cinco grados de PD. Multiplica las odds de todas las PD por un factor. **Apuesta antes**: con un factor de 1,5, ¿cuántos de los 5 grados rechaza la prueba al 5 %?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-lab-4

Para todos los grados a la vez, **Hosmer-Lemeshow** (*Hosmer-Lemeshow test*) suma cuadrados estandarizados:

$$
H=\sum_{g=1}^{G}\frac{(O_g-n_g\bar p_g)^2}{n_g\bar p_g(1-\bar p_g)} .\tag{10.6}
$$

**Proposición 10.15** (la referencia de Hosmer-Lemeshow en datos nuevos). Si las PD se fijaron sin ver los datos, los créditos son independientes y $n_g\bar p_g$ es grande, $H$ es aproximadamente $\chi^2_G$.

**Demostración · [Proposición 10.15](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-hl-chi).** Con PD distintas dentro del grado, $O_g$ es suma de Bernoulli independientes; con los $p_i$ cercanos entre sí su varianza es cercana a $n_g\bar p_g(1-\bar p_g)$. Por el teorema central del límite, cada $Z_g=(O_g-n_g\bar p_g)/\sqrt{n_g\bar p_g(1-\bar p_g)}$ es aproximadamente $N(0,1)$, y los grupos son independientes. $H=\sum Z_g^2$ es aproximadamente $\chi^2_G$. $\blacksquare$

∎

Sobre los mismos datos con que se ajustó, el modelo ya se pegó a ellos, y la referencia usual es $\chi^2_{G-2}$. En los dos casos la independencia es un supuesto fuerte: un año malo hace incumplir juntos, y la prueba binomial rechaza demasiado. Ese factor común es el tema del [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html).

*Diagrama: **Por decil de PD.** En prueba los puntos caen cerca de la diagonal ($H=8{,}5$, valor p 0,58). En la población nueva, el decil de más riesgo queda muy por debajo ($H=20{,}8$, valor p 0,023).* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-7))

En la muestra de prueba el banco predice 3,63 % y observa 3,27 %: no hay rechazo en ningún decil ni en el total (valor p 0,33). En los meses 19 a 24 predice 5,94 % y observa 4,40 %: el total se rechaza (valor p 0,0003) y el grado más alto, de 8 % o más, esperaba 91 malos y tuvo 56 (valor p 0,00004).

¿De dónde sale el exceso? El generador, otra vez, sirve de árbitro: la PD verdadera media de esa población es 5,45 %, no 5,94. Una parte del desajuste es del modelo, que extrapola coeficientes estimados con 220 malos a solicitantes distintos, y otra es azar: el 4,40 % observado está 2,6 desviaciones por debajo de lo que predice incluso la PD verdadera. Con datos reales no habría árbitro, y la prueba sola no distingue las dos causas.

### Calibración al ciclo

Un modelo ajustado en una época puede ordenar bien y errar el nivel en otra. La cura usual mueve la constante sin tocar las pendientes: $\operatorname{logit}\mathrm{PD}'=\operatorname{logit}\mathrm{PD}+\delta$, con $\delta$ elegido para que la PD media coincida con la **tendencia central** (*central tendency*) que se quiere: la tasa reciente, o el promedio de un ciclo completo (*through the cycle*), como pide el enfoque **IRB** (*internal ratings-based*, basado en calificaciones internas) de Basilea ([cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)). Por [Corolario 10.10](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-invariante), esto no altera AUC, Gini ni KS. Para que los meses 19 a 24 cierren en 4,40 % hace falta $\delta=-0{,}332$ (las odds por 0,718); para que la prueba cierre en 3,27 %, $\delta=-0{,}111$.

## Estabilidad: el índice de estabilidad de la población (PSI) y su relación con la divergencia de Kullback-Leibler

La discriminación y la calibración necesitan saber quién pagó, y eso tarda meses. La **estabilidad** se mide el mismo día: ¿se parecen los solicitantes de hoy a los del ajuste?

**Definición 10.16** (índice de estabilidad de la población). Sean $p_j$ la fracción de la población de referencia en la clase $j$ y $q_j$ la de la población actual, $j=1,\dots,k$, todas positivas. El **PSI** (*population stability index*, índice de estabilidad de la población) es

$$
\mathrm{PSI}=\sum_{j=1}^k(q_j-p_j)\ln\frac{q_j}{p_j}.\tag{10.7}
$$

Las clases son, casi siempre, los deciles de puntuación de la muestra de ajuste, así que $p_j\approx0{,}1$. La regla de oficio, sin base teórica, es: menos de 0,10, estable; de 0,10 a 0,25, vigilar; más de 0,25, revisar el modelo.

**Teorema 10.17** (el PSI es una divergencia simétrica). Sea $\mathrm{KL}(q\|p)=\sum_jq_j\ln(q_j/p_j)$ la divergencia **KL** (*Kullback-Leibler divergence*, divergencia de Kullback-Leibler). Entonces $\mathrm{PSI}=\mathrm{KL}(q\|p)+\mathrm{KL}(p\|q)$. En particular, $\mathrm{PSI}\ge0$, vale 0 solo si $p=q$, es simétrico en $p$ y $q$, y no sube al juntar clases.

**Demostración · [Teorema 10.17](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-psi-kl).** $\mathrm{KL}(q\|p)+\mathrm{KL}(p\|q)=\sum q_j\ln\frac{q_j}{p_j}+\sum p_j\ln\frac{p_j}{q_j}=\sum(q_j-p_j)\ln\frac{q_j}{p_j}$, porque $\ln(p_j/q_j)=-\ln(q_j/p_j)$. Cada KL es no negativa: por Jensen con la función convexa $-\ln$, $\mathrm{KL}(q\|p)=E_q[-\ln(p/q)]\ge-\ln E_q[p/q]=-\ln\sum p_j=0$, con igualdad solo si $p/q$ es constante, es decir, $p=q$. La simetría es evidente en la suma, y al juntar clases se aplica a cada KL la desigualdad de la suma logarítmica de [Proposición 10.3](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-iv). $\blacksquare$

∎

El IV de [Definición 10.2](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-woe) es la misma divergencia simétrica, entre las distribuciones de buenos y malos por tramo. KL sola no es simétrica; la suma de las dos sí.

> **Laboratorio interactivo: PSI: cambia la mezcla de solicitantes de un mes y mira el PSI por tramo y el total cruzar los umbrales de alerta**
>
> Mezcla la población de entrenamiento con la de los meses 19 a 24, o mira un mes real. **Apuesta antes**: ¿con qué fracción de solicitantes nuevos pasa el PSI de 0,25? Después pulsa «Ver el PSI según la mezcla».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-lab-5

*Diagrama: **La población nueva, por decil de PD.** El decil de menor riesgo pasa de 10 % a 2 % de los solicitantes y el de mayor riesgo a 25 %. Los dos extremos aportan más de la mitad del PSI.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-8))

El PSI de los meses 19 a 24 contra el entrenamiento es **0,434**: la mitad por $\mathrm{KL}(q\|p)=0{,}203$ y el resto por $\mathrm{KL}(p\|q)=0{,}231$. La muestra de prueba da 0,003. Mes a mes, los 18 primeros van de 0,005 a 0,033 y los 6 últimos de 0,38 a 0,51: la alarma suena en el primer mes, mucho antes de saber quién pagó.

¿Cuánto es ruido? Con dos muestras de la misma población, $\hat q_j-\hat p_j$ es pequeño y $\ln(\hat q_j/\hat p_j)\approx(\hat q_j-\hat p_j)/p_j$, así que $\mathrm{PSI}\approx\sum(\hat q_j-\hat p_j)^2/p_j$: el estadístico de Pearson de dos muestras multiplicado por $1/n+1/m$. Su esperanza es aproximadamente $(k-1)(1/n+1/m)$ y se compara con $(1/n+1/m)\,\chi^2_{k-1}$ (la tesis de Yurdakul, 2018, estudia las propiedades estadísticas del índice). Con $n=6\,073$, $m=500$ al mes y $k=10$, se esperan 0,019 y el 95 % queda bajo 0,037: un mes de 0,03 no dice nada, y con muestras chicas el umbral 0,10 se cruza solo por azar.

El **CSI** (*characteristic stability index*) es el PSI de una variable y dice qué cambió. Con deciles del entrenamiento: ingreso 0,30, antigüedad 0,16, uso 0,14, edad y moras 0,003. El ingreso medio bajó de 1 357 a 1 030 dólares.

## Punto de corte con costos: falsos positivos, falsos negativos y el umbral que minimiza la pérdida esperada

El modelo ordena y estima; decidir es otra cosa. Aprobar a un malo cuesta $c_{FN}$ (un **FN**, *false negative* o falso negativo: se creyó bueno) y rechazar a un bueno cuesta $c_{FP}$ (un **FP**, *false positive* o falso positivo: el margen que se deja de ganar). Banco Ejemplo supone, para este capítulo, 5 000 dólares por malo aprobado (la mitad de un crédito de 10 000) y 500 por bueno rechazado. La elección de la tasa para cada cliente es el tema del [cap. 21](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html).

> **Laboratorio interactivo: Umbral con precio: pon el costo de un mal aprobado y de un bueno rechazado y mira la curva del costo total y su mínimo**
>
> Con la muestra de prueba. **Apuesta antes**: con 5 000 y 500, ¿dónde está el umbral de PD más barato? Prueba varios umbrales y después mira la curva. Cambia los costos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-lab-6

**Teorema 10.18** (el umbral que minimiza la pérdida esperada). Si $p(x)=P(\text{malo}\mid x)$, la regla que minimiza la pérdida esperada $c_{FN}\,P(\text{aprobar y malo})+c_{FP}\,P(\text{rechazar y bueno})$ es rechazar cuando $p(x)>t^*$ y aprobar cuando $p(x)<t^*$, con

$$
t^*=\frac{c_{FP}}{c_{FP}+c_{FN}} .\tag{10.8}
$$

**Demostración · [Teorema 10.18](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-corte).** Una regla decide, para cada $x$, rechazar o aprobar, y la pérdida esperada es la esperanza de la pérdida condicional a $x$. Aprobar cuesta en promedio $c_{FN}\,p(x)$; rechazar, $c_{FP}(1-p(x))$. Se minimiza punto a punto: rechazar es mejor si $c_{FP}(1-p)<c_{FN}\,p$, es decir, $p>c_{FP}/(c_{FP}+c_{FN})$. $\blacksquare$

∎

Con 5 000 y 500, $t^*=1/11=9{,}09\,\%$. La regla solo vale si las PD están **calibradas**: otra razón para la sección anterior. Sobre la curva ROC, el óptimo está donde la pendiente es $c_{FP}(1-\pi)/(c_{FN}\,\pi)$ (ejercicio).

*Diagrama: **El costo por umbral.** El mínimo de la muestra está en 6,5 % y la regla da 9,1 %: 460 000 y 469 000 dólares. La curva es tan plana que con 98 malos esa diferencia es ruido.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-9))

Aprobar a todos cuesta 490 000 dólares; usar $t^*$, 469 000 (222 rechazados, 24 de ellos malos); el modelo ahorra poco, un 4 %. Si el margen perdido por un bueno rechazado fuera de 250, $t^*=4{,}76\,\%$ y el costo bajaría de 490 000 a 383 500. El valor de un modelo depende de los precios, no solo de su AUC.

## Desbalance y sesgo de selección: muestras con pocos malos e inferencia de rechazados

Los malos son pocos: 3,6 %. Un modelo que aprueba a todos acierta el 96,7 % de la muestra de prueba y no sirve: la **exactitud** (*accuracy*) engaña con clases desbalanceadas. El AUC y el KS no dependen de la proporción de buenos en la muestra. El costo sí, porque el número de falsos positivos crece con el de buenos: hay que calcularlo con la proporción real, o con las PD ya corregidas.

A veces se conservan todos los malos y solo una fracción $\gamma$ de los buenos.

**Teorema 10.19** (la corrección de la constante al submuestrear). Si cada bueno se conserva con probabilidad $\gamma$, sin mirar $x$, y todos los malos, entonces en la muestra resultante $\operatorname{logit}P'(\text{malo}\mid x)=\operatorname{logit}P(\text{malo}\mid x)-\ln\gamma$.

**Demostración · [Teorema 10.19](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-prior).** Sea $C$ el indicador de conservado. Por Bayes, $P(D=1\mid x,C=1)/P(D=0\mid x,C=1)=\dfrac{P(C=1\mid D=1)\,P(D=1\mid x)}{P(C=1\mid D=0)\,P(D=0\mid x)}$, porque la selección no depende de $x$ dado $D$. La razón de las $C$ es $1/\gamma$, y el logaritmo da el resultado. $\blacksquare$

∎

Las pendientes no cambian; la constante se corrige sumando $\ln\gamma$. En el caso, con $\gamma=0{,}0376$ quedan 430 créditos, la constante sale −0,224 y corregida −3,505, frente a −3,328 con todos los datos (y −3,55 en el generador). Esta es la corrección del ajuste con sucesos raros que discuten King y Zeng (2001).

### Sesgo de selección e inferencia de rechazados

El banco solo sabe si pagaron los que **aprobó**, pero el modelo se usará sobre **todos** los que piden. Es el **sesgo de selección** (*selection bias*); estimar lo que habrían hecho los rechazados se llama **inferencia de rechazados** (*reject inference*).

*Diagrama: **Quién se observa.** La regla anterior decide quién queda con resultado conocido, y el modelo nuevo hereda ese filtro.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-10))

**Proposición 10.20** (cuándo la selección no sesga). Sea $A$ el indicador de aprobado. Si $A$ es independiente de $D$ dado $x$ (la regla solo usó variables que el modelo ve), entonces $P(D=1\mid x,A=1)=P(D=1\mid x)$.

**Demostración · [Proposición 10.20](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-seleccion).** Es la definición de independencia condicional: $P(D=1,A=1\mid x)=P(D=1\mid x)P(A=1\mid x)$, y se divide por $P(A=1\mid x)>0$. $\blacksquare$

∎

Con un modelo bien especificado, ajustar solo con los aprobados es entonces válido, aunque con menos datos. Si la regla usó algo que el modelo no tiene (la impresión del analista, un aval no registrado), la proposición no se aplica y los aprobados de un mismo $x$ son mejores que sus vecinos rechazados.

Un experimento con el caso, fingiendo que la regla anterior aprobaba con $\mathrm{PD}\le5\,\%$ (una regla sobre las mismas variables):

- El Gini medido **solo entre aprobados** de la muestra de prueba es 0,361 (0,255 si el corte fue 3 %), frente a 0,479 entre todos: al quitar el extremo de la población, discriminar es más difícil. Un Gini bajo en la cartera aprobada no prueba que el modelo sea malo.
- Reajustar con los 4 788 aprobados del entrenamiento (111 malos) da pendientes parecidas (ingreso −1,07, con error 0,24, frente a −0,83) y un Gini de 0,483 sobre toda la prueba: la selección fue sobre variables observadas, como pide [Proposición 10.20](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-seleccion), y lo que se perdió es precisión.

Los métodos usuales para rechazados (reponderar los aprobados, asignarles un resultado supuesto a los rechazados) suponen lo de la proposición o inventan el dato que falta. La salida más limpia es aprobar al azar una fracción pequeña de los que se habrían rechazado, y pagar el costo para saber.

> **En la práctica.** En la industria, la tarjeta se ajusta con bibliotecas como `scikit-learn`, `statsmodels` u [`optbinning`](https://gnpalencia.org/optbinning/) (tramos y WoE), se despliega en un motor de decisión y se vigila con un tablero mensual de PSI por variable, y con el Gini y la calibración cuando maduran los resultados. Los bancos con modelos internos deben validar discriminación y calibración; el Comité de Basilea reunió los métodos en un documento de trabajo. Decidir créditos con modelos afecta a personas: la equidad y la explicación de un rechazo son tema del curso [IA responsable](https://aaramirez.github.io/ia-responsable/).

## Ejercicios

**Ejercicio 10.1** ★☆☆. Un tramo tiene 400 buenos y 30 malos de un total de 5 000 buenos y 250 malos. Calcula su WoE y su aporte al IV.

**Pista.** $p=400/5\,000$ y $q=30/250$.

**Solución.** $p=0{,}08$, $q=0{,}12$; $w=\ln(0{,}08/0{,}12)=-0{,}405$ (más malos que el promedio). Aporte: $(0{,}08-0{,}12)(-0{,}405)=0{,}0162$.

**Ejercicio 10.2** ★☆☆. Con la escala del capítulo, ¿qué PD tiene un solicitante de 640 puntos? ¿Y uno de 560?

**Pista.** 600 puntos son 50 buenos por malo y cada 20 puntos duplica las odds.

**Solución.** 640 son $50\cdot2^2=200$ a 1: $\mathrm{PD}=1/201=0{,}50\,\%$. 560 son $50/4=12{,}5$ a 1: $\mathrm{PD}=1/13{,}5=7{,}41\,\%$.

**Ejercicio 10.3** ★★☆. Las puntuaciones de los malos son 3 y 5, y las de los buenos 1, 3 y 4. Calcula el AUC por pares y comprueba que coincide con [(10.4)](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#eq:rf10-mw).

**Pista.** Seis pares; el empate 3 contra 3 vale medio.

**Solución.** Para el malo 3: gana a 1, empata con 3, pierde con 4: 1,5. Para el 5: gana a los tres: 3. $\mathrm{AUC}=4{,}5/6=0{,}75$. Rangos de 1, 3, 3, 4, 5: 1; 2,5; 2,5; 4; 5. $R_1=2{,}5+5=7{,}5$ y $(7{,}5-3)/6=0{,}75$.

**Ejercicio 10.4** ★★☆. Con $c_{FN}=5\,000$, ¿qué $c_{FP}$ haría óptimo un umbral de PD de 5 %?

**Pista.** Despeja $c_{FP}$ en [(10.8)](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#eq:rf10-corte).

**Solución.** $t=c_{FP}/(c_{FP}+c_{FN})$ da $c_{FP}=t\,c_{FN}/(1-t)=0{,}05\cdot5\,000/0{,}95=263$ dólares.

**Ejercicio 10.5** ★★☆. En un grado hay 600 créditos con PD 5 % y 44 malos. Con la aproximación normal, ¿rechazas la calibración al 5 %?

**Pista.** Media $np$ y desviación $\sqrt{np(1-p)}$.

**Solución.** Media 30, desviación $\sqrt{600\cdot0{,}05\cdot0{,}95}=5{,}34$, $z=(44-30)/5{,}34=2{,}62>1{,}96$: se rechaza (si los créditos fueran independientes).

**Ejercicio 10.6** ★★☆. La muestra de ajuste tiene 3,6 % de malos porque se guardó el 100 % de los malos y el 20 % de los buenos. ¿Cuál es la PD real de un solicitante a quien el modelo sin corregir le da 10 %?

**Pista.** Suma $\ln\gamma$ al logit.

**Solución.** $\operatorname{logit}0{,}10=-2{,}197$ y $\ln0{,}2=-1{,}609$: $-3{,}807$, que es una PD de 2,17 %.

**Ejercicio 10.7** ★★★. Demuestra que, para una curva ROC suave, el umbral que minimiza el costo está donde la pendiente de la curva es $c_{FP}(1-\pi)/(c_{FN}\,\pi)$, con $\pi$ la fracción de malos.

**Pista.** El costo por solicitante es $c_{FN}\,\pi\,(1-\mathrm{TPR})+c_{FP}(1-\pi)\,\mathrm{FPR}$. Derívalo respecto de la FPR.

**Solución.** Con TPR función de la FPR, $f=\mathrm{FPR}$: $C(f)=c_{FN}\pi(1-\mathrm{TPR}(f))+c_{FP}(1-\pi)f$. En un mínimo interior, $C'(f)=-c_{FN}\pi\,\mathrm{TPR}'(f)+c_{FP}(1-\pi)=0$, de donde $\mathrm{TPR}'(f)=c_{FP}(1-\pi)/(c_{FN}\pi)$. Si la curva es cóncava, $C$ es convexa y el punto es el mínimo.

**Ejercicio 10.8** ★★★. Demuestra que si la PD está calibrada, $P(\text{malo}\mid S=s)=s$, la pendiente de la curva ROC en el umbral $u$ es $\dfrac{u\,(1-\pi)}{(1-u)\,\pi}$, y deduce con el ejercicio 7 que el óptimo es $u=t^*$.

**Pista.** La pendiente es $f_1(u)/f_0(u)$, la razón de densidades; aplica Bayes.

**Solución.** $\mathrm{TPR}(u)=\int_u f_1$ y $\mathrm{FPR}(u)=\int_u f_0$, así que la pendiente es $f_1(u)/f_0(u)$. Por Bayes, $u=P(D=1\mid S=u)=\pi f_1/(\pi f_1+(1-\pi)f_0)$, de donde $f_1/f_0=u(1-\pi)/((1-u)\pi)$. Igualando con $c_{FP}(1-\pi)/(c_{FN}\pi)$ se obtiene $u/(1-u)=c_{FP}/c_{FN}$, es decir, $u=c_{FP}/(c_{FP}+c_{FN})=t^*$.

## Con la IA

### Prompt para la IA: Valida mi tarjeta de puntos

```
Te doy de un modelo de crédito: la población de ajuste y la de hoy, el AUC en ambas, la PD media y la tasa observada, y el PSI por variable. Haz de validador: separa las conclusiones de discriminación, calibración y estabilidad, di cuál dato falta para cada una y no recomiendes reajustar sin decir qué falla. Pregunta antes de suponer. No inventes cifras.
```

### Prompt para la IA: Revisa mi inferencia de rechazados

```
Te cuento cómo se aprobaban los créditos antes y qué variables tiene mi modelo. Haz de crítico: di si la selección pudo depender de algo que el modelo no ve, qué supondría cada método de rechazados y qué experimento pequeño permitiría comprobarlo.
```

## La idea clave

La tarjeta de puntos es una regresión logística reescrita. Sus tres virtudes se miden con tres pruebas que no se sustituyen: el AUC, el Gini y el KS preguntan si ordena; la binomial y Hosmer-Lemeshow, si la PD es la frecuencia; el PSI, si la población es la misma. En Banco Ejemplo, el modelo ordena en la prueba (Gini 0,48) y su nivel pasa; en los meses 19 a 24 la población cambia (PSI 0,434), el Gini baja a 0,38 sin que el modelo perfecto lo hiciera mejor, y la PD media queda 1,5 puntos por encima de lo observado.

*Un buen modelo de PD ordena, acierta el nivel y lo sigue haciendo cuando cambia la población: discriminar, calibrar y ser estable son tres pruebas distintas.*

## Pruébate

### Pruébate

- **¿Qué significa un WoE negativo en un tramo?**
  Respuesta: Que tiene una proporción de malos mayor que la de toda la muestra.
- **¿Qué probabilidad es el AUC?**
  Respuesta: La de que un malo al azar tenga más puntuación de riesgo que un bueno al azar, contando medio los empates.
- **Si sumas 1 a la constante del logit, ¿qué cambia: AUC, PD media o Gini?**
  Respuesta: Solo la PD media (el nivel); AUC y Gini solo dependen del orden.
- **¿Qué mide el PSI y qué no?**
  Respuesta: Cuánto cambió la distribución de la población; no dice si el modelo acierta.
- **¿Con qué umbral de PD rechazas si aprobar un malo cuesta 10 y rechazar un bueno 1?**
  Respuesta: Con $1/11$, cerca de 9 %.
- **¿Cuándo no sesga ajustar solo con los aprobados?**
  Respuesta: Cuando la aprobación depende solo de variables que el modelo usa, y el modelo está bien especificado.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la prueba DeLong para comparar dos AUC en la misma muestra?
   Pista: busca «DeLong test ROC».
2. ¿Qué son la precisión, la cobertura y la curva precisión-cobertura, y cuándo dicen más que la ROC con pocos malos?
   Pista: busca «precision recall curve imbalanced».
3. ¿Qué es la puntuación de Brier y en qué se descompone?
   Pista: busca «Brier score decomposition».
4. ¿Qué es el método de dos etapas de Heckman para la selección?
   Pista: busca «Heckman correction».
5. ¿Qué es el *drift* de concepto y en qué se distingue del cambio de población?
   Pista: busca «concept drift covariate shift».

## Para saber más

### Para saber más

- [Statlog (German Credit Data), UCI](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data) · el conjunto de la práctica y su matriz de costos
- [Comité de Basilea: estudios sobre validación de sistemas internos de calificación](https://www.bis.org/publ/bcbs_wp14.htm) · discriminación y calibración en la banca
- [Yurdakul: Statistical Properties of Population Stability Index](https://scholarworks.wmich.edu/dissertations/3208/) · tesis doctoral sobre el PSI
- [Mann y Whitney: On a test of whether one of two random variables is stochastically larger](https://projecteuclid.org/journals/annals-of-mathematical-statistics/volume-18/issue-1/On-a-Test-of-Whether-one-of-Two-Random-Variables-is/10.1214/aoms/1177730491.full) · el estadístico que hay detrás del AUC
- [King y Zeng: Logistic Regression in Rare Events Data](https://gking.harvard.edu/files/gking/files/0s.pdf) · sucesos raros y corrección de la constante
- [Receiver operating characteristic (Wikipedia)](https://en.wikipedia.org/wiki/Receiver_operating_characteristic) · la curva ROC, en inglés
- [Hosmer-Lemeshow test (Wikipedia)](https://en.wikipedia.org/wiki/Hosmer%E2%80%93Lemeshow_test) · la prueba y sus críticas, en inglés
- [scikit-learn: probability calibration](https://scikit-learn.org/stable/modules/calibration.html) · curvas de calibración en Python
