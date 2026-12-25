---
titulo: "Riesgo operacional: el enfoque de distribución de pérdidas"
curso: "Matemática del riesgo financiero"
posicion: "Capítulo 15 de 21"
url: https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html
autor: "Alexander A. Ramírez M."
licencia: "CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es)"
---

# Riesgo operacional: el enfoque de distribución de pérdidas

*Un cajero que entrega billetes de más, un fraude con tarjetas, una caída del sistema de pagos, un ataque que cifra los servidores. Banco Ejemplo tiene diez años de estas pérdidas y quiere saber cuánto capital guardar para el año que solo ocurre una vez en mil. El capítulo cuenta cuántas veces pasa y cuánto cuesta cada vez, junta las dos cosas, mira qué dato falta en el registro y pregunta cuánto se puede confiar en la cifra que sale.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html.

El material de Matemática está en proceso de curado: puede tener errores.

El **riesgo operacional** (*operational risk*) es, en la definición del Comité de Basilea, el riesgo de pérdida por procesos internos inadecuados o fallidos, por las personas, por los sistemas o por sucesos externos. Incluye el riesgo legal y excluye el estratégico y el de reputación. No hay un mercado que le ponga precio ni una contraparte que calificar: solo un registro de cosas que salieron mal.

**Observación 15.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Fausto Arismendi** es su director de riesgos. La tabla `rf.operacional()` guarda las pérdidas operacionales de 10 000 dólares o más de 2017 a 2026, en ocho celdas (datos simulados). Arismendi pregunta: ¿cuánto capital hace falta para el peor año de cada mil?

> **Imagínalo así.** Las goteras de un edificio. Las pequeñas son muchas y se arreglan con el presupuesto del mes. La inundación que rompe un piso entero casi nunca pasa, pero es la que decide qué seguro comprar. Y si el conserje solo anota las goteras que llenan más de un balde, la lista no cuenta todo lo que gotea.

## Datos de pérdidas operacionales: umbral de registro, truncamiento y recuperaciones

Un **evento de pérdida** (*loss event*) se anota con su fecha, su celda y su monto. Registrar cada error de cinco dólares costaría más que el error, así que se fija un **umbral de registro** (*collection threshold*): por debajo, no se anota. Eso se llama **truncamiento** (*truncation*) por la izquierda. No es lo mismo que la **censura** (*censoring*), en la que se sabe que algo ocurrió pero no su monto exacto: con truncamiento ni siquiera se sabe cuántas pérdidas faltan.

Hay un segundo detalle. La **pérdida bruta** es la anterior a cualquier **recuperación** (*recovery*): un seguro que paga, un cliente que devuelve un abono erróneo, dinero que se recobra de un estafador. La **pérdida neta** descuenta lo que ya se cobró. Cuál se modela cambia la cifra y la regla del umbral: conviene decidirlo antes de juntar datos.

*Diagrama: **Del suceso a la base.** La base de pérdidas no es el conjunto de lo que pasó, sino de lo que pasó y superó el umbral.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-1))

Con $u$ el umbral y $X$ el monto de una pérdida cualquiera, lo registrado son las pérdidas con $X\ge u$. Esto afecta las dos mitades del modelo, cuántas y de qué tamaño.

**Proposición 15.2** (lo que se ve de un modelo de frecuencia y severidad). Sea $N\sim\mathrm{Poisson}(\lambda)$ el número de pérdidas de un año y $X_1,X_2,\dots$ sus montos, independientes de $N$, con la misma ley continua y $p=P(X\ge u)>0$. Entonces el número de pérdidas registradas $M=\#\{i\le N: X_i\ge u\}$ es $\mathrm{Poisson}(\lambda p)$, y sus montos son independientes de $M$, con la ley de $X$ condicionada a $X\ge u$.

**Demostración · [Proposición 15.2](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-adelgazamiento).** Condicionando en $N=n$, cada pérdida se registra o no, independientemente, con probabilidad $p$: $M$ es binomial $(n,p)$ y, dado cuáles se registran, los montos registrados son independientes con la ley condicionada y los no registrados con la otra. Sea $A$ un suceso sobre los primeros $m$ montos registrados. Entonces

$$
P(M=m,\,A)=\sum_{n\ge m}e^{-\lambda}\frac{\lambda^n}{n!}\binom{n}{m}p^m(1-p)^{n-m}\,P^\ast(A)
=e^{-\lambda}\frac{(\lambda p)^m}{m!}P^\ast(A)\sum_{k\ge0}\frac{(\lambda(1-p))^k}{k!},
$$

donde $P^\ast(A)$ es la probabilidad de $A$ con montos independientes de ley $X\mid X\ge u$. La suma vale $e^{\lambda(1-p)}$, así que $P(M=m,A)=e^{-\lambda p}\frac{(\lambda p)^m}{m!}P^\ast(A)$. $\blacksquare$

∎

Ese resultado es el **adelgazamiento** (*thinning*) de un [proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html). La consecuencia práctica: si se conoce la ley de $X$, la frecuencia total es la registrada dividida entre $p$.

En Banco Ejemplo hay **371 registros** en diez años, 37,1 al año. La media es de 109 253 dólares, la mediana de 40 500 y la mayor de **1 614 902**. Entre todas suman 40,5 millones de dólares.

*Diagrama: **El histograma se corta en seco.** A la izquierda de 10 000 no hay barras, pero eso no significa que no hubiera pérdidas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-2))

## El LDA: frecuencia por severidad por línea de negocio y tipo de evento (el modelo colectivo y Panjer están en Teoría del riesgo, cap. 7)

El **LDA** (*loss distribution approach*, enfoque de distribución de pérdidas) parte el riesgo en **celdas**. En la clasificación de [Basilea II](https://www.bis.org/publications/200606-standards-basel-ii-international-convergence-capital-measurement-and-capital-standards-revised-framework.pdf) (anexos 8 y 9) se cruzan ocho líneas de negocio con siete tipos de evento (fraude interno, fraude externo, prácticas laborales, clientes y productos, daños a activos, caídas de sistemas y errores de ejecución). Banco Ejemplo agrupa en ocho celdas, numeradas del 1 al 8.

*Diagrama: **Las ocho celdas.** Cuántos registros y cuánto suma cada una. Con 16 a 122 registros por celda, cada ajuste se hace con pocos datos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-4))

**Definición 15.3** (pérdida anual de una celda). La pérdida anual de la celda $c$ es la suma compuesta

$$
S_c=X_{c,1}+X_{c,2}+\cdots+X_{c,N_c},\tag{15.1}
$$

donde la **frecuencia** $N_c$ es el número de eventos del año y la **severidad** $X_{c,i}$ es el monto de cada uno; los montos son independientes entre sí y de $N_c$.

Es el [modelo colectivo](https://aaramirez.github.io/mate-teoria-del-riesgo/07-modelo-colectivo.html) de los seguros, con los eventos en el lugar de los siniestros. Si $N\sim\mathrm{Poisson}(\lambda)$,

$$
E[S]=\lambda E[X],\qquad\operatorname{Var}(S)=\lambda E[X^2].\tag{15.2}
$$

La primera sale de condicionar en $N$: $E[S\mid N]=N\,E[X]$. La segunda, de la varianza total, $\operatorname{Var}(S)=E[N]\operatorname{Var}(X)+\operatorname{Var}(N)(E[X])^2$, con $E[N]=\operatorname{Var}(N)=\lambda$. La distribución entera se obtiene por la recursión de Panjer, por la **transformada rápida de Fourier** (**FFT**, *fast Fourier transform*) o por simulación.

*Diagrama: **El LDA de punta a punta.** Dos ajustes por celda, una combinación y un cuantil; al final, las celdas se suman de alguna manera.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-3))

El capital es un cuantil alto de la pérdida anual, el 99,9 %: la pérdida que solo se supera un año de cada mil.

> **Laboratorio interactivo: Frecuencia y severidad: elige la frecuencia anual y la cola de la severidad y mira la distribución de pérdidas anuales y su percentil 99,9 %**
>
> La severidad es una lognormal con mediana de 15 000 dólares; $\sigma$ mide lo pesada que es la cola. **Apuesta antes**: si $\sigma$ pasa de 1,8 a 2,2, ¿por cuánto se multiplica el percentil 99,9 %? Después mueve la frecuencia y compara.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-lab-1

## Severidad con colas pesadas: lognormal, Pareto generalizada y el ajuste por máxima verosimilitud con datos truncados

Las severidades operacionales tienen **cola pesada** (*heavy tail*): los montos grandes son mucho más probables que con una ley de cola ligera como la exponencial. Las dos candidatas habituales son la **lognormal** ($\ln X\sim N(\mu,\sigma^2)$) y la **Pareto generalizada** (**GPD**, *generalized Pareto distribution*) para los excesos sobre un umbral alto, con forma $\xi$ y escala $\beta$, que ya se vio en [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html):

$$
P(X-t>y\mid X>t)\approx\Bigl(1+\frac{\xi y}{\beta}\Bigr)^{-1/\xi},\qquad y\ge0 .\tag{15.3}
$$

Los parámetros se estiman por [máxima verosimilitud](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html), pero los datos no son una muestra de $X$: son una muestra de $X\mid X\ge u$.

**Teorema 15.4** (verosimilitud con datos truncados). Si $x_1,\dots,x_n\ge u$ son independientes con la ley de $X\mid X\ge u$, y $X$ tiene densidad $f_\theta$ y distribución $F_\theta$, la log-verosimilitud es

$$
\ell(\theta)=\sum_{i=1}^n\ln f_\theta(x_i)-n\ln\bigl[1-F_\theta(u)\bigr].\tag{15.4}
$$

Para la lognormal, con $y_i=\ln x_i$,

$$
\ell(\mu,\sigma)=-\sum_{i=1}^n\frac{(y_i-\mu)^2}{2\sigma^2}-n\ln\sigma-n\ln\Phi\Bigl(\frac{\mu-\ln u}{\sigma}\Bigr)+\text{constante}.\tag{15.5}
$$

**Demostración · [Teorema 15.4](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-verosimilitud).** Para $x\ge u$, $P(X\le x\mid X\ge u)=\frac{F_\theta(x)-F_\theta(u)}{1-F_\theta(u)}$; derivando, la densidad condicionada es $f_\theta(x)/[1-F_\theta(u)]$. La log-verosimilitud de la muestra es la suma de sus logaritmos. Para la lognormal, $f(x)=\frac{1}{x\sigma\sqrt{2\pi}}e^{-(\ln x-\mu)^2/2\sigma^2}$ y $1-F(u)=1-\Phi\bigl(\frac{\ln u-\mu}{\sigma}\bigr)=\Phi\bigl(\frac{\mu-\ln u}{\sigma}\bigr)$. Los términos $-\ln x_i$ y $-\frac12\ln2\pi$ no dependen de $(\mu,\sigma)$. $\blacksquare$

∎

El máximo no tiene fórmula cerrada y se busca numéricamente. **Quien ignora el umbral** usa solo el primer sumatorio y obtiene la media y la desviación de los $y_i$: la lognormal ingenua.

> **Laboratorio interactivo: Datos truncados: ajusta una lognormal ignorando el umbral de registro y teniéndolo en cuenta, y mira cómo cambia la cola**
>
> El histograma son los registros de Banco Ejemplo. **Apuesta antes**: ¿qué ajuste pide más capital, y cuánto más? Pulsa «Ajustar» y después sube el umbral para mirar la estabilidad de cada método.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-lab-2

*Diagrama: **Las dos lognormales.** La ingenua cree que no existe nada bajo el umbral y se aprieta dentro de lo observado; la truncada reparte parte de su masa donde no hay datos y estira la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-5))

Los datos de Banco Ejemplo dan $\mu=10{,}798$ y $\sigma=1{,}111$ ignorando el umbral, y $\mu=9{,}917$ y $\sigma=1{,}623$ con truncamiento. Con este último, la probabilidad de superar 10 000 dólares es 0,668, así que la frecuencia total es $37{,}1/0{,}668=55{,}5$ pérdidas al año, no 37,1. El cálculo exacto por FFT, el de los laboratorios, da un percentil 99,9 % de **8,4 millones** ignorando el umbral y de **21,2 millones** teniéndolo en cuenta.

Ahora se puede destapar el modelo que generó los datos: $\lambda=60$, $\mu=\ln15\,000$, $\sigma=1{,}8$ (el punto de partida del primer laboratorio). Su capital exacto es de 31,2 millones. Ni el ajuste correcto lo alcanza, con 371 datos.

**Observación 15.5** (exacto y simulado). Esas cifras no salen de simular años: la FFT calcula la distribución de la suma sin muestreo, salvo la discretización de los montos. Un cuantil 99,9 % simulado se apoya en muy pocas realizaciones (con 10 000 años, unas diez) y se mueve de una simulación a otra; la práctica de abajo lo mide.

La GPD solo usa lo que supera un umbral alto $t$, donde el truncamiento ya no estorba. Con los mismos 371 registros, el capital (aproximación de la sección siguiente) depende mucho de $t$: con los 74 excesos sobre 115 000 sale $\xi=0{,}57$ y 39,3 millones; con 37 sobre 232 000, $\xi=0{,}15$ y 5,5 millones; con 19 sobre 456 000, $\xi=-0{,}74$, una severidad **acotada**, y 1,7 millones. La cola no se ve en los datos: se supone.

### Práctica (en la terminal): Simula en NumPy diez mil años de pérdidas operacionales con frecuencia Poisson y severidad lognormal, y calcula el percentil 99,9 % con su intervalo *bootstrap*

Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `perdidas_anuales.py`.

```
"""Cap. 15: percentil 99,9 % de la pérdida operacional anual con 10 000 años simulados. Uso: python perdidas_anuales.py"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import optimize, stats

import rf

U = 10_000                                   # umbral de registro, en dólares
datos = rf.operacional()["monto"].to_numpy(float)
rng = np.random.default_rng(2026)

def ajusta(x):
    """Lognormal truncada en U por máxima verosimilitud: (mu, sigma, frecuencia anual total)."""
    lx = np.log(x)

    def nll(q):
        if q[1] <= 0:
            return 1e12
        return -(stats.norm.logpdf(lx, *q) - stats.norm.logsf(np.log(U), *q)).sum()

    mu, s = optimize.minimize(nll, [10, 1.5], method="Nelder-Mead").x
    return mu, s, len(x) / 10 / stats.norm.sf((np.log(U) - mu) / s)

def simula(mu, s, lam, anios):
    n = rng.poisson(lam, anios)              # número de pérdidas de cada año
    x = rng.lognormal(mu, s, n.sum())        # una severidad por pérdida
    return np.bincount(np.repeat(np.arange(anios), n), x, anios)

mu, s, lam = ajusta(datos)
total = simula(mu, s, lam, 10_000)
q = np.quantile(total, 0.999)
print(f"ajuste: mu = {mu:.3f}, sigma = {s:.3f}, {lam:.1f} pérdidas al año")
print(f"pérdida anual media {total.mean() / 1e6:.2f} M; percentil 99,9 %: {q / 1e6:.1f} M")

# 1) ¿cuánto se mueve el percentil por haber simulado solo 10 000 años?
rep = [np.quantile(rng.choice(total, total.size), 0.999) for _ in range(2000)]
a, b = np.percentile(rep, [2.5, 97.5])
print(f"bootstrap de los años simulados, 95 %: de {a / 1e6:.1f} a {b / 1e6:.1f} M")

# 2) ¿y por haber ajustado el modelo con solo 371 pérdidas?
rep2 = []
for _ in range(200):
    p = ajusta(rng.choice(datos, datos.size))
    rep2.append(np.quantile(simula(*p, 10_000), 0.999))
c, d = np.percentile(rep2, [2.5, 97.5])
print(f"bootstrap de las pérdidas registradas, 95 %: de {c / 1e6:.1f} a {d / 1e6:.1f} M")

plt.hist(np.log10(total), bins=60, color="#7a8aa0")
for v, col, t in ((total.mean(), "green", "media"), (q, "red", "99,9 %")):
    plt.axvline(np.log10(v), color=col, label=t)
plt.axvspan(np.log10(c), np.log10(d), color="red", alpha=0.15)
plt.xlabel("log10 de la pérdida anual (dólares)")
plt.legend()
plt.savefig("perdidas_anuales.png", dpi=150)
plt.show()
```

2. Córrelo (tarda menos de un minuto).

```
python perdidas_anuales.py
```

Imprime una media de 4,20 millones y un percentil 99,9 % de **19,1 millones** (el exacto del mismo modelo es 21,2). El intervalo por remuestrear los años simulados va de 17,4 a 21,5 millones; el que remuestrea las 371 pérdidas y vuelve a ajustar, de **11,4 a 37,1 millones**.

**Qué observar:** lo ancho que es el intervalo comparado con el valor. El primero se achica con más simulaciones; el segundo solo con más datos, y el banco no los tiene. El método está en [remuestreo](https://aaramirez.github.io/mate-inferencia/12-remuestreo.html).

## La aproximación de un solo siniestro grande para el cuantil al 99,9 % (las distribuciones subexponenciales están en Teoría del riesgo)

Con colas pesadas, un año muy malo no suele ser muchos eventos grandes a la vez: suele ser **uno enorme**. Eso es la **subexponencialidad** (*subexponentiality*), estudiada en [ruina con colas pesadas](https://aaramirez.github.io/mate-teoria-del-riesgo/14-ruina-con-colas-pesadas.html). La lognormal y la GPD con $\xi>0$ son subexponenciales.

**Definición 15.6** (severidad subexponencial). $X\ge0$, con cola $\bar F(x)=P(X>x)>0$, es subexponencial si $P(X_1+X_2>x)/\bar F(x)\to2$ cuando $x\to\infty$, con $X_1,X_2$ copias independientes.

De la definición se siguen, para una severidad subexponencial, dos hechos que se usan aquí sin demostrar: **(i)** para cada $n$, $P(X_1+\cdots+X_n>x)/\bar F(x)\to n$; **(ii)** la cota de Kesten: para todo $\varepsilon>0$ hay un $K$ tal que ese cociente es a lo sumo $K(1+\varepsilon)^n$ para todo $n$ y $x$.

**Teorema 15.7** (aproximación de un solo siniestro). Sea $S=X_1+\cdots+X_N$, con $N\sim\mathrm{Poisson}(\lambda)$ y $X$ subexponencial y con distribución continua y estrictamente creciente en $(0,\infty)$. Entonces

$$
P(S>x)\sim\lambda\,\bar F(x)\quad(x\to\infty).\tag{15.6}
$$

Sea $y(s)=\bar F^{-1}(s)$. Si además $y(s\,c_s)/y(s)\to1$ siempre que $c_s\to1$ cuando $s\to0$, entonces

$$
\operatorname{VaR}_\alpha(S)\sim y\Bigl(\frac{1-\alpha}{\lambda}\Bigr)=F^{-1}\Bigl(1-\frac{1-\alpha}{\lambda}\Bigr)\quad(\alpha\to1).\tag{15.7}
$$

La lognormal y la GPD con $\xi>0$ cumplen la condición.

**Demostración · [Teorema 15.7](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-sla).** **Cola.** Condicionando en $N$,

$$
\frac{P(S>x)}{\bar F(x)}=\sum_{n\ge1}e^{-\lambda}\frac{\lambda^n}{n!}\,\frac{P(X_1+\cdots+X_n>x)}{\bar F(x)}.
$$

Cada término tiende a $n$ por (i). Por (ii) está dominado por $e^{-\lambda}\frac{\lambda^n}{n!}K(1+\varepsilon)^n$, cuya suma $Ke^{\lambda\varepsilon}$ es finita. Por convergencia dominada, el límite es $\sum_n e^{-\lambda}\frac{\lambda^n}{n!}n=\lambda$.

**Cuantil.** Sea $t=1-\alpha$ y $x_t=\operatorname{VaR}_\alpha(S)$. Como $X$ es continua, $S$ lo es en $(0,\infty)$, y para $t<1-e^{-\lambda}$ se tiene $P(S>x_t)=t$; además $x_t\to\infty$ cuando $t\to0$. Por la primera parte, $t=\bar F(x_t)\,r_t$ con $r_t\to\lambda$. Entonces $x_t=y(t/r_t)=y\bigl(\tfrac t\lambda\cdot\tfrac{\lambda}{r_t}\bigr)$ con $\lambda/r_t\to1$, y la condición, con $s=t/\lambda$, da $x_t/y(t/\lambda)\to1$.

**Las dos leyes.** Para la lognormal, $y(s)=e^{\mu+\sigma z(s)}$ con $z(s)=\Phi^{-1}(1-s)$, y $z'(s)=-1/\phi(z(s))$. La desigualdad de Mills, $1-\Phi(z)\le\phi(z)/z$, da $\phi(z(v))\ge v\,z(v)$. Entonces $|z(sc)-z(s)|\le\bigl|\int_s^{sc}\frac{dv}{v\,z(v)}\bigr|\le\frac{|\ln c|}{\min z}$, con el mínimo tomado entre $s$ y $sc$. Si $c\to1$ y $s\to0$, el mínimo crece sin cota y $\ln c\to0$: el cociente $y(sc)/y(s)\to1$. Para la GPD, $y(s)=t_0+\frac{\beta}{\xi}\bigl[(s/s_0)^{-\xi}-1\bigr]$, y $y(sc)/y(s)\to c^{-\xi}\to1$ cuando $c\to1$. $\blacksquare$

∎

La fórmula [(15.7)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-slaq) dice que el capital es el cuantil de **una sola** severidad, a un nivel tanto más alto cuanto mayor es $\lambda$. Böcker y Klüppelberg (2005) estudiaron la aproximación simple, y Böcker y Sprittulla (2006) la refinaron para severidades de media finita, con lo que el error baja mucho. Aquí se usa una corrección habitual, que suma la media de los demás eventos: $\operatorname{VaR}_\alpha(S)\approx y\bigl(\tfrac{1-\alpha}{\lambda}\bigr)+(\lambda-1)E[X]$ (se cita). El resultado es asintótico: no promete nada para un $\alpha$ concreto.

> **Laboratorio interactivo: Un solo siniestro grande: compara el cuantil exacto con la aproximación subexponencial al engrosar la cola**
>
> **Apuesta antes**: al subir $\sigma$, ¿la aproximación simple se acerca, se aleja o queda igual de lejos? Compara en varios valores de $\sigma$; la línea de 1 es la igualdad.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-lab-3

*Diagrama: **Un año mediano y un año de la cola**, simulados con el modelo ajustado. En el año malo, casi todo el total es una sola pérdida.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-6))

En simulaciones del modelo ajustado, en los años que están en el 0,1 % peor la mayor pérdida es en promedio el 81 % del total; en un año mediano, el 21 %. Con $\sigma=1$ en la misma frecuencia, el 29 % en la cola: ahí el total sí se hace de muchos eventos.

El cuantil exacto del modelo truncado es 21,2 millones; la fórmula simple da 16,6, y con la corrección de la media, 20,7, a 2,3 % del exacto. Para el modelo verdadero, el exacto es 31,2; la fórmula simple, 26,3, y la corregida, 30,8, a 1,3 %.

## Escenarios de expertos: de «un evento de este tamaño cada tantos años» a una distribución, y su combinación con los datos por métodos bayesianos o de credibilidad (la credibilidad está en Teoría del riesgo)

Los datos internos no contienen lo que todavía no ha pasado. Por eso se pregunta a quienes conocen el proceso: «¿cada cuántos años esperas una pérdida de 5 millones o más?». Esa frase es un **escenario** (*scenario*), y se convierte en una ecuación sobre la cola. Si la frecuencia es $\lambda$ y la severidad tiene cola $\bar F_\theta$, el número de eventos mayores que $x$ por año es, por [Proposición 15.2](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-adelgazamiento), Poisson de media $\lambda\bar F_\theta(x)$. «Una vez cada $d$ años» es

$$
\lambda\,\bar F_\theta(x)=\frac1d .\tag{15.8}
$$

**Proposición 15.8** (escenario en una lognormal). Con $\lambda d>1$ y $z=\Phi^{-1}\bigl(1-\tfrac{1}{\lambda d}\bigr)$, la ecuación [(15.8)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-escenario) se resuelve con $\mu=\ln x-\sigma z$ si se fija $\sigma$, y con $\sigma=(\ln x-\mu)/z$ si se fija $\mu<\ln x$ y $z>0$.

**Demostración · [Proposición 15.8](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-escenario-ln).** $\bar F(x)=1-\Phi\bigl(\frac{\ln x-\mu}{\sigma}\bigr)=\frac{1}{\lambda d}$ equivale a $\frac{\ln x-\mu}{\sigma}=z$ porque $\Phi$ es estrictamente creciente. Se despeja $\mu$ o $\sigma$; la segunda es positiva si $\ln x>\mu$ y $z>0$. $\blacksquare$

∎

Una frase da una ecuación para dos parámetros: hay que elegir cuál absorbe el escenario (o usar dos frases). Para combinar con los datos, el marco bayesiano trata el parámetro como incierto; el experto aporta la distribución previa y los datos la actualizan.

**Teorema 15.9** (dos actualizaciones conjugadas). (a) Si $\lambda\sim\mathrm{Gamma}(a,b)$ (densidad $\propto\lambda^{a-1}e^{-b\lambda}$) y en $T$ años se ven $n$ eventos Poisson, la posterior es $\mathrm{Gamma}(a+n,b+T)$. (b) Si $\mu\sim N(m_0,\tau^2)$ y $y_1,\dots,y_n\sim N(\mu,\sigma^2)$ con $\sigma$ conocida, la posterior de $\mu$ es normal con media

$$
Z\,\bar y+(1-Z)\,m_0,\qquad Z=\frac{n}{n+\sigma^2/\tau^2}.\tag{15.9}
$$

**Demostración · [Teorema 15.9](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-conjugadas).** (a) La posterior es proporcional a $\lambda^{a-1}e^{-b\lambda}\cdot\frac{(\lambda T)^n}{n!}e^{-\lambda T}\propto\lambda^{a+n-1}e^{-(b+T)\lambda}$. (b) El exponente de la posterior es $-\frac{(\mu-m_0)^2}{2\tau^2}-\sum_i\frac{(y_i-\mu)^2}{2\sigma^2}$. Como función de $\mu$ es una parábola: el coeficiente de $\mu^2$ es $-\frac12\bigl(\tau^{-2}+n\sigma^{-2}\bigr)$ y el de $\mu$, $m_0\tau^{-2}+n\bar y\sigma^{-2}$. Completando el cuadrado, es normal con precisión $P=\tau^{-2}+n\sigma^{-2}$ y media $(m_0\tau^{-2}+n\bar y\sigma^{-2})/P$. Multiplicando numerador y denominador por $\sigma^2$ sale [(15.9)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-credibilidad). $\blacksquare$

∎

$Z$ es el **factor de credibilidad** (*credibility factor*) de [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/09-teoria-de-la-credibilidad.html): pocos datos o un experto seguro ($\tau$ pequeño) pesan hacia el experto. Con datos truncados la posterior ya no es conjugada, pero la fórmula ponderada sigue siendo la regla de trabajo, como en el laboratorio.

*Diagrama: **Del experto al capital.** La frase se vuelve un parámetro; el parámetro se mezcla con el de los datos y se recalcula el cuantil.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-7))

> **Laboratorio interactivo: Escenario de experto: traduce «un evento de este tamaño cada veinte años» en parámetros de la severidad y mira su efecto en el capital**
>
> Arranca en «5 millones o más cada 20 años» (un supuesto del ejemplo, no un dato). **Apuesta antes**: según el ajuste a los datos, ¿cada cuántos años pasa algo así? Después cambia qué parámetro absorbe el escenario y el peso de los datos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-lab-4

El experto de Arismendi no discute con los datos en lo que estos ven, sino en la cola: allí los datos casi no dicen nada. Un escenario debe quedar escrito con su autor, su fecha y su razón.

## Agregar las celdas: comonotonía, independencia y cópulas

Cada celda tiene su $S_c$, y el banco necesita el total $S=\sum_c S_c$. La respuesta depende de cómo se muevan juntas, y los datos de diez años apenas lo dicen. Los tres casos habituales:

**Definición 15.10** (comonotonía). $S_1,\dots,S_C$ son **comonótonas** (*comonotonic*) si $S_c=q_c(U)$ para una misma $U$ uniforme, con $q_c$ el cuantil de $S_c$: todas tienen su año malo a la vez.

**Teorema 15.11** (el VaR de una suma comonótona). Si $S_1,\dots,S_C$ son comonótonas, $\operatorname{VaR}_\alpha(S)=\sum_c\operatorname{VaR}_\alpha(S_c)$.

**Demostración · [Teorema 15.11](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-suma-com).** $S=g(U)$ con $g=\sum_c q_c$, no decreciente y continua por la izquierda (lo son los cuantiles). Para $g$ así, $\{u:g(u)\le x\}$ es un intervalo $(0,u_x]$ (con extremos según corresponda), y $g(u)\le x$ equivale a $u\le u_x$, luego $P(g(U)\le x)=u_x$. El menor $x$ con $u_x\ge\alpha$ es $g(\alpha)$: si $x\ge g(\alpha)$, entonces $u_x\ge\alpha$; si $u_x\ge\alpha$, entonces $g(\alpha)\le g(u_x)\le x$. $\blacksquare$

∎

**Teorema 15.12** (suma de Poisson compuestas independientes). Si las $S_c$ son independientes, Poisson $\lambda_c$ con severidad $F_c$, entonces $S$ es Poisson compuesta con $\lambda=\sum_c\lambda_c$ y severidad $F=\sum_c(\lambda_c/\lambda)F_c$.

**Demostración · [Teorema 15.12](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-suma-ind).** La función característica de $S_c$ es $\exp\{\lambda_c(\varphi_c(t)-1)\}$, con $\varphi_c$ la de la severidad. Por independencia, la de $S$ es $\exp\bigl\{\sum_c\lambda_c(\varphi_c(t)-1)\bigr\}=\exp\{\lambda(\varphi(t)-1)\}$ con $\varphi=\sum_c(\lambda_c/\lambda)\varphi_c$, que es la característica de la mezcla $F$. $\blacksquare$

∎

Las celdas intermedias usan una **cópula** (*copula*), que separa las marginales de la dependencia: se simula un vector uniforme dependiente $(U_1,\dots,U_C)$ y $S=\sum_c q_c(U_c)$. La mecánica está en [Simulación](https://aaramirez.github.io/mate-simulacion/05-vectores-y-dependencia.html) y en el [cap. 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html). La [cópula t](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html) agrega **dependencia de cola**: los años malos tienden a coincidir aunque la correlación sea baja. La comonotonía tampoco es un tope seguro, porque el VaR no es subaditivo ([medidas coherentes](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html)).

Para el laboratorio, cada celda es una lognormal truncada con la $\sigma$ común de 1,623 y su propia $\mu_c$ y $\lambda_c$. Con ajustes libres de dos parámetros por celda, $\sigma$ iría de 0,94 a 2,81 y la celda 6, con 25 registros, pediría 26,2 millones, más que el capital de todo el banco junto.

> **Laboratorio interactivo: Celdas juntas: suma ocho celdas comonótonas, independientes o con cópula t y mira el capital total**
>
> **Apuesta antes**: el capital con celdas independientes, ¿qué fracción es del de las comonótonas? Calcula cada caso y sube $\rho$.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-lab-5

*Diagrama: **La dependencia decide el total.** Mismas ocho celdas: de 22,4 a 59,4 millones.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-8))

El capital sin dependencia (22,4 millones) queda cerca del de ajustar todo como una sola celda (21,2): sumar Poisson independientes es casi lo mismo. Las comonótonas dan 59,4; la cópula t(4) con $\rho=0{,}3$, 39,3 millones (simulado). Con los datos de Banco Ejemplo no se puede distinguir entre ellas: la correlación entre celdas se vuelve un supuesto de gestión.

## Ciberriesgo con FAIR: la frecuencia de eventos de pérdida como frecuencia de amenaza por vulnerabilidad, la magnitud como pérdidas primarias y secundarias, estimaciones de expertos en distribuciones PERT y la curva de excedencia por simulación de Monte Carlo

El **ciberriesgo** (*cyber risk*) casi no tiene historia propia utilizable. **FAIR** (*Factor Analysis of Information Risk*, análisis factorial del riesgo de la información) es un marco que descompone el riesgo en piezas que un experto sí puede estimar. La **frecuencia de eventos de pérdida** (**LEF**, *loss event frequency*) es la **frecuencia de amenaza** (**TEF**, *threat event frequency*) por la **vulnerabilidad** (*vulnerability*), la probabilidad de que un intento acabe en daño. La **magnitud** (**LM**, *loss magnitude*) suma la **pérdida primaria** (respuesta, recuperación, parada del servicio) y la **secundaria** (multas, demandas, clientes que se van), que solo ocurre a veces.

*Diagrama: **El árbol de FAIR.** Cada hoja se estima por separado y la simulación las combina.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-9))

Como el experto no da un número único, estima un **mínimo**, un **más probable** y un **máximo**, que se convierten en una **distribución PERT** (*PERT distribution*; las siglas vienen de *Program Evaluation and Review Technique*, la técnica de planificación de proyectos donde nació): una beta estirada a $[a,c]$ con moda $m$ y parámetros

$$
\alpha=1+4\,\frac{m-a}{c-a},\qquad\beta=1+4\,\frac{c-m}{c-a}.\tag{15.10}
$$

**Teorema 15.13** (FAIR es un modelo compuesto). Sea $T$ el número de intentos al año, $\mathrm{Poisson}(\tau)$; cada intento acaba en evento con probabilidad $v$, independientemente, y cada evento cuesta $X=P+B\,Q$, con $P$ la pérdida primaria, $B$ Bernoulli $(\pi)$ y $Q$ la secundaria, independientes. Entonces la pérdida anual es Poisson compuesta con $\lambda=\tau v$, y

$$
E[S]=\tau v\,\bigl(E[P]+\pi E[Q]\bigr).\tag{15.11}
$$

La PERT de parámetros $(a,m,c)$ tiene media $(a+4m+c)/6$.

**Demostración · [Teorema 15.13](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-fair).** Los eventos son los intentos que prosperan: por [Proposición 15.2](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-adelgazamiento) (marca «éxito» con probabilidad $v$ en lugar de «supera $u$») su número es $\mathrm{Poisson}(\tau v)$ y sus costos son independientes de ese número, que es justo [(15.1)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-compuesta). Con [(15.2)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-momentos), $E[S]=\tau v\,E[X]$ y, por independencia, $E[X]=E[P]+E[B]E[Q]=E[P]+\pi E[Q]$. Para la PERT: la media de una beta $(\alpha,\beta)$ es $\alpha/(\alpha+\beta)$ y $\alpha+\beta=2+4=6$. La media en $[a,c]$ es $a+(c-a)\alpha/6=a+\frac{(c-a)+4(m-a)}{6}=\frac{a+4m+c}{6}$. $\blacksquare$

∎

Cuando $\tau$, $v$ y $\pi$ son también inciertos (y en FAIR lo son), se sortean en cada año simulado y la pérdida es una mezcla de compuestas. Si son independientes entre sí, la media es [(15.11)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-eal) con sus esperanzas, por la propiedad de la torre. El resultado se lee en la **curva de excedencia** (*loss exceedance curve*): $P(S>x)$ para cada $x$.

*Diagrama: **La simulación FAIR, año por año.** Primero lo incierto del año, después cuántos incidentes y cuánto cuesta cada uno.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-11))

### Práctica (en la terminal): Cuantifica en Python con FAIR el riesgo de un incidente de *ransomware*: frecuencia de amenaza, vulnerabilidad y pérdidas primarias y secundarias como distribuciones PERT de mínimo, más probable y máximo, y diez mil años simulados con semilla

Las estimaciones de este programa son **supuestos del ejemplo** (un *ransomware* cifra datos y pide rescate), no datos del banco. Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
```

1. Guarda este programa como `fair_ransomware.py`.

```
"""Cap. 15: FAIR para un incidente de ransomware, con distribuciones PERT. Uso: python fair_ransomware.py"""
import matplotlib.pyplot as plt
import numpy as np

ANIOS = 10_000
rng = np.random.default_rng(2026)

def pert(minimo, moda, maximo, n):
    """PERT(mínimo, más probable, máximo): una beta estirada a [mínimo, máximo]."""
    a = 1 + 4 * (moda - minimo) / (maximo - minimo)
    b = 1 + 4 * (maximo - moda) / (maximo - minimo)
    return minimo + (maximo - minimo) * rng.beta(a, b, n)

# Estimaciones de los expertos (mínimo, más probable, máximo); montos en millones de dólares
TEF = (0.5, 2, 6)              # intentos serios al año (frecuencia de amenaza)
VULN = (0.1, 0.25, 0.5)        # probabilidad de que un intento acabe en incidente
PRIMARIA = (0.2, 0.8, 4)       # respuesta, recuperación e interrupción por incidente
PROB_SEC = (0.1, 0.3, 0.6)     # probabilidad de que haya pérdidas secundarias
SECUNDARIA = (0.5, 2, 12)      # multas, demandas, clientes perdidos

def simula(factor_vuln=1.0):
    """Pérdida anual (M) de ANIOS años; factor_vuln = 0.5 es un control que deja la vulnerabilidad a la mitad."""
    tef = pert(*TEF, ANIOS)
    v = pert(*VULN, ANIOS) * factor_vuln
    ps = pert(*PROB_SEC, ANIOS)
    n = rng.poisson(tef * v)                       # incidentes (eventos de pérdida) de cada año
    anio = np.repeat(np.arange(ANIOS), n)
    k = n.sum()
    x = pert(*PRIMARIA, k) + (rng.random(k) < ps[anio]) * pert(*SECUNDARIA, k)
    return np.bincount(anio, x, ANIOS)

for nombre, f in (("sin el control", 1.0), ("con el control", 0.5)):
    rng = np.random.default_rng(2026)              # los dos escenarios usan la misma semilla
    t = simula(f)
    print(f"{nombre}: esperada {t.mean():.2f} M; mediana {np.median(t):.2f} M; P95 {np.percentile(t, 95):.2f} M; "
          f"P99 {np.percentile(t, 99):.2f} M; sin incidentes {100 * np.mean(t == 0):.0f} %; más de 5 M {100 * np.mean(t > 5):.1f} %")
    orden = np.sort(t)
    plt.step(orden, 1 - np.arange(1, ANIOS + 1) / ANIOS, where="post", label=nombre)

plt.xlabel("pérdida anual x (M)")
plt.ylabel("P(pérdida > x)")
plt.xlim(0, 20)
plt.legend()
plt.savefig("fair_ransomware.png", dpi=150)
plt.show()
```

2. Córrelo.

```
python fair_ransomware.py
```

Sin el control: pérdida esperada 1,51 millones, P95 7,35 y P99 11,83; más de la mitad de los años (56 %) sin incidentes. Con la vulnerabilidad a la mitad: esperada 0,74, P95 4,73, P99 8,24 y 74 % de años sin incidentes. La probabilidad de perder más de 5 millones baja de 10,6 % a 4,6 %.

**Qué observar:** la pérdida anual esperada frente al percentil 95 (casi cinco veces) y cuánto baja la curva de excedencia con el control. El ahorro esperado, unos 0,77 millones al año, es la cifra que se compara con el costo del control; la mediana es cero y no sirve para decidir.

## Por qué Basilea dejó los modelos internos: la inestabilidad del cuantil y el nuevo método estándar

El marco de Basilea II permitió a los bancos calcular el capital operacional con modelos propios (**AMA**, *advanced measurement approaches*), casi siempre LDA. El capital es un cuantil 99,9 % de una pérdida anual estimado con pocos datos. ¿Cuánto se mueve con un solo dato?

> **Laboratorio interactivo: Inestabilidad del cuantil: reestima el modelo quitando o agregando la mayor pérdida y mira el capital saltar**
>
> El punto de partida es el ajuste truncado de Banco Ejemplo. **Apuesta antes**: si quitas la mayor de las 371 pérdidas, ¿cuánto cambia el capital? Luego prueba a agregar una grande y compara.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-lab-6

Con el ajuste truncado, quitar la mayor pérdida (1,6 millones) baja el capital de 21,2 a 19,3 millones; quitar las tres mayores, a 16,1. Agregar una sola de 16 millones lo sube a 28,5. Sacar un año completo lo mueve entre 18,8 y 27,0. Y esto sin cambiar el modelo: cambiar de lognormal a GPD lo movía de 1,7 a 39 millones. Cifras así no se pueden comparar entre bancos.

En diciembre de 2017, con la revisión final de Basilea III, el Comité eliminó los modelos internos para el riesgo operacional y dejó un solo **método estándar** (*standardised approach*). El **indicador de negocio** (**BI**, *business indicator*), basado en los ingresos, se multiplica por coeficientes marginales de 12 %, 15 % y 18 % (hasta 1 000 millones de euros, de 1 000 a 30 000 y por encima): es el **BIC** (*business indicator component*). El **componente de pérdidas** (**LC**, *loss component*) es 15 veces la pérdida operacional anual media de diez años, neta de recuperaciones y con un umbral de 20 000 euros. El capital es $\mathrm{BIC}\times\mathrm{ILM}$, con el **ILM** (*internal loss multiplier*, multiplicador de pérdidas internas)

$$
\mathrm{ILM}=\ln\Bigl(e-1+\Bigl(\frac{\mathrm{LC}}{\mathrm{BIC}}\Bigr)^{0{,}8}\Bigr).\tag{15.12}
$$

*Diagrama: **El método estándar.** Las pérdidas propias siguen importando, pero como un promedio, no como un cuantil.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#15-diagrama-10))

Para los bancos con BI de hasta 1 000 millones de euros, el ILM vale 1 (las pérdidas propias no cambian el capital), y cada supervisor puede fijarlo en 1 para todos. Banco Ejemplo, con 2 000 millones de dólares de activos, probablemente caería en el primer tramo, pero su BI no está en los datos del curso. A modo de referencia, 15 veces su pérdida anual registrada son 60,8 millones, con un umbral distinto del regulatorio. El LDA no desapareció: sigue dentro de los bancos para el capital económico y para gestionar.

> **En la práctica.** Las bases de pérdidas suelen vivir en plataformas de gobierno, riesgo y cumplimiento (**GRC**, *governance, risk and compliance*); el cálculo se hace con `scipy` en Python o con los paquetes `actuar` y `evir` de R, y FAIR tiene un estándar abierto de The Open Group.

## Ejercicios

**Ejercicio 15.1** ★☆☆. Con el modelo verdadero ($\lambda=60$, lognormal $\ln15\,000$, $\sigma=1{,}8$), ¿qué fracción de las pérdidas queda bajo el umbral y cuántas se registran al año en promedio?

**Pista.** $\Phi\bigl((\ln u-\mu)/\sigma\bigr)$.

**Solución.** $(\ln10\,000-\ln15\,000)/1{,}8=-0{,}2253$ y $\Phi(-0{,}2253)=0{,}411$. Se registran $60\times0{,}589=35{,}3$ al año; el banco vio 37,1.

**Ejercicio 15.2** ★☆☆. Calcula la media y la desviación de la pérdida anual del modelo truncado ($\lambda=55{,}5$; $\mu=9{,}917$; $\sigma=1{,}623$).

**Pista.** Usa [(15.2)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-momentos) con $E[X^k]=e^{k\mu+k^2\sigma^2/2}$.

**Solución.** $E[X]\approx75\,657$ y $E[S]=55{,}5\,E[X]\approx4{,}20$ millones. $\operatorname{Var}(S)=\lambda e^{2\mu+2\sigma^2}$, desviación $\sqrt\lambda\,e^{\mu+\sigma^2}\approx2{,}10$ millones: la mitad de la media.

**Ejercicio 15.3** ★☆☆. Aplica la aproximación simple al modelo truncado.

**Pista.** $p=1-0{,}001/55{,}5$.

**Solución.** $z=\Phi^{-1}(0{,}999982)=4{,}132$ y $y=e^{9{,}917+1{,}623\times4{,}132}=16{,}6$ millones. Con $(\lambda-1)E[X]\approx4{,}1$ millones queda 20,7.

**Ejercicio 15.4** ★★☆. Demuestra que si $Y$ es GPD $(\xi,\beta)$, entonces $Y-t\mid Y>t$ es GPD $(\xi,\beta+\xi t)$.

**Pista.** Divide las dos colas.

**Solución.** $P(Y>t+y\mid Y>t)=\Bigl(\frac{1+\xi(t+y)/\beta}{1+\xi t/\beta}\Bigr)^{-1/\xi}=\Bigl(1+\frac{\xi y}{\beta+\xi t}\Bigr)^{-1/\xi}$.

**Ejercicio 15.5** ★★☆. El experto dice que la frecuencia anual registrada es $\lambda\sim\mathrm{Gamma}(80,2)$ (media 40). Los datos traen 371 eventos en 10 años. Halla la posterior y su media.

**Pista.** [Teorema 15.9](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-conjugadas), parte (a).

**Solución.** $\mathrm{Gamma}(451,12)$, media $451/12=37{,}6$: entre 40 y 37,1, cerca de los datos porque 10 años pesan cinco veces más que los 2 de la previa.

**Ejercicio 15.6** ★★☆. Calcula a mano la pérdida esperada de FAIR con las estimaciones de la práctica.

**Pista.** La media de cada PERT es $(a+4m+c)/6$.

**Solución.** TEF $=2{,}417$; $v=0{,}2667$; $P=1{,}233$; $\pi=0{,}3167$; $Q=3{,}417$. Entonces $2{,}417\times0{,}2667\times(1{,}233+0{,}3167\times3{,}417)=1{,}49$ millones; la simulación dio 1,51.

**Ejercicio 15.7** ★★★. Si la severidad tiene $\bar F(x)=(x/x_0)^{-a}$ para $x\ge x_0$, ¿qué pasa con el capital de la aproximación simple al duplicar $\lambda$? ¿Y con $a=1{,}2$?

**Pista.** Despeja $y(s)$.

**Solución.** $y(s)=x_0s^{-1/a}$, así que el capital es $x_0\bigl(\lambda/(1-\alpha)\bigr)^{1/a}$ y al duplicar $\lambda$ se multiplica por $2^{1/a}$. Con $a=1{,}2$ es $1{,}78$: menos que el doble. El índice de cola $a$, que casi no se ve en los datos, es el exponente de todo.

**Ejercicio 15.8** ★★★. Demuestra que el ILM de [(15.12)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-ilm) vale 1 si $\mathrm{LC}=\mathrm{BIC}$, que crece con $\mathrm{LC}/\mathrm{BIC}$ y que nunca baja de $\ln(e-1)$.

**Pista.** Deriva respecto de $r=\mathrm{LC}/\mathrm{BIC}$.

**Solución.** Con $r=1$, $\ln(e-1+1)=\ln e=1$. La derivada $0{,}8\,r^{-0{,}2}/(e-1+r^{0{,}8})>0$. Como $r\ge0$, el mínimo está en $r=0$: $\ln(e-1)=0{,}541$.

## Con la IA

### Prompt para la IA: Revisa mi modelo de pérdidas

```
Te doy el número de pérdidas por año, el umbral de registro y los montos. Ayúdame a ajustar una severidad con truncamiento, a comparar lognormal y GPD y a decir cuánto cambia el 99,9 % entre ellas. Pregunta antes si los montos son brutos o netos. No inventes datos.
```

### Prompt para la IA: Entrevista de escenarios

```
Actúa como facilitador de un taller de escenarios operacionales: hazme preguntas, una por una, para estimar mínimo, más probable y máximo de la frecuencia y de la pérdida de un incidente, y señala cuándo mis respuestas son incompatibles entre sí.
```

## La idea clave

El LDA junta cuántas veces pasa algo con cuánto cuesta. Antes de ajustar hay que recordar que el registro solo ve lo que supera un umbral. En la cola pesada manda un solo evento, así que el cuantil al 99,9 % es casi el cuantil de una severidad, y ese punto está más allá de casi todos los datos. Por eso el resultado se mueve mucho con el umbral, con la ley elegida, con un solo dato o con la dependencia entre celdas. Los escenarios y FAIR no crean información: la escriben para que se pueda discutir.

*En riesgo operacional el capital lo decide la cola de la severidad, que se estima con muy pocos datos.*

## Pruébate

### Pruébate

- **¿Qué distingue truncamiento de censura?**
  Respuesta: Con truncamiento no se sabe ni cuántas pérdidas faltan; con censura, se sabe que ocurrieron.
- **¿Qué es una pérdida neta?**
  Respuesta: La bruta menos las recuperaciones ya cobradas.
- **¿Qué dos distribuciones forman el LDA de una celda?**
  Respuesta: Frecuencia y severidad.
- **¿Qué se suma a la log-verosimilitud para corregir el truncamiento?**
  Respuesta: $-n\ln[1-F_\theta(u)]$.
- **¿Qué dice la aproximación de un solo siniestro?**
  Respuesta: Que la cola de la suma es $\lambda$ veces la cola de una severidad.
- **¿Cuándo se suman los VaR de las celdas?**
  Respuesta: Cuando son comonótonas.
- **¿Qué producto es la frecuencia de eventos de pérdida en FAIR?**
  Respuesta: Frecuencia de amenaza por vulnerabilidad.
- **¿Cuánto vale el ILM para un banco del primer tramo?**
  Respuesta: 1.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es una pérdida «cercana» (*near miss*) y por qué se anota aunque no cueste nada?
   Pista: busca «near miss operational risk data».
2. ¿Qué son los datos externos consorciados de pérdidas, como los de un consorcio de bancos (por ejemplo ORX, *Operational Riskdata eXchange*), y qué sesgos traen al mezclarlos con los propios?
   Pista: busca «ORX loss data scaling bias».
3. ¿Qué son los indicadores clave de riesgo (**KRI**, *key risk indicators*) y en qué se diferencian de un modelo?
   Pista: busca «key risk indicators operational risk».
4. ¿Qué cubre un ciberseguro y qué exclusiones son típicas?
   Pista: busca «cyber insurance exclusions war clause».
5. ¿Qué es la distribución g-y-h de Tukey y por qué se usó para severidades operacionales?
   Pista: busca «g-and-h distribution operational risk».

## Para saber más

### Para saber más

- [Comité de Basilea: Basel III, finalising post-crisis reforms](https://www.bis.org/bcbs/publ/d424.htm) · la reforma de 2017 que eliminó los modelos internos operacionales
- [Basel Framework: capítulo de riesgo operacional](https://www.bis.org/committees/bcbs/basel-framework/OPE/standard.pdf) · definición, método estándar y requisitos de los datos de pérdidas
- [Shevchenko: Implementing Loss Distribution Approach for Operational Risk](https://arxiv.org/abs/0904.1805) · LDA con datos truncados, escenarios e incertidumbre de parámetros
- [Shevchenko: Calculation of aggregate loss distributions](https://arxiv.org/abs/1008.1108) · Panjer, FFT y Monte Carlo
- [Peters, Targino y Shevchenko: Operational Risk Capital Approximations](https://arxiv.org/abs/1303.2910) · aproximaciones de un solo siniestro de primer y segundo orden
- [Horbenko, Ruckdeschel y Bae: Robust Estimation of Operational Risk](https://arxiv.org/abs/1012.0249) · cuánto pesan unos pocos datos en la estimación
- [Dutta y Perry: A Tale of Tails](https://www.bostonfed.org/publications/research-department-working-paper/2006/a-tale-of-tails-an-empirical-analysis-of-loss-distribution-models-for-estimating-operational-risk-capital.aspx) · comparación empírica de severidades con datos de bancos
- [Böcker y Sprittulla: Operational VAR, meaningful means](https://casact.org/abstract/operational-var-meaningful-means) · el resumen del refinamiento de la aproximación de un solo siniestro
- [The Open Group: Open FAIR](https://www.opengroup.org/open-fair) · el estándar abierto de FAIR
- [Distribución PERT](https://en.wikipedia.org/wiki/PERT_distribution) · la definición y sus parámetros
- [scipy.stats.lognorm](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.lognorm.html) · la lognormal en Python
