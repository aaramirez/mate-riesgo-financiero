---
titulo: "El modelo de un factor de Vasicek y la fórmula IRB de Basilea"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 12 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# El modelo de un factor de Vasicek y la fórmula IRB de Basilea

*Banco Ejemplo tiene 500 millones prestados en muchos créditos pequeños con una probabilidad de incumplimiento del 2 %. En un año normal pierde poco; en uno malo, casi todos los deudores empeoran a la vez. Un solo factor común explica esa cola, da una fórmula cerrada para su cuantil al 99,9 % y es la base de la fórmula de capital de Basilea para los modelos internos.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [cap. 9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html) midió la **pérdida esperada** de una cartera de créditos, que se cubre con el precio y con provisiones. El capital existe para otra cosa: para el año en que la pérdida es mucho mayor que la esperada. Este capítulo construye el modelo más usado para describir ese año y muestra cómo Basilea lo convirtió en fórmula.

**Observación 12.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región; **Fausto Arismendi** es su director de riesgos. Para estudiar el crédito usa una **cartera granular de referencia**: muchos créditos iguales por un total de 500 M (millones de dólares), con probabilidad de incumplimiento a un año (PD, *probability of default*) del 2 %, pérdida dado el incumplimiento (LGD, *loss given default*) del 45 % y correlación de activos $\rho=0{,}15$. Los datos son inventados.

> **Imagínalo así.** Un barrio de casas en la ladera de un río. Cada casa tiene sus propios defectos, que hacen que unas fallen y otras no, casi sin relación entre sí. Pero hay una cosa que comparten: el nivel del río. Cuando sube, se inundan muchas a la vez. El río es el factor común; los defectos de cada casa, el riesgo propio.

## Incumplimientos correlacionados: el modelo de umbral con un factor sistemático

Sea $D_i$ el indicador de que el deudor $i$ incumple en el año. Si los $D_i$ fueran independientes, con 10 000 créditos la fracción de incumplimientos estaría pegada al 2 % casi siempre. La experiencia muestra lo contrario: los incumplimientos llegan juntos, en las recesiones. El modelo más simple que produce eso es un **modelo de umbral** (*threshold model*): cada deudor tiene un índice de salud $A_i$ (piensa en el valor de sus activos, como en Merton, [cap. 11](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html)) e incumple si $A_i$ cae bajo un umbral.

**Definición 12.2** (modelo de umbral de un factor). Sean $Y,\varepsilon_1,\varepsilon_2,\dots$ normales estándar independientes y $\rho\in[0,1]$. El deudor $i$ incumple si

$$
A_i=\sqrt\rho\,Y+\sqrt{1-\rho}\,\varepsilon_i\le c_i,\qquad c_i=\Phi^{-1}(p_i),\tag{12.1}
$$

con $p_i$ su PD y $\Phi$ la distribución normal estándar. El **factor sistemático** $Y$ (*systematic factor*) es común a todos y $\varepsilon_i$, el **riesgo idiosincrático** (*idiosyncratic risk*), es propio de cada uno. Aquí $Y$ es **bueno cuando sube**.

Cada $A_i$ es normal estándar (varianza $\rho+1-\rho=1$), así que $P(D_i=1)=\Phi(c_i)=p_i$: **el umbral no depende de $\rho$**. En cambio, $\operatorname{Cov}(A_i,A_j)=\rho$ para $i\ne j$: $\rho$ es la **correlación de activos** (*asset correlation*).

*Diagrama: **Un factor, muchos deudores.** Cada salud combina el mismo $Y$ con un ruido propio y se compara con el umbral de su deudor.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-1))

Lo que importa para las pérdidas es la correlación entre **incumplimientos**, mucho menor que $\rho$. Para dos deudores iguales, $P(D_i=D_j=1)=\Phi_2(c,c;\rho)$, la distribución normal bivariada con correlación $\rho$, y

$$
\rho_D=\operatorname{Corr}(D_i,D_j)=\frac{\Phi_2(c,c;\rho)-p^2}{p(1-p)} .\tag{12.2}
$$

**Ejemplo 12.3** (la correlación de incumplimiento del caso). Con $p=0{,}02$ y $\rho=0{,}15$: $c=-2{,}0537$, $\Phi_2(c,c;\rho)=0{,}000877$ (casi cinco diezmilésimas más que $p^2=0{,}0004$) y $\rho_D=0{,}0243$. Una correlación de incumplimiento de apenas 0,024, que parece insignificante, es la que genera toda la cola que veremos.

El [cap. 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html) lo dice en otro lenguaje: los $(A_i,A_j)$ son unidos por una **cópula gaussiana**, que no tiene dependencia de cola. Con una cópula t la cola de pérdidas crece; el [cap. 13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html) lo compara.

> **Laboratorio interactivo: Correlación de activos: mueve ρ con la misma PD y mira ensancharse la distribución de pérdidas con igual pérdida esperada**
>
> Cada barra es el porcentaje de años simulados (20 000) en que la cartera de 1 000 créditos pierde esa cantidad; la PD es 2 % y la LGD 45 %. **Apuesta antes:** al pasar $\rho$ de 0,05 a 0,30, el cuantil al 99,9 % de la pérdida, ¿se multiplica por 1,5, por 2 o por 4? Después mueve $\rho$ y compara también la pérdida esperada.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-lab-1

## La PD condicional al factor y la pérdida de una cartera infinitamente granular (demostración del límite)

El truco del modelo es **condicionar** en $Y$. Fijado $Y=y$, lo único aleatorio son los $\varepsilon_i$, que son independientes: los incumplimientos se vuelven independientes.

**Proposición 12.4** (PD condicional). Para $\rho<1$,

$$
p_i(y)=P(D_i=1\mid Y=y)=\Phi\!\left(\frac{\Phi^{-1}(p_i)-\sqrt\rho\,y}{\sqrt{1-\rho}}\right),\tag{12.3}
$$

los $D_i$ son independientes dado $Y$, y $E[p_i(Y)]=p_i$. Si $0<\rho<1$, $p_i(y)$ es estrictamente decreciente en $y$.

**Demostración · [Proposición 12.4](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-condicional).** Dado $Y=y$, $D_i=1$ si y solo si $\varepsilon_i\le(c_i-\sqrt\rho\,y)/\sqrt{1-\rho}$; como $\varepsilon_i$ es normal estándar e independiente de $Y$, la probabilidad es la fórmula. Los sucesos dependen de $\varepsilon_i$ distintos, así que son independientes dado $Y$. Por la ley de la probabilidad total, $E[p_i(Y)]=P(D_i=1)=p_i$. El argumento de $\Phi$ es decreciente en $y$ si $\sqrt\rho>0$. $\blacksquare$

∎

*Diagrama: **La misma PD, tres años distintos.** La densidad de $A_i$ dado el factor se corre a la izquierda en un año malo y el área bajo el umbral crece.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-2))

> **Laboratorio interactivo: PD condicional: mueve el factor sistemático y mira subir a la vez la PD de todos los deudores**
>
> Las cinco barras son los cinco grados internos del banco (PD de 0,05 %, 0,3 %, 1 %, 4 % y 15 %). **Apuesta antes:** en un año malo ($y=-2$), ¿qué grado multiplica **más** su PD respecto de la media: el mejor, el peor o los dos por igual? Mueve $y$ y compara.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-lab-2

*Diagrama: **$p(y)$ por grado** en escala logarítmica. Todas suben juntas al empeorar el factor; las de los buenos grados, en proporción, mucho más.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-4))

**Ejemplo 12.5** (el año 1 de cada 1 000). Con la PD del 2 % del caso, $p(0)=1{,}30\,\%$, $p(-1)=3{,}53\,\%$, $p(-2)=8{,}27\,\%$ y $p(-3{,}09)=17{,}63\,\%$. El factor está por debajo de $-3{,}09$ una vez cada mil años. Nota que en el año «del medio» ($y=0$) la PD es 1,30 %, menor que el 2 % medio: la media la suben los pocos años malos.

Ahora la cartera. Sea $w_i$ la fracción de la exposición (EAD, *exposure at default*) del deudor $i$ y $l_i\in[0,1]$ su LGD, constante. La pérdida como fracción de la EAD total es $L_n=\sum_{i=1}^n w_il_iD_i$. Llamamos **granular** (*granular*) a una cartera en la que ningún crédito pesa: el **índice de Herfindahl** (*Herfindahl index*) $H_n=\sum_i w_i^2$ tiende a 0.

*Diagrama: **La idea de la demostración:** condicionar, ver que la varianza propia desaparece y quedarse con la pérdida esperada dado el factor.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-3))

**Teorema 12.6** (límite de la cartera granular). Si los pesos cumplen $H_n\to0$, entonces $L_n-E[L_n\mid Y]\to0$ en media cuadrática, con

$$
E[L_n\mid Y]=\sum_{i=1}^n w_il_i\,p_i(Y).\tag{12.4}
$$

En particular, si todos tienen PD $p$ y LGD $l$, $L_n\to l\,p(Y)$ en media cuadrática, en probabilidad y en distribución.

**Demostración · [Teorema 12.6](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-limite).** Dado $Y$, los $D_i$ son independientes con $\operatorname{Var}(D_i\mid Y)=p_i(Y)(1-p_i(Y))\le\tfrac14$ [Proposición 12.4](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-condicional). Como $E\bigl[(L_n-E[L_n\mid Y])\bigm|Y\bigr]=0$,

$$
E\bigl[(L_n-E[L_n\mid Y])^2\bigr]=E\bigl[\operatorname{Var}(L_n\mid Y)\bigr]=\sum_iw_i^2l_i^2\,E\bigl[p_i(Y)(1-p_i(Y))\bigr]\le\tfrac14H_n\to0.
$$

En el caso homogéneo, $E[L_n\mid Y]=l\,p(Y)$ porque $\sum_iw_i=1$, y la convergencia en media cuadrática implica la de probabilidad y la de distribución. Con pesos iguales hay además convergencia casi segura: dado $Y=y$, los $D_i$ son Bernoulli independientes de parámetro $p(y)$ y la ley fuerte de los grandes números da $\frac1n\sum D_i\to p(y)$ con probabilidad condicional 1; integrando en $y$, con probabilidad 1. $\blacksquare$

∎

El resultado dice algo fuerte: en una cartera grande, **el riesgo propio se diversifica y solo queda el factor**. La pérdida deja de ser una suma complicada y pasa a ser una función decreciente de una sola normal.

**Corolario 12.7** (cuantil de la cartera granular). Con $0<\rho<1$, el cuantil de nivel $\alpha$ de $p(Y)$ es

$$
q_\alpha=p\bigl(-z_\alpha\bigr)=\Phi\!\left(\frac{\Phi^{-1}(p)+\sqrt\rho\,z_\alpha}{\sqrt{1-\rho}}\right),\qquad z_\alpha=\Phi^{-1}(\alpha),\tag{12.5}
$$

y el cuantil de $L_n$ de una cartera homogénea tiende a $l\,q_\alpha$. El VaR (*value at risk*) es ese cuantil ([Teoría del riesgo, cap. 18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html), donde el nivel $\alpha$ se llama $p$).

**Demostración · [Corolario 12.7](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-cuantil).** Como $p(\cdot)$ es continua y estrictamente decreciente, $P\bigl(p(Y)\le p(-z_\alpha)\bigr)=P(Y\ge-z_\alpha)=\Phi(z_\alpha)=\alpha$, y $p(Y)$ tiene densidad positiva en $(0,1)$, así que el cuantil es único. Sea $X=l\,p(Y)$, con distribución $F$ continua y estrictamente creciente en su soporte y $q$ su cuantil $\alpha$. Para $\delta>0$ pequeño, $F(q-\delta)<\alpha<F(q+\delta)$. Como $L_n\to X$ en distribución y $F$ es continua, $F_n(q\pm\delta)\to F(q\pm\delta)$; para $n$ grande, $F_n(q-\delta)<\alpha<F_n(q+\delta)$ y el cuantil de $L_n$ está en $(q-\delta,\,q+\delta]$. $\blacksquare$

∎

## La distribución de Vasicek: densidad, cuantiles y momentos

La variable $X=p(Y)$ sigue la **distribución de Vasicek** (*Vasicek distribution*), que Oldřich Vasicek obtuvo para carteras de préstamos.

**Teorema 12.8** (distribución de Vasicek). Con $0<\rho<1$, $c=\Phi^{-1}(p)$ y $x\in(0,1)$, sea $t=\Phi^{-1}(x)$ y $u=(\sqrt{1-\rho}\,t-c)/\sqrt\rho$. Entonces $F(x)=P(X\le x)=\Phi(u)$, su densidad es

$$
f(x)=\sqrt{\frac{1-\rho}{\rho}}\;\exp\!\Bigl(\tfrac12t^2-\tfrac12u^2\Bigr),\tag{12.6}
$$

y el cuantil de nivel $\alpha$ es $q_\alpha$ de [(12.5)](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#eq:rf12-q).

**Demostración · [Teorema 12.8](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-vasicek).** $X\le x$ equivale a $(c-\sqrt\rho\,Y)/\sqrt{1-\rho}\le t$, es decir, $Y\ge(c-\sqrt{1-\rho}\,t)/\sqrt\rho=-u$. Luego $F(x)=P(Y\ge-u)=\Phi(u)$. Derivando, $f(x)=\phi(u)\,u'(x)$ con $u'(x)=\sqrt{1-\rho}/(\sqrt\rho\,\phi(t))$, porque $t'(x)=1/\phi(t)$. Como $\phi(u)/\phi(t)=e^{(t^2-u^2)/2}$, sale [(12.6)](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#eq:rf12-f). Para el cuantil, $\Phi(u)=\alpha$ da $u=z_\alpha$, o sea $t=(c+\sqrt\rho\,z_\alpha)/\sqrt{1-\rho}$. $\blacksquare$

∎

**Proposición 12.9** (momentos). Para todo entero $k\ge1$, $E[X^k]=P(D_1=\dots=D_k=1)$. En particular $E[X]=p$ y $\operatorname{Var}(X)=\Phi_2(c,c;\rho)-p^2$.

**Demostración · [Proposición 12.9](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-momentos).** Dado $Y$, $P(D_1=\dots=D_k=1\mid Y)=p(Y)^k=X^k$ por independencia condicional. Integrando en $Y$ sale la primera afirmación. Con $k=1$ es $p$ y con $k=2$ es $\Phi_2(c,c;\rho)$. $\blacksquare$

∎

Así la desviación de la tasa de incumplimiento del caso es $\sqrt{0{,}000877-0{,}0004}=0{,}0218$, el 2,18 %. La mediana es $\Phi(c/\sqrt{1-\rho})=1{,}30\,\%$ (la de $Y=0$) y, para $\rho<\tfrac12$, el máximo de la densidad está en $\Phi\bigl(\sqrt{1-\rho}\,c/(1-2\rho)\bigr)=0{,}34\,\%$ (se obtiene derivando el exponente de [(12.6)](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#eq:rf12-f)). La media, 2 %, está muy a la derecha de ambos: $P(X\le 2\,\%)=66\,\%$. Dos de cada tres años se pierde menos que lo esperado.

*Diagrama: **La misma PD, tres correlaciones.** Más $\rho$ amontona la masa junto a cero y estira la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-5))

**Proposición 12.10** (qué cambia con la correlación). (a) $E[X]=p$ no depende de $\rho$. (b) $\operatorname{Var}(X)$ crece con $\rho$. (c) $\partial q_\alpha/\partial\rho>0$ si y solo si $z_\alpha+\sqrt\rho\,c>0$.

**Demostración · [Proposición 12.10](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-monotonia).** (a) es [Proposición 12.9](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-momentos). (b): la identidad de Plackett (se cita) da $\partial\Phi_2(c,c;\rho)/\partial\rho=\phi_2(c,c;\rho)>0$, la densidad bivariada. (c): sea $g(\rho)=(c+\sqrt\rho\,z_\alpha)/\sqrt{1-\rho}$, con $q_\alpha=\Phi(g)$. Derivando,

$$
g'(\rho)=\frac{z_\alpha}{2\sqrt\rho\sqrt{1-\rho}}+\frac{c+\sqrt\rho\,z_\alpha}{2(1-\rho)^{3/2}}=\frac{z_\alpha(1-\rho)+\sqrt\rho\,c+\rho z_\alpha}{2\sqrt\rho(1-\rho)^{3/2}}=\frac{z_\alpha+\sqrt\rho\,c}{2\sqrt\rho(1-\rho)^{3/2}} .
$$

Como $\Phi$ es creciente, el signo de $\partial q_\alpha/\partial\rho$ es el del numerador. $\blacksquare$

∎

Al 99,9 % y con $p$ pequeña, el numerador es positivo ($3{,}09-2{,}05\sqrt\rho>0$): más correlación siempre significa más cola. A un nivel bajo, como la mediana ($z=0$, $c<0$), la derivada es negativa: el año típico mejora cuando sube $\rho$.

Antes de usar la fórmula hay que saber cuánto se parece una cartera real, finita, a la granular.

> **Laboratorio interactivo: De finito a granular: aumenta el número de deudores y mira la distribución simulada acercarse a la de Vasicek**
>
> La curva es la densidad de Vasicek del caso; las barras, 100 000 años simulados de una cartera de $n$ créditos iguales. **Apuesta antes:** con 100 deudores, ¿el cuantil 99,9 % de la tasa de incumplimiento queda por debajo del de la cartera granular, o por encima en menos de 1 punto, unos 2 puntos o más de 5? Comprueba y después sube $n$.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-lab-3

### Práctica (en la terminal): Simula en NumPy la pérdida de carteras de 100, 1 000 y 10 000 créditos y compárala con la fórmula de Vasicek

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. Activa y descarga `rf.py` (las constantes del caso y `vasicek_cuantil`):

```
# Windows (PowerShell)
cd $HOME\rfin
.venv\Scripts\Activate.ps1
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
```

1. Guarda este programa como `vasicek_n.py`.

```
"""Cap. 12: cartera finita de un factor frente a la fórmula granular. Uso: python vasicek_n.py"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import rf

p, lgd, rho, ead = (rf.GRANULAR[k] for k in ("pd", "lgd", "rho", "ead"))
alfa = 0.999
limite = rf.vasicek_cuantil(alfa, p, rho)
rng = np.random.default_rng(2026)
y = rng.standard_normal(1_000_000)                                        # un factor por año simulado
py = stats.norm.cdf((stats.norm.ppf(p) - np.sqrt(rho) * y) / np.sqrt(1 - rho))
limite_mc = np.quantile(py, alfa)                                         # la cartera granular con los mismos factores
print(f"granular: fórmula {limite:.5f}, con los factores simulados {limite_mc:.5f}, pérdida {limite * lgd * ead:.3f} M")

for n in (100, 1_000, 10_000):
    tasa = rng.binomial(n, py) / n                                        # dado y, incumplimientos ~ Binomial
    q = np.quantile(tasa, alfa)
    print(f"n={n:6d}: cuantil {q:.4f}, exceso sobre el granular {100 * (q - limite_mc):+.2f} puntos, "
          f"pérdida {q * lgd * ead:.2f} M")
    plt.hist(tasa, bins=np.linspace(0, 0.2, 101), histtype="step", density=True, label=f"n = {n}")

x = np.linspace(0.0005, 0.2, 400)
t = stats.norm.ppf(x)
u = (np.sqrt(1 - rho) * t - stats.norm.ppf(p)) / np.sqrt(rho)
plt.plot(x, np.sqrt((1 - rho) / rho) * np.exp((t ** 2 - u ** 2) / 2), color="black", label="Vasicek")
plt.yscale("log")
plt.xlabel("fracción de incumplimientos")
plt.ylabel("densidad")
plt.legend()
plt.savefig("vasicek.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python vasicek_n.py

# macOS y Linux
python3 vasicek_n.py
```

**Qué observar:** la fórmula da 17,63 % (39,67 M). Los factores simulados, aun siendo un millón, dan 17,40 % para la cartera granular: ese es el ruido de muestreo de un cuantil tan extremo, y por eso las carteras finitas se comparan contra él. Con 100 créditos el exceso es de 1,6 puntos; con 1 000, de 0,2; con 10 000, de 0,04: se achica como $1/n$. Con 100 créditos las tasas solo valen múltiplos de 1 % y el cuantil salta. Calculado sin simular, el de 100 créditos es 20 % y no 19 % (la probabilidad de 19 % o menos es 0,99898, apenas bajo 0,999).

## La fórmula IRB: el cuantil al 99,9 %, la pérdida inesperada y el ajuste por vencimiento

Basilea permite a los bancos con modelos aprobados usar el método **IRB** (*Internal Ratings-Based*, basado en calificaciones internas): el banco estima la PD (y, en la variante avanzada, la LGD y la EAD) y el supervisor fija el resto. Su fórmula es la del [Corolario 12.7](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-cuantil) con $\alpha=0{,}999$. El banco ya cubre la **pérdida esperada** $EL=PD\cdot LGD\cdot EAD$ con provisiones y precio, así que el capital es solo la **pérdida inesperada** (UL, *unexpected loss*), la diferencia entre el cuantil y la media:

$$
UL=LGD\cdot\bigl(q_{0{,}999}-PD\bigr)\cdot EAD .\tag{12.7}
$$

En la cartera de referencia: $q_{0{,}999}=17{,}633\,\%$, la pérdida al 99,9 % es $39{,}67$ M, la esperada $4{,}50$ M y la inesperada $35{,}17$ M, un 7,03 % de la EAD.

*Diagrama: **Qué cubre qué.** La pérdida esperada va en el precio; el capital llena el tramo entre ella y el cuantil al 99,9 %.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-7))

Basilea agrega dos cosas. La **correlación** $R$ no la estima el banco: la impone el supervisor según el tipo de cartera (sección siguiente). Y para empresas, un **ajuste por vencimiento** (*maturity adjustment*), con $M$ el vencimiento efectivo en años:

$$
K=LGD\left[\Phi\!\left(\frac{\Phi^{-1}(PD)+\sqrt R\,\Phi^{-1}(0{,}999)}{\sqrt{1-R}}\right)-PD\right]\cdot\frac{1+(M-2{,}5)\,b}{1-1{,}5\,b},\tag{12.8}
$$

$$
b=\bigl(0{,}11852-0{,}05478\ln PD\bigr)^2,\qquad RWA=12{,}5\cdot K\cdot EAD.\tag{12.9}
$$

$K$ es el requerimiento por unidad de EAD y los **activos ponderados por riesgo** (RWA, *risk-weighted assets*) son el monto cuyo 8 % es el capital: $8\,\%\cdot12{,}5\,K\,EAD=K\cdot EAD$. El factor de vencimiento no sale del modelo de un factor: el Comité lo ajustó a las cifras de un modelo de valor de mercado y suavizó los resultados (nota explicativa de 2005). Cumple dos propiedades fáciles de ver.

**Proposición 12.11** (el ajuste por vencimiento). Para $b<2/3$: (a) con $M=1$ el factor vale 1, de modo que la fórmula es la del modelo de un factor; (b) crece con $M$, con pendiente $b/(1-1{,}5b)$.

**Demostración · [Proposición 12.11](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-madurez).** Con $M=1$, el numerador es $1-1{,}5b$, igual al denominador. Como función de $M$ es afín con pendiente $b/(1-1{,}5b)$, positiva si $b>0$ y $1-1{,}5b>0$. $\blacksquare$

∎

El ajuste es mayor para PD bajas: con $M=2{,}5$ multiplica por 1,75 el capital de una empresa de PD 0,05 % y solo por 1,08 el de una de 15 %. Un buen crédito largo tiene mucho margen para empeorar. El vencimiento va de 1 a 5 años.

*Diagrama: **La fórmula IRB, paso a paso:** de la PD del banco y la correlación del supervisor a los activos ponderados.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-6))

¿Y por qué se puede calcular el capital de **cada crédito** sin mirar el resto de la cartera? Porque en este modelo el cuantil es aditivo.

**Teorema 12.12** (capital aditivo (invarianza de cartera)). En la cartera granular de un factor con PD, LGD y $\rho$ distintos por deudor, sea $g(y)=\sum_iw_il_ip_i(y)$. Si todos los $\rho_i\in(0,1)$, el cuantil $\alpha$ de $g(Y)$ es $g(-z_\alpha)=\sum_iw_il_i\,p_i(-z_\alpha)$: la suma de los cuantiles de cada deudor.

**Demostración · [Teorema 12.12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-aditividad).** Cada $p_i(\cdot)$ es continua y estrictamente decreciente, y la suma con pesos positivos también. Por el mismo razonamiento del [Corolario 12.7](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-cuantil), $P\bigl(g(Y)\le g(-z_\alpha)\bigr)=P(Y\ge-z_\alpha)=\alpha$. $\blacksquare$

∎

Gordy (2003) probó que las carteras granulares de **un solo** factor sistemático son esencialmente las únicas en las que el capital de un crédito no depende de con qué otros esté. Basilea lo adoptó porque se suma sin mirar el conjunto; el precio son las dos hipótesis, granularidad y un factor, que las dos secciones finales relajan.

**Ejemplo 12.13** (un crédito a una empresa del grado 3). PD 1 %, LGD 45 %, $M=2{,}5$, EAD 8,4 M (es el tercero de los diez créditos del [cap. 9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html)). La fórmula de correlación da $R=0{,}1928$; $b=0{,}1375$; $K=7{,}385\,\%$; $RWA=92{,}3\,\%$ de la EAD, o sea 7,75 M, y capital $K\cdot EAD=0{,}620$ M. La pérdida esperada es $0{,}01\cdot0{,}45\cdot8{,}4=0{,}038$ M.

> **Laboratorio interactivo: Calculadora IRB: mueve PD, LGD y vencimiento de un crédito y mira su requerimiento de capital y la curva de capital contra PD**
>
> Arranca en el crédito del grado 3 (PD 1 %, LGD 45 %, $M=2{,}5$, EAD 8,4 M). **Apuesta antes:** ¿con qué PD es **máximo** el capital por unidad de una empresa: cerca de 5 %, cerca de 30 % o en 100 %? Mueve la PD hasta el extremo y compruébalo. Cambia después la LGD, $M$ y el tipo de cartera.
>
> Sin apuesta, la curva se dibuja hasta la PD elegida.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-lab-4

Para la cartera de 100 créditos a empresas (500 M) del banco, la fórmula IRB da $K=31{,}18$ M, un 6,24 % de la EAD, con 389,7 M de activos ponderados. Sin el ajuste por vencimiento ($M=1$) serían 24,92 M.

## Las correlaciones de Basilea por tipo de cartera y su dependencia de la PD

El supervisor no observa la correlación de cada banco, así que la fija con una tabla. Para empresas, bancos y soberanos es una interpolación que **baja** con la PD: de 0,24 para las mejores a 0,12 para las peores,

$$
R(PD)=0{,}12\,w+0{,}24\,(1-w),\qquad w=\frac{1-e^{-50\,PD}}{1-e^{-50}} .\tag{12.10}
$$

La razón, según la nota del Comité: el riesgo de los deudores de mala calidad es más propio y menos ligado al ciclo. La fórmula para empresas tiene dos ajustes:

- **Pymes** (ventas anuales entre 5 y 50 millones de euros): $R$ menos $0{,}04\,(1-(S-5)/45)$, con $S$ las ventas en millones; por debajo de 5, $S=5$.
- **Entidades financieras**, las reguladas con activos de 100 000 millones de dólares o más y las no reguladas de cualquier tamaño: $R$ multiplicada por 1,25.

El crédito **minorista** usa sus propias correlaciones y no lleva ajuste por vencimiento. Hipotecas, $R=0{,}15$; tarjetas y otros créditos renovables (*qualifying revolving retail*), $R=0{,}04$; resto, $R=0{,}03\,w+0{,}16\,(1-w)$ con $w=(1-e^{-35PD})/(1-e^{-35})$.

*Diagrama: **La correlación del supervisor contra la PD** para los cinco tipos de cartera: constantes para hipotecas y renovables, decrecientes para las demás.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-8))

Con $PD=2\,\%$ y LGD 45 % (minorista sin vencimiento, empresas con $M=2{,}5$):

| cartera | $R$ | $K$ (% de EAD) | ponderación por riesgo |
|---|---|---|---|
| empresas | 0,1641 | 9,19 | 114,9 % |
| pyme, ventas de 5 M€ | 0,1241 | 7,08 | 88,5 % |
| hipotecas | 0,1500 | 7,03 | 87,9 % |
| otra minorista | 0,0946 | 4,64 | 58,0 % |
| renovable | 0,0400 | 2,31 | 28,9 % |

La hipoteca, con $R=0{,}15$ y sin ajuste por vencimiento, da el mismo 7,03 % que la cartera de referencia, porque es la misma fórmula. Las reglas de **Basilea III** (2017) mantienen esta estructura y la acotan: la PD que entra no puede bajar de 0,05 % (0,10 % en los renovables que se usan para revolver deuda), se quita el factor de escala de 1,06 que había sobre los activos ponderados IRB y los RWA totales no pueden bajar de un **suelo** (*output floor*) del 72,5 % de los calculados con el método estándar. Las fechas de entrada en vigor cambian según el país.

## Concentración por nombre: el ajuste de granularidad y el índice de Herfindahl

Ninguna cartera real es infinitamente granular. La **concentración por nombre** (*name concentration*) es el riesgo de que pese demasiado un deudor. La varianza muestra exactamente cuánto agrega.

**Proposición 12.14** (varianza y Herfindahl). En una cartera homogénea de PD $p$, LGD $l$ y pesos $w_i$,

$$
\operatorname{Var}(L_n)=l^2\Bigl[\bigl(\Phi_2(c,c;\rho)-p^2\bigr)+H\bigl(p-\Phi_2(c,c;\rho)\bigr)\Bigr],\qquad H=\sum_iw_i^2 .\tag{12.11}
$$

**Demostración · [Proposición 12.14](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-varianza).** Por la ley de la varianza total, $\operatorname{Var}(L_n)=\operatorname{Var}(E[L_n\mid Y])+E[\operatorname{Var}(L_n\mid Y)]$. El primer término es $l^2\operatorname{Var}(p(Y))=l^2(\Phi_2-p^2)$ [Proposición 12.9](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-momentos). El segundo, $l^2\sum w_i^2\,E[p(Y)(1-p(Y))]=l^2H\,(p-E[p(Y)^2])=l^2H\,(p-\Phi_2)$. $\blacksquare$

∎

El número $1/H$ se llama **número efectivo** de deudores: con $n$ créditos iguales es $n$; con uno gigante, cercano a 1. Los 100 créditos del banco tienen $H=0{,}02106$, equivalentes a 47,5 créditos iguales, con un mayor del 6,44 %.

> **Laboratorio interactivo: Granularidad: concentra la cartera en pocos deudores y mira el Herfindahl y el capital adicional**
>
> Arranca con 100 deudores iguales (500 M). **Apuesta antes:** si un solo deudor pasa a tener el 10 % de la cartera y los otros 99 se reparten el resto por igual, el capital (cuantil menos pérdida esperada) sobre el de la cartera granular, ¿sube un 5 %, un 25 % o un 80 %? Mueve las dos barras.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-lab-5

La parte propia de la varianza es proporcional a $H$, y el exceso del cuantil sobre el granular también lo es, aproximadamente. El **ajuste de granularidad** (GA, *granularity adjustment*) de primer orden, obtenido por Gordy y por Martin y Wilde a partir de un desarrollo de Gouriéroux, Laurent y Scaillet (se cita), suma al cuantil granular $g(-z_\alpha)$:

$$
GA=-\frac{1}{2\,\phi(y)}\frac{d}{dy}\!\left[\frac{\phi(y)\,v(y)}{g'(y)}\right]_{y=-z_\alpha},\tag{12.12}
$$

con $v(y)=\operatorname{Var}(L_n\mid Y=y)$ y $g(y)=E[L_n\mid Y=y]$. Para deudores iguales, $v$ es proporcional a $H$, así que $GA=H\cdot\gamma$. Con los datos del caso, en unidades de fracción de EAD incumplida, $\gamma=2{,}0$: el exceso sobre los 39,67 M es de unos $H\cdot450$ M. Con $n=100$ iguales ($H=0{,}01$) predice 19,63 % de incumplimientos; el valor exacto es 20 %. Con $n=1\,000$, 17,83 % frente a 17,8 %.

*Diagrama: **Cuantil al 99,9 % contra el número de créditos iguales:** el valor exacto salta por la granularidad de los múltiplos de $1/n$ y el ajuste lo sigue por el medio.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-9))

## Concentración por sector: más de un factor

La otra hipótesis que cae es el factor único. Construcción, comercio y agro no suben y bajan exactamente juntos. Se generaliza a $K$ factores correlacionados, uno por sector $s$:

$$
A_i=\sqrt{\rho_s}\,Y_s+\sqrt{1-\rho_s}\,\varepsilon_i,\qquad i\in s,\quad \operatorname{Corr}(Y_s,Y_t)=r_{st}.\tag{12.13}
$$

En una cartera granular, $L\to\sum_sw_s\,l_s\,p_s(Y_s)$, con la misma demostración del [Teorema 12.6](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-limite) condicionando en el vector. Ya no hay una fórmula para su cuantil, porque depende de cuánto coinciden los años malos de cada sector. Se integra numéricamente o se simula.

**Proposición 12.15** (el caso de un factor es la suma). Si todos los factores son el mismo ($r_{st}=1$), el cuantil de la suma es la suma de los cuantiles por sector: $\sum_sw_sl_s\,p_s(-z_\alpha)$.

**Demostración · [Proposición 12.15](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-comonotono).** Con $Y_s=Y$, la suma es $h(Y)=\sum_sw_sl_sp_s(Y)$, decreciente, así que es el [Teorema 12.12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-aditividad) agrupando deudores por sector. $\blacksquare$

∎

Con correlaciones menores que 1, los malos años no coinciden y el cuantil baja. Esa diferencia es el **beneficio de diversificación** (*diversification benefit*) entre sectores, que la fórmula IRB no reconoce: supone un solo factor y lo que ajusta es la $R$. En la práctica se usan modelos de varios factores para capital interno (**capital económico**, [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html)).

> **Laboratorio interactivo: Dos sectores: separa la cartera en sectores con correlaciones distintas y compara el cuantil con el de un solo factor**
>
> La cartera es de 500 M granular con PD 2 % y LGD 45 % en dos sectores. Arranca con $r=1$ (un solo factor). **Apuesta antes:** dos sectores iguales ($\rho=0{,}15$) con $r=0{,}5$, ¿el cuantil al 99,9 % baja cerca de 5 %, de 20 % o de 40 %? Mueve $r$ y luego cambia las correlaciones de cada sector.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-lab-6

*Diagrama: **Dos sectores granulares:** con factores distintos, la distribución de la pérdida pierde cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-10))

> **En la práctica.** Los bancos con IRB calculan $K$ crédito a crédito en sus motores de capital, y aparte corren modelos de cartera de varios factores para concentración y capital interno. El Open Source Risk Engine (ORE) documenta un [modelo de migración de crédito](https://github.com/OpenSourceRisk/Engine/blob/master/Docs/CreditModel/creditmodel.tex) con factores sistemáticos; en R, el paquete `GCPM` (*Generalized Credit Portfolio Model*) simula modelos de este tipo. Basilea trata la concentración como riesgo del Pilar 2, la revisión del supervisor, porque la fórmula del Pilar 1 supone que no existe. El ajuste de granularidad y los límites por nombre y sector son herramientas habituales allí.

## Ejercicios

**Ejercicio 12.1** ★☆☆. Calcula la PD condicional del caso ($p=0{,}02$, $\rho=0{,}15$) con $y=-1{,}5$.

**Pista.** $c=-2{,}0537$; usa [(12.3)](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#eq:rf12-py).

**Solución.** $(-2{,}0537+1{,}5\sqrt{0{,}15})/\sqrt{0{,}85}=(-2{,}0537+0{,}5809)/0{,}9220=-1{,}5975$; $\Phi=0{,}0551$, el 5,5 %.

**Ejercicio 12.2** ★☆☆. Con LGD 45 % y EAD 500 M, calcula la pérdida esperada, el cuantil al 99,9 % y el capital de la cartera granular.

**Pista.** $q_{0{,}999}=17{,}633\,\%$.

**Solución.** $EL=0{,}02\cdot0{,}45\cdot500=4{,}50$ M; pérdida al 99,9 %: $0{,}17633\cdot0{,}45\cdot500=39{,}67$ M; capital: $39{,}67-4{,}50=35{,}17$ M.

**Ejercicio 12.3** ★★☆. Demuestra que si $\rho\to0$, $X$ converge a la constante $p$, y si $\rho\to1$, a una Bernoulli de parámetro $p$.

**Pista.** Mira $p(y)$ cuando $\rho\to0$ y cuando $\rho\to1$, para $y\ne c$.

**Solución.** Si $\rho\to0$, $p(y)\to\Phi(c)=p$ para todo $y$. Si $\rho\to1$, $\sqrt{1-\rho}\to0$ y el argumento de $\Phi$ tiende a $+\infty$ si $y<c$ y a $-\infty$ si $y>c$: $p(y)\to\mathbf 1_{y<c}$, que vale 1 con probabilidad $\Phi(c)=p$. La convergencia puntual casi segura implica la de distribución.

**Ejercicio 12.4** ★★☆. Con los 100 créditos del banco, ¿cuál es el número efectivo de deudores? ¿Qué $H$ tendría una cartera de 80 créditos iguales y uno que es el 10 % del total?

**Pista.** $H=0{,}02106$; en el segundo caso $H=s^2+(1-s)^2/(n-1)$ con $n=81$.

**Solución.** $1/H=47{,}5$. En el segundo, $0{,}01+0{,}81/80=0{,}02013$, casi igual al de la cartera real.

**Ejercicio 12.5** ★★☆. Calcula $K$ de un crédito a una empresa con PD 4 %, LGD 45 %, $M=2{,}5$, con $R=0{,}1362$ y $b=0{,}0869$.

**Pista.** El argumento de $\Phi$ es $(\Phi^{-1}(0{,}04)+\sqrt R\cdot3{,}0902)/\sqrt{1-R}$, con $\Phi^{-1}(0{,}04)=-1{,}7507$.

**Solución.** $\sqrt R=0{,}3691$; argumento $(-1{,}7507+1{,}1406)/0{,}9294=-0{,}6565$; $\Phi=0{,}2558$. Menos 0,04: 0,2158; por 0,45: 0,0971. Factor de vencimiento: $(1+0)/(1-1{,}5\cdot0{,}0869)=1{,}1499$, así que $K\approx11{,}17\,\%$.

**Ejercicio 12.6** ★★☆. Demuestra que $\operatorname{Cov}(D_i,D_j)=\operatorname{Var}(p(Y))$ para deudores iguales, y por tanto $\rho_D\ge0$.

**Pista.** Condiciona en $Y$ y usa la independencia condicional.

**Solución.** $E[D_iD_j]=E[E[D_iD_j\mid Y]]=E[p(Y)^2]$ y $E[D_i]E[D_j]=(E[p(Y)])^2$. La diferencia es $\operatorname{Var}(p(Y))\ge0$. Dividida por $p(1-p)$ es $\rho_D$.

**Ejercicio 12.7** ★★★. Demuestra que $f$ tiene un único máximo en $\Phi\bigl(\sqrt{1-\rho}\,c/(1-2\rho)\bigr)$ si $\rho<\tfrac12$.

**Pista.** Maximiza el exponente $\tfrac12t^2-\tfrac{1}{2\rho}(\sqrt{1-\rho}\,t-c)^2$ en $t=\Phi^{-1}(x)$, que es creciente en $x$.

**Solución.** El exponente es cuadrático en $t$ con coeficiente $\tfrac12-\tfrac{1-\rho}{2\rho}=-\tfrac{1-2\rho}{2\rho}<0$. Su derivada, $t-\sqrt{1-\rho}(\sqrt{1-\rho}\,t-c)/\rho=0$, da $t=\sqrt{1-\rho}\,c/(1-2\rho)$. Como $t=\Phi^{-1}(x)$ es biyectiva y creciente, el máximo en $x$ es único y es $\Phi(t)$. Si $\rho>\tfrac12$ el coeficiente es positivo y la densidad crece en los dos extremos.

**Ejercicio 12.8** ★★★. Para pesos cualesquiera y LGD distintas, demuestra que $\operatorname{Var}(L_n-E[L_n\mid Y])\le\tfrac14H_n$ y deduce cuántos créditos iguales hacen falta para que la desviación del riesgo propio sea menor que 0,1 % de la EAD.

**Pista.** $H_n=1/n$ con pesos iguales.

**Solución.** La cota sale de la demostración de [Teorema 12.6](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-limite). Para que $\sqrt{H_n/4}\le0{,}001$ hace falta $H_n\le4\cdot10^{-6}$, o sea $n\ge250\,000$. Es una cota: con la PD del caso, $E[p(1-p)]=p-\Phi_2=0{,}0191$ y $l=0{,}45$, la desviación es $l\sqrt{0{,}0191/n}$, y basta $n\ge3\,900$.

## Con la IA

### Prompt para la IA: Defiende la fórmula IRB

```
Actúa como un auditor. Te doy PD, LGD, EAD, M y el tipo de cartera de un crédito. Pídeme que calcule R, b, K y RWA paso a paso, corrige cada paso y después pregúntame qué supuestos del modelo de un factor no se cumplen en esa cartera y en qué dirección se equivocaría el capital. No inventes cifras regulatorias: si dudas de una, dímelo.
```

## La idea clave

Con un factor común y muchos deudores pequeños, la pérdida es $l\,p(Y)$: su media es la PD y su cuantil se obtiene poniendo el factor en su peor nivel. Basilea usa exactamente eso, con la correlación impuesta, un ajuste por vencimiento y la suma crédito a crédito. Los supuestos (un factor y granularidad) son los que hay que vigilar: la concentración por nombre añade capital y la de sectores distintos puede restarlo.

*La correlación no cambia la pérdida esperada de una cartera, pero decide su cola y, con ella, el capital.*

## Pruébate

### Pruébate

- **¿Qué representa $Y$ en el modelo y en qué dirección es malo?**
  Respuesta: El estado común de la economía; es malo cuando baja.
- **¿La PD de un deudor cambia al subir $\rho$?**
  Respuesta: No: el umbral es $\Phi^{-1}(PD)$; cambia la probabilidad de que incumplan juntos.
- **¿Por qué en el límite granular no queda riesgo propio?**
  Respuesta: Porque su varianza, dado el factor, es del orden del Herfindahl y tiende a cero.
- **¿Qué descuenta Basilea del cuantil al 99,9 % para obtener el capital?**
  Respuesta: La pérdida esperada, que va en provisiones y precio.
- **¿Para qué vencimiento coincide la fórmula IRB con el modelo de un factor?**
  Respuesta: Para $M=1$.
- **¿Qué pasa con el cuantil si los sectores tienen factores distintos y correlacionados menos que 1?**
  Respuesta: Baja respecto del de un solo factor.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la LGD en la baja del ciclo (*downturn LGD*) y por qué el supervisor la pide?
   Pista: busca «downturn LGD Basel».
2. ¿Qué capital cuenta como *Tier 1* y *Tier 2* y por qué la cifra del 8 % se reparte entre ellos?
   Pista: busca «Basel III definition of capital».
3. ¿Cómo demuestra Plackett que la derivada de la normal bivariada respecto de la correlación es su densidad?
   Pista: busca «Plackett identity bivariate normal».
4. ¿Qué es el método estándar de riesgo de crédito y cómo pondera un crédito sin calificación?
   Pista: busca «standardised approach credit risk CRE20».
5. ¿Por qué un capital que depende de la PD puede amplificar las recesiones?
   Pista: busca «procyclicality of capital requirements».

## Para saber más

### Para saber más

- [Comité de Basilea: Basilea III, finalización de las reformas (2017)](https://www.bis.org/publications/201712-standards-basel-iii-finalising-post-crisis-reforms.pdf) · las fórmulas IRB vigentes, los pisos y el suelo de salida, en inglés
- [Comité de Basilea: nota explicativa de las funciones IRB (2005)](https://www.bis.org/publications/explanatory-note-basel-ii-irb-risk-weight-functions.pdf) · de dónde salen la correlación y el vencimiento, en inglés
- [Marco de Basilea: capítulo CRE31](https://www.bis.org/basel_framework/chapter/CRE/31.htm) · el texto consolidado de las ponderaciones por riesgo
- [Gordy: A risk-factor model foundation for ratings-based bank capital rules](https://www.federalreserve.gov/pubs/feds/2002/200255/200255pap.pdf) · por qué la fórmula se suma crédito a crédito
- [Modelo de Vasicek (Wikipedia)](https://en.wikipedia.org/wiki/Vasicek_model) · contexto sobre el autor; el artículo trata sobre todo de su modelo de tasas
- [Índice de Herfindahl-Hirschman (Wikipedia)](https://en.wikipedia.org/wiki/Herfindahl%E2%80%93Hirschman_index) · concentración y número efectivo, en inglés
- [SciPy: binom](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.binom.html) · la binomial de la práctica
