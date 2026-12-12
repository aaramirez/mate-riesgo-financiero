# Matemática del riesgo financiero

> La matemática de los modelos de riesgo de un banco: factores de riesgo, volatilidad condicional, VaR paramétrico, histórico y Monte Carlo, *expected shortfall* y *backtesting*, cópulas, modelos de crédito de Merton a Vasicek y CreditRisk+, *scoring* y su validación, riesgo de contraparte, riesgo operacional y ciberriesgo, liquidez y balance, agregación y asignación de capital, pruebas de estrés, volatilidad realizada e implícita, sobreajuste en el *backtesting* de estrategias y optimización de precios con restricciones.

Autor: Alexander A. Ramírez M.. Licencia: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es). Sitio: https://aaramirez.github.io/mate-riesgo-financiero/

---

# Tabla de contenido

*Los 21 capítulos con sus secciones y sus laboratorios.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/temario.html.

El material de Matemática está en proceso de curado: puede tener errores.

## Parte 1 · Riesgo de mercado

La pérdida de la mesa de tesorería en un horizonte corto: escribirla, estimar su cola y comprobar el modelo contra los datos.

### 01. Pérdidas, rendimientos y factores de riesgo

La pérdida de una cartera como función de unos pocos factores de riesgo, y su aproximación lineal y cuadrática.

- La variable de pérdida L = −(V(t + Δ) − V(t)) y el horizonte de riesgo (la definición de VaR está en Teoría del riesgo, cap. 18)
- Rendimientos simples y logarítmicos: agregación en el tiempo y entre activos
- Factores de riesgo y el operador de pérdida: acciones, tipos de cambio, tasas y volatilidades
- Mapeo de posiciones: bonos en los vértices de la curva y opciones en sus griegas
- Linealización por Taylor: la pérdida delta y la pérdida delta-gamma
- Hechos estilizados de los rendimientos: colas pesadas, asimetría y agrupamiento de la volatilidad
- Distribución incondicional y condicional de la pérdida

**Laboratorios**

- Cartera de la mesa: mueve un factor de riesgo y mira la pérdida exacta de cada posición y la de la cartera
- Simple o logarítmico: compara los dos rendimientos al agregar en el tiempo y entre activos y mira dónde se equivoca cada uno
- Mapeo de un bono: reparte sus flujos en los vértices de la curva conservando valor presente y duración y mira el error
- Delta frente a delta-gamma: mueve el subyacente de una opción y mira la pérdida exacta y sus dos aproximaciones de Taylor
- Colas y rachas: compara los rendimientos diarios de un índice con una normal de igual varianza en el histograma, el gráfico Q-Q y la autocorrelación de los cuadrados

**Prácticas**

- Descarga en Python con `pandas` los precios públicos de un índice bursátil y de un tipo de cambio, y calcula la autocorrelación de los rendimientos logarítmicos y la de sus cuadrados. Qué observar: que los rendimientos casi no están correlacionados y sus cuadrados sí

**La idea clave:** Toda medida de riesgo de mercado empieza por escribir la pérdida como función de unos pocos factores.

### 02. Volatilidad condicional: EWMA y GARCH

Estimar la volatilidad de mañana con la información de hoy: el promedio exponencial, GARCH y sus versiones multivariantes.

- Volatilidad histórica con ventana móvil y su efecto fantasma
- EWMA: la recursión, el factor λ y su relación con un GARCH integrado
- El modelo GARCH(1,1): condición de estacionariedad, varianza incondicional y persistencia (demostración); la estacionariedad y los ARMA están en Series de tiempo
- Estimación por cuasi máxima verosimilitud con errores normales y t
- Pronóstico de la varianza a h días y la estructura temporal de la volatilidad
- Asimetría: el efecto apalancamiento y GJR-GARCH
- Covarianzas condicionales: EWMA multivariante, DCC y la condición de matriz definida positiva

**Laboratorios**

- EWMA en vivo: mueve λ y mira cómo reacciona la volatilidad estimada a un choque y cuánto tarda en olvidarlo
- Simulador GARCH(1,1): mueve ω, α y β y mira las rachas de volatilidad, la varianza incondicional y qué pasa cuando α + β llega a 1
- Pronóstico: elige el horizonte y mira la volatilidad pronosticada volver a su nivel de largo plazo a la velocidad que fija α + β
- Verosimilitud: mueve α y β sobre una serie simulada con semilla y mira la superficie de la log-verosimilitud y su máximo
- Efecto apalancamiento: compara la respuesta de GARCH y de GJR-GARCH a una caída y a una subida del mismo tamaño
- Correlación condicional: mira la correlación EWMA entre dos índices subir en las crisis de 2008 y 2020

**Prácticas**

- Estima un GARCH(1,1) con errores t sobre los rendimientos de un índice con `arch` en Python o `rugarch` en R, y compara su pronóstico a diez días con el de EWMA con λ = 0,94. Qué observar: que GARCH vuelve a la varianza de largo plazo y EWMA se queda en el último valor

**La idea clave:** La volatilidad de mañana se estima mejor con la de hoy que con el promedio de los últimos años.

### 03. VaR paramétrico: delta-normal y delta-gamma

El VaR en forma cerrada cuando la pérdida es lineal o cuadrática en factores normales, y sus correcciones por colas y por horizonte.

- El VaR y el ES de una pérdida normal y de una t de Student
- El método delta-normal: la pérdida lineal y la forma cuadrática wᵀΣw
- La matriz de covarianzas: estimación, definida positiva y reducción por componentes principales (las componentes están en Análisis multivariante)
- El método delta-gamma: la pérdida como forma cuadrática de normales y su distribución (las formas cuadráticas están en Probabilidad)
- Aproximaciones de Cornish-Fisher y por momentos para el cuantil delta-gamma
- Escalado temporal: la regla de la raíz del tiempo, sus supuestos y cuándo falla
- VaR marginal, incremental y por componentes en el caso normal

**Laboratorios**

- Delta-normal paso a paso: mueve pesos, volatilidades y correlaciones y mira la varianza de la cartera de la mesa y su VaR
- Normal o t: con la misma varianza, mueve los grados de libertad y mira separarse el VaR al 99 % y al 99,9 %
- Delta-gamma: compara, para una cartera con opciones vendidas, el cuantil exacto por simulación, el delta-normal y el de Cornish-Fisher
- Raíz del tiempo a prueba: simula un GARCH con semilla y mira el VaR a diez días verdadero frente al escalado desde un día, en calma y tras un choque
- Componentes principales de la curva: reduce veinte vértices a tres factores (nivel, pendiente y curvatura) y mira cuánto VaR se pierde
- VaR por componentes: agrega o quita posiciones y mira que las contribuciones suman el VaR total

**Prácticas**

- Calcula en Python el VaR delta-normal y el delta-gamma de una cartera de acciones con una opción de compra vendida, y compáralos con el cuantil de diez mil escenarios de revaluación completa. Qué observar: hacia qué lado se equivoca el delta-normal cuando la gamma es negativa

**La idea clave:** Si la pérdida es lineal en factores normales, el VaR es un múltiplo de la desviación estándar; todo lo demás es corrección.

### 04. VaR histórico, filtrado y Monte Carlo

Estimar el cuantil sin suponer una distribución: la simulación histórica y sus ponderaciones, y la simulación de escenarios con revaluación completa.

- Simulación histórica: el cuantil empírico y su intervalo de confianza con estadísticos de orden (están en Inferencia estadística)
- El tamaño de la ventana: sesgo frente a varianza
- Ponderación por antigüedad de Boudoukh, Richardson y Whitelaw
- Simulación histórica filtrada: el reescalado por volatilidad de Hull y White y el *bootstrap* de los residuos de un GARCH
- Monte Carlo: generar factores con Cholesky o con cópulas y revaluar la cartera (la generación está en Simulación)
- El error de Monte Carlo en un cuantil y cuántos escenarios hacen falta
- Reducción de varianza para la cola: muestreo de importancia y variables de control con la aproximación delta-gamma

**Laboratorios**

- Ventana histórica: mueve la ventana de 250 a 1000 días y mira el VaR saltar cuando un día extremo entra y sale de ella
- Pesos por antigüedad: mueve el factor de decaimiento y mira cuánto pesa la crisis de hace dos años en el VaR de hoy
- Filtrado por volatilidad: compara el VaR histórico simple y el filtrado en la semana posterior a un choque
- Intervalo del cuantil: mira estrecharse la banda de confianza del VaR histórico al 99 % con el tamaño de la muestra, y cuánto más ancha es al 99,9 %
- Monte Carlo que converge: aumenta el número de escenarios y mira el VaR estabilizarse y su error estándar bajar como 1/√n
- Muestreo de importancia: desplaza la distribución de muestreo hacia la cola y mira cuántos escenarios menos hacen falta para el mismo error

**Prácticas**

- Con precios públicos de tres activos, calcula en Python o R el VaR al 99 % de una cartera equiponderada por simulación histórica simple, ponderada por antigüedad y filtrada con un GARCH. Qué observar: cuál reacciona primero cuando empieza una crisis

**La idea clave:** La simulación histórica no supone normalidad, pero supone algo más fuerte: que la ventana elegida representa al mañana.

### 05. *Expected shortfall*: estimación, error y horizonte

Del ES como promedio de la cola a su estimación por cada método, su error estadístico y los horizontes de liquidez.

- El ES como integral del cuantil (la definición y la coherencia están en Teoría del riesgo, cap. 19)
- Fórmulas cerradas del ES normal, t y delta-normal
- Estimadores empíricos del ES y su varianza asintótica, comparada con la del VaR
- El ES con la cola de Pareto generalizada (los excesos sobre un umbral están en Teoría del riesgo, cap. 16)
- Contribuciones al ES y su estimación por simulación
- Horizontes de liquidez: el ES escalado por grupos de factores y calibrado a un período de estrés
- Elicitabilidad: por qué el ES no tiene una función de puntuación propia y el par (VaR, ES) sí

**Laboratorios**

- VaR frente a ES: arrastra la cola de la distribución de pérdidas y mira cómo el VaR casi no se mueve y el ES sí
- Error del estimador: repite con semilla la estimación del VaR al 99 % y del ES al 97,5 % y compara la dispersión de los dos
- Cola de Pareto: mueve el umbral y el índice de cola y mira el ES extrapolado frente al empírico
- Normal frente a t: mueve los grados de libertad y mira la razón ES/VaR, que en la normal es casi fija
- Horizontes de liquidez: asigna los factores de la mesa a horizontes de 10, 20 y 60 días y mira cómo se compone el ES total

**Prácticas**

- Calcula en NumPy el ES al 97,5 % de las pérdidas históricas de una cartera con el estimador empírico y con una Pareto generalizada ajustada con `scipy.stats.genpareto`, ambos con intervalos *bootstrap*. Qué observar: cuál de los dos tiene el intervalo más estrecho

**La idea clave:** El ES mira toda la cola, pero se estima con pocas observaciones: su precio es más error estadístico.

### 06. *Backtesting* de VaR y de *expected shortfall*

Comprobar un modelo de riesgo contra las pérdidas observadas: excepciones, pruebas de cobertura e independencia, el semáforo de Basilea y las pruebas para el ES.

- La sucesión de excepciones como ensayos de Bernoulli
- La prueba de cobertura incondicional de Kupiec por razón de verosimilitudes (la razón de verosimilitudes está en Inferencia estadística)
- La prueba de independencia de Christoffersen con una cadena de Markov de dos estados, y la de cobertura condicional
- Pruebas de duración entre excepciones
- El semáforo de Basilea: las zonas como cuantiles de una binomial y el multiplicador de capital
- Potencia de las pruebas: cuántos años de datos hacen falta para rechazar un mal modelo
- Pruebas para el ES: los estadísticos de Acerbi y Székely y la prueba de residuos de McNeil y Frey

**Laboratorios**

- Excepciones en vivo: recorre dos años de pérdidas de la mesa contra su VaR, cuenta las excepciones y mira en qué zona del semáforo queda
- Kupiec: mueve el número de excepciones en 250 días y mira el estadístico, el valor p y la región de rechazo
- Agrupamiento: compara dos modelos con el mismo número de excepciones, juntas o repartidas, y mira la prueba de Christoffersen distinguirlos
- Potencia: elige la probabilidad verdadera de excepción de un modelo malo y mira cuántos días tarda la prueba en detectarlo
- Semáforo: mueve el nivel de confianza y la ventana y mira cómo cambian los cortes verde, amarillo y rojo de la binomial
- ES a prueba: siembra una cola más pesada que la del modelo y mira cuándo la detecta la prueba de Acerbi y Székely y no la de Kupiec

**Prácticas**

- Programa en Python las pruebas de Kupiec y de Christoffersen sobre las excepciones de un VaR histórico al 99 % de un índice público, en una ventana móvil de 250 días. Qué observar: en qué períodos falla el modelo y si falla por cobertura o por independencia

**La idea clave:** Un modelo de riesgo no se valida por lo razonable de su teoría, sino contando cuántas veces y cuándo lo sorprendieron las pérdidas.

## Parte 2 · Dependencia

Cómo se mueven juntos los riesgos, sobre todo cuando todo sale mal a la vez.

### 07. Correlación lineal, correlación de rangos y sus límites

Qué mide la correlación de Pearson, las falacias que produce y las medidas de dependencia que no dependen de las marginales.

- Correlación lineal: propiedades e invariancia solo ante transformaciones lineales crecientes
- Las distribuciones elípticas, el único mundo donde la correlación lo dice todo
- Tres falacias: las marginales y la correlación no fijan la conjunta, no todo ρ en [−1, 1] es alcanzable, correlación cero no es independencia
- Las cotas de Fréchet-Hoeffding y la correlación máxima entre dos lognormales (demostración)
- Correlación de rangos: la ρ de Spearman y la τ de Kendall
- Coeficientes de dependencia de cola superior e inferior
- La correlación en las crisis: inestabilidad, estimación robusta y matrices que dejan de ser definidas positivas

**Laboratorios**

- Misma correlación, distinta conjunta: mira cuatro nubes con ρ = 0,7 y cuántas caídas conjuntas extremas tiene cada una
- Correlación alcanzable: mueve las varianzas de dos lognormales y mira encogerse el intervalo de correlaciones posibles
- Cero no es independencia: mira una nube con correlación cero en la que una variable determina a la otra
- Pearson frente a rangos: aplica una transformación creciente a una variable y mira cuál medida cambia y cuál no
- Dependencia de cola: cuenta en una nube simulada las veces que las dos variables superan su cuantil u a la vez y mira el cociente al acercar u a 1
- Reparar una matriz: modifica a mano una correlación de una matriz de 4×4 de la mesa y mira aparecer un autovalor negativo y la matriz definida positiva más cercana

**Prácticas**

- Calcula en Python las correlaciones de Pearson, Spearman y Kendall entre dos índices públicos en ventanas móviles de un año, con atención a los meses de 2008. Qué observar: cuánto suben las tres en la crisis y cuál es más estable

**La idea clave:** La correlación resume bien la dependencia solo en el mundo elíptico; en las colas hay que medir otra cosa.

### 08. Cópulas: teoría, dependencia de cola y simulación

Separar las marginales de la dependencia con el teorema de Sklar, las familias de cópulas, su estimación y su uso para simular carteras.

- Definición de cópula y el teorema de Sklar (demostración en el caso continuo)
- Invariancia ante transformaciones crecientes y las cópulas de comonotonía, contramonotonía e independencia
- Cópulas elípticas: gaussiana y t, y la dependencia de cola de cada una
- Cópulas arquimedianas: Clayton, Gumbel y Frank, su generador y su τ de Kendall
- Estimación: método de los momentos con la τ, pseudo verosimilitud e inferencia por marginales
- Bondad de ajuste y elección de la cópula
- Simular con cópulas: de uniformes dependientes a pérdidas con cualquier marginal (los algoritmos de generación están en Simulación)

**Laboratorios**

- Mismas marginales, distinta cópula: cambia entre gaussiana, t, Clayton y Gumbel con la misma τ y mira las colas conjuntas
- Sklar en dos pasos: arma una conjunta eligiendo por separado dos marginales y una cópula y mira su densidad
- Grados de libertad de la t: bájalos y mira aparecer la dependencia de cola que la gaussiana no tiene
- Generador arquimediano: mueve el parámetro de Clayton y el de Gumbel y mira qué cola se vuelve dependiente en cada una
- Pseudo observaciones: convierte los rendimientos de dos índices en rangos y compara la nube con las de varias cópulas ajustadas
- Simulación de la cartera: simula con semilla las pérdidas de la mesa con cópula gaussiana y con cópula t y compara el VaR al 99,9 %

**Prácticas**

- Ajusta con el paquete `copula` de R una cópula gaussiana, una t y una Gumbel a las pseudo observaciones de dos índices públicos, y compáralas por verosimilitud. Qué observar: los grados de libertad estimados de la t y lo que implican para la cola

**La idea clave:** Con una cópula, la dependencia se elige aparte de las marginales, y la cola conjunta depende de esa elección.

## Parte 3 · Riesgo de crédito: el deudor

La probabilidad de que un deudor no pague, cuánto se pierde si no paga y cómo se estima y se valida esa probabilidad.

### 09. PD, LGD, EAD, pérdida esperada y matrices de migración

La pérdida de un crédito como producto de tres variables aleatorias, la PD a lo largo del tiempo y las calificaciones como cadena de Markov.

- La pérdida de un crédito, L = D · LGD · EAD, y la pérdida esperada EL = PD · E[LGD] · EAD bajo independencia
- La LGD como variable aleatoria: la distribución beta, la LGD en recesión y su correlación con la PD
- La EAD de las líneas no utilizadas: el factor de conversión de crédito
- Estructura temporal de la PD: tasas marginales, condicionales y acumuladas, y la pérdida esperada de toda la vida descontada
- Matrices de migración como cadenas de Markov: la matriz a n años como potencia de la anual (las cadenas están en Procesos estocásticos)
- Estimación por cohortes y por duraciones, y la matriz generadora en tiempo continuo
- Cuándo falla Markov: dependencia de la trayectoria y del ciclo económico

**Laboratorios**

- Pérdida esperada de la cartera del banco: mueve PD, LGD y EAD de diez créditos y mira la pérdida esperada y la varianza de la pérdida
- PD y LGD juntas: correlaciona la PD con la LGD en un escenario de recesión y mira cuánto sube la pérdida esperada frente al supuesto de independencia
- Curva de PD: mueve la PD anual y mira las PD marginales, condicionales y acumuladas a diez años y la pérdida esperada de toda la vida
- Potencias de la matriz: eleva la matriz de migración anual a n años y mira cómo se llena la columna de incumplimiento y el resto converge
- Cohortes frente a duraciones: estima la matriz con las mismas historias de calificación por los dos métodos y mira la PD de las mejores calificaciones, que con cohortes sale cero
- Matriz generadora: pasa de la matriz anual al generador y mira cuándo el logaritmo de la matriz no da un generador válido

**Prácticas**

- Con una matriz de migración anual de un estudio público de incumplimientos de una calificadora, calcula en Python la PD acumulada a 1, 5 y 10 años de cada calificación con `numpy.linalg.matrix_power`. Qué observar: cómo crece la PD acumulada con el plazo en las buenas calificaciones y se aplana en las malas

**La idea clave:** La pérdida esperada es un producto de tres números solo si son independientes; la PD a varios años sale de una cadena de Markov.

### 10. *Scoring* de crédito: regresión logística, discriminación, calibración y estabilidad

Estimar la PD de cada solicitante con un modelo y medir si ordena bien, si acierta en nivel y si sigue valiendo en el tiempo.

- Variables en tramos, peso de la evidencia (WoE) y valor de información (IV)
- La regresión logística para la PD y la escala de puntos de la tarjeta (la teoría del modelo está en Modelos lineales)
- Discriminación: la curva ROC, el AUC como probabilidad de ordenar bien un par (demostración) y el Gini
- El estadístico de Kolmogórov-Smirnov y la curva CAP
- Calibración: de la puntuación a la PD, la prueba binomial por grado, Hosmer-Lemeshow y la calibración al ciclo
- Estabilidad: el índice de estabilidad de la población (PSI) y su relación con la divergencia de Kullback-Leibler
- Punto de corte con costos: falsos positivos, falsos negativos y el umbral que minimiza la pérdida esperada
- Desbalance y sesgo de selección: muestras con pocos malos e inferencia de rechazados

**Laboratorios**

- Tramos y WoE: mueve los cortes de una variable continua y mira el WoE de cada tramo y el IV total
- Curva ROC: mueve el umbral sobre las distribuciones de buenos y malos y mira recorrerse la curva y el área bajo ella
- AUC como probabilidad: toma pares al azar de un bueno y un malo y mira la fracción bien ordenada converger al AUC
- Calibración: desplaza todas las PD del modelo y mira que el AUC no cambia y la prueba binomial por grado sí
- PSI: cambia la mezcla de solicitantes de un mes y mira el PSI por tramo y el total cruzar los umbrales de alerta
- Umbral con precio: pon el costo de un mal aprobado y de un bueno rechazado y mira la curva del costo total y su mínimo

**Prácticas**

- Con el conjunto público *German Credit* del repositorio de la UCI, ajusta en Python con `statsmodels` una regresión logística y calcula AUC, Gini y KS en una muestra de prueba y el PSI entre dos mitades. Qué observar: cuánto baja el Gini fuera de muestra y qué variable pesa más

**La idea clave:** Un buen modelo de PD ordena, acierta el nivel y lo sigue haciendo cuando cambia la población: discriminar, calibrar y ser estable son tres pruebas distintas.

### 11. Modelos de incumplimiento: estructurales y de intensidad

El incumplimiento como la caída del valor de la empresa bajo su deuda, o como el primer salto de un proceso con intensidad.

- El modelo de Merton: el patrimonio como opción de compra sobre los activos (Black-Scholes está en Finanzas cuantitativas)
- La PD de Merton, la distancia al incumplimiento y el diferencial de crédito
- KMV: el valor y la volatilidad de los activos desde el precio de la acción, y la frecuencia esperada de incumplimiento
- Modelos de primer paso: Black y Cox y la barrera
- Modelos de intensidad: la tasa de riesgo, la función de supervivencia y la PD con intensidad constante y por tramos (el proceso de Poisson está en Procesos estocásticos)
- El triángulo del crédito, diferencial ≈ intensidad × LGD, y la intensidad implícita en los CDS
- Intensidad estocástica y procesos de Cox, a nivel de idea
- Estructurales frente a intensidad: por qué Merton subestima los diferenciales de corto plazo

**Laboratorios**

- Merton en vivo: mueve el valor de los activos, su volatilidad y la deuda y mira la distancia al incumplimiento y la PD
- Del precio de la acción a los activos: resuelve el sistema de dos ecuaciones de KMV y mira cómo cambia la PD con la volatilidad de la acción
- Primer paso: simula con semilla trayectorias del valor de los activos con una barrera y compara la PD con la de Merton
- Supervivencia: mueve la intensidad por tramos y mira la función de supervivencia y la PD acumulada
- Triángulo del crédito: mueve el diferencial de un CDS y la LGD y mira la intensidad y la PD implícitas
- Corto plazo: compara la estructura temporal del diferencial en Merton y en un modelo de intensidad cerca del plazo cero

**Prácticas**

- Calcula en Python la distancia al incumplimiento de una empresa listada con su capitalización y su deuda públicas, resolviendo el sistema de KMV con `scipy.optimize.fsolve`. Qué observar: cómo se mueve la PD en un año de caída fuerte de la acción

**La idea clave:** Un incumplimiento se puede explicar (el valor cae bajo la deuda) o solo describir (llega con una intensidad); el segundo calibra mejor a los precios.

## Parte 4 · Riesgo de crédito: la cartera

Cuando los deudores incumplen juntos: la cola de pérdidas de una cartera, el capital que pide y el riesgo de las contrapartes de derivados.

### 12. El modelo de un factor de Vasicek y la fórmula IRB de Basilea

Cómo un solo factor común convierte muchas PD pequeñas en una cola gruesa de pérdidas, y de dónde sale la fórmula de capital de Basilea.

- Incumplimientos correlacionados: el modelo de umbral con un factor sistemático
- La PD condicional al factor y la pérdida de una cartera infinitamente granular (demostración del límite)
- La distribución de Vasicek: densidad, cuantiles y momentos
- La fórmula IRB: el cuantil al 99,9 %, la pérdida inesperada y el ajuste por vencimiento
- Las correlaciones de Basilea por tipo de cartera y su dependencia de la PD
- Concentración por nombre: el ajuste de granularidad y el índice de Herfindahl
- Concentración por sector: más de un factor

**Laboratorios**

- Correlación de activos: mueve ρ con la misma PD y mira ensancharse la distribución de pérdidas con igual pérdida esperada
- PD condicional: mueve el factor sistemático y mira subir a la vez la PD de todos los deudores
- De finito a granular: aumenta el número de deudores y mira la distribución simulada acercarse a la de Vasicek
- Calculadora IRB: mueve PD, LGD y vencimiento de un crédito y mira su requerimiento de capital y la curva de capital contra PD
- Granularidad: concentra la cartera en pocos deudores y mira el Herfindahl y el capital adicional
- Dos sectores: separa la cartera en sectores con correlaciones distintas y compara el cuantil con el de un solo factor

**Prácticas**

- Simula en NumPy con semilla la pérdida de una cartera de créditos con el modelo de un factor y compara su cuantil al 99,9 % con la fórmula cerrada de Vasicek para cien, mil y diez mil créditos. Qué observar: cuánto se separan cuando la cartera es pequeña

**La idea clave:** La correlación no cambia la pérdida esperada de una cartera, pero decide su cola y, con ella, el capital.

### 13. Modelos de cartera: CreditMetrics y CreditRisk+

Dos modelos industriales de cartera de crédito: uno de migraciones con cópula gaussiana y otro actuarial con mezclas de Poisson.

- CreditMetrics: umbrales de migración desde la matriz, revaluación por calificación y la distribución del valor de la cartera
- Correlación de activos y simulación con cópula gaussiana o t
- CreditRisk+: incumplimientos Poisson con intensidad gamma por sector
- La función generatriz de probabilidades de la pérdida y su recursión de cálculo (el modelo colectivo y Panjer están en Teoría del riesgo, cap. 7)
- Bandas de exposición y estabilidad numérica
- Comparación de CreditMetrics, CreditRisk+ y Vasicek con la misma cartera

**Laboratorios**

- Umbrales de migración: mira cómo una fila de la matriz se convierte en cortes sobre una normal estándar
- Revaluación por calificación: mueve la calificación al horizonte de un bono y mira su valor y la distribución del valor de la cartera
- Gaussiana o t: cambia la cópula de los activos con la misma correlación y mira la cola de pérdidas de la cartera
- Mezcla gamma: mueve la varianza de la intensidad de un sector y mira aparecer la cola en CreditRisk+
- Tres modelos, una cartera: calibra los tres a la misma pérdida esperada y correlación y compara su cuantil al 99,9 %

**Prácticas**

- Programa en Python la recursión de CreditRisk+ para una cartera de cien créditos en bandas de exposición y compárala con una simulación de Monte Carlo. Qué observar: si coinciden en el percentil 99,9 y cuánto tarda cada una

**La idea clave:** Los modelos de cartera difieren en el mecanismo, pero todos inducen dependencia entre incumplimientos y miden la cola que resulta.

### 14. Riesgo de contraparte: exposición futura y CVA

La exposición de un derivado como proceso estocástico, sus perfiles esperado y potencial, la compensación y las garantías, y el CVA a nivel de idea.

- La exposición como parte positiva del valor: E(t) = max(V(t), 0)
- Perfiles de exposición: esperada (EE), positiva esperada efectiva (EEPE) y potencial futura (PFE)
- Perfiles de un *swap* y de un *forward* con fórmulas cerradas y por simulación
- Compensación (*netting*): el máximo de la suma frente a la suma de los máximos
- Garantías y período de margen de riesgo
- El CVA como valor esperado descontado de la pérdida por incumplimiento: CVA ≈ LGD · Σ EE(tᵢ) · PD(tᵢ₋₁, tᵢ)
- Riesgo de correlación adversa (*wrong-way risk*) y el multiplicador α de Basilea

**Laboratorios**

- Perfil de un *swap*: simula con semilla trayectorias de tasas y mira la EE y la PFE al 97,5 % subir y bajar con los pagos
- *Forward* frente a *swap*: compara los dos perfiles de exposición y mira por qué uno crece hasta el vencimiento y el otro no
- Compensación: agrega operaciones con la misma contraparte y mira la exposición compensada frente a la suma de las brutas según la correlación
- Garantías: mueve el umbral y el período de margen y mira el perfil colateralizado
- CVA: combina el perfil de exposición con una curva de PD de la contraparte y mira el CVA y qué tramo de plazo lo produce
- Correlación adversa: correlaciona la exposición con la PD de la contraparte y mira subir el CVA

**Prácticas**

- Simula en Python la exposición de un *swap* de tasa fija a cinco años con un modelo de reversión a la media para la tasa corta, y calcula su EE, su PFE y un CVA con intensidad constante. Qué observar: en qué año está el pico de la exposición esperada

**La idea clave:** En un derivado, lo que se puede perder no es un número sino un proceso, y el riesgo es su parte positiva.

## Parte 5 · El banco entero: otros riesgos, capital y estrés

Los riesgos que no son de mercado ni de crédito, la suma de todos en un capital repartido entre los negocios, y el escenario que rompe al banco.

### 15. Riesgo operacional: el enfoque de distribución de pérdidas

Frecuencia por severidad en cada celda de riesgo, la cola dominada por un evento, los escenarios de expertos y la suma de las celdas.

- Datos de pérdidas operacionales: umbral de registro, truncamiento y recuperaciones
- El LDA: frecuencia por severidad por línea de negocio y tipo de evento (el modelo colectivo y Panjer están en Teoría del riesgo, cap. 7)
- Severidad con colas pesadas: lognormal, Pareto generalizada y el ajuste por máxima verosimilitud con datos truncados
- La aproximación de un solo siniestro grande para el cuantil al 99,9 % (las distribuciones subexponenciales están en Teoría del riesgo)
- Escenarios de expertos: de «un evento de este tamaño cada tantos años» a una distribución, y su combinación con los datos por métodos bayesianos o de credibilidad (la credibilidad está en Teoría del riesgo)
- Agregar las celdas: comonotonía, independencia y cópulas
- Ciberriesgo con FAIR: la frecuencia de eventos de pérdida como frecuencia de amenaza por vulnerabilidad, la magnitud como pérdidas primarias y secundarias, estimaciones de expertos en distribuciones PERT y la curva de excedencia por simulación de Monte Carlo
- Por qué Basilea dejó los modelos internos: la inestabilidad del cuantil y el nuevo método estándar

**Laboratorios**

- Frecuencia y severidad: elige la frecuencia anual y la cola de la severidad y mira la distribución de pérdidas anuales y su percentil 99,9 %
- Datos truncados: ajusta una lognormal ignorando el umbral de registro y teniéndolo en cuenta, y mira cómo cambia la cola
- Un solo siniestro grande: compara el cuantil simulado con la aproximación subexponencial al engrosar la cola
- Escenario de experto: traduce «un evento de este tamaño cada veinte años» en parámetros de la severidad y mira su efecto en el capital
- Inestabilidad del cuantil: reestima el modelo quitando o agregando la mayor pérdida y mira el capital saltar
- Celdas juntas: suma ocho celdas comonótonas, independientes o con cópula t y mira el capital total

**Prácticas**

- Simula en NumPy diez mil años de pérdidas operacionales con frecuencia Poisson y severidad lognormal, y calcula el percentil 99,9 % con su intervalo *bootstrap*. Qué observar: lo ancho que es el intervalo comparado con el valor
- Cuantifica en Python con FAIR el riesgo de un incidente de *ransomware*: frecuencia de amenaza, vulnerabilidad y pérdidas primarias y secundarias como distribuciones PERT de mínimo, más probable y máximo, y diez mil años simulados con semilla. Qué observar: la pérdida anual esperada frente al percentil 95 y cuánto baja la curva de excedencia si un control reduce la vulnerabilidad a la mitad

**La idea clave:** En riesgo operacional el capital lo decide la cola de la severidad, que se estima con muy pocos datos.

### 16. Riesgo de liquidez y de tasa en el balance: brechas, duración y valor económico

Los flujos del balance en bandas de tiempo, la sensibilidad del margen y del valor económico a la curva, y los supuestos de comportamiento que los deciden.

- Brechas de liquidez por bandas: flujos contractuales, supuestos de comportamiento y el horizonte de supervivencia
- Depósitos sin vencimiento: modelos de decaimiento y de núcleo estable
- Brechas de reprecio y la sensibilidad del margen financiero (NII) a un choque de tasas
- Duración y convexidad del balance: la brecha de duración del patrimonio (la duración de un bono está en Matemática financiera)
- Sensibilidad del valor económico del patrimonio (EVE) ante choques paralelos y no paralelos de la curva
- Prepagos como opción: la duración efectiva y la convexidad negativa
- Las razones LCR y NSFR como cocientes ponderados y su sensibilidad a los supuestos

**Laboratorios**

- Brechas de liquidez: mueve vencimientos de depósitos y créditos del banco y mira las bandas con brecha negativa y el horizonte de supervivencia
- Depósitos estables: mueve la tasa de decaimiento y la fracción de núcleo y mira cómo cambian las brechas y la duración del pasivo
- NII frente a EVE: sube o baja la curva y mira cómo el mismo balance gana margen y pierde valor
- Brecha de duración: cambia la duración de activos y pasivos y mira la sensibilidad del patrimonio a +200 puntos básicos
- Choques de curva: aplica los seis escenarios regulatorios (paralelos, de empinamiento, de aplanamiento y de corto plazo) y mira cuál es el peor para el banco
- Prepagos: sube la velocidad de prepago al bajar las tasas y mira la convexidad negativa de la cartera hipotecaria

**Prácticas**

- Arma en Python el balance simplificado del banco del curso en bandas de reprecio y calcula el cambio del NII y del EVE ante un choque de +200 puntos básicos con una curva pública del Tesoro de EE. UU. Qué observar: que los dos indicadores pueden moverse en sentidos opuestos

**La idea clave:** El mismo choque de tasas puede subir el margen del año y bajar el valor del banco: hay que mirar los dos.

### 17. Agregación de riesgos y asignación de capital

Juntar el riesgo de mercado, de crédito y operacional en un capital total, medir la diversificación y repartirla entre los negocios con el principio de Euler.

- Sumar los VaR: la cota comonótona y el beneficio de diversificación
- Agregación con una matriz de correlación entre riesgos: la fórmula de la raíz cuadrada y sus supuestos
- Agregación con cópulas: simular las pérdidas de cada riesgo con su marginal y juntarlas (la agregación del capital de solvencia de una aseguradora está en Teoría del riesgo, cap. 20)
- Cotas para el VaR de una suma con dependencia desconocida: el algoritmo de reordenamiento
- Asignación de capital: proporcional, incremental y de Euler
- El teorema de Euler para medidas homogéneas de grado uno y las contribuciones al VaR y al ES (demostración)
- Estimar contribuciones por simulación y la rentabilidad ajustada por riesgo (RAROC)

**Laboratorios**

- Diversificación: mueve las correlaciones entre mercado, crédito y operacional y mira el capital total frente a la suma
- Raíz cuadrada frente a cópula: compara la agregación con matriz de correlación y con una cópula t cuando las marginales tienen colas pesadas
- Peor caso: corre el algoritmo de reordenamiento y mira el VaR de la suma superar la suma de los VaR
- Euler en vivo: cambia el peso de cada negocio y mira que las contribuciones de Euler suman el capital total
- Tres reglas de asignación: compara la proporcional, la incremental y la de Euler para los mismos negocios y mira cuál premia la diversificación
- RAROC: asigna el capital con Euler y mira qué negocio crea valor y cuál lo destruye

**Prácticas**

- Simula en Python pérdidas de mercado, crédito y operacional con marginales distintas y una cópula t, y calcula el ES al 99 % total y las contribuciones de Euler por simulación. Qué observar: qué riesgo aporta una contribución más cercana a su ES aislado

**La idea clave:** Las contribuciones de Euler reparten el capital total de forma que suman exactamente y premian a quien diversifica.

### 18. Pruebas de estrés: escenarios, modelos satélite y estrés inverso

Del escenario macro a las pérdidas y al capital, la plausibilidad de un escenario y la búsqueda del escenario más plausible que rompe al banco.

- Sensibilidad, escenarios históricos e hipotéticos: qué mide cada uno
- Modelos satélite: de las variables macro a la PD y la LGD por regresión (la regresión está en Modelos lineales; los vectores autorregresivos, en Econometría)
- Estresar una matriz de correlación sin perder la definida positiva
- Plausibilidad de un escenario: la distancia de Mahalanobis y las regiones elípticas de confianza
- Estrés inverso como problema de optimización: el escenario más plausible que lleva el capital bajo el mínimo (los multiplicadores de Lagrange están en Cálculo en varias variables)
- Solución cerrada en el caso lineal y gaussiano, y búsqueda numérica en el no lineal
- Proyectar balance, pérdidas y capital a tres años, y combinar el estrés con probabilidades

**Laboratorios**

- Escenario macro: mueve desempleo, tasas y tipo de cambio y mira cómo suben las PD y baja el ratio de capital del banco año a año
- Modelo satélite: ajusta la regresión de la tasa de incumplimiento sobre el crecimiento del PIB y mira el efecto de una recesión en la PD estresada
- Correlaciones de crisis: sube las correlaciones de un bloque y mira la matriz perder la definida positiva y su reparación
- Plausibilidad: mueve un escenario en el plano de dos factores y mira su distancia de Mahalanobis y la elipse de probabilidad
- Estrés inverso: busca sobre la curva de pérdida fija el punto más cercano en distancia de Mahalanobis y compáralo con el escenario que elegiría un experto
- Del escenario al capital: encadena escenario, satélite, PD, pérdidas y capital y mira en qué eslabón amplifica más la cadena

**Prácticas**

- Resuelve en Python con `scipy.optimize.minimize` el estrés inverso de una cartera lineal en dos factores: el escenario de menor distancia de Mahalanobis con una pérdida dada, y compáralo con la fórmula cerrada. Qué observar: que la solución apunta en la dirección Σw

**La idea clave:** El estrés inverso no pregunta cuánto se pierde en un escenario, sino cuál es el escenario más plausible que causa una pérdida dada.

## Parte 6 · Volatilidad, estrategias y precios

La volatilidad que miden los datos de alta frecuencia y la que cotiza el mercado, el peligro de creerle a un *backtest* y el precio que un banco o una aseguradora fija con su riesgo y su cliente.

### 19. Volatilidad realizada, volatilidad implícita, superficie y VIX

Medir la volatilidad de un día con datos intradía, leer la que el mercado espera en el precio de las opciones y resumirla en una superficie y en un índice.

- La varianza realizada como suma de rendimientos intradía al cuadrado y su convergencia a la variación cuadrática (demostración en el caso browniano)
- Ruido de microestructura: por qué muestrear cada segundo sesga la varianza realizada, el gráfico de firma y los estimadores de submuestreo y de *kernel*
- Saltos: la variación bipotencia y la separación entre la parte continua y la de saltos
- Pronosticar con la volatilidad realizada: el modelo HAR de Corsi y su comparación con GARCH (GARCH está en el cap. 2)
- La volatilidad implícita: invertir la fórmula de Black-Scholes, existencia y unicidad de la solución (demostración) y el método de Newton con la vega (Black-Scholes está en Finanzas cuantitativas)
- La sonrisa y el sesgo, la estructura temporal y la superficie de volatilidad; condiciones de no arbitraje en calendario y en mariposa
- La varianza implícita libre de modelo: replicar un contrato de varianza con una franja de opciones fuera del dinero (demostración de Carr y Madan) y la fórmula del VIX
- La prima de riesgo de varianza: implícita menos realizada, y su uso como señal de riesgo

**Laboratorios**

- Firma de la volatilidad: mueve la frecuencia de muestreo de 1 segundo a 30 minutos sobre precios simulados con ruido y mira la varianza realizada inflarse a frecuencias altas
- Saltos: siembra un salto en un día simulado con semilla y mira cómo la varianza realizada lo absorbe y la bipotencia no
- HAR frente a GARCH: compara el pronóstico a un día y a un mes de los dos modelos sobre una serie de volatilidad realizada
- Invertir Black-Scholes: mueve el precio de una opción y mira las iteraciones de Newton converger a la volatilidad implícita, y por qué fallan lejos del dinero
- Superficie de volatilidad: recorre precios de ejercicio y vencimientos y mira la sonrisa, el sesgo y dónde una superficie mal interpolada abre un arbitraje de mariposa
- VIX paso a paso: agrega o quita opciones de la franja y mira cómo cambia la varianza implícita y el índice a 30 días

**Prácticas**

- Con una cadena pública de opciones sobre un índice, calcula en Python la volatilidad implícita de cada opción con `scipy.optimize.brentq` y reproduce el cálculo del VIX a 30 días con la fórmula de la franja de opciones. Qué observar: el sesgo de las opciones de venta fuera del dinero y cuánto se acerca tu índice al publicado

**La idea clave:** La volatilidad realizada mide lo que pasó con datos finos; la implícita cotiza lo que el mercado teme, y la diferencia entre las dos es una prima por riesgo.

### 20. Sobreajuste en el *backtesting* de estrategias: sesgo de selección, *deflated Sharpe ratio* y validación con purga

Por qué el mejor de muchos *backtests* casi siempre decepciona, cómo corregir el Sharpe por el número de pruebas y cómo validar sin fugas de información en series de tiempo.

- El *backtest* de una estrategia como prueba de hipótesis, y en qué se diferencia del *backtesting* de un modelo de riesgo (ese está en el cap. 6)
- La razón de Sharpe y su error estándar con rendimientos no normales: el efecto de la asimetría y la curtosis (demostración de Lo y de Mertens)
- Sesgo de selección: el máximo esperado del Sharpe de N estrategias sin habilidad (demostración con estadísticos de orden) y el *backtest* mínimo
- El *deflated Sharpe ratio* de Bailey y López de Prado: el Sharpe probabilístico con el umbral corregido por el número efectivo de pruebas
- La probabilidad de sobreajuste del *backtest* (PBO) con validación cruzada combinatoria simétrica
- Fugas de información en series financieras: etiquetas que se solapan en el tiempo y por qué la validación cruzada clásica las ignora
- Validación cruzada con purga y embargo, y la validación cruzada combinatoria purgada
- Pruebas múltiples: Bonferroni, Holm y la tasa de falsos descubrimientos, y el umbral t de Harvey, Liu y Zhu

**Laboratorios**

- Mil estrategias al azar: genera con semilla estrategias sin habilidad y mira el Sharpe de la mejor crecer con el número de pruebas
- Sharpe con colas: mueve la asimetría y la curtosis de los rendimientos y mira ensancharse el intervalo de confianza del Sharpe
- *Deflated Sharpe*: ingresa el Sharpe observado, la longitud del *backtest* y el número de pruebas y mira la probabilidad de que la habilidad sea real
- Purga y embargo: mueve la duración de las etiquetas y el embargo y mira qué observaciones de entrenamiento se eliminan alrededor de cada bloque de prueba
- Fuga visible: compara el error de un modelo sin habilidad con validación cruzada clásica y con purga y mira desaparecer el falso acierto
- PBO: divide el *backtest* en bloques y mira con qué frecuencia la mejor estrategia dentro de la muestra queda bajo la mediana fuera de ella

**Prácticas**

- Simula en Python cien estrategias sin habilidad sobre rendimientos públicos de un índice, elige la de mayor Sharpe y calcula su *deflated Sharpe ratio*; luego valida un clasificador de dirección con `KFold` y con una validación cruzada con purga y embargo programada a mano. Qué observar: que el Sharpe de la mejor parece significativo y el deflactado no, y que la purga borra la ventaja aparente del clasificador

**La idea clave:** Un *backtest* es una prueba de hipótesis repetida muchas veces: sin corregir por el número de intentos y sin purgar las fugas, el mejor resultado es casi siempre suerte.

### 21. Elasticidad de la demanda y optimización de precios con restricciones en banca y seguros

Estimar cuánto responde cada cliente al precio, elegir la tasa o la prima que maximiza el margen ajustado por riesgo y respetar las restricciones de equidad y de la regulación.

- Elasticidad precio de la demanda: definición, elasticidad constante y la regla del margen inverso a la elasticidad (demostración)
- Demanda de un crédito o de una póliza como elección binaria: el modelo logit de aceptación y su elasticidad (la regresión logística está en Modelos lineales)
- Logit multinomial entre productos o competidores: la independencia de alternativas irrelevantes y sus límites
- Endogeneidad del precio: por qué los datos históricos sesgan la elasticidad, experimentos aleatorios de precio y variables instrumentales
- El precio óptimo de un cliente: margen ajustado por riesgo (PD, LGD y costo de fondeo, o siniestralidad esperada) por probabilidad de aceptación, y la condición de primer orden en el logit (demostración)
- Optimización de la cartera con restricciones: volumen mínimo, siniestralidad o pérdida esperada máxima, multiplicadores de Lagrange y su lectura como precio sombra (demostración de las condiciones de Karush-Kuhn-Tucker)
- Equidad: prohibición de variables protegidas, discriminación indirecta por variables sustitutas y medidas de paridad (la equidad en modelos de aprendizaje automático está en IA responsable)
- Restricciones regulatorias: tasas máximas, prohibición de cobrar más en la renovación que a un cliente nuevo y topes de dispersión de precios como restricciones del problema

**Laboratorios**

- Curva de aceptación: mueve los coeficientes del logit y la tasa ofrecida y mira la probabilidad de aceptación y la elasticidad en cada punto
- Margen por probabilidad: mueve el precio de un crédito y mira la curva del margen esperado y su máximo, que cambia con la PD del cliente
- Sesgo por endogeneidad: compara la elasticidad estimada con precios históricos y con un experimento aleatorio sobre los mismos clientes simulados con semilla
- Precio sombra: fija una meta de volumen y mira cómo baja el precio óptimo y cuánto margen cuesta cada unidad adicional de la restricción
- Equidad a prueba: quita la variable protegida, deja una sustituta correlacionada y mira la diferencia de precio entre grupos que sobrevive
- Regla de renovación: activa la prohibición de cobrar más al cliente que renueva y mira el nuevo precio óptimo y la pérdida de margen de la cartera de seguros

**Prácticas**

- Simula en Python una cartera de solicitantes de crédito con PD y sensibilidad al precio distintas, estima un logit de aceptación con `statsmodels` y resuelve con `scipy.optimize.minimize` las tasas que maximizan el margen ajustado por riesgo con una meta de volumen y una tasa máxima. Qué observar: el multiplicador de la meta de volumen y qué clientes quedan en la tasa máxima

**La idea clave:** El mejor precio no es el más alto ni el más competitivo: es el que iguala el margen marginal con la pérdida de clientes, dentro de lo que la equidad y la regulación permiten.
