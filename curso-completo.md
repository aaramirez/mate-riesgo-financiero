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

### 05. Expected shortfall: estimación, error y horizonte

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

### 06. Backtesting de VaR y de expected shortfall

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

### 10. Scoring de crédito: regresión logística, discriminación, calibración y estabilidad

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
- Un solo siniestro grande: compara el cuantil exacto con la aproximación subexponencial al engrosar la cola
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

### 20. Sobreajuste en el backtesting de estrategias: sesgo de selección, deflated Sharpe ratio y validación con purga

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

---

# Pérdidas, rendimientos y factores de riesgo

*La mesa de tesorería de Banco Ejemplo tiene acciones, euros, un bono y opciones vendidas, y el director de riesgos quiere saber cuánto puede perder mañana. Antes de poner una cifra hay que escribir la pérdida como función de unas pocas cosas que se mueven: un precio, un tipo de cambio, una tasa, una volatilidad. El capítulo construye esa función, la aproxima con derivadas y mira cómo se comportan de verdad los factores.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html.

El material de Matemática está en proceso de curado: puede tener errores.

Toda cifra del informe de riesgos de un banco empieza igual: alguien preguntó cuánto puede perderse de aquí a cierto plazo. Para contestar no hace falta predecir el futuro, pero sí escribir **de qué depende** la pérdida. Este capítulo hace ese primer paso, que usan los veinte capítulos que siguen.

**Observación 1.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares de activos. **Fausto Arismendi**, su director de riesgos, hace las preguntas; **Nieves Landaeta** dirige la mesa de tesorería. Todos los montos están en millones de dólares (M) y el año en curso es 2027. Las tablas son simuladas, salvo los índices de EE. UU. y Europa.

> **Imagínalo así.** La cuenta del supermercado. Si quieres saber cuánto puede subir tu cuenta el mes que viene, no adivinas el total: haces la lista de lo que compras y miras qué precios la mueven. Pan, leche y aceite explican casi todo. La pérdida de un banco se trata igual: se escribe en función de unos pocos «precios» que se mueven y de cuánto tiene de cada cosa.

## La variable de pérdida L = −(V(t + Δ) − V(t)) y el horizonte de riesgo (la definición de VaR está en Teoría del riesgo, cap. 18)

Fausto le pide a Nieves la posición de la mesa al cierre de hoy:

| Posición | Detalle | Valor hoy (M) |
|---|---|---|
| Fondo de acciones | 0,4 M de participaciones a 100 dólares | 40,00 |
| Euros | posición en euros, convertida a dólares | 20,00 |
| Bono del Estado | 50 de nominal, cupón anual 4 %, 5 años, tasa 4 % | 50,00 |
| Opciones de compra **vendidas** | 0,6 M de opciones sobre el fondo, ejercicio 105, 3 meses | −1,43 |

La mesa vendió las opciones: las tiene como **pasivo** (algo que debe), y por eso restan. El valor total es

$$
V(t)=40+20+50-1{,}43=108{,}57\ \text{M}.
$$

**Definición 1.2** (pérdida y horizonte de riesgo). Sea $V(t)$ el valor de una cartera en $t$ y $\Delta>0$ un **horizonte de riesgo** (*risk horizon*, horizonte temporal sobre el que se mide). La **pérdida** (*loss*) del periodo es

$$
L_{t+\Delta}=-\bigl(V(t+\Delta)-V(t)\bigr),\tag{1.1}
$$

con las posiciones de $t$ sin cambiar durante el periodo. Es **positiva si se pierde** y negativa si se gana.

Hoy $V(t)$ se conoce; $V(t+\Delta)$ no, así que $L$ es una variable aleatoria. Todo el resto del curso estudia su distribución.

*Diagrama: **La pérdida es un cambio de valor con el signo cambiado.** Lo de hoy es un número; lo del final del horizonte es una variable aleatoria, y la pérdida lo es también.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-1))

El horizonte no es un detalle: depende de cuánto se tarda en salir de la posición o de cada cuánto se reporta.

- **1 día** para los límites de una mesa, que se vigilan a diario.
- **10 días** (dos semanas hábiles) como plazo clásico de la regulación de riesgo de mercado.
- **1 año** para el crédito y el capital (partes 2 y 3 del curso).

Fijar las posiciones durante $\Delta$ es una convención: la mesa puede operar, pero la medida responde «qué pasa si no hago nada». Además, el paso del tiempo cambia el valor por sí solo (un bono devenga cupón, una opción se acerca a su vencimiento). En este capítulo la revaluación es **instantánea**: los factores se mueven hoy, sin que pase el tiempo. El error es pequeño en un día. Con nada más que un día transcurrido, las opciones vendidas de la mesa dejarían una ganancia de 21 000 dólares.

**Observación 1.3** (de la variable a una cifra). Un número como «la pérdida que solo se supera el 1 % de los días» es una **medida de riesgo** (*risk measure*) de $L$. El **valor en riesgo** (VaR, *value at risk*) y sus propiedades están en [Teoría del riesgo, cap. 18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html); allí el nivel se llama $p$ y aquí, $\alpha$. Los [caps. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) y [4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html) lo calculan para esta mesa. Aquí solo se construye $L$.

## Rendimientos simples y logarítmicos: agregación en el tiempo y entre activos

Un precio pasa de $S_{t-1}$ a $S_t$. Hay dos formas habituales de contar el cambio.

**Definición 1.4** (rendimiento simple y logarítmico). El **rendimiento simple** (*simple return*) es $R_t=S_t/S_{t-1}-1$. El **rendimiento logarítmico** (*log return*) es $r_t=\ln(S_t/S_{t-1})=\ln(1+R_t)$.

**Ejemplo 1.5** (ida y vuelta). Un fondo pasa de 100 a 110 y luego a 99. Los rendimientos simples son $+10\,\%$ y $-10\,\%$, que suman cero, pero se perdió un 1 %. Los logarítmicos son $0{,}09531$ y $-0{,}10536$: suman $-0{,}01005=\ln(0{,}99)$, que es exacto.

Para movimientos pequeños los dos casi coinciden: $R=e^r-1\approx r+r^2/2$. La diferencia es $r^2/2$, así que con $r=1\,\%$ vale cinco milésimas de punto porcentual. En una crisis deja de ser despreciable.

Antes de la regla general, prueba los dos casos.

> **Laboratorio interactivo: Simple o logarítmico: ¿cuál se suma en el tiempo y cuál entre activos?**
>
> En el primer modo, mueve el número de días del fondo de la mesa y compara el rendimiento verdadero con la suma de los simples. Después pasa a «entre activos», haz la apuesta y mueve los pesos y los rendimientos.
>
> **Apuesta:** con la mitad en cada activo, uno sube 30 % y el otro baja 30 %. El promedio de sus dos rendimientos logarítmicos, comparado con el rendimiento logarítmico verdadero de la cartera, ¿es…?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-1

**Proposición 1.6** (quién suma dónde). (a) En el tiempo, los logarítmicos suman: $\ln(S_{t+h}/S_t)=\sum_{k=1}^h r_{t+k}$, y los simples se componen: $1+R_{t\to t+h}=\prod_{k=1}^h(1+R_{t+k})$. (b) Entre activos, los simples se promedian con los pesos: si $w_i$ es la fracción del valor de la cartera en el activo $i$ (con $\sum_i w_i=1$, $w_i\ge0$), entonces $R_P=\sum_i w_iR_i$. (c) En cambio, el logarítmico de la cartera **no** es el promedio de los logarítmicos: $\ln(1+R_P)\ge\sum_i w_i\ln(1+R_i)$, con igualdad solo si todos los $R_i$ con $w_i>0$ son iguales.

**Demostración · [Proposición 1.6](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-agregacion).** (a) Como $S_{t+h}/S_t=\prod_{k=1}^h S_{t+k}/S_{t+k-1}$, el primer resultado sale de que el logaritmo de un producto es la suma de logaritmos; el segundo es la misma identidad antes de tomar logaritmos, con $S_{t+k}/S_{t+k-1}=1+R_{t+k}$.

(b) La cartera vale $W$ y en el activo $i$ hay $w_iW$, que al final del periodo vale $w_iW(1+R_i)$. El total es $W\sum_iw_i(1+R_i)=W\bigl(1+\sum_iw_iR_i\bigr)$, porque los pesos suman 1.

(c) El logaritmo es estrictamente cóncavo. Por la desigualdad de Jensen con los pesos $w_i$,

$$
\ln\Bigl(\sum_i w_i(1+R_i)\Bigr)\ge\sum_i w_i\ln(1+R_i),
$$

y la igualdad solo ocurre si $1+R_i$ es constante entre los activos con peso positivo.

∎

*Diagrama: **Dos rendimientos, dos usos.** La curva $R=e^r-1$ queda por encima de la recta $R=r$; la regla dice cuál sumar en cada dirección.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-2))

Con las dos reglas: el fondo de la mesa, en 2 000 días, tiene logarítmicos que suman $0{,}4826$, es decir, un rendimiento verdadero de $e^{0{,}4826}-1=62{,}0\,\%$. La suma de los simples daría $66{,}3\,\%$. La diferencia de 4 puntos es puro error de método.

**Observación 1.7** (cuál usa el curso). Los **factores de riesgo de precio** (acciones y divisa) se miden en logarítmicos, porque se agregan en el tiempo. Pero la pérdida de la cartera se calcula revaluando cada posición, así que entre posiciones no hace falta promediar nada: se **suman dinero**, no rendimientos.

## Factores de riesgo y el operador de pérdida: acciones, tipos de cambio, tasas y volatilidades

La mesa tiene muchas posiciones, pero se mueven por pocas causas. Esas causas son los **factores de riesgo** (*risk factors*).

**Definición 1.8** (factores de riesgo y operador de pérdida). Sea $Z_t\in\mathbb R^d$ el vector de factores en $t$ y $V(t)=f(t,Z_t)$, con $f$ la función de valoración. Sea $X_{t+\Delta}=Z_{t+\Delta}-Z_t$ el **cambio de los factores**. Entonces

$$
L_{t+\Delta}=-\bigl(f(t+\Delta,Z_t+X_{t+\Delta})-f(t,Z_t)\bigr).\tag{1.2}
$$

Fijado hoy, $t$ y $Z_t=z$, el **operador de pérdida** (*loss operator*) es la función

$$
l_{[t]}(x)=-\bigl(f(t+\Delta,z+x)-f(t,z)\bigr),\qquad L_{t+\Delta}=l_{[t]}(X_{t+\Delta}).\tag{1.3}
$$

El operador es determinista: solo necesita las posiciones de hoy. Lo aleatorio es $X$. Separar «cuánto vale cada cosa» (la función $l$) de «qué puede pasar» (la distribución de $X$) es la idea central de la parte 1.

La mesa usa cuatro factores. Un **punto básico** (pb, *basis point*) es una centésima de punto porcentual.

| Factor | Qué es | Cómo cambia | Desviación diaria de referencia |
|---|---|---|---|
| Acciones | rendimiento log del fondo, $x_A$ | $S\to Se^{x_A}$ | 1,25 % |
| Divisa | rendimiento log del euro en dólares, $x_D$ | $E\to Ee^{x_D}$ | 0,6 % |
| Tasa | cambio de la tasa del bono, $x_y$ | $y\to y+x_y$ | 6 pb |
| Volatilidad | cambio de la volatilidad implícita, $x_\sigma$ | $\sigma\to\sigma+x_\sigma$ | 0,8 puntos |

La **volatilidad implícita** (*implied volatility*) es la desviación que hace que la fórmula de Black-Scholes reproduzca el precio de una opción en el mercado; el [cap. 19](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html) la estudia a fondo. Los factores se mueven juntos, con correlaciones que el [cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) recoge en una matriz $\Sigma$.

La valoración de cada posición, con $S_0=100$ y $y_0=0{,}04$, es

$$
\begin{aligned}
\text{fondo:}\;&0{,}4\,S_0e^{x_A}, &\text{euros:}\;&20\,e^{x_D},\\
\text{bono:}\;&\sum_{t=1}^{5}\frac{c_t}{(1+y_0+x_y)^t}, &\text{opciones:}\;&-0{,}6\;C\bigl(S_0e^{x_A},\,\sigma_0+x_\sigma\bigr),
\end{aligned}
$$

con $c_t=2$ para $t\le4$, $c_5=52$, $\sigma_0=0{,}20$ y $C(S,\sigma)$ el precio de Black-Scholes de una opción de compra de ejercicio 105 a tres meses con tasa continua 4 % (la fórmula se deduce en el curso de [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html)). La opción usa la tasa de hoy: su exposición a la tasa es pequeña y el modelo la ignora. La función `perdida_mesa` de `rf.py` es exactamente $l_{[t]}$.

*Diagrama: **De la posición al factor.** Cada posición depende de uno o dos factores; el operador los junta en un solo número.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-3))

Con el operador, probar un escenario es cambiar cuatro números. Pruébalo antes de leer más.

> **Laboratorio interactivo: La cartera de la mesa: mueve un factor y mira la pérdida exacta de cada posición y la del total**
>
> Arranca en hoy: V(t) = 108,57 M y L = 0. Haz la apuesta y luego mueve cada factor por separado. Termina con el botón del día de estrés.
>
> **Apuesta antes de mover nada:** el fondo de acciones vale 40 M. Si las acciones suben 10 % y nada más cambia, ¿cuánto gana la mesa entera?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-2

**Ejemplo 1.9** (un día de estrés). Las acciones caen 10 % (en logaritmo), el euro 3 %, la tasa sube 50 pb y la volatilidad, 10 puntos: $x=(-0{,}10;\,-0{,}03;\,0{,}005;\,0{,}10)$. La mesa pierde **4,90 M**: 3,81 del fondo, 0,59 de los euros y 1,10 del bono, menos 0,60 que ganan las opciones vendidas. Es 4,5 % de su valor en un solo día.

## Mapeo de posiciones: bonos en los vértices de la curva y opciones en sus griegas

La mesa real puede tener miles de bonos con pagos en miles de fechas. No se puede tratar cada fecha como un factor. El **mapeo** (*mapping*) de posiciones las reduce a una lista corta.

Para los bonos se eligen unos **vértices** (*vertices* o *key points*, plazos fijos de la curva de tasas, por ejemplo 1, 3 y 5 años) y cada flujo se reparte entre los dos vértices que lo encierran. El [curso de Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/12-duracion-e-inmunizacion.html) define la duración y la convexidad que se usan aquí.

**Definición 1.10** (mapeo de un flujo con valor y duración). Un flujo de valor presente $P$ en la fecha $t$, con vértices $t_1<t<t_2$, se sustituye por un par de flujos de valor presente $P_1$ en $t_1$ y $P_2$ en $t_2$ tales que

$$
P_1+P_2=P,\qquad t_1P_1+t_2P_2=tP.\tag{1.4}
$$

La primera condición conserva el valor y la segunda, la duración de Macaulay.

**Proposición 1.11** (existe y es único). El sistema [(1.4)](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#eq:rf01-mapeo) tiene una sola solución, $P_1=P\,\dfrac{t_2-t}{t_2-t_1}$ y $P_2=P\,\dfrac{t-t_1}{t_2-t_1}$, y los dos valores son positivos.

**Demostración · [Proposición 1.11](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-mapeo-unico).** De la primera ecuación, $P_1=P-P_2$. Sustituyendo en la segunda, $t_1P-t_1P_2+t_2P_2=tP$, es decir, $(t_2-t_1)P_2=(t-t_1)P$. Como $t_2>t_1$ se despeja $P_2$ y de ahí $P_1$. Si $t_1<t<t_2$ y $P>0$, los dos numeradores son positivos.

∎

El bono de la mesa tiene flujos en los años 1 a 5. Con los vértices 1, 3 y 5 hay que repartir los de los años 2 y 4. Como la tasa es plana, conservar la duración de Macaulay (4,63 años) conserva también la modificada.

> **Laboratorio interactivo: Mapeo de un bono: reparte sus flujos en los vértices y mira el error cuando la curva se mueve**
>
> Elige los vértices y aplica un choque paralelo (la misma subida en todos los plazos) o un giro de pendiente (los plazos cortos bajan y los largos suben). Haz la apuesta antes de tocar los deslizadores.
>
> **Apuesta:** ¿qué choque engaña más al mapeo: subir toda la curva 100 pb, o girarla (de −50 pb a 1 año a +50 pb a 5 años)?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-3

*Diagrama: **El bono en tres vértices.** El flujo del año 2 se parte a medias entre 1 y 3; el del año 4, entre 3 y 5.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-4))

**Proposición 1.12** (por qué un choque engaña más que otro). Sea $\Delta y_s$ el cambio de la tasa en el plazo $s$ y $y$ la tasa plana de hoy. Al primer orden, el error de reemplazar un flujo por su mapeo es

$$
\text{error}\approx\frac{1}{1+y}\bigl(t_1P_1\,\Delta y_{t_1}+t_2P_2\,\Delta y_{t_2}-tP\,\Delta y_t\bigr).
$$

Si el choque es paralelo ($\Delta y_s=a$), este término es cero y el error es de segundo orden, por convexidad. Si el choque tiene pendiente ($\Delta y_s=a+bs$), en general no es cero.

**Demostración · [Proposición 1.12](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-error-mapeo).** La pérdida de un flujo de valor $P$ a plazo $s$ al subir la tasa en $\Delta y_s$ es $P\bigl[1-\bigl((1+y)/(1+y+\Delta y_s)\bigr)^s\bigr]$, cuya derivada en $\Delta y_s=0$ es $sP/(1+y)$. El error es la pérdida del mapeo menos la del flujo, lo que da la fórmula. Con $\Delta y_s=a+bs$, el paréntesis vale $a(t_1P_1+t_2P_2-tP)+b(t_1^2P_1+t_2^2P_2-t^2P)$. El primer término es cero por [(1.4)](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#eq:rf01-mapeo). Con $\lambda=(t-t_1)/(t_2-t_1)$, el segundo es $bP\bigl[(1-\lambda)t_1^2+\lambda t_2^2-t^2\bigr]$; como $t=(1-\lambda)t_1+\lambda t_2$ y $s\mapsto s^2$ es estrictamente convexa, el corchete es positivo.

∎

El mapeo conserva dos números, y con ellos protege de los movimientos que esos dos números describen. Los giros piden más vértices o más condiciones, por ejemplo conservar además la convexidad o la varianza de la pérdida.

Las opciones no se reparten en plazos: se resumen en sus **griegas** (*Greeks*), las derivadas de su precio:

**Definición 1.13** (delta, gamma y vega). La **delta** $\Delta_C=\partial C/\partial S$, la **gamma** $\Gamma=\partial^2C/\partial S^2$ y la **vega** $\nu=\partial C/\partial\sigma$.

Para la opción de la mesa, $\Delta_C=0{,}3677$, $\Gamma=0{,}0377$ y $\nu=18{,}84$ (por unidad de volatilidad). «Mapear a sus griegas» es tratar la opción como $\Delta_C$ unidades del fondo más un término de curvatura y otro de volatilidad. Así, 0,6 M de opciones vendidas compensan parte de las 0,4 M de participaciones: la **exposición neta** a las acciones es

$$
(0{,}4-0{,}6\cdot0{,}3677)\cdot100=17{,}94\ \text{M},
$$

no 40 M. Recuerda que la delta cambia con el precio: esa exposición es válida solo cerca de hoy.

## Linealización por Taylor: la pérdida delta y la pérdida delta-gamma

Revaluar la mesa son unas fórmulas; revaluar miles de opciones exóticas, un millón de veces, es caro. La idea es sustituir $l(x)$ por un polinomio en $x$, construido con las derivadas en $x=0$.

**Definición 1.14** (pérdida delta y delta-gamma). Sea $b$ el vector de las primeras derivadas de $f$ respecto de los factores y $G$ la matriz de las segundas, en $x=0$. La **pérdida delta** (*delta approximation*) es $L^{\delta}=-b^\top x$ y la **pérdida delta-gamma** (*delta-gamma approximation*),

$$
L^{\delta\gamma}=-\bigl(b^\top x+\tfrac12\,x^\top Gx\bigr).\tag{1.5}
$$

> **Laboratorio interactivo: Delta frente a delta-gamma: mueve el subyacente de una opción y compara la pérdida exacta con sus dos aproximaciones**
>
> Arranca sin movimiento. Antes de mover el deslizador, apuesta. Después cambia la variable de la expansión y compara cuál de las dos se comporta mejor en los extremos.
>
> **Apuesta:** la mesa vendió 0,6 M de opciones de compra. Si el subyacente sube 10 %, la pérdida que estima la delta, ¿queda por encima, igual o por debajo de la pérdida exacta?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-4

Para la mesa, en el orden (acciones, divisa, tasa, volatilidad), las sensibilidades en M por unidad de factor son

$$
b=(17{,}94;\;20{,}00;\;-222{,}59;\;-11{,}30),\qquad \operatorname{diag}G=(-208{,}15;\;20{,}00;\;1\,250{,}62;\;0).
$$

Se leen así: un rendimiento de 1 % en las acciones hace ganar unos 0,18 M; una subida de 1 punto porcentual en la tasa hace perder unos 2,23 M. La curvatura de las acciones es **negativa** ($-208$) porque pesa la gamma vendida. El mapa que aquí se usa no incluye las derivadas cruzadas (por ejemplo, entre precio y volatilidad) ni la segunda derivada en volatilidad.

¿Cuánto se puede equivocar un polinomio de Taylor? La respuesta es el resto en forma integral.

**Teorema 1.15** (error de Taylor). Sea $h:\mathbb R\to\mathbb R$ con $n+1$ derivadas continuas. Entonces

$$
h(1)=\sum_{k=0}^{n}\frac{h^{(k)}(0)}{k!}+\int_0^1\frac{(1-s)^n}{n!}\,h^{(n+1)}(s)\,ds,\tag{1.6}
$$

y existe $\theta\in(0,1)$ tal que el resto vale $h^{(n+1)}(\theta)/(n+1)!$.

**Demostración · [Teorema 1.15](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-taylor).** Por inducción sobre $n$. Con $n=0$ es el teorema fundamental del cálculo, $h(1)=h(0)+\int_0^1h'(s)\,ds$. Supón la fórmula para $n-1$, con resto $I_{n-1}=\int_0^1\frac{(1-s)^{n-1}}{(n-1)!}h^{(n)}(s)\,ds$. Integrando por partes con $u=h^{(n)}(s)$ y $dv=\frac{(1-s)^{n-1}}{(n-1)!}ds$, de modo que $v=-(1-s)^n/n!$,

$$
I_{n-1}=\frac{h^{(n)}(0)}{n!}+\int_0^1\frac{(1-s)^n}{n!}h^{(n+1)}(s)\,ds,
$$

que da la fórmula para $n$. Para la segunda parte, sean $m$ y $M$ el mínimo y el máximo de $h^{(n+1)}$ en $[0,1]$. Como el peso $(1-s)^n/n!$ es no negativo y suma $1/(n+1)!$, el resto está entre $m/(n+1)!$ y $M/(n+1)!$; por el teorema del valor intermedio existe $\theta$.

∎

**Corolario 1.16** (errores de las dos aproximaciones). Con $h(s)=l(sx)$: el error de la pérdida delta es $\tfrac12x^\top\nabla^2l(\theta x)\,x$ y el de la delta-gamma es $\tfrac16\sum_{ijk}\partial_{ijk}l(\theta' x)\,x_ix_jx_k$ (con las derivadas completas, incluidas las cruzadas), para ciertos $\theta,\theta'\in(0,1)$. En particular, el primero es de orden $\|x\|^2$ y el segundo, de orden $\|x\|^3$.

**Demostración · [Corolario 1.16](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-error-delta).** $h'(s)=\nabla l(sx)^\top x$, $h''(s)=x^\top\nabla^2l(sx)\,x$ y $h'''(s)$ es la suma de las terceras derivadas por $x_ix_jx_k$. Como $l(0)=0$ y $\nabla l(0)=-b$, [Teorema 1.15](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-taylor) con $n=1$ y $n=2$ da las dos afirmaciones. Las derivadas continuas son acotadas cerca de 0, de ahí los órdenes.

∎

**Observación 1.17** (el signo del error). El precio de una opción de compra es convexo y creciente en $S$, y $S_0e^{x}$ es convexo en $x$, así que el precio es convexo en $x$. La tangente de una función convexa queda por debajo: quien **vende** opciones pierde al menos lo que dice su delta (la pérdida es $0{,}6\,(C-C_0)$).

*Diagrama: **La tangente y la parábola.** La delta es la recta tangente en el punto de hoy; la delta-gamma, la parábola que además copia la curvatura.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-5))

Para la mesa completa, moviendo solo las acciones (y la última fila, el día de estrés):

| Escenario | Exacta (M) | Delta (M) | Delta-gamma (M) |
|---|---|---|---|
| Acciones −5 % | 1,129 | 0,897 | 1,157 |
| Acciones +5 % | −0,617 | −0,897 | −0,637 |
| Acciones +10 % | −0,641 | −1,794 | −0,753 |
| Estrés del ejemplo | 4,896 | 4,637 | 5,653 |

En la subida del 10 % la delta promete ganar casi 1,8 M y la mesa gana 0,64: la gamma negativa se come la diferencia. En el día de estrés, en cambio, la delta-gamma **se pasa** (5,65 frente a 4,90) y queda más lejos que la delta. Le falta el término cruzado entre precio y volatilidad, pero eso no lo explica todo: al añadirlo da 5,16 M y, con todo el segundo orden, 5,20 M, todavía más lejos que la delta. El resto lo ponen los términos de tercer orden en adelante, que en un choque de este tamaño pesan. Más derivadas no garantizan menos error: el orden $\|x\|^3$ del corolario vale con la matriz completa y para movimientos pequeños.

*Diagrama: **La mesa frente a las acciones.** La curva exacta se separa de la recta delta en los dos extremos, porque la mesa vendió opciones.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-6))

*Diagrama: **El procedimiento de linealización.** Se deriva una vez, se evalúa muchas y se comprueba contra la revaluación completa.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-7))

## Hechos estilizados de los rendimientos: colas pesadas, asimetría y agrupamiento de la volatilidad

Ya tienes $l(x)$. Falta saber cómo se comporta $X$. Los rendimientos financieros repiten tantas regularidades, en mercados y épocas distintas, que se les llama **hechos estilizados** (*stylized facts*). Para nombrarlas hacen falta tres medidas.

**Definición 1.18** (asimetría, curtosis y autocorrelación). Para una variable $X$ de media $\mu$ y varianza $\sigma^2$, la **asimetría** (*skewness*) es $E[(X-\mu)^3]/\sigma^3$ y la **curtosis** (*kurtosis*), $E[(X-\mu)^4]/\sigma^4$. Una normal tiene curtosis 3; la **curtosis en exceso** es la curtosis menos 3. La **autocorrelación** (*autocorrelation*) de rezago $k$ es la correlación entre $X_t$ y $X_{t-k}$ (la estacionariedad y sus propiedades están en [Series de tiempo](https://aaramirez.github.io/mate-series-de-tiempo/01-nociones-basicas.html)).

Una **cola pesada** (*heavy* o *fat tail*) es una probabilidad de valores extremos mucho mayor que la normal, y se nota en una curtosis alta. El laboratorio compara tres series con una normal de igual media y varianza.

> **Laboratorio interactivo: Colas y rachas: compara los rendimientos con una normal de igual varianza en el histograma, el gráfico Q-Q y la autocorrelación de los cuadrados**
>
> Empieza viendo la serie del fondo. Haz la apuesta, recorre las cuatro vistas y cambia de serie; la normal independiente sirve de control.
>
> **Apuesta:** la autocorrelación de orden 1 de los **cuadrados** de los rendimientos del fondo, ¿está cerca de 0, de 0,2 o de 0,8?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-lab-5

El **gráfico Q-Q** (*quantile-quantile plot*) enfrenta los cuantiles observados con los de la normal: si los datos fueran normales, los puntos caerían sobre la diagonal.

*Diagrama: **Colas pesadas.** Con la escala logarítmica se ve que los días a más de 3 desviaciones son mucho más frecuentes que en la normal.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-8))

En el fondo de la mesa, con una desviación diaria de 1,34 %, una normal esperaría unos 5 días de 2 000 a más de 3 desviaciones; hubo 29. A más de 4 desviaciones esperaría 0,13; hubo 12. La curtosis en exceso de los cuatro factores es 8,0, 6,5, 3,8 y 4,1. Los índices reales semanales de EE. UU. y Europa (fuente: biblioteca de datos de Kenneth R. French) lo confirman: curtosis en exceso de 5,7 y 7,3 y asimetría de −0,57 y −0,87. La **asimetría negativa** dice que las caídas grandes son más frecuentes o más hondas que las subidas grandes.

El tercer hecho es el **agrupamiento de la volatilidad** (*volatility clustering*): los días movidos vienen en rachas. Los rendimientos casi no tienen memoria, pero su tamaño sí.

*Diagrama: **El signo no se predice; el tamaño sí.** La autocorrelación de los rendimientos casi siempre cabe en la banda de ruido; la de sus cuadrados no.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-9))

En el fondo, la autocorrelación de rezago 1 es 0,011 en los rendimientos y 0,201 en los cuadrados; en el índice de EE. UU. real, −0,079 y 0,301. La banda de ruido $\pm2/\sqrt n$ es la zona en la que cae casi siempre la autocorrelación de datos independientes.

¿Por qué aparecen juntos las rachas y las colas? Porque mezclar días tranquilos y días agitados produce colas pesadas, aunque cada día por separado sea normal.

**Proposición 1.19** (una volatilidad que cambia engorda las colas). Sea $X=\sigma Z$ con $Z$ normal estándar y $\sigma>0$ aleatoria, independiente de $Z$, con $E[\sigma^4]<\infty$. Entonces la curtosis de $X$ es $3\,E[\sigma^4]/(E[\sigma^2])^2\ge3$, con igualdad solo si $\sigma$ es constante.

**Demostración · [Proposición 1.19](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-mezcla).** $E[X]=E[\sigma]\,E[Z]=0$. Por independencia, $E[X^2]=E[\sigma^2]\,E[Z^2]=E[\sigma^2]$ y $E[X^4]=E[\sigma^4]\,E[Z^4]=3E[\sigma^4]$. El cociente es el de la proposición. Por Jensen con la función cuadrado, $E[\sigma^4]=E[(\sigma^2)^2]\ge(E[\sigma^2])^2$, con igualdad solo si $\sigma^2$ es constante.

∎

El [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) modela esa $\sigma_t$ cambiante con **GARCH** (*generalized autoregressive conditional heteroskedasticity*, varianza condicional autorregresiva) y la estima.

### Práctica (en la terminal): Descarga precios públicos de un índice bursátil y de un tipo de cambio y calcula la autocorrelación de los rendimientos logarítmicos y la de sus cuadrados

Creas la carpeta `rfin` del curso, con su entorno virtual de Python, que usan todos los capítulos. Los precios salen sin registro del servicio de gráficos de Yahoo; si falla, el programa usa la tabla simulada de la mesa.

1. Crea la carpeta, el entorno y descarga el módulo de datos del curso.

```
# Windows
mkdir $HOME\rfin
cd $HOME\rfin
python -m venv .venv
.venv\Scripts\activate
pip install numpy scipy pandas matplotlib statsmodels arch
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py

# macOS y Linux
mkdir -p ~/rfin
cd ~/rfin
python3 -m venv .venv
source .venv/bin/activate
pip install numpy scipy pandas matplotlib statsmodels arch
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
```

2. Guarda este programa como `hechos.py`.

```
"""Cap. 1: ¿se correlacionan los rendimientos? ¿Y sus cuadrados? Uso: python hechos.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import rf

SERIES = {"S&P 500": "%5EGSPC", "EUR/USD": "EURUSD%3DX"}

def precios(simbolo):
    """Cierres diarios de los últimos 20 años, desde el servicio de gráficos de Yahoo."""
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?range=20y&interval=1d"
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=30) as respuesta:
        datos = json.load(respuesta)["chart"]["result"][0]
    fechas = pd.to_datetime(datos["timestamp"], unit="s").normalize()
    return pd.Series(datos["indicators"]["quote"][0]["close"], index=fechas).dropna()

def sin_saltos(p, limite=0.03):
    """Quita los cierres que se apartan más de un 3 % de la mediana de sus cinco días vecinos (errores de la fuente)."""
    lejos = (p / p.rolling(5, center=True, min_periods=1).median() - 1).abs() > limite
    print(f"EUR/USD: descarto {lejos.sum()} cierres que saltan y vuelven")
    return p[~lejos]

def rendimientos():
    try:
        p = {nombre: precios(s) for nombre, s in SERIES.items()}
        p["EUR/USD"] = sin_saltos(p["EUR/USD"])
        return {nombre: np.log(x).diff().dropna() for nombre, x in p.items()}
    except Exception as error:
        print("No se pudo descargar:", error)
        print("Uso la tabla simulada de la mesa (rf.mercado()), que necesita rf.py.")
        m = rf.mercado()
        return {"acciones (simulado)": m.acciones, "divisa (simulada)": m.divisa}

series = rendimientos()
fig, ejes = plt.subplots(len(series), 2, figsize=(10, 6), sharex=True, sharey=True)
for fila, (nombre, r) in zip(ejes, series.items()):
    n, extremos = len(r), int((np.abs(r - r.mean()) > 4 * r.std()).sum())
    print(f"\n{nombre}: {n} rendimientos, desviación diaria {100 * r.std():.2f} %, "
          f"días a más de 4 desviaciones: {extremos}")
    for eje, x, titulo in ((fila[0], r, "rendimientos"), (fila[1], r ** 2, "cuadrados")):
        rho = [x.autocorr(k) for k in range(1, 21)]
        eje.bar(range(1, 21), rho)
        eje.axhspan(-2 / np.sqrt(n), 2 / np.sqrt(n), alpha=0.2)
        eje.set_title(f"{nombre}: {titulo}")
        print(f"  autocorrelación de los {titulo:12s} rezagos 1, 2, 5, 10: "
              + "  ".join(f"{rho[k - 1]:+.3f}" for k in (1, 2, 5, 10)))
    print(f"  banda de ruido, ± 2 / raíz(n): {2 / np.sqrt(n):.3f}")
plt.tight_layout()
plt.savefig("hechos.png", dpi=120)
plt.show()
```

3. Córrelo.

```
# Windows
python hechos.py

# macOS y Linux
python3 hechos.py
```

**Qué observar:** la autocorrelación de los cuadrados sale claramente fuera de la banda de ruido y se mantiene positiva muchos rezagos; la de los rendimientos es mucho menor. Con datos de diciembre de 2026, en el S&P 500 los cuadrados dan 0,32, 0,43, 0,32 y 0,25 (rezagos 1, 2, 5 y 10) y en EUR/USD, 0,20, 0,16, 0,14 y 0,13. El S&P muestra además una autocorrelación de rezago 1 de −0,12, fuera de la banda pero pequeña. El filtro importa: Yahoo trae algunos cierres erróneos del euro en 2008, y sin quitarlos la autocorrelación de rezago 1 salta a −0,19 y la de sus cuadrados a 0,49. Mirar los datos antes de modelarlos es parte del trabajo de riesgo. Tus cifras cambian con la fecha.

## Distribución incondicional y condicional de la pérdida

La pregunta «¿cuánto puedo perder mañana?» admite dos respuestas según lo que se sepa.

**Definición 1.20** (distribución incondicional y condicional). La distribución **incondicional** de $L_{t+1}$ es la de un día cualquiera, sin mirar el pasado. La **condicional** es la de $L_{t+1}$ dada la información $\mathcal F_t$ disponible hoy (todo lo observado hasta $t$): $L_{t+1}\mid\mathcal F_t=l_{[t]}(X_{t+1})\mid\mathcal F_t$.

Las dos comparten la misma función $l_{[t]}$; cambia la distribución de $X$. La incondicional se estima mezclando todos los días; la condicional pregunta «¿cómo están los mercados ahora?».

**Proposición 1.21** (varianza total). Si $E[L^2]<\infty$, $\operatorname{Var}(L)=E\bigl[\operatorname{Var}(L\mid\mathcal F)\bigr]+\operatorname{Var}\bigl(E[L\mid\mathcal F]\bigr)$.

**Demostración · [Proposición 1.21](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-varianza-total).** Sea $m=E[L\mid\mathcal F]$. Entonces $E\bigl[(L-E L)^2\bigr]=E\bigl[(L-m)^2\bigr]+E\bigl[(m-EL)^2\bigr]+2E\bigl[(L-m)(m-EL)\bigr]$. El último término es cero: $m-EL$ depende solo de $\mathcal F$ y $E[L-m\mid\mathcal F]=0$. El primer término es $E[\operatorname{Var}(L\mid\mathcal F)]$ por la propiedad de la torre y el segundo es $\operatorname{Var}(m)$, porque $E[m]=EL$.

∎

Para un horizonte de un día la media es casi cero, así que la varianza incondicional es, sobre todo, el **promedio de las varianzas condicionales**: calmas y crisis juntas.

El fondo lo muestra. Sus 2 000 días tienen una desviación de 1,34 %. Con ella, una normal diría que caer más de $2{,}3263\cdot1{,}34=3{,}12\,\%$ ocurre un día de cada cien, unas 20 veces; pasó 25 veces, y no repartidas. En los primeros 1 700 días, desviación 1,24 %, fueron 16 (0,9 %); en los 40 días de la crisis simulada (desviación 3,43 %), 5 (12,5 %); en los últimos 260 (1,43 %), 4 (1,5 %).

*Diagrama: **Una cifra para todos los días, o una para cada uno.** La línea incondicional es plana y la crisis la cruza muchas veces; la densidad de la crisis es mucho más ancha.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#01-diagrama-10))

¿Cuál usar? La incondicional sirve para preguntas de largo plazo (capital, comparar carteras); la condicional, para los límites de mañana. El [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) enseña a estimar la condicional y el [cap. 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html), a comprobar contra los datos si la cifra era buena.

> **En la práctica.** Los sistemas de riesgo de mercado de un banco tienen este capítulo como arquitectura: un almacén de posiciones, un catálogo de **factores de riesgo** (cientos o miles), una biblioteca de valoración que es el operador de pérdida, y un motor que aplica escenarios. La norma de Basilea para riesgo de mercado ([d457](https://www.bis.org/bcbs/publ/d457.htm)) pide, en su método estándar, sensibilidades delta, vega y curvatura por factor. El cálculo de sensibilidades y valoraciones se hace con bibliotecas como [QuantLib](https://www.quantlib.org/), libre, o con plataformas comerciales; en Python, con NumPy y `pandas`, como aquí.

## Ejercicios

**Ejercicio 1.1** ★☆☆. Un precio pasa de 80 a 92 y luego a 83. Calcula los dos rendimientos simples, los dos logarítmicos y el total, y comprueba cuál suma.

**Pista.** El total es $83/80-1$.

**Solución.** $R_1=15\,\%$, $R_2=-9{,}78\,\%$; su suma, $5{,}22\,\%$, no es el total $3{,}75\,\%$. $r_1=0{,}13976$, $r_2=-0{,}10295$; la suma es $0{,}03681=\ln(83/80)$.

**Ejercicio 1.2** ★☆☆. Una cartera tiene 70 % en A, que rinde $+4\,\%$, y 30 % en B, que rinde $-2\,\%$. Calcula su rendimiento simple, su logarítmico y el promedio de los logarítmicos.

**Pista.** Usa [Proposición 1.6](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-agregacion).

**Solución.** Simple: $0{,}7\cdot4\,\%-0{,}3\cdot2\,\%=2{,}2\,\%$. Logarítmico: $\ln1{,}022=0{,}02176$. Promedio de logarítmicos: $0{,}7\ln1{,}04+0{,}3\ln0{,}98=0{,}02139$, menor, como dice Jensen.

**Ejercicio 1.3** ★☆☆. Calcula la pérdida delta y delta-gamma de la mesa para $x=(-0{,}02;\;0{,}01;\;0{,}001;\;0)$.

**Pista.** $L^\delta=-(17{,}94\,x_A+20\,x_D-222{,}59\,x_y)$; para la delta-gamma resta $\tfrac12\sum_iG_{ii}x_i^2$.

**Solución.** $L^\delta=-(-0{,}3587+0{,}2-0{,}2226)=0{,}3813$ M. El término cuadrático es $\tfrac12(-208{,}15\cdot0{,}0004+20\cdot0{,}0001+1\,250{,}62\cdot10^{-6})=-0{,}0400$, así que $L^{\delta\gamma}=0{,}4213$. La revaluación completa da 0,4196.

**Ejercicio 1.4** ★★☆. Demuestra que para todo $r$ se cumple $R=e^r-1\ge r$, y que $R-r=\tfrac12 r^2e^{\theta r}$ para algún $\theta\in(0,1)$.

**Pista.** Aplica [Teorema 1.15](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-taylor) a $h(s)=e^{sr}$ con $n=1$.

**Solución.** $h(0)=1$, $h'(0)=r$ y $h''(s)=r^2e^{sr}$. El teorema da $e^r=1+r+\tfrac12r^2e^{\theta r}$, que es la igualdad; como el último término es no negativo, $e^r-1\ge r$, con igualdad solo si $r=0$.

**Ejercicio 1.5** ★★☆. Demuestra que con un solo vértice $t_1\ne t$ no se pueden conservar valor y duración, y que con tres vértices $t_1<t_2<t_3$ la solución no es única.

**Pista.** Cuenta ecuaciones e incógnitas.

**Solución.** Con un vértice, $P_1=P$ por el valor y entonces $t_1P=tP$ obliga a $t_1=t$. Con tres hay dos ecuaciones lineales en tres incógnitas; las filas $(1,1,1)$ y $(t_1,t_2,t_3)$ son independientes, así que las soluciones forman una recta. Para elegir una hace falta una tercera condición, por ejemplo la convexidad.

**Ejercicio 1.6** ★★☆. Sea $g$ convexa y creciente y $u$ convexa. Demuestra que $g\circ u$ es convexa, y concluye que el precio de la opción de la mesa es convexo en el rendimiento logarítmico.

**Pista.** Aplica primero la convexidad de $u$ y después la monotonía y la convexidad de $g$.

**Solución.** Para $\lambda\in[0,1]$, $u(\lambda x+(1-\lambda)y)\le\lambda u(x)+(1-\lambda)u(y)$. Como $g$ crece, $g(u(\lambda x+(1-\lambda)y))\le g(\lambda u(x)+(1-\lambda)u(y))$, y por convexidad de $g$ eso es $\le\lambda g(u(x))+(1-\lambda)g(u(y))$. Con $g=C$ (creciente y convexa en $S$) y $u(x)=S_0e^x$, el precio es convexo en $x$.

**Ejercicio 1.7** ★★★. El fondo tiene un 2 % de días con $\sigma=3{,}43\,\%$ y el resto con $\sigma=1{,}24\,\%$ (independientes del signo, con $Z$ normal). Calcula la desviación y la curtosis incondicionales.

**Pista.** Usa [Proposición 1.19](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#rf01-mezcla) con $\sigma$ discreta.

**Solución.** En unidades de $(1\,\%)^2$: $E\sigma^2=0{,}98\cdot1{,}531+0{,}02\cdot11{,}772=1{,}736$, así que la desviación es $1{,}32\,\%$. $E\sigma^4=0{,}98\cdot2{,}344+0{,}02\cdot138{,}6=5{,}069$. La curtosis es $3\cdot5{,}069/1{,}736^2=5{,}05$: un 2 % de días agitados basta para casi duplicar el valor normal.

**Ejercicio 1.8** ★★★. Una pérdida $l$ de un solo factor tiene $|l'''(x)|\le K$ en $[-a,a]$. Demuestra que el error de la delta-gamma no pasa de $Ka^3/6$ y explica qué dice sobre el error en la dirección contraria al movimiento.

**Pista.** Usa el resto integral [(1.6)](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html#eq:rf01-resto) con $n=2$.

**Solución.** Con $h(s)=l(sx)$, $h'''(s)=l'''(sx)\,x^3$, así que el resto es $\int_0^1\tfrac{(1-s)^2}{2}l'''(sx)\,x^3ds$ y su valor absoluto no pasa de $K|x|^3\int_0^1\tfrac{(1-s)^2}{2}ds=K|x|^3/6\le Ka^3/6$. La cota no dice el signo: el error puede ser a favor o en contra según el signo de $l'''x^3$.

## Con la IA

### Prompt para la IA: Mapea mi cartera

```
Te describo una cartera (posiciones y montos). Ayúdame a escribir sus factores de riesgo y su operador de pérdida: pregúntame una cosa a la vez, señala qué posición depende de qué factor y qué exposiciones estoy ignorando. No inventes cifras.
```

### Prompt para la IA: Revisa mi demostración

```
Voy a demostrar que el promedio ponderado de los rendimientos logarítmicos es menor o igual que el logarítmico de la cartera. Dame solo pistas, señala el paso que falla y no me des la demostración completa hasta que yo lo pida.
```

## La idea clave

La pérdida de una cartera es el cambio de su valor con signo contrario, $L=-(V(t+\Delta)-V(t))$, y se escribe como un operador $l(x)$ de unos pocos cambios de factores. Los rendimientos logarítmicos suman en el tiempo; los simples, entre activos. El mapeo y las derivadas simplifican $l$, con errores que se pueden calcular: la delta, del orden de $\|x\|^2$; la delta-gamma completa, del orden de $\|x\|^3$. Los factores reales tienen colas pesadas, asimetría y rachas, y por eso importa distinguir la distribución incondicional de la condicional.

*Toda medida de riesgo de mercado empieza por escribir la pérdida como función de unos pocos factores.*

## Pruébate

### Pruébate

- **¿Qué signo tiene la pérdida cuando la cartera sube de valor?**
  Respuesta: Negativo: es una ganancia.
- **¿Qué rendimiento se suma a lo largo del tiempo y cuál entre activos?**
  Respuesta: El logarítmico en el tiempo; el simple entre activos.
- **¿Qué separa el operador de pérdida?**
  Respuesta: Cuánto vale cada posición ($l$) de lo que puede pasar ($X$).
- **¿Qué conserva el mapeo de un bono y de qué no protege?**
  Respuesta: Valor presente y duración; no protege de giros de la curva ni del segundo orden.
- **¿Por qué una mesa que vendió opciones gana menos de lo que dice la delta?**
  Respuesta: Porque su gamma es negativa.
- **¿Qué muestra la autocorrelación de los cuadrados?**
  Respuesta: Que los movimientos grandes vienen en rachas, aunque el signo no se prediga.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo mapea RiskMetrics un flujo conservando la varianza en lugar de la duración?
   Pista: busca «RiskMetrics cash flow mapping variance».
2. ¿Qué es el efecto apalancamiento, que relaciona caídas y volatilidad?
   Pista: busca «leverage effect stock volatility».
3. ¿Qué son la vanna y la volga, las derivadas que faltan en la tabla de la mesa?
4. ¿Por qué la volatilidad implícita suele cambiar con el precio de ejercicio de la opción?
   Pista: busca «volatility smile».
5. ¿Qué es un punto de la curva cupón cero y cómo se construye?
   Pista: busca «bootstrapping yield curve».

## Para saber más

### Para saber más

- [Cont: Empirical properties of asset returns: stylized facts and statistical issues](https://econpapers.repec.org/article/tafquantf/v_3a1_3ay_3a2001_3ai_3a2_3ap_3a223-236.htm) · el artículo clásico sobre los hechos estilizados
- [Comité de Basilea: requisitos mínimos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · factores de riesgo y sensibilidades en la norma
- [Kenneth R. French: biblioteca de datos](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) · la fuente de los índices semanales
- [Teorema de Taylor (Wikipedia)](https://en.wikipedia.org/wiki/Taylor%27s_theorem) · las formas del resto, en inglés
- [Griegas (Wikipedia)](https://en.wikipedia.org/wiki/Greeks_%28finance%29) · delta, gamma, vega y las demás
- [pandas: Series.autocorr](https://pandas.pydata.org/docs/reference/api/pandas.Series.autocorr.html) · la función de la práctica
- [QuantLib](https://www.quantlib.org/) · biblioteca libre de valoración

---

# Volatilidad condicional: EWMA y GARCH

*La volatilidad de los mercados llega en rachas: a un día agitado le suelen seguir otros. Este capítulo estima la volatilidad de mañana con la información de hoy, con el promedio exponencial (EWMA), con GARCH y sus versiones asimétricas, y con covarianzas que cambian en el tiempo, y lo aplica a la mesa de tesorería del Banco Ejemplo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html.

El material de Matemática está en proceso de curado: puede tener errores.

Fausto Arismendi quiere saber cuánto puede moverse **mañana** el fondo de acciones de la mesa. Puede mirar la desviación de los últimos ocho años, que da 1,34 % al día, o mirar lo que pasó la semana pasada. Si la semana fue agitada, las dos respuestas no coinciden, y la segunda suele acertar más.

**Observación 2.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa tiene un fondo de acciones de 40 M (millones de dólares). Sus 2 000 rendimientos diarios son **simulados** e incluyen una crisis de 40 días que empieza el día 1 701. La pérdida de la cartera está en el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html).

> **Imagínalo así.** El pronóstico del tiempo. Para saber si mañana lloverá no basta con el promedio anual de lluvia: pesa mucho que hoy esté lloviendo. Pero tampoco se puede suponer que la tormenta durará para siempre; a la larga, el tiempo vuelve a lo normal.

En todo el capítulo $r_t$ es el rendimiento del día $t$, $\mathcal F_t$ la información disponible al cierre del día $t$ y

$$
\sigma^2_{t+1}=\operatorname{Var}(r_{t+1}\mid\mathcal F_t)
$$

la **varianza condicional** (*conditional variance*): la de mañana, sabiendo lo de hoy. La **volatilidad** (*volatility*) es su raíz. La varianza **incondicional** es la de siempre, sin mirar el pasado reciente.

## Volatilidad histórica con ventana móvil y su efecto fantasma

El estimador más simple toma los últimos $m$ días y promedia sus cuadrados (con media cero, que a un día es una aproximación razonable):

$$
\hat\sigma^2_{t+1}=\frac1m\sum_{k=0}^{m-1}r_{t-k}^2 .\tag{2.1}
$$

Es la **ventana móvil** (*rolling window*). Todos los días de la ventana pesan lo mismo, $1/m$, y los anteriores no pesan nada. Ese corte brusco trae un problema.

**Proposición 2.2** (lo que hace la ventana al avanzar un día)

$$
\hat\sigma^2_{t+2}-\hat\sigma^2_{t+1}=\frac{r_{t+1}^2-r_{t+1-m}^2}{m}.\tag{2.2}
$$

**Demostración · [Proposición 2.2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-fantasma).** Las dos sumas de [(2.1)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ventana) comparten los $m-1$ términos $r_t^2,\dots,r_{t-m+2}^2$. Al restarlas solo quedan el que entra, $r_{t+1}^2$, y el que sale, $r_{t+1-m}^2$, ambos divididos entre $m$.

∎

El estimador se mueve tanto por **el día que entra** como por **el día que sale**, que ocurrió hace $m$ días y no dice nada del presente. Es el **efecto fantasma** (*ghost effect*). En la mesa, con $m=250$, el día 1 729 las acciones cayeron un 12,2 %. La volatilidad estimada subió de golpe y se quedó arriba 250 días; cuando ese día salió de la ventana, bajó de 1,71 % a 1,53 % de un día para otro, sin que en el mercado hubiera pasado nada.

*Diagrama: **El fantasma.** Ventana de 60 y de 250 días alrededor de la crisis. La corta reacciona y olvida rápido; la larga se queda arriba y luego cae de escalón en escalón.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-1))

Elegir $m$ es un dilema. Una ventana corta reacciona, pero es ruidosa; una larga es estable, pero tarda en enterarse de un cambio y arrastra fantasmas.

## EWMA: la recursión, el factor λ y su relación con un GARCH integrado

La salida más usada es no cortar el pasado, sino **desvanecerlo**. El **promedio móvil ponderado exponencialmente** (EWMA, *exponentially weighted moving average*) se calcula con una recursión:

**Definición 2.3** (EWMA de la varianza). Para un factor $\lambda\in(0,1)$,

$$
\sigma^2_{t+1}=\lambda\,\sigma^2_t+(1-\lambda)\,r_t^2 .\tag{2.3}
$$

La varianza de mañana es un promedio entre la que se tenía para hoy y lo que hoy se vio. Basta guardar un número: no hace falta conservar la historia. El documento técnico de **RiskMetrics** (J.P. Morgan, 1996) propuso $\lambda=0{,}94$ para datos diarios y $0{,}97$ para mensuales, y esa es la referencia de este curso.

**Proposición 2.4** (EWMA es un promedio con pesos geométricos). Iterando [(2.3)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ewma) desde $\sigma^2_1$,

$$
\sigma^2_{t+1}=(1-\lambda)\sum_{k=0}^{t-1}\lambda^k r_{t-k}^2+\lambda^t\sigma^2_1,
$$

los pesos (incluido el del valor inicial) suman 1, y en una historia infinita la **edad media** del dato es $\lambda/(1-\lambda)$ días.

**Demostración · [Proposición 2.4](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pesos).** La fórmula se prueba por inducción: para $t=1$ es la definición; si vale en $t-1$, al multiplicarla por $\lambda$ y sumar $(1-\lambda)r_t^2$ se obtiene la de $t$. La suma de pesos es $(1-\lambda)\sum_{k=0}^{t-1}\lambda^k+\lambda^t=(1-\lambda^t)+\lambda^t=1$. Con $t\to\infty$ el dato de antigüedad $k$ pesa $(1-\lambda)\lambda^k$ y la edad media es $(1-\lambda)\sum_k k\lambda^k=(1-\lambda)\dfrac{\lambda}{(1-\lambda)^2}=\dfrac{\lambda}{1-\lambda}$.

∎

Para $\lambda=0{,}94$ la edad media es de 15,7 días; la de una ventana de 250 días es $(m-1)/2=124{,}5$.

> **Laboratorio interactivo: Mueve λ y mira cómo reacciona la volatilidad estimada a un choque y cuánto tarda en olvidarlo**
>
> Arriba, las acciones de la mesa: EWMA frente a la ventana. Abajo, el experimento de un solo choque en un mercado en calma. **Apuesta antes** de ver la curva. Después lleva λ a 0,97 y a 0,99, y mira qué le pasa a la ventana el día en que el choque sale.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-1

El tiempo en que el exceso de varianza que dejó un choque se reduce a la mitad es la **semivida** (*half-life*). Como el exceso se multiplica por $\lambda$ cada día, la semivida $k$ cumple $\lambda^k=1/2$, es decir, $k=\ln(1/2)/\ln\lambda$: unos **11,2 días** con $\lambda=0{,}94$, 22,8 con $0{,}97$ y 69 con $0{,}99$. EWMA no tiene fantasmas: olvida de forma suave.

*Diagrama: **Dos formas de repartir el peso.** La ventana da el mismo peso a los días de dentro y nada a los de fuera; EWMA baja sin saltos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-2))

### La relación con un GARCH integrado

Si se escribe $r_t=\sigma_tz_t$ con $z_t$ independientes, de media 0 y varianza 1, la recursión [(2.3)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ewma) es el caso particular $\omega=0$, $\alpha_1=1-\lambda$, $\beta_1=\lambda$ del modelo de la sección siguiente. Como $\alpha_1+\beta_1=1$, se dice que es un **GARCH integrado** (IGARCH, *integrated GARCH*). Sirve muy bien para **filtrar** datos reales, pero como **generador** de datos es extraño.

**Proposición 2.5** (el EWMA como modelo se apaga). Sean $z_t$ independientes, con la misma distribución, de media 0 y varianza 1, con $P(z^2\neq1)>0$, y $\sigma^2_{t+1}=\sigma^2_t\,(\lambda+(1-\lambda)z_t^2)$ con $\sigma^2_1>0$. Entonces $\mathbb E[\sigma^2_t]=\sigma^2_1$ para todo $t$, pero $\sigma^2_t\to0$ casi seguramente.

**Demostración · [Proposición 2.5](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-igarch0).** Sea $A_t=\lambda+(1-\lambda)z_t^2>0$. Como $\sigma^2_t=\sigma^2_1\prod_{s<t}A_s$ y los $A_s$ son independientes con $\mathbb E[A_s]=1$, la esperanza es $\sigma^2_1$. Además $\ln\sigma^2_t=\ln\sigma^2_1+\sum_{s<t}\ln A_s$, un paseo al azar. $A_s$ no es constante, así que por la desigualdad de Jensen (estricta) $\mathbb E[\ln A_s]<\ln\mathbb E[A_s]=0$. Por la ley fuerte de los grandes números, $\frac1t\ln\sigma^2_t\to\mathbb E[\ln A]<0$, de modo que $\ln\sigma^2_t\to-\infty$.

∎

La media se mantiene porque unas pocas trayectorias rarísimas se hacen enormes, mientras casi todas se hunden. Por eso EWMA es una buena receta para estimar y un mal modelo del mercado.

## El modelo GARCH(1,1): condición de estacionariedad, varianza incondicional y persistencia (demostración); la estacionariedad y los ARMA están en Series de tiempo

Engle propuso en 1982 el modelo **ARCH** (*autoregressive conditional heteroskedasticity*, heterocedasticidad condicional autorregresiva) y Bollerslev lo generalizó en 1986 a **GARCH** (*generalized ARCH*). La idea: la varianza de mañana mezcla un nivel fijo, el choque de hoy y la varianza de hoy. La estacionariedad y los procesos **ARMA** (*autoregressive moving average*, autorregresivos de medias móviles) se estudian en [Series de tiempo](https://aaramirez.github.io/mate-series-de-tiempo/01-nociones-basicas.html).

**Definición 2.6** (GARCH(1,1)). Sea $\varepsilon_t=r_t-\mu$ con $\varepsilon_t=\sigma_tz_t$, donde los $z_t$ son independientes e idénticamente distribuidos, con media 0 y varianza 1, y

$$
\sigma^2_{t+1}=\omega+\alpha_1\varepsilon_t^2+\beta_1\sigma_t^2,\qquad\omega>0,\ \alpha_1,\beta_1\ge0 .\tag{2.4}
$$

*Diagrama: **La recursión.** El choque de hoy entra por $\alpha_1$, la memoria por $\beta_1$, y $\omega$ impide que la varianza se apague.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-3))

La suma $\phi=\alpha_1+\beta_1$ es la **persistencia** (*persistence*): cuánto de un susto sigue vivo al día siguiente, en promedio.

**Teorema 2.7** (estacionariedad y varianza incondicional). El GARCH(1,1) tiene una solución estacionaria con varianza finita si y solo si $\alpha_1+\beta_1<1$, y en ese caso

$$
V=\operatorname{Var}(\varepsilon_t)=\frac{\omega}{1-\alpha_1-\beta_1}.\tag{2.5}
$$

**Demostración · [Teorema 2.7](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-estacionario).** **Necesidad.** Si hay una solución estacionaria con $v=\mathbb E[\sigma^2_t]<\infty$, como $z_t$ es independiente de $\sigma_t$, $\mathbb E[\varepsilon_t^2]=\mathbb E[\sigma^2_t]\,\mathbb E[z_t^2]=v$. Tomando esperanza en [(2.4)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-garch), $v=\omega+(\alpha_1+\beta_1)v$, o sea $v(1-\alpha_1-\beta_1)=\omega>0$. Como $v>0$, debe ser $\alpha_1+\beta_1<1$ y $v=V$.

**Suficiencia.** Como $\varepsilon_t^2=\sigma_t^2z_t^2$, la recursión es $\sigma^2_{t+1}=\omega+(\alpha_1z_t^2+\beta_1)\sigma^2_t$. Al iterarla hacia el pasado sugiere definir

$$
\sigma^2_t=\omega\Bigl(1+\sum_{k\ge1}\prod_{i=1}^{k}(\alpha_1z_{t-i}^2+\beta_1)\Bigr).
$$

Todos los términos son no negativos y, por independencia, la esperanza del producto $k$-ésimo es $(\alpha_1+\beta_1)^k$. Por convergencia monótona, $\mathbb E[\sigma^2_t]=\omega\sum_{k\ge0}\phi^k=V<\infty$, así que la serie es finita casi seguramente y cumple la recursión. Por ser la misma función de los $z$ anteriores para cada $t$, $\sigma_t$ y $\varepsilon_t=\sigma_tz_t$ son estacionarios, con media 0 y varianza $V$, y además $\mathbb E[\varepsilon_t\varepsilon_{t+k}]=\mathbb E[\varepsilon_t\sigma_{t+k}]\,\mathbb E[z_{t+k}]=0$ para $k\ge1$.

∎

Los rendimientos no se correlacionan, pero **no son independientes**: sus cuadrados sí se correlacionan, y esa es la agrupación de la volatilidad.

**Proposición 2.8** (los cuadrados siguen un ARMA(1,1)). Con $v_t=\varepsilon_t^2-\sigma_t^2$, que tiene media condicional cero, $\varepsilon^2_{t+1}=\omega+(\alpha_1+\beta_1)\varepsilon^2_t+v_{t+1}-\beta_1v_t$.

**Demostración · [Proposición 2.8](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-arma).** Sustituye $\sigma_t^2=\varepsilon_t^2-v_t$ y $\sigma_{t+1}^2=\varepsilon_{t+1}^2-v_{t+1}$ en [(2.4)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-garch) y despeja. Además $\mathbb E[v_{t+1}\mid\mathcal F_t]=\sigma_{t+1}^2\,\mathbb E[z^2-1]=0$.

∎

Así, si además $\mathbb E[\varepsilon_t^4]<\infty$ (para que exista), la autocorrelación de $\varepsilon_t^2$ se desvanece al ritmo $\phi^k$, como en un [ARMA](https://aaramirez.github.io/mate-series-de-tiempo/05-arma.html).

**Proposición 2.9** (el GARCH crea colas pesadas). Si $z_t$ es normal y $(\alpha_1+\beta_1)^2+2\alpha_1^2<1$, la curtosis de $\varepsilon_t$ es

$$
\kappa=3\,\frac{1-(\alpha_1+\beta_1)^2}{1-(\alpha_1+\beta_1)^2-2\alpha_1^2}\ge3 .\tag{2.6}
$$

**Demostración · [Proposición 2.9](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-curtosis).** Sean $v=V$, $s=\mathbb E[\sigma_t^4]$ y $A_t=\alpha_1z_t^2+\beta_1$, con $\mathbb E[A_t]=\phi$ y $\mathbb E[A_t^2]=3\alpha_1^2+2\alpha_1\beta_1+\beta_1^2=\phi^2+2\alpha_1^2$. Primero, $s<\infty$: en la serie $\sigma^2_t=\omega\bigl(1+\sum_{k\ge1}\prod_{i=1}^kA_{t-i}\bigr)$ los factores son independientes, así que la norma $\|Y\|_2=\sqrt{\mathbb E[Y^2]}$ del producto $k$-ésimo es $(\mathbb E[A^2])^{k/2}$. Por la desigualdad de Minkowski y la convergencia monótona, $\|\sigma^2_t\|_2\le\omega\sum_{k\ge0}(\mathbb E[A^2])^{k/2}$, que es finita porque $\mathbb E[A^2]<1$. Ahora, elevando $\sigma^2_{t+1}=\omega+A_t\sigma^2_t$ al cuadrado y tomando esperanzas, $s=\omega^2+2\omega\phi v+(\phi^2+2\alpha_1^2)s$. Como $\omega=(1-\phi)v$, queda $s\,(1-\phi^2-2\alpha_1^2)=\omega^2+2\omega\phi v=v^2(1-\phi^2)$. Por último, $\mathbb E[\varepsilon^4]=\mathbb E[z^4]\,s=3s$ y $\kappa=3s/v^2$.

∎

Aunque los choques sean normales, los rendimientos tienen colas más pesadas que la normal.

> **Laboratorio interactivo: Mueve ω, α₁ y β₁ y mira las rachas de volatilidad, la varianza de largo plazo y qué pasa cuando α₁ + β₁ llega a 1**
>
> Arranca con los valores estimados sobre las acciones de la mesa. **Apuesta antes** de poner la suma en 1. Prueba también α₁ grande con β₁ pequeño, y al revés.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-2

Con $\alpha_1+\beta_1=1$ el teorema no da varianza finita, pero eso no significa que la serie explote. Nelson demostró en 1990 que el GARCH(1,1) con $\omega>0$ tiene una solución **estacionaria en sentido estricto** (la misma distribución en todo momento, aunque sin varianza finita) si y solo si $\mathbb E[\ln(\alpha_1z^2+\beta_1)]<0$. Por Jensen, eso se cumple en $\alpha_1+\beta_1=1$ y hasta un poco más allá. Con $\omega=0$, en cambio, la serie se apaga, como en [Proposición 2.5](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-igarch0).

## Estimación por cuasi máxima verosimilitud con errores normales y t

Hay que estimar $\mu,\omega,\alpha_1,\beta_1$. Se usa la [máxima verosimilitud](https://aaramirez.github.io/mate-inferencia/03-metodos-de-estimacion.html): para cada valor de los parámetros se **filtra** la serie, es decir, se calcula $\sigma^2_t$ día por día, y se suma la log-densidad de cada rendimiento. Con choques normales,

$$
\ell(\theta)=-\frac12\sum_{t=1}^{n}\Bigl[\ln(2\pi)+\ln\sigma^2_t(\theta)+\frac{\varepsilon_t^2(\theta)}{\sigma^2_t(\theta)}\Bigr].\tag{2.7}
$$

Si los choques no son normales y aun así se maximiza [(2.7)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-ll), se habla de **cuasi máxima verosimilitud** (QMLE, *quasi-maximum likelihood*). Sigue siendo útil, y la razón es esta.

**Proposición 2.10** (la cuasi verosimilitud normal apunta a la varianza correcta). Si $\mathbb E[\varepsilon\mid\mathcal F]=0$ y $\mathbb E[\varepsilon^2\mid\mathcal F]=\sigma^2>0$, la función $g(h)=\mathbb E\bigl[-\ln h-\varepsilon^2/h\mid\mathcal F\bigr]$, con $h>0$ conocido con la información de $\mathcal F$, se maximiza en $h=\sigma^2$, sea cual sea la distribución de $\varepsilon$.

**Demostración · [Proposición 2.10](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-qmle).** $g(h)=-\ln h-\sigma^2/h$ y $g'(h)=(\sigma^2-h)/h^2$, positiva si $h<\sigma^2$ y negativa si $h>\sigma^2$. El máximo está en $h=\sigma^2$.

∎

Bollerslev y Wooldridge mostraron en 1992 que, si la media y la varianza condicionales están bien especificadas, la cuasi máxima verosimilitud es consistente bajo condiciones de regularidad, aunque haya que usar **errores estándar robustos**; el resultado se cita, no se prueba aquí.

Los rendimientos financieros suelen tener choques más extremos que los normales. La alternativa es la **t de Student** con $\nu>2$ grados de libertad, reescalada a varianza 1, $z=\sqrt{(\nu-2)/\nu}\,T_\nu$. Entonces $\nu$ se estima junto con lo demás y entra la densidad $f(\varepsilon_t)=f_\nu\bigl(\varepsilon_t/(\sigma_tq)\bigr)/(\sigma_tq)$, con $q=\sqrt{(\nu-2)/\nu}$.

*Diagrama: **Cómo se estima un GARCH.** Datos, distribución del choque, filtrado, maximización y revisión de los residuos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-4))

> **Laboratorio interactivo: Mueve α₁ y β₁ sobre una serie simulada y mira la superficie de la log-verosimilitud y su máximo**
>
> La serie se simula con $\omega=0{,}03$, $\alpha_1=0{,}09$ y $\beta_1=0{,}88$. Para dibujarla en dos dimensiones, $\omega$ se fija en cada punto para que la varianza de largo plazo sea la de la muestra (*variance targeting*). **Apuesta antes** qué forma tiene la zona buena, y luego compara 250 con 2 000 días.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-3

Sobre los 2 000 rendimientos de las acciones de la mesa (en porcentaje) la estimación da:

| Modelo | μ | ω | α₁ | β₁ | ν | log-verosimilitud | α₁+β₁ | σ de largo plazo |
|---|---|---|---|---|---|---|---|---|
| GARCH normal | 0,040 | 0,036 | 0,095 | 0,886 |  | −3 151,09 | 0,9805 | 1,349 % |
| GARCH t | 0,032 | 0,037 | 0,086 | 0,894 | 6,1 | −3 109,53 | 0,9797 | 1,344 % |

La t gana 41,6 unidades de log-verosimilitud con un solo parámetro más: los choques de estos datos tienen colas pesadas. La persistencia, $\alpha_1+\beta_1$, queda cerca de 0,98.

*Diagrama: **La verosimilitud de la mesa.** Las curvas de nivel son elipses estrechas en diagonal: los datos fijan bien la suma $\alpha_1+\beta_1$ y bastante peor cómo se reparte.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-5))

Estimar no basta: hay que **revisar**. Si el modelo es bueno, los **residuos estandarizados** $\hat z_t=\hat\varepsilon_t/\hat\sigma_t$ deben parecer independientes y con la distribución supuesta.

*Diagrama: **¿Normales o t?** Los residuos de la mesa contra los cuantiles de cada modelo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-6))

La curtosis de los rendimientos es 11,0 (una normal tiene 3); la de los residuos del GARCH t baja a 4,5. La volatilidad cambiante explica buena parte de las colas; el resto lo ponen los choques. La autocorrelación de los cuadrados cae de 0,20 a 0,03.

*Diagrama: **Las rachas antes y después.** La banda marca el ruido esperable en una serie independiente.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-7))

## Pronóstico de la varianza a h días y la estructura temporal de la volatilidad

Un banco no solo pregunta por mañana. Para un horizonte de diez días hace falta la varianza esperada de cada uno de ellos.

> **Laboratorio interactivo: Elige el horizonte y mira la volatilidad pronosticada volver a su nivel de largo plazo a la velocidad que fija α₁ + β₁**
>
> Usa el GARCH t de la mesa, con su largo plazo de 1,344 %. **Apuesta antes** de ver la curva y compara después una partida tras un choque con otra en calma.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-4

**Teorema 2.11** (pronóstico a h días). Si $\phi=\alpha_1+\beta_1<1$ y $V$ es la varianza de [(2.5)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-V), para todo $h\ge1$

$$
\mathbb E\bigl[\sigma^2_{t+h}\mid\mathcal F_t\bigr]=V+\phi^{\,h-1}\bigl(\sigma^2_{t+1}-V\bigr).\tag{2.8}
$$

**Demostración · [Teorema 2.11](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pronostico).** Por inducción en $h$. Con $h=1$ es inmediato, pues $\sigma^2_{t+1}$ se conoce en $t$. Para $h\ge2$, $\sigma^2_{t+h}=\omega+(\alpha_1z^2_{t+h-1}+\beta_1)\sigma^2_{t+h-1}$, y $z_{t+h-1}$ es independiente de $\sigma_{t+h-1}$ y de $\mathcal F_t$, así que

$$
\mathbb E[\sigma^2_{t+h}\mid\mathcal F_t]=\omega+\phi\,\mathbb E[\sigma^2_{t+h-1}\mid\mathcal F_t].
$$

Como $\omega=(1-\phi)V$, restando $V$ queda $\mathbb E[\sigma^2_{t+h}\mid\mathcal F_t]-V=\phi\,\bigl(\mathbb E[\sigma^2_{t+h-1}\mid\mathcal F_t]-V\bigr)$, y la hipótesis de inducción completa la prueba.

∎

**Corolario 2.12** (la varianza de h días). Si además $\mu=0$, la varianza de la suma $r_{t+1}+\dots+r_{t+h}$ condicional a $\mathcal F_t$ es

$$
\sum_{k=1}^{h}\mathbb E[\sigma^2_{t+k}\mid\mathcal F_t]=hV+(\sigma^2_{t+1}-V)\,\frac{1-\phi^h}{1-\phi}.\tag{2.9}
$$

**Demostración · [Corolario 2.12](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-acumulada).** Para $i<j$, $\mathbb E[\varepsilon_{t+i}\varepsilon_{t+j}\mid\mathcal F_t]=\mathbb E[\varepsilon_{t+i}\sigma_{t+j}\mid\mathcal F_t]\,\mathbb E[z_{t+j}]=0$, de modo que la varianza de la suma es la suma de las varianzas. Sumando [(2.8)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-pron) desde $h=1$ queda la serie geométrica.

∎

La curva de la volatilidad según el horizonte es la **estructura temporal de la volatilidad** (*volatility term structure*). Baja si hoy hay más agitación que de costumbre y sube si hay calma. En EWMA ($\omega=0$, $\phi=1$) es **plana**: todos los días se pronostican igual que mañana. Para la **volatilidad** acumulada, la regla de la raíz del tiempo, que multiplica por $\sqrt h$, solo es exacta en ese caso o cuando $\sigma^2_{t+1}=V$. Para el VaR no basta, porque la suma de varios días no tiene la misma forma de distribución que un día; el [cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) la pone a prueba.

*Diagrama: **Tres partidas, un destino.** Cuanto más lejos del largo plazo se empieza, más se tarda en llegar.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-8))

Al cierre de la muestra el GARCH t pronostica 1,307 % para mañana y 1,313 % para el día 10: casi plano, porque ya está cerca del largo plazo. La volatilidad acumulada a 10 días es 4,143 %, frente a 4,010 % de EWMA, que parte de su propio 1,268 %.

### Práctica (en la terminal): Estima un GARCH(1,1) con errores t con `arch` (o `rugarch` en R) y compara su pronóstico con el de EWMA

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El guion descarga los precios del S&P 500 del servicio de gráficos de Yahoo; si falla, usa las acciones de la mesa, por eso hace falta `rf.py`.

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

1. Guarda este programa como `garch_pronostico.py`.

```
"""Cap. 2: GARCH(1,1) con errores t frente a EWMA(0,94), pronóstico a diez días. Uso: python garch_pronostico.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from arch import arch_model

URL = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=5y&interval=1d"

def rendimientos():
    """Rendimientos log diarios del S&P 500 en %; si la descarga falla, las acciones de la mesa."""
    try:
        pedido = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        d = json.load(urllib.request.urlopen(pedido, timeout=30))["chart"]["result"][0]
        precios = pd.Series(d["indicators"]["quote"][0]["close"],
                            index=pd.to_datetime(d["timestamp"], unit="s").date).dropna()
        return 100 * np.log(precios).diff().dropna(), "S&P 500"
    except Exception as e:
        import rf
        print("No se pudo descargar (", type(e).__name__, "): uso las acciones de la mesa, rf.mercado()")
        return 100 * rf.mercado()["acciones"], "acciones de la mesa (simuladas)"

r, nombre = rendimientos()
print(f"{nombre}: {len(r)} rendimientos, hasta {r.index[-1]}")

res = arch_model(r, mean="Constant", vol="GARCH", p=1, q=1, dist="t").fit(disp="off")
mu, om, a, b, nu = res.params
print(f"omega={om:.4f}  alfa1={a:.4f}  beta1={b:.4f}  nu={nu:.2f}")
largo = np.sqrt(om / (1 - a - b))
print(f"persistencia {a + b:.4f}; volatilidad diaria de largo plazo {largo:.3f} %")

H = 250
garch = np.sqrt(res.forecast(horizon=H, reindex=False).variance.values[-1])

# EWMA con lambda = 0,94: la varianza de mañana; el pronóstico es plano
h = r.iloc[0] ** 2
for x in r:
    h = 0.94 * h + 0.06 * x * x
ewma = np.sqrt(h)

for d in (1, 5, 10):
    print(f"día {d:3d}: GARCH {garch[d - 1]:.3f} %   EWMA {ewma:.3f} %")
print(f"volatilidad acumulada a 10 días: GARCH {np.sqrt((garch[:10] ** 2).sum()):.3f} %"
      f"   EWMA {np.sqrt(10) * ewma:.3f} %")
print(f"día 250: GARCH {garch[-1]:.3f} %   EWMA {ewma:.3f} %")

dias = np.arange(1, H + 1)
plt.plot(dias, garch, label="GARCH(1,1) t")
plt.axhline(ewma, linestyle="--", color="C1", label="EWMA 0,94")
plt.axhline(largo, linestyle=":", color="C2", label="largo plazo")
plt.xlabel("días hacia delante")
plt.ylabel("volatilidad diaria (%)")
plt.title(nombre)
plt.legend()
plt.savefig("pronostico.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python garch_pronostico.py

# macOS y Linux
python3 garch_pronostico.py
```

3. Quien prefiera R puede instalar el paquete con `install.packages("rugarch")` y correr este guion sobre las acciones de la mesa. En webR no funciona (falta un paquete del que depende), así que necesita R instalado; este guion no se probó al escribir el capítulo.

```
library(rugarch)
url <- "https://aaramirez.github.io/mate-riesgo-financiero/datos/mercado.csv"
r <- 100 * read.csv(url)$acciones
spec <- ugarchspec(variance.model = list(model = "sGARCH", garchOrder = c(1, 1)),
                   mean.model = list(armaOrder = c(0, 0)), distribution.model = "std")
fit <- ugarchfit(spec, r)
print(round(coef(fit), 4))
f <- ugarchforecast(fit, n.ahead = 10)
h <- r[1]^2
for (x in r) h <- 0.94 * h + 0.06 * x^2
cat("largo plazo:", round(sqrt(uncvariance(fit)), 3), "%\n")
cat("GARCH días 1 y 10:", round(as.numeric(sigma(f))[c(1, 10)], 3), "%\n")
cat("EWMA 0,94:", round(sqrt(h), 3), "%\n")
```

**Qué observar:** GARCH vuelve hacia su varianza de largo plazo y EWMA se queda en el último valor. Con los cinco años que terminan el 24 de diciembre de 2026, la persistencia es 0,983 y el largo plazo 1,205 % al día; GARCH pronostica 1,352 % para mañana, 1,331 % a diez días y 1,207 % a 250, mientras EWMA repite 1,478 %. Tus cifras cambiarán con la fecha. Cambia `range=5y` por `range=10y`: la persistencia sube a 0,999 y el largo plazo se dispara (cerca de 3,9 %). Cuando $\alpha_1+\beta_1$ se acerca a 1, $V=\omega/(1-\alpha_1-\beta_1)$ es casi imposible de estimar.

## Asimetría: el efecto apalancamiento y GJR-GARCH

En las acciones una caída suele subir la volatilidad más que una subida del mismo tamaño. Se llama **efecto apalancamiento** (*leverage effect*): una explicación es que, al bajar el precio, la empresa queda más endeudada en relación con su valor, y por eso más arriesgada (hay otras). El GARCH simétrico no puede verlo, porque usa $\varepsilon_t^2$. Glosten, Jagannathan y Runkle propusieron en 1993 sumar un término solo cuando el choque es negativo: el **GJR-GARCH** (*Glosten-Jagannathan-Runkle GARCH*, por las iniciales de sus autores), o **GJR** (las mismas iniciales) para abreviar.

**Definición 2.13** (GJR-GARCH(1,1))

$$
\sigma^2_{t+1}=\omega+\bigl(\alpha_1+\gamma\,\mathbf 1\{\varepsilon_t<0\}\bigr)\varepsilon_t^2+\beta_1\sigma^2_t,\tag{2.10}
$$

con $\omega>0$ y $\alpha_1,\gamma,\beta_1\ge0$.

La curva de $\sigma_{t+1}$ en función del rendimiento de hoy es la **curva de impacto de la noticia** (*news impact curve*).

**Proposición 2.14** (estacionariedad del GJR). Si $z_t$ es simétrico, hay varianza incondicional finita si y solo si $\alpha_1+\gamma/2+\beta_1<1$, y vale $\omega/(1-\alpha_1-\gamma/2-\beta_1)$.

**Demostración · [Proposición 2.14](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-gjrest).** La recursión es $\sigma^2_{t+1}=\omega+A_t\sigma^2_t$ con $A_t=\alpha_1z_t^2+\gamma z_t^2\mathbf 1\{z_t<0\}+\beta_1$. Por simetría, $\mathbb E[z^2\mathbf 1\{z<0\}]=\mathbb E[z^2\mathbf 1\{z>0\}]$, y los dos suman $\mathbb E[z^2]=1$ (el punto $z=0$ no aporta), así que cada uno vale $1/2$ y $\mathbb E[A_t]=\alpha_1+\gamma/2+\beta_1$. El resto es la prueba de [Teorema 2.7](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-estacionario) con ese valor en lugar de $\phi$.

∎

> **Laboratorio interactivo: Compara la respuesta de GARCH y de GJR-GARCH a una caída y a una subida del mismo tamaño**
>
> Los dos modelos usan los parámetros estimados con errores t sobre las acciones de la mesa. **Apuesta antes** qué pasa con una subida.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-5

| Modelo (errores t) | ω | α₁ | γ | β₁ | ν | log-verosimilitud | persistencia | σ de largo plazo |
|---|---|---|---|---|---|---|---|---|
| GARCH | 0,037 | 0,086 |  | 0,894 | 6,1 | −3 109,53 | 0,9797 | 1,344 % |
| GJR-GARCH | 0,035 | 0,044 | 0,075 | 0,900 | 6,2 | −3 104,71 | 0,9812 | 1,361 % |

Con el GJR una caída pesa $\alpha_1+\gamma=0{,}119$ y una subida solo $\alpha_1=0{,}044$. Como los dos modelos están anidados, se comparan con la [razón de verosimilitudes](https://aaramirez.github.io/mate-inferencia/08-razon-de-verosimilitudes.html): $2(\ell_{\text{GJR}}-\ell_{\text{G}})=9{,}6$. Como la definición exige $\gamma\ge0$, la hipótesis $\gamma=0$ está en el borde y la distribución de referencia no es la $\chi^2_1$ sino la mezcla $\tfrac12\chi^2_0+\tfrac12\chi^2_1$: el valor p es cerca de 0,001 (con la $\chi^2_1$ saldría 0,002, un valor conservador). La asimetría es real en estos datos. Aquí se puede decir por qué: la serie se **simuló** con un GJR de $\alpha_1=0{,}03$, $\gamma=0{,}09$ y $\beta_1=0{,}90$, con una crisis sembrada aparte, y la estimación recupera algo parecido.

*Diagrama: **La curva de impacto de la noticia.** Desde una volatilidad de 1,344 %, el GJR castiga más las caídas y menos las subidas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-9))

## Covarianzas condicionales: EWMA multivariante, DCC y la condición de matriz definida positiva

La cartera tiene varios factores, y lo que importa es su matriz de covarianzas $\Sigma_t$. La versión multivariante de EWMA es la más simple:

$$
\Sigma_{t+1}=\lambda\,\Sigma_t+(1-\lambda)\,\mathbf r_t\mathbf r_t^\top .\tag{2.11}
$$

Toda matriz de covarianzas debe ser **definida positiva** (*positive definite*): $w^\top\Sigma w>0$ para todo $w\neq0$. Si no, habría una cartera con varianza negativa.

**Proposición 2.15** (el EWMA multivariante conserva la definida positividad). Si $\Sigma_1$ es definida positiva y $\lambda\in(0,1)$, todas las $\Sigma_t$ de [(2.11)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-mewma) lo son.

**Demostración · [Proposición 2.15](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pd).** Por inducción: para $w\ne0$, $w^\top\Sigma_{t+1}w=\lambda\,w^\top\Sigma_tw+(1-\lambda)(w^\top\mathbf r_t)^2\ge\lambda\,w^\top\Sigma_tw>0$.

∎

El mismo $\lambda$ para todas las entradas es esencial. Si cada entrada usa su propio factor (porque se estima cada varianza y cada covarianza por separado), la garantía se pierde. Con $\Sigma_t=\begin{pmatrix}1&0{,}9\\0{,}9&1\end{pmatrix}$, un día sin movimiento, $\lambda=0{,}5$ en las varianzas y $\lambda=0{,}99$ en la covarianza dan $\begin{pmatrix}0{,}5&0{,}891\\0{,}891&0{,}5\end{pmatrix}$, con autovalores $-0{,}391$ y $1{,}391$: no es una covarianza. El [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html) muestra cómo reparar una matriz así.

El modelo de **correlación condicional dinámica** (DCC, *dynamic conditional correlation*), de Engle (2002), separa volatilidades y correlaciones.

**Definición 2.16** (DCC(1,1)). Con $D_t$ la diagonal de las volatilidades de un GARCH por serie y $\mathbf z_t=D_t^{-1}\boldsymbol\varepsilon_t$, sea $\bar Q$ la correlación muestral de los $\mathbf z_t$ y, con $a,b\ge0$ y $a+b<1$,

$$
Q_{t+1}=(1-a-b)\,\bar Q+a\,\mathbf z_t\mathbf z_t^\top+b\,Q_t,\qquad Q_1=\bar Q,\tag{2.12}
$$

$$
R_t=\operatorname{diag}(Q_t)^{-1/2}\,Q_t\,\operatorname{diag}(Q_t)^{-1/2},\qquad\Sigma_t=D_tR_tD_t .
$$

**Proposición 2.17** (el DCC es definido positivo). Si $\bar Q$ es definida positiva y las volatilidades son positivas, $\Sigma_t$ es definida positiva y $R_t$ tiene unos en la diagonal.

**Demostración · [Proposición 2.17](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-dccpd).** $Q_1=\bar Q$ es definida positiva. Si $Q_t$ lo es, $w^\top Q_{t+1}w=(1-a-b)\,w^\top\bar Qw+a(w^\top\mathbf z_t)^2+b\,w^\top Q_tw>0$, porque el primer término es positivo y los otros dos no son negativos. Por tanto $\operatorname{diag}(Q_t)$ es positiva, y con $E=\operatorname{diag}(Q_t)^{-1/2}$ invertible, $w^\top R_tw=(Ew)^\top Q_t(Ew)>0$; su entrada $ii$ es $Q_{ii}/Q_{ii}=1$. Lo mismo con $D_t$ da $\Sigma_t$.

∎

El DCC se estima en dos pasos: primero los GARCH y después $a$ y $b$ sobre los residuos.

*Diagrama: **El DCC.** Volatilidades por un lado, correlaciones por otro, y al final se vuelven a juntar.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-diagrama-10))

> **Laboratorio interactivo: Mira la correlación EWMA entre dos índices subir en las crisis de 2008 y 2020**
>
> Son rendimientos semanales reales de Estados Unidos y Europa. **Apuesta antes** y avanza después hasta 2009 y 2020. Prueba con otro λ.
>
> Rendimientos semanales reales, 2000-2024. Fuente: biblioteca de datos de Kenneth R. French.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#02-lab-6

La correlación EWMA pasa de 0,795 al final de 2006 a un máximo de 0,953 en 2008-2009, baja a 0,756 al final de 2019 y vuelve a 0,952 en 2020; su mínimo, 0,309, es del final de 2017. Un DCC estimado sobre las mismas series ($a=0{,}015$, $b=0{,}959$) da una curva mucho más suave: su máximo es 0,806 en 2008-2009 y 0,854 en 2020. Los dos son «la» correlación de cada semana según un modelo distinto: la elección importa, y el [cap. 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html) enseña a ponerla a prueba con las pérdidas.

> **En la práctica.** EWMA está en muchos sistemas de riesgo por su sencillez: un número guardado por factor. GARCH se estima en Python con `arch`, en R con `rugarch`, y con las funciones de series de tiempo de las plataformas comerciales de riesgo de mercado; el DCC, en R con `rmgarch`. Las covarianzas condicionales alimentan el VaR paramétrico ([cap. 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html)) y la simulación histórica filtrada ([cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html)). La volatilidad medida con datos de alta frecuencia y la implícita en las opciones se ven en el [cap. 19](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html).

## Ejercicios

**Ejercicio 2.1** ★☆☆. Calcula la semivida y la edad media de EWMA con $\lambda=0{,}97$.

**Pista.** Semivida $\ln(1/2)/\ln\lambda$; edad media $\lambda/(1-\lambda)$.

**Solución.** Semivida $=0{,}6931/0{,}03046=22{,}8$ días; edad media $=0{,}97/0{,}03=32{,}3$ días.

**Ejercicio 2.2** ★☆☆. Con el GARCH t de la mesa ($\omega=0{,}03671$, $\alpha_1=0{,}08613$, $\beta_1=0{,}89357$, en %²), calcula la persistencia y la volatilidad de largo plazo.

**Pista.** Usa [(2.5)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-V).

**Solución.** $\phi=0{,}9797$, $V=0{,}03671/0{,}0203=1{,}808$, y $\sqrt V=1{,}344\,\%$.

**Ejercicio 2.3** ★☆☆. Con $\sigma^2_{t+1}=4$ (%²), $V=1{,}808$ y $\phi=0{,}9797$, ¿cuánto es la volatilidad pronosticada para el día 20?

**Pista.** $h=20$ en [(2.8)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-pron).

**Solución.** $\phi^{19}=0{,}677$, así que la varianza es $1{,}808+0{,}677\cdot2{,}192=3{,}29$ y la volatilidad $1{,}81\,\%$.

**Ejercicio 2.4** ★★☆. Con la volatilidad de mañana 1,307 % y $V=1{,}8074$, $\phi=0{,}97969$, comprueba la volatilidad acumulada a 10 días del texto y compárala con $\sqrt{10}\cdot1{,}307$.

**Pista.** Usa [(2.9)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-acum).

**Solución.** $\sigma^2_{t+1}-V=1{,}7075-1{,}8074=-0{,}0999$ y $(1-\phi^{10})/(1-\phi)=9{,}13$. La varianza de 10 días es $18{,}074-0{,}0999\cdot9{,}13=17{,}16$, con raíz 4,14 %. La regla de la raíz da $4{,}13$: casi igual, porque se parte cerca de $V$.

**Ejercicio 2.5** ★★☆. Demuestra que si $0\le\beta_1<1$, el GARCH(1,1) cumple $\sigma^2_{t+1}=\dfrac{\omega}{1-\beta_1}+\alpha_1\sum_{k\ge0}\beta_1^k\varepsilon^2_{t-k}$, suponiendo que $\beta_1^n\sigma^2_{t-n}\to0$. ¿Qué peso tiene cada cuadrado pasado?

**Pista.** Sustituye $\sigma^2_t$ por su propia recursión $n$ veces.

**Solución.** Iterando $n$ veces, $\sigma^2_{t+1}=\omega(1+\beta_1+\dots+\beta_1^{n-1})+\alpha_1\sum_{k<n}\beta_1^k\varepsilon^2_{t-k}+\beta_1^n\sigma^2_{t-n+1}$. Al tender $n$ a infinito queda la fórmula. El cuadrado de hace $k$ días pesa $\alpha_1\beta_1^k$: como en EWMA, pesos geométricos, más un nivel fijo.

**Ejercicio 2.6** ★★☆. Calcula la curtosis que [(2.6)](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#eq:rf02-curtosis) da al GARCH normal de la mesa ($\alpha_1=0{,}09492$, $\beta_1=0{,}88558$) y compárala con la muestral, 11,0.

**Pista.** Verifica antes la condición.

**Solución.** $\phi^2+2\alpha_1^2=0{,}9614+0{,}0180=0{,}979<1$, y $\kappa=3(1-0{,}9614)/(1-0{,}9794)\approx5{,}6$. El modelo con choques normales explica colas pesadas, pero no tanto como las observadas: los choques también las tienen.

**Ejercicio 2.7** ★★★. Sea $\alpha_1+\beta_1=1$ con $\alpha_1>0$ y $P(z^2\ne1)>0$. Demuestra que $\mathbb E[\ln(\alpha_1z^2+\beta_1)]<0$ e interpreta el resultado.

**Pista.** Jensen con el logaritmo, que es estrictamente cóncavo.

**Solución.** Sea $A=\alpha_1z^2+\beta_1$, con $\mathbb E[A]=1$ y no constante. Por Jensen estricta, $\mathbb E[\ln A]<\ln\mathbb E[A]=0$. Por el criterio de Nelson, con $\omega>0$ el proceso es estrictamente estacionario aunque su varianza sea infinita.

**Ejercicio 2.8** ★★★. Con un GJR y $z$ simétrico, demuestra que $\mathbb E[\sigma^2_{t+h}\mid\mathcal F_t]=V+\psi^{h-1}(\sigma^2_{t+1}-V)$ con $\psi=\alpha_1+\gamma/2+\beta_1<1$.

**Pista.** Repite [Teorema 2.11](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-pronostico) con $\mathbb E[A_t]=\psi$.

**Solución.** Como $\sigma^2_{t+h}=\omega+A_{t+h-1}\sigma^2_{t+h-1}$ y $A_{t+h-1}$ es independiente de $\sigma_{t+h-1}$ y de $\mathcal F_t$, con $\mathbb E[A]=\psi$ (prueba de [Proposición 2.14](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html#rf02-gjrest)), la esperanza cumple $m_h=\omega+\psi m_{h-1}$. Con $\omega=(1-\psi)V$, $m_h-V=\psi(m_{h-1}-V)$ e $m_1=\sigma^2_{t+1}$.

## Con la IA

### Prompt para la IA: Otro pronóstico

```
Tengo un GARCH(1,1) con omega 0,02, alfa 0,05 y beta 0,93 (en %²) y la varianza de mañana es 3. Ayúdame a calcular la varianza pronosticada a 5 y 30 días, paso a paso, y comprueba cada cifra con la fórmula cerrada antes de darla.
```

### Prompt para la IA: Revisar mi estimación

```
Te pego la salida de un ajuste GARCH con errores t. Dime si la persistencia, los grados de libertad y los residuos sugieren algún problema, qué supuesto habría que revisar y cómo comprobarlo en Python con arch.
```

## La idea clave

EWMA lo hace con un solo número y olvida de forma suave. GARCH añade un nivel de largo plazo al que la volatilidad vuelve, a la velocidad $\alpha_1+\beta_1$; el GJR distingue caídas de subidas, y las versiones multivariantes hacen lo mismo con las correlaciones, sin dejar de producir matrices válidas.

*La volatilidad de mañana se estima mejor con la de hoy que con el promedio de los últimos años.*

## Pruébate

### Pruébate

- **¿Por qué una ventana móvil puede bajar la volatilidad en un día en que no pasó nada?**
  Respuesta: Porque sale de la ventana un día agitado de hace $m$ días y el promedio cae de golpe.
- **¿Qué parámetros convierten un GARCH(1,1) en EWMA?**
  Respuesta: $\omega=0$, $\alpha_1=1-\lambda$ y $\beta_1=\lambda$.
- **Con $\alpha_1+\beta_1=0{,}95$, ¿la volatilidad vuelve al largo plazo antes o después que con 0,99?**
  Respuesta: Antes: el exceso de varianza esperado se reduce a la mitad en unos 13,5 días, frente a unos 69.
- **¿Qué muestra la autocorrelación de los cuadrados de los residuos si el modelo es bueno?**
  Respuesta: Casi nada: queda dentro de la banda de ruido, sin rachas sin explicar.
- **¿Por qué es peligroso usar un factor distinto en cada entrada de la covarianza?**
  Respuesta: La matriz puede dejar de ser definida positiva y dar carteras con varianza negativa.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué hace el método de Nelder-Mead, que se usa a menudo para maximizar una verosimilitud sin derivadas?
   Pista: busca «método del simplex de descenso».
2. ¿Cómo se calculan los errores estándar robustos de Bollerslev y Wooldridge?
   Pista: el estimador «sándwich».
3. ¿Qué contrasta la prueba de Ljung-Box aplicada a los cuadrados de los residuos?
   Pista: autocorrelaciones acumuladas.
4. ¿Por qué los precios de cierre «ajustados» de una acción difieren de los publicados el mismo día?
   Pista: dividendos y divisiones de acciones.
5. ¿Qué otras variantes de GARCH usan el logaritmo de la varianza y qué ganan con ello?
   Pista: EGARCH, de Nelson.

## Para saber más

### Para saber más

- [Engle (1982), el modelo ARCH](https://doi.org/10.2307/1912773) · el artículo original, en Econometrica.
- [Bollerslev (1986), el modelo GARCH](https://doi.org/10.1016/0304-4076%2886%2990063-1) · la generalización, en Journal of Econometrics.
- [Documento técnico de RiskMetrics](https://www.msci.com/documents/10199/5915b101-4206-4ba0-aee2-3449d5c7e95a) · el EWMA de la industria, cuarta edición (1996).
- [Premio de Ciencias Económicas 2003: nota de prensa](https://www.nobelprize.org/prizes/economic-sciences/2003/press-release/) · el premio a Engle por los modelos ARCH.
- [Documentación de arch](https://arch.readthedocs.io/en/stable/univariate/introduction.html) · modelos de volatilidad univariante en Python.
- [El paquete rugarch](https://cran.r-project.org/package=rugarch) · GARCH univariante en R, en CRAN (Comprehensive R Archive Network), el repositorio de paquetes.
- [El paquete rmgarch](https://cran.r-project.org/package=rmgarch) · GARCH multivariante, incluido el DCC.
- [V-Lab de la Universidad de Nueva York](https://vlab.stern.nyu.edu/) · volatilidades y correlaciones estimadas a diario con modelos GARCH.

---

# VaR paramétrico: delta-normal y delta-gamma

*Fausto Arismendi pide una sola cifra: cuánto puede perder mañana la mesa de tesorería de Banco Ejemplo. Si la pérdida es lineal en factores normales, la respuesta es una fórmula. La mesa tiene opciones, colas que quizá no son normales y un horizonte que puede ser de diez días. El capítulo construye la fórmula, mide cuánto falla y la corrige: la t de Student, la forma delta-gamma, Cornish-Fisher, la raíz del tiempo y el reparto del VaR entre posiciones.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html.

El material de Matemática está en proceso de curado: puede tener errores.

En el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html) la mesa se convirtió en una función: se le dan los cambios de cuatro factores y devuelve una pérdida. En el [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) se estimó cuánto se mueven. Falta la pregunta que hace un director de riesgos: **¿qué pérdida se supera solo un día de cada cien?** El VaR **paramétrico** (*parametric VaR*) responde con una fórmula: supone una distribución para los factores, aproxima la cartera por una función sencilla y calcula el cuantil sin ordenar datos ni sortear escenarios.

**Observación 3.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa tiene 40 millones de dólares (M) en un fondo de acciones, 20 M en euros, 50 M nominales en un bono del Estado a 5 años y 0,6 M de opciones de compra vendidas sobre el fondo (ejercicio 105, a 3 meses). Los factores son el rendimiento logarítmico de las acciones y de la divisa, el cambio de la tasa y el de la volatilidad implícita, con la covarianza diaria $\Sigma$ «de calma» del banco. Las cifras salen de datos simulados.

> **Imagínalo así.** Un sastre que corta con molde. No mide cada curva del cuerpo: usa un patrón que casi siempre sirve y ajusta las costuras donde no. La fórmula delta-normal es el molde; la t de Student, la forma delta-gamma y Cornish-Fisher son las costuras.

El **valor en riesgo** (VaR, *value at risk*) de nivel $\alpha$ de una pérdida $L$ es el cuantil $\operatorname{VaR}_\alpha(L)=\inf\{x:P(L\le x)\ge\alpha\}$. El **déficit esperado** (ES, *expected shortfall*) es el promedio de los VaR de nivel superior, $\operatorname{ES}_\alpha=\frac{1}{1-\alpha}\int_\alpha^1\operatorname{VaR}_u\,du$; si $L$ es continua, coincide con $E[L\mid L>\operatorname{VaR}_\alpha]$. El ES se desarrolla en el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html). [Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) estudia el VaR como cuantil y llama $p$ al nivel que aquí es $\alpha$. La pérdida es positiva cuando se pierde.

## El VaR y el ES de una pérdida normal y de una t de Student

La distribución más usada para empezar es la normal. Con $\phi$ y $\Phi$ la densidad y la distribución de la normal estándar y $z_\alpha=\Phi^{-1}(\alpha)$:

**Teorema 3.2** (VaR y ES de la normal). Si $L\sim N(\mu,\sigma^2)$, entonces

$$
\operatorname{VaR}_\alpha=\mu+\sigma z_\alpha,\qquad \operatorname{ES}_\alpha=\mu+\sigma\,\frac{\phi(z_\alpha)}{1-\alpha}.\tag{3.1}
$$

**Demostración · [Teorema 3.2](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-normal).** Sea $Z=(L-\mu)/\sigma\sim N(0,1)$. Como $\Phi$ es continua y estrictamente creciente, $P(L\le x)\ge\alpha$ equivale a $\Phi\bigl((x-\mu)/\sigma\bigr)\ge\alpha$, es decir, a $x\ge\mu+\sigma z_\alpha$. Para el ES, $E[L\mid L>\operatorname{VaR}_\alpha]=\mu+\sigma E[Z\mid Z>z_\alpha]$. Como $\phi'(z)=-z\,\phi(z)$,

$$
\int_{z_\alpha}^\infty z\,\phi(z)\,dz=\bigl[-\phi(z)\bigr]_{z_\alpha}^\infty=\phi(z_\alpha),
$$

y $P(Z>z_\alpha)=1-\alpha$.

∎

Con $\alpha=0{,}99$, $z_\alpha=2{,}3263$; con $\alpha=0{,}975$, $\phi(z_\alpha)/(1-\alpha)=2{,}3378$. El marco de riesgo de mercado de Basilea sustituyó el VaR por el ES al 97,5 % para captar mejor el riesgo de cola ([d352](https://www.bis.org/bcbs/publ/d352.htm)). En una normal, $\operatorname{ES}_{0{,}975}$ (2,3378 desviaciones) casi iguala a $\operatorname{VaR}_{0{,}99}$ (2,3263); con colas más pesadas puede quedar bastante por encima.

*Diagrama: **VaR y ES en la normal.** Con media cero y la desviación de la mesa (0,341 M), el VaR es una frontera y el ES es un promedio de lo que queda más allá de ella.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-1))

Los rendimientos diarios suelen tener **colas pesadas** (*heavy tails*): días extremos más frecuentes de lo que permite una normal. La alternativa más simple es la **t de Student**, con $\nu$ grados de libertad (*degrees of freedom*): cuanto menor $\nu$, más pesadas las colas. Para comparar con la normal **a igual varianza** hay que achicarla, porque la varianza de una t estándar $T_\nu$ es $\nu/(\nu-2)$ (si $\nu>2$).

**Teorema 3.3** (VaR y ES de la t de Student). Sea $L=\mu+\sigma\sqrt{\tfrac{\nu-2}{\nu}}\,T_\nu$ con $\nu>2$, de modo que $E[L]=\mu$ y $\operatorname{Var}(L)=\sigma^2$. Sean $t=t_\nu^{-1}(\alpha)$ el cuantil y $f_\nu$ la densidad de $T_\nu$. Entonces

$$
\operatorname{VaR}_\alpha=\mu+\sigma\sqrt{\tfrac{\nu-2}{\nu}}\,t,\qquad
\operatorname{ES}_\alpha=\mu+\sigma\sqrt{\tfrac{\nu-2}{\nu}}\,\frac{f_\nu(t)}{1-\alpha}\,\frac{\nu+t^2}{\nu-1}.\tag{3.2}
$$

**Demostración · [Teorema 3.3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-t).** El VaR es inmediato, por ser el cuantil invariante bajo transformaciones crecientes. Para el ES basta calcular $\int_t^\infty x f_\nu(x)\,dx$. La densidad es $f_\nu(x)=c\,(1+x^2/\nu)^{-(\nu+1)/2}$, de donde $f_\nu'(x)=-f_\nu(x)\,\frac{(\nu+1)x}{\nu+x^2}$. Entonces

$$
\frac{d}{dx}\bigl[(\nu+x^2)f_\nu(x)\bigr]=2x f_\nu(x)-(\nu+1)x f_\nu(x)=-(\nu-1)\,x f_\nu(x).
$$

Como $\nu>1$, $(\nu+x^2)f_\nu(x)\to0$ cuando $x\to\infty$, así que $\int_t^\infty x f_\nu=\frac{\nu+t^2}{\nu-1}f_\nu(t)$. Dividiendo por $1-\alpha$ y sumando la escala y la media queda el resultado.

∎

Al subir $\nu$, la t tiende a la normal. El laboratorio deja comparar las dos con la desviación de la mesa. Antes de abrir el resultado, apuesta.

> **Laboratorio interactivo: Apuesta y compara la normal con la t de Student a igual varianza: mueve los grados de libertad y el nivel de confianza**
>
> Arranca en ν = 3 y 99 %. Elige una respuesta y, después, mueve α. Sube ν a 30 y mira cómo se acercan. Compara también el ES.
>
> La desviación es la de la mesa, 0,341 M. Pérdida positiva. Cambia α y ν después de apostar.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-1

La respuesta es la parte menos intuitiva del capítulo. Con la varianza fija, «colas más pesadas» significa que la masa se corre hacia el centro y hacia los extremos a la vez: a niveles moderados el VaR de la t es **menor** que el normal y solo lejos, en la cola, lo supera. Con $\nu=3$ el cruce está cerca de $\alpha=0{,}982$; con $\nu=6$, cerca de 0,968. La tabla da el VaR en desviaciones estándar.

| α | normal | t(3) | t(6) | t(10) |
|---|---|---|---|---|
| 0,95 | 1,645 | 1,359 | 1,587 | 1,621 |
| 0,99 | 2,326 | 2,622 | 2,566 | 2,472 |
| 0,999 | 3,090 | 5,897 | 4,252 | 3,706 |

*Diagrama: **Las colas, en escala logarítmica.** La normal cae como una parábola; las t caen como una potencia, mucho más despacio.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-2))

**Ejemplo 3.4** (la mesa con colas pesadas). La desviación de la pérdida de la mesa es 0,341 M. Con normalidad, $\operatorname{VaR}_{0{,}99}=2{,}3263\cdot0{,}341=0{,}794$ M y $\operatorname{ES}_{0{,}99}=2{,}665\cdot0{,}341=0{,}910$ M. Con $t_4$ de la misma varianza, $\operatorname{VaR}_{0{,}99}=2{,}650\cdot0{,}341=0{,}904$ M: 14 % más. Al 99,9 % las cifras son 1,055 M (normal) y 1,732 M ($t_4$).

## El método delta-normal: la pérdida lineal y la forma cuadrática wᵀΣw

El método **delta-normal** (*delta-normal*, o de varianza-covarianza) pone dos supuestos: los cambios de los factores $\mathbf X$ son normales con media cero y covarianza $\Sigma$, y la pérdida es **lineal** en ellos. La linealidad se obtiene de las **deltas** (*delta*), las derivadas del valor respecto de cada factor. En el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html) salió la aproximación $L\approx-\mathbf b^\top\mathbf X$, con $\mathbf b$ el vector de exposiciones:

$$
\mathbf b=(17{,}94;\ 20{,}00;\ -222{,}59;\ -11{,}30).
$$

Las dos primeras son millones expuestos a cada unidad de rendimiento; las dos últimas, millones por unidad de tasa y de volatilidad (1 punto básico, pb, es 0,0001 unidades).

**Teorema 3.5** (VaR delta-normal). Si $\mathbf X\sim N(\mathbf 0,\Sigma)$ y $L=-\mathbf b^\top\mathbf X$, entonces $L\sim N(0,\sigma^2)$ con $\sigma^2=\mathbf b^\top\Sigma\,\mathbf b$, y

$$
\operatorname{VaR}_\alpha=z_\alpha\sqrt{\mathbf b^\top\Sigma\,\mathbf b},\qquad\operatorname{ES}_\alpha=\frac{\phi(z_\alpha)}{1-\alpha}\sqrt{\mathbf b^\top\Sigma\,\mathbf b}.\tag{3.3}
$$

**Demostración · [Teorema 3.5](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-delta).** Una combinación lineal de un vector normal es normal (ver [normal multivariante](https://aaramirez.github.io/mate-probabilidad/14-normal-multivariante.html)), con media $-\mathbf b^\top E[\mathbf X]=0$ y varianza $\mathbf b^\top\operatorname{Cov}(\mathbf X)\,\mathbf b$. El resto es [Teorema 3.2](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-normal) con $\mu=0$.

∎

La **forma cuadrática** $\mathbf w^\top\Sigma\mathbf w$ (aquí $\mathbf w=\mathbf b$) es la suma de dieciséis términos $w_iw_j\Sigma_{ij}$: cuatro cuadrados y seis pares contados dos veces. Los pares son la diversificación: un término negativo reduce la varianza y uno positivo la aumenta.

*Diagrama: **Delta-normal en cinco pasos:** de las posiciones a las exposiciones, de ahí a la desviación con $\Sigma$, y de la desviación al cuantil.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-3))

**Ejemplo 3.6** (el VaR de la mesa). Las desviaciones diarias son 1,25 %, 0,6 %, 6 pb y 0,8 puntos, y las correlaciones de acciones con las otras tres son 0,30, 0,25 y −0,70 (entre divisa, tasa y volatilidad: 0,10, −0,20 y −0,20). Con ellas, $\mathbf b^\top\Sigma\mathbf b=0{,}11655$, $\sigma=0{,}3414$ M y $\operatorname{VaR}_{0{,}99}=2{,}3263\cdot0{,}3414=0{,}794$ M; el $\operatorname{ES}_{0{,}975}$ es 0,798 M.

> **Laboratorio interactivo: Delta-normal paso a paso: mueve exposiciones, volatilidad y correlaciones y mira la varianza de la mesa y su VaR**
>
> Arranca en la mesa (VaR 0,794 M). Apuesta sobre la correlación entre las acciones y la volatilidad implícita, habilita el deslizador y muévelo. Lleva la exposición neta a las acciones hasta 0 o negativa y busca dónde el VaR es mínimo.
>
> La correlación se habilita al apostar. La tabla de términos cruzados aparece entonces.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-2

La tabla de términos cuadráticos es lo que hay detrás del número.

*Diagrama: **Los dieciséis sumandos de $\mathbf b^\top\Sigma\mathbf b$.** El color dice si el par agrega o resta riesgo; el más fuerte fuera de la diagonal une acciones y volatilidad.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-4))

El par acciones-volatilidad es **positivo**, aunque la correlación sea negativa: la exposición a las acciones es positiva y la de la volatilidad negativa (con opciones vendidas, una subida de la volatilidad es una pérdida), así que el producto $b_1b_4\rho$ es $(+)(-)(-)>0$. Cuando las acciones caen la volatilidad tiende a subir y las dos cosas duelen a la vez. Sin esa correlación el VaR sería 0,691 M.

**Observación 3.7** (la correlación no decide sola). El signo de un término de diversificación es el de $b_i\,b_j\,\rho_{ij}$, no el de $\rho_{ij}$. Dos factores con correlación negativa pueden aumentar el riesgo si las exposiciones tienen signos opuestos.

## La matriz de covarianzas: estimación, definida positiva y reducción por componentes principales (las componentes están en Análisis multivariante)

Con $d$ factores, $\Sigma$ tiene $d$ varianzas y $d(d-1)/2$ correlaciones: con 4 factores son 10 números; con 500, 125 250. Con datos $\mathbf x_1,\dots,\mathbf x_n$ se estima con

$$
\hat\Sigma=\frac1{n-1}\sum_{t=1}^n(\mathbf x_t-\bar{\mathbf x})(\mathbf x_t-\bar{\mathbf x})^\top .\tag{3.4}
$$

El resultado depende de la ventana. Con `mercado()`, 2 000 días simulados que incluyen una crisis de 40 días, el VaR delta-normal de la mesa sale 0,848 M con todos los días, 1,027 M con los últimos 500, 0,808 M con los últimos 250 y 0,764 M con los primeros 1 700, que no tienen crisis. El banco usa $\Sigma$ de calma (0,794 M). La ventana es una decisión, no un dato. La versión con pesos decrecientes, **EWMA** (*exponentially weighted moving average*, promedio móvil con pesos exponenciales), y los modelos **GARCH** (*generalized autoregressive conditional heteroskedasticity*, varianza condicional que depende de su pasado) están en el [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html).

Para que $\mathbf w^\top\Sigma\mathbf w$ sea una varianza, $\Sigma$ no puede dar números negativos.

**Proposición 3.8** (cuándo la covarianza muestral es definida positiva). $\hat\Sigma$ es **semidefinida positiva** (*positive semidefinite*) siempre. Es **definida positiva** (*positive definite*), es decir, $\mathbf a^\top\hat\Sigma\mathbf a>0$ para todo $\mathbf a\ne\mathbf 0$, si y solo si ninguna combinación $\mathbf a^\top\mathbf x_t$ no nula es constante en la muestra. Si $n\le d$, no lo es.

**Demostración · [Proposición 3.8](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-definida).** Para todo $\mathbf a$, $\mathbf a^\top\hat\Sigma\mathbf a=\frac1{n-1}\sum_t\bigl(\mathbf a^\top(\mathbf x_t-\bar{\mathbf x})\bigr)^2\ge0$. La suma es cero exactamente cuando $\mathbf a^\top\mathbf x_t=\mathbf a^\top\bar{\mathbf x}$ para todo $t$. Las $n$ desviaciones $\mathbf x_t-\bar{\mathbf x}$ suman cero, así que generan un espacio de dimensión a lo sumo $n-1$. Si $n\le d$, esa dimensión es menor que $d$ y hay un $\mathbf a\neq\mathbf 0$ ortogonal a todas.

∎

El problema aparece también al **editar** una matriz a mano: en la mesa, la correlación acciones-volatilidad puede ir de −0,99 a 0,79 con las demás fijas; fuera de ese rango no hay ninguna distribución con esas correlaciones, y el VaR podría pedir la raíz de un número negativo. Los sistemas comprueban los autovalores y, si alguno es negativo, «reparan» la matriz (por ejemplo, recortando autovalores).

Cuando los factores son muchos y se mueven juntos, se resumen con **componentes principales** (PCA, *principal component analysis*), que son las direcciones $\mathbf e_j$ de la matriz: $\Sigma\mathbf e_j=\lambda_j\mathbf e_j$ con $\lambda_1\ge\lambda_2\ge\dots$ (la teoría está en [componentes principales](https://aaramirez.github.io/mate-multivariante/04-componentes-principales.html)).

**Proposición 3.9** (varianza de la cartera por componentes). Para toda $\mathbf w$, $\mathbf w^\top\Sigma\mathbf w=\sum_{j=1}^d\lambda_j(\mathbf e_j^\top\mathbf w)^2$. Conservar las $k$ primeras da $\sum_{j\le k}\lambda_j(\mathbf e_j^\top\mathbf w)^2\le\mathbf w^\top\Sigma\mathbf w$.

**Demostración · [Proposición 3.9](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-pca).** Como $\Sigma$ es simétrica, $\Sigma=\sum_j\lambda_j\mathbf e_j\mathbf e_j^\top$ con $\mathbf e_j$ ortonormales. Multiplicando por $\mathbf w$ a ambos lados se obtiene la igualdad. Los sumandos omitidos son no negativos porque $\lambda_j\ge0$.

∎

La curva de tasas del curso tiene **20 plazos** (vértices), de 3 meses a 30 años. El porcentaje $\sum_{j\le k}\lambda_j/\operatorname{tr}\Sigma$ dice cuánto de la varianza **de la curva** explican $k$ componentes; con tres llega al 99,5 %. Que una cartera pierda poco al usar solo esas tres es otra cuestión, porque depende de $\mathbf w$. Las posiciones del laboratorio son de ensayo.

> **Laboratorio interactivo: Componentes principales de la curva: conserva k componentes y mira cuánto VaR queda para tres posiciones**
>
> Arranca en el bono de la mesa. Apuesta sobre la mariposa (compra el plazo central y vende los extremos) y compruébalo. Compara después las tres posiciones con k = 1, 2 y 3.
>
> Cambios diarios simulados de la curva (1 000 días). Las posiciones de ensayo son ficticias; VaR al 99 % con medias cero.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-3

*Diagrama: **Tres formas de moverse la curva:** subir o bajar entera (nivel), inclinarse (pendiente) y curvarse (curvatura).* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-5))

El bono de la mesa conserva casi todo su VaR (0,334 de 0,336 M) con un solo componente: tiene casi todo en un plazo y se mueve con el nivel. La posición de pendiente (VaR 0,128 M) se queda en 0,002 M con uno y sube a 0,124 M con dos. La mariposa (0,032 M) conserva 0,002 M con uno, 0,014 M con tres y 0,024 M con diez. Explicar el 99,5 % de la curva no garantiza nada sobre una cartera hecha para ser insensible a los primeros componentes: **la reducción se valida contra la cartera**, no solo contra los factores.

## El método delta-gamma: la pérdida como forma cuadrática de normales y su distribución (las formas cuadráticas están en Probabilidad)

Las deltas son la pendiente en el punto de partida. Con opciones, la pendiente cambia al moverse los factores: la **gamma** (*gamma*) es la segunda derivada. El método **delta-gamma** conserva el segundo orden de la expansión de Taylor:

$$
L\approx-\Bigl(\mathbf b^\top\mathbf X+\tfrac12\mathbf X^\top G\,\mathbf X\Bigr),\tag{3.5}
$$

con $G=\operatorname{diag}(-208{,}15;\ 20;\ 1\,250{,}62;\ 0)$ en la mesa. $\mathbf X$ sigue siendo normal, pero $L$ ya no lo es: es una **forma cuadrática** de normales (ver [formas cuadráticas](https://aaramirez.github.io/mate-probabilidad/16-formas-cuadraticas.html)).

El laboratorio compara el delta-normal con la **revaluación completa** (*full revaluation*): sortear escenarios, volver a valorar cada posición y leer el cuantil.

> **Laboratorio interactivo: Delta-gamma a prueba: apuesta sobre el delta-normal y compáralo con la revaluación completa y con Cornish-Fisher**
>
> Arranca con las 0,6 M de opciones vendidas de la mesa. Apuesta antes de ver nada. Después mueve el número de opciones hasta valores negativos (compradas) y sube el nivel a 99,9 %.
>
> 100 000 escenarios de los cuatro factores, normales con la covarianza Σ. Cornish-Fisher se explica en la sección siguiente.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-4

*Diagrama: **La pérdida cuando solo se mueven las acciones.** La recta delta, la parábola delta-gamma y la revaluación completa coinciden cerca de cero y se separan en los extremos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-6))

La recta delta se queda por debajo de las pérdidas en los dos sentidos: ante una caída de 10 %, la mesa pierde 2,59 M y la recta dice 1,79; ante una subida de 10 %, la mesa gana solo 0,64 M y la recta promete 1,79. La razón es la **gamma negativa** (*negative gamma*) de quien ha vendido opciones: la exposición a las acciones crece cuando caen y se reduce cuando suben.

Para calcular la distribución de [(3.5)](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#eq:rf03-dg) se cambia de variables. Sea $\Sigma=CC^\top$ (factorización de Cholesky) y $\mathbf X=C\mathbf Z$ con $\mathbf Z\sim N(\mathbf 0,I)$. La matriz $C^\top GC$ es simétrica: $C^\top GC=P\,\Lambda P^\top$ con $P$ ortogonal y $\Lambda=\operatorname{diag}(\lambda_j)$.

**Teorema 3.10** (forma canónica y momentos de la pérdida delta-gamma). Con $\mathbf Y=P^\top\mathbf Z\sim N(\mathbf 0,I)$ y $\mathbf d=P^\top C^\top\mathbf b$, se tiene $L=-\sum_j\bigl(d_jY_j+\tfrac12\lambda_jY_j^2\bigr)$, y

$$
E[L]=-\tfrac12\operatorname{tr}(G\Sigma),\qquad\operatorname{Var}(L)=\mathbf b^\top\Sigma\,\mathbf b+\tfrac12\operatorname{tr}\bigl((G\Sigma)^2\bigr).\tag{3.6}
$$

**Demostración · [Teorema 3.10](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-canonica).** Sustituyendo, $\mathbf b^\top\mathbf X=\mathbf b^\top CP\mathbf Y=\mathbf d^\top\mathbf Y$ y $\mathbf X^\top G\mathbf X=\mathbf Y^\top P^\top C^\top GCP\mathbf Y=\mathbf Y^\top\Lambda\mathbf Y$. $\mathbf Y$ es normal estándar porque $P$ es ortogonal. Los sumandos son independientes, de modo que media y varianza se suman. Para $Y\sim N(0,1)$: $E[Y^2]=1$, $\operatorname{Var}(Y^2)=E[Y^4]-1=2$ y $\operatorname{Cov}(Y,Y^2)=E[Y^3]=0$. Así

$$
E[L]=-\tfrac12\sum_j\lambda_j,\qquad\operatorname{Var}(L)=\sum_j\Bigl(d_j^2+\tfrac14\lambda_j^2\cdot2\Bigr)=\sum_jd_j^2+\tfrac12\sum_j\lambda_j^2.
$$

Ahora $\sum_j\lambda_j=\operatorname{tr}(C^\top GC)=\operatorname{tr}(GCC^\top)=\operatorname{tr}(G\Sigma)$; $\sum_j\lambda_j^2=\operatorname{tr}\bigl((C^\top GC)^2\bigr)=\operatorname{tr}\bigl((G\Sigma)^2\bigr)$, y $\sum_jd_j^2=\mathbf d^\top\mathbf d=\mathbf b^\top CC^\top\mathbf b=\mathbf b^\top\Sigma\mathbf b$.

∎

**Proposición 3.11** (función generatriz de la pérdida). Si $1+s\lambda_j>0$ para todo $j$,

$$
E\bigl[e^{sL}\bigr]=\prod_{j}(1+s\lambda_j)^{-1/2}\exp\!\Bigl(\frac{s^2d_j^2}{2(1+s\lambda_j)}\Bigr).\tag{3.7}
$$

**Demostración · [Proposición 3.11](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-generatriz).** Por independencia basta un sumando: $E[e^{-s(dY+\lambda Y^2/2)}]=\int\frac1{\sqrt{2\pi}}\exp\!\bigl(-\tfrac12(1+s\lambda)y^2-sdy\bigr)dy$. Con $a=1+s\lambda>0$ se completa el cuadrado: $-\tfrac a2y^2-sdy=-\tfrac a2\bigl(y+\tfrac{sd}a\bigr)^2+\tfrac{s^2d^2}{2a}$. La integral gaussiana vale $a^{-1/2}$ y queda el producto.

∎

La función generatriz identifica la distribución. Invertirla por Fourier (con la función característica, $s=it$) da el cuantil exacto de la aproximación cuadrática; la inversión se cita, no se desarrolla. En la mesa, los autovalores son $\lambda\approx(-0{,}032;\ 0;\ 0{,}0004;\ 0{,}0007)$: uno negativo domina, y en la pérdida $L=-\sum(\dots)$ produce cola larga hacia las pérdidas.

*Diagrama: **Tres rutas al cuantil delta-gamma** y una referencia que no usa la aproximación.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-7))

## Aproximaciones de Cornish-Fisher y por momentos para el cuantil delta-gamma

Una alternativa barata es usar solo los **momentos**. Los **cumulantes** (*cumulants*) $\kappa_r$ son las derivadas de $\ln E[e^{sL}]$ en $s=0$: $\kappa_1$ es la media y $\kappa_2$ la varianza. El **sesgo** (*skewness*) es $\gamma_1=\kappa_3/\kappa_2^{3/2}$ y la **curtosis en exceso** (*excess kurtosis*) $\gamma_2=\kappa_4/\kappa_2^2$; en una normal ambos son cero.

**Proposición 3.12** (cumulantes de la pérdida delta-gamma). Para $r\ge2$, con $A=G\Sigma$:

$$
\kappa_r=(-1)^r\Bigl[\tfrac{(r-1)!}2\operatorname{tr}(A^r)+\tfrac{r!}2\,\mathbf b^\top\Sigma A^{r-2}\mathbf b\Bigr].\tag{3.8}
$$

**Demostración · [Proposición 3.12](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-cumulantes).** Por [(3.7)](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#eq:rf03-mgf), $\ln E[e^{sL}]=\sum_j\bigl[-\tfrac12\ln(1+s\lambda_j)+\tfrac{s^2d_j^2}{2(1+s\lambda_j)}\bigr]$. Se expande en serie: $-\tfrac12\ln(1+s\lambda)=\sum_{r\ge1}\frac{(-1)^r\lambda^r}{2r}s^r$, y $\frac{s^2d^2}{2(1+s\lambda)}=\frac{d^2}2\sum_{r\ge2}(-\lambda)^{r-2}s^r$. El cumulante $\kappa_r$ es $r!$ por el coeficiente de $s^r$: para $r\ge2$,

$$
\kappa_r=(-1)^r\sum_j\Bigl[\tfrac{(r-1)!}{2}\lambda_j^r+\tfrac{r!}{2}d_j^2\lambda_j^{r-2}\Bigr].
$$

Por último, $\sum_j\lambda_j^r=\operatorname{tr}(A^r)$ y $\sum_jd_j^2\lambda_j^{r-2}=\mathbf b^\top C(C^\top GC)^{r-2}C^\top\mathbf b=\mathbf b^\top\Sigma A^{r-2}\mathbf b$.

∎

En la mesa: media 0,0157, desviación 0,3422, sesgo 0,204, curtosis en exceso 0,078.

La forma más simple «por momentos» es una normal con esa media y esa desviación: $0{,}0157+2{,}3263\cdot0{,}3422=0{,}812$ M al 99 %. La **expansión de Cornish-Fisher** corrige además el cuantil con sesgo y curtosis. Con $z=z_\alpha$:

$$
w_\alpha=z+\frac{(z^2-1)\gamma_1}{6}+\frac{(z^3-3z)\gamma_2}{24}-\frac{(2z^3-5z)\gamma_1^2}{36},\qquad\widehat{\operatorname{VaR}}_\alpha=\kappa_1+\sqrt{\kappa_2}\,w_\alpha .\tag{3.9}
$$

Se obtiene invirtiendo la expansión de Edgeworth de la distribución (se cita). Es una serie truncada: no garantiza nada, y con sesgo o curtosis grandes puede dejar de ser creciente en $\alpha$, lo que no tiene sentido para un cuantil.

**Ejemplo 3.13** (Cornish-Fisher al 99 %). Con $z=2{,}3263$, los tres términos son $+0{,}150$ (sesgo), $+0{,}018$ (curtosis) y $-0{,}016$ (sesgo al cuadrado): $w=2{,}479$ y $\operatorname{VaR}=0{,}0157+0{,}3422\cdot2{,}479=0{,}864$ M. La revaluación completa con un millón de escenarios da 0,840 M: Cornish-Fisher se pasa un poco y el delta-normal (0,794) se queda corto.

*Diagrama: **Del delta-normal a Cornish-Fisher, término a término.** El sesgo es la corrección grande.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-8))

| método | VaR 99 % (M) | VaR 99,9 % (M) |
|---|---|---|
| delta-normal | 0,794 | 1,055 |
| delta-gamma simulado | 0,863 | 1,174 |
| delta-gamma Cornish-Fisher | 0,864 | 1,178 |
| revaluación completa | 0,840 | 1,127 |

Delta-gamma se pasa porque Taylor de segundo orden deja fuera términos de tercero y los cruces (por ejemplo, entre precio y volatilidad de la opción). El error de las aproximaciones y el de la revaluación simulada son distintos: el primero no baja por sortear más escenarios.

### Práctica (en la terminal): El VaR de un fondo con opciones vendidas: delta-normal, delta-gamma y revaluación completa

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. Calcularás el VaR al 99 % de la parte de acciones de la mesa (fondo de 40 M con 0,6 M de opciones vendidas), con dos factores, y lo compararás con 10 000 escenarios de revaluación completa.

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

1. Guarda este programa como `var_opciones.py`.

```
"""Cap. 3: VaR de un fondo de acciones con opciones de compra vendidas. Uso: python var_opciones.py"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import rf

FONDO, N_CALLS = 0.4, 0.6          # millones de participaciones y de opciones vendidas
S0, K, T, R, VOL = rf.S0, rf.K, rf.T_OP, rf.Y0, rf.VOL0
# dos factores: rendimiento log de las acciones y cambio de la volatilidad implícita
SIGMA = rf.SIGMA[np.ix_([0, 3], [0, 3])]
NIVEL = 0.99

delta, gamma, vega = rf.griegas()
b = np.array([(FONDO - N_CALLS * delta) * S0, -N_CALLS * vega])
G = np.diag([(FONDO - N_CALLS * delta) * S0 - N_CALLS * gamma * S0**2, 0.0])

def perdida(x):
    """Revaluación completa (M) de cada escenario."""
    s, v = S0 * np.exp(x[:, 0]), np.maximum(VOL + x[:, 1], 0.01)
    return -FONDO * (s - S0) + N_CALLS * (rf.bs_call(s, K, T, R, v) - rf.bs_call(S0, K, T, R, VOL))

rng = np.random.default_rng(2026)
x = rng.multivariate_normal([0, 0], SIGMA, 10_000)
completa = perdida(x)
aprox = -(x @ b + 0.5 * np.einsum("ij,jk,ik->i", x, G, x))

sd = np.sqrt(b @ SIGMA @ b)
print(f"exposición neta a las acciones: {b[0]:.2f} M;  vega: {b[1]:.2f} M por unidad de volatilidad")
print(f"delta-normal                 {stats.norm.ppf(NIVEL) * sd:.3f} M")
print(f"delta-gamma, 10 000 sorteos  {np.quantile(aprox, NIVEL):.3f} M")
print(f"revaluación completa         {np.quantile(completa, NIVEL):.3f} M")

plt.hist(completa, bins=60, density=True, alpha=0.6, label="revaluación completa")
u = np.linspace(completa.min(), completa.max(), 300)
plt.plot(u, stats.norm.pdf(u, 0, sd), label="delta-normal")
plt.axvline(np.quantile(completa, NIVEL), color="black", label="VaR completo")
plt.axvline(stats.norm.ppf(NIVEL) * sd, color="black", linestyle=":", label="VaR delta-normal")
plt.xlabel("pérdida de un día (M)")
plt.legend()
plt.savefig("var_opciones.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python var_opciones.py

# macOS y Linux
python3 var_opciones.py
```

3. Cambia `N_CALLS` a `-0.6` (opciones compradas) y vuelve a correr.

**Qué observar:** con las opciones vendidas, el delta-normal da 0,686 M, delta-gamma 0,776 M y la revaluación completa 0,749 M. Con gamma negativa, el delta-normal se equivoca **por debajo**; delta-gamma corrige de más. El histograma tiene la cola de pérdidas más larga que la normal. Con las opciones compradas el error cambia de sentido. `np.quantile` interpola entre observaciones, así que difiere un poco del cuantil empírico del curso.

## Escalado temporal: la regla de la raíz del tiempo, sus supuestos y cuándo falla

Los límites se fijan a un día, pero vender la mesa puede tardar diez. La salida habitual es la **regla de la raíz del tiempo** (*square-root-of-time rule*): multiplicar el VaR diario por $\sqrt h$.

**Proposición 3.14** (regla de la raíz). Si las pérdidas diarias $L_1,\dots,L_h$ son independientes, normales, de media cero y la misma varianza $\sigma^2$, entonces $\operatorname{VaR}_\alpha(L_1+\dots+L_h)=\sqrt h\,\operatorname{VaR}_\alpha(L_1)$.

**Demostración · [Proposición 3.14](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-raiz).** Una suma de normales independientes es normal, con media 0 y varianza $h\sigma^2$. Su cuantil es $z_\alpha\sqrt h\,\sigma$ y $z_\alpha\sigma$ es el VaR de un día.

∎

La prueba usa cuatro cosas: **independencia**, **normalidad**, **media cero** y **varianza constante**. La última es la que la volatilidad en rachas del [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) rompe. En el laboratorio las acciones siguen un GARCH(1,1), $\sigma^2_{t+1}=\omega+\alpha_1r_t^2+\beta_1\sigma_t^2$, con varianza de largo plazo $\omega/(1-\alpha_1-\beta_1)$; se conoce la volatilidad de mañana y la pregunta es qué pasa con la suma de $h$ días.

> **Laboratorio interactivo: La raíz del tiempo a prueba: un GARCH con semilla, en calma o tras un choque**
>
> Arranca con persistencia 0,90 y volatilidad de mañana igual a la de largo plazo. Apuesta, mira el factor 2 y luego sube la persistencia a 0,98. Baja el factor a 0,5 (calma).
>
> Acciones con GARCH(1,1) normal: α₁ = 0,095, varianza de largo plazo 1,82 (%²), como en el cap. 2. 60 000 trayectorias; VaR al 99 %, en % de la posición.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-5

*Diagrama: **Cuándo la raíz se queda corta.** Por encima de la línea la regla subestima; por debajo, sobreestima.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-9))

En calma ($\text{factor}<1$) la varianza **sube** hacia su nivel de largo plazo y la raíz se queda corta. Tras un choque la varianza baja, lo que empuja hacia «se pasa»; pero la suma de rendimientos con volatilidad aleatoria tiene colas más pesadas que una normal, lo que empuja al otro lado. Con persistencia 0,90 y factor 2 gana la reversión y el cociente es 0,90; con 0,98, la varianza tarda tanto en volver que gana la cola (1,02). No hay un signo general. Otros supuestos que fallan:

- **Autocorrelación.** Si las pérdidas tienen media cero, varianza $\sigma^2$ y $\operatorname{Cov}(L_i,L_j)=\sigma^2\rho^{|i-j|}$, entonces $\operatorname{Var}\bigl(\sum_{i\le h}L_i\bigr)=\sigma^2\Bigl[h+2\sum_{k=1}^{h-1}(h-k)\rho^k\Bigr]$, porque hay $h$ varianzas y $h-k$ pares a distancia $k$, contados dos veces. Con $h=10$ y $\rho=0{,}1$ la desviación es 3,46 veces la diaria, no 3,16; con $\rho=-0{,}1$, 2,89.
- **Media.** El término $\mu h$ escala con $h$, no con $\sqrt h$; a un día es despreciable, a un año no.
- **No linealidad.** La cartera se revalúa con los movimientos de diez días, no con los de uno. Si se multiplica $\Sigma$ por 10 y se revalúa la mesa completa, el VaR 99 % sale cerca de 2,87 M; el delta-normal escalado da 2,51 M y la raíz aplicada a la revaluación diaria, 2,66 M. El efecto de la gamma **no** escala con $\sqrt h$: en [(3.6)](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#eq:rf03-momentos), la media crece como $h$.
- **Liquidez.** Cada posición puede tardar distinto en venderse; el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html) lo trata con horizontes de liquidez.

## VaR marginal, incremental y por componentes en el caso normal

Fausto no pregunta solo cuánto se puede perder, sino **de dónde sale**. Con $L=\sum_iL_i$ y la cartera normal, hay tres medidas:

**Definición 3.15** (VaR marginal, incremental y por componentes). Sea $\mathbf w$ el vector de exposiciones y $\operatorname{VaR}(\mathbf w)=z_\alpha\sqrt{\mathbf w^\top\Sigma\mathbf w}$. El **VaR marginal** (*marginal VaR*) de la exposición $i$ es $\partial\operatorname{VaR}/\partial w_i$; el **VaR por componentes** (*component VaR*) es $C_i=w_i\,\partial\operatorname{VaR}/\partial w_i$; el **VaR incremental** (*incremental VaR*) de una posición es el VaR con ella menos el VaR sin ella.

**Teorema 3.16** (los componentes suman). Si $\sigma=\sqrt{\mathbf w^\top\Sigma\mathbf w}>0$, entonces

$$
\frac{\partial\operatorname{VaR}}{\partial w_i}=z_\alpha\frac{(\Sigma\mathbf w)_i}{\sigma},\qquad\sum_iC_i=\operatorname{VaR}(\mathbf w).\tag{3.10}
$$

**Demostración · [Teorema 3.16](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-euler).** Como $\Sigma$ es simétrica, $\partial(\mathbf w^\top\Sigma\mathbf w)/\partial w_i=2(\Sigma\mathbf w)_i$, y por la regla de la cadena $\partial\sigma/\partial w_i=(\Sigma\mathbf w)_i/\sigma$. Entonces $\sum_iC_i=\frac{z_\alpha}{\sigma}\sum_iw_i(\Sigma\mathbf w)_i=\frac{z_\alpha}{\sigma}\,\mathbf w^\top\Sigma\mathbf w=z_\alpha\sigma$.

∎

Es el teorema de Euler: $\sigma(\lambda\mathbf w)=\lambda\sigma(\mathbf w)$, así que la función es homogénea de grado 1 y la suma de $w_i$ por su derivada la reconstruye. Cuando los $w_i$ son posiciones enteras (un vector de exposiciones por posición $p$), se define $C_p=z_\alpha\,\mathbf w_p^\top\Sigma\mathbf w/\sigma$ y la suma también vale. La asignación de capital por contribuciones está en el [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html).

> **Laboratorio interactivo: VaR por componentes: agrega, quita o escala posiciones y mira que las contribuciones suman el VaR total**
>
> Arranca con la mesa completa. Apuesta antes de ver el reparto. Después desmarca o escala posiciones, mira cómo cambia el reparto de las demás y compara componente con incremental.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-lab-6

*Diagrama: **El VaR repartido entre factores.** La cascada llega a 0,794 M; los VaR aislados sumarían 1,322 M.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#03-diagrama-10))

Por factor, los componentes son 0,443 (acciones), 0,157 (divisa), 0,043 (tasa) y 0,151 (volatilidad), y suman 0,794. Los VaR **aislados** (solo un factor) son 0,522, 0,279, 0,311 y 0,210 y suman 1,322: la diferencia es la diversificación. Por **posición**:

| posición | aislado | componente | incremental |
|---|---|---|---|
| fondo de acciones | 1,163 | 0,989 | 0,151 |
| euros | 0,279 | 0,157 | 0,116 |
| bono del Estado | 0,311 | 0,043 | −0,017 |
| opciones vendidas | 0,517 | −0,394 | −0,440 |
| suma | 2,270 | 0,794 | −0,190 |

Las opciones tienen componente negativo: compensan parte del fondo. El bono tiene componente **positivo** e incremental **negativo**: a los niveles actuales agrega un poco de riesgo en el margen, pero quitarlo entero sube el VaR, porque sus términos cruzados restan. El componente describe el margen; el incremental, una decisión grande, y **no suman** el total.

**Corolario 3.17** (la cobertura que minimiza el riesgo). Si $\Sigma$ es definida positiva, la exposición $w_i$ que minimiza $\operatorname{VaR}(\mathbf w)$ con las demás fijas es $w_i^\star=-\sum_{j\ne i}\Sigma_{ij}w_j/\Sigma_{ii}$, y ahí su componente es cero.

**Demostración · [Corolario 3.17](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-cobertura).** $\mathbf w^\top\Sigma\mathbf w$ como función de $w_i$ es una parábola con coeficiente $\Sigma_{ii}>0$. Su mínimo anula la derivada $2(\Sigma\mathbf w)_i=0$, que da $w_i^\star$. Ahí $\partial\operatorname{VaR}/\partial w_i=0$, así que $C_i=0$.

∎

En la mesa, la exposición neta a las acciones que minimiza el VaR es −5,27 M, con un VaR de 0,419 M.

> **En la práctica.** Los sistemas de riesgo calculan cada día el VaR con la matriz de covarianzas de sus factores, y el reporte no muestra solo el total: muestra los componentes por mesa o por factor, para saber qué cambió y dónde cubrir. El método delta-normal es rápido y barato; para libros con opciones se usan delta-gamma o la revaluación completa (ver el [cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html)). Bibliotecas abiertas como `scipy` (cuantiles, t), `numpy` (matrices, autovalores) y, para revaluar instrumentos, QuantLib o el **ORE** (*Open Source Risk Engine*, motor de riesgo de código abierto) hacen estas piezas. El marco de riesgo de mercado de Basilea, la **FRTB** (*Fundamental Review of the Trading Book*, revisión de la cartera de negociación), usa el ES y horizontes de liquidez; ver el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html).

## Ejercicios

**Ejercicio 3.1** ★☆☆. Calcula el VaR delta-normal de la mesa al 95 % y al 99,9 % con $\sigma=0{,}3414$ M.

**Pista.** $z_{0{,}95}=1{,}6449$ y $z_{0{,}999}=3{,}0902$.

**Solución.** $1{,}6449\cdot0{,}3414=0{,}562$ M y $3{,}0902\cdot0{,}3414=1{,}055$ M.

**Ejercicio 3.2** ★☆☆. El VaR diario al 99 % de una posición lineal es 0,794 M. Bajo la regla de la raíz, ¿cuánto es a 10 días? Di qué supuestos usaste.

**Pista.** Multiplica por $\sqrt{10}=3{,}162$.

**Solución.** $0{,}794\cdot3{,}162=2{,}511$ M, con pérdidas independientes, normales, de media cero, varianza constante y cartera lineal.

**Ejercicio 3.3** ★★☆. Demuestra que el VaR delta-normal de una cartera de dos posiciones no supera la suma de sus VaR aislados.

**Pista.** Compara $a^2+b^2+2\rho ab$ con $(a+b)^2$, donde $a,b$ son las desviaciones de cada posición.

**Solución.** $\sigma^2=a^2+b^2+2\rho ab\le a^2+b^2+2ab=(a+b)^2$ porque $\rho\le1$ y $a,b\ge0$. Multiplicando por $z_\alpha>0$ (con $\alpha>1/2$) se obtiene la desigualdad. Con $\Sigma$ general vale por la desigualdad triangular de la norma $\|\mathbf w\|_\Sigma$.

**Ejercicio 3.4** ★★☆. Demuestra que $\operatorname{ES}_\alpha\ge\operatorname{VaR}_\alpha$ para la normal, y calcula la razón al 99 %.

**Pista.** El ES es el promedio de $\operatorname{VaR}_u$ para $u\ge\alpha$.

**Solución.** $\operatorname{VaR}_u=\mu+\sigma z_u$ es creciente en $u$, así que su promedio en $[\alpha,1]$ no es menor que $\operatorname{VaR}_\alpha$. Con $\mu=0$, la razón es $\phi(z_{0{,}99})/(0{,}01\cdot z_{0{,}99})=2{,}665/2{,}326=1{,}146$.

**Ejercicio 3.5** ★★☆. Para la mesa, ¿cuánto baja el VaR si se redujera un 1 % la exposición a la divisa? Usa el VaR marginal $0{,}00785$ M por millón.

**Pista.** El cambio es aproximadamente el marginal por el cambio de la exposición.

**Solución.** El cambio de exposición es $-0{,}2$ M y $\Delta\operatorname{VaR}\approx0{,}00785\cdot(-0{,}2)=-0{,}0016$ M, unos 1 570 dólares. La aproximación es de primer orden.

**Ejercicio 3.6** ★★★. Demuestra que para $L=-\tfrac12\lambda Y^2$ con $\lambda<0$ e $Y\sim N(0,1)$, $\operatorname{VaR}_\alpha=\tfrac12|\lambda|\,\chi^2_{1,\alpha}$, y compáralo con la normal con la misma media y varianza al 99 %.

**Pista.** $Y^2\sim\chi^2_1$; la media de $L$ es $-\lambda/2$ y la varianza $\lambda^2/2$.

**Solución.** $L=\tfrac{|\lambda|}2Y^2$, una transformación creciente de $Y^2$, así que el VaR es $\tfrac{|\lambda|}2\chi^2_{1,\alpha}$, con $\chi^2_{1,0{,}99}=6{,}635$: $3{,}317|\lambda|$. La normal con media $|\lambda|/2$ y desviación $|\lambda|/\sqrt2$ da $|\lambda|(0{,}5+2{,}3263\cdot0{,}7071)=2{,}145|\lambda|$: se queda muy corta. El sesgo es $\sqrt8$.

**Ejercicio 3.7** ★★★. Demuestra que, con $\mathbf X$ normal de media cero, $E\bigl[-w_iX_i\mid L=\operatorname{VaR}_\alpha\bigr]=C_i$, donde $L=-\mathbf w^\top\mathbf X$.

**Pista.** El par $(-w_iX_i,L)$ es normal bivariado; usa la esperanza condicional lineal.

**Solución.** $\operatorname{Cov}(-w_iX_i,L)=w_i(\Sigma\mathbf w)_i$ y $\operatorname{Var}(L)=\sigma^2$, así que $E[-w_iX_i\mid L=\ell]=\frac{w_i(\Sigma\mathbf w)_i}{\sigma^2}\ell$. Con $\ell=z_\alpha\sigma$ queda $z_\alpha w_i(\Sigma\mathbf w)_i/\sigma=C_i$.

**Ejercicio 3.8** ★☆☆. Con 500 factores, ¿cuántos parámetros tiene $\Sigma$? ¿Puede ser definida positiva la covarianza muestral con 250 días?

**Pista.** Cuenta varianzas y pares.

**Solución.** $500+500\cdot499/2=125\,250$. No: por [Proposición 3.8](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html#rf03-definida), con $n=250\le d=500$ no es definida positiva.

## Con la IA

### Prompt para la IA: Audita mi VaR paramétrico

```
Te doy las exposiciones, la covarianza, el nivel y el horizonte con que calculé un VaR. Haz de auditor: pregúntame, de a una, qué supuesto de linealidad, normalidad e independencia estoy usando, cómo lo comprobé y qué pasa con las posiciones no lineales. Pídeme los números y no inventes los tuyos.
```

### Prompt para la IA: Otro ejercicio delta-gamma

```
Inventa una cartera de una acción con opciones compradas o vendidas, con datos ficticios, y guíame paso a paso hasta el VaR delta-gamma por Cornish-Fisher. No me des el resultado hasta que yo proponga el mío.
```

## La idea clave

Si la pérdida es lineal en factores normales, el VaR es un múltiplo de la desviación estándar, $z_\alpha\sqrt{\mathbf b^\top\Sigma\mathbf b}$; todo lo demás es corrección. Las colas pesadas cambian el multiplicador y no siempre hacia arriba; las opciones piden la forma delta-gamma y Cornish-Fisher o la revaluación; el horizonte pide revisar los supuestos de la raíz; y las contribuciones de Euler dicen dónde está el riesgo.

*Si la pérdida es lineal en factores normales, el VaR es un múltiplo de la desviación estándar; todo lo demás es corrección.*

## Pruébate

### Pruébate

- **¿Qué dos supuestos hace el método delta-normal?**
  Respuesta: Factores normales y pérdida lineal en ellos.
- **¿Puede una correlación negativa aumentar el VaR?**
  Respuesta: Sí: el término es $2b_ib_j\Sigma_{ij}$; con exposiciones de signo opuesto resulta positivo.
- **¿Qué pierde el delta-normal con opciones vendidas?**
  Respuesta: La curvatura (gamma negativa): subestima la pérdida en movimientos grandes.
- **¿Para qué sirven sesgo y curtosis?**
  Respuesta: Para corregir el cuantil de la forma delta-gamma sin simular.
- **¿Qué suman los componentes del VaR y qué no suman los incrementales?**
  Respuesta: Los componentes suman el VaR total; los incrementales, no.
- **¿Cuándo vale la raíz del tiempo?**
  Respuesta: Con pérdidas independientes, normales, de media cero, varianza constante y cartera lineal.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es la expansión de Edgeworth, de la que sale Cornish-Fisher?
   Pista: busca «Edgeworth series».
2. ¿Por qué con factores elípticos el VaR es subaditivo, si en general no lo es?
   Pista: busca «elliptical distributions value-at-risk subadditivity».
3. ¿Qué es la contracción (*shrinkage*) de una covarianza y cuándo conviene?
   Pista: busca «Ledoit-Wolf shrinkage».
4. ¿Cómo se invierte numéricamente una función característica?
   Pista: busca «Gil-Pelaez inversion».
5. ¿Cómo aproxima el método del punto de silla el cuantil de una forma cuadrática de normales?
   Pista: busca «saddlepoint approximation delta-gamma».

## Para saber más

### Para saber más

- [Value at risk (Wikipedia)](https://en.wikipedia.org/wiki/Value_at_risk) · definición, métodos y críticas, en inglés
- [Distribución t de Student (Wikipedia)](https://en.wikipedia.org/wiki/Student%27s_t-distribution) · densidad, momentos y colas, en inglés
- [Expansión de Cornish-Fisher (Wikipedia)](https://en.wikipedia.org/wiki/Cornish%E2%80%93Fisher_expansion) · la fórmula y sus límites, en inglés
- [Teorema de Euler de funciones homogéneas (Wikipedia)](https://en.wikipedia.org/wiki/Euler%27s_theorem_on_homogeneous_functions) · la base del reparto por componentes
- [Hendricks: Evaluation of value-at-risk models using historical data](https://econpapers.repec.org/RePEc:fip:fednep:y:1996:i:apr:p:39-69:n:v.2no.1) · compara métodos de VaR con datos reales
- [Comité de Basilea: requisitos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · el marco que usa el ES y horizontes de liquidez
- [SciPy: stats.t](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.t.html) · cuantiles y densidad de la t
- [NumPy: multivariate_normal](https://numpy.org/doc/stable/reference/random/generated/numpy.random.Generator.multivariate_normal.html) · para sortear los factores

---

# VaR histórico, filtrado y Monte Carlo

*¿Cuánto puede perder mañana la mesa de Banco Ejemplo si no se supone que los rendimientos son normales? Con los últimos 500 días la respuesta es 1,22 millones de dólares al 99 %. Pero la cifra depende de cuántos días se miran, de cuánto pesa cada uno y de si se ajustan a la volatilidad de hoy. El capítulo construye la simulación histórica y sus variantes, la simulación de Monte Carlo con revaluación completa, el error de cada una y cómo reducirlo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html.

El material de Matemática está en proceso de curado: puede tener errores.

El [capítulo 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) calculó el [**valor en riesgo**](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) (VaR, *value at risk*) suponiendo una distribución para los factores. Aquí se abandona la fórmula. Hay dos rutas: **dejar que la historia diga qué escenarios son posibles** o **sortearlos con un modelo** y revaluar la cartera en cada uno.

**Observación 4.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región. La mesa de tesorería que dirige **Nieves Landaeta** tiene un fondo de acciones (40 millones de dólares, M), 20 M en euros, un bono del Estado de 50 M de nominal y 0,6 M de opciones de compra vendidas sobre el fondo. **Fausto Arismendi**, director de riesgos, quiere saber cuánto puede perder mañana. Los 2 000 días de los cuatro factores (acciones, divisa, tasa y volatilidad implícita) son simulados. La pérdida de cada día se calcula revaluando la posición de hoy con los cambios de ese día, como en el [capítulo 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html): positiva si se pierde. Todo nivel de confianza se escribe $\alpha$ (Teoría del riesgo lo llama $p$).

> **Imagínalo así.** Para saber cuánto puede llover mañana puedes mirar el diario del pluviómetro y ver qué tan alta fue la lluvia en los peores días, o construir un modelo del clima y simular miles de mañanas. El diario no inventa nada, pero solo contiene lo que ya pasó. El modelo puede imaginar lo que nunca pasó, pero solo tan bien como esté construido.

Los tres procedimientos del capítulo comparten la última parte, revaluar la mesa y leer un cuantil; difieren en de dónde salen los escenarios.

*Diagrama: **Tres formas de llegar al VaR.** La histórica usa los cambios tal como ocurrieron, la filtrada los ajusta a la volatilidad de hoy y Monte Carlo los sortea de un modelo. Cada una apoya su resultado en un supuesto distinto.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-1))

## Simulación histórica: el cuantil empírico y su intervalo de confianza con estadísticos de orden (están en Inferencia estadística)

**Definición 4.2** (simulación histórica). Sean $\mathbf X_{t-n+1},\dots,\mathbf X_t$ los cambios de los factores de los últimos $n$ días y $\ell$ la función de pérdida de la cartera de hoy. La **simulación histórica** (*historical simulation*) toma las pérdidas hipotéticas $L_s=\ell(\mathbf X_s)$ como muestra de la pérdida de mañana. Con las pérdidas ordenadas de mayor a menor, $L_{[1]}\ge L_{[2]}\ge\dots\ge L_{[n]}$, el **VaR histórico** del curso es $L_{[k]}$ con $k=\lfloor n(1-\alpha)\rfloor$ (al menos 1).

Con 500 días y $\alpha=0{,}99$, $k=5$: el VaR es la quinta mayor pérdida, $1{,}221$ M. El [capítulo 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html) promedia además lo que hay más allá.

No todas las bibliotecas usan la misma regla. `np.quantile` interpola entre dos observaciones y da $1{,}182$ M con estos datos. Ninguna está «mal»; lo que sí importa es decir cuál se usa. Una **excepción** es un día con pérdida **mayor** que el VaR.

*Diagrama: **Las 500 pérdidas y su cola.** El VaR es la frontera de la zona sombreada. La pérdida más grande está lejísimos: el día 1 729 la mesa habría perdido 5,01 M, más del triple de la segunda peor de la ventana.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-2))

### ¿Cuánto puede equivocarse ese número?

El VaR histórico es una estimación hecha con muy pocos datos: con 500 días solo quedan cuatro pérdidas por encima. Para medir su error hay un truco que no supone nada sobre la distribución. Si $q_\alpha$ es el cuantil **verdadero** y las pérdidas son independientes, cada una lo supera con probabilidad $1-\alpha$. El número de pérdidas que lo superan es entonces una binomial, y de ella salen los rangos del intervalo. (Los [estadísticos de orden](https://aaramirez.github.io/mate-inferencia/10-estadisticos-de-orden-y-distribucion-empirica.html) se estudian en Inferencia estadística.)

> **Laboratorio interactivo: Intervalo del cuantil: mira estrecharse la banda de confianza del VaR histórico al 99 % con el tamaño de la muestra, y cuánto más ancha es al 99,9 %**
>
> Arranca en los últimos 1 000 días. Antes de cambiar el nivel, apuesta: al 99,9 %, ¿la banda es el doble de ancha, diez veces o ni siquiera tiene extremo superior? Después compara con la muestra simulada, donde el cuantil verdadero se conoce.
>
> Cada fila es un tamaño de muestra; la resaltada es la elegida. El nivel 99,9 % y las muestras de menos de 1 000 días se activan al apostar.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-1

**Proposición 4.3** (intervalo del cuantil con estadísticos de orden). Sean $L_1,\dots,L_n$ independientes con distribución continua y $q_\alpha$ su cuantil. Sea $N$ el número de pérdidas mayores o iguales que $q_\alpha$. Entonces $N\sim\text{Binomial}(n,1-\alpha)$ y, para $1\le a<b\le n$,

$$
P\bigl(L_{[b]}<q_\alpha\le L_{[a]}\bigr)=P(a\le N<b).\tag{4.1}
$$

**Demostración · [Proposición 4.3](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-intervalo).** Como la distribución es continua, $P(L_i\ge q_\alpha)=1-F(q_\alpha)=1-\alpha$, e independiente entre observaciones; por eso $N$ es binomial. La $a$-ésima mayor pérdida cumple $L_{[a]}\ge q_\alpha$ exactamente cuando hay al menos $a$ pérdidas $\ge q_\alpha$, es decir, $N\ge a$. Y $L_{[b]}<q_\alpha$ exactamente cuando hay menos de $b$ pérdidas $\ge q_\alpha$, es decir, $N<b$. La intersección de ambos sucesos es $\{a\le N<b\}$.

∎

Se eligen $a$ y $b$ como los cuantiles 0,025 y 0,975 de la binomial. Con $n=1\,000$ y $\alpha=0{,}99$, $N$ tiene media 10, $a=4$, $b=17$ y la probabilidad es del 96,4 % (el 95 % pedido no se alcanza exactamente porque $N$ es entera). Con los últimos 1 000 días del caso, el intervalo va de $0{,}786$ a $1{,}333$ M, y el punto es $1{,}023$ M.

*Diagrama: **De la binomial a los rangos.** La altura de cada barra es la probabilidad de que $N$ pérdidas superen el cuantil verdadero. Las barras verdes juntan 96,4 %; sus bordes dan las posiciones 4 y 17 de las pérdidas ordenadas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-3))

El intervalo es válido bajo **independencia**. En los mercados las pérdidas grandes llegan en rachas y el error real es mayor.

## El tamaño de la ventana: sesgo frente a varianza

La **ventana** (*window*) es la cantidad de días $n$ que se miran. Una ventana corta reacciona rápido y se apoya en pocos datos; una larga promedia épocas distintas, así que responde a la pregunta «cuánto se perdía en general» y no «cuánto se puede perder ahora». Antes de ver la teoría, muévela.

> **Laboratorio interactivo: Ventana histórica: mueve la ventana de 250 a 1000 días y mira el VaR saltar cuando un día extremo entra y sale de ella**
>
> La crisis simulada ocurre entre los días 1 701 y 1 740, y el día 1 729 la mesa habría perdido 5,01 M. Apuesta: con ventana de 250 días, cuando ese día sale de la ventana, ¿cuánto cae el VaR? Después mueve la ventana y el día.
>
> La ventana se mueve con el día. Elige primero tu apuesta para mover los controles; el botón alterna entre el último día que incluye la pérdida grande y el primero que no.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-2

El resultado sorprende la primera vez: el VaR no sabe **cuánto** perdió un día, solo cuántos días perdieron más que el umbral.

**Proposición 4.4** (un día mueve el cuantil a lo sumo un puesto). Sea $y$ la muestra que se obtiene al añadir un valor $z$, de cualquier tamaño, a la muestra $x$ de $n$ valores. Para $2\le k\le n$, $x_{[k]}\le y_{[k]}\le x_{[k-1]}$.

**Demostración · [Proposición 4.4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-un-dia).** Como $y$ contiene a $x$, la $k$-ésima mayor de $y$ no puede ser menor que la de $x$: hay al menos $k$ valores de $y$ no menores que $x_{[k]}$. Por el otro lado, en $x$ hay a lo sumo $k-2$ valores mayores estrictamente que $x_{[k-1]}$; añadir $z$ agrega a lo sumo uno, así que en $y$ hay a lo sumo $k-1$ y por tanto $y_{[k]}\le x_{[k-1]}$.

∎

Una pérdida de 5 o de 500 M movería el VaR lo mismo. Por eso, cuando los 5,01 M salen de la ventana de 250, el VaR solo baja de $1{,}503$ a $1{,}353$ M. Y por eso el VaR da **saltos** fechados: sube cuando entra un día grande y baja, sin motivo en el mercado de ese momento, $n$ días después (el **efecto fantasma** del [capítulo 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)).

*Diagrama: **Tres ventanas sobre los mismos días.** La de 250 sube y baja a saltos, la de 1 000 casi no se entera de la crisis. Al cierre del día 2 000 dan 1,054, 1,221 y 1,023 M (250, 500 y 1 000 días), y la de 2 000 da 0,959 M.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-4))

¿Cuál es la correcta? Con datos reales no hay respuesta: el cuantil verdadero no se observa. En una **simulación** sí, y ahí se ve el dilema. El **error cuadrático medio** de un estimador se descompone en $\text{sesgo}^2+\text{varianza}$. Con días independientes e idénticos no hay sesgo por cambios de régimen: el error baja al crecer $n$. Con volatilidad en racimos, el cuantil de mañana cambia de un día a otro y **ninguna ventana lo sigue**.

*Diagrama: **El experimento.** Se simulan 120 000 días con un **GARCH**(1,1) (*generalized autoregressive conditional heteroskedasticity*, un modelo en el que la volatilidad de hoy depende de la sorpresa y la volatilidad de ayer; [capítulo 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)) de parámetros parecidos a los del fondo y se compara cada estimación con el cuantil verdadero del día siguiente. Con independencia el error cae de 0,46 a 0,09; con GARCH se queda entre 0,77 y 0,89 en las ventanas del dibujo (0,91 con 300 días): ninguna baja de ahí.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-5))

La línea discontinua del dibujo anticipa la solución: ajustar la historia a la volatilidad de hoy. Antes, una solución intermedia.

## Ponderación por antigüedad de Boudoukh, Richardson y Whitelaw

La ponderación **BRW** (iniciales de Boudoukh, Richardson y Whitelaw, 1998) parte de una idea: no tratar igual al día de ayer y al de hace dos años: cada día pesa menos cuanto más viejo es.

**Definición 4.5** (ponderación BRW). Con $\lambda\in(0,1)$ y $i=0$ para el día más reciente, el día de antigüedad $i$ recibe

$$
w_i=\frac{\lambda^i(1-\lambda)}{1-\lambda^n},\qquad i=0,\dots,n-1,\tag{4.2}
$$

que suman 1. Se ordenan las pérdidas de mayor a menor y se acumulan sus pesos: el VaR es la $k^*$-ésima mayor, con $k^*$ el mayor $k$ tal que el peso de las $k$ mayores no supera $1-\alpha$ (al menos 1).

Con pesos iguales, $1/n$, se recupera $k^*=\lfloor n(1-\alpha)\rfloor$, la convención del curso.

> **Laboratorio interactivo: Pesos por antigüedad: mueve el factor de decaimiento y mira cuánto pesa la crisis de hace más de un año en el VaR de hoy**
>
> La crisis está a 260 días o más del día 2 000 (algo más de un año hábil). Apuesta: con λ = 0,99, ¿cuánto pesan en total sus 40 días? Con λ = 1 todos pesan igual y el VaR es el histórico simple.
>
> La barra es el peso del día en la ventana de 500. La tabla acumula los pesos de las mayores pérdidas hasta pasar el 1 %.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-3

*Diagrama: **Los pesos según la antigüedad.** Cada curva reparte 100 % entre los 500 días. Cuanto menor es λ, más se concentran en los últimos días y menos cuenta la banda de la crisis.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-6))

**Proposición 4.6** (días efectivos y límite). (a) Cuando $\lambda\to1$, $w_i\to1/n$. (b) El **número efectivo de días**, $n_{\text{ef}}=1/\sum w_i^2$, vale

$$
n_{\text{ef}}=\frac{(1+\lambda)(1-\lambda^n)}{(1-\lambda)(1+\lambda^n)}\xrightarrow[n\to\infty]{}\frac{1+\lambda}{1-\lambda}.
$$

**Demostración · [Proposición 4.6](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-nef).** (a) $w_i=\lambda^i\big/\sum_{j=0}^{n-1}\lambda^j$; cuando $\lambda\to1$ el numerador tiende a 1 y el denominador a $n$. (b) $\sum_i w_i^2=\frac{(1-\lambda)^2}{(1-\lambda^n)^2}\sum_{i=0}^{n-1}\lambda^{2i}=\frac{(1-\lambda)^2}{(1-\lambda^n)^2}\cdot\frac{1-\lambda^{2n}}{1-\lambda^2}$. Como $1-\lambda^{2n}=(1-\lambda^n)(1+\lambda^n)$ y $1-\lambda^2=(1-\lambda)(1+\lambda)$, queda $\sum w_i^2=\frac{(1-\lambda)(1+\lambda^n)}{(1+\lambda)(1-\lambda^n)}$, cuyo inverso es la fórmula; como $\lambda^n\to0$, el límite es $(1+\lambda)/(1-\lambda)$.

∎

Con $\lambda=0{,}99$ los 500 días valen como 196 días iguales; con $0{,}97$, como 66. La **vida media**, los días que tarda el peso en reducirse a la mitad, es $\ln 0{,}5/\ln\lambda$: 69 con $0{,}99$ y 23 con $0{,}97$.

| $\lambda$ | 1 | 0,999 | 0,995 | 0,99 | 0,97 |
|---|---|---|---|---|---|
| VaR 99 % (M), día 2 000 | 1,221 | 1,333 | 1,221 | 1,054 | 0,628 |
| peso de la crisis | 8,0 % | 7,7 % | 5,4 % | 2,4 % | 0,03 % |

El VaR no es monótono en $\lambda$: al cambiar los pesos cambia qué pérdida cruza el 1 % acumulado. Elegir $\lambda$ es elegir cuánta memoria se quiere, y esa elección se valida contando excepciones ([capítulo 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html)).

## Simulación histórica filtrada: el reescalado por volatilidad de Hull y White y el *bootstrap* de los residuos de un GARCH

La ponderación cambia **cuánto pesa** cada día, pero no **qué tan grande** es. La **simulación histórica filtrada** (FHS, *filtered historical simulation*) cambia el tamaño: un movimiento de 2 % en un mes tranquilo equivale a algo mucho mayor en un mes agitado. El **reescalado de Hull y White** (1998) divide cada cambio por la volatilidad de aquel día y lo multiplica por la de hoy:

$$
\tilde X_{j,s}=X_{j,s}\,\frac{\sigma_{j,t+1}}{\sigma_{j,s}},\qquad s=t-n+1,\dots,t .\tag{4.3}
$$

Aquí $\sigma_{j,s}$ es la volatilidad del factor $j$ prevista para el día $s$ con información anterior, y $\sigma_{j,t+1}$ la de mañana. En el curso se estima con **EWMA** (*exponentially weighted moving average*, promedio con pesos exponenciales) de $\lambda=0{,}94$ sobre cada factor ([capítulo 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html)); también sirve un GARCH.

**Proposición 4.7** (qué estima el reescalado). Sea $\mathbf X_s=D_s\mathbf Z_s$, con $D_s$ diagonal de volatilidades positivas conocidas un día antes y $\mathbf Z_s$ vectores independientes, con la misma distribución $F_Z$, cada uno independiente del pasado. Sean $\tilde{\mathbf X}_s=D_{t+1}D_s^{-1}\mathbf X_s$ los cambios reescalados de los últimos $n$ días. Entonces la distribución empírica de los $\tilde{\mathbf X}_s$ converge uniformemente, en probabilidad cuando $n\to\infty$, a la distribución de $\mathbf X_{t+1}$ condicionada a la información hasta $t$.

**Demostración · [Proposición 4.7](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-hw-valido).** Por álgebra, $\tilde{\mathbf X}_s=D_{t+1}D_s^{-1}D_s\mathbf Z_s=D_{t+1}\mathbf Z_s$. Dada la información hasta $t$, $D_{t+1}$ es una constante conocida y $\mathbf Z_{t+1}$ es independiente del pasado, así que $P(\mathbf X_{t+1}\le\mathbf x\mid\mathcal F_t)=F_Z(D_{t+1}^{-1}\mathbf x)$, con las desigualdades componente a componente. Como $D_{t+1}$ es diagonal y positiva, $\tilde{\mathbf X}_s\le\mathbf x$ equivale a $\mathbf Z_s\le D_{t+1}^{-1}\mathbf x$: la fracción de escenarios reescalados bajo $\mathbf x$ es $F_{Z,n}(D_{t+1}^{-1}\mathbf x)$, donde $F_{Z,n}$ es la distribución empírica de los $n$ residuos. La distancia entre las dos no supera $\sup_{\mathbf z}|F_{Z,n}(\mathbf z)-F_Z(\mathbf z)|$, que tiende a 0 por el teorema de Glivenko-Cantelli.

∎

La proposición dice qué se está suponiendo: la volatilidad puede cambiar, pero la **forma** de los residuos y su dependencia entre factores, no. Como se reescala la fila entera, las correlaciones de los residuos se conservan sin estimar una matriz. Visto desde hoy, cada $\tilde{\mathbf X}_s$ es un número ya conocido, no un sorteo de mañana: lo que aproxima la ley de mañana es el conjunto, y solo con ventanas largas. Además, la proposición usa las volatilidades verdaderas. En la práctica se estiman, y si el modelo de volatilidad es malo, los residuos no se parecen entre sí y el método hereda el error.

> **Laboratorio interactivo: Filtrado por volatilidad: compara el VaR histórico simple y el filtrado en la semana posterior a un choque**
>
> Arranca en el día 2 000 (el simple es 1,221 M y el filtrado 1,083 M: hoy hay menos volatilidad que en el promedio de la ventana). Apuesta: en la semana que sigue al día 1 729, ¿el filtrado es parecido al simple, una vez y media o el triple?
>
> Cada VaR usa los 500 días anteriores al día que pronostica. La gráfica muestra 61 días alrededor del elegido.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-4

*Diagrama: **Dos VaR en la crisis.** El filtrado reacciona en días; el simple se queda casi plano y deja pasar pérdidas. Entre los días 1 701 y 1 740 el simple tiene 4 excepciones y el filtrado 2.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-7))

### Más de un día: *bootstrap* de los residuos de un GARCH

Para un horizonte de $h$ días no basta con sumar, porque la volatilidad del día 2 depende de lo que pase el día 1. **Barone-Adesi, Giannopoulos y Vosper** (1999) simulan la recursión: se sortea con reemplazo una fila de residuos (el [*bootstrap*](https://aaramirez.github.io/mate-inferencia/12-remuestreo.html)), se multiplica por la volatilidad vigente, se actualiza la volatilidad con el GARCH y se repite.

*Diagrama: **La filtrada paso a paso.** La rama izquierda es el reescalado de un día; la derecha recorre $h$ días actualizando la volatilidad antes de cada sorteo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-8))

Con un GARCH(1,1) normal de media cero ajustado por factor a los 2 000 días (para el fondo, $\alpha_1=0{,}094$ y $\beta_1=0{,}886$) y 200 000 trayectorias de residuos sorteados, el VaR al 99 % es $0{,}969$ M a un día y $3{,}161$ M a diez. Escalar el de un día por $\sqrt{10}$ daría $3{,}066$: aquí la regla de la raíz se queda un poco corta, y no tiene por qué acertar (el [capítulo 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html) la pone a prueba).

### Práctica (en la terminal): Tres VaR históricos sobre tres activos: ¿cuál reacciona primero a una crisis?

Calculas el VaR al 99 % de una cartera equiponderada de tres fondos cotizados (acciones de EE. UU., bonos largos del Tesoro y oro) por simulación histórica simple, ponderada por antigüedad y filtrada con un GARCH. Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `var_tres.py`.

```
"""Cap. 4: VaR 99 % de una cartera equiponderada de tres activos por tres métodos. Uso: python var_tres.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from arch import arch_model

import rf

ACTIVOS = ["SPY", "TLT", "GLD"]          # acciones de EE. UU., bonos largos del Tesoro y oro
VENTANA, LAM, ALFA = 500, 0.99, 0.99

def cierres(simbolo):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{simbolo}?range=20y&interval=1d"
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(pedido, timeout=30) as resp:
        r = json.load(resp)["chart"]["result"][0]
    fechas = pd.to_datetime(r["timestamp"], unit="s").normalize()
    return pd.Series(r["indicators"]["adjclose"][0]["adjclose"], index=fechas, name=simbolo)

try:
    precios = pd.concat([cierres(s) for s in ACTIVOS], axis=1).dropna()
    rend = np.log(precios / precios.shift()).dropna()
    print("precios públicos:", rend.index[0].date(), "a", rend.index[-1].date())
    inicio_crisis = rend.index.searchsorted(pd.Timestamp("2020-02-20"))
except Exception as error:               # sin red o sin servicio: datos del curso
    print("no se pudo descargar (", error, "); se usan los datos simulados del curso")
    m = rf.mercado()
    rend = pd.DataFrame({"acciones": m.acciones, "divisa": m.divisa, "bono": -4.45 * m.tasa})
    inicio_crisis = 1700

x = rend.to_numpy()
n, k = x.shape
pesos = np.full(k, 1 / k)

def perdida(esc):                        # pérdida de 1 dólar repartido en partes iguales
    return -(np.expm1(esc) @ pesos)

# volatilidad GARCH de cada activo: parámetros estimados solo con datos previos a la crisis
sigma = np.zeros((n, k))
for j in range(k):
    y = 100 * x[:, j]
    ajuste = arch_model(y[:inicio_crisis], mean="Zero", rescale=False).fit(disp="off")
    completo = arch_model(y, mean="Zero", rescale=False).fix(ajuste.params)
    sigma[:, j] = completo.conditional_volatility / 100
z = x / sigma

filas = []
for t in range(VENTANA, n):              # VaR para el día t con los días anteriores
    w = slice(t - VENTANA, t)
    p = perdida(x[w])
    simple = np.sort(p)[-int(VENTANA * (1 - ALFA) + 1e-9)]
    peso = LAM ** np.arange(VENTANA - 1, -1, -1)
    peso /= peso.sum()
    orden = np.argsort(-p)
    q = max(np.searchsorted(np.cumsum(peso[orden]), 1 - ALFA + 1e-12, side="right"), 1)
    ponderado = p[orden[q - 1]]
    filtrado = np.sort(perdida(z[w] * sigma[t]))[-int(VENTANA * (1 - ALFA) + 1e-9)]
    filas.append((rend.index[t], perdida(x[t]), simple, ponderado, filtrado))
v = pd.DataFrame(filas, columns=["dia", "perdida", "simple", "antigüedad", "filtrada"]).set_index("dia")

i = inicio_crisis - VENTANA
base = v.iloc[i - 1][["simple", "antigüedad", "filtrada"]]
print("VaR en % el día anterior a la crisis:", (100 * base).round(2).to_dict())
for col in base.index:
    sube = np.nonzero(v[col].iloc[i:].to_numpy() > 1.25 * base[col])[0]
    print(f"{col:11s} supera en 25 % ese nivel tras {sube[0] if len(sube) else 'más de ' + str(n - inicio_crisis)} días;"
          f" máximo en los 60 días: {100 * v[col].iloc[i:i + 60].max():.2f} %")
tramo = v.iloc[i - 40:i + 100]
for col in ["simple", "antigüedad", "filtrada"]:
    print(f"excepciones de {col:11s} en los 100 días de crisis: {(v.perdida.iloc[i:i + 100] > v[col].iloc[i:i + 100]).sum()}")

tramo[["perdida", "simple", "antigüedad", "filtrada"]].plot(figsize=(10, 5))
plt.ylabel("pérdida (fracción de la cartera)")
plt.xlabel("")
plt.tight_layout()
plt.savefig("var_tres.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python var_tres.py

# macOS y Linux
python3 var_tres.py
```

3. Cambia `LAM` a 0.97 y a 0.995 y compara los días de reacción.

**Qué observar:** con los datos de diciembre de 2026, el día antes del 20 de febrero de 2020 el VaR era 0,98 % (simple), 1,00 % (antigüedad) y 0,87 % (filtrado). Para superar ese nivel en 25 %, el filtrado tardó 3 días, el ponderado 4 y el simple 18; en los 100 días siguientes tuvieron 3, 4 y 8 excepciones. Fíjate en el final del tramo: el ponderado sigue en su máximo meses después, porque los días de la crisis siguen siendo los peores de la ventana. Los parámetros del GARCH se estiman solo con datos anteriores a la crisis. Si no hay red, el programa usa los datos simulados del curso y lo dice; tus cifras variarán con la fecha.

## Monte Carlo: generar factores con Cholesky o con cópulas y revaluar la cartera (la generación está en Simulación)

La **simulación de Monte Carlo** elige un modelo para $\mathbf X$, sortea muchos escenarios y revalúa. Sirve cuando no hay fórmula (opciones, horizontes, colas) y puede imaginar escenarios que la historia no contiene.

**Definición 4.8** (VaR por Monte Carlo). Con escenarios $\mathbf X^{(1)},\dots,\mathbf X^{(n)}$ sorteados del modelo y $L^{(i)}=\ell(\mathbf X^{(i)})$, el VaR simulado es el cuantil empírico $L_{[k]}$ de esas pérdidas, con $k=\lfloor n(1-\alpha)\rfloor$.

Para factores normales correlacionados se usa la **descomposición de Cholesky** (*Cholesky decomposition*) $\Sigma=AA^\top$ con $A$ triangular inferior.

**Proposición 4.9** (correlacionar normales). Si $\mathbf Z$ tiene componentes $N(0,1)$ independientes y $\Sigma=AA^\top$, entonces $\mathbf X=A\mathbf Z$ es normal de media cero y covarianza $\Sigma$.

**Demostración · [Proposición 4.9](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-cholesky).** Una transformación lineal de un vector normal es normal. $E[A\mathbf Z]=AE[\mathbf Z]=0$ y $\operatorname{Cov}(A\mathbf Z)=A\,I\,A^\top=\Sigma$.

∎

Con la covarianza «de calma» del [capítulo 3](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html), en la mesa $A$ tiene en la primera columna $(0{,}0125,\ 0{,}0018,\ 0{,}00015,\ -0{,}0056)$: con un shock común, cuando las acciones caen, la volatilidad sube. Si las marginales no son normales se usa una **cópula** (*copula*): se sortean uniformes dependientes y se aplica a cada una su cuantil marginal ([capítulo 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html); la generación se estudia en [Simulación](https://aaramirez.github.io/mate-simulacion/05-vectores-y-dependencia.html)).

*Diagrama: **Monte Carlo de principio a fin.** El ciclo termina cuando el error estándar es suficiente; si no, se agregan escenarios o se usan técnicas de reducción de varianza.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-9))

Con un millón de escenarios y **revaluación completa** (*full revaluation*: cada opción y el bono se vuelven a valorar), el VaR es $0{,}840$ M al 99 % y $1{,}127$ M al 99,9 %. Está por debajo de los 1,221 M del histórico porque la covarianza de calma no incluye la crisis que sí está en la historia: el modelo responde a una pregunta distinta.

## El error de Monte Carlo en un cuantil y cuántos escenarios hacen falta

Cada semilla da otra cifra. ¿Cuánta diferencia cabe esperar y cómo baja con $n$?

> **Laboratorio interactivo: Monte Carlo que converge: aumenta el número de escenarios y mira el VaR estabilizarse y su error estándar bajar como 1/√n**
>
> El VaR del modelo es 0,8398 M. Apuesta: ¿cuántos escenarios hacen falta para que el error estándar baje de 0,01 M? Prueba también varias semillas con pocos escenarios.
>
> El eje horizontal es logarítmico. Elige tu apuesta para mover n.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-5

**Teorema 4.10** (varianza asintótica del cuantil). Sean $L_1,L_2,\dots$ independientes con distribución $F$, derivable en el cuantil $q=F^{-1}(\alpha)$ con densidad $f(q)>0$. Sea $\hat q_n=L_{(k_n)}$ (la $k_n$-ésima de menor a mayor) con $k_n-n\alpha$ acotado. Entonces

$$
\sqrt n\,(\hat q_n-q)\ \xrightarrow{d}\ N\!\Bigl(0,\ \frac{\alpha(1-\alpha)}{f(q)^2}\Bigr).\tag{4.4}
$$

**Demostración · [Teorema 4.10](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-cuantil).** Fija $x$. El evento $\{\hat q_n\le q+x/\sqrt n\}$ ocurre si y solo si al menos $k_n$ observaciones no superan $q+x/\sqrt n$. Su número $M_n$ es Binomial($n,p_n$) con $p_n=F(q+x/\sqrt n)$, y por la derivabilidad, $p_n=\alpha+f(q)x/\sqrt n+o(n^{-1/2})$. Así,

$$
P\bigl(\sqrt n(\hat q_n-q)\le x\bigr)=P\!\left(\frac{M_n-np_n}{\sqrt{np_n(1-p_n)}}\ge\frac{k_n-np_n}{\sqrt{np_n(1-p_n)}}\right).
$$

El lado izquierdo de la desigualdad converge en distribución a $N(0,1)$ aunque $p_n$ cambie con $n$: es el teorema de Berry-Esseen, cuya cota depende de $p_n(1-p_n)$, que tiende a $\alpha(1-\alpha)>0$. El lado derecho converge a $-f(q)x/\sqrt{\alpha(1-\alpha)}$, porque $k_n-np_n=(k_n-n\alpha)-f(q)x\sqrt n+o(\sqrt n)$ y el primer término está acotado. La probabilidad tiende entonces a $1-\Phi\bigl(-f(q)x/\sqrt{\alpha(1-\alpha)}\bigr)=\Phi\bigl(xf(q)/\sqrt{\alpha(1-\alpha)}\bigr)$, la función de distribución de la normal del enunciado.

∎

El **error estándar** (*standard error*) es, entonces, aproximadamente

$$
\operatorname{se}(\hat q_n)\approx\frac{\sqrt{\alpha(1-\alpha)}}{f(q)\sqrt n}.\tag{4.5}
$$

La densidad $f(q)$ no se conoce; aquí se estima con la simulación grande: $0{,}0699$ al 99 % y $0{,}0090$ al 99,9 % (por millón de dólares de pérdida).

| escenarios $n$ | se del VaR 99 % (M) | se del VaR 99,9 % (M) |
|---|---|---|
| 1 000 | 0,045 | 0,111 |
| 10 000 | 0,014 | 0,035 |
| 100 000 | 0,0045 | 0,011 |

Para bajar el error al 99 % hasta 0,01 M hacen falta unos 20 200 escenarios; hasta 0,001 M, unos dos millones: **diez veces menos error cuesta cien veces más escenarios**. Al 99,9 % el error es 2,5 veces mayor, porque la densidad en el cuantil es mucho más pequeña. La misma fórmula dice cuán inexacto es el VaR **histórico** de 500 días, con $f$ estimada en la historia. El error de **modelo**, en cambio, no baja con $n$. Más sobre análisis de resultados en [Simulación](https://aaramirez.github.io/mate-simulacion/08-analisis-de-resultados.html).

## Reducción de varianza para la cola: muestreo de importancia y variables de control con la aproximación delta-gamma

Casi todos los escenarios de Monte Carlo caen lejos de la cola: al 99 % solo 1 de cada 100 cuenta. La [reducción de varianza](https://aaramirez.github.io/mate-simulacion/09-reduccion-de-varianza.html) saca más información de cada escenario. Se trabaja sobre $p(x)=P(L>x)$, porque el error del cuantil es el error de $p$ dividido por $f(x)$.

El **muestreo de importancia** (*importance sampling*) sortea $\mathbf Z$ con la media desplazada a $\theta$, donde las pérdidas grandes son frecuentes, y corrige cada escenario con un peso.

> **Laboratorio interactivo: Muestreo de importancia: desplaza la distribución de muestreo hacia la cola y mira cuántos escenarios menos hacen falta para el mismo error**
>
> Arranca sin desplazar (Monte Carlo corriente). Apuesta: en el mejor desplazamiento, ¿cuántas veces menos escenarios hacen falta? Después activa la variable de control.
>
> La media de los factores se corre en la dirección que más hace perder a la mesa. Cada escenario de la cola entra con su peso.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-lab-6

**Proposición 4.11** (muestreo de importancia con media desplazada). Sean $\mathbf Z\sim N(0,I_d)$, $\mathbf Y\sim N(\theta,I_d)$ y $w(\mathbf y)=\exp(-\theta^\top\mathbf y+\tfrac12|\theta|^2)$. Para toda $g$ integrable, $E[g(\mathbf Z)]=E[g(\mathbf Y)\,w(\mathbf Y)]$. Además, si $g=1_{\{u^\top\mathbf z>c\}}$ con $|u|=1$ y $\theta=m\,u$,

$$
E\bigl[g(\mathbf Y)w(\mathbf Y)^2\bigr]=e^{m^2}\,\Phi(-c-m).\tag{4.6}
$$

**Demostración · [Proposición 4.11](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-is).** La densidad de $\mathbf Y$ es $\varphi_\theta(\mathbf y)=(2\pi)^{-d/2}e^{-|\mathbf y-\theta|^2/2}$ y $\varphi_0(\mathbf y)/\varphi_\theta(\mathbf y)=\exp(-\theta^\top\mathbf y+|\theta|^2/2)=w(\mathbf y)$; entonces $E[g(\mathbf Y)w(\mathbf Y)]=\int g\,w\,\varphi_\theta=\int g\,\varphi_0=E[g(\mathbf Z)]$. Para el segundo momento, $\int g\,w^2\varphi_\theta=\int g\,w\,\varphi_0$, y $w(\mathbf y)\varphi_0(\mathbf y)=(2\pi)^{-d/2}e^{|\theta|^2}e^{-|\mathbf y+\theta|^2/2}$, es decir, $e^{|\theta|^2}$ veces la densidad de $N(-\theta,I_d)$. Su probabilidad de $\{u^\top\mathbf y>c\}$ es la de $N(-m,1)>c$, o sea $\Phi(-c-m)$.

∎

El estimador sigue siendo **insesgado** para cualquier $\theta$; lo que cambia es la varianza, $E[gw^2]-p^2$. Para una pérdida lineal, el óptimo queda cerca de $m=c$: la media de muestreo se pone **en el umbral**. Para la mesa se toma la dirección de la pérdida delta, $u=-A^\top b/|A^\top b|$, y $m=x/\sigma_\delta$, donde $\sigma_\delta=0{,}3414$ M es la desviación de la pérdida delta. Al 99 %, $m=2{,}46$. La revaluación sigue siendo completa: la linealización solo sirve para **elegir** el desplazamiento.

*Diagrama: **La misma pérdida, muestreada de dos maneras.** Con la media desplazada cerca de la mitad de los escenarios cae en la cola en lugar del 1 %, y cada uno entra con un peso menor que uno.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#04-diagrama-10))

### Variable de control

Una **variable de control** (*control variate*) es otra cantidad, correlacionada con la que se quiere estimar y con media conocida. Aquí, el indicador de que la pérdida **delta-gamma** supera el umbral.

**Proposición 4.12** (coeficiente óptimo de control). Sean $G$ el estimando y $C$ con $E[C]=\mu_C$ conocida. Para $\hat p_\beta=\overline G-\beta(\overline C-\mu_C)$, $E[\hat p_\beta]=E[G]$ y la varianza es mínima con $\beta^*=\operatorname{Cov}(G,C)/\operatorname{Var}(C)$, donde vale $\operatorname{Var}(G)(1-\rho^2)/n$.

**Demostración · [Proposición 4.12](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-control).** Como $E[\overline C]=\mu_C$, el término añadido tiene media cero. $n\operatorname{Var}(\hat p_\beta)=\operatorname{Var}(G)-2\beta\operatorname{Cov}(G,C)+\beta^2\operatorname{Var}(C)$, una parábola convexa en $\beta$ con mínimo en $\beta^*$. Al sustituirlo queda $\operatorname{Var}(G)-\operatorname{Cov}^2/\operatorname{Var}(C)=\operatorname{Var}(G)(1-\rho^2)$.

∎

Para usarlo hace falta $\mu_C=P(L^{\delta\gamma}>x)$. La pérdida delta-gamma no tiene un cuantil cerrado, pero es barata: no necesita revaluar. Aquí se obtiene con cuatro millones de escenarios (1,169 % al 99 %); también se puede invertir su transformada ([formas cuadráticas](https://aaramirez.github.io/mate-probabilidad/16-formas-cuadraticas.html)). Cuántos escenarios menos hacen falta, respecto de Monte Carlo sin ayudas:

| técnica | umbral 99 % | umbral 99,9 % |
|---|---|---|
| control lineal (delta, media exacta) | 3,3 | 2,0 |
| control delta-gamma | 6,7 | 3,7 |
| muestreo de importancia | 36 | 240 |
| importancia y control delta-gamma | 104 | 383 |

La importancia gana más cuanto más rara es la cola; el control, al revés, porque el indicador delta-gamma se parece cada vez menos al verdadero (correlación 0,92 al 99 % y 0,85 al 99,9 %). Combinados, superan a cada técnica por separado en ambos niveles.

> **En la práctica.** Los bancos calculan el VaR de mercado cada noche, por lo general con simulación histórica o Monte Carlo. El estándar de riesgo de mercado del Comité de Basilea, conocido como **FRTB** (*Fundamental Review of the Trading Book*), mide con *expected shortfall* (**ES**, el promedio de la cola) al 97,5 % y calibra a un periodo de tensión ([documento d457](https://www.bis.org/bcbs/publ/d457.htm)). En Python, `numpy` y `scipy` bastan para los tres métodos, y `arch` ofrece el pronóstico por [*bootstrap*](https://arch.readthedocs.io/en/latest/univariate/forecasting.html). El [Open Source Risk Engine](https://www.opensourcerisk.org/) es un motor libre construido sobre QuantLib.

## Ejercicios

**Ejercicio 4.1** ★☆☆. Con 750 días y $\alpha=0{,}99$, ¿qué posición ocupa el VaR histórico de la convención del curso? ¿Cuántas pérdidas quedan por encima?

**Pista.** $k=\lfloor750\cdot0{,}01\rfloor$.

**Solución.** $k=\lfloor7{,}5\rfloor=7$: la 7.ª mayor, con 6 pérdidas estrictamente mayores si no hay empates.

**Ejercicio 4.2** ★☆☆. Con $\lambda=0{,}98$ y una ventana muy larga, calcula la vida media y el número efectivo de días.

**Pista.** Usa [Proposición 4.6](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-nef).

**Solución.** Vida media $\ln0{,}5/\ln0{,}98=34{,}3$ días; $n_{\text{ef}}\approx(1+0{,}98)/(1-0{,}98)=99$.

**Ejercicio 4.3** ★★☆. Un día de hace un año el fondo cayó 2 % cuando su volatilidad diaria era 1 %. Hoy es 2,5 %. ¿Qué cambio entra en el VaR filtrado? Si el día que hoy se pronostica tiene volatilidad igual a la de aquel día, ¿qué pasa?

**Pista.** Ecuación [(4.3)](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#eq:rf04-hw).

**Solución.** $-2\,\%\cdot2{,}5/1=-5\,\%$. Si las volatilidades coinciden, el factor es 1 y el cambio entra sin modificación.

**Ejercicio 4.4** ★★☆. Demuestra que si las volatilidades son constantes en el tiempo, la simulación filtrada y la simple dan el mismo VaR, sea cual sea la función de pérdida.

**Pista.** ¿Cuánto vale $D_{t+1}D_s^{-1}$?

**Solución.** Si $D_s=D$ para todo $s$, $D_{t+1}D_s^{-1}=I$ y $\tilde{\mathbf X}_s=\mathbf X_s$. Los escenarios son los mismos, por lo que las pérdidas y su cuantil coinciden.

**Ejercicio 4.5** ★★☆. ¿Cuántos escenarios hacen falta para un error estándar de 0,005 M en el VaR al 99 % de la mesa? Usa $\operatorname{se}=0{,}045$ con 1 000.

**Pista.** El error va como $1/\sqrt n$.

**Solución.** $n=1\,000\,(0{,}045/0{,}005)^2=81\,000$.

**Ejercicio 4.6** ★★★. ¿Cuál es el menor $n$ para que exista extremo superior (finito) del intervalo de [Proposición 4.3](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#rf04-intervalo) con probabilidad de fallo por ese lado de 2,5 %, al 99 % y al 99,9 %?

**Pista.** El extremo superior es $L_{[a]}$ con $a\ge1$: falla si $N=0$.

**Solución.** Se necesita $P(N=0)=\alpha^n\le0{,}025$, es decir, $n\ge\ln0{,}025/\ln\alpha$. Al 99 %: $367{,}04$, así que $n=368$. Al 99,9 %: $3\,687{,}0$, así que $n=3\,688$.

**Ejercicio 4.7** ★★★. Demuestra que en [(4.6)](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html#eq:rf04-is), para $c>0$, el segundo momento es menor con $m=c$ que sin desplazar, y que el factor de mejora, $p(1-p)$ dividido por $E[gw^2]-p^2$, crece sin límite cuando $c\to\infty$.

**Pista.** Con $m=c$, $E[gw^2]=e^{c^2}\Phi(-2c)$. Usa $\Phi(-x)\approx\varphi(x)/x$.

**Solución.** Sin desplazar, $E[gw^2]=p=\Phi(-c)$. Con $m=c$, $e^{c^2}\Phi(-2c)=E[g(\mathbf Z)e^{-c\,u^\top\mathbf Z+c^2/2}]$, y en el suceso $u^\top\mathbf Z>c$ el peso es menor que $e^{-c^2/2}<1$, así que es menor que $p$. Asintóticamente, $E[gw^2]\approx e^{c^2}\varphi(2c)/(2c)=e^{-c^2}/(2c\sqrt{2\pi})$ y $p\approx e^{-c^2/2}/(c\sqrt{2\pi})$. Entonces $p^2\approx e^{-c^2}/(2\pi c^2)$ es menor que $E[gw^2]$ por un factor del orden de $c$, y $p(1-p)/E[gw^2]\approx 2e^{c^2/2}\to\infty$.

## Con la IA

### Prompt para la IA: Audita mi simulación histórica

```
Te describo cómo calculo un VaR (ventana, convención de cuantil, ponderación, modelo de volatilidad, horizonte, revaluación). Hazme preguntas de a una para encontrar el supuesto más débil, y propón una prueba concreta con datos para comprobarlo. No inventes cifras.
```

## La idea clave

La simulación histórica no supone normalidad, pero supone algo más fuerte: que la ventana elegida representa al mañana. La ponderación BRW y el reescalado de Hull y White son formas de hacer que la ventana se parezca más al día de hoy, una cambiando los pesos y otra los tamaños. Monte Carlo cambia ese supuesto por el del modelo: gana escenarios y pierde la garantía de que ocurrieron. En todos los casos la cifra lleva un error, que se mide con estadísticos de orden o con $\sqrt{\alpha(1-\alpha)}/(f(q)\sqrt n)$ y que la reducción de varianza achica en la cola.

*La simulación histórica no supone normalidad, pero supone algo más fuerte: que la ventana elegida representa al mañana.*

## Pruébate

### Pruébate

- **¿Qué es el VaR histórico de 500 días al 99 % en este curso?**
  Respuesta: La quinta mayor de las 500 pérdidas de la cartera de hoy.
- **¿Por qué una pérdida enorme no multiplica el VaR?**
  Respuesta: El cuantil solo cuenta cuántas pérdidas superan el umbral; un día lo mueve a lo sumo un puesto.
- **¿Qué se ajusta con la ponderación por antigüedad y qué con la filtrada?**
  Respuesta: La primera cambia el peso de cada día; la segunda, el tamaño de su cambio.
- **¿Cómo baja el error de Monte Carlo en un cuantil?**
  Respuesta: Como $1/\sqrt n$.
- **¿Qué hace el muestreo de importancia y qué garantiza el peso?**
  Respuesta: Muestrea donde está la cola; el peso mantiene el estimador insesgado.
- **¿Qué no arregla ninguna simulación?**
  Respuesta: Un modelo equivocado o una ventana que no representa al mañana.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el estimador de Harrell-Davis de un cuantil y en qué se diferencia del cuantil empírico?
   Pista: busca «Harrell-Davis quantile estimator».
2. ¿Qué son las secuencias de baja discrepancia (Sobol) y por qué convergen distinto de Monte Carlo?
   Pista: busca «quasi-Monte Carlo Sobol sequence».
3. ¿En qué consiste el muestreo estratificado sobre la aproximación delta-gamma?
   Pista: busca «stratified sampling value at risk».
4. ¿Qué es CAViaR y por qué estima el cuantil sin estimar la distribución?
   Pista: busca «conditional autoregressive value at risk».
5. ¿Qué es la simulación histórica ponderada por correlación y qué añade al reescalado por volatilidad?
   Pista: busca «correlation weighted historical simulation».

## Para saber más

### Para saber más

- [Boudoukh, Richardson y Whitelaw: The Best of Both Worlds](https://pages.stern.nyu.edu/~rwhitela/papers/hybrid%20risk98.pdf) · la ponderación por antigüedad
- [Historia de la simulación histórica filtrada](http://filteredhistoricalsimulation.com/history-of-fhs.php) · sitio de los autores del método, con sus artículos
- [Pritsker: The Hidden Dangers of Historical Simulation](https://www.federalreserve.gov/pubs/feds/2001/200127/200127abs.html) · cuándo y por qué responde tarde
- [Hendricks: Evaluation of Value-at-Risk Models Using Historical Data](https://www.newyorkfed.org/medialibrary/media/research/epr/96v02n1/9604hend.pdf) · comparación empírica de métodos
- [Glasserman, Heidelberger y Shahabuddin: importancia y estratificación para el VaR](https://business.columbia.edu/sites/default/files-efs/pubfiles/1394/Glasserman_importance_sampling_and_strat.pdf) · la versión delta-gamma del muestreo de importancia
- [Comité de Basilea: requisitos mínimos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · el marco que sustituye el VaR por el ES
- [arch: pronósticos](https://arch.readthedocs.io/en/latest/univariate/forecasting.html) · simulación y bootstrap con GARCH en Python

---

# Expected shortfall: estimación, error y horizonte

*Fausto Arismendi, director de riesgos de Banco Ejemplo, ya tiene un VaR de la mesa y pregunta qué pasa cuando se supera. El capítulo responde con el *expected shortfall* al 97,5 %: lo calcula en forma cerrada, lo estima con datos, mide su error, lo reparte entre posiciones, lo alarga a horizontes de liquidez y muestra por qué no se puede comprobar como un VaR.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html.

El material de Matemática está en proceso de curado: puede tener errores.

El VaR al 99 % de la mesa dice cuánto se pierde en el peor día de cada cien, pero nada de lo que ocurre ese día. Dos carteras con el mismo VaR pueden tener colas muy distintas: una pierde poco más cuando se pasa, otra pierde diez veces más. El ***expected shortfall*** (**ES**, déficit esperado) es el promedio de lo que ocurre más allá, y es la medida que el Comité de Basilea adoptó para el riesgo de mercado en su método de modelos internos.

**Observación 5.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio mediano, con 2 000 millones de dólares de activos; montos en millones de dólares (M). **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería: un fondo de acciones de 40 M, 20 M en euros, un bono de 50 M y 0,6 millones de opciones de compra vendidas. La pérdida $L$ es positiva cuando se pierde. Los datos son simulados.

> **Imagínalo así.** Un parte de incendios que solo dijera «en el 99 % de los años el daño no pasó de 100» no sirve para dimensionar la reserva: falta saber si el año que se pasa se quema una casa o el barrio entero. El VaR es el umbral; el ES es el daño medio cuando se cruza.

## El ES como integral del cuantil (la definición y la coherencia están en Teoría del riesgo, cap. 19)

La definición y la demostración de que el ES es **coherente** están en [Teoría del riesgo, cap. 19](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html). Allí el nivel se llama $p$; aquí es $\alpha$. Con $q_u=\operatorname{VaR}_u(L)$ el cuantil de nivel $u$:

**Definición 5.2** (expected shortfall). Para $E|L|<\infty$ y $\alpha\in(0,1)$,

$$
\operatorname{ES}_\alpha(L)=\frac{1}{1-\alpha}\int_\alpha^1 q_u\,du .\tag{5.1}
$$

Es un promedio de cuantiles, todos los de la cola, con el mismo peso. Lo que sigue lo convierte en una esperanza, que es lo que se puede simular.

**Teorema 5.3** (el ES como umbral más exceso medio). Sea $q=q_\alpha$. Entonces

$$
\operatorname{ES}_\alpha(L)=q+\frac{E[(L-q)^+]}{1-\alpha},\tag{5.2}
$$

y, si la distribución de $L$ es continua, $\operatorname{ES}_\alpha=E[L\mid L>q]$. Además, $\operatorname{ES}_\alpha\ge q_\alpha$ y, donde $q_\alpha$ es continuo en $\alpha$,

$$
\frac{d\,\operatorname{ES}_\alpha}{d\alpha}=\frac{\operatorname{ES}_\alpha-q_\alpha}{1-\alpha}\ge0 .\tag{5.3}
$$

**Demostración · [Teorema 5.3](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-integral).** Sea $U$ uniforme en $(0,1)$: la variable $q_U$ tiene la distribución de $L$, así que $E[(L-q)^+]=\int_0^1(q_u-q)^+du$. Como $q_u$ es no decreciente, $(q_u-q)^+=0$ para $u\le\alpha$ y $(q_u-q)^+=q_u-q$ para $u>\alpha$. Luego $E[(L-q)^+]=\int_\alpha^1 q_u\,du-(1-\alpha)q$; al dividir por $1-\alpha$ y sumar $q$ sale [(5.2)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-exceso). Si la distribución es continua, $P(L>q)=1-\alpha$ y $E[(L-q)^+]=(1-\alpha)\,(E[L\mid L>q]-q)$, que da la segunda fórmula. La desigualdad $\operatorname{ES}_\alpha\ge q_\alpha$ es inmediata porque $E[(L-q)^+]\ge0$. Para la derivada, se escribe $(1-\alpha)\operatorname{ES}_\alpha=\int_\alpha^1q_u\,du$ y se deriva: $-\operatorname{ES}_\alpha+(1-\alpha)\operatorname{ES}'_\alpha=-q_\alpha$.

∎

En las 2 000 pérdidas de la mesa (con la posición de hoy), el VaR 97,5 % es 0,690 M y el ES 97,5 % es 1,047 M.

*Diagrama: **El ES es una altura media.** La curva es el cuantil $q_u$ de las pérdidas de la mesa. El VaR es su altura en 0,975; el ES, la altura media de ahí a 1.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-1))

> **Laboratorio interactivo: VaR frente a ES: arrastra la cola de la distribución de pérdidas y mira cómo el VaR casi no se mueve y el ES sí**
>
> La curva es la pérdida delta-normal de la mesa; el punto rojo es un desastre que ocurre con probabilidad pequeña y que se puede arrastrar (el VaR es al 99 % y el ES al 97,5 %: a niveles distintos, uno puede quedar por encima del otro). **Antes de moverlo, apuesta**: si el desastre pasa de 1 a 10 M, ¿cuánto suben el VaR 99 % y el ES 97,5 %? Luego sube su probabilidad por encima del 1 % y mira qué le pasa al VaR.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-1

Con probabilidad 0,5 %, menor que el 1 % que el VaR 99 % deja fuera, el tamaño del desastre no mueve el VaR: agregarlo lo sube de 0,794 a 0,879 M, y allí se queda, esté a 1 o a 10 M. El ES sí ve el tamaño, porque su peso dentro de la cola de 2,5 % es $0{,}005/0{,}025=20\,\%$ y la pérdida entra multiplicada por ese peso. Cuando la probabilidad pasa del 1 %, el VaR salta de golpe hasta el desastre.

## Fórmulas cerradas del ES normal, t y delta-normal

Para algunas distribuciones la integral [(5.1)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-es) se calcula a mano.

**Teorema 5.4** (ES normal, t y delta-normal). Sea $\phi$ y $\Phi$ la densidad y la distribución normal estándar y $z_\alpha=\Phi^{-1}(\alpha)$.

1. Si $L\sim N(\mu,\sigma^2)$, $\operatorname{ES}_\alpha=\mu+\sigma\,\dfrac{\phi(z_\alpha)}{1-\alpha}$.
2. Si $T$ es $t$ de Student con $\nu>1$ grados, densidad $f_\nu$ y $t_\alpha$ su cuantil, $\operatorname{ES}_\alpha(T)=\dfrac{f_\nu(t_\alpha)}{1-\alpha}\cdot\dfrac{\nu+t_\alpha^2}{\nu-1}$. Para una pérdida de media $\mu$ y desviación $\sigma$ con $\nu>2$, se multiplica por $\sigma\sqrt{(\nu-2)/\nu}$ y se suma $\mu$.
3. Delta-normal: si $L=-b^\top\mathbf X$ con $\mathbf X\sim N(0,\Sigma)$, $\operatorname{ES}_\alpha=\dfrac{\phi(z_\alpha)}{1-\alpha}\sqrt{b^\top\Sigma b}$.

**Demostración · [Teorema 5.4](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cerradas).** (1) Basta $\mu=0,\sigma=1$, pues el ES es invariante por traslación y homogéneo. La distribución es continua, así que $\operatorname{ES}=\frac1{1-\alpha}\int_{z_\alpha}^\infty x\phi(x)\,dx$. Como $\phi'(x)=-x\phi(x)$, la integral es $\phi(z_\alpha)$.

(2) Sea $g(x)=-\frac{\nu+x^2}{\nu-1}f_\nu(x)$. Como $f_\nu(x)=c\,(1+x^2/\nu)^{-(\nu+1)/2}$, se tiene $f'_\nu(x)=-\frac{(\nu+1)x}{\nu+x^2}f_\nu(x)$, y entonces $g'(x)=-\frac{2x-(\nu+1)x}{\nu-1}f_\nu(x)=x f_\nu(x)$. Además $g(x)\to0$ cuando $x\to\infty$ porque $(\nu+x^2)f_\nu(x)$ decae como $x^{1-\nu}$ y $\nu>1$. Por tanto $\int_{t_\alpha}^\infty x f_\nu(x)\,dx=-g(t_\alpha)$, que es la fórmula. La $t$ con varianza uno es $T\sqrt{(\nu-2)/\nu}$, de donde sale el factor.

(3) $-b^\top\mathbf X$ es normal de media cero y varianza $b^\top\Sigma b$: se aplica (1).

∎

Para la mesa, $\sigma_L=\sqrt{b^\top\Sigma b}=0{,}3414$ M, de modo que

$$
\operatorname{ES}_{0{,}975}=2{,}3378\cdot0{,}3414=0{,}798,\qquad\operatorname{ES}_{0{,}99}=2{,}6652\cdot0{,}3414=0{,}910 .
$$

El primero casi iguala el VaR 99 % (0,794 M): $2{,}3378$ frente a $2{,}3263$. Con carteras casi normales, pasar del VaR 99 % al ES 97,5 % que adoptó Basilea casi no cambia la cifra.

> **Laboratorio interactivo: Normal frente a t: mueve los grados de libertad y mira la razón ES/VaR, que en la normal es casi fija**
>
> La figura compara las dos distribuciones con la misma varianza, la de la mesa. **Antes de bajar ν, apuesta**: con ν = 3 y nivel 99 %, ¿el ES es 1,2, 1,5 o 2 veces el VaR? Compruébalo y mueve después el nivel.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-2

| al mismo 99 % | $\nu=3$ | $\nu=4$ | $\nu=6$ | $\nu=10$ | normal |
|---|---|---|---|---|---|
| ES / VaR | 1,542 | 1,393 | 1,283 | 1,217 | 1,146 |
| ES 97,5 % / VaR 99 % | 1,110 | 1,066 | 1,036 | 1,020 | 1,005 |

La segunda fila es la que importa para el capital: con colas de $t_4$, el ES 97,5 % pide un 6,6 % más que el VaR 99 %; con normales, un 0,5 % más.

**Proposición 5.5** (a qué tiende la razón). Cuando $\alpha\to1$, $\operatorname{ES}_\alpha/\operatorname{VaR}_\alpha\to1$ para la normal y $\to\nu/(\nu-1)$ para la $t_\nu$ con $\nu>1$.

**Demostración · [Proposición 5.5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-limite).** Para la normal, por [Teorema 5.4](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cerradas) la razón es $\phi(z)/((1-\Phi(z))\,z)$ con $z=z_\alpha\to\infty$; la regla de L'Hôpital aplicada a $1-\Phi(z)$ entre $\phi(z)/z$ da $(1-\Phi(z))\sim\phi(z)/z$, así que la razón tiende a 1. Para la $t$, con $t=t_\alpha\to\infty$, se compara $1-F_\nu(t)$ con $t f_\nu(t)/\nu$. La derivada del primero es $-f_\nu$; la del segundo, $(f_\nu+tf'_\nu)/\nu=f_\nu\,(1+tf'_\nu/f_\nu)/\nu$, y $tf'_\nu/f_\nu=-\frac{(\nu+1)t^2}{\nu+t^2}\to-(\nu+1)$. El cociente de derivadas, $-f_\nu\big/\bigl[f_\nu(1+tf'_\nu/f_\nu)/\nu\bigr]$, tiende a $-\nu/(-\nu)=1$, de modo que $1-\alpha=1-F_\nu(t)\sim tf_\nu(t)/\nu$. Sustituyendo en la razón, $\frac{f_\nu(t)(\nu+t^2)}{(1-\alpha)(\nu-1)t}\sim\frac{\nu(\nu+t^2)}{(\nu-1)t^2}\to\frac{\nu}{\nu-1}$.

∎

*Diagrama: **La razón ES/VaR según el nivel.** Las líneas punteadas son los límites $\nu/(\nu-1)$. La normal baja hacia 1; las $t$ no.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-2))

## Estimadores empíricos del ES y su varianza asintótica, comparada con la del VaR

Con $n$ pérdidas, el curso estima el VaR con la que ocupa el lugar $k=\lfloor n(1-\alpha)\rfloor$ de mayor a menor. El **estimador empírico del ES** es el promedio de esas $k$ mayores:

$$
\widehat{\operatorname{ES}}_\alpha=\frac1k\sum_{i=1}^{k}L_{[i]},\qquad L_{[1]}\ge L_{[2]}\ge\dots\tag{5.4}
$$

Si $n(1-\alpha)$ no es entero, la integral exacta del cuantil empírico añade una fracción de la siguiente observación. Con 500 días y $\alpha=0{,}975$, $n(1-\alpha)=12{,}5$: el promedio de las 12 mayores es 1,409 M y la integral exacta, 1,379 M. El curso usa las $k$ mayores, así que las cifras coinciden con las del [cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html). Con ventanas de 250, 500, 1 000 y 2 000 días el ES 97,5 % es 0,911, 1,409, 1,122 y 1,047 M.

*Diagrama: **Dónde mira cada estimador.** El VaR usa una sola observación; el ES reparte el peso en las $k$ mayores.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-3))

¿Cuál se equivoca más? Para saberlo se necesita la varianza del estimador con muchas observaciones. La del cuantil es un resultado de [estadísticos de orden](https://aaramirez.github.io/mate-inferencia/10-estadisticos-de-orden-y-distribucion-empirica.html), que aquí se cita: si $L$ tiene densidad $f$ positiva en $q$,

$$
\sqrt n\,(\hat q-q)\to N\!\left(0,\ \frac{\alpha(1-\alpha)}{f(q)^2}\right).\tag{5.5}
$$

**Teorema 5.6** (varianza asintótica del ES empírico). Sean las pérdidas independientes, con distribución continua, $E[L^2]<\infty$, $f(q)>0$ y $\hat q$ el cuantil empírico. El estimador $\widehat{\operatorname{ES}}=\hat q+\frac{1}{n(1-\alpha)}\sum(L_i-\hat q)^+$ cumple

$$
\sqrt n\,\bigl(\widehat{\operatorname{ES}}-\operatorname{ES}\bigr)\to N\!\left(0,\ \frac{\operatorname{Var}\bigl[(L-q)^+\bigr]}{(1-\alpha)^2}\right),\qquad\frac{\operatorname{Var}[(L-q)^+]}{(1-\alpha)^2}=\frac{v+\alpha\,m^2}{1-\alpha},\tag{5.6}
$$

con $v=\operatorname{Var}(L\mid L>q)$ y $m=\operatorname{ES}-q$.

**Demostración · [Teorema 5.6](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-asintotica).** Sea $F_n$ la distribución empírica y $G_n(c)=c+\frac1{n(1-\alpha)}\sum(L_i-c)^+$, así que $\widehat{\operatorname{ES}}=G_n(\hat q)$. Salvo en los puntos observados, $G_n'(c)=1-\frac{1-F_n(c)}{1-\alpha}=\frac{F_n(c)-\alpha}{1-\alpha}$ y $G_n$ es continua, luego $G_n(\hat q)-G_n(q)=\int_q^{\hat q}\frac{F_n(t)-\alpha}{1-\alpha}dt$. Como $F_n$ es monótona, $|F_n(t)-\alpha|$ entre $q$ y $\hat q$ no supera $\max\{|F_n(q)-\alpha|,\ |F_n(\hat q)-\alpha|\}$. El primero es $O_p(n^{-1/2})$ por el teorema central del límite binomial; el segundo, como mucho $1/n$ por la continuidad (sin empates). Además $|\hat q-q|=O_p(n^{-1/2})$ por [(5.5)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-avar-var). Así la integral es $O_p(1/n)$ y

$$
\widehat{\operatorname{ES}}=q+\frac{1}{n(1-\alpha)}\sum(L_i-q)^++o_p(n^{-1/2}).
$$

El promedio es de variables independientes, idénticamente distribuidas, de media $E[(L-q)^+]=(1-\alpha)m$ por [Teorema 5.3](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-integral) y varianza finita: el teorema central del límite da la primera fórmula. Para la segunda, $E[((L-q)^+)^2]=(1-\alpha)(v+m^2)$, y restando $(1-\alpha)^2m^2$ queda $(1-\alpha)(v+\alpha m^2)$.

∎

El término $\operatorname{Var}(L\mid L>q)$ crece con las colas pesadas, y deja de existir si la cola no tiene segundo momento.

> **Laboratorio interactivo: Error del estimador: repite con semilla la estimación del VaR al 99 % y del ES al 97,5 % y compara la dispersión de los dos**
>
> Cada clic toma 1 000 muestras, estima las dos medidas en cada una y dibuja los cocientes con su valor verdadero. **Antes de pulsar, apuesta** cuál de las dos se dispersa más en proporción a su valor. Prueba varias distribuciones antes de decidir.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-3

Los errores relativos con 500 días, por las fórmulas de arriba, son estos.

| error estándar ÷ valor | normal | $t_{10}$ | $t_6$ | $t_4$ | $t_3$ |
|---|---|---|---|---|---|
| VaR 99 % | 7,2 % | 9,4 % | 11,2 % | 13,7 % | 16,5 % |
| ES 97,5 % | 6,1 % | 8,5 % | 10,6 % | 14,4 % | 20,3 % |
| ES 99 % | 7,7 % | 11,5 % | 15,1 % | 21,4 % | 31,0 % |

Al mismo nivel (99 %), el ES tiene más error que el VaR, mucho más con colas pesadas; y el ES 97,5 % es más preciso que el VaR 99 % solo si la cola es ligera. Comparar un ES 97,5 % con un VaR 99 % no es comparar «el mismo» punto: el ES usa 2,5 % de las observaciones y el VaR depende de la densidad en un punto del 1 %. Con la normal, 4 000 muestras simuladas de 500 días confirman las fórmulas: 7,4 % y 6,2 %.

*Diagrama: **Error relativo por distribución.** El orden entre los dos estimadores se invierte al engrosar la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-4))

En la serie de la mesa, el error estándar asintótico del ES 97,5 % con 2 000 días es 0,107 M, un 10 % de 1,047. Con una sola serie no hay que suponer una distribución: basta el [*bootstrap*](https://aaramirez.github.io/mate-inferencia/12-remuestreo.html).

## El ES con la cola de Pareto generalizada (los excesos sobre un umbral están en Teoría del riesgo, cap. 16)

El ES empírico al 99,9 % con 2 000 días es el promedio de dos observaciones. Para extrapolar se modela la cola: por el teorema de Pickands, Balkema y de Haan ([Teoría del riesgo, cap. 16](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html)), los **excesos** sobre un umbral alto $u$ se parecen a una **Pareto generalizada** (**GPD**, *generalized Pareto distribution*) con índice de cola $\xi$ y escala $\beta$.

**Proposición 5.7** (VaR y ES de la cola de Pareto). Si $P(L-u>y\mid L>u)=(1+\xi y/\beta)^{-1/\xi}$ y $p_u=P(L>u)$, entonces para $1-\alpha<p_u$, $\xi\ne0$ y $\xi<1$,

$$
q_\alpha=u+\frac{\beta}{\xi}\left[\left(\frac{p_u}{1-\alpha}\right)^{\xi}-1\right],\qquad\operatorname{ES}_\alpha=\frac{q_\alpha+\beta-\xi u}{1-\xi}.\tag{5.7}
$$

**Demostración · [Proposición 5.7](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-gpd).** Para $x>u$, $P(L>x)=p_u\,(1+\xi(x-u)/\beta)^{-1/\xi}$. Igualar a $1-\alpha$ y despejar da $q_\alpha$. Sea $\beta_q=\beta+\xi(q_\alpha-u)$. Por la estabilidad del umbral, $P(L>q_\alpha+y)/P(L>q_\alpha)=\bigl(\tfrac{1+\xi(q_\alpha+y-u)/\beta}{1+\xi(q_\alpha-u)/\beta}\bigr)^{-1/\xi}=(1+\xi y/\beta_q)^{-1/\xi}$: el exceso sobre $q_\alpha$ es GPD$(\xi,\beta_q)$. Para $\xi<1$, su media es $\int_0^\infty(1+\xi y/\beta_q)^{-1/\xi}dy=\beta_q/(1-\xi)$. La distribución de $L$ es continua en la cola, así que $\operatorname{ES}_\alpha=q_\alpha+\beta_q/(1-\xi)=(q_\alpha+\beta-\xi u)/(1-\xi)$.

∎

Si $\xi\ge1$, el promedio de la cola diverge y el ES no existe.

*Diagrama: **Del dato al ES con cola de Pareto.** Elegir el umbral es la decisión que más pesa.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-5))

En las 2 000 pérdidas de la mesa, con el umbral en el cuantil 95 % ($u=0{,}527$, 100 excesos), la máxima verosimilitud (`scipy.stats.genpareto`, con su parámetro `c` igual a $\xi$) da $\xi=0{,}297$ y $\beta=0{,}201$.

| nivel | VaR de Pareto | ES de Pareto | ES empírico (pérdidas usadas) |
|---|---|---|---|
| 97,5 % | 0,682 | 1,033 | 1,047 (50) |
| 99 % | 0,942 | 1,403 | 1,421 (20) |
| 99,9 % | 2,014 | 2,930 | 4,044 (2) |

*Diagrama: **La cola observada y la ajustada.** Coinciden en la zona con datos; más allá, la curva extrapola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-6))

> **Laboratorio interactivo: Cola de Pareto: mueve el umbral y el índice de cola y mira el ES extrapolado frente al empírico**
>
> El laboratorio ajusta la escala $\beta$ para el $\xi$ que elijas. **Antes de moverlo, apuesta** qué hace el ES al 99,9 % si $\xi$ pasa de 0,30 a 0,60. Después mueve el umbral y mira cuánto cambia el ajuste.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-4

### Práctica (en la terminal): El ES al 97,5 % de la mesa, empírico y con Pareto, con intervalos *bootstrap*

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

1. Guarda este programa como `es_pareto.py`.

```
"""Cap. 5: ES de la mesa, empírico y con Pareto generalizada, con intervalos bootstrap."""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

import rf

UMBRAL, B = 0.95, 1000

def es_empirico(x, alfa):
    k = int(np.floor(len(x) * (1 - alfa) + 1e-9))        # las k mayores pérdidas
    return np.sort(x)[-k:].mean()

def es_pareto(x, alfa):
    u = np.quantile(x, UMBRAL)
    excesos = x[x > u] - u
    xi, _, beta = stats.genpareto.fit(excesos, floc=0)
    cola = len(excesos) / len(x)                          # P(L > u)
    var = u + beta / xi * ((cola / (1 - alfa)) ** xi - 1)
    es = (var + beta - xi * u) / (1 - xi) if xi < 1 else np.inf   # con xi >= 1 no hay ES
    return es, xi

perdidas = rf.perdida_mesa(rf.mercado()[rf.FACTORES].to_numpy())
rng = np.random.default_rng(2026)
for n, alfa in ((2000, 0.975), (500, 0.975), (2000, 0.999)):
    x = perdidas[-n:]
    muestras = rng.choice(x, size=(B, n), replace=True)
    emp = np.array([es_empirico(m, alfa) for m in muestras])
    ajustes = np.array([es_pareto(m, alfa) for m in muestras])
    par, xis = ajustes[:, 0], ajustes[:, 1]
    print(f"--- últimos {n} días, nivel {alfa}")
    for nombre, centro, replicas in (("empírico", es_empirico(x, alfa), emp), ("Pareto  ", es_pareto(x, alfa)[0], par)):
        bajo, alto = np.percentile(replicas, [2.5, 97.5], method="nearest")
        print(f"ES {nombre}: {centro:.3f} M   intervalo 95 %: {bajo:.3f} a {alto:.3f}   ancho {alto - bajo:.3f}")
    bajo, alto = np.percentile(xis, [2.5, 97.5])
    print(f"xi ajustado: {es_pareto(x, alfa)[1]:.3f}   (95 % de las réplicas entre {bajo:.2f} y {alto:.2f})")
    print(f"réplicas sin ES (xi >= 1): {np.mean(np.isinf(par)):.1%}")
    if (n, alfa) == (2000, 0.975):
        plt.hist(emp, bins=40, alpha=0.6, label="empírico")
        plt.hist(par, bins=40, alpha=0.6, label="Pareto generalizada")
        plt.xlabel("ES 97,5 % (M)")
        plt.ylabel("réplicas bootstrap")
        plt.legend()
        plt.savefig("es_bootstrap.png", dpi=120)
plt.show()
```

2. Córrelo (tarda alrededor de un minuto).

```
# Windows
python es_pareto.py

# macOS y Linux
python3 es_pareto.py
```

**Qué observar:** con 2 000 días al 97,5 % los dos intervalos son casi iguales (anchos 0,432 el empírico y 0,447 el de Pareto): donde hay datos, modelar la cola no afina. Con 500 días, $\xi$ se estima tan mal que un 11,8 % de las réplicas no tiene ES y el intervalo de Pareto no se cierra. Al 99,9 % el empírico parece más estrecho (3,66 contra 5,19), pero ninguna réplica puede pasar de la mayor pérdida observada: estrecho no quiere decir correcto. El histograma queda en `es_bootstrap.png`.

## Contribuciones al ES y su estimación por simulación

Si la pérdida es una suma $L=\sum_iL_i$ (por posición o por negocio), Nieves quiere saber cuánto del ES viene de cada parte. La **contribución al ES** (*ES contribution*) de la parte $i$ es su pérdida promedio en los días de cola.

**Definición 5.8** (contribución al ES). Para $L$ con distribución continua y $q=q_\alpha(L)$,

$$
\operatorname{ES}_\alpha^{(i)}=E[L_i\mid L>q].\tag{5.8}
$$

**Teorema 5.9** (las contribuciones suman, y en el caso normal son proporcionales a la covarianza). (a) $\sum_i\operatorname{ES}_\alpha^{(i)}=\operatorname{ES}_\alpha(L)$. (b) Si $(L_1,\dots,L_d)$ es normal de media cero, $\operatorname{ES}_\alpha^{(i)}=\dfrac{\operatorname{Cov}(L_i,L)}{\operatorname{Var}(L)}\operatorname{ES}_\alpha(L)$.

**Demostración · [Teorema 5.9](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-contrib-normal).** (a) Linealidad de la esperanza condicionada: $\sum_iE[L_i\mid L>q]=E[L\mid L>q]=\operatorname{ES}_\alpha$. (b) Sea $\beta_i=\operatorname{Cov}(L_i,L)/\operatorname{Var}(L)$ y $e_i=L_i-\beta_iL$. Entonces $\operatorname{Cov}(e_i,L)=0$, y como $(e_i,L)$ es conjuntamente normal, $e_i$ es independiente de $L$. Por eso $E[L_i\mid L>q]=\beta_i E[L\mid L>q]+E[e_i]=\beta_i\operatorname{ES}_\alpha$.

∎

Para el delta-normal de la mesa, por factor, $\operatorname{ES}^{(i)}=b_i(\Sigma b)_i\,\phi(z_\alpha)/((1-\alpha)\sigma_L)$: 0,445 acciones, 0,158 divisa, 0,043 tasa y 0,152 volatilidad, que suman 0,798. Cada factor por separado daría 0,524, 0,281, 0,312 y 0,211 (suman 1,329): la diversificación la ve la contribución, no el ES aislado. Que estas contribuciones sean las derivadas del ES respecto del tamaño de cada posición es el principio de Euler del [cap. 17](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html).

**Con simulación** no hace falta normalidad: se revalúa completa la cartera en muchos escenarios, se toman los de pérdida total mayor y se promedia cada posición en ellos. Con un millón de escenarios normales, la mesa tiene ES 97,5 % de 0,845 M, con estas contribuciones:

| posición | acciones | divisa | bono | opciones vendidas | total |
|---|---|---|---|---|---|
| un millón de escenarios normales | 1,012 | 0,151 | 0,032 | −0,351 | 0,845 |
| 2 000 días observados | 1,223 | 0,199 | 0,033 | −0,408 | 1,047 |

Las opciones vendidas **restan** riesgo: los días de cola son sobre todo de caída de las acciones, y entonces las opciones de compra pierden valor, lo que favorece a quien las vendió. Visto por factor, la volatilidad suma riesgo; visto por posición, las opciones lo restan. No se contradicen: responden preguntas distintas.

*Diagrama: **Quién pone cuánto en la cola.** Arriba por posición, abajo por factor. Una contribución puede ser negativa.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-7))

El error de estimación baja como $1/\sqrt n$. Con 10 000 escenarios, repetidos 400 veces, las contribuciones tienen desviaciones de 0,020, 0,007, 0,009 y 0,008 M. Son promedios de solo 250 escenarios de cola, así que, cuando una posición es pequeña, el error puede ser mayor que ella. La [reducción de varianza](https://aaramirez.github.io/mate-simulacion/09-reduccion-de-varianza.html) es el remedio habitual.

## Horizontes de liquidez: el ES escalado por grupos de factores y calibrado a un período de estrés

Diez días no bastan para cerrar todas las posiciones: unas se venden rápido y otras no. El **horizonte de liquidez** (*liquidity horizon*) es el tiempo que se supone necesario para salir de la exposición a un factor. El **FRTB** (*Fundamental Review of the Trading Book*, la revisión del libro de negociación) del Comité de Basilea parte del ES 97,5 % a 10 días y agrega, en cascada, los factores de horizonte más largo (en el capítulo 33 de las normas de riesgo de mercado de Basilea, sobre modelos internos, conocido como [**MAR33** (*market risk*, riesgo de mercado)](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/33/inforce/2023-01-01/published/2020-06-05)).

Sean $LH_1=10<LH_2<\dots$ los horizontes y $Q_j$ el conjunto de factores con horizonte de al menos $LH_j$. Sea $\operatorname{ES}(Q_j)$ el ES a 10 días moviendo solo esos factores, con los demás quietos. Entonces

$$
\operatorname{ES}^{LH}=\sqrt{\sum_{j}\left[\operatorname{ES}(Q_j)\sqrt{\frac{LH_j-LH_{j-1}}{10}}\right]^2},\qquad LH_0=0 .\tag{5.9}
$$

**Proposición 5.10** (cuándo la cascada es exacta). Supongamos que la pérdida es lineal en los factores, que sus cambios en periodos disjuntos son normales, independientes, de media cero y misma covarianza, y que la exposición a un factor de horizonte $LH$ se cierra justo en $LH$. Entonces [(5.9)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-cascada) es el ES exacto de la pérdida total.

**Demostración · [Proposición 5.10](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cascada).** Entre $LH_{j-1}$ y $LH_j$ solo siguen abiertos los factores de $Q_j$. La pérdida de ese tramo, de duración $(LH_j-LH_{j-1})/10$ períodos de 10 días, es normal de media cero y desviación $\sigma(Q_j)\sqrt{(LH_j-LH_{j-1})/10}$, donde $\sigma(Q_j)$ es la desviación a 10 días moviendo solo $Q_j$. Los tramos son independientes, así que la varianza total es la suma de las de cada tramo. El ES de una normal de media cero es $k\sigma$, con $k=\phi(z_\alpha)/(1-\alpha)$ ([Teorema 5.4](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-cerradas)), y $\operatorname{ES}(Q_j)=k\,\sigma(Q_j)$. Multiplicar por $k$ la raíz de la suma de varianzas da [(5.9)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-cascada).

∎

Fuera de esos supuestos es una regla del regulador y no una identidad. El curso usa una asignación propia, **distinta de la de la norma**: acciones y tasa 10 días, divisa 20 y volatilidad 60. Los ES base a 10 días del delta-normal son 2,524 M (todos los factores), 1,213 M (divisa y volatilidad) y 0,669 M (volatilidad). El total es 3,103 M.

*Diagrama: **La cascada.** Cada escalón añade solo los factores que aún no se han cerrado, durante el tiempo que les falta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-8))

> **Laboratorio interactivo: Horizontes de liquidez: asigna los factores de la mesa a horizontes de 10, 20 y 60 días y mira cómo se compone el ES total**
>
> Arranca en la asignación del curso (3,103 M). **Antes de probar, apuesta**: si todo se asigna a 60 días excepto la tasa, que se queda en 10, ¿el ES total es menor, igual o mayor que con todo a 60?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-lab-5

**Observación 5.11** (más horizonte no es siempre más ES). Con todos los factores a 10 días el total es 2,524 M, y con todos a 60, 6,182 M. Pero la tasa compensa parte del riesgo de los demás factores (su exposición tiene signo contrario), de modo que sacarla del grupo lento **sube** el ES a 6,295 M. Una cartera cubierta puede ser más arriesgada cuando las coberturas se cierran antes que lo cubierto.

**La calibración a estrés** evita que el capital sea bajo por haber medido en un año tranquilo. El FRTB pide el ES de un **período de estrés**, de 12 meses, calculado con un conjunto reducido de factores con historia larga y escalado por cuánto añaden los demás hoy:

$$
\operatorname{ES}=\operatorname{ES}_{R,S}\times\max\!\left(\frac{\operatorname{ES}_{F,C}}{\operatorname{ES}_{R,C}},\,1\right),\tag{5.10}
$$

donde $F$ es el conjunto completo, $R$ el reducido, $S$ el período de estrés y $C$ el actual. El reducido debe explicar al menos el 75 % del ES completo, promediado en las últimas 12 semanas (aquí se comprueba en un solo día).

Con la mesa, tomando como reducido acciones, divisa y tasa (sin volatilidad), con revaluación completa y ventanas de 250 días (1 día de horizonte, el promedio de las 6 mayores pérdidas), el ES actual completo es 0,911 M y el reducido 0,823 M (explica el 90 %). El peor período de estrés son los días 1 689 a 1 938, que contienen la crisis simulada: $\operatorname{ES}_{R,S}=1{,}813$ M, y el ES calibrado es $1{,}813\times1{,}107\approx2{,}008$ M (el producto se hace sin redondear).

*Diagrama: **Calibrar a estrés.** El período difícil se busca con pocos factores y después se corrige por los que faltan.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-9))

## Elicitabilidad: por qué el ES no tiene una función de puntuación propia y el par (VaR, ES) sí

¿Cómo se comparan dos modelos que predicen la misma medida? Con una **función de puntuación** (*scoring function*) $S(x,y)$: castiga el pronóstico $x$ cuando ocurre $y$. Una medida $T$ es **elicitable** (*elicitable*) si existe $S$ tal que, para toda distribución de $Y$ de una clase, $T$ es el único minimizador de $x\mapsto E\,S(x,Y)$. Entonces el mejor modelo es el de menor puntuación media.

**Teorema 5.12** (el VaR es elicitable). Con $S(x,y)=(\mathbf 1\{y\le x\}-\alpha)(x-y)$ y $E|Y|<\infty$, todo cuantil $q_\alpha$ minimiza $E\,S(x,Y)$; si $F$ crece estrictamente en $q_\alpha$, es el único.

**Demostración · [Teorema 5.12](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-var-elicitable).** Para cada $y$, $S(\cdot,y)$ es continua y lineal a tramos con derivada $\mathbf 1\{y\le x\}-\alpha$, así que $S(x,y)-S(q,y)=\int_q^x(\mathbf 1\{y\le t\}-\alpha)\,dt$. Al tomar esperanza, $E\,S(x,Y)-E\,S(q,Y)=\int_q^x(F(t)-\alpha)\,dt$. Si $x>q$, el integrando es no negativo para $t\ge q$; si $x<q$, es negativo para $t<q$ y la integral orientada vuelve a ser positiva. En ambos casos la diferencia es $\ge0$, y estrictamente si $F$ crece en $q$.

∎

**Teorema 5.13** (una medida elicitable tiene conjuntos de nivel convexos). Si $T$ es elicitable y $T(F_1)=T(F_2)=t$, entonces $T(\lambda F_1+(1-\lambda)F_2)=t$ para $0<\lambda<1$.

**Demostración · [Teorema 5.13](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-niveles).** Para $x\ne t$, $E_{F_k}S(x,Y)>E_{F_k}S(t,Y)$ para $k=1,2$. La esperanza bajo la mezcla es la combinación convexa de las dos, así que $E_{\lambda}S(x,Y)=\lambda E_{F_1}S(x,Y)+(1-\lambda)E_{F_2}S(x,Y)>E_\lambda S(t,Y)$. Luego $t$ es el único minimizador de la mezcla.

∎

**Corolario 5.14** (el ES no es elicitable). No existe ninguna función de puntuación cuyo minimizador sea $\operatorname{ES}_\alpha$ para todas las distribuciones.

**Demostración · [Corolario 5.14](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-es-no).** Basta un contraejemplo a [Teorema 5.13](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-niveles), con $\alpha\ge1/3$. Sea $A$ la pérdida segura de 1, y $B$ la que vale 2 con probabilidad $(1-\alpha)/2$ y 0 en otro caso. Las dos tienen $\operatorname{ES}_\alpha=1$: la cola de $B$ tiene la mitad de su masa en 2 y la mitad en 0. La mezcla a partes iguales vale 2 con probabilidad $(1-\alpha)/4$, 1 con probabilidad $1/2$ y 0 en otro caso. La cola de masa $1-\alpha$ toma $(1-\alpha)/4$ en 2 y los $3(1-\alpha)/4$ restantes en 1, de modo que su ES es $(2\cdot\tfrac14+1\cdot\tfrac34)=1{,}25\ne1$.

∎

Aun así, el ES se puede evaluar junto con el VaR.

**Teorema 5.15** (el par (VaR, ES) es elicitable). Sea $G(e)=\ln(1+e^{e})$, $\sigma(e)=G'(e)=1/(1+e^{-e})\in(0,1)$ y

$$
S(v,e,y)=\frac{(\mathbf 1\{y\le v\}-\alpha)(v-y)}{1-\alpha}+\sigma(e)\left(e-v-\frac{(y-v)^+}{1-\alpha}\right)-G(e).\tag{5.11}
$$

Para $Y$ integrable con distribución continua y creciente en $q=q_\alpha$, $E\,S(v,e,Y)$ se minimiza solo en $(v,e)=(q,\operatorname{ES}_\alpha)$.

**Demostración · [Teorema 5.15](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-par).** Sea $R(v)=v+E(Y-v)^+/(1-\alpha)$. La derivada de $R$ es $(F(v)-\alpha)/(1-\alpha)$, la de la puntuación de cuantil esperada es $F(v)-\alpha$; por tanto $E[(\mathbf 1\{Y\le v\}-\alpha)(v-Y)]/(1-\alpha)=R(v)+K$, con $K$ constante. Entonces $E\,S(v,e,Y)=R(v)+K+\sigma(e)(e-R(v))-G(e)$. El mínimo de $R$ es $R(q)=\operatorname{ES}_\alpha$ por [Teorema 5.3](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-integral); escríbase $R(v)=\operatorname{ES}+\Delta$, con $\Delta\ge0$. Restando el valor en $(q,\operatorname{ES})$:

$$
E\,S(v,e,Y)-E\,S(q,\operatorname{ES},Y)=\bigl[G(\operatorname{ES})-G(e)-\sigma(e)(\operatorname{ES}-e)\bigr]+\Delta\,\bigl(1-\sigma(e)\bigr).
$$

El corchete es no negativo porque $G$ es estrictamente convexa, y solo se anula si $e=\operatorname{ES}$. El segundo término es no negativo porque $\sigma<1$, y solo se anula si $\Delta=0$, es decir, $v=q$.

∎

Esto es un caso de la familia de puntuaciones de Fissler y Ziegel. La puntuación depende de la unidad de medida, y hay otras elecciones de $G$ más apropiadas según la escala. No hace falta elicitabilidad para probar un modelo de ES: las pruebas del [cap. 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html) lo hacen de otro modo.

*Diagrama: **Lo que una puntuación puede y no puede elegir.** El VaR es un mínimo; el ES no, porque mezclar pérdidas con el mismo ES cambia el ES.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#05-diagrama-10))

> **En la práctica.** Un sistema de riesgo de mercado calcula cada día el ES 97,5 % con sus escalones de liquidez, para la cartera entera y por mesa, lo compara con el calibrado a estrés y reporta las contribuciones. En Python se hace con NumPy, SciPy y `pandas`; en R, paquetes como [`qrmtools`](https://cran.r-project.org/package=qrmtools) traen estimadores de VaR y ES. El motor libre [Open Source Risk Engine](https://www.opensourcerisk.org/) calcula valoraciones y medidas de riesgo de derivados.

## Ejercicios

**Ejercicio 5.1** ★☆☆. Con $\sigma_L=0{,}3414$ M, calcula el ES 97,5 % y 99 % de la mesa, y el cociente ES/VaR al 99 %.

**Pista.** $\phi(z_{0{,}975})/0{,}025=2{,}3378$ y $\phi(z_{0{,}99})/0{,}01=2{,}6652$.

**Solución.** $0{,}798$ M y $0{,}910$ M. El VaR 99 % es $2{,}3263\sigma_L=0{,}794$, y el cociente, $1{,}146$.

**Ejercicio 5.2** ★☆☆. Con 200 pérdidas y $\alpha=0{,}975$, las seis mayores son 3,2; 2,5; 2,1; 1,8; 1,6 y 1,5. Calcula el VaR y el ES con la convención del curso.

**Pista.** $k=\lfloor 200\cdot 0{,}025\rfloor$.

**Solución.** $k=5$: el VaR es la quinta mayor, $1{,}6$, y el ES el promedio de las cinco, $(3{,}2+2{,}5+2{,}1+1{,}8+1{,}6)/5=2{,}24$.

**Ejercicio 5.3** ★★☆. Demuestra que si $\operatorname{ES}_\alpha=\operatorname{VaR}_\alpha$ para un $\alpha$, entonces $L$ no toma valores mayores que $\operatorname{VaR}_\alpha$.

**Pista.** Usa [(5.2)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-exceso).

**Solución.** $\operatorname{ES}=q+E(L-q)^+/(1-\alpha)$, así que la igualdad equivale a $E(L-q)^+=0$. Una variable no negativa de esperanza cero es cero casi seguro: $P(L>q)=0$.

**Ejercicio 5.4** ★★☆. Para $L$ exponencial de media 1 y $n$ observaciones, halla el error estándar asintótico del VaR y del ES al 99 %, en proporción a su valor, con $n=1\,000$.

**Pista.** $q=-\ln(1-\alpha)$, $f(q)=1-\alpha$, y $(L-q)^+$ tiene un átomo en 0: calcula sus dos primeros momentos.

**Solución.** La varianza del VaR es $\alpha/(n(1-\alpha))=99/1\,000$, con desviación $0{,}315$ sobre $q=4{,}605$: 6,8 %. Con $E(L-q)^+=1-\alpha$ y $E[((L-q)^+)^2]=2(1-\alpha)$, la varianza de [(5.6)](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#eq:rf05-avar-es) es $(1+\alpha)/(1-\alpha)=199$, y el error $\sqrt{199/1\,000}=0{,}446$ sobre $\operatorname{ES}=q+1=5{,}605$: 8,0 %.

**Ejercicio 5.5** ★★☆. En el delta-normal de la mesa, $b_{\text{divisa}}=20$ y $(\Sigma b)_{\text{divisa}}=0{,}001152$. Calcula la contribución de la divisa al ES 97,5 % y compárala con su ES aislado, $20\cdot0{,}006\cdot2{,}3378$.

**Pista.** Contribución $=b_i(\Sigma b)_i\,\phi(z)/((1-\alpha)\sigma_L)$.

**Solución.** $20\cdot0{,}001152/0{,}3414=0{,}0675$, por $2{,}3378$, $0{,}158$ M. El aislado es $0{,}281$ M: un 44 % de él se diversifica.

**Ejercicio 5.6** ★★☆. Las categorías de MAR33 dan 10 días a las acciones de gran capitalización, a la tasa en dólares y a los pares de divisas principales, y 20 días a la volatilidad de acciones de gran capitalización. Con esa asignación para la mesa, calcula el ES con horizontes, sabiendo que el ES base de todos los factores es 2,524 M y el de solo volatilidad, 0,669 M.

**Pista.** Hay dos escalones: todos los factores (10 días) y la volatilidad (10 días más).

**Solución.** $\sqrt{2{,}524^2+0{,}669^2}=2{,}611$ M. Es menos que los 3,103 del curso, que asigna horizontes más largos.

**Ejercicio 5.7** ★★★. Demuestra que, si $n(1-\alpha)=k$ es entero y no hay empates, el mínimo en $c$ de $c+\frac1{n(1-\alpha)}\sum(L_i-c)^+$ es el promedio de las $k$ mayores, y que se alcanza en todo un intervalo.

**Pista.** Estudia la pendiente entre dos observaciones consecutivas.

**Solución.** Entre observaciones, la pendiente es $1-\#\{L_i>c\}/k$: negativa si hay más de $k$ por encima, positiva si hay menos, y cero si hay exactamente $k$, es decir, en $[L_{[k+1]},L_{[k]}]$. Ahí, $c+\frac1k\sum_{i\le k}(L_{[i]}-c)=\frac1k\sum_{i\le k}L_{[i]}$.

**Ejercicio 5.8** ★★★. En [Teorema 5.15](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html#rf05-par), ¿por qué no puede tomarse $G(e)=e^2/2$? Da una situación en la que la puntuación esperada no se minimice en $(q,\operatorname{ES}_\alpha)$.

**Pista.** Con $\sigma(e)=e$, el segundo término es $\Delta(1-e)$.

**Solución.** Con $G(e)=e^2/2$ el corchete vale $(\operatorname{ES}-e)^2/2$ y la diferencia de puntuaciones es $(\operatorname{ES}-e)^2/2+\Delta\,(1-e)$. El segundo término es negativo si $e>1$ y $v\ne q$. Con $\operatorname{ES}=5$, $e=5$ y $\Delta=1$ la diferencia es $-4<0$: conviene mentir sobre el VaR. Hace falta que el factor del primer término supere a $G'(e)$, lo que exige $G'$ acotada.

## Con la IA

### Prompt para la IA: Audita mi cifra de ES

```
Te doy un ES (nivel, horizonte, método, ventana de datos y tamaño de la cola). Pregúntame, de a una, lo que falta para saber si se puede creer: cuántas observaciones quedan en la cola, el error estándar, los supuestos sobre la cola, si se calibró a estrés y cómo se reparte entre posiciones. No inventes cifras.
```

## La idea clave

El ES es el promedio de los cuantiles de la cola: el VaR más el exceso medio. Con normales es $\phi(z_\alpha)/(1-\alpha)$ desviaciones, y al 97,5 % casi coincide con el VaR 99 %; con colas pesadas se separa de él. Se estima con las pérdidas más grandes, que son pocas, y su varianza depende de cuánto varían esas pérdidas. La cola de Pareto extrapola donde no hay datos, al precio de estimar $\xi$. Las contribuciones reparten el total y pueden ser negativas. Los horizontes de liquidez y el estrés lo alargan y lo endurecen. No tiene puntuación propia, pero el par (VaR, ES) sí.

*El ES mira toda la cola, pero se estima con pocas observaciones: su precio es más error estadístico.*

## Pruébate

### Pruébate

- **¿Qué promedia el ES?**
  Respuesta: Los cuantiles de nivel mayor que $\alpha$, o sea, las pérdidas por encima del VaR (si la distribución es continua).
- **¿Por qué un desastre de probabilidad 0,5 % no cambia el VaR 99 %?**
  Respuesta: Porque queda dentro del 1 % que el VaR deja fuera, sin fijar su valor.
- **¿Qué observaciones usa el ES empírico?**
  Respuesta: Las $\lfloor n(1-\alpha)\rfloor$ mayores pérdidas.
- **¿Cuándo no existe el ES de una cola de Pareto?**
  Respuesta: Cuando $\xi\ge1$.
- **¿Las contribuciones al ES pueden ser negativas?**
  Respuesta: Sí, en una posición que gana cuando la cartera pierde.
- **¿Qué significa que el ES no es elicitable?**
  Respuesta: Que no hay una puntuación que lo tenga como único minimizador.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el cargo por riesgo de impago que el FRTB suma al ES?
   Pista: busca «FRTB default risk charge».
2. ¿Qué es un factor de riesgo no modelizable y cómo se le asigna capital?
   Pista: busca «non-modellable risk factors».
3. ¿Qué son los expectiles y en qué se parecen al VaR?
   Pista: busca «expectiles risk measure».
4. ¿Qué son las medidas de riesgo espectrales?
   Pista: busca «spectral risk measures Acerbi».
5. ¿Qué es el *bootstrap* por bloques y por qué importa con pérdidas en rachas?
   Pista: busca «block bootstrap time series».

## Para saber más

### Para saber más

- [Acerbi y Tasche: On the coherence of Expected Shortfall](https://arxiv.org/abs/cond-mat/0104295) · la definición correcta con átomos y su coherencia
- [Rockafellar y Uryasev: Optimization of Conditional Value-at-Risk](https://sites.math.washington.edu/~rtr/papers/rtr179-CVaR1.pdf) · el ES como problema de mínimo
- [Gneiting: Making and Evaluating Point Forecasts](https://arxiv.org/abs/0912.0902) · elicitabilidad y por qué el ES no la tiene
- [Fissler y Ziegel: Higher order elicitability and Osband's principle](https://arxiv.org/abs/1503.08123) · el par (VaR, ES)
- [Nolde y Ziegel: Elicitability and backtesting](https://arxiv.org/abs/1608.05498) · qué cambia para la regulación bancaria
- [Comité de Basilea: MAR33, cálculo del capital por modelos internos](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/33/inforce/2023-01-01/published/2020-06-05) · ES 97,5 %, horizontes de liquidez y calibración a estrés
- [SciPy: genpareto](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.genpareto.html) · la parametrización de Python
- [Expected shortfall (Wikipedia)](https://en.wikipedia.org/wiki/Expected_shortfall) · resumen y fórmulas, en inglés

---

# Backtesting de VaR y de expected shortfall

*Cada tarde, la mesa de Banco Ejemplo publica cuánto puede perder mañana con 99 % de confianza. A la mañana siguiente se sabe lo que perdió. Con 500 de esas parejas, ¿está bien el modelo? El capítulo convierte la pregunta en pruebas estadísticas: cuántas veces lo superaron las pérdidas, si esos días vienen juntos, qué zona del semáforo de Basilea le toca, cuántos años de datos hacen falta para descubrir un mal modelo y cómo se prueba el *expected shortfall*.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html.

El material de Matemática está en proceso de curado: puede tener errores.

Un modelo de riesgo hace una afirmación que se puede comprobar: «la pérdida de mañana supera esta cifra solo 1 de cada 100 veces». El **backtesting** (*backtesting*, validación retrospectiva) compara esas afirmaciones, hechas antes, con lo que pasó después. No juzga si la teoría es elegante, sino si las sorpresas ocurrieron con la frecuencia y el ritmo anunciados.

**Observación 6.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa tiene acciones, euros, un bono y opciones vendidas, y cada día calcula su **VaR** (*value at risk*, valor en riesgo) al 99 % y su **ES** (*expected shortfall*, pérdida media en la cola) al 97,5 % por [simulación histórica y filtrada](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html). La tabla `rf.backtest()` guarda los últimos 500 días (simulados): la pérdida de cada día, en millones, y las cifras que se publicaron la víspera.

> **Imagínalo así.** Un meteorólogo que anuncia «10 % de lluvia» cien días distintos acierta si llovió en unos 10 de ellos. Si llovió en 40, falla. Y contar aciertos no es la única forma de ponerlo a prueba.

## La sucesión de excepciones como ensayos de Bernoulli

**Definición 6.2** (excepción). Sea $L_t$ la pérdida del día $t$ y $\operatorname{VaR}_{\alpha,t}$ la cifra calculada con la información disponible al cierre de $t-1$. La **excepción** (*exception* o *violation*) del día $t$ es el indicador

$$
I_t=\mathbf 1\{L_t>\operatorname{VaR}_{\alpha,t}\}.\tag{6.1}
$$

El número de excepciones en $n$ días es $X=\sum_{t=1}^n I_t$.

Una pérdida igual al VaR no cuenta. El cuantil del curso con $n$ datos es la pérdida de lugar $\lfloor n(1-\alpha)\rfloor$ de mayor a menor, como en el [cap. 4](https://aaramirez.github.io/mate-riesgo-financiero/04-var-historico-y-monte-carlo.html). Si el modelo es correcto, la sucesión $I_1,I_2,\dots$ tiene una forma muy precisa.

*Diagrama: **El backtest paso a paso.** La cifra de riesgo se publica antes de conocer la pérdida; después solo se anota un 0 o un 1, y sobre esa sucesión se hacen tres preguntas distintas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-1))

**Teorema 6.3** (las excepciones de un modelo correcto). Sea $\mathcal F_{t-1}$ la información al cierre de $t-1$. Supón que $\operatorname{VaR}_{\alpha,t}$ es conocido en $\mathcal F_{t-1}$, que la distribución condicional de $L_t$ dado $\mathcal F_{t-1}$ es continua y que el modelo es correcto, $P(L_t>\operatorname{VaR}_{\alpha,t}\mid\mathcal F_{t-1})=1-\alpha=p$. Entonces $I_1,\dots,I_n$ son independientes y Bernoulli $(p)$, y $X$ es Binomial $(n,p)$.

**Demostración · [Teorema 6.3](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-bernoulli).** Por hipótesis, $E[I_t\mid\mathcal F_{t-1}]=p$, una constante. Además, $I_1,\dots,I_{t-1}$ son conocidas en $\mathcal F_{t-1}$. Sea $i_1,\dots,i_n\in\{0,1\}$ y $q(1)=p$, $q(0)=1-p$. Condicionando en $\mathcal F_{n-1}$,

$$
P(I_1=i_1,\dots,I_n=i_n)=E\bigl[\mathbf 1\{I_1=i_1,\dots,I_{n-1}=i_{n-1}\}\,P(I_n=i_n\mid\mathcal F_{n-1})\bigr]=q(i_n)\,P(I_1=i_1,\dots,I_{n-1}=i_{n-1}).
$$

Repitiendo $n$ veces, $P(I_1=i_1,\dots,I_n=i_n)=\prod_t q(i_t)$: independencia y la misma ley. La suma de $n$ Bernoulli $(p)$ independientes es binomial.

∎

Es el mismo patrón que una moneda cargada que sale cara con probabilidad $p$, sin memoria. Vale aunque la volatilidad cambie todos los días, porque el VaR correcto cambia con ella. La hipótesis fuerte está en «con la información de la víspera»: un modelo que reacciona tarde la viola.

*Diagrama: **Cada día, una moneda.** Los unos deberían aparecer como gotas sueltas: pocos y sin patrón.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-2))

**Ejemplo 6.4** (cuántas esperar). Con $p=0{,}01$ y $n=500$, $E[X]=5$ y la desviación es $\sqrt{np(1-p)}=2{,}22$. Ver 3 o 7 no sorprende a nadie. En un año de 250 días, un modelo correcto no tiene ninguna excepción con probabilidad $0{,}99^{250}=8{,}1\,\%$.

> **Laboratorio interactivo: Excepciones en vivo: recorre dos años de pérdidas de la mesa contra su VaR**
>
> La pantalla empieza en el día 0. **Apuesta antes**: el VaR histórico al 99 % debería superarse unas 5 veces en 500 días, pero ¿cómo caerán? Después pulsa «Recorrer» o mueve el día. La zona del semáforo se explica más abajo: verde, hasta 4 excepciones en 250 días; amarilla, de 5 a 9; roja, 10 o más. Cambia luego al modelo filtrado.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-1

> **Imagínalo así.** Las excepciones son como los reclamos de un seguro: no basta saber cuántos hubo en el año si todos llegaron la misma semana. Una prueba que solo cuenta es un contador; hace falta otra que mire el calendario.

## La prueba de cobertura incondicional de Kupiec por razón de verosimilitudes

La primera pregunta es «¿la fracción de excepciones es la anunciada?». Es la **cobertura incondicional** (*unconditional coverage*): incondicional porque no mira cuándo ocurren. Bajo independencia con probabilidad $\pi$ desconocida, la verosimilitud es $\ell(\pi)=\ln\bigl[\pi^X(1-\pi)^{n-X}\bigr]$, y la hipótesis es $H_0:\pi=p$. La herramienta general, la **LR** (*likelihood ratio*, [razón de verosimilitudes](https://aaramirez.github.io/mate-inferencia/08-razon-de-verosimilitudes.html)), se estudia en Inferencia estadística.

**Teorema 6.5** (estadístico de Kupiec). Con $\hat\pi=X/n$ (y la convención $0\ln0=0$), la razón de verosimilitudes es

$$
\mathrm{LR}_{uc}=-2\ln\frac{p^X(1-p)^{n-X}}{\hat\pi^X(1-\hat\pi)^{n-X}}
=2n\Bigl[\hat\pi\ln\frac{\hat\pi}{p}+(1-\hat\pi)\ln\frac{1-\hat\pi}{1-p}\Bigr],\tag{6.2}
$$

y bajo $H_0$, $\mathrm{LR}_{uc}\to\chi^2_1$ en distribución cuando $n\to\infty$.

La idea: $\mathrm{LR}_{uc}$ es cuánto cae la log-verosimilitud al imponer el $p$ del modelo, y cerca del máximo esa caída es casi una parábola, o sea, un cuadrado de una normal.

**Demostración · [Teorema 6.5](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-kupiec).** **Fórmula.** La derivada de $\ell$ es $X/\pi-(n-X)/(1-\pi)$, se anula en $\hat\pi=X/n$ y la segunda derivada es negativa: es el máximo (en $X=0$ o $X=n$ el máximo está en el borde, con la convención dicha). Entonces $\mathrm{LR}_{uc}=2[\ell(\hat\pi)-\ell(p)]$, y agrupando términos sale [(6.2)](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#eq:rf06-lruc).

**Distribución.** Sea $f(\pi)=\pi\ln\frac{\pi}{p}+(1-\pi)\ln\frac{1-\pi}{1-p}$, de modo que $\mathrm{LR}_{uc}=2n\,f(\hat\pi)$. Se tiene $f(p)=0$, $f'(\pi)=\ln\frac{\pi(1-p)}{p(1-\pi)}$, que vale 0 en $p$, y $f''(\pi)=\frac{1}{\pi(1-\pi)}$. Cuando $0<\hat\pi<1$, el teorema de Taylor con resto de Lagrange da $f(\hat\pi)=\frac{(\hat\pi-p)^2}{2\,\xi(1-\xi)}$ con $\xi$ entre $p$ y $\hat\pi$. Por tanto

$$
\mathrm{LR}_{uc}=\Bigl(\frac{\sqrt n(\hat\pi-p)}{\sqrt{p(1-p)}}\Bigr)^2\frac{p(1-p)}{\xi(1-\xi)}.
$$

Por la ley de los grandes números, $\hat\pi\to p$ en probabilidad, así que $\xi\to p$ y el segundo factor tiende a 1; la probabilidad de $X\in\{0,n\}$ tiende a 0. Por el teorema central del límite, $\sqrt n(\hat\pi-p)/\sqrt{p(1-p)}\to Z\sim N(0,1)$. Por Slutsky y la continuidad del cuadrado, $\mathrm{LR}_{uc}\to Z^2\sim\chi^2_1$.

∎

Se rechaza al 5 % si $\mathrm{LR}_{uc}>3{,}84$. La prueba es de dos lados: la estadística no distingue un modelo que se queda corto de uno que se pasa.

> **Laboratorio interactivo: Kupiec: mueve el número de excepciones y mira el estadístico, el valor p y la región de rechazo**
>
> Arranca en el caso del primer año: 5 excepciones en 250 días. La gráfica solo marca los valores que has probado. **Apuesta antes**: ¿con qué números de excepciones en un año se rechaza el modelo? Prueba con los deslizadores y después pulsa «Ver toda la región».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-2

*Diagrama: **La caída de la log-verosimilitud**, con 8 excepciones en 250 días. El estadístico es el doble de la distancia vertical entre el máximo y el valor en el $p$ del modelo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-3))

*Diagrama: **Lo que no se rechaza.** Con un año, casi cualquier frecuencia entre 0,4 % y 2,4 % pasa. La banda se estrecha despacio.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-4))

La $\chi^2$ es una aproximación y aquí los conteos son pequeños: el tamaño real de la prueba (la probabilidad de rechazar un modelo correcto) es 9,5 % con 250 días y 7,1 % con 500, no 5 %. Se puede calcular exacto sumando la binomial sobre la región de rechazo.

En el banco, el VaR histórico tiene **5 excepciones en 500 días**, justo el 1 %: $\hat\pi=p$ y $\mathrm{LR}_{uc}=0$, el mejor resultado posible. El filtrado tiene 3 ($\mathrm{LR}_{uc}=0{,}94$, valor $p$ 0,33). Fausto Arismendi puede decir que ambos modelos pasan. La cobertura incondicional no ha dicho nada sobre el calendario.

## La prueba de independencia de Christoffersen con una cadena de Markov de dos estados, y la de cobertura condicional

Un modelo correcto no solo acierta el total: las excepciones no deben anunciarse unas a otras. **Christoffersen** (1998) propone comparar contra una **cadena de Markov** (*Markov chain*) de dos estados, en la que la probabilidad de excepción de hoy depende de si ayer la hubo. La teoría de las cadenas está en [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/06-cadenas-de-markov.html).

*Diagrama: **La alternativa.** Dos probabilidades: excepción tras un día normal y excepción tras otra excepción. Si son iguales, no hay memoria.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-5))

Con $n_{ij}$ el número de días en que se pasó del estado $i$ al $j$, la verosimilitud de la cadena, condicionada al primer día, es

$$
(1-\pi_{01})^{n_{00}}\,\pi_{01}^{n_{01}}\,(1-\pi_{11})^{n_{10}}\,\pi_{11}^{n_{11}} .\tag{6.3}
$$

**Teorema 6.6** (independencia y cobertura condicional). El máximo de [(6.3)](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#eq:rf06-cadena) se alcanza en $\hat\pi_{01}=\frac{n_{01}}{n_{00}+n_{01}}$ y $\hat\pi_{11}=\frac{n_{11}}{n_{10}+n_{11}}$. Con $\hat\pi=\frac{n_{01}+n_{11}}{n_{00}+n_{01}+n_{10}+n_{11}}$, la razón de verosimilitudes $\mathrm{LR}_{ind}$ de $H_0:\pi_{01}=\pi_{11}$ tiene asintóticamente distribución $\chi^2_1$, y para la hipótesis de **cobertura condicional** (*conditional coverage*), $\pi_{01}=\pi_{11}=p$,

$$
\mathrm{LR}_{cc}=\mathrm{LR}_{uc}+\mathrm{LR}_{ind}\ \to\ \chi^2_2 ,\tag{6.4}
$$

donde $\mathrm{LR}_{uc}$ se calcula sobre las mismas transiciones.

**Demostración · [Teorema 6.6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-christoffersen).** La verosimilitud es el producto de dos factores binomiales, uno que solo depende de $\pi_{01}$ (con $n_{00}+n_{01}$ ensayos) y otro de $\pi_{11}$ (con $n_{10}+n_{11}$): cada uno se maximiza con su frecuencia relativa, como en [Teorema 6.5](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-kupiec). Bajo $\pi_{01}=\pi_{11}=\pi$ la verosimilitud es $(1-\pi)^{n_{00}+n_{10}}\pi^{n_{01}+n_{11}}$, máxima en $\hat\pi$. Sea $\ell_1$ el máximo libre, $\ell_0$ el de la igualdad y $\ell_p$ el valor en $p$. Entonces

$$
\mathrm{LR}_{cc}=2(\ell_1-\ell_p)=2(\ell_1-\ell_0)+2(\ell_0-\ell_p)=\mathrm{LR}_{ind}+\mathrm{LR}_{uc}.
$$

Las distribuciones asintóticas son las del teorema de Wilks para cadenas de Markov con probabilidades interiores (se cita): $\mathrm{LR}_{ind}$ impone una restricción y $\mathrm{LR}_{cc}$ dos.

∎

Las transiciones son $n-1$, no $n$: al sumar las dos cifras publicadas de un informe puede haber una diferencia mínima en los decimales.

> **Laboratorio interactivo: Agrupamiento: dos modelos con el mismo número de excepciones, repartidas o juntas**
>
> El modelo A tiene sus 5 excepciones repartidas; el B las tiene como el banco, en un racimo de 38 días. **Apuesta antes**: ¿la prueba de Christoffersen distingue los dos? Pulsa «Probar» y luego pon algunas excepciones de B en días seguidos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-3

En el banco, para el VaR histórico las transiciones son $n_{00}=489$, $n_{01}=5$, $n_{10}=5$ y $n_{11}=0$: $\mathrm{LR}_{ind}=0{,}101$ (valor $p$ 0,75), y $\mathrm{LR}_{cc}=0{,}101$ con dos grados de libertad (valor $p$ 0,95). Kupiec y Christoffersen aprueban el modelo **con la mejor nota posible**.

La razón es que la cadena de primer orden solo pregunta si una excepción sigue a otra **al día siguiente**. Con pocas excepciones, $n_{11}$ es casi siempre 0, y el racimo de 38 días, con días normales entre medio, pasa inadvertido.

### Práctica (en la terminal): Programa en Python las pruebas de Kupiec y de Christoffersen sobre el VaR histórico al 99 % de un índice público, en ventanas de 250 días

Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El programa baja 20 años de precios del S&P 500 del servicio de gráficos de Yahoo; si falla, usa las acciones simuladas de `rf.mercado()` y lo dice.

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

1. Guarda este programa como `backtest_indice.py`.

```
"""Cap. 6: pruebas de Kupiec y de Christoffersen sobre el VaR histórico al 99 % de un índice. Uso: python backtest_indice.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

URL = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=20y&interval=1d"

def datos():
    """Pérdidas diarias (positivas si el índice cae) como fracción."""
    try:
        pet = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        r = json.load(urllib.request.urlopen(pet, timeout=30))["chart"]["result"][0]
        p = pd.Series(r["indicators"]["quote"][0]["close"],
                      index=pd.to_datetime(r["timestamp"], unit="s").normalize()).dropna()
        return -p.pct_change().dropna(), "S&P 500, Yahoo"
    except Exception as e:
        import rf
        print("No se pudo descargar:", e, "-> uso rf.mercado() (datos simulados)")
        m = rf.mercado()
        return -np.expm1(m["acciones"]).set_axis(m["dia"]), "acciones simuladas de rf.mercado()"

def xl(k, q):
    return k * np.log(q) if k else 0.0

def kupiec(I, p=0.01):
    n, x = len(I), int(I.sum())
    return -2 * (xl(n - x, 1 - p) + xl(x, p) - xl(n - x, 1 - x / n) - xl(x, x / n))

def christoffersen(I):
    a, b = I[:-1], I[1:]
    n00, n01, n10, n11 = [int(((a == i) & (b == j)).sum()) for i in (0, 1) for j in (0, 1)]
    pi = (n01 + n11) / len(a)
    p0 = n01 / max(n00 + n01, 1)
    p1 = n11 / max(n10 + n11, 1)
    l0 = xl(n00 + n10, 1 - pi) + xl(n01 + n11, pi)
    l1 = xl(n00, 1 - p0) + xl(n01, p0) + xl(n10, 1 - p1) + xl(n11, p1)
    return -2 * (l0 - l1), n11

L, fuente = datos()
W = 250
# VaR del día t: la 2.ª mayor de las 250 pérdidas anteriores (el cuantil del curso), sin mirar el día t
var = L.rolling(W).apply(lambda v: np.sort(v)[-int(W * 0.01)], raw=True).shift(1)
ok = var.notna()
L, var = L[ok], var[ok]
I = (L > var).to_numpy().astype(int)
crit = stats.chi2.ppf(0.95, 1)
li, n11 = christoffersen(I)
print(f"{fuente}: {len(I)} días, del {L.index[0]:%Y-%m-%d} al {L.index[-1]:%Y-%m-%d}" if hasattr(L.index[0], "year") else f"{fuente}: {len(I)} días")
print(f"excepciones: {I.sum()} ({100 * I.mean():.2f} %), esperadas {0.01 * len(I):.1f}; dos seguidas: {n11}")
print(f"toda la muestra: Kupiec {kupiec(I):.2f} (p = {stats.chi2.sf(kupiec(I), 1):.4f}), "
      f"Christoffersen {li:.2f} (p = {stats.chi2.sf(li, 1):.4f})")

filas = []
for t in range(W, len(I) + 1):
    v = I[t - W:t]
    filas.append((L.index[t - 1], v.sum(), kupiec(v), christoffersen(v)[0]))
m = pd.DataFrame(filas, columns=["fin", "x", "kupiec", "indep"]).set_index("fin")
rk, ri = m.kupiec > crit, m.indep > crit
print(f"ventanas de {W} días: {len(m)}; con x >= 10 (roja): {100 * (m.x >= 10).mean():.1f} %; "
      f"con x >= 5 (amarilla o roja): {100 * (m.x >= 5).mean():.1f} %")
print(f"Kupiec rechaza en {100 * rk.mean():.1f} % de las ventanas (de ellas, {int((rk & (m.x == 0)).sum())} por tener cero excepciones)")
print(f"Christoffersen rechaza en {100 * ri.mean():.1f} %")
print("peor ventana:", m.x.idxmax(), "con", m.x.max(), "excepciones")

fig, ax = plt.subplots(2, 1, figsize=(10, 7), sharex=True)
ax[0].plot(L.index, 100 * L, lw=0.5, label="pérdida")
ax[0].plot(L.index, 100 * var, lw=1, label="VaR 99 %")
ax[0].plot(L.index[I == 1], 100 * L[I == 1], "o", ms=3, label="excepción")
ax[0].set_ylabel("% del índice")
ax[0].legend()
ax[1].plot(m.index, m.kupiec, label="Kupiec")
ax[1].plot(m.index, m.indep, label="independencia")
ax[1].axhline(crit, ls=":", color="k", label="crítico 5 %")
ax[1].set_ylabel("LR en los últimos 250 días")
ax[1].legend()
plt.tight_layout()
plt.savefig("backtest_indice.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python backtest_indice.py

# macOS y Linux
python3 backtest_indice.py
```

**Qué observar:** en la corrida del 25 de diciembre de 2026 (4 780 días, desde diciembre de 2007) hubo 51 excepciones, un 1,07 % frente a 47,8 esperadas: Kupiec no rechaza (LR 0,21). Christoffersen sí (LR 24,58): 7 veces hubo dos excepciones seguidas. En ventanas de 250 días, Kupiec rechaza en el 48 % de ellas, muchas por **tener cero excepciones** (1 534 de las 4 531 ventanas): tras una crisis, el VaR histórico queda enorme y luego sobra. El resultado cambia con la fecha; mira en la gráfica en qué períodos falla y por cuál de las dos pruebas.

## Pruebas de duración entre excepciones

Para ver racimos sin días consecutivos, se miden las **duraciones** (*durations*), los días entre una excepción y la siguiente: $D_i=t_i-t_{i-1}$.

**Proposición 6.7** (las duraciones de un modelo correcto). Bajo las hipótesis de [Teorema 6.3](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-bernoulli), $D$ es geométrica, $P(D=d)=p(1-p)^{d-1}$, y no tiene memoria: $P(D>s+d\mid D>s)=P(D>d)$. La **tasa de riesgo** $P(D=d\mid D\ge d)$ es constante e igual a $p$.

**Demostración · [Proposición 6.7](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-geometrica).** Tras una excepción, $D=d$ significa $d-1$ ceros seguidos de un uno, de probabilidad $(1-p)^{d-1}p$ por independencia. Entonces $P(D>d)=(1-p)^d$, y $P(D>s+d\mid D>s)=(1-p)^{s+d}/(1-p)^s=(1-p)^d$. Por último, $P(D=d\mid D\ge d)=p(1-p)^{d-1}/(1-p)^{d-1}=p$.

∎

Christoffersen y Pelletier (2004) prueban esa falta de memoria con la distribución continua análoga a la geométrica, la exponencial, contenida en la familia de **Weibull** con densidad $f(d)=a^b\,b\,d^{b-1}e^{-(ad)^b}$. Con $b=1$ es exponencial; con $b<1$ el riesgo de una nueva excepción es alto justo después de una (racimos); con $b>1$ crece con el tiempo (excepciones demasiado regulares). La primera y la última duración de la muestra están **censuradas** (se sabe solo que superan cierto número de días) y entran a la verosimilitud con la función de supervivencia $e^{-(ad)^b}$. El estadístico es $\mathrm{LR}_{dur}=2[\ell(\hat a,\hat b)-\ell(\hat a_0,1)]$.

*Diagrama: **El banco, día a día.** La franja marca el racimo del primer año; después, más de un año sin nada.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-6))

*Diagrama: **Tres ritmos.** El parámetro $b$ dice si el riesgo de otra excepción baja, se mantiene o sube con los días.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-7))

**Ejemplo 6.8** (el banco en duraciones). Las excepciones del VaR histórico caen en los días 205, 211, 229, 239 y 242 de los 500. Las duraciones son $205^*$, 6, 18, 10, 3 y $258^*$ (con asterisco las censuradas). El ajuste da $\hat b=0{,}42$ y $\mathrm{LR}_{dur}=6{,}36$. Con la $\chi^2_1$, el valor $p$ sería 0,012.

Con tan pocas duraciones, la $\chi^2$ no es fiable: al simular 10 000 sucesiones de un modelo correcto (entre las que tienen al menos dos excepciones), rechaza el 12 % de las veces en lugar del 5 %. Lo correcto es el **valor p de Monte Carlo**, la fracción de simulaciones con un estadístico al menos tan alto: 0,035. Sigue rechazando. El modelo filtrado, con duraciones 205, 24, 188 y 83, da $\mathrm{LR}_{dur}=0{,}05$. La prueba de duración ve lo que Kupiec y Christoffersen no vieron.

## El semáforo de Basilea: las zonas como cuantiles de una binomial y el multiplicador de capital

El Comité de Basilea no usa una prueba de hipótesis con un solo umbral, sino tres zonas sobre el último año. Con $F(x)=P(X\le x)$ para $X\sim$ Binomial $(n,p)$, la zona de un conteo $x$ es **verde** si $F(x)<0{,}95$, **amarilla** (en el texto de 2019, *amber*) si $0{,}95\le F(x)<0{,}9999$ y **roja** si $F(x)\ge0{,}9999$. La consecuencia es un **multiplicador** (*multiplication factor*) sobre el capital de mercado.

**Proposición 6.9** (las fronteras son cuantiles). La zona amarilla empieza en el menor $x$ con $F(x)\ge0{,}95$, el cuantil $0{,}95$ de la binomial, y la roja en el cuantil $0{,}9999$. Para un modelo correcto, la probabilidad de caer fuera del verde no supera el 5 % más la masa del punto de corte.

**Demostración · [Proposición 6.9](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-zonas).** $F$ es creciente en $x$, así que $\{x:F(x)\ge c\}$ es una semirrecta cuyo primer entero es el cuantil $c$ por definición. Sea $a$ el cuantil $0{,}95$. Entonces $P(X\ge a)=1-F(a-1)$ y $F(a-1)<0{,}95$, por lo que $P(X\ge a)>0{,}05$; y $P(X>a)=1-F(a)\le0{,}05$. De ahí, $P(X\ge a)=P(X>a)+P(X=a)\le 0{,}05+P(X=a)$.

∎

> **Laboratorio interactivo: Semáforo: mueve el nivel de confianza y la ventana y mira cómo cambian los cortes**
>
> Arranca en el caso: 99 % y 250 días, con las 5 excepciones del primer año. **Apuesta antes**: con 500 días, ¿la zona amarilla empieza en el doble? Mueve después el nivel del VaR.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-4

*Diagrama: **Zonas y recargos.** Arriba, la binomial de un modelo correcto en 250 días; abajo, el recargo según las excepciones, en 1996 y en 2019.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-8))

Con 250 días al 99 % salen las zonas oficiales: verde de 0 a 4 ($F(4)=89{,}22\,\%$), amarilla de 5 a 9 ($F(5)=95{,}88\,\%$) y roja desde 10. Un modelo correcto cae fuera del verde el 10,8 % de las veces y en la roja el 0,025 %. El multiplicador cambió con las reglas:

| excepciones | 0-4 | 5 | 6 | 7 | 8 | 9 | 10+ |
|---|---|---|---|---|---|---|---|
| marco de 1996 (base 3) | 3,00 | 3,40 | 3,50 | 3,65 | 3,75 | 3,85 | 4,00 |
| revisión de 2019 (base 1,5) | 1,50 | 1,70 | 1,76 | 1,83 | 1,88 | 1,92 | 2,00 |

La segunda fila es la de **MAR32** (el capítulo 32 de las normas de [riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) del Comité), dentro de la revisión conocida como **FRTB** (*Fundamental Review of the Trading Book*). En ella el capital de modelos internos se calcula con el ES, pero la prueba del banco en su conjunto sigue contando excepciones del VaR al 99 %; las mesas además se vigilan al 97,5 % y al 99 %. El supervisor puede sumar un recargo cualitativo.

En el banco, el **primer año** tiene 5 excepciones: **zona amarilla**, con multiplicador 1,70 en lugar de 1,50 (13 % más capital sobre esa parte). El segundo año tiene 0: verde. En una ventana móvil de 250 días, el VaR histórico estuvo en amarillo en 205 de las 251 ventanas. Las zonas, evaluadas año por año, ven lo que el total de dos años esconde. El filtrado, con 2 y 1, nunca salió del verde.

## Potencia de las pruebas: cuántos años de datos hacen falta para rechazar un mal modelo

Aprobar una prueba no demuestra que el modelo sea bueno. La **potencia** (*power*) es la probabilidad de rechazar cuando el modelo es malo. Si la probabilidad verdadera de excepción es $p_1\ne p$, $X$ es Binomial $(n,p_1)$ (suponiendo independencia), y la potencia es exactamente

$$
\Pi(n,p_1)=\sum_{x:\ \mathrm{LR}_{uc}(x)>3{,}84}\binom nx p_1^x(1-p_1)^{n-x}.\tag{6.5}
$$

> **Laboratorio interactivo: Potencia: elige la probabilidad verdadera de excepción de un modelo malo y los días de datos**
>
> Arranca en $p_1=2\,\%$ (el doble de lo anunciado) y 250 días. **Apuesta antes**: ¿cuántos días hacen falta para que la prueba lo rechace 8 de cada 10 veces? Pulsa después «Ver la curva de potencia».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-5

*Diagrama: **Potencia contra datos.** Los dientes vienen de que la región de rechazo solo cambia en enteros.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-9))

Las cifras son duras. Si $p_1=2\,\%$, la potencia es 24,3 % con un año, 54,4 % con dos, 78,2 % con cuatro y 95,8 % con ocho; llega al 80 % por primera vez hacia $n=1\,015$ y se mantiene desde $n=1\,180$. Con $p_1=3\,\%$ basta con unos 300 a 380 días, y con $p_1=1{,}5\,\%$ hacen falta casi 16 años. El semáforo, con cinco o más excepciones en un año, detiene un modelo de 2 % el 56 % de las veces y uno de 3 % el 87 %, a costa de acusar en falso el 10,8 %.

Ninguna prueba resuelve esto: a 99 % hay muy poca información en la cola. Por eso los bancos miran además el 97,5 %, el calendario de las excepciones y su tamaño. Elegir la prueba después de ver los datos, o probar muchas hasta que una rechace, invalida los valores $p$: es el tema del [cap. 20](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html).

## Pruebas para el ES: los estadísticos de Acerbi y Székely y la prueba de residuos de McNeil y Frey

El [*expected shortfall*](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html) promedia la cola: no basta contar excepciones, hay que medir cuánto se perdió en ellas. El cap. 5 muestra que el ES no tiene función de puntuación propia; aun así se puede probar. Sea $\alpha=0{,}975$, y $\operatorname{VaR}_t$ y $\operatorname{ES}_t$ las cifras publicadas para el día $t$. Acerbi y Székely (2014) proponen dos estadísticos, escritos aquí en la convención de pérdidas (positivo es peor; el artículo usa el signo contrario):

$$
Z_1=\frac{1}{X}\sum_{t:I_t=1}\frac{L_t}{\operatorname{ES}_t}-1,\qquad
Z_2=\sum_{t=1}^n\frac{L_t\,I_t}{n(1-\alpha)\operatorname{ES}_t}-1 .\tag{6.6}
$$

$Z_1$ mira solo los días con excepción (¿se perdió en ellos lo que se anunció?). $Z_2$ mira a la vez cuántas hubo y cuánto se perdió.

**Proposición 6.10** (media cero bajo el modelo correcto). Si la distribución condicional de $L_t$ es la que se declaró, continua, entonces $E[Z_2]=0$, y $E[Z_1\mid X>0]=0$ si las pérdidas son independientes entre días. Además $Z_2=\frac{X}{n(1-\alpha)}(1+Z_1)-1$.

**Demostración · [Proposición 6.10](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-z2).** Para una distribución continua, $\operatorname{ES}_t=E[L_t\mid L_t>\operatorname{VaR}_t]$ y $P(L_t>\operatorname{VaR}_t)=1-\alpha$ (condicionando en $\mathcal F_{t-1}$), así que $E[L_tI_t\mid\mathcal F_{t-1}]=(1-\alpha)\operatorname{ES}_t$. Al dividir por $\operatorname{ES}_t$ y sumar los $n$ días, $E\sum L_tI_t/\operatorname{ES}_t=n(1-\alpha)$, y $E[Z_2]=0$. Para $Z_1$: dado el conjunto de días con $I_t=1$ (no vacío), cada pérdida de esos días tiene media condicional $\operatorname{ES}_t$ por independencia, de modo que el promedio de $L_t/\operatorname{ES}_t$ vale 1 en media; $Z_1$ tiene media 0 en cada conjunto y, promediando, dado $X>0$. La identidad sale de $\sum L_tI_t/\operatorname{ES}_t=X(1+Z_1)$.

∎

La distribución de $Z$ bajo el modelo no es conocida en forma cerrada: se obtiene **simulando** con la distribución que el modelo usó cada día.

*Diagrama: **Probar el ES por simulación.** Lo que el modelo predijo genera historias alternativas; el valor observado se compara con ellas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-diagrama-10))

La prueba de **McNeil y Frey** (2000) usa los **residuos de excedencia**: en cada día con excepción, $(L_t-\operatorname{ES}_t)/\sigma_t$, donde $\sigma_t$ es una escala del día. Si el ES es correcto, esos residuos tienen media cero.

**Proposición 6.11** (residuos de excedencia). Bajo el modelo correcto, $E\Bigl[\dfrac{L_t-\operatorname{ES}_t}{\sigma_t}\Bigm|L_t>\operatorname{VaR}_t,\ \mathcal F_{t-1}\Bigr]=0$ para cualquier escala $\sigma_t>0$ conocida en $\mathcal F_{t-1}$.

**Demostración · [Proposición 6.11](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-mf).** $\sigma_t$ y $\operatorname{ES}_t$ salen de la esperanza por ser conocidas en $\mathcal F_{t-1}$, y $E[L_t\mid L_t>\operatorname{VaR}_t,\mathcal F_{t-1}]=\operatorname{ES}_t$.

∎

Como no se conoce la distribución de los residuos, se usa un **bootstrap** (*bootstrap*, remuestreo) unilateral, con los residuos centrados.

> **Laboratorio interactivo: ES a prueba: siembra una cola más pesada que la del modelo y mira qué prueba la detecta**
>
> El modelo cree que la pérdida es normal; la verdad es una t de Student escalada para que su VaR al 97,5 % sea el mismo. Así, el número de excepciones esperado es exacto y solo falla el tamaño de la cola. **Apuesta antes**: con $\nu=3$ y un año, ¿qué prueba la detecta más a menudo? Pulsa «Simular» y sube los días y $\nu$.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#06-lab-6

En el ejercicio del laboratorio, $Z_2$ ve el problema que Kupiec al 97,5 % no puede ver (su número de excepciones es correcto). Kupiec al 99 %, donde la cola ya difiere, detecta parecido con muchos días. Ninguna tiene mucha potencia: probar el ES pide años.

Para el banco, se necesita también el VaR al 97,5 %, que no está en la tabla: se calcula como la 12.ª mayor de cada ventana de 500 (aquí el ES de la tabla promedia las 13 mayores; con 12, como en el [cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html), sale algo más alto). Con $\operatorname{VaR}_t$ como escala $\sigma_t$, los resultados son:

| 500 días | histórico | filtrado |
|---|---|---|
| excepciones al 97,5 % (esperadas 12,5) | 12 (8 + 4) | 6 (3 + 3) |
| $Z_1$; $Z_2$ (valor $p$ simulado) | 0,36; 0,30 (0,13) | 0,25; −0,40 (0,87) |
| $Z_2$ del primer año (valor $p$) | 1,11 (0,007) | −0,29 (0,68) |
| McNeil y Frey: media de residuos (valor $p$) | 0,45 (0,13) | 0,31 (0,14) |

El valor $p$ de $Z_2$ sale de 20 000 historias en las que la pérdida de cada día se sortea de la ventana con la que se calculó su riesgo, que es la distribución que la simulación histórica predice. Con los dos años juntos, el histórico no se rechaza; con el primer año solo, sí, con fuerza. El filtrado pasa, pero tiene menos excepciones de las que debería (Kupiec al 97,5 %: LR 4,28, valor $p$ 0,039): se protege de más.

> **En la práctica.** Los bancos con modelos internos de mercado hacen el backtest todos los días, con pérdidas «reales» y con pérdidas hipotéticas (las posiciones de la víspera congeladas), documentan cada excepción y reportan su número al supervisor. Las aseguradoras comparan su capital de un año con lo observado, con muchos menos datos, y por eso se apoyan en pruebas de la distribución completa. En el software, R tiene `rugarch` (prueba de VaR y de duración) y `esback` (pruebas del ES); en Python se programan con NumPy y SciPy, como aquí.

## Ejercicios

**Ejercicio 6.1** ★☆☆. Una mesa tiene 8 excepciones en 250 días con un VaR al 99 %. Calcula $\mathrm{LR}_{uc}$ y decide al 5 %.

**Pista.** $\hat\pi=0{,}032$ en [(6.2)](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#eq:rf06-lruc).

**Solución.** $\mathrm{LR}_{uc}=2\cdot250\,[0{,}032\ln 3{,}2+0{,}968\ln(0{,}968/0{,}99)]=7{,}73>3{,}84$: se rechaza (valor $p$ 0,005).

**Ejercicio 6.2** ★☆☆. ¿En qué zona cae el primer año del VaR histórico del banco, y cuánto cambia el multiplicador respecto del verde en la revisión de 2019?

**Pista.** Cinco excepciones en 250 días.

**Solución.** Amarilla, con 1,70 en lugar de 1,50: el capital ligado al multiplicador sube $0{,}2/1{,}5=13{,}3\,\%$.

**Ejercicio 6.3** ★☆☆. Con las transiciones del banco, $(489,5,5,0)$, calcula $\hat\pi_{01}$, $\hat\pi_{11}$ y $\hat\pi$, y explica por qué $\mathrm{LR}_{ind}$ es tan chico.

**Pista.** $\hat\pi_{01}=n_{01}/(n_{00}+n_{01})$.

**Solución.** $\hat\pi_{01}=5/494=0{,}01012$, $\hat\pi_{11}=0/5=0$, $\hat\pi=5/499=0{,}01002$. Los modelos libre y restringido predicen casi lo mismo, porque con solo 5 excepciones no sorprende que ninguna siga a otra (la probabilidad sería $0{,}99^5=0{,}95$): $\mathrm{LR}_{ind}=0{,}101$.

**Ejercicio 6.4** ★★☆. Demuestra que $\mathrm{LR}_{uc}=0$ si y solo si $X=np$, y que es estrictamente positivo en otro caso.

**Pista.** Estudia la función $f$ de la demostración de [Teorema 6.5](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-kupiec).

**Solución.** $f''>0$ en $(0,1)$, así que $f$ es estrictamente convexa; $f(p)=0$ y $f'(p)=0$, luego $p$ es su único mínimo y $f(\pi)>0$ para $\pi\ne p$ (incluidos los bordes, por continuidad y monotonía). Como $\mathrm{LR}_{uc}=2nf(X/n)$, vale 0 solo si $X/n=p$.

**Ejercicio 6.5** ★★☆. Demuestra que si $D$ toma valores en $\{1,2,\dots\}$ y no tiene memoria, es geométrica.

**Pista.** Sea $S(d)=P(D>d)$. La falta de memoria dice $S(s+d)=S(s)S(d)$.

**Solución.** Con $s=1$: $S(d+1)=S(1)S(d)$, y por inducción $S(d)=S(1)^d$. Con $q=S(1)=1-p$, $P(D=d)=S(d-1)-S(d)=q^{d-1}(1-q)=p(1-p)^{d-1}$.

**Ejercicio 6.6** ★★☆. Comprueba con [Proposición 6.10](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html#rf06-z2) los $Z_2$ del VaR histórico: para los 500 días, $X=12$ y $Z_1=0{,}355$; para el primer año, $X=8$ y $Z_1=0{,}650$.

**Pista.** $n(1-\alpha)$ es 12,5 y 6,25.

**Solución.** $\frac{12}{12{,}5}(1{,}355)-1=0{,}301$ y $\frac{8}{6{,}25}(1{,}650)-1=1{,}11$. Las dos cosas que mide $Z_2$ se ven en los factores: cuántas excepciones ($X/n(1-\alpha)$) y cuán grandes ($1+Z_1$).

**Ejercicio 6.7** ★★★. Con $p=0{,}01$, ¿desde qué $n$ rechaza Kupiec un modelo que no tuvo ninguna excepción?

**Pista.** Con $X=0$, $\mathrm{LR}_{uc}=-2n\ln(1-p)$.

**Solución.** Con $\hat\pi=0$, $\mathrm{LR}_{uc}=2n\ln\frac{1}{0{,}99}=0{,}0201\,n$. Supera 3,84 cuando $n>191{,}1$, o sea desde $n=192$. Un VaR demasiado prudente también falla la prueba.

**Ejercicio 6.8** ★★★. Bajo $H_0$ y dado $X=5$, los días de excepción son uniformes entre los subconjuntos de 5 de los 500. ¿Cuál es la probabilidad de que caigan en una ventana de 38 días (máximo menos mínimo a lo sumo 37)? ¿Sirve como valor $p$?

**Pista.** Cuenta según el primer día $m$: se eligen 4 más entre los siguientes $\min(37,500-m)$.

**Solución.** Hay $\sum_{m=1}^{500}\binom{\min(37,500-m)}{4}=463\binom{37}{4}+\binom{37}{5}=31\,014\,732$ conjuntos, sobre $\binom{500}{5}$: probabilidad $1{,}2\times10^{-4}$. Es una prueba condicional válida solo si el ancho se fija antes de ver los datos. Elegir 38 porque es el del banco infla la evidencia: habría que corregir por todas las anchuras que se podrían haber mirado.

## Con la IA

### Prompt para la IA: Audita mi backtest

```
Te doy las excepciones de un VaR: el nivel, la ventana, cuántas y en qué días cayeron. Haz de validador: calcula Kupiec y Christoffersen paso a paso, di en qué zona del semáforo queda y señala qué no pueden ver esas pruebas con mis datos. Pregunta antes de suponer cómo se calculó el VaR. No inventes cifras.
```

### Prompt para la IA: Más potencia

```
Explícame con un ejemplo de una t de Student por qué dos modelos pueden tener la misma cobertura al 97,5 % y ES muy distintos, y ayúdame a diseñar en Python una simulación que mida cuántos años harían falta para separarlos.
```

## La idea clave

El backtest reduce el modelo a una sucesión de ceros y unos. Kupiec pregunta cuántas veces; Christoffersen, si vienen pegadas; la duración, si vienen en racimo aunque no sean consecutivas; el semáforo, cuánto castigo de capital merece el último año; las pruebas del ES, cuánto dolió. En Banco Ejemplo el VaR histórico tiene exactamente el 1 % de excepciones y, a la vez, cinco en 38 días y ninguna el año siguiente: aprobarlo o no depende de qué prueba se mire. Y aprobar no es demostrar: con un año de datos, un modelo que se queda corto en el doble pasa tres de cada cuatro veces.

*Un modelo de riesgo no se valida por lo razonable de su teoría, sino contando cuántas veces y cuándo lo sorprendieron las pérdidas.*

## Pruébate

### Pruébate

- **¿Cuántas excepciones se esperan en 250 días con un VaR al 99 %?**
  Respuesta: 2,5.
- **¿Qué pregunta responde Kupiec?**
  Respuesta: Si la fracción de excepciones es la que el modelo anunció.
- **¿Por qué un modelo puede pasar Christoffersen con un racimo de excepciones?**
  Respuesta: Porque la cadena solo mira si hubo excepción el día anterior.
- **¿Qué distribución tienen las duraciones de un modelo correcto?**
  Respuesta: Geométrica, sin memoria.
- **¿Dónde empieza la zona roja con 250 días al 99 %?**
  Respuesta: En 10 excepciones.
- **¿Qué mide $Z_2$ que no mide Kupiec?**
  Respuesta: El tamaño de las pérdidas en las excepciones, además de su número.
- **¿Qué es la potencia de una prueba?**
  Respuesta: La probabilidad de rechazar un modelo que de verdad está mal.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo cambia una prueba de backtesting cuando se cuenta que los parámetros del modelo se estimaron?
   Pista: busca «Escanciano Olmo estimation risk backtesting».
2. ¿Qué es la prueba de atribución de ganancias y pérdidas (**PLA**, *profit and loss attribution*) del FRTB?
   Pista: busca «profit and loss attribution test MAR32».
3. ¿Qué es la prueba de cuantil dinámico de Engle y Manganelli?
   Pista: busca «dynamic quantile test CAViaR».
4. ¿Qué es la prueba de Berkowitz sobre la distribución completa de predicción?
   Pista: busca «Berkowitz density forecast test».
5. ¿Qué es la prueba del ES basada en las excedencias acumuladas?
   Pista: busca «Du Escanciano backtesting expected shortfall».

## Para saber más

### Para saber más

- [Kupiec: Techniques for verifying the accuracy of risk measurement models](https://ideas.repec.org/p/fip/fedgfe/95-24.html) · la prueba de cobertura, documento de la Reserva Federal
- [Christoffersen: Evaluating Interval Forecasts](https://ideas.repec.org/a/ier/iecrev/v39y1998i4p841-62.html) · cobertura condicional e independencia
- [Christoffersen y Pelletier: Backtesting Value-at-Risk, a duration-based approach](https://ideas.repec.org/p/cir/cirwor/2003s-05.html) · las pruebas de duración
- [Acerbi y Székely: Backtesting Expected Shortfall](https://www.msci.com/documents/1296102/1636401/risk1214msci.pdf) · los estadísticos Z, artículo de Risk
- [McNeil y Frey: Estimation of tail-related risk measures](https://ideas.repec.org/a/eee/empfin/v7y2000i3-4p271-300.html) · los residuos de excedencia
- [Comité de Basilea: marco de backtesting de 1996](https://www.bis.org/publ/bcbs22.htm) · el semáforo original
- [Comité de Basilea: requisitos de capital por riesgo de mercado](https://www.bis.org/bcbs/publ/d457.htm) · la revisión de 2019
- [Paquete esback de R](https://CRAN.R-project.org/package=esback) · pruebas del ES en R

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

**Demostración · [Proposición 7.2](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-basicas).** Sean $U=(X-EX)/\sigma_X$ y $V=(Y-EY)/\sigma_Y$, de media 0, varianza 1 y $E[UV]=\rho$. Entonces $0\le E[(U\mp V)^2]=2\mp2\rho$, lo que da (a). Si $\rho=\pm1$, $E[(U\mp V)^2]=0$, así que $V=\pm U$ con probabilidad 1: $Y$ es afín en $X$; el recíproco es un cálculo directo, y eso es (b). Para (c), $a+bX$ tiene desviación $|b|\sigma_X$ y $\operatorname{Cov}(a+bX,c+dY)=bd\operatorname{Cov}(X,Y)$: el cociente es $\rho\,bd/|bd|$. Para (d), la independencia da $E[UV]=E[U]E[V]=0$.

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

**Demostración · [Proposición 7.5](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-lineales).** $\mathbf a^\top\mathbf X-\mathbf a^\top\boldsymbol\mu=R\,(A^\top\mathbf a)^\top\mathbf S$. La uniforme en la esfera no cambia con las rotaciones, así que para cualquier vector $\mathbf b$, $\mathbf b^\top\mathbf S$ tiene la ley de $\|\mathbf b\|\,S_1$. Con $\mathbf b=A^\top\mathbf a$, $\|\mathbf b\|^2=\mathbf a^\top\Sigma\mathbf a$.

∎

**Corolario 7.6** (VaR en el mundo elíptico). Si $L=\mathbf a^\top\mathbf X$ y $q_\alpha$ es el cuantil $\alpha$ de $Y_1$, entonces $\operatorname{VaR}_\alpha(L)=\mathbf a^\top\boldsymbol\mu+q_\alpha\sqrt{\mathbf a^\top\Sigma\mathbf a}$. Para $\alpha\ge1/2$, $\operatorname{VaR}_\alpha$ es subaditivo sobre las combinaciones de $\mathbf X$.

**Demostración · [Corolario 7.6](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-var-eliptico).** La fórmula sale de [Proposición 7.5](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-lineales) porque el cuantil respeta traslaciones y escalas positivas. Como $\mathbf a\mapsto\|A^\top\mathbf a\|$ es una norma (o seminorma), $\sqrt{(\mathbf a+\mathbf b)^\top\Sigma(\mathbf a+\mathbf b)}\le\sqrt{\mathbf a^\top\Sigma\mathbf a}+\sqrt{\mathbf b^\top\Sigma\mathbf b}$. Por simetría $q_\alpha\ge0$ para $\alpha\ge1/2$, y los términos de la media son lineales.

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

**Demostración · [Proposición 7.7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-interruptor).** Como $X$ es simétrica y el cambio de signo actúa sobre el conjunto simétrico $\{|X|>c\}$, $P(Y\le y)=P(X\le y)$. Además $\rho=E[XY]=E[X^2;|X|\le c]-E[X^2;|X|>c]=1-2E[X^2;|X|>c]$. Integrando por partes, $\int_c^\infty x^2\phi=c\,\phi(c)+1-\Phi(c)$, y hay dos colas iguales: $E[X^2;|X|>c]=2[c\phi(c)+1-\Phi(c)]$. La función $\rho(c)$ es continua, vale $-1$ en $c=0$ y tiende a 1. Por último, $X+Y=0$ exactamente cuando $|X|>c$ (o $X=0$): $P(X+Y=0)=P(|X|>c)\in(0,1)$, y una combinación lineal de una normal bivariada es normal, que no tiene átomos sin ser constante.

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

**Demostración · [Teorema 7.9](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-frechet).** La cota superior: $\{X\le x,Y\le y\}$ está contenido en cada uno de los dos sucesos. La inferior: $P(A\cap B)=P(A)+P(B)-P(A\cup B)\ge P(A)+P(B)-1$, y no es negativa. Para alcanzarlas, recuerda que $F^{-1}(u)\le x\iff u\le F(x)$. Entonces $P(F^{-1}(U)\le x,G^{-1}(U)\le y)=P(U\le\min\{F(x),G(y)\})$, que es la cota superior. Y $P(F^{-1}(U)\le x,G^{-1}(1-U)\le y)=P(1-G(y)\le U\le F(x))=\max\{F(x)+G(y)-1,0\}$.

∎

Para pasar de cotas sobre $H$ a cotas sobre $\rho$ hace falta escribir la covarianza en función de $H$.

**Lema 7.10** (identidad de Hoeffding). Si $E|XY|$, $E|X|$ y $E|Y|$ son finitas,

$$
\operatorname{Cov}(X,Y)=\int_{-\infty}^\infty\!\!\int_{-\infty}^\infty\big[H(x,y)-F(x)G(y)\big]\,dx\,dy .\tag{7.3}
$$

**Demostración · [Lema 7.10](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-hoeffding).** Sea $(X',Y')$ una copia independiente de $(X,Y)$. Entonces $E[(X-X')(Y-Y')]=2\operatorname{Cov}(X,Y)$. Para reales $a,a'$, $a-a'=\int_{-\infty}^\infty(\mathbf 1\{a'\le x\}-\mathbf 1\{a\le x\})\,dx$. Multiplicando las dos representaciones y tomando esperanza (Fubini vale por las integrabilidades), el integrando es $E[(\mathbf 1\{X'\le x\}-\mathbf 1\{X\le x\})(\mathbf 1\{Y'\le y\}-\mathbf 1\{Y\le y\})]=2H(x,y)-2F(x)G(y)$. Dividir por 2 termina.

∎

**Teorema 7.11** (correlaciones extremas). Con marginales dadas y varianzas finitas, el conjunto de correlaciones posibles es un intervalo $[\rho_{\min},\rho_{\max}]$ con $\rho_{\min}<0<\rho_{\max}$ (si las marginales no son degeneradas). El máximo se alcanza en la conjunta comonótona y el mínimo en la contramonótona.

**Demostración · [Teorema 7.11](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-extremos).** Las varianzas están fijas, así que $\rho$ crece con la covarianza, que por [Lema 7.10](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-hoeffding) crece con $H$ punto a punto: [Teorema 7.9](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-frechet) da los extremos. La mezcla de las dos conjuntas extremas con pesos $\lambda$ y $1-\lambda$ tiene las mismas marginales y covarianza lineal en $\lambda$, así que todo valor intermedio se alcanza. Con $H=FG$ (independencia) la covarianza es 0 y ambas cotas la encierran estrictamente.

∎

Solo si las marginales son de la **misma familia de posición y escala**, o su reflejo, los extremos valen $\pm1$.

**Teorema 7.12** (dos lognormales). Si $\ln X_1\sim N(0,\sigma_1^2)$ y $\ln X_2\sim N(0,\sigma_2^2)$,

$$
\rho_{\min}=\frac{e^{-\sigma_1\sigma_2}-1}{\sqrt{(e^{\sigma_1^2}-1)(e^{\sigma_2^2}-1)}},\qquad
\rho_{\max}=\frac{e^{\sigma_1\sigma_2}-1}{\sqrt{(e^{\sigma_1^2}-1)(e^{\sigma_2^2}-1)}} .\tag{7.4}
$$

**Demostración · [Teorema 7.12](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-lognormal).** Con $Z$ normal estándar, la pareja comonótona es $(e^{\sigma_1Z},e^{\sigma_2Z})$ y la contramonótona $(e^{\sigma_1Z},e^{-\sigma_2Z})$, porque $\Phi^{-1}(1-U)=-\Phi^{-1}(U)$. Con $E[e^{tZ}]=e^{t^2/2}$: $E[X_1X_2]=e^{(\sigma_1\pm\sigma_2)^2/2}$, $E[X_i]=e^{\sigma_i^2/2}$, así que la covarianza es $e^{(\sigma_1^2+\sigma_2^2)/2}(e^{\pm\sigma_1\sigma_2}-1)$. La varianza de $X_i$ es $e^{\sigma_i^2}(e^{\sigma_i^2}-1)$. Al dividir, la exponencial común se cancela.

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

**Demostración · [Teorema 7.14](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-invariancia).** Sea $g$ creciente. $P(g(X)\le g(x))=P(X\le x)$, así que la distribución de $g(X)$ evaluada en $g(X)$ es $F(X)$: las variables uniformes de Spearman no cambian. Para Kendall, $g(x)-g(x')$ tiene el signo de $x-x'$, así que los sucesos concordante y discordante son los mismos. Si $g$ decrece, la uniforme pasa de $F(X)$ a $1-F(X)$, lo que cambia el signo de la correlación, y los sucesos concordante y discordante se intercambian.

∎

Como consecuencia, las dos valen 1 en la conjunta comonótona y $-1$ en la contramonótona, con cualquier marginal continua, y todo valor intermedio se alcanza: la falacia 2 desaparece. No desaparece la 3: $\tau=0$ tampoco implica independencia (con $Y=X^2$ y $X$ simétrica, $\tau=0$).

¿Cómo se relacionan con $\rho$ cuando la conjunta es normal?

**Lema 7.15** (probabilidad del cuadrante). Si $(Z_1,Z_2)$ es normal estándar bivariada con correlación $\rho$, $P(Z_1>0,Z_2>0)=\tfrac14+\dfrac{\arcsin\rho}{2\pi}$.

**Demostración · [Lema 7.15](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-ortante).** Escribe $Z_1=U$ y $Z_2=\rho U+\sqrt{1-\rho^2}\,V$ con $U,V$ normales independientes, y $(U,V)=r(\cos\theta,\sin\theta)$ con $\theta$ uniforme. Sea $\beta=\arcsin\rho$: entonces $Z_2=r\sin(\theta+\beta)$. Se necesita $\theta\in(-\pi/2,\pi/2)$ y $\theta\in(-\beta,\pi-\beta)$; la intersección es $(-\beta,\pi/2)$, de longitud $\pi/2+\beta$. Dividiendo por $2\pi$ sale el resultado.

∎

**Teorema 7.16** (rangos de una normal). Para una normal bivariada con correlación $\rho$,

$$
\tau=\frac2\pi\arcsin\rho,\qquad\rho_S=\frac6\pi\arcsin\frac\rho2 .\tag{7.5}
$$

**Demostración · [Teorema 7.16](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-normal).** Sin perder generalidad, las marginales son estándar. Para $\tau$: $\big((X-X')/\sqrt2,(Y-Y')/\sqrt2\big)$ es normal estándar con correlación $\rho$, y la probabilidad de concordancia es el doble de la de ambas positivas: $\tfrac12+\arcsin\rho/\pi$. Entonces $\tau=2P(\text{conc.})-1=2\arcsin\rho/\pi$. Para Spearman: como $F(X)$ es uniforme de media $1/2$ y varianza $1/12$, $\rho_S=12\,E[F(X)G(Y)]-3$. Con $(X_2,Y_2)$, $(X_3,Y_3)$ copias independientes, $E[F(X)G(Y)]=P(X_2\le X,\;Y_3\le Y)$. El par $(X-X_2,\,Y-Y_3)/\sqrt2$ es normal estándar con correlación $\rho/2$, porque solo $X$ e $Y$ están correlacionadas. Por [Lema 7.15](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-ortante) la probabilidad es $\tfrac14+\arcsin(\rho/2)/2\pi$, y al sustituir sale $\rho_S$.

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

Si $\rho>-1$, el factor $k=\sqrt{2/(1+\rho)}$ es mayor que 1. Como $\bar\Phi(x)\sim\phi(x)/x$, el cociente se comporta como $\frac1k e^{-(k^2-1)x^2/2}\to0$. (Si $\rho=-1$ el numerador es 0.) Por simetría $\lambda_L=\lambda_U$.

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

**Demostración · [Proposición 7.19](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-sesgo).** Escribe $Y=\rho X+\sqrt{1-\rho^2}\,\varepsilon$ con $\varepsilon$ independiente de $X$. Condicionar en $X\in A$ no toca a $\varepsilon$: $\operatorname{Cov}_A(X,Y)=\rho v$ y $\operatorname{Var}_A(Y)=\rho^2v+1-\rho^2$. Luego $\rho_A=\rho v/\sqrt{v(\rho^2v+1-\rho^2)}$, que es [(7.7)](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#eq:rf07-sesgo).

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

**Demostración · [Proposición 7.20](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html#rf07-psd).** Si $R$ es la correlación de variables estandarizadas $\mathbf Z$, $\mathbf a^\top R\mathbf a=\operatorname{Var}(\mathbf a^\top\mathbf Z)\ge0$. Al revés, si $R$ es semidefinida positiva, existe $A$ con $AA^\top=R$ y $A\mathbf W$, con $\mathbf W$ normal estándar, tiene covarianza $R$.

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

**Demostración · [Lema 8.3](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-pit).** Sea $u\in(0,1)$ y $x_u=\sup\{x:F(x)\le u\}$. Como $F$ es continua y no decrece, $F(x_u)=u$ y $\{x:F(x)\le u\}=(-\infty,x_u]$. Así $\{F(X)\le u\}=\{X\le x_u\}$ y $P(F(X)\le u)=F(x_u)=u$. Para la segunda parte, por la continuidad por la derecha de $F$ el ínfimo se alcanza y $F^{-1}(u)\le x$ equivale a $u\le F(x)$. Luego $P(F^{-1}(U)\le x)=P(U\le F(x))=F(x)$.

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

**Unicidad.** Como $F_i$ es continua, toma todos los valores de $(0,1)$. Entonces [(8.2)](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#eq:rf08-sklar) fija $C(u_1,u_2)$ en todo $(0,1)^2$, y por continuidad de las cópulas (son Lipschitz: $|C(u_2,v)-C(u_1,v)|\le|u_2-u_1|$) también en el borde. **Recíproco.** Sean $(U_1,U_2)$ con distribución $C$ y $X_i=F_i^{-1}(U_i)$. Por [Lema 8.3](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-pit), $X_i$ tiene distribución $F_i$, y $P(X_1\le x_1,X_2\le x_2)=P\bigl(U_1\le F_1(x_1),U_2\le F_2(x_2)\bigr)=C(F_1(x_1),F_2(x_2))$.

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

**Demostración · [Teorema 8.5](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-invariancia).** Sea $Y_i=T_i(X_i)$. Como $T_i$ es estrictamente creciente, $\{Y_i\le T_i(x)\}=\{X_i\le x\}$, de modo que $G_i(T_i(x))=F_i(x)$ con $G_i$ la distribución de $Y_i$. Por tanto $G_i(Y_i)=F_i(X_i)$: los dos vectores de uniformes coinciden y su distribución, la cópula, es la misma.

∎

Por eso la τ de Kendall y la ρ_S de Spearman tampoco cambian, mientras que la correlación de Pearson sí (las dos cosas, en el [cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html)). La τ, además, se escribe solo con la cópula:

**Proposición 8.6** (la τ es una integral de la cópula). Con marginales continuas, $\tau=4\,E\bigl[C(U,V)\bigr]-1$, con $(U,V)\sim C$.

**Demostración · [Proposición 8.6](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-tau-c).** Sea $(U',V')$ una copia independiente. Con marginales continuas no hay empates, así que $\tau=P(\text{concordantes})-P(\text{discordantes})=2P(\text{concordantes})-1$. Las dos formas de concordar, $(U'<U,V'<V)$ y $(U<U',V<V')$, tienen la misma probabilidad por simetría entre las copias. Luego $\tau=4P(U'<U,V'<V)-1$, y condicionando en $(U,V)$, $P(U'<U,V'<V)=E[C(U,V)]$.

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

La probabilidad pedida es $t_{\nu+1}\Bigl(x(1-\rho)\big/\sqrt{(1-\rho^2)(\nu+x^2)/(\nu+1)}\Bigr)$. Cuando $x\to-\infty$, $x/\sqrt{\nu+x^2}\to-1$ y el argumento tiende a $-\sqrt{(\nu+1)(1-\rho)/(1+\rho)}$. La cola superior sale por la simetría $X\to-X$.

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

**Demostración · [Proposición 8.13](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-colas-arq).** **Clayton:** $C(q,q)=(2q^{-\theta}-1)^{-1/\theta}=q\,(2-q^\theta)^{-1/\theta}$, así que $C(q,q)/q\to2^{-1/\theta}$; en la cola de arriba, $C(q,q)$ es derivable en $q=1$ con derivada 2 y $(1-2q+C)/(1-q)\to 2-2=0$. **Gumbel:** $C(q,q)=\exp\{-2^{1/\theta}(-\ln q)\}=q^{2^{1/\theta}}$. Abajo, $C/q=q^{2^{1/\theta}-1}\to0$ si $\theta>1$. Arriba, por l'Hôpital, $\lambda_U=\lim(2-\tfrac{d}{dq}q^{2^{1/\theta}})=2-2^{1/\theta}$. **Frank:** $C(q,q)=\dfrac{\theta q^2}{1-e^{-\theta}}+O(q^3)$, de modo que $C/q\to0$; la cópula de Frank es simétrica respecto del centro, $(U,V)\overset{d}{=}(1-U,1-V)$, así que arriba es igual.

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

Derivando $\varphi(C(u,v))=\varphi(u)+\varphi(v)$ respecto de $u$: $\varphi'(C)\,\partial_uC=\varphi'(u)$. En $(u,v_t(u))$ es $C=t$, luego $\partial_uC=\varphi'(u)/\varphi'(t)$ y la integral es $(\varphi(1)-\varphi(t))/\varphi'(t)=-\varphi(t)/\varphi'(t)$. Así $K(t)=t-\varphi(t)/\varphi'(t)$. Finalmente $E[C(U,V)]=\int_0^1\bigl(1-K(t)\bigr)\,dt=\frac12+\int_0^1\varphi/\varphi'$, y $\tau=4E[C]-1=1+4\int_0^1\varphi/\varphi'$.

∎

**Corolario 8.15** (τ de Clayton y de Gumbel). Clayton: $\tau=\theta/(\theta+2)$. Gumbel: $\tau=1-1/\theta$.

**Demostración · [Corolario 8.15](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html#rf08-tau-arq).** **Clayton:** $\varphi'(t)=-t^{-\theta-1}$, así que $\varphi/\varphi'=-(t-t^{\theta+1})/\theta$ y $\int_0^1=-\frac1\theta\bigl(\frac12-\frac1{\theta+2}\bigr)=-\frac{1}{2(\theta+2)}$. Luego $\tau=1-2/(\theta+2)=\theta/(\theta+2)$. **Gumbel:** $\varphi'(t)=-\theta(-\ln t)^{\theta-1}/t$, así que $\varphi/\varphi'=t\ln t/\theta$ y $\int_0^1 t\ln t\,dt=-\frac14$. Luego $\tau=1-1/\theta$.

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

**Demostración · [Teorema 9.3](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-el).** Como $\mathrm{EAD}$ es constante, $E[L]=\mathrm{EAD}\cdot E[D\cdot\mathrm{LGD}]$. Por la independencia, la esperanza del producto es el producto de las esperanzas: $E[D\cdot\mathrm{LGD}]=E[D]\,E[\mathrm{LGD}]$. Como $D$ es un indicador, $E[D]=P(D=1)=\mathrm{PD}$.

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

**Demostración · [Proposición 9.4](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-varianza).** $D^2=D$, así que $E[D^2\mathrm{LGD}^2]=p\,E[\mathrm{LGD}^2]=p\bigl(\operatorname{Var}(\mathrm{LGD})+E[\mathrm{LGD}]^2\bigr)$. Se resta $\bigl(p\,E[\mathrm{LGD}]\bigr)^2$ y se multiplica por $\mathrm{EAD}^2$. Para la cartera, las covarianzas entre créditos independientes son cero.

∎

Con LGD fija (la varianza de $\mathrm{LGD}$ vale cero), la desviación de los diez créditos es $1{,}048$ M, casi tres veces la pérdida esperada: la distribución es muy asimétrica. Al duplicar las PD, la EL pasa a $0{,}733$ M, justo el doble, y la desviación a $1{,}458$ M, $1{,}39$ veces, porque $p(1-p)$ crece casi como $p$ y la desviación como su raíz. Un solo crédito, el noveno (grado 4, 9,4 M), aporta el 63 % de la varianza. En los cien créditos: $\mathrm{EL}=3{,}354$ M y desviación $3{,}263$ M, con el supuesto, falso en la práctica, de que los incumplimientos son independientes. La dependencia es el tema de los capítulos [12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html) y [13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html).

## La LGD como variable aleatoria: la distribución beta, la LGD en recesión y su correlación con la PD

El banco usa $45\,\%$ de LGD para todos los créditos. Ese número es una media: dos créditos que incumplen rara vez devuelven lo mismo. Se suele modelar con una **beta** (*beta distribution*), que vive en $[0,1]$.

**Definición 9.5** (LGD beta). $\mathrm{LGD}\sim\mathrm{Beta}(a,b)$ tiene densidad proporcional a $x^{a-1}(1-x)^{b-1}$ en $(0,1)$, con media $a/(a+b)$ y varianza $\dfrac{ab}{(a+b)^2(a+b+1)}$.

**Lema 9.6** (parámetros por momentos). Con media $\mu\in(0,1)$ y desviación $s$ tales que $s^2<\mu(1-\mu)$, sea $\nu=\mu(1-\mu)/s^2-1$. La beta con $a=\mu\nu$ y $b=(1-\mu)\nu$ tiene esa media y esa desviación.

**Demostración · [Lema 9.6](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-momentos).** $a+b=\nu$, así que la media es $\mu\nu/\nu=\mu$. La varianza es $\dfrac{\mu(1-\mu)\,\nu^2}{\nu^2(\nu+1)}=\dfrac{\mu(1-\mu)}{\nu+1}=s^2$.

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

**Demostración · [Teorema 9.8](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-cov).** Por definición, $\operatorname{Cov}(D,\mathrm{LGD})=E[D\cdot\mathrm{LGD}]-E[D]\,E[\mathrm{LGD}]$, y despejando $E[D\cdot\mathrm{LGD}]$ sale la primera igualdad. Para la segunda, $D\cdot\mathrm{LGD}$ vale $\mathrm{LGD}$ si $D=1$ y cero si no: $E[D\cdot\mathrm{LGD}]=P(D=1)\,E[\mathrm{LGD}\mid D=1]$.

∎

La segunda forma dice qué LGD hay que estimar: **la de los que incumplen**. La media sobre todos los escenarios no sirve si la LGD es peor cuando hay muchos incumplimientos.

**Corolario 9.9** (dos estados). Si la economía está en recesión con probabilidad $q$ y, dentro de cada estado, $D$ y $\mathrm{LGD}$ son independientes, con PD $p_r,p_e$ y LGD media $l_r,l_e$, entonces

$$
\mathrm{EL}/\mathrm{EAD}=\mathrm{PD}\,\overline{\mathrm{LGD}}+q(1-q)\,(p_r-p_e)(l_r-l_e),\tag{9.5}
$$

con $\mathrm{PD}=qp_r+(1-q)p_e$ y $\overline{\mathrm{LGD}}=ql_r+(1-q)l_e$.

**Demostración · [Corolario 9.9](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-estados).** $E[D\cdot\mathrm{LGD}]=qp_rl_r+(1-q)p_el_e$. Al restar $(qp_r+(1-q)p_e)(ql_r+(1-q)l_e)$ y reagrupar, los términos con $p_rl_r$ quedan con $q-q^2=q(1-q)$, los de $p_el_e$ con $(1-q)q$ y los cruzados con $-q(1-q)$.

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

**Demostración · [Proposición 9.12](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-mc).** La derivada es $-2\sum u_i(y_i-cu_i)$, nula en $c^*$, y la segunda derivada $2\sum u_i^2>0$. Además $c^*=\sum u_i^2\,(y_i/u_i)/\sum u_i^2$.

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

**Demostración · [Teorema 9.14](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-relaciones).** El suceso $\{\tau=t\}$ es la diferencia $\{\tau\le t\}\setminus\{\tau\le t-1\}$, así que $m_t=F_t-F_{t-1}$. Como $\{\tau=t\}\subset\{\tau>t-1\}$, $m_t=P(\tau>t-1)\,P(\tau=t\mid\tau>t-1)=S_{t-1}h_t$. Entonces $S_t=S_{t-1}-m_t=S_{t-1}(1-h_t)$, y aplicando la igualdad desde $S_0=1$ queda el producto.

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

**Demostración · [Teorema 9.18](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-absorbe).** (a) Como el impago es absorbente, $\{X_n=I\}\subset\{X_{n+1}=I\}$, así que $F_n\le F_{n+1}$. (b) Para cada grado $i$ hay un $k_i$ con $F_{k_i}(i)>0$; con $k=\max k_i$ y $\varepsilon=\min_iF_k(i)$, la parte (a) da $\varepsilon>0$. Por la propiedad de Markov, quien no ha incumplido tras $mk$ años tiene probabilidad de al menos $\varepsilon$ de incumplir en los $k$ siguientes, de modo que $1-F_{mk}(i)\le(1-\varepsilon)^m\to0$. Entre dos múltiplos de $k$, la monotonía cierra el hueco.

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

Cada $q_{ij}$ aparece en un solo término, con derivada $N_{ij}/q_{ij}-R_i$, nula en $N_{ij}/R_i$, y el término es cóncavo. Si $N_{ij}=0$ el máximo está en $q_{ij}=0$.

∎

Las cohortes dan PD a un año de $0{,}000$; $0{,}287$; $1{,}047$; $3{,}976$ y $15{,}648\,\%$; las duraciones, $0{,}033$; $0{,}306$; $1{,}125$; $3{,}961$ y $15{,}148\,\%$. El modelo que generó las historias (el logaritmo de la matriz del banco, con los elementos negativos puestos en cero, sin salto directo del grado 1 a impago y con la diagonal recalculada) tiene $0{,}024$; $0{,}299$; $1{,}000$; $3{,}999$ y $15{,}000\,\%$.

El grado 1 salió con **cero** en cohortes: ninguno de sus 1 776 pares empresa-año terminó en impago, lo que se esperaba (con la PD verdadera se esperan $0{,}42$ casos, y la probabilidad de no ver ninguno es del $66\,\%$). Un cero no es una PD de cero.

**Proposición 9.23** (la regla del tres). Si en $n$ ensayos independientes no ocurre ningún impago, la cota superior de confianza del 95 % para la probabilidad $p$ es $1-0{,}05^{1/n}\approx 3/n$.

**Demostración · [Proposición 9.23](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-tres).** La cota es el mayor $p$ compatible con ver cero casos al 5 %: $(1-p)^n=0{,}05$. Luego $p=1-e^{\ln0{,}05/n}$, y como $\ln 0{,}05=-3{,}00$ y $1-e^{-x}\approx x$ para $x$ pequeño, $p\approx3/n$.

∎

Para el grado 1 la cota es $0{,}17\,\%$, más de tres veces la PD de la matriz del banco. Las duraciones usan más información: en el grado 1 no hubo ningún salto directo a impago, pero sí saltos a grados intermedios desde los que otros incumplen.

**Teorema 9.24** (si hay un camino, la probabilidad es positiva). Sea $Q$ un generador y $i\ne j$. Si hay un camino $i=k_0,k_1,\dots,k_r=j$ con $q_{k_{s-1}k_s}>0$ en cada paso, entonces $\bigl(e^{tQ}\bigr)_{ij}>0$ para todo $t>0$.

**Demostración · [Teorema 9.24](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-positiva).** Con $c\ge\max_i q_i$, la matriz $A=Q+cI$ no tiene elementos negativos, y $e^{tQ}=e^{-ct}e^{tA}=e^{-ct}\sum_n t^nA^n/n!$. Todos los sumandos son no negativos y $(A^r)_{ij}\ge A_{k_0k_1}\cdots A_{k_{r-1}k_r}>0$.

∎

Así, las duraciones dan una PD positiva al grado 1 aunque nadie haya caído directo: basta que algunos bajen a 2 y desde allí otros lleguen al final.

### De la matriz anual al generador

A veces solo se tiene la matriz anual, como las de las agencias, y se quiere $P(t)$ a un mes. Haría falta un $Q$ con $e^{Q}=P$, es decir, el **logaritmo de una matriz** (*matrix logarithm*).

**Proposición 9.25** (el logaritmo por serie). Si $p_{ii}>1/2$ para todo $i$, la serie

$$
\ln P=\sum_{k=1}^{\infty}\frac{(-1)^{k+1}}{k}(P-I)^k\tag{9.10}
$$

converge, $e^{\ln P}=P$, y las filas de $\ln P$ suman cero.

**Demostración · [Proposición 9.25](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-log).** La norma de máximo por filas de $P-I$ es $\max_i 2(1-p_{ii})<1$, así que la serie converge de forma absoluta y $e^{\ln P}=I+(P-I)=P$, por la identidad escalar de series de potencias, válida para una sola matriz. Como las filas de $P$ suman 1, $(P-I)\mathbf1=0$, y por tanto $(P-I)^k\mathbf1=0$ para todo $k\ge1$.

∎

Que las filas sumen cero no basta: hace falta que los elementos fuera de la diagonal no sean negativos.

> **Laboratorio interactivo: Matriz generadora: pasa de la matriz anual al generador y mira cuándo el logaritmo de la matriz no da un generador válido**
>
> **Apuesta antes**: ¿el logaritmo de la matriz del banco es un generador? Luego añade un poco de probabilidad en los dos ceros, (4→1) y (5→1), y mira cómo cambia la respuesta. El selector muestra las PD a un mes y a otros plazos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-lab-6

**Corolario 9.26** (cuándo no hay generador). Si $p_{ij}=0$ pero se llega de $i$ a $j$ en varios pasos, ningún generador cumple $e^{Q}=P$.

**Demostración · [Corolario 9.26](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-imposible).** Si $e^Q=P$ con $Q$ generador, un camino de pasos de $P$ da un camino de intensidades positivas de $Q$ (una probabilidad positiva de ir de $a$ a $b$ implica un camino en $Q$). Entonces [Teorema 9.24](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-positiva) da $p_{ij}=(e^Q)_{ij}>0$, contra la hipótesis.

∎

Es lo que pasa con la matriz del banco: $p_{41}=0$, pero $4\to3\to1$ es posible. El logaritmo vale $-0{,}000108$ en esa casilla. El cero viene de redondear a cuatro decimales. Con historias de calificación, este problema no aparece: el generador de [Teorema 9.22](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-mle) es válido por construcción. Cuando solo hay la matriz, se **repara**: se ponen en cero los negativos y se compensa en la diagonal. Aquí el error máximo es $0{,}000093$, y las PD a un mes quedan en $0{,}002$; $0{,}022$; $0{,}073$; $0{,}304$ y $1{,}398\,\%$.

*Diagrama: **Del logaritmo al generador.** Se comprueban dos cosas y, si fallan, se repara y se mide cuánto cambió.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#09-diagrama-10))

## Cuándo falla Markov: dependencia de la trayectoria y del ciclo económico

La cadena supone dos cosas: que **la historia no importa**, solo el grado de hoy, y que **la matriz es la misma cada año**. Las dos se han puesto a prueba.

**Dependencia de la trayectoria** (*rating momentum*): una empresa que acaba de ser degradada tiende a volver a bajar más que otra del mismo grado que llegó subiendo. Lando y Skødeberg lo encontraron en datos de calificaciones con métodos de tiempo continuo. En nuestras historias simuladas, que son Markov por construcción, no debe aparecer: en el grado 3, la tasa de bajada de quienes llegaron bajando es $9{,}4$ por 100 años-empresa y la de quienes llegaron subiendo, $7{,}4$ (77 y 51 bajadas): la diferencia cabe en el ruido de tan pocos casos. Conviene mirar **grado por grado**: juntando grados, la mezcla de unos con otros puede fabricar un efecto que no existe.

**El ciclo**. Nickell, Perraudin y Varotto mostraron que las transiciones cambian con la fase de la economía: en las recesiones suben las bajadas. Supón que, con probabilidad $q=0{,}2$, un año es de recesión, con bajadas e impago el doble de los de la matriz; la matriz de expansión se elige para que el promedio de ambas sea la matriz del banco.

**Teorema 9.27** (promediar matrices no es elevar el promedio). Sean $P_S$ la matriz del año en el estado $S$ y $\bar P=E[P_S]$. (a) Si los estados de años distintos son independientes, la matriz a $n$ años es $\bar P^{\,n}$. (b) Si el estado persiste (el mismo durante los $n$ años), es $E[P_S^{\,n}]$, que en general difiere de $\bar P^{\,n}$.

**Demostración · [Teorema 9.27](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html#rf09-ciclo).** (a) La matriz a dos años es $E[P_{S_1}P_{S_2}]$, y por independencia $E[P_{S_1}]\,E[P_{S_2}]=\bar P^{\,2}$; por inducción, igual para $n$. (b) $E[P_S^2]-\bar P^{\,2}=E\bigl[(P_S-\bar P)^2\bigr]$, porque los términos cruzados se cancelan al tomar esperanza. Es una «varianza matricial» que no tiene por qué ser cero.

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

**Demostración · [Proposición 10.3](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-iv).** Sean $p_j=g_j/G$ y $q_j=b_j/B$, dos distribuciones sobre los tramos. Cada sumando es $(p_j-q_j)\ln(p_j/q_j)$, y $(x-y)\ln(x/y)\ge0$ para $x,y>0$ porque $x-y$ y $\ln(x/y)$ tienen el mismo signo; vale 0 solo si $x=y$. Para la segunda parte, escribe $\mathrm{IV}=\sum p_j\ln(p_j/q_j)+\sum q_j\ln(q_j/p_j)$. La **desigualdad de la suma logarítmica** (*log sum inequality*) dice que, para $a_1,a_2,c_1,c_2>0$, $a_1\ln\frac{a_1}{c_1}+a_2\ln\frac{a_2}{c_2}\ge(a_1+a_2)\ln\frac{a_1+a_2}{c_1+c_2}$: es la convexidad de $x\ln x$ aplicada a los puntos $a_i/c_i$ con pesos $c_i/(c_1+c_2)$. Aplicada con $(a,c)=(p,q)$ y con $(q,p)$, el tramo partido aporta al menos lo que aportaba junto.

∎

Por eso un IV alto con muchos tramos en la muestra de ajuste no prueba nada: partir más siempre lo sube, aunque sea ruido. En este caso, el uso tiene IV 0,166 con un corte en 40, 0,241 con tres y 0,273 con cinco. Como regla de oficio de la industria, sin base teórica, un IV menor que 0,02 no aporta, entre 0,1 y 0,3 es medio y mayor que 0,3 es fuerte.

**Proposición 10.4** (una regresión sobre el WoE). Si la única variable del modelo logístico es el WoE del tramo, $\operatorname{logit}P(\text{malo})=\beta_0+\beta_1w$, y hay al menos dos WoE distintos, la estimación de máxima verosimilitud es $\hat\beta_0=\ln(B/G)$ y $\hat\beta_1=-1$.

**Demostración · [Proposición 10.4](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-woe-logit).** La verosimilitud depende de $\beta$ a través de la probabilidad $\pi_j$ de cada tramo. Sin restricciones, cada $\pi_j$ que maximiza $b_j\ln\pi_j+g_j\ln(1-\pi_j)$ es la tasa observada $b_j/(g_j+b_j)$, es decir, $\operatorname{logit}\pi_j=\ln(b_j/g_j)=\ln(B/G)-w_j$. Esos valores los alcanza la recta con $\beta_0=\ln(B/G)$ y $\beta_1=-1$. Alcanza el máximo sin restricciones, así que es el máximo, y es único porque con dos WoE distintos la recta está determinada.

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

**Demostración · [Proposición 10.5](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-media).** La derivada de la log-verosimilitud respecto de $\beta_0$ es $\sum_i(y_i-\mathrm{PD}_i)$, y se anula en el máximo.

∎

Aquí las dos valen 3,6226 %. Ese acierto no dice nada de otra muestra, y es lo que habrá que medir.

### De la PD a los puntos

Un analista no quiere leer un 1,84 %. La **tarjeta de puntos** (*scorecard*) reescribe el logit en una escala lineal en el logaritmo de las odds de ser **bueno**. Se elige una convención con dos números: aquí, 600 puntos a 50 buenos por cada malo y **PDO** (*points to double the odds*, puntos que duplican las odds) igual a 20.

**Proposición 10.6** (la escala de puntos). Sean $\text{odds}_b=(1-\mathrm{PD})/\mathrm{PD}=e^{-\eta}$ y $S=O+F\ln\text{odds}_b$, con $F=\mathrm{PDO}/\ln2$ y $O=S_0-F\ln o_0$, donde $S_0$ puntos corresponden a las odds $o_0$. Entonces (a) $S=S_0$ si $\text{odds}_b=o_0$; (b) duplicar las odds suma exactamente PDO puntos; (c) $S=(O-F\beta_0)-\sum_kF\beta_kx_k$: cada variable aporta sus puntos por separado.

**Demostración · [Proposición 10.6](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-puntos).** (a) $S=S_0-F\ln o_0+F\ln o_0=S_0$. (b) $S(2\,\text{odds}_b)-S(\text{odds}_b)=F\ln2=\mathrm{PDO}$. (c) $\ln\text{odds}_b=-\eta=-\beta_0-\sum_k\beta_kx_k$; se multiplica por $F$ y se suma $O$.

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

y por independencia son $P(S_1>S_0)+\tfrac12P(S_1=S_0)$. Si $S_0$ tiene densidad $f_0$ y $S_1$ también es continua, $\mathrm{AUC}=\int\mathrm{TPR}(u)\,f_0(u)\,du=\int P(S_1>u)f_0(u)\,du=P(S_1>S_0)$.

∎

**Corolario 10.10** (el AUC solo ve el orden). Si $h$ es estrictamente creciente, $h(S)$ tiene la misma curva ROC, el mismo AUC, Gini y KS que $S$.

**Demostración · [Corolario 10.10](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-invariante).** $h(S_1)>h(S_0)$ si y solo si $S_1>S_0$, y el conjunto de pares $(\mathrm{FPR},\mathrm{TPR})$ es el mismo con los umbrales $h(u)$.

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

**Demostración · [Proposición 10.11](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-rangos).** Cada malo de rango $r$ tiene por debajo $r-1$ observaciones (con empates, medias). De ellas, las que son malos suman, entre todos los malos, $n_1(n_1-1)/2$ pares. Entonces $\sum(r-1)-n_1(n_1-1)/2=R_1-n_1(n_1+1)/2$ cuenta los pares malo-bueno bien ordenados, con medio por empate, y se divide por $n_1n_0$.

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
\mathrm{AR}=\frac{\pi/2+(1-\pi)\mathrm{AUC}-1/2}{(1-\pi/2)-1/2}=\frac{(1-\pi)(\mathrm{AUC}-1/2)}{(1-\pi)/2}=2\,\mathrm{AUC}-1.
$$

∎

*Diagrama: **KS y CAP.** A la izquierda, dónde se separan más las dos acumuladas. A la derecha, el 20 % de peor PD contiene el 51 % de los malos de la muestra de prueba.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-6))

**Proposición 10.13** (KS y AUC se acotan). Siempre $\mathrm{AUC}\le1-\frac12(1-\mathrm{KS})^2$. Si además la curva ROC es cóncava, $\mathrm{AUC}\ge\frac{1+\mathrm{KS}}2$, es decir, $\mathrm{Gini}\ge\mathrm{KS}$.

**Demostración · [Proposición 10.13](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-cotas).** Por [(10.5)](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#eq:rf10-ks), la curva está bajo $y=\min(1,x+\mathrm{KS})$; el área bajo esa poligonal es 1 menos el triángulo de lado $1-\mathrm{KS}$. Si es cóncava y pasa por $(f,f+\mathrm{KS})$, queda sobre los segmentos de $(0,0)$ a ese punto y de él a $(1,1)$, cuya área es $\frac12f(f+\mathrm{KS})+\frac12(1-f)(f+\mathrm{KS}+1)=\frac{1+\mathrm{KS}}2$.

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

**Demostración · [Proposición 10.15](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-hl-chi).** Con PD distintas dentro del grado, $O_g$ es suma de Bernoulli independientes; con los $p_i$ cercanos entre sí su varianza es cercana a $n_g\bar p_g(1-\bar p_g)$. Por el teorema central del límite, cada $Z_g=(O_g-n_g\bar p_g)/\sqrt{n_g\bar p_g(1-\bar p_g)}$ es aproximadamente $N(0,1)$, y los grupos son independientes. $H=\sum Z_g^2$ es aproximadamente $\chi^2_G$.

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

**Demostración · [Teorema 10.17](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-psi-kl).** $\mathrm{KL}(q\|p)+\mathrm{KL}(p\|q)=\sum q_j\ln\frac{q_j}{p_j}+\sum p_j\ln\frac{p_j}{q_j}=\sum(q_j-p_j)\ln\frac{q_j}{p_j}$, porque $\ln(p_j/q_j)=-\ln(q_j/p_j)$. Cada KL es no negativa: por Jensen con la función convexa $-\ln$, $\mathrm{KL}(q\|p)=E_q[-\ln(p/q)]\ge-\ln E_q[p/q]=-\ln\sum p_j=0$, con igualdad solo si $p/q$ es constante, es decir, $p=q$. La simetría es evidente en la suma, y al juntar clases se aplica a cada KL la desigualdad de la suma logarítmica de [Proposición 10.3](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-iv).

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

**Demostración · [Teorema 10.18](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-corte).** Una regla decide, para cada $x$, rechazar o aprobar, y la pérdida esperada es la esperanza de la pérdida condicional a $x$. Aprobar cuesta en promedio $c_{FN}\,p(x)$; rechazar, $c_{FP}(1-p(x))$. Se minimiza punto a punto: rechazar es mejor si $c_{FP}(1-p)<c_{FN}\,p$, es decir, $p>c_{FP}/(c_{FP}+c_{FN})$.

∎

Con 5 000 y 500, $t^*=1/11=9{,}09\,\%$. La regla solo vale si las PD están **calibradas**: otra razón para la sección anterior. Sobre la curva ROC, el óptimo está donde la pendiente es $c_{FP}(1-\pi)/(c_{FN}\,\pi)$ (ejercicio).

*Diagrama: **El costo por umbral.** El mínimo de la muestra está en 6,5 % y la regla da 9,1 %: 460 000 y 469 000 dólares. La curva es tan plana que con 98 malos esa diferencia es ruido.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-9))

Aprobar a todos cuesta 490 000 dólares; usar $t^*$, 469 000 (222 rechazados, 24 de ellos malos); el modelo ahorra poco, un 4 %. Si el margen perdido por un bueno rechazado fuera de 250, $t^*=4{,}76\,\%$ y el costo bajaría de 490 000 a 383 500. El valor de un modelo depende de los precios, no solo de su AUC.

## Desbalance y sesgo de selección: muestras con pocos malos e inferencia de rechazados

Los malos son pocos: 3,6 %. Un modelo que aprueba a todos acierta el 96,7 % de la muestra de prueba y no sirve: la **exactitud** (*accuracy*) engaña con clases desbalanceadas. El AUC y el KS no dependen de la proporción de buenos en la muestra. El costo sí, porque el número de falsos positivos crece con el de buenos: hay que calcularlo con la proporción real, o con las PD ya corregidas.

A veces se conservan todos los malos y solo una fracción $\gamma$ de los buenos.

**Teorema 10.19** (la corrección de la constante al submuestrear). Si cada bueno se conserva con probabilidad $\gamma$, sin mirar $x$, y todos los malos, entonces en la muestra resultante $\operatorname{logit}P'(\text{malo}\mid x)=\operatorname{logit}P(\text{malo}\mid x)-\ln\gamma$.

**Demostración · [Teorema 10.19](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-prior).** Sea $C$ el indicador de conservado. Por Bayes, $P(D=1\mid x,C=1)/P(D=0\mid x,C=1)=\dfrac{P(C=1\mid D=1)\,P(D=1\mid x)}{P(C=1\mid D=0)\,P(D=0\mid x)}$, porque la selección no depende de $x$ dado $D$. La razón de las $C$ es $1/\gamma$, y el logaritmo da el resultado.

∎

Las pendientes no cambian; la constante se corrige sumando $\ln\gamma$. En el caso, con $\gamma=0{,}0376$ quedan 430 créditos, la constante sale −0,224 y corregida −3,505, frente a −3,328 con todos los datos (y −3,55 en el generador). Esta es la corrección del ajuste con sucesos raros que discuten King y Zeng (2001).

### Sesgo de selección e inferencia de rechazados

El banco solo sabe si pagaron los que **aprobó**, pero el modelo se usará sobre **todos** los que piden. Es el **sesgo de selección** (*selection bias*); estimar lo que habrían hecho los rechazados se llama **inferencia de rechazados** (*reject inference*).

*Diagrama: **Quién se observa.** La regla anterior decide quién queda con resultado conocido, y el modelo nuevo hereda ese filtro.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#10-diagrama-10))

**Proposición 10.20** (cuándo la selección no sesga). Sea $A$ el indicador de aprobado. Si $A$ es independiente de $D$ dado $x$ (la regla solo usó variables que el modelo ve), entonces $P(D=1\mid x,A=1)=P(D=1\mid x)$.

**Demostración · [Proposición 10.20](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html#rf10-seleccion).** Es la definición de independencia condicional: $P(D=1,A=1\mid x)=P(D=1\mid x)P(A=1\mid x)$, y se divide por $P(A=1\mid x)>0$.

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

---

# Modelos de incumplimiento: estructurales y de intensidad

*Una empresa cotiza en bolsa, debe 100 millones y sus activos valen 150. Un modelo mira su balance y responde con una probabilidad de que no pueda pagar; otro no mira el balance y la lee en el precio de un seguro contra su impago. El capítulo construye los dos, demuestra sus fórmulas, deduce los activos a partir del precio de la acción y compara lo que cada uno dice del corto plazo.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los dos capítulos anteriores midieron el riesgo de un crédito con datos de muchos deudores: la [matriz de migración](https://aaramirez.github.io/mate-riesgo-financiero/09-perdida-esperada-y-migracion.html) y la [tarjeta de puntos](https://aaramirez.github.io/mate-riesgo-financiero/10-scoring-y-validacion.html). Para una empresa grande que cotiza en bolsa hay otra fuente, y muy rica: el mercado pone precio cada día a sus acciones y a su deuda. ¿Cómo se convierte ese precio en una **probabilidad de incumplimiento** (PD, *probability of default*)?

**Observación 11.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio, con 2 000 millones de dólares de activos; su director de riesgos, **Fausto Arismendi**, hace las preguntas. Aquí mira una empresa que cotiza en bolsa, sin nombre: sus activos valen 150 millones de dólares (M), debe 100 M que vencen en un año, la volatilidad de sus activos es 25 % anual y la tasa libre de riesgo, 4 %. En el mercado, protegerse contra su impago cuesta 150 puntos básicos al año.

> **Imagínalo así.** Dos formas de anticipar que una lámpara se apagará. Una abre la lámpara y mide cuánto filamento queda: cuando se agota, se apaga, y se sabe por qué. La otra no la abre; mira miles de lámparas y dice que cada hora hay una pequeña probabilidad de que falle. La primera explica; la segunda describe.

Esas son las dos familias del capítulo. Un modelo **estructural** (*structural model*) explica el incumplimiento con el balance de la empresa. Un modelo de **intensidad** (*intensity model*, o de forma reducida, *reduced-form*) lo trata como un suceso que llega a cierta velocidad.

*Diagrama: **Dos familias.** A la izquierda, el balance produce el incumplimiento; a la derecha, se calibra la velocidad a la que llega. KMV (por Kealhofer, McQuown y Vasicek) es la firma que llevó a la práctica el modelo de Merton, y un CDS (*credit default swap*, permuta de incumplimiento crediticio) es un seguro contra el impago cuyo precio se cotiza.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-1))

## El modelo de Merton: el patrimonio como opción de compra sobre los activos (Black-Scholes está en Finanzas cuantitativas)

En 1974, Robert Merton propuso el modelo estructural más simple. La empresa tiene **activos** de valor $V_t$ y una sola deuda: un bono sin cupones que paga $B$ en la fecha $T$. Lo que no es deuda es **patrimonio** (*equity*), de los accionistas. En $T$, si los activos alcanzan, se paga la deuda y los accionistas se quedan con el resto; si no alcanzan, los accionistas, con responsabilidad limitada, se van sin nada y los acreedores se quedan con los activos. El incumplimiento es el suceso $V_T<B$, y su indicador es $D=\mathbf 1\{V_T<B\}$.

**Proposición 11.2** (los pagos al vencimiento). En $T$ los accionistas reciben $E_T=\max(V_T-B,\,0)$ y los acreedores $\min(V_T,B)=B-\max(B-V_T,\,0)$.

**Demostración · [Proposición 11.2](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-pagos).** Si $V_T\ge B$ se paga $B$ y sobran $V_T-B\ge0$. Si $V_T<B$, los acreedores reciben $V_T$ y los accionistas 0. Las dos ramas son las fórmulas; además, $\min(V_T,B)+\max(V_T-B,0)=V_T$, y $\min(V_T,B)=B-\max(B-V_T,0)$.

∎

*Diagrama: **Quién cobra qué.** La deuda se aplana en 100; el patrimonio nace ahí.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-2))

El primer pago es el de una **opción de compra** (*call option*) sobre los activos con precio de ejercicio $B$. El segundo es un bono seguro de nominal $B$ menos una **opción de venta** (*put option*): quien presta a una empresa presta sin riesgo y, a la vez, regala a los accionistas el derecho a entregarle los activos en lugar de la deuda.

Para poner precio hace falta un modelo de $V$. Merton supone un **movimiento browniano geométrico** (*geometric Brownian motion*, ver [Procesos estocásticos](https://aaramirez.github.io/mate-procesos-estocasticos/11-movimiento-browniano.html)): $dV_t=\mu V_t\,dt+\sigma V_t\,dW_t$, de donde

$$
\ln V_T=\ln V_0+\Bigl(\mu-\tfrac12\sigma^2\Bigr)T+\sigma\sqrt T\,Z,\qquad Z\sim N(0,1).\tag{11.1}
$$

Para valorar se usa la **medida neutral al riesgo** (*risk-neutral measure*), bajo la cual la deriva $\mu$ se reemplaza por la tasa libre de riesgo $r$. La fórmula de Black-Scholes, que se deduce en [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html), da entonces el valor de hoy del patrimonio y de la deuda:

$$
E_0=V_0\,\Phi(d_1)-B e^{-rT}\Phi(d_2),\qquad F_0=V_0-E_0,\tag{11.2}
$$

$$
d_1=\frac{\ln(V_0/B)+(r+\sigma^2/2)T}{\sigma\sqrt T},\qquad d_2=d_1-\sigma\sqrt T.\tag{11.3}
$$

Aquí $F_0$ es el valor de mercado de la deuda. En el caso, $d_1=1{,}9069$, $d_2=1{,}6569$, $E_0=54{,}37$ y $F_0=95{,}63$ (M). La deuda sin riesgo valdría $100e^{-0{,}04}=96{,}08$: la diferencia, 0,45, es el precio de la opción de venta que los acreedores regalan.

## La PD de Merton, la distancia al incumplimiento y el diferencial de crédito

**Teorema 11.3** (PD de Merton). Con [(11.1)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-gbm), la probabilidad de que $V_T<B$ es

$$
\text{PD}=\Phi(-\text{DD}),\qquad \text{DD}=\frac{\ln(V_0/B)+(\mu-\sigma^2/2)\,T}{\sigma\sqrt T}.\tag{11.4}
$$

**Demostración · [Teorema 11.3](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-pd).** El logaritmo es creciente, así que $\{V_T<B\}=\{\ln V_T<\ln B\}$. Por [(11.1)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-gbm) eso es

$$
\sigma\sqrt T\,Z<\ln(B/V_0)-(\mu-\sigma^2/2)T,
$$

o sea, $Z<-\text{DD}$. Como $Z$ es normal estándar, la probabilidad es $\Phi(-\text{DD})$.

∎

DD es la **distancia al incumplimiento** (*distance to default*): cuántas desviaciones separan el logaritmo esperado de los activos del logaritmo de la deuda. Con $\mu=r$, DD es exactamente $d_2$ y la PD es neutral al riesgo: en el caso, $\text{DD}=1{,}6569$ y $\text{PD}=4{,}88\,\%$. Para la probabilidad **real** hace falta la deriva real $\mu$; si es mayor que $r$, la PD real es menor. La deriva es muy difícil de estimar, y por eso las dos se confunden con facilidad: decir siempre cuál es.

*Diagrama: **La distancia al incumplimiento.** El área sombreada es la PD; la flecha, la distancia en desviaciones.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-3))

El **diferencial de crédito** (*credit spread*) $s$ es cuánto más rinde la deuda de la empresa que la deuda sin riesgo: se define por $F_0=Be^{-(r+s)T}$.

**Proposición 11.4** (el diferencial de Merton). Sea $\ell=1-E[V_T/B\mid V_T<B]$ la pérdida media, como fracción de $B$, cuando hay incumplimiento (bajo la medida neutral). Entonces

$$
s=-\frac1T\ln\bigl(1-\text{PD}\cdot\ell\bigr),\qquad \ell=1-\frac{V_0e^{rT}\,\Phi(-d_1)}{B\,\Phi(-d_2)}.\tag{11.5}
$$

**Demostración · [Proposición 11.4](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-dif).** La deuda vale $F_0=e^{-rT}E[\min(V_T,B)]=Be^{-rT}\bigl(1-E[(1-V_T/B)\,D]\bigr)$, y el paréntesis es $1-\text{PD}\cdot\ell$. Tomando logaritmos en $F_0=Be^{-(r+s)T}$ sale la primera fórmula. Para $\ell$ falta $E[V_T D]$. Escribiendo $V_T=V_0e^{(r-\sigma^2/2)T+\sigma\sqrt T Z}$ y $D=\mathbf 1\{Z<-d_2\}$, con $\phi$ la densidad normal,

$$
E[V_TD]=V_0e^{rT}\int_{-\infty}^{-d_2}e^{-\sigma^2T/2+\sigma\sqrt T z}\phi(z)\,dz=V_0e^{rT}\int_{-\infty}^{-d_2}\phi(z-\sigma\sqrt T)\,dz,
$$

porque al completar el cuadrado el integrando es $\phi(z-\sigma\sqrt T)$. El resultado es $V_0e^{rT}\Phi(-d_2-\sigma\sqrt T)=V_0e^{rT}\Phi(-d_1)$. Como $E[V_T\mid D=1]=E[V_TD]/\text{PD}$ y $\text{PD}=\Phi(-d_2)$, sale $\ell$.

∎

> **Laboratorio interactivo: Merton en vivo: mueve el valor de los activos, su volatilidad y la deuda y mira la distancia al incumplimiento y la PD**
>
> Arranca en la empresa del caso. **Apuesta antes**: con la volatilidad en 40 % en lugar de 25 %, ¿el patrimonio sube, baja o no cambia? Después mueve la deriva $\mu$ y mira qué cifra cambia y cuál no.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-1

En el caso, $s=46{,}5$ puntos básicos (pb; 1 pb es 0,01 %). La PD neutral es 4,88 %, pero la pérdida media dado el incumplimiento es apenas 9,5 % del nominal: cuando la empresa falla en este modelo, sus activos valen en promedio 90,5 de los 100 que debe.

> **En la práctica.** Las agencias y los proveedores de datos calculan distancias al incumplimiento sobre miles de empresas cotizadas cada día, y los bancos las usan como **señal de alerta temprana** (*early warning*): no reemplazan la calificación interna, pero suelen moverse antes, porque el precio de la acción se mueve antes que el balance.

## KMV: el valor y la volatilidad de los activos desde el precio de la acción, y la frecuencia esperada de incumplimiento

El modelo pide $V_0$ y $\sigma$, que no se observan: ninguna bolsa cotiza «los activos». Sí se observan el valor de mercado del patrimonio (precio por número de acciones), $E_0$, y su volatilidad, $\sigma_E$. La firma **KMV** (de Kealhofer, McQuown y Vasicek), comprada por Moody's en 2002, hizo de invertir el modelo un producto.

**Proposición 11.5** (volatilidad del patrimonio). En el modelo de Merton, $\sigma_E\,E_0=\Phi(d_1)\,\sigma\,V_0$.

**Demostración · [Proposición 11.5](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-se).** El patrimonio es una función suave $E=C(V_t,t)$ del valor de los activos. Por la fórmula de Itô, $dE=(\dots)\,dt+\dfrac{\partial C}{\partial V}\,\sigma V_t\,dW_t$, y la delta de la opción de compra es $\partial C/\partial V=\Phi(d_1)$. Por otra parte, si el patrimonio tiene volatilidad $\sigma_E$, su término aleatorio es $\sigma_E E\,dW_t$. Igualando los coeficientes de $dW_t$ en $t=0$ sale la relación.

∎

Junto con [(11.2)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-call) son **dos ecuaciones con dos incógnitas**, $V_0$ y $\sigma$, y se resuelven con un método numérico. La volatilidad del patrimonio es mayor que la de los activos por el **apalancamiento** (*leverage*): los accionistas absorben primero las oscilaciones de un activo más grande que ellos. En el caso, $\sigma_E=\Phi(1{,}9069)\cdot0{,}25\cdot150/54{,}37=67{,}0\,\%$.

*Diagrama: **El procedimiento de KMV**, desde el precio de la acción hasta la frecuencia de impago.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-4))

El último paso se aparta de la fórmula. En la práctica de KMV, la deuda relevante no es el total sino un **punto de impago** (*default point*), que queda entre la deuda de corto plazo y la deuda total; la regla que suele atribuirse a Moody's KMV es la deuda de corto plazo más la mitad de la de largo plazo. Y la DD no se convierte en PD con $\Phi$, sino con una tabla empírica: de las empresas que alguna vez estuvieron a esa distancia, ¿qué fracción incumplió en el año siguiente? Esa es la **frecuencia esperada de incumplimiento** (EDF, *expected default frequency*). La normal subestima las colas, y la base histórica las trae; como es propiedad del proveedor, aquí no se reproduce.

Bharath y Shumway compararon la DD con una versión ingenua, sin resolver el sistema, y hallaron que lo útil es la forma de la fórmula más que su solución exacta: una señal ingenua bien construida predice incluso algo mejor.

> **Laboratorio interactivo: Del precio de la acción a los activos: resuelve el sistema de dos ecuaciones de KMV y mira cómo cambia la PD con la volatilidad de la acción**
>
> Arranca en el patrimonio 54,37 y $\sigma_E=67{,}0\,\%$ de la empresa del caso, y el laboratorio devuelve sus activos. **Apuesta antes**: si la acción se vuelve más nerviosa ($\sigma_E=90\,\%$) sin cambiar de precio, ¿qué pasa con el valor de los activos que se deduce?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-2

### Práctica (en la terminal): Calcula la distancia al incumplimiento de American Airlines durante 2020 con su capitalización y su deuda públicas

Trabajas en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html). El precio sale sin registro del servicio de gráficos de Yahoo. La deuda y las acciones están escritas en el programa, tomadas de los informes que la empresa entrega al regulador estadounidense (formularios 10-K y 10-Q, públicos en EDGAR (*Electronic Data Gathering, Analysis, and Retrieval*, el archivo electrónico de la comisión de valores de ese país, la **SEC** o *Securities and Exchange Commission*)).

1. Activa el entorno y descarga el módulo de datos, que solo se usa si Yahoo falla.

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

2. Guarda este programa como `kmv_aal.py`.

```
"""Cap. 11: distancia al incumplimiento de American Airlines a fin de cada mes de 2019-12 a 2020-12. Uso: python kmv_aal.py"""
import json
import urllib.request
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import optimize, stats

N = stats.norm
# Balance al 31-12-2019 (informe anual 10-K de 2019), millones de dólares: deuda y arrendamientos financieros
CORRIENTE, LARGO = 2_861, 21_454
# Acciones en circulación (millones) según las portadas de los informes 10-Q y 10-K, desde la fecha de cada portada
ACCIONES = {"2019-10-18": 438.1, "2020-02-14": 426.1, "2020-04-24": 422.9,
            "2020-07-17": 508.6, "2020-10-16": 508.6}
R, T = 0.01, 1.0      # tasa libre de riesgo supuesta y horizonte de un año
VENTANA = 63          # días hábiles para la volatilidad de la acción (unos tres meses)
URL = ("https://query1.finance.yahoo.com/v8/finance/chart/AAL"
       "?period1=1546300800&period2=1609459200&interval=1d")

def precios():
    """Cierres diarios 2019-2020. Si Yahoo no responde, usa una serie de sustitución y lo dice."""
    local = Path("aal.csv")
    if local.exists():
        return pd.read_csv(local, index_col=0, parse_dates=True)["cierre"]
    try:
        pedido = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
        res = json.load(urllib.request.urlopen(pedido, timeout=30))["chart"]["result"][0]
        fechas = pd.to_datetime(res["timestamp"], unit="s").normalize()
        p = pd.Series(res["indicators"]["quote"][0]["close"], index=fechas, name="cierre").dropna()
        p.to_csv(local)
        return p
    except Exception as error:
        import rf
        print(f"Yahoo no respondió ({error}). SUSTITUTO: índice de EE. UU. del curso, no es American Airlines.")
        d = rf.indices()
        fechas = pd.to_datetime(d.iloc[:, 0])
        sem = pd.Series(d["eeuu"].values, index=fechas)["2019":"2020"]
        return (28.68 * (1 + sem).cumprod()).rename("cierre")

def resolver(E, sE, B):
    """Halla el valor V y la volatilidad s de los activos con las dos ecuaciones de Merton."""
    def ecuaciones(x):
        V, s = x
        d1 = (np.log(V / B) + (R + s * s / 2) * T) / (s * np.sqrt(T))
        d2 = d1 - s * np.sqrt(T)
        return [V * N.cdf(d1) - B * np.exp(-R * T) * N.cdf(d2) - E,
                N.cdf(d1) * V * s - sE * E]
    V, s = optimize.fsolve(ecuaciones, [E + B * np.exp(-R * T), sE * E / (E + B)], xtol=1e-12)
    if max(abs(np.array(ecuaciones([V, s])))) > 1e-6 * E:
        raise RuntimeError("fsolve no convergió")
    d2 = (np.log(V / B) + (R - s * s / 2) * T) / (s * np.sqrt(T))
    return V, s, d2

p = precios()
rend = np.log(p).diff()
paso = 252 if len(p) > 200 else 52            # datos diarios o semanales
ventana = VENTANA if paso == 252 else 13
sE_serie = rend.rolling(ventana).std() * np.sqrt(paso)

puntos = {"toda la deuda": CORRIENTE + LARGO, "punto KMV": CORRIENTE + LARGO / 2}
filas = []
meses = [p[: str(m)].index[-1] for m in pd.period_range("2019-12", "2020-12", freq="M")]
for dia in meses:
    n = [v for f, v in ACCIONES.items() if pd.Timestamp(f) <= dia][-1]
    E, sE = p[dia] * n, sE_serie[dia]
    fila = {"fecha": dia.date(), "precio": p[dia], "patrimonio": E, "sigma_E": sE}
    for nombre, B in puntos.items():
        V, s, dd = resolver(E, sE, B)
        fila[f"V ({nombre})"], fila[f"sigma_V ({nombre})"] = V, s
        fila[f"DD ({nombre})"], fila[f"PD ({nombre})"] = dd, N.cdf(-dd)
    filas.append(fila)
t = pd.DataFrame(filas).set_index("fecha")
print(t[["precio", "patrimonio", "sigma_E", "DD (toda la deuda)", "PD (toda la deuda)",
         "DD (punto KMV)", "PD (punto KMV)"]].round(3).to_string())
print(t[["V (punto KMV)", "sigma_V (punto KMV)"]].round(3).iloc[[0, 3, -1]].to_string())

fig, ejes = plt.subplots(2, 1, figsize=(8, 6), sharex=True)
ejes[0].plot(p["2019-12":"2020-12"])
ejes[0].set_ylabel("cierre (dólares)")
for nombre in puntos:
    ejes[1].plot(pd.to_datetime(t.index), t[f"PD ({nombre})"] * 100, marker="o", label=nombre)
ejes[1].set_ylabel("PD a un año (%)")
ejes[1].legend()
plt.tight_layout()
plt.savefig("kmv_aal.png", dpi=120)
plt.show()
```

3. Córrelo.

```
# Windows
python kmv_aal.py

# macOS y Linux
python3 kmv_aal.py
```

**Qué observar:** la acción cierra 2019 en 28,68 dólares y con el punto KMV la DD es 4,38 (PD casi nula). En marzo, con el precio en 12,19 y la volatilidad de la acción en 125 %, la DD cae a 0,26 (PD 40 %); el peor mes es mayo (DD −0,08, PD 53 %; con toda la deuda, 57 %). En diciembre vuelve a 1,87 (PD 3 %) aunque el precio sigue cerca de la mitad: la volatilidad bajó. La empresa no dejó de pagar en 2020 y recibió ayudas públicas por la pandemia: la PD de Merton es neutral al riesgo, usa la deuda de fines de 2019 y no sabe nada de rescates. Prueba `VENTANA = 126`: en marzo la PD baja de 40 % a 18 %, porque la ventana larga tarda en ver la crisis, y en septiembre todavía marca 24 %.

## Modelos de primer paso: Black y Cox y la barrera

Merton solo mira el día $T$. Pero muchos contratos de deuda tienen **cláusulas** (*covenants*) que permiten a los acreedores intervenir antes, si la situación se deteriora. En 1976 Black y Cox propusieron un modelo de **primer paso** (*first-passage model*): la empresa incumple la primera vez que $V_t$ toca una barrera $H$, y también si al vencer no alcanza para pagar $B$. Sea $\tau=\inf\{t:V_t\le H\}$ ese primer instante.

*Diagrama: **Lo que Merton no ve.** Un camino toca la barrera y se recupera; para Merton no pasó nada.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-5))

> **Laboratorio interactivo: Primer paso: simula con semilla trayectorias del valor de los activos con una barrera y compara la PD con la de Merton**
>
> Arranca con la barrera en la deuda. **Apuesta antes** de ver las que tocan: ¿por cuánto se multiplica la PD? Después baja la barrera, cambia las revisiones al año y activa el puente browniano.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-3

La fórmula exacta sale del **principio de reflexión** (*reflection principle*), que para un browniano sin deriva es casi un dibujo.

**Lema 11.6** (reflexión). Sea $W$ un browniano estándar, $\sigma>0$, $a\le0$ y $y\ge a$. Entonces

$$
P\Bigl(\min_{t\le T}\sigma W_t\le a,\ \sigma W_T\ge y\Bigr)=P\bigl(\sigma W_T\le 2a-y\bigr).\tag{11.6}
$$

**Demostración · [Lema 11.6](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-reflexion).** Sea $\tau_a$ el primer instante con $\sigma W=a$, un tiempo de parada. En el suceso $\{\tau_a\le T\}$, el incremento $\sigma(W_T-W_{\tau_a})$ es, por la propiedad fuerte de Markov, independiente del pasado hasta $\tau_a$ y simétrico. Reemplazarlo por su opuesto no cambia las probabilidades: el valor final pasa de $\sigma W_T$ a $2a-\sigma W_T$. Así, $P(\tau_a\le T,\ \sigma W_T\ge y)=P(\tau_a\le T,\ \sigma W_T\le 2a-y)$. Como $2a-y\le a$, terminar en $\sigma W_T\le 2a-y$ obliga, por continuidad, a haber pasado por $a$, y la condición $\tau_a\le T$ sobra.

∎

*Diagrama: **Reflejar la cola del camino** después del primer contacto da otro camino igual de probable.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-6))

**Teorema 11.7** (PD de primer paso). Sea $X_t=\ln(V_t/V_0)=mt+\sigma W_t$ con $m=\mu-\sigma^2/2$, $H<V_0$, $H\le B$, $a=\ln(H/V_0)$ y $b=\ln(B/V_0)$. La probabilidad de tocar $H$ antes de $T$ o terminar bajo $B$ es

$$
\text{PD}=\Phi\!\Bigl(\frac{b-mT}{\sigma\sqrt T}\Bigr)+\Bigl(\frac{H}{V_0}\Bigr)^{2m/\sigma^2}\Phi\!\Bigl(\frac{2a-b+mT}{\sigma\sqrt T}\Bigr).\tag{11.7}
$$

**Demostración · [Teorema 11.7](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-primer-paso).** Se parte en dos sucesos disjuntos: $\{X_T<b\}$, cuya probabilidad es el primer término, y $A=\{\min X\le a,\ X_T\ge b\}$. Por el teorema de Girsanov (se cita), la ley de $X$ es la de $\sigma W$ bajo una medida $Q$, ponderada por la densidad $\exp(mX_T/\sigma^2-m^2T/(2\sigma^2))$, que solo depende del valor final. Bajo $Q$, [Lema 11.6](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-reflexion) dice que $Q(\min X\le a,\ X_T\ge y)=Q(X_T\ge y-2a)$, de modo que la densidad de $X_T$ en el suceso es la de $N(0,\sigma^2T)$ evaluada en $y-2a$, que se escribe $\varphi(y-2a)$. Entonces

$$
P(A)=\int_b^\infty \exp\!\Bigl(\frac{my}{\sigma^2}-\frac{m^2T}{2\sigma^2}\Bigr)\varphi(y-2a)\,dy.
$$

El exponente total se reagrupa como $-(y-2a-mT)^2/(2\sigma^2T)+2am/\sigma^2$. La integral es $e^{2am/\sigma^2}$ por la probabilidad de que una $N(2a+mT,\sigma^2T)$ supere $b$, y $e^{2am/\sigma^2}=(H/V_0)^{2m/\sigma^2}$.

∎

Con $H=B=100$, $\mu=r$ y los datos del caso, los dos términos son $4{,}88\,\%$ (Merton) y $5{,}02\,\%$: la PD de primer paso es **9,90 %**, 2,03 veces la de Merton. Si la barrera baja a 90 queda en 5,53 %, y a 60 es casi la de Merton. La posición de la barrera, que no se ve en el balance, decide la cifra: es un parámetro que se calibra.

La simulación enseña otra trampa: un camino revisado solo en fechas discretas puede cruzar la barrera entre dos revisiones sin que se note. Con 250 revisiones la PD simulada es 9,07 %; con el **puente browniano** (*Brownian bridge*), que suma la probabilidad de haber cruzado entre dos puntos, 9,80 % (semilla 2026). Los detalles están en [Simulación, cap. 6](https://aaramirez.github.io/mate-simulacion/06-simular-procesos.html).

## Modelos de intensidad: la tasa de riesgo, la función de supervivencia y la PD con intensidad constante y por tramos (el proceso de Poisson está en Procesos estocásticos)

Ahora se abandona el balance. Sea $\tau$ el instante del incumplimiento, una variable positiva con densidad $f$, y $S(t)=P(\tau>t)$ su **función de supervivencia** (*survival function*).

**Definición 11.8** (tasa de riesgo). La **tasa de riesgo** o **intensidad** (*hazard rate*, *default intensity*) es

$$
\lambda(t)=\lim_{h\to0}\frac{P(t<\tau\le t+h\mid\tau>t)}{h}=\frac{f(t)}{S(t)}.\tag{11.8}
$$

$\lambda(t)\,h$ es la probabilidad de incumplir en los próximos $h$ años **si hoy sigue viva**. Es una velocidad, no una probabilidad: puede pasar de 1.

> **Laboratorio interactivo: Supervivencia: mueve la intensidad por tramos y mira la función de supervivencia y la PD acumulada**
>
> Arranca con $\lambda=2\,\%$ en los tres tramos. **Apuesta antes**: con 20 % al año durante cinco años, ¿la PD a 5 años está cerca de 100 %, de 63 % o de 50 %? Después arma una curva que suba y otra que baje.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-4

**Teorema 11.9** (de la intensidad a la supervivencia). Si $S(t)>0$,

$$
S(t)=\exp\!\Bigl(-\int_0^t\lambda(u)\,du\Bigr),\qquad \text{PD}(t)=1-S(t).\tag{11.9}
$$

**Demostración · [Teorema 11.9](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-surv).** Como $S'=-f$, se tiene $(\ln S)'=S'/S=-f/S=-\lambda$. Integrando de 0 a $t$ con $S(0)=1$, $\ln S(t)=-\int_0^t\lambda$.

∎

*Diagrama: **De la tasa a la probabilidad**, y de vuelta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-7))

Con $\lambda$ **constante**, $\tau$ es exponencial: $S(t)=e^{-\lambda t}$ y la PD a $t$ años es $1-e^{-\lambda t}$. Es el primer salto de un [proceso de Poisson](https://aaramirez.github.io/mate-procesos-estocasticos/03-proceso-de-poisson.html), y no tiene memoria: la probabilidad de caer el próximo año es la misma a los diez años que al primero. Con $\lambda=2\,\%$, la de la contraparte del swap del [cap. 14](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html), la PD a un año es 1,98 % y a cinco, 9,52 %.

Con **intensidad por tramos** (*piecewise constant*), $\int\lambda$ es una suma de rectángulos. Con 1 % el primer año, 2 % los años 2 y 3 y 4 % los años 4 y 5: $S(1)=0{,}9900$, $S(3)=0{,}9512$ y $S(5)=0{,}8781$. La PD **marginal** del tramo, $S(3)-S(5)=7{,}31\,\%$, es la de incumplir entre los años 3 y 5 vista desde hoy; la **condicional**, $1-S(5)/S(3)=7{,}69\,\%$, la de quien llega vivo al año 3.

## El triángulo del crédito, diferencial ≈ intensidad × LGD, y la intensidad implícita en los CDS

Un **CDS** (*credit default swap*, permuta de incumplimiento crediticio) es un seguro contra el impago de una empresa, llamada de referencia. El comprador paga cada año el diferencial $s$ sobre un nominal; si la empresa incumple, cobra la **pérdida dado el incumplimiento** (LGD, *loss given default*) por el nominal y deja de pagar.

*Diagrama: **Las dos patas de un CDS**: la prima y la protección. El diferencial justo las iguala.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-8))

> **Laboratorio interactivo: Triángulo del crédito: mueve el diferencial de un CDS y la LGD y mira la intensidad y la PD implícitas**
>
> Arranca en los 150 pb y la LGD de 60 % de la empresa del caso. **Apuesta antes**: si la LGD supuesta baja a 30 % con el mismo diferencial, ¿qué hace la PD a 5 años?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-5

**Teorema 11.10** (triángulo del crédito). Sea $\tau$ exponencial de intensidad $\lambda$, LGD constante y tasa $r$, ambas independientes de $\tau$, y la prima pagada de forma continua hasta $\min(\tau,T)$. El diferencial justo, para cualquier plazo $T$, es

$$
s=\lambda\cdot\text{LGD}.\tag{11.10}
$$

**Demostración · [Teorema 11.10](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-triangulo).** La pata de la prima vale $s\int_0^Te^{-rt}P(\tau>t)\,dt=s\int_0^Te^{-(r+\lambda)t}dt$ por unidad de nominal. La pata de la protección paga LGD en $\tau$ si $\tau\le T$, con densidad $\lambda e^{-\lambda t}$: vale $\text{LGD}\int_0^Te^{-rt}\lambda e^{-\lambda t}dt=\lambda\,\text{LGD}\int_0^Te^{-(r+\lambda)t}dt$. Las integrales son iguales, así que igualar las patas da $s=\lambda\,\text{LGD}$.

∎

Con pagos discretos la relación es aproximada: por eso se escribe «≈». Los tres vértices, diferencial, intensidad y LGD, son el **triángulo del crédito** (*credit triangle*): con dos se obtiene el tercero. En la práctica, un CDS cotiza $s$; se **supone** una LGD (60 % es una convención frecuente para deuda sin garantía) y se despeja $\lambda$. Esa $\lambda$ es la **intensidad implícita** (*implied intensity*), neutral al riesgo.

En el caso, $\lambda=0{,}015/0{,}60=2{,}5\,\%$: la PD implícita es 2,47 % a un año y 11,75 % a cinco. ¿No decía Merton 4,88 % a un año? Las dos cifras salen de la misma empresa. El diferencial solo fija el producto PD × LGD: el CDS da 60 % de LGD y una PD menor, mientras que Merton, que calcula su propia pérdida (9,5 %), necesita una PD mayor para llegar apenas a 46,5 pb. El mercado cobra 150: el modelo de Merton, tal como está, explica menos de un tercio.

Con varios plazos se arma una **curva de intensidad por tramos**: se despeja $\lambda$ del primer plazo, luego la del segundo dejando fija la primera, y así sucesivamente (*bootstrapping* de la curva). El [modelo estándar](https://www.cdsmodel.com/) de la **ISDA** (*International Swaps and Derivatives Association*, la asociación del mercado de derivados) trabaja con intensidades constantes entre vencimientos.

## Intensidad estocástica y procesos de Cox, a nivel de idea

Con $\lambda$ determinista, el diferencial de una empresa solo se mueve porque el plazo se acorta. En los mercados sube y baja con las noticias. La salida es que la intensidad sea ella misma aleatoria.

**Definición 11.11** (proceso de Cox). En un **proceso de Cox** (*Cox process*, o Poisson doblemente estocástico) primero se sortea un camino de intensidad $\lambda_t$ y, dado ese camino, el incumplimiento es el primer salto de un Poisson no homogéneo con esa tasa. Entonces $P(\tau>t\mid\lambda)=\exp\bigl(-\int_0^t\lambda_u\,du\bigr)$.

**Proposición 11.12** (supervivencia de Cox)

$$
S(t)=E\Bigl[e^{-\int_0^t\lambda_u du}\Bigr]\ \ge\ e^{-\int_0^tE[\lambda_u]\,du}.\tag{11.11}
$$

**Demostración · [Proposición 11.12](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-cox-s).** La igualdad es la regla de la probabilidad total, promediando sobre los caminos la supervivencia condicional. La desigualdad es la de Jensen: $x\mapsto e^{-x}$ es convexa, así que $E[e^{-\int\lambda}]\ge e^{-E[\int\lambda]}$, y $E\int\lambda=\int E\lambda$.

∎

Un ejemplo de juguete: si la economía queda, con igual probabilidad, tranquila ($\lambda=1\,\%$) o en crisis ($\lambda=4\,\%$), la supervivencia a 5 años es $\tfrac12(e^{-0{,}05}+e^{-0{,}20})=0{,}8850$, algo más que la de su intensidad media de 2,5 %, $0{,}8825$. La incertidumbre sobre la intensidad no es lo mismo que la intensidad media.

*Diagrama: **Dos caminos de la intensidad** y la supervivencia que implica cada uno.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-9))

Para $\lambda_t$ se usan procesos que no se vuelven negativos, como el de raíz cuadrada de Cox, Ingersoll y Ross. Lo más útil del proceso de Cox es la dependencia entre deudores: si todas las intensidades dependen de un mismo factor, los incumplimientos se agrupan. El [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html) y el [cap. 13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html) toman la idea por otro camino.

## Estructurales frente a intensidad: por qué Merton subestima los diferenciales de corto plazo

Los dos enfoques se parecen poco en el plazo corto, y ahí se ve lo que cada uno supone.

> **Laboratorio interactivo: Corto plazo: compara la estructura temporal del diferencial en Merton y en un modelo de intensidad cerca del plazo cero**
>
> Arranca en la empresa del caso y una intensidad de 2,5 %. **Apuesta antes**: ¿cuánto vale el diferencial de Merton a un mes? Después baja los activos hasta 90, bajo la deuda.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-lab-6

**Proposición 11.13** (el plazo corto en Merton). Si $V_0>B$, el diferencial de Merton cumple $s(T)\to0$ cuando $T\to0$.

**Demostración · [Proposición 11.13](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-corto).** Por [Proposición 11.4](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#rf11-dif), $s=-\ln(1-x)/T$, con $x=\text{PD}\cdot\ell\le\text{PD}=\Phi(-d_2)$. Sea $c=\ln(V_0/B)/(2\sigma)>0$; para $T$ pequeño, $d_2\ge c/\sqrt T$. La cota de la cola normal $\Phi(-z)\le\tfrac12e^{-z^2/2}$, para $z\ge0$, da $x\le\tfrac12e^{-c^2/(2T)}$. Como $-\ln(1-x)\le2x$ si $x\le\tfrac12$, queda $s(T)\le e^{-c^2/(2T)}/T$, que tiende a 0.

∎

La razón es la continuidad: el browniano no salta. Si hoy los activos valen 150 y la deuda es 100, caer un tercio en un día es, en este modelo, prácticamente imposible. El mercado, en cambio, cobra diferenciales positivos a plazos cortos aun a empresas sanas, porque las malas noticias llegan de golpe. En un modelo de intensidad, [(11.10)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-triangulo) da $\lambda\,\text{LGD}>0$ desde el primer instante: el incumplimiento es una **sorpresa**.

*Diagrama: **La estructura temporal.** Merton arranca en cero y nunca alcanza la recta plana de 150 pb: su máximo ronda los 108.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#11-diagrama-10))

En cifras, para la empresa del caso: a 3 meses Merton da 0,7 pb; a un año, 46,5; a cinco, 107,5. La intensidad de 2,5 % con LGD 60 % da 150 siempre. Los modelos estructurales se han corregido por tres vías: añadir **saltos** al valor de los activos (como en el modelo de Zhou), hacer **incierta la barrera** o suponer que el mercado ve el balance con **ruido**. Duffie y Lando mostraron que, con información incompleta, un modelo estructural se comporta como uno de intensidad: el diferencial de corto plazo deja de ser cero.

|  | Estructural (Merton, Black y Cox) | Intensidad (Jarrow y Turnbull, Cox) |
|---|---|---|
| Explica el porqué del impago | sí, con el balance | no |
| Datos | acción y balance | precios de deuda o CDS |
| Ajusta los precios observados | mal, sobre todo en plazos cortos | por construcción |
| Uso natural | alerta temprana, comparar empresas | valorar derivados de crédito y el riesgo de contraparte |

El [cap. 14](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html) usa la intensidad para el ajuste por riesgo de contraparte, y el [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html) toma de Merton el umbral de cada deudor en una cartera.

> **En la práctica.** Las bibliotecas libres traen las dos piezas: QuantLib construye curvas de intensidad a partir de cotizaciones de CDS y el motor [Open Source Risk Engine](https://www.opensourcerisk.org/) las usa en la valoración. En Python, el sistema de KMV se resuelve con [`scipy.optimize.fsolve`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.fsolve.html), como en la práctica.

## Ejercicios

**Ejercicio 11.1** ★☆☆. Supón que los activos de la empresa del caso tienen una deriva real $\mu=10\,\%$ (dato hipotético). Calcula la DD y la PD reales a un año y compáralas con las neutrales.

**Pista.** Usa [(11.4)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-pd) con $\mu$ en lugar de $r$.

**Solución.** $\text{DD}=(\ln1{,}5+0{,}10-0{,}03125)/0{,}25=1{,}897$ y $\text{PD}=\Phi(-1{,}897)=2{,}89\,\%$, frente a 4,88 % neutral.

**Ejercicio 11.2** ★☆☆. La contraparte del swap tiene $\lambda=2\,\%$. ¿Cuál es la probabilidad de que incumpla en el segundo año, vista desde hoy, y si llega viva al año 1?

**Pista.** Compara $S(1)-S(2)$ con $1-S(2)/S(1)$.

**Solución.** $S(1)-S(2)=e^{-0{,}02}-e^{-0{,}04}=1{,}94\,\%$. Condicionada a llegar viva, $1-e^{-0{,}02}=1{,}98\,\%$, igual que el primer año: la exponencial no tiene memoria.

**Ejercicio 11.3** ★★☆. Verifica con $\text{PD}=4{,}877\,\%$ y $\ell=9{,}512\,\%$ el diferencial de Merton del caso, y calcula el valor medio de los activos cuando la empresa incumple.

**Pista.** Usa [(11.5)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-dif) con $T=1$.

**Solución.** $s=-\ln(1-0{,}04877\cdot0{,}09512)=-\ln(1-0{,}004639)=46{,}5$ pb. El valor medio condicional es $B(1-\ell)=90{,}49$.

**Ejercicio 11.4** ★★☆. Un CDS de 150 pb paga la prima una vez al año, al final, solo si no hubo incumplimiento, y la protección se liquida al final del año del incumplimiento. Demuestra que, con intensidad constante, $s=\text{LGD}(e^{\lambda}-1)$ para cualquier plazo y tasa, y despeja $\lambda$ con LGD 60 %.

**Pista.** Escribe las dos patas como sumas sobre los años $i$ y compara los términos.

**Solución.** La prima vale $s\sum_ie^{-ri}S(i)$ y la protección $\text{LGD}\sum_ie^{-ri}\bigl(S(i-1)-S(i)\bigr)$. Con $S(i)=e^{-\lambda i}$, $S(i-1)-S(i)=S(i)(e^\lambda-1)$, así que las sumas son proporcionales y $s=\text{LGD}(e^\lambda-1)$. Con 150 pb, $\lambda=\ln(1{,}025)=2{,}469\,\%$; con $\lambda=2{,}5\,\%$ el diferencial sería 151,9 pb.

**Ejercicio 11.5** ★★☆. Supón un CDS a 1 año de 100 pb y otro a 3 años de 180 pb, con LGD 60 %, prima continua y tasa cero (datos hipotéticos). Halla $\lambda$ por tramos y la PD a 3 años.

**Pista.** El primer tramo sale del triángulo. Para el segundo, iguala $0{,}018\int_0^3S$ con $0{,}6\,(1-S(3))$ y resuelve numéricamente.

**Solución.** $\lambda_1=0{,}01/0{,}6=1{,}667\,\%$. Con $S(t)=e^{-\lambda_1}e^{-\lambda_2(t-1)}$ para $t>1$, la ecuación da $\lambda_2=3{,}70\,\%$ y $\text{PD}(3)=1-e^{-\lambda_1-2\lambda_2}=8{,}66\,\%$. La segunda intensidad es mayor que $0{,}018/0{,}6=3\,\%$, porque debe compensar el primer año barato.

**Ejercicio 11.6** ★★☆. Demuestra que si $\lambda(t)\to\infty$ cuando $t\to T^-$ pero $\int_0^T\lambda<\infty$, todavía hay probabilidad de sobrevivir hasta $T$. Da un ejemplo.

**Pista.** Mira [(11.9)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-surv).

**Solución.** $S(T)=\exp(-\int_0^T\lambda)>0$ porque la integral es finita. Por ejemplo, $\lambda(t)=1/\sqrt{T-t}$ no está acotada y $\int_0^T\lambda=2\sqrt T$, de modo que $S(T)=e^{-2\sqrt T}>0$.

**Ejercicio 11.7** ★★★. Muestra que con $m=0$ (es decir, $\mu=\sigma^2/2$) y $H=B<V_0$, la PD de primer paso es exactamente el doble de la de Merton.

**Pista.** Sustituye $a=b$ en [(11.7)](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html#eq:rf11-pp).

**Solución.** Con $m=0$ el factor $(H/V_0)^0=1$ y $2a-b=b$, así que los dos términos son $\Phi(b/(\sigma\sqrt T))$. La suma es $2\,\Phi(b/(\sigma\sqrt T))=2\,\text{PD}_{\text{Merton}}$. Es el principio de reflexión sin deriva.

**Ejercicio 11.8** ★★★. Demuestra que si $V_0<B$, el diferencial de Merton tiende a infinito cuando $T\to0$.

**Pista.** ¿A qué tienden PD y $E[V_T D]$?

**Solución.** Cuando $T\to0$, $d_1,d_2\to-\infty$, así que $\text{PD}=\Phi(-d_2)\to1$ y $E[V_TD]=V_0e^{rT}\Phi(-d_1)\to V_0$. Entonces $\text{PD}\cdot\ell\to1-V_0/B>0$ y $s=-\ln(1-\text{PD}\cdot\ell)/T\to-\ln(V_0/B)/0^+=+\infty$.

## Con la IA

### Prompt para la IA: Audita mi PD de Merton

```
Te doy el precio y el número de acciones de una empresa, la volatilidad de su acción, su deuda por plazos y una tasa. Pregúntame de a una lo que falte, resuelve el sistema de dos ecuaciones mostrando cada paso, di si la PD es neutral al riesgo o real y qué supuestos la hacen dudosa. No inventes datos que yo no te haya dado.
```

### Prompt para la IA: Explícame la misma empresa de dos formas

```
Con un diferencial de CDS que te daré, compara lo que dicen un modelo estructural y uno de intensidad sobre la probabilidad de impago, y dime qué información usa cada uno y cuál usarías para cada decisión.
```

## La idea clave

Un modelo estructural dice que la empresa incumple cuando el valor de sus activos no cubre su deuda, y así convierte el precio de la acción en una distancia al incumplimiento. Con primer paso, además, basta tocar una barrera antes del vencimiento. Un modelo de intensidad no explica: describe el incumplimiento como un salto que llega a velocidad $\lambda$, y con el triángulo $s\approx\lambda\cdot\text{LGD}$ se calibra a los precios. El primero da un porqué y falla en el plazo corto; el segundo se ajusta al mercado sin decir qué pasa dentro.

*Un incumplimiento se puede explicar (el valor cae bajo la deuda) o solo describir (llega con una intensidad); el segundo calibra mejor a los precios.*

## Pruébate

### Pruébate

- **¿Qué opción representa el patrimonio en Merton?**
  Respuesta: Una opción de compra sobre los activos con precio de ejercicio igual al nominal de la deuda.
- **¿Qué mide la distancia al incumplimiento?**
  Respuesta: Cuántas desviaciones separan el logaritmo esperado de los activos del logaritmo de la deuda.
- **¿Qué dos datos de mercado usa KMV para deducir los activos?**
  Respuesta: El valor de mercado del patrimonio y la volatilidad de la acción.
- **¿Por qué la PD de primer paso no es menor que la de Merton?**
  Respuesta: Porque agrega los caminos que tocan la barrera y terminan sobre la deuda.
- **¿Qué es la intensidad de incumplimiento?**
  Respuesta: La velocidad de incumplir por unidad de tiempo, condicionada a seguir viva.
- **¿Qué dice el triángulo del crédito?**
  Respuesta: Que el diferencial es aproximadamente la intensidad por la LGD.
- **¿Por qué Merton da diferenciales casi nulos a un mes?**
  Respuesta: Porque el valor de los activos se mueve de forma continua y, lejos de la deuda, no alcanza a cruzarla.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es un evento de crédito en un CDS y quién decide que ocurrió?
   Pista: busca «ISDA Credit Derivatives Determinations Committee».
2. ¿Qué es la subasta que fija la recuperación de un CDS?
   Pista: busca «CDS credit event auction».
3. ¿Qué es la prima de riesgo de crédito que separa la PD neutral de la real?
   Pista: busca «credit spread puzzle».
4. ¿Cómo entran los saltos en un modelo estructural?
   Pista: busca «Zhou jump-diffusion default».
5. ¿Qué es la deuda subordinada y por qué su LGD es mayor?
   Pista: busca «seniority recovery rates».

## Para saber más

### Para saber más

- [Merton (1974): On the pricing of corporate debt](https://econpapers.repec.org/RePEc:bla:jfinan:v:29:y:1974:i:2:p:449-70) · el artículo del patrimonio como opción
- [Black y Cox (1976): efectos de las cláusulas de los bonos](https://econpapers.repec.org/RePEc:bla:jfinan:v:31:y:1976:i:2:p:351-67) · el modelo de primer paso
- [Duffie y Singleton (1999): estructura temporal de bonos con riesgo](https://econpapers.repec.org/RePEc:oup:rfinst:v:12:y:1999:i:4:p:687-720) · intensidad y valoración
- [Duffie y Lando (2001): información incompleta](https://econpapers.repec.org/RePEc:ecm:emetrp:v:69:y:2001:i:3:p:633-64) · por qué el corto plazo deja de ser cero
- [Bharath y Shumway (2008): la distancia al incumplimiento](https://econpapers.repec.org/RePEc:oup:rfinst:v:21:y:2008:i:3:p:1339-1369) · qué aporta la DD para predecir
- [Modelo de Merton (Wikipedia)](https://en.wikipedia.org/wiki/Merton_model) · resumen en inglés
- [Modelo estándar de la ISDA para CDS](https://www.cdsmodel.com/) · código abierto de la curva de intensidad
- [Tesoro de EE. UU.: préstamo a American Airlines durante la pandemia](https://home.treasury.gov/system/files/136/American-Airlines-Updated-Transaction-Summary.pdf) · la ayuda pública de 2020 que menciona la práctica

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

**Demostración · [Proposición 12.4](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-condicional).** Dado $Y=y$, $D_i=1$ si y solo si $\varepsilon_i\le(c_i-\sqrt\rho\,y)/\sqrt{1-\rho}$; como $\varepsilon_i$ es normal estándar e independiente de $Y$, la probabilidad es la fórmula. Los sucesos dependen de $\varepsilon_i$ distintos, así que son independientes dado $Y$. Por la ley de la probabilidad total, $E[p_i(Y)]=P(D_i=1)=p_i$. El argumento de $\Phi$ es decreciente en $y$ si $\sqrt\rho>0$.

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

En el caso homogéneo, $E[L_n\mid Y]=l\,p(Y)$ porque $\sum_iw_i=1$, y la convergencia en media cuadrática implica la de probabilidad y la de distribución. Con pesos iguales hay además convergencia casi segura: dado $Y=y$, los $D_i$ son Bernoulli independientes de parámetro $p(y)$ y la ley fuerte de los grandes números da $\frac1n\sum D_i\to p(y)$ con probabilidad condicional 1; integrando en $y$, con probabilidad 1.

∎

El resultado dice algo fuerte: en una cartera grande, **el riesgo propio se diversifica y solo queda el factor**. La pérdida deja de ser una suma complicada y pasa a ser una función decreciente de una sola normal.

**Corolario 12.7** (cuantil de la cartera granular). Con $0<\rho<1$, el cuantil de nivel $\alpha$ de $p(Y)$ es

$$
q_\alpha=p\bigl(-z_\alpha\bigr)=\Phi\!\left(\frac{\Phi^{-1}(p)+\sqrt\rho\,z_\alpha}{\sqrt{1-\rho}}\right),\qquad z_\alpha=\Phi^{-1}(\alpha),\tag{12.5}
$$

y el cuantil de $L_n$ de una cartera homogénea tiende a $l\,q_\alpha$. El VaR (*value at risk*) es ese cuantil ([Teoría del riesgo, cap. 18](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html), donde el nivel $\alpha$ se llama $p$).

**Demostración · [Corolario 12.7](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-cuantil).** Como $p(\cdot)$ es continua y estrictamente decreciente, $P\bigl(p(Y)\le p(-z_\alpha)\bigr)=P(Y\ge-z_\alpha)=\Phi(z_\alpha)=\alpha$, y $p(Y)$ tiene densidad positiva en $(0,1)$, así que el cuantil es único. Sea $X=l\,p(Y)$, con distribución $F$ continua y estrictamente creciente en su soporte y $q$ su cuantil $\alpha$. Para $\delta>0$ pequeño, $F(q-\delta)<\alpha<F(q+\delta)$. Como $L_n\to X$ en distribución y $F$ es continua, $F_n(q\pm\delta)\to F(q\pm\delta)$; para $n$ grande, $F_n(q-\delta)<\alpha<F_n(q+\delta)$ y el cuantil de $L_n$ está en $(q-\delta,\,q+\delta]$.

∎

## La distribución de Vasicek: densidad, cuantiles y momentos

La variable $X=p(Y)$ sigue la **distribución de Vasicek** (*Vasicek distribution*), que Oldřich Vasicek obtuvo para carteras de préstamos.

**Teorema 12.8** (distribución de Vasicek). Con $0<\rho<1$, $c=\Phi^{-1}(p)$ y $x\in(0,1)$, sea $t=\Phi^{-1}(x)$ y $u=(\sqrt{1-\rho}\,t-c)/\sqrt\rho$. Entonces $F(x)=P(X\le x)=\Phi(u)$, su densidad es

$$
f(x)=\sqrt{\frac{1-\rho}{\rho}}\;\exp\!\Bigl(\tfrac12t^2-\tfrac12u^2\Bigr),\tag{12.6}
$$

y el cuantil de nivel $\alpha$ es $q_\alpha$ de [(12.5)](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#eq:rf12-q).

**Demostración · [Teorema 12.8](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-vasicek).** $X\le x$ equivale a $(c-\sqrt\rho\,Y)/\sqrt{1-\rho}\le t$, es decir, $Y\ge(c-\sqrt{1-\rho}\,t)/\sqrt\rho=-u$. Luego $F(x)=P(Y\ge-u)=\Phi(u)$. Derivando, $f(x)=\phi(u)\,u'(x)$ con $u'(x)=\sqrt{1-\rho}/(\sqrt\rho\,\phi(t))$, porque $t'(x)=1/\phi(t)$. Como $\phi(u)/\phi(t)=e^{(t^2-u^2)/2}$, sale [(12.6)](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#eq:rf12-f). Para el cuantil, $\Phi(u)=\alpha$ da $u=z_\alpha$, o sea $t=(c+\sqrt\rho\,z_\alpha)/\sqrt{1-\rho}$.

∎

**Proposición 12.9** (momentos). Para todo entero $k\ge1$, $E[X^k]=P(D_1=\dots=D_k=1)$. En particular $E[X]=p$ y $\operatorname{Var}(X)=\Phi_2(c,c;\rho)-p^2$.

**Demostración · [Proposición 12.9](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-momentos).** Dado $Y$, $P(D_1=\dots=D_k=1\mid Y)=p(Y)^k=X^k$ por independencia condicional. Integrando en $Y$ sale la primera afirmación. Con $k=1$ es $p$ y con $k=2$ es $\Phi_2(c,c;\rho)$.

∎

Así la desviación de la tasa de incumplimiento del caso es $\sqrt{0{,}000877-0{,}0004}=0{,}0218$, el 2,18 %. La mediana es $\Phi(c/\sqrt{1-\rho})=1{,}30\,\%$ (la de $Y=0$) y, para $\rho<\tfrac12$, el máximo de la densidad está en $\Phi\bigl(\sqrt{1-\rho}\,c/(1-2\rho)\bigr)=0{,}34\,\%$ (se obtiene derivando el exponente de [(12.6)](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#eq:rf12-f)). La media, 2 %, está muy a la derecha de ambos: $P(X\le 2\,\%)=66\,\%$. Dos de cada tres años se pierde menos que lo esperado.

*Diagrama: **La misma PD, tres correlaciones.** Más $\rho$ amontona la masa junto a cero y estira la cola.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-5))

**Proposición 12.10** (qué cambia con la correlación). (a) $E[X]=p$ no depende de $\rho$. (b) $\operatorname{Var}(X)$ crece con $\rho$. (c) $\partial q_\alpha/\partial\rho>0$ si y solo si $z_\alpha+\sqrt\rho\,c>0$.

**Demostración · [Proposición 12.10](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-monotonia).** (a) es [Proposición 12.9](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-momentos). (b): la identidad de Plackett (se cita) da $\partial\Phi_2(c,c;\rho)/\partial\rho=\phi_2(c,c;\rho)>0$, la densidad bivariada. (c): sea $g(\rho)=(c+\sqrt\rho\,z_\alpha)/\sqrt{1-\rho}$, con $q_\alpha=\Phi(g)$. Derivando,

$$
g'(\rho)=\frac{z_\alpha}{2\sqrt\rho\sqrt{1-\rho}}+\frac{c+\sqrt\rho\,z_\alpha}{2(1-\rho)^{3/2}}=\frac{z_\alpha(1-\rho)+\sqrt\rho\,c+\rho z_\alpha}{2\sqrt\rho(1-\rho)^{3/2}}=\frac{z_\alpha+\sqrt\rho\,c}{2\sqrt\rho(1-\rho)^{3/2}} .
$$

Como $\Phi$ es creciente, el signo de $\partial q_\alpha/\partial\rho$ es el del numerador.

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

**Demostración · [Proposición 12.11](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-madurez).** Con $M=1$, el numerador es $1-1{,}5b$, igual al denominador. Como función de $M$ es afín con pendiente $b/(1-1{,}5b)$, positiva si $b>0$ y $1-1{,}5b>0$.

∎

El ajuste es mayor para PD bajas: con $M=2{,}5$ multiplica por 1,75 el capital de una empresa de PD 0,05 % y solo por 1,08 el de una de 15 %. Un buen crédito largo tiene mucho margen para empeorar. El vencimiento va de 1 a 5 años.

*Diagrama: **La fórmula IRB, paso a paso:** de la PD del banco y la correlación del supervisor a los activos ponderados.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#12-diagrama-6))

¿Y por qué se puede calcular el capital de **cada crédito** sin mirar el resto de la cartera? Porque en este modelo el cuantil es aditivo.

**Teorema 12.12** (capital aditivo (invarianza de cartera)). En la cartera granular de un factor con PD, LGD y $\rho$ distintos por deudor, sea $g(y)=\sum_iw_il_ip_i(y)$. Si todos los $\rho_i\in(0,1)$, el cuantil $\alpha$ de $g(Y)$ es $g(-z_\alpha)=\sum_iw_il_i\,p_i(-z_\alpha)$: la suma de los cuantiles de cada deudor.

**Demostración · [Teorema 12.12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-aditividad).** Cada $p_i(\cdot)$ es continua y estrictamente decreciente, y la suma con pesos positivos también. Por el mismo razonamiento del [Corolario 12.7](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-cuantil), $P\bigl(g(Y)\le g(-z_\alpha)\bigr)=P(Y\ge-z_\alpha)=\alpha$.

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

**Demostración · [Proposición 12.14](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-varianza).** Por la ley de la varianza total, $\operatorname{Var}(L_n)=\operatorname{Var}(E[L_n\mid Y])+E[\operatorname{Var}(L_n\mid Y)]$. El primer término es $l^2\operatorname{Var}(p(Y))=l^2(\Phi_2-p^2)$ [Proposición 12.9](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-momentos). El segundo, $l^2\sum w_i^2\,E[p(Y)(1-p(Y))]=l^2H\,(p-E[p(Y)^2])=l^2H\,(p-\Phi_2)$.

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

**Demostración · [Proposición 12.15](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-comonotono).** Con $Y_s=Y$, la suma es $h(Y)=\sum_sw_sl_sp_s(Y)$, decreciente, así que es el [Teorema 12.12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html#rf12-aditividad) agrupando deudores por sector.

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

**Demostración · [Proposición 13.3](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-fila).** $P(A\le z_D)=\Phi(\Phi^{-1}(m_D))=m_D$. Para el grado $k$, $P(z_{k+1}<A\le z_k)=\Phi(z_k)-\Phi(z_{k+1})$, que por construcción es la suma de $m_D,m_5,\dots,m_k$ menos la de $m_D,m_5,\dots,m_{k+1}$, es decir $m_k$. Si una suma acumulada es 0 o 1 el corte es $-\infty$ o $+\infty$ y la igualdad se mantiene.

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

**Demostración · [Proposición 13.6](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-tcond).** El numerador $Z_i=\sqrt\rho\,Y+\sqrt{1-\rho}\,\varepsilon_i$ es $N(0,1)$ e independiente de $W$; luego $Z_i/\sqrt{W/\nu}$ es t con $\nu$ grados de libertad, que es la definición. Por eso $P(A_i\le t_\nu^{-1}(p_i))=p_i$. El suceso $A_i\le t_\nu^{-1}(p_i)$ equivale, con $W=w>0$, a $\varepsilon_i\le\bigl(t_\nu^{-1}(p_i)\sqrt{w/\nu}-\sqrt\rho\,y\bigr)/\sqrt{1-\rho}$. Con $(Y,W)$ fijos solo quedan los $\varepsilon_i$, que son independientes.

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

La integral vale $\Gamma(\alpha+n)/(\alpha+\mu)^{\alpha+n}$. Separando $\alpha^\alpha/(\alpha+\mu)^\alpha=(1-\delta)^\alpha$ y $\mu^n/(\alpha+\mu)^n=\delta^n$ queda [(13.6)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-bn).

∎

**Proposición 13.9** (momentos de la pérdida). Con un sector, $E[L]=u\sum_i\lambda_i\nu_i$, $\operatorname{Cov}(N_i,N_j)=\lambda_i\lambda_j\sigma^2$ para $i\ne j$ y

$$
\operatorname{Var}(L)=u^2\sum_i\lambda_i\nu_i^2+\sigma^2\,E[L]^2 .\tag{13.7}
$$

**Demostración · [Proposición 13.9](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-momentos).** $E[L\mid S]=uS\sum_i\lambda_i\nu_i$ y $\operatorname{Var}(L\mid S)=u^2S\sum_i\nu_i^2\lambda_i$, porque dado $S$ los $N_i$ son Poisson independientes. Como $E[S]=1$, la primera igualdad sale al tomar esperanza, y la varianza total es $E[\operatorname{Var}(L\mid S)]+\operatorname{Var}(E[L\mid S])$. Para $i\ne j$, $\operatorname{Cov}(N_i,N_j)=\operatorname{Cov}(\lambda_iS,\lambda_jS)=\lambda_i\lambda_j\sigma^2$, pues la covarianza condicional es cero.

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

Los sectores son independientes, así que la FGP total es el producto.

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

que dividido entre $n$ es [(13.9)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-rec).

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

**Demostración · [Proposición 13.12](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-banda).** $u\sum_i\lambda_i\nu_i=\sum_ip_ie_i$, que es la pérdida esperada: la primera parte. Para la segunda, $u^2\sum_i\lambda_i\nu_i^2=\sum_ip_ie_i(\nu_iu)$. Restando $\sum_ip_ie_i^2$ queda $\sum_ip_ie_i(\nu_iu-e_i)$. Si $e_i\ge u/2$, el redondeo cumple $|\nu_iu-e_i|\le u/2$, y la suma está acotada por $(u/2)\sum_ip_ie_i$.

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

**Demostración · [Teorema 13.13](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-estable).** $h(z)=\sum_k\alpha_k\bigl[\ln(1-\delta_k)-\ln(1-\delta_kQ_k(z))\bigr]$. Para $|\delta_kQ_k(z)|<1$, $-\ln(1-x)=\sum_{m\ge1}x^m/m$. Cada $Q_k$ tiene coeficientes no negativos, así que sus potencias también, y la suma $\sum_{m}(\delta_kQ_k)^m/m$ aporta solo coeficientes $\ge0$ a $h_n$ con $n\ge1$; multiplicados por $\alpha_k>0$ siguen siéndolo. Por último, $G=e^h$ implica $G'=h'G$; comparando los coeficientes de $z^{n-1}$ se obtiene [(13.10)](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#eq:rf13-estable).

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

**Demostración · [Proposición 13.14](https://aaramirez.github.io/mate-riesgo-financiero/13-creditmetrics-y-creditrisk.html#rf13-granular).** Cada pieza tiene intensidad $p_i$ y exposición $e_i/k$. Dado $S$, $E[L_k\mid S]=S\sum_ie_ip_i=S\cdot\mathrm{EL}$ y $\operatorname{Var}(L_k\mid S)=S\sum_ik\,p_i(e_i/k)^2=(S/k)\sum_ip_ie_i^2$. Tomando esperanza, $E\bigl[(L_k-S\cdot\mathrm{EL})^2\bigr]=\sum_ip_ie_i^2/k\to0$. Convergencia en media cuadrática implica convergencia en probabilidad, y basta dividir por $\mathrm{EL}$.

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

---

# Riesgo de contraparte: exposición futura y CVA

*Banco Ejemplo tiene un swap de tasa a cinco años. Hoy vale cero: nadie le debe nada a nadie. Pero mañana las tasas se mueven y el contrato pasa a valer a favor de una parte o de la otra. Si le toca al banco cobrar y la otra parte quiebra, pierde lo que valía. El capítulo trata esa pérdida posible como un proceso que evoluciona: sus perfiles de exposición, cómo la reducen la compensación y las garantías y cuánto cuesta, en dólares, el riesgo de que la contraparte no pague.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html.

El material de Matemática está en proceso de curado: puede tener errores.

En un préstamo, lo que se puede perder está casi decidido el primer día: el monto y sus intereses. En un derivado no. El **riesgo de contraparte** (*counterparty credit risk*) es el riesgo de que la otra parte de un contrato incumpla antes de su vencimiento cuando el contrato vale a favor propio. Cuánto vale depende de lo que haga el mercado, que todavía no se sabe. El precio de ese riesgo se llama **CVA** (*credit valuation adjustment*, ajuste de valoración por riesgo de crédito), y a él llega el capítulo.

**Observación 14.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa contrató un **swap** (*swap*, permuta) de tasa de interés: durante 5 años el banco **paga** una tasa fija y **recibe** la tasa variable sobre un **nocional** (*notional*, monto de referencia que no se intercambia) de 10 millones de dólares (M), con pagos anuales. La tasa corta sigue el modelo de **Vasicek** (un proceso que vuelve hacia su media) con velocidad de reversión $\kappa=0{,}30$, media $\theta=4\,\%$, valor inicial $r_0=4\,\%$ y volatilidad $\sigma=1{,}2\,\%$. La contraparte es una empresa con intensidad de incumplimiento del 2 % anual (de ella sale la **PD**, *probability of default*, probabilidad de incumplimiento) y **LGD** (*loss given default*, pérdida dado el incumplimiento) del 60 %. Todo es simulado.

> **Imagínalo así.** Prestar una bicicleta a un amigo es un riesgo de un monto conocido: la bicicleta. Apostar con él por el marcador de un partido es otra cosa: antes del final no se sabe si te deberá algo ni cuánto, y solo te preocupa su bolsillo cuando vas ganando.

## La exposición como parte positiva del valor: E(t) = max(V(t), 0)

Si la contraparte quiebra en el instante $t$, hay dos casos. Si el contrato vale $V(t)>0$ para el banco, el banco es acreedor y cobra solo una parte: pierde una fracción de $V(t)$. Si vale $V(t)<0$, el banco es deudor: paga lo que debe a la quiebra y **no gana** con el incumplimiento ajeno. La pérdida posible tiene, pues, una sola cara.

**Definición 14.2** (exposición). Sea $V(t)$ el valor de las operaciones para el banco en el instante $t$ (positivo si a él le deben). La **exposición** (*exposure*) es

$$
E(t)=\max\bigl(V(t),0\bigr)=V(t)^+ .\tag{14.1}
$$

Si $D(t)$ es el factor de descuento de $t$ a hoy, la **exposición descontada** es $D(t)E(t)$.

$V(t)$ es una variable aleatoria para cada $t>0$, así que $E(t)$ es un **proceso estocástico**. Lo mismo que se hizo con la pérdida en el [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html) (escribirla como función de unos factores de riesgo) se hace aquí, pero en muchas fechas futuras a la vez.

*Diagrama: **El valor y su parte positiva.** Arriba, una trayectoria esquemática de $V(t)$: cambia de signo. Abajo, la exposición: el mismo trazo cuando es positivo y cero cuando es negativo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-1))

**Proposición 14.3** (la exposición tiene piso). Para todo $t$, $E[E(t)]\ge\max\bigl(E[V(t)],0\bigr)$. Además, $E(t)=V(t)+\bigl(-V(t)\bigr)^+$.

**Demostración · [Proposición 14.3](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-jensen).** La segunda identidad es inmediata: si $V\ge0$, el segundo sumando es 0; si $V<0$, vale $-V$ y la suma es 0. Como $E(t)\ge V(t)$ y $E(t)\ge0$, tomando esperanzas $E[E(t)]\ge E[V(t)]$ y $E[E(t)]\ge0$.

∎

Por eso un contrato puede tener valor esperado cero, o negativo, y exposición esperada positiva. Con la función convexa $x\mapsto x^+$, la incertidumbre por sí sola crea riesgo: cuanto más se dispersa $V(t)$, mayor es la media de su parte positiva.

El cálculo completo, de los contratos a un precio para el riesgo de crédito, tiene siempre los mismos pasos.

*Diagrama: **De la exposición al CVA.** Se simulan los factores, se revalúa cada operación en cada fecha futura, se toma la parte positiva y se le aplican la compensación y las garantías. Con el resultado se calculan los perfiles y el ajuste por riesgo de crédito.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-2))

## Perfiles de exposición: esperada (EE), positiva esperada efectiva (EEPE) y potencial futura (PFE)

Un proceso tiene, en cada fecha, una distribución entera. Se resume con curvas en $t$, los **perfiles de exposición** (*exposure profiles*).

**Definición 14.4** (EE, PFE, EPE y EEPE). La **EE** (*expected exposure*, exposición esperada) es $\mathrm{EE}(t)=E[E(t)]$. La **PFE** (*potential future exposure*, exposición potencial futura) de nivel $q$ es el cuantil $q$ de $E(t)$. La **EPE** (*expected positive exposure*, exposición positiva esperada) es el promedio en el tiempo de la EE. La **EE efectiva** (*effective EE*) es $\mathrm{EE}^{\mathrm{ef}}(t)=\max_{s\le t}\mathrm{EE}(s)$, y la **EEPE** (*effective expected positive exposure*) es el promedio en el tiempo de la EE efectiva durante el primer año (o hasta el vencimiento, si es antes).

La EE responde «¿cuánto me deberían, en promedio, si la contraparte falla en $t$?» y la PFE, «¿cuánto me podrían deber en un caso malo?». La PFE se usa para los **límites** por contraparte; la EE, para poner precio y para el capital. La EE efectiva evita que la exposición parezca bajar solo porque unas operaciones vencen pronto y después se renuevan.

*Diagrama: **La EE y la PFE en una fecha.** Los escenarios con $V<0$ suman cero a la EE. La PFE mira la cola derecha.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-3))

Cuando $V(t)$ es normal hay fórmulas cerradas, que sirven de referencia para cualquier simulación.

**Proposición 14.5** (exposición de un valor normal). Si $V\sim N(\mu,s^2)$ con $s>0$, entonces

$$
E[V^+]=\mu\,\Phi\!\Bigl(\frac{\mu}{s}\Bigr)+s\,\phi\!\Bigl(\frac{\mu}{s}\Bigr),\qquad
\mathrm{PFE}_q=\max(\mu+s\,z_q,\,0),\tag{14.2}
$$

donde $z_q=\Phi^{-1}(q)$.

**Demostración · [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal).** Sea $V=\mu+sZ$ con $Z$ normal estándar y $a=\mu/s$. Entonces $V>0$ si y solo si $Z>-a$, y

$$
E[V^+]=\int_{-a}^{\infty}(\mu+sz)\phi(z)\,dz=\mu\,P(Z>-a)+s\int_{-a}^{\infty}z\,\phi(z)\,dz .
$$

Como $\phi'(z)=-z\phi(z)$, la última integral vale $\phi(-a)=\phi(a)$, y $P(Z>-a)=\Phi(a)$. Para la PFE, $x\mapsto x^+$ es creciente y continua, así que el cuantil de $V^+$ es la parte positiva del cuantil de $V$.

∎

En particular, con $\mu=0$, $E[V^+]=s/\sqrt{2\pi}\approx0{,}399\,s$: la exposición esperada de un contrato «a la par» es proporcional a la **desviación** de su valor.

*Diagrama: **Del perfil a la EEPE** (valores ficticios). La EE efectiva es el máximo acumulado; la EEPE, su promedio del primer año.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-4))

**Ejemplo 14.6** (la EEPE del swap del banco). La EE simulada del swap en los cuatro primeros trimestres es 0,0398; 0,0593; 0,0765 y 0,0922 M. Es creciente, así que la EE efectiva coincide con ella, y

$$
\mathrm{EEPE}=\tfrac14(0{,}0398+0{,}0593+0{,}0765+0{,}0922)=0{,}0670\text{ M}.
$$

En el **método de modelos internos** (IMM, *internal models method*) de Basilea la exposición al incumplimiento es $\mathrm{EAD}=\alpha\cdot\mathrm{EEPE}$ con $\alpha=1{,}4$: aquí $0{,}0937$ M, menos del 1 % del nocional.

## Perfiles de un swap y de un forward con fórmulas cerradas y por simulación

Un **bono cupón cero** (*zero-coupon bond*) paga 1 en la fecha $T$; su precio hoy es $P(0,T)$ (ver [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/12-duracion-e-inmunizacion.html) para el descuento). En el modelo de Vasicek,

$$
dr_t=\kappa(\theta-r_t)\,dt+\sigma\,dW_t,\tag{14.3}
$$

el precio a plazo $\tau$ tiene forma cerrada (se cita): $P(r,\tau)=\exp\bigl(A(\tau)-B(\tau)r\bigr)$, con $B(\tau)=(1-e^{-\kappa\tau})/\kappa$ y $A(\tau)=(B-\tau)\bigl(\theta-\tfrac{\sigma^2}{2\kappa^2}\bigr)-\tfrac{\sigma^2B^2}{4\kappa}$. La tasa es normal, y el paso de $t$ a $t+\Delta$ se simula sin error de discretización:

$$
r_{t+\Delta}=\theta+(r_t-\theta)e^{-\kappa\Delta}+\sigma\sqrt{\tfrac{1-e^{-2\kappa\Delta}}{2\kappa}}\;Z .\tag{14.4}
$$

El proceso $W_t$ es un [movimiento browniano](https://aaramirez.github.io/mate-procesos-estocasticos/11-movimiento-browniano.html). Este modelo de tasas de 1977 no es el «Vasicek» de la cartera de créditos del [cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html), que es otro modelo del mismo autor. En este capítulo se toma como medida de valoración la misma con que se simula.

**Proposición 14.7** (valor del swap). Sea $K$ la tasa fija, $N$ el nocional y $T_1<\dots<T_n$ las fechas de pago anuales. En $t\in[T_{k-1},T_k)$, con $L$ la tasa variable fijada en $T_{k-1}$ para el período en curso, el swap que paga fija vale

$$
V(t)=N\Bigl[(1+L)P(t,T_k)-P(t,T_n)-K\sum_{i=k}^{n}P(t,T_i)\Bigr].\tag{14.5}
$$

Justo después del pago de $T_k$, $V(T_k)=N\bigl[1-P(T_k,T_n)-K\sum_{i=k+1}^nP(T_k,T_i)\bigr]$. La tasa que hace $V(0)=0$ es $K=(1-P(0,T_n))/\sum_iP(0,T_i)$.

**Demostración · [Proposición 14.7](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-swap).** La pata variable paga $L_i=1/P(T_{i-1},T_i)-1$ en $T_i$. Con 1 en $T_{i-1}$ se compra la cantidad $1/P(T_{i-1},T_i)$ de bonos que vencen en $T_i$, que entrega $1+L_i$: se cobra $L_i$ y queda 1 para repetir. Por tanto, después del pago de $T_k$, recibir las variables que faltan vale lo mismo que tener 1 hoy y devolverlo en $T_n$: $1-P(t,T_n)$. Entre dos pagos, el pago en curso $1+L$ (cobro y principal en $T_k$) vale $(1+L)P(t,T_k)$, y de ahí se resta el principal final. La pata fija paga $K$ en cada $T_i$ restante. La resta es [(14.5)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-swap), y $V(0)=0$ da $K$.

∎

Con los datos del banco, $P(0,5)=0{,}8197$, $\sum P(0,i)=4{,}4436$ y $K=4{,}0586\,\%$. El perfil sale de simular $r$ en cada trimestre, calcular [(14.5)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-swap) y promediar. Con 100 000 trayectorias queda la tabla de referencia; el laboratorio usa 4 000.

> **Laboratorio interactivo: Perfil de un swap: simula con semilla trayectorias de tasas y mira la EE y la PFE al 97,5 % subir y bajar con los pagos**
>
> Antes de mirar las curvas, **apuesta** en qué momento la exposición esperada es la mayor. Después cambia la volatilidad y la reversión a la media, y pulsa «Otra semilla».
>
> Los puntos verdes solo aparecen con el caso (σ = 1,2 %, κ = 0,30, semilla 2026). Cada trayectoria es una historia posible de las tasas.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-1

El perfil sube, cae de golpe en cada pago y termina en cero. En los pagos, el banco cobra y paga en efectivo el cupón del año, y lo que quedaba por cobrar desaparece del valor. El máximo de la referencia es 0,1165 M en $t=1{,}75$, justo antes del pago del año 2; justo después, en $t=2$, la EE baja a 0,0993 M. En las fechas de pago hay además una fórmula cerrada.

**Teorema 14.8** (exposición del swap en una fecha de pago). Sea $m$ la media y $s^2$ la varianza de $r_{T_k}$. Como el valor de [(14.5)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-swap) justo después del pago es creciente en $r$, hay un único $r^\star$ con $V(r^\star)=0$. Si $c_i=K$ para $i<n$, $c_n=1+K$, $\tau_i=T_i-T_k$ y $A_i=A(\tau_i)$, $B_i=B(\tau_i)$, entonces

$$
\mathrm{EE}(T_k)=N\Bigl[\Phi\!\Bigl(\frac{m-r^\star}{s}\Bigr)-\sum_{i>k}c_i\,e^{A_i-B_im+\frac12B_i^2s^2}\,\Phi\!\Bigl(\frac{m-B_is^2-r^\star}{s}\Bigr)\Bigr].\tag{14.6}
$$

**Demostración · [Teorema 14.8](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-ee-swap).** El valor es $V(r)=N\bigl[1-\sum_{i>k}c_ie^{A_i-B_ir}\bigr]$ con $c_i>0$ y $B_i>0$, así que es creciente en $r$, tiende a $-\infty$ cuando $r\to-\infty$ y a $N$ cuando $r\to\infty$: hay un único cero $r^\star$, y $V^+=V\cdot\mathbf 1\{r>r^\star\}$. Sea $r=m+sZ$ y $a=(r^\star-m)/s$. El término constante da $P(Z>a)=\Phi(-a)$. Para cada exponencial, completando el cuadrado,

$$
E\bigl[e^{-B(m+sZ)}\mathbf 1\{Z>a\}\bigr]=e^{-Bm}\int_a^\infty e^{-Bsz}\phi(z)\,dz=e^{-Bm+\frac12B^2s^2}\int_a^\infty\phi(z+Bs)\,dz,
$$

y la última integral es $\Phi(-a-Bs)$, que es el argumento de la fórmula.

∎

**Corolario 14.9** (la exposición descontada es una opción sobre un swap). La exposición descontada esperada $\mathrm{EE}^\ast(T_k)=E[D(T_k)V(T_k)^+]$ es el precio de una **swaption** (*swaption*, opción de entrar en el swap) que vence en $T_k$. Es $P(0,T_k)$ por [(14.6)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-eeswap) con la media $m$ reemplazada por $m-\frac{\sigma^2}{2\kappa^2}(1-e^{-\kappa T_k})^2$.

**Demostración · [Corolario 14.9](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-swaption).** El pago de una swaption pagadora en $T_k$ es $V(T_k)^+$, así que su precio es $E[D(T_k)V(T_k)^+]$. Al cambiar a la medida en que el bono que vence en $T_k$ es el numerario, $E[D(T_k)X]=P(0,T_k)\,E^{T_k}[X]$, y en Vasicek $r_{T_k}$ sigue siendo normal con la misma varianza y la media desplazada que se indica (se cita el cambio de medida). Se aplica el teorema con esa media.

∎

**Ejemplo 14.10** (cerrada contra simulación). En $T_2$: $r^\star=3{,}985\,\%$ y $s=1{,}295$ puntos porcentuales. La fórmula da $\mathrm{EE}(2)=0{,}0990$ M y $\mathrm{EE}^\ast(2)=0{,}0899$ M; la simulación, 0,0993 y 0,0903. En $T_4$ salen 0,0515 (simulado 0,0514). La fórmula comprueba el simulador.

¿Por qué la curva del swap sube y luego baja? Hay dos fuerzas opuestas: cuanto más lejos está la fecha, más se han podido mover las tasas; pero quedan menos pagos que valorar.

*Diagrama: **Dos fuerzas.** En un modelo de juguete, la dispersión de la tasa crece como $\sqrt t$, los pagos que faltan bajan en línea recta y el producto de ambos tiene un máximo interior.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-6))

**Proposición 14.11** (la joroba de un swap). Si $V(t)=c\,(T-t)\,\sigma\sqrt t\,Z$ con $Z$ normal estándar y $c>0$, entonces $\mathrm{EE}(t)=c\,\sigma(T-t)\sqrt t/\sqrt{2\pi}$, y es máxima en $t=T/3$.

**Demostración · [Proposición 14.11](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-jorobita).** Por [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal) con $\mu=0$, $\mathrm{EE}(t)=s(t)/\sqrt{2\pi}$ con $s(t)=c\sigma(T-t)\sqrt t$. La derivada de $f(t)=(T-t)\sqrt t=T t^{1/2}-t^{3/2}$ es $f'(t)=\frac{T}{2}t^{-1/2}-\frac32t^{1/2}=\frac{T-3t}{2\sqrt t}$, positiva antes de $T/3$ y negativa después.

∎

Con $T=5$ el juguete predice 1,67 años, cerca del 1,75 simulado. En el swap real la tasa además revierte a su media y el pico cae justo antes de un pago.

Para comparar, el banco tiene un **forward** (*forward*, contrato a plazo) de divisas: compra 10 M de euros a plazo a un precio fijado hoy. Si las tasas en ambas monedas son iguales (4 %) y el tipo de cambio $S_t$ es un movimiento browniano geométrico con volatilidad $\sigma_S$ anual, el precio a la par es $S_0$ y $V(t)=N e^{-r(T-t)}(S_t/S_0-1)$ con $S_t/S_0=\exp(-\tfrac12\sigma_S^2t+\sigma_SW_t)$. Con la volatilidad del curso (0,6 % diario por $\sqrt{252}$), $\sigma_S=9{,}52\,\%$.

> **Laboratorio interactivo: Forward frente a swap: compara los dos perfiles de exposición y mira por qué uno crece hasta el vencimiento y el otro no**
>
> **Apuesta antes**: con el mismo nocional y la misma contraparte, ¿cuánto mayor es la exposición del forward? Después cambia la volatilidad del euro y el plazo.
>
> El forward es por 10 M de euros contratado a la par; el swap es el del caso, sin cambios. Los deslizadores solo mueven el forward.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-2

**Proposición 14.12** (perfil de un forward). Con las hipótesis anteriores,

$$
\begin{aligned}
\mathrm{EE}(t)&=N e^{-r(T-t)}\bigl[2\Phi\bigl(\tfrac{\sigma_S\sqrt t}{2}\bigr)-1\bigr],\\
\mathrm{PFE}_q(t)&=Ne^{-r(T-t)}\bigl(e^{-\frac12\sigma_S^2t+\sigma_S\sqrt t\,z_q}-1\bigr)^+,
\end{aligned}\tag{14.7}
$$

y ambas crecen con $t$ para $t\in(0,T]$ (la PFE, si $z_q>\sigma_S\sqrt T$).

**Demostración · [Proposición 14.12](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-forward).** Sea $M=e^{-v^2/2+vZ}$ con $v=\sigma_S\sqrt t$, de media 1. $M>1$ si $Z>v/2$, y $E[M\mathbf 1\{Z>v/2\}]=\int_{v/2}^\infty e^{-v^2/2+vz}\phi(z)\,dz=\int_{v/2}^\infty\phi(z-v)\,dz=\Phi(v/2)$, mientras $P(Z>v/2)=1-\Phi(v/2)$. La resta es $E[(M-1)^+]=2\Phi(v/2)-1$. Multiplicar por el factor de descuento da la EE, y como la función de $M$ es creciente, el cuantil de $V^+$ es el de arriba. Para la monotonía: $e^{-r(T-t)}$ y $2\Phi(\sigma_S\sqrt t/2)-1$ crecen con $t$; en la PFE el exponente $-\frac12v^2+vz_q$ crece con $v$ mientras $v<z_q$.

∎

*Diagrama: **Dos formas de perfil.** El forward no tiene pagos intermedios: su riesgo se acumula hasta el final. El swap amortiza a cada pago.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-5))

La EE máxima del forward es 0,848 M, 7,3 veces la del swap, y su PFE al 97,5 % llega a 4,84 M. Dos causas: el euro se mueve más, en términos relativos al valor del contrato, que la curva de tasas sobre un swap (cuyo valor depende de diferencias de puntos porcentuales por unos pocos años), y en el forward no se devuelve nada antes del final.

## Compensación (netting): el máximo de la suma frente a la suma de los máximos

Con la misma contraparte hay muchas operaciones. Si quiebra, ¿se suman sus valores positivos o sus valores netos? Depende de un contrato. La **compensación** (*netting*) es el derecho a tratar todas las operaciones cubiertas como una sola: lo que se debe en unas se descuenta de lo que se cobra en otras. Se pacta en un **acuerdo marco**, como el de [ISDA](https://en.wikipedia.org/wiki/ISDA_Master_Agreement) (**ISDA**, *International Swaps and Derivatives Association*, asociación internacional de swaps y derivados), y el conjunto de operaciones cubierto es un **netting set** (*netting set*).

**Teorema 14.13** (compensar nunca aumenta la exposición). Para valores $V_1,\dots,V_n$,

$$
\Bigl(\sum_{i=1}^nV_i\Bigr)^{+}\le\sum_{i=1}^nV_i^+,\tag{14.8}
$$

con igualdad si y solo si todos los $V_i\ge0$ o todos los $V_i\le0$. En consecuencia, la EE compensada no supera la suma de las EE.

**Demostración · [Teorema 14.13](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-netting).** Como $V_i\le V_i^+$, $\sum V_i\le\sum V_i^+$, y el lado derecho es $\ge0$, así que también acota a la parte positiva. Para la igualdad, escribe $V_i=V_i^+-V_i^-$ con $V_i^-=(-V_i)^+$. Sea $P=\sum V_i^+$ y $M=\sum V_i^-$, ambos $\ge0$. Entonces $(\sum V_i)^+=(P-M)^+$, que vale $P$ solo si $M=0$ o $P=0$: es decir, ningún valor negativo, o ninguno positivo. Para la EE se toman esperanzas en [(14.8)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-netting).

∎

Cuánto ayuda depende de la **correlación** entre las operaciones. Si todas suben y bajan juntas y en el mismo sentido, no hay nada que compensar.

> **Laboratorio interactivo: Compensación: agrega operaciones con la misma contraparte y mira la exposición compensada frente a la suma de las brutas según la correlación**
>
> Cada operación tiene un valor normal de media cero. **Apuesta antes** cuánto queda al compensar 10 operaciones sin correlación; luego mueve $n$ y $\rho$, incluida la correlación negativa.
>
> Cada operación tiene un valor normal de media cero y desviación 1. Con ρ negativa el mínimo posible es −1/(n − 1).
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-3

**Proposición 14.14** (la razón de compensación). Si $(V_1,\dots,V_n)$ es normal de media cero, con la misma desviación $s$ y la misma correlación $\rho\ge-1/(n-1)$ entre cada par, la EE compensada dividida por la suma de las EE es

$$
\frac{E\bigl[(\sum V_i)^+\bigr]}{\sum E[V_i^+]}=\sqrt{\frac{1+(n-1)\rho}{n}} .\tag{14.9}
$$

**Demostración · [Proposición 14.14](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-razon).** La suma es normal de media cero y varianza $ns^2+n(n-1)\rho s^2=ns^2(1+(n-1)\rho)$, no negativa por la cota de $\rho$. Por [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal), su EE es $s\sqrt{n(1+(n-1)\rho)}/\sqrt{2\pi}$, y la suma de las EE individuales es $ns/\sqrt{2\pi}$. La razón es la de arriba.

∎

Con $\rho=0$ la razón es $1/\sqrt n$: el beneficio crece despacio. Con $\rho$ positiva el límite, para $n$ grande, es $\sqrt\rho$: por muchas operaciones que se agreguen, no baja de ahí.

**Ejemplo 14.15** (dos swaps). El banco contrata además, con la misma contraparte, un swap a 3 años por 6 M en el sentido contrario (cobra fija a 4,0693 %). Al año, la EE del primero es 0,0922 M y la del segundo 0,0368 M: la suma bruta es 0,1290 M, pero la compensada es 0,0554 M, un 43 % de la bruta. En este modelo de un solo factor, los dos valores tienen correlación $-1$ a un año. En la realidad hay varios factores de la curva y la correlación no es perfecta.

*Diagrama: **Bruta frente a compensada al año 1.** La compensación solo existe si el acuerdo la permite en la quiebra.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-7))

## Garantías y período de margen de riesgo

La segunda defensa es el **colateral** o **garantía** (*collateral*): efectivo o títulos que la parte deudora entrega a la otra, según un anexo al acuerdo marco. Los parámetros principales son el **umbral** (*threshold*) $H$, la exposición que se tolera sin pedir nada, y el **importe mínimo de transferencia** (*minimum transfer amount*), que evita mover sumas pequeñas. En una garantía unilateral que protege al banco, si la garantía recibida es $C(t)$,

$$
E_c(t)=\bigl(V(t)-C(t)\bigr)^+ .\tag{14.10}
$$

**Proposición 14.16** (garantía sin desfase). Si la garantía se entrega al instante, $C(t)=(V(t)-H)^+$, entonces $E_c(t)=\min\bigl(V(t)^+,H\bigr)$.

**Demostración · [Proposición 14.16](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-umbral).** Si $V\le H$, $C=0$ (pues $H\ge0$) y $E_c=V^+$, que no supera $H$: es $\min(V^+,H)$. Si $V>H$, $C=V-H$ y $E_c=(V-(V-H))^+=H=\min(V^+,H)$.

∎

En la práctica hay desfase. Se piden garantías en fechas fijadas, la contraparte deja de entregarlas antes de declararse en quiebra, y cerrar las posiciones toma tiempo. El **período de margen de riesgo** (MPoR, *margin period of risk*) es el plazo $\delta$ entre la última garantía que se recibió y el momento en que las operaciones se cierran o reemplazan. Entonces $C(t)=(V(t-\delta)-H)^+$.

> **Laboratorio interactivo: Garantías: mueve el umbral y el período de margen y mira el perfil colateralizado**
>
> El swap del caso, con garantías unilaterales a favor del banco. **Apuesta antes**: con umbral cero y 10 días hábiles de margen, ¿qué exposición queda? Luego mueve $H$ y $\delta$.
>
> La contraparte entrega la parte del valor que supere H. El banco recibe la del valor de δ días atrás. Un día hábil es 1/252 de año. Cálculo con 2 000 trayectorias y puntos mensuales.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-4

*Diagrama: **El período de margen.** La garantía refleja el valor de hace $\delta$ días. Lo que se mueva desde entonces queda sin cubrir.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-8))

**Proposición 14.17** (cota con período de margen). Con $C(t)=(V(t-\delta)-H)^+$, se cumple $E_c(t)\le H+\bigl(V(t)-V(t-\delta)\bigr)^+$. Si además $H=0$ y $V(t-\delta)\ge0$, entonces $E_c(t)=(V(t)-V(t-\delta))^+$; y si $V$ es un movimiento browniano de volatilidad $s_V$, $E[(V(t)-V(t-\delta))^+]=s_V\sqrt{\delta}/\sqrt{2\pi}$.

**Demostración · [Proposición 14.17](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-mpor).** Como $C\ge V(t-\delta)-H$, se tiene $V(t)-C(t)\le V(t)-V(t-\delta)+H\le H+(V(t)-V(t-\delta))^+$, y el lado derecho es $\ge0$: acota también a $E_c$. Con $H=0$ y $V(t-\delta)\ge0$, $C=V(t-\delta)$. El incremento del browniano es normal $N(0,s_V^2\delta)$, y [Proposición 14.5](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-normal) da el último valor.

∎

Con $H=0$ la exposición no es cero: es la del movimiento durante el período de margen, que crece como $\sqrt\delta$. En el swap, con 40 000 trayectorias y los 19 trimestres de $t=0{,}25$ a $4{,}75$:

| umbral $H$ | margen $\delta$ (días hábiles) | EE media (M) |
|---|---|---|
| sin garantías | — | 0,0833 |
| 0 | 0 | 0 |
| 0 | 10 | 0,0061 |
| 0 | 40 | 0,0130 |
| 0,05 | 0 | 0,0226 |
| 0,2 | 10 | 0,0599 |

Cuadruplicar $\delta$ de 10 a 40 días multiplica la exposición por 2,1, cerca del $\sqrt4=2$ que predice la raíz. Basilea fija **mínimos** para el MPoR en los capítulos de riesgo de crédito de su marco, que se citan como **CRE** (*credit risk*): 10 días hábiles en operaciones bilaterales con margen diario; con márgenes menos frecuentes, 9 días más el período entre márgenes; y 20 para conjuntos de compensación de más de 5 000 operaciones no compensadas centralmente o con garantías ilíquidas ([CRE52](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/52/inforce/2023-01-01/published/2020-06-05)). Con una **cámara de compensación central** (*central counterparty*, CCP) las reglas son otras.

## El CVA como valor esperado descontado de la pérdida por incumplimiento: CVA ≈ LGD · Σ EE(tᵢ) · PD(tᵢ₋₁, tᵢ)

El **ajuste de valoración por riesgo de crédito** (CVA, *credit valuation adjustment*) es lo que vale hoy la pérdida esperada por el incumplimiento de la contraparte. Se resta del valor libre de riesgo del contrato. Con la contraparte que incumple en el instante $\tau$,

$$
\mathrm{CVA}=E\bigl[\mathrm{LGD}\cdot D(\tau)\,V(\tau)^+\,\mathbf 1\{\tau\le T\}\bigr].\tag{14.11}
$$

**Teorema 14.18** (CVA con exposición e incumplimiento independientes). Si LGD es constante y $\tau$ es independiente del proceso $(V,D)$, con distribución $F(t)=P(\tau\le t)$ y supervivencia $S=1-F$, entonces

$$
\mathrm{CVA}=\mathrm{LGD}\int_{(0,T]}\mathrm{EE}^\ast(t)\,dF(t)\approx \mathrm{LGD}\sum_{i=1}^m\mathrm{EE}^\ast(t_i)\,\bigl[S(t_{i-1})-S(t_i)\bigr],\tag{14.12}
$$

con $\mathrm{EE}^\ast(t)=E[D(t)V(t)^+]$ y una partición $0=t_0<\dots<t_m=T$.

**Demostración · [Teorema 14.18](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-cva).** Condicionando en $\tau=t$, la independencia permite calcular $E[D(t)V(t)^+\mid\tau=t]=E[D(t)V(t)^+]=\mathrm{EE}^\ast(t)$. Integrando sobre la ley de $\tau$, restringida a $(0,T]$, sale la integral (la positividad permite intercambiar el orden, por Tonelli). La suma es su aproximación con la función escalonada que en cada tramo $(t_{i-1},t_i]$ toma el valor $\mathrm{EE}^\ast(t_i)$, pues $\int_{(t_{i-1},t_i]}dF=S(t_{i-1})-S(t_i)$.

∎

$\mathrm{PD}(t_{i-1},t_i)=S(t_{i-1})-S(t_i)$ es la probabilidad de incumplir en el tramo (no la condicionada a haber sobrevivido). Con intensidad constante $\lambda$, $S(t)=e^{-\lambda t}$; la [supervivencia y la intensidad](https://aaramirez.github.io/mate-riesgo-financiero/11-modelos-estructurales-y-de-intensidad.html) son del cap. 11, donde también se ve cómo sacarlas de un diferencial de crédito. Con el triángulo del crédito, $\lambda\cdot\mathrm{LGD}$ es un diferencial: aquí, 120 puntos básicos (pb) al año.

Con el swap: $\lambda=2\,\%$, $\mathrm{LGD}=60\,\%$, tramos trimestrales y la EE descontada al final de cada uno. El resultado es

$$
\mathrm{CVA}=4\,048{,}51\text{ dólares}.
$$

Es el 0,04 % del nocional, o, como prima anual corriente (dividiendo por la anualidad $\sum_iP(0,i)=4{,}4436$), unos 0,91 pb al año sobre el nocional. Con la EE del inicio del tramo saldría 4 028 y con la media de los extremos, 4 038: la elección pesa poco con 20 tramos. Olvidar el descuento sí pesa: 4 538 dólares.

> **Laboratorio interactivo: CVA: combina el perfil de exposición con una curva de PD de la contraparte y mira el CVA y qué tramo de plazo lo produce**
>
> Arranca en el caso: 4 048,51 dólares. **Apuesta antes**: si la intensidad de la contraparte crece del 1 % al 5 %, ¿qué año produce más CVA? Luego prueba curvas invertidas y propias.
>
> La exposición descontada EE* es la del curso (100 000 trayectorias). Elige tu apuesta para cambiar la curva.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-5

*Diagrama: **Aporte de cada año al CVA** con intensidad plana. El máximo de la exposición, poco antes del año 2, se traslada al aporte.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-9))

El CVA pesa dos cosas en cada fecha: cuánto se debería y con qué probabilidad falla la otra parte. Con una curva de PD invertida (una contraparte en apuros hoy) el riesgo se concentra al principio. Lo que hay aquí es el CVA **unilateral**: solo cuenta el incumplimiento de la contraparte. El del propio banco da el **DVA** (*debit valuation adjustment*), que tiene sentido contable y es polémico: el banco gana cuando su propio crédito empeora.

### Práctica (en la terminal): Simula en Python la exposición de un swap de tasa fija a cinco años y calcula su EE, su PFE y un CVA con intensidad constante

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. Usa `rf.SWAP` para los datos del contrato.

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

1. Guarda este programa como `swap_exposicion.py`.

```
"""Cap. 14: exposición de un swap con tasa corta de Vasicek, EE, PFE y CVA. Uso: python swap_exposicion.py"""
import matplotlib.pyplot as plt
import numpy as np

import rf

S = rf.SWAP
ka, th, sg, r0, noc = S["kappa"], S["theta"], S["sigma"], S["r0"], S["nocional"]
N_TRAY, DT, PASOS = 100_000, 0.25, 20

def bono(r, t):
    """Precio de un bono cupón cero a plazo t con tasa corta r (Vasicek)."""
    b = (1 - np.exp(-ka * t)) / ka
    return np.exp((b - t) * (th - sg**2 / (2 * ka**2)) - sg**2 * b**2 / (4 * ka) - b * r)

K = (1 - bono(r0, 5)) / sum(bono(r0, i) for i in range(1, 6))     # tasa fija par
rng = np.random.default_rng(2026)
r = np.full(N_TRAY, r0)
integral = np.zeros(N_TRAY)                  # para descontar: exp(-integral de r)
L = np.full(N_TRAY, 1 / bono(r0, 1) - 1)     # tasa variable ya fijada del primer año
t, ee, pfe, ee_desc = [0.0], [0.0], [0.0], [0.0]

for i in range(1, PASOS + 1):
    ahora = i * DT
    # paso exacto del proceso de Ornstein-Uhlenbeck
    nueva = th + (r - th) * np.exp(-ka * DT) + sg * np.sqrt((1 - np.exp(-2 * ka * DT)) / (2 * ka)) * rng.standard_normal(N_TRAY)
    integral += (r + nueva) / 2 * DT
    r = nueva
    if i % 4 == 0 and ahora < 5:             # fecha de pago: se fija la variable del año siguiente
        L = 1 / bono(r, 1) - 1
    if ahora < 5:
        nx = i // 4 + 1                      # próximo pago
        V = noc * ((1 + L) * bono(r, nx - ahora) - bono(r, 5 - ahora)
                   - K * sum(bono(r, j - ahora) for j in range(nx, 6)))
    else:
        V = np.zeros(N_TRAY)
    E = np.maximum(V, 0)
    t.append(ahora)
    ee.append(E.mean())
    pfe.append(np.quantile(E, 0.975))
    ee_desc.append((np.exp(-integral) * E).mean())

t, ee, pfe, ee_desc = map(np.array, (t, ee, pfe, ee_desc))
pd_tramo = np.exp(-S["lam"] * t[:-1]) - np.exp(-S["lam"] * t[1:])
cva = S["lgd"] * np.sum(ee_desc[1:] * pd_tramo)

print(f"tasa fija par: {100 * K:.4f} %")
print(f"EE máxima:  {ee.max():.4f} M en t = {t[ee.argmax()]:.2f} años")
print(f"PFE máxima: {pfe.max():.4f} M en t = {t[pfe.argmax()]:.2f} años")
print(f"EE media del primer año (EPE): {ee[1:5].mean():.4f} M")
print(f"CVA: {cva * 1e6:,.2f} dólares")

plt.plot(t, ee, "o-", label="EE")
plt.plot(t, pfe, "s-", label="PFE 97,5 %")
plt.xlabel("años")
plt.ylabel("millones de dólares")
plt.legend()
plt.tight_layout()
plt.savefig("exposicion_swap.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python swap_exposicion.py

# macOS y Linux
python3 swap_exposicion.py
```

**Qué observar:** tasa par 4,0586 %, EE máxima 0,1165 M y PFE máxima 0,5608 M, ambas en $t=1{,}75$, EPE del primer año 0,0670 M y CVA 4 048,51 dólares. Mira en qué año está el pico y cómo cae el perfil en cada pago. Cambia `S["sigma"]` o el número de trayectorias y compara.

El **capital por riesgo de CVA** existe aparte del capital por incumplimiento, porque el precio del CVA cambia antes de que nadie quiebre. El Comité de Basilea señaló en 2011 que, en la crisis de 2007-2009, [cerca de dos tercios](https://www.bis.org/press/p110601.htm) de las pérdidas por riesgo de contraparte fueron ajustes de CVA y solo un tercio incumplimientos reales. Desde 2023 el marco tiene un enfoque básico (**BA-CVA**, *basic approach*), el de partida, y uno estándar (**SA-CVA**, *standardised approach*) que requiere aprobación del supervisor; están en el capítulo **MAR50** (*market risk*, riesgo de mercado) ([MAR50](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/50/inforce/2023-01-01/published/2020-07-08)).

## Riesgo de correlación adversa (wrong-way risk) y el multiplicador α de Basilea

El teorema anterior pide independencia. La **correlación adversa** (WWR, *wrong-way risk*) es lo que pasa cuando la exposición es alta justo cuando la contraparte está más cerca de incumplir. La favorable (*right-way risk*) es lo contrario. Basilea distingue el riesgo **general**, cuando la probabilidad de incumplimiento se correlaciona con factores de mercado, y el **específico**, cuando la propia naturaleza de la operación ata la exposición al incumplimiento de esa contraparte ([CRE50.35 y 50.36](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/50/inforce/2019-12-15/published/2024-07-05)). Un ejemplo del segundo: un banco compra protección contra la quiebra de una empresa a otra del mismo grupo.

Para ver el efecto se ata el instante de incumplimiento al factor de la exposición sin cambiar su distribución. Sea $Z_t=(r_t-E[r_t])/\mathrm{sd}(r_t)$ y $A=-\rho Z_t+\sqrt{1-\rho^2}\,\varepsilon$, con $\varepsilon$ normal estándar independiente. Se toma $\tau\le t$ cuando $A\le\Phi^{-1}(F(t))$, como en la [cópula gaussiana](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html). Con $\rho>0$, una tasa alta (que favorece al banco, que paga fija) adelanta el incumplimiento.

> **Laboratorio interactivo: Correlación adversa: correlaciona la exposición con la PD de la contraparte y mira subir el CVA**
>
> **Apuesta antes**: con correlación 0,5 entre la tasa y el incumplimiento, ¿cuánto cambia el CVA de 4 048,51 dólares, si la PD de cada trimestre es la misma? Luego recorre $\rho$ de $-0{,}9$ a $0{,}9$.
>
> La probabilidad de incumplir en cada trimestre se mueve con la tasa de ese momento, sin cambiar su promedio. La razón CVA(ρ)/CVA(0) se simula con 4 000 trayectorias y se aplica a la cifra del curso.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-lab-6

**Proposición 14.19** (la PD se conserva). Para cada trimestre $(a,b]$ se asigna, dado $Z_b=z$, la probabilidad

$$
p(z)=\Phi\!\Bigl(\frac{\Phi^{-1}(F(b))+\rho z}{\sqrt{1-\rho^2}}\Bigr)-\Phi\!\Bigl(\frac{\Phi^{-1}(F(a))+\rho z}{\sqrt{1-\rho^2}}\Bigr),\tag{14.13}
$$

y entonces $E[p(Z_b)]=F(b)-F(a)$. El CVA es $\mathrm{LGD}\sum_iE\bigl[D(t_i)V(t_i)^+\,p_i(Z_{t_i})\bigr]$.

**Demostración · [Proposición 14.19](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-wwr).** Para una constante $c$, dado $Z=z$, $P(-\rho Z+\sqrt{1-\rho^2}\varepsilon\le c\mid Z=z)=\Phi\bigl((c+\rho z)/\sqrt{1-\rho^2}\bigr)$. Como $-\rho Z+\sqrt{1-\rho^2}\varepsilon$ es normal estándar (varianza $\rho^2+1-\rho^2=1$), al promediar sobre $Z$ se obtiene $\Phi(c)$. Con $c=\Phi^{-1}(F(b))$ y $c=\Phi^{-1}(F(a))$ y restando sale $F(b)-F(a)$. La fórmula del CVA es la de [(14.11)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-cva) condicionada a $Z_{t_i}$ en cada tramo.

∎

La cópula se aplica fecha por fecha al factor de ese momento: es una simplificación, no un modelo conjunto de la trayectoria entera. Con 100 000 trayectorias, el CVA pasa de 4 049 dólares ($\rho=0$) a 9 575 con $\rho=0{,}5$ (2,4 veces), a 14 067 con $\rho=0{,}8$ y baja a 802 con $\rho=-0{,}5$.

*Diagrama: **CVA y correlación.** La PD es la misma en toda la curva; solo cambia en qué escenarios cae el incumplimiento.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#14-diagrama-10))

Capturar la correlación adversa exactamente, con toda la cartera y todas las contrapartes, es difícil. Basilea usa un atajo: en el método de modelos internos, $\mathrm{EAD}=\alpha\cdot\mathrm{EEPE}$ con $\alpha=1{,}4$. El supervisor puede exigir más (por baja granularidad, exposiciones altas a la correlación adversa general, o fuerte correlación entre los valores de mercado de las contrapartes) y un banco puede estimar el suyo, con un mínimo de 1,2 y aprobación ([CRE53.14 a 53.16](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/53/inforce/2023-01-01/published/2020-06-05)). El método estándar para la exposición, **SA-CCR** (*standardised approach for counterparty credit risk*), usa $\mathrm{EAD}=1{,}4\,(\mathrm{RC}+\mathrm{PFE})$, con **RC** (*replacement cost*, costo de reemplazo) y la PFE de ese método (CRE52).

**Proposición 14.20** (por qué α sería 1). Sea una cartera de $n$ contrapartes con pérdidas $\mathrm{LGD}_i\,E_i\,D_i$, donde dado el factor sistemático $Y$ los pares $(E_i,D_i)$ son independientes entre sí, las exposiciones $E_i$ son independientes de $Y$ y de los $D_i$, $P(D_i=1\mid Y)=p_i(Y)$, y ninguna contraparte pesa más que una fracción $O(1/n)$ del total. Entonces, cuando $n\to\infty$, la pérdida dividida por el total converge a la misma que con exposiciones deterministas $E[E_i]$: el capital calculado con EPE no subestima y $\alpha=1$.

**Demostración · [Proposición 14.20](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-alfa).** Dado $Y$, $L_n=\sum w_iE_iD_i$ con $w_i=O(1/n)$ (suponiendo $E_i$ de varianza acotada). Su media condicional es $\sum w_i\,E[E_i]\,p_i(Y)$, por la independencia de $E_i$ y $D_i$, y su varianza condicional es a lo sumo $\sum w_i^2E[E_i^2]=O(1/n)$. Por la desigualdad de Chebyshev, $L_n$ menos su media condicional tiende a 0 en probabilidad, y esa media es exactamente la pérdida condicional de una cartera de exposiciones $E[E_i]$.

∎

Las hipótesis que fallan explican el $\alpha>1$: hay pocas contrapartes grandes, las exposiciones dependen de los mismos factores que los incumplimientos (correlación adversa) y varían a la vez (correlacionadas entre sí).

> **En la práctica.** Los bancos calculan estos perfiles con **motores de exposición** que simulan todos los factores de mercado y revalúan la cartera en cientos de fechas. El proyecto libre [Open Source Risk Engine](https://opensourcerisk.org/) (**ORE**, motor de riesgo de código abierto), construido sobre [QuantLib](https://www.quantlib.org/), lo hace con ficheros de cartera y de mercado; las plataformas comerciales de riesgo de contraparte hacen lo mismo. Las operaciones compensadas en una CCP reducen la exposición bilateral, pero la trasladan a la cámara, que pide márgenes iniciales y de variación.

## Ejercicios

**Ejercicio 14.1** ★☆☆. Un contrato vale hoy, para el banco, $-0{,}3$ M, y en un año $V\sim N(-0{,}3;\,0{,}5^2)$. Calcula la EE y la PFE al 97,5 % a un año.

**Pista.** Usa [(14.2)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-normal) con $\mu/s=-0{,}6$: $\Phi(-0{,}6)=0{,}2743$, $\phi(0{,}6)=0{,}3332$, $z_{0{,}975}=1{,}960$.

**Solución.** $\mathrm{EE}=-0{,}3\cdot0{,}2743+0{,}5\cdot0{,}3332=0{,}0843$ M. $\mathrm{PFE}=-0{,}3+0{,}5\cdot1{,}960=0{,}68$ M. El valor esperado es negativo y la exposición esperada, positiva.

**Ejercicio 14.2** ★☆☆. Tres operaciones valen hoy 0,4, $-0{,}7$ y 0,2 M. ¿Cuál es la exposición con y sin compensación? ¿Y si el signo de la segunda se invierte?

**Pista.** Compara $(\sum V_i)^+$ con $\sum V_i^+$.

**Solución.** Con compensación $(0{,}4-0{,}7+0{,}2)^+=0$; sin ella $0{,}6$ M. Con $+0{,}7$, todos son positivos: $1{,}3$ M en ambos casos (igualdad de [Teorema 14.13](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-netting)).

**Ejercicio 14.3** ★★☆. Con $\mathrm{EE}^\ast$ constante $e$ en $[0,T]$ e intensidad constante $\lambda$, demuestra que $\mathrm{CVA}=\mathrm{LGD}\,e\,(1-e^{-\lambda T})$. Evalúalo con $e=0{,}08$ M, $T=5$ y los datos del banco.

**Pista.** La integral de $dF$ en $(0,T]$ es $F(T)$.

**Solución.** Por [(14.12)](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#eq:rf14-suma), $\mathrm{CVA}=\mathrm{LGD}\,e\int_0^TdF=\mathrm{LGD}\,e\,F(T)$ con $F(T)=1-e^{-\lambda T}=0{,}0952$. Sale $0{,}6\cdot0{,}08\cdot0{,}0952=0{,}00457$ M, unos 4 570 dólares, del orden del CVA del swap.

**Ejercicio 14.4** ★★☆. En el juguete de [Proposición 14.11](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-jorobita), ¿dónde está el máximo si la amortización es cuadrática, $V=c(T-t)^2\sigma\sqrt t\,Z$?

**Pista.** Deriva $(T-t)^2\sqrt t$.

**Solución.** $f'(t)=(T-t)\bigl[-2\sqrt t+\frac{T-t}{2\sqrt t}\bigr]=(T-t)\frac{T-5t}{2\sqrt t}$, que se anula en $t=T/5$ dentro de $(0,T)$: cuanto antes se amortiza, antes llega el pico.

**Ejercicio 14.5** ★★☆. Demuestra que, con un importe mínimo de transferencia $M$ y sin desfase, si la garantía que se entrega es $C=(V-H)^+$ cuando ese exceso supera $M$ y $C=0$ si no, entonces $E_c\le H+M$.

**Pista.** Distingue si $(V-H)^+>M$.

**Solución.** Si $(V-H)^+>M$, se entrega todo y $E_c=\min(V^+,H)\le H$ por [Proposición 14.16](https://aaramirez.github.io/mate-riesgo-financiero/14-riesgo-de-contraparte.html#rf14-umbral). Si no, $C=0$ y $E_c=V^+$ con $V-H\le M$, es decir, $V\le H+M$: $E_c\le H+M$.

**Ejercicio 14.6** ★★★. Demuestra que si la exposición descontada es independiente de $\tau$ y $\mathrm{EE}^\ast$ es creciente, la suma con $\mathrm{EE}^\ast(t_i)$ (al final del tramo) sobrestima el CVA y la del inicio lo subestima.

**Pista.** En cada tramo compara $\mathrm{EE}^\ast(t)$ con sus extremos e integra contra $dF$.

**Solución.** Si es creciente, $\mathrm{EE}^\ast(t_{i-1})\le\mathrm{EE}^\ast(t)\le\mathrm{EE}^\ast(t_i)$ en $(t_{i-1},t_i]$. Integrando contra $dF\ge0$ y sumando, la integral queda entre las dos sumas. En el swap la EE no es monótona, y por eso las dos cifras (4 048 y 4 028) no acotan el valor exacto.

**Ejercicio 14.7** ★★★. Sean $(Z,W)$ normales estándar con correlación $\rho$ y $g$ una función creciente y derivable. Demuestra que $E[g(Z)\,\mathbf 1\{W\ge-c\}]$ crece con $\rho$, y explica qué dice sobre el CVA acumulado hasta $b$ cuando la exposición crece con el factor.

**Pista.** Usa la identidad de Price (se cita): $\frac{\partial}{\partial\rho}E[g(Z)h(W)]=E[g'(Z)h'(W)]$.

**Solución.** La identidad, con $h(w)=\mathbf 1\{w\ge-c\}$ (su derivada es la masa puntual en $-c$), da $\frac{\partial}{\partial\rho}E[g(Z)h(W)]=\phi(-c)\,E[g'(Z)\mid W=-c]\ge0$ porque $g'\ge0$. Con $W=-A$ y $c=\Phi^{-1}(F(b))$, $\{W\ge-c\}=\{\tau\le b\}$: si $g(z)=E[D\,V^+\mid Z=z]$ crece, la exposición esperada en los escenarios con incumplimiento hasta $b$ crece con $\rho$. Para un tramo $(a,b]$ es una resta de dos términos así y la monotonía no está garantizada.

## Con la IA

### Prompt para la IA: Revisa mi perfil de exposición

```
Te describo un contrato (tipo, nocional, plazo, pagos, factor de riesgo, contraparte, garantías) y el perfil de EE y PFE que obtuve. Hazme de validador: pregúntame, de a una, por los supuestos (medida de probabilidad, pagos intermedios, compensación, período de margen, descuento, dependencia entre exposición e incumplimiento) y dime qué prueba de sentido harías. No inventes cifras.
```

## La idea clave

La exposición de un derivado es $E(t)=V(t)^+$, un proceso estocástico cuyos resúmenes son la EE, la PFE y la EEPE. En un swap sube y baja con la dispersión de la tasa y los pagos que quedan; en un forward crece hasta el final. La compensación nunca aumenta la exposición, las garantías dejan la del período de margen, y el CVA es la integral de la EE descontada contra la probabilidad de incumplir, salvo que la exposición y el incumplimiento vayan juntos: la correlación adversa lo multiplica.

*En un derivado, lo que se puede perder no es un número sino un proceso, y el riesgo es su parte positiva.*

## Pruébate

### Pruébate

- **¿Por qué la exposición no puede ser negativa?**
  Respuesta: Porque si el contrato vale en contra del banco y la contraparte quiebra, el banco igual debe pagarlo: no gana nada.
- **¿Para qué sirve la PFE y para qué la EE?**
  Respuesta: La PFE, para límites; la EE, para precio (CVA) y capital.
- **¿Qué distingue la EEPE de la EPE?**
  Respuesta: La EEPE usa la EE efectiva (máximo acumulado) en el primer año.
- **¿Cuándo no ayuda la compensación?**
  Respuesta: Cuando todas las operaciones tienen el mismo signo, o no hay acuerdo que la haga exigible en quiebra.
- **¿Qué exposición queda con umbral cero y margen de 10 días?**
  Respuesta: La del movimiento del valor durante esos 10 días.
- **¿Qué supone $\mathrm{CVA}=\mathrm{LGD}\sum\mathrm{EE}^\ast\cdot\mathrm{PD}$?**
  Respuesta: LGD constante e independencia entre exposición e incumplimiento.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el margen inicial y en qué se diferencia del margen de variación?
   Pista: busca «initial margin variation margin uncleared derivatives».
2. ¿Qué es el FVA, el ajuste por el costo de fondeo, y por qué generó debate?
   Pista: busca «funding valuation adjustment debate».
3. ¿Qué es una cláusula de cierre anticipado por cambio de calificación y qué riesgo crea para la contraparte que rebaja?
   Pista: busca «rating trigger collateral».
4. ¿Cómo se calcula la exposición futura con menos simulaciones usando regresión (least squares Monte Carlo)?
   Pista: busca «American Monte Carlo exposure».
5. ¿Qué pasa con las operaciones de un banco si quiebra una cámara de compensación central?
   Pista: busca «CCP default waterfall».

## Para saber más

### Para saber más

- [Comité de Basilea: CRE53, método de modelos internos para el riesgo de contraparte](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/53/inforce/2023-01-01/published/2020-06-05) · EE efectiva, EEPE y el multiplicador α
- [Comité de Basilea: CRE52, método estándar SA-CCR](https://www.bis.org/committees/bcbs/basel-framework/standard/cre/52/inforce/2023-01-01/published/2020-06-05) · la exposición al incumplimiento sin modelo propio y los mínimos del período de margen
- [Comité de Basilea: MAR50, capital por riesgo de CVA](https://www.bis.org/committees/bcbs/basel-framework/standard/mar/50/inforce/2023-01-01/published/2020-07-08) · los enfoques básico y estándar
- [Credit valuation adjustment (Wikipedia)](https://en.wikipedia.org/wiki/Credit_valuation_adjustment) · definición y fórmulas, en inglés
- [Vasicek model (Wikipedia)](https://en.wikipedia.org/wiki/Vasicek_model) · el proceso de la tasa corta y el precio del bono
- [Jamshidian's trick (Wikipedia)](https://en.wikipedia.org/wiki/Jamshidian%27s_trick) · cómo descomponer una swaption en opciones sobre bonos
- [Open Source Risk Engine](https://opensourcerisk.org/) · motor libre de exposición y de ajustes de valoración como el CVA (la familia XVA, X-value adjustments)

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

donde $P^\ast(A)$ es la probabilidad de $A$ con montos independientes de ley $X\mid X\ge u$. La suma vale $e^{\lambda(1-p)}$, así que $P(M=m,A)=e^{-\lambda p}\frac{(\lambda p)^m}{m!}P^\ast(A)$.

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

**Demostración · [Teorema 15.4](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-verosimilitud).** Para $x\ge u$, $P(X\le x\mid X\ge u)=\frac{F_\theta(x)-F_\theta(u)}{1-F_\theta(u)}$; derivando, la densidad condicionada es $f_\theta(x)/[1-F_\theta(u)]$. La log-verosimilitud de la muestra es la suma de sus logaritmos. Para la lognormal, $f(x)=\frac{1}{x\sigma\sqrt{2\pi}}e^{-(\ln x-\mu)^2/2\sigma^2}$ y $1-F(u)=1-\Phi\bigl(\frac{\ln u-\mu}{\sigma}\bigr)=\Phi\bigl(\frac{\mu-\ln u}{\sigma}\bigr)$. Los términos $-\ln x_i$ y $-\frac12\ln2\pi$ no dependen de $(\mu,\sigma)$.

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

**Las dos leyes.** Para la lognormal, $y(s)=e^{\mu+\sigma z(s)}$ con $z(s)=\Phi^{-1}(1-s)$, y $z'(s)=-1/\phi(z(s))$. La desigualdad de Mills, $1-\Phi(z)\le\phi(z)/z$, da $\phi(z(v))\ge v\,z(v)$. Entonces $|z(sc)-z(s)|\le\bigl|\int_s^{sc}\frac{dv}{v\,z(v)}\bigr|\le\frac{|\ln c|}{\min z}$, con el mínimo tomado entre $s$ y $sc$. Si $c\to1$ y $s\to0$, el mínimo crece sin cota y $\ln c\to0$: el cociente $y(sc)/y(s)\to1$. Para la GPD, $y(s)=t_0+\frac{\beta}{\xi}\bigl[(s/s_0)^{-\xi}-1\bigr]$, y $y(sc)/y(s)\to c^{-\xi}\to1$ cuando $c\to1$.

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

**Demostración · [Proposición 15.8](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-escenario-ln).** $\bar F(x)=1-\Phi\bigl(\frac{\ln x-\mu}{\sigma}\bigr)=\frac{1}{\lambda d}$ equivale a $\frac{\ln x-\mu}{\sigma}=z$ porque $\Phi$ es estrictamente creciente. Se despeja $\mu$ o $\sigma$; la segunda es positiva si $\ln x>\mu$ y $z>0$.

∎

Una frase da una ecuación para dos parámetros: hay que elegir cuál absorbe el escenario (o usar dos frases). Para combinar con los datos, el marco bayesiano trata el parámetro como incierto; el experto aporta la distribución previa y los datos la actualizan.

**Teorema 15.9** (dos actualizaciones conjugadas). (a) Si $\lambda\sim\mathrm{Gamma}(a,b)$ (densidad $\propto\lambda^{a-1}e^{-b\lambda}$) y en $T$ años se ven $n$ eventos Poisson, la posterior es $\mathrm{Gamma}(a+n,b+T)$. (b) Si $\mu\sim N(m_0,\tau^2)$ y $y_1,\dots,y_n\sim N(\mu,\sigma^2)$ con $\sigma$ conocida, la posterior de $\mu$ es normal con media

$$
Z\,\bar y+(1-Z)\,m_0,\qquad Z=\frac{n}{n+\sigma^2/\tau^2}.\tag{15.9}
$$

**Demostración · [Teorema 15.9](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-conjugadas).** (a) La posterior es proporcional a $\lambda^{a-1}e^{-b\lambda}\cdot\frac{(\lambda T)^n}{n!}e^{-\lambda T}\propto\lambda^{a+n-1}e^{-(b+T)\lambda}$. (b) El exponente de la posterior es $-\frac{(\mu-m_0)^2}{2\tau^2}-\sum_i\frac{(y_i-\mu)^2}{2\sigma^2}$. Como función de $\mu$ es una parábola: el coeficiente de $\mu^2$ es $-\frac12\bigl(\tau^{-2}+n\sigma^{-2}\bigr)$ y el de $\mu$, $m_0\tau^{-2}+n\bar y\sigma^{-2}$. Completando el cuadrado, es normal con precisión $P=\tau^{-2}+n\sigma^{-2}$ y media $(m_0\tau^{-2}+n\bar y\sigma^{-2})/P$. Multiplicando numerador y denominador por $\sigma^2$ sale [(15.9)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-credibilidad).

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

**Demostración · [Teorema 15.11](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-suma-com).** $S=g(U)$ con $g=\sum_c q_c$, no decreciente y continua por la izquierda (lo son los cuantiles). Para $g$ así, $\{u:g(u)\le x\}$ es un intervalo $(0,u_x]$ (con extremos según corresponda), y $g(u)\le x$ equivale a $u\le u_x$, luego $P(g(U)\le x)=u_x$. El menor $x$ con $u_x\ge\alpha$ es $g(\alpha)$: si $x\ge g(\alpha)$, entonces $u_x\ge\alpha$; si $u_x\ge\alpha$, entonces $g(\alpha)\le g(u_x)\le x$.

∎

**Teorema 15.12** (suma de Poisson compuestas independientes). Si las $S_c$ son independientes, Poisson $\lambda_c$ con severidad $F_c$, entonces $S$ es Poisson compuesta con $\lambda=\sum_c\lambda_c$ y severidad $F=\sum_c(\lambda_c/\lambda)F_c$.

**Demostración · [Teorema 15.12](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-suma-ind).** La función característica de $S_c$ es $\exp\{\lambda_c(\varphi_c(t)-1)\}$, con $\varphi_c$ la de la severidad. Por independencia, la de $S$ es $\exp\bigl\{\sum_c\lambda_c(\varphi_c(t)-1)\bigr\}=\exp\{\lambda(\varphi(t)-1)\}$ con $\varphi=\sum_c(\lambda_c/\lambda)\varphi_c$, que es la característica de la mezcla $F$.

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

**Demostración · [Teorema 15.13](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-fair).** Los eventos son los intentos que prosperan: por [Proposición 15.2](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#rf15-adelgazamiento) (marca «éxito» con probabilidad $v$ en lugar de «supera $u$») su número es $\mathrm{Poisson}(\tau v)$ y sus costos son independientes de ese número, que es justo [(15.1)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-compuesta). Con [(15.2)](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html#eq:rf15-momentos), $E[S]=\tau v\,E[X]$ y, por independencia, $E[X]=E[P]+E[B]E[Q]=E[P]+\pi E[Q]$. Para la PERT: la media de una beta $(\alpha,\beta)$ es $\alpha/(\alpha+\beta)$ y $\alpha+\beta=2+4=6$. La media en $[a,c]$ es $a+(c-a)\alpha/6=a+\frac{(c-a)+4(m-a)}{6}=\frac{a+4m+c}{6}$.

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

---

# Riesgo de liquidez y de tasa en el balance: brechas, duración y valor económico

*Ganar dinero no basta para tener caja, y el margen del año no dice cuánto vale el banco. El balance de Banco Ejemplo, de 2 000 millones de dólares, sirve para las dos preguntas: en qué banda de tiempo puede faltar el efectivo, qué supuesto sobre los depositantes lo decide y cómo un cambio de la curva de tasas toca el margen y el valor económico.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores midieron cuánto puede perder el banco en la mesa, en la cartera de créditos o por un fallo operativo. Este mira el balance entero con dos preguntas. **¿Hay caja cuando hace falta?** Es el **riesgo de liquidez** (*liquidity risk*). **¿Qué pasa si cambian las tasas de interés?** Es el **riesgo de tasa en la cartera bancaria** (IRRBB, *interest rate risk in the banking book*): la que se mantiene para cobrar y pagar, no para negociar.

**Observación 16.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares (M) de activos. **Fausto Arismendi**, su director de riesgos, pide saber cuánto aguanta la caja y qué hace un cambio de tasas; **Nieves Landaeta** dirige la mesa de tesorería. Sus cifras son simuladas y están en [`rf.py`](https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py).

El balance, con su vencimiento contractual, es este:

| activos | M | pasivos y patrimonio | M |
|---|---|---|---|
| caja y reservas | 150 | depósitos a la vista | 800 |
| títulos del Estado | 250 | depósitos a plazo | 700 |
| créditos (empresas 500, consumo 400, hipotecas 600) | 1 500 | mayorista y bonos | 300 |
| otros activos | 100 | patrimonio | 200 |

> **Imagínalo así.** Una familia puede tener una casa que vale mucho más que sus deudas y no llegar a fin de mes, porque la casa no se convierte en dinero el día que vence el recibo. Y puede llegar holgada a fin de mes mientras la casa cambia de valor porque se movieron las tasas hipotecarias. Caja y valor son dos relojes.

## Brechas de liquidez por bandas: flujos contractuales, supuestos de comportamiento y el horizonte de supervivencia

**Definición 16.2** (brecha de liquidez y horizonte de supervivencia). Se divide el tiempo en bandas $j=1,\dots,J$. La **brecha de liquidez** (*liquidity gap*) de la banda es

$$
g_j=\text{entradas de caja}_j-\text{salidas de caja}_j ,
$$

y la **brecha acumulada** es $G_j=\sum_{i\le j}g_i$. El **horizonte de supervivencia** (*survival horizon*) es la primera banda $\tau$ con $G_\tau<0$; si no hay ninguna, se dice que el banco sobrevive todo el período mirado.

Las entradas incluyen la caja inicial, que se cuenta en la primera banda, lo que se venda de los títulos y el capital que devuelven los créditos; las salidas, los depósitos y la deuda que vencen. Se usan solo flujos de principal: los intereses se dejan fuera.

**Observación 16.3** (reprecio no es vencimiento). Un crédito a cinco años con tasa que se ajusta cada trimestre **vence** en cinco años y **se reprecia** en tres meses. La liquidez mira el primer reloj; el margen y el valor, el segundo. En `rf.py` son dos tablas: `VENCIMIENTOS`, por banda de liquidez, y `BALANCE`, por banda de reprecio.

*Diagrama: **Dos relojes para los mismos créditos.** Arriba, en qué banda cambia la tasa de los créditos a empresas; abajo, en qué banda vuelve el capital de todos los créditos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-1))

Lo que complica la brecha es que muchos saldos **no tienen fecha cierta**. Un depósito a la vista puede irse mañana según el contrato, pero la mayoría se queda años. Por eso el cálculo tiene dos capas: el **flujo contractual** y los **supuestos de comportamiento** (*behavioural assumptions*), que dicen qué pasará de verdad. El banco usa tres vistas de sus depósitos a la vista: la contractual (todo sale el primer día), una de calma y una de corrida.

*Diagrama: **De los saldos al horizonte de supervivencia.** El paso de comportamiento es el que se discute.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-2))

> **Laboratorio interactivo: Brechas de liquidez: mueve la corrida, la renovación de créditos y de depósitos a plazo y mira dónde se acaba la caja**
>
> Arranca en calma renovando la mitad de los créditos que vencen: la caja se acaba entre 1 y 3 meses. Prueba cuánto hay que frenar esa renovación para ganar tiempo. **Apuesta antes**: si la corrida llega a su tamaño de diseño (intensidad 1), ¿en qué banda se acaba la caja? Compruébalo, vuelve a frenar la renovación y mira la vista contractual.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-1

Con las cifras del banco, y sin renovar ningún crédito que vence, las tres vistas dan:

| acumulada (M) | 1 día | 2-7 días | 8-30 días | 1-3 meses | 3-6 meses | 6-12 meses | >1 año |
|---|---|---|---|---|---|---|---|
| contractual | −657 | −610 | −530 | −580 | −630 | −630 | 100 |
| calma | 133 | 160 | 200 | 110 | 30 | 0 | 100 |
| corrida | 63 | −30 | −70 | −210 | −320 | −370 | 100 |

*Diagrama: **Las tres vistas acumuladas, sin renovar créditos.** La misma cartera sobrevive más de un año o menos de una semana según lo que se suponga de los depositantes.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-3))

**Proposición 16.4** (supuestos más severos no alargan el horizonte). Sean dos juegos de flujos con brechas $g_j$ y $g'_j$ tales que $G'_j\le G_j$ en todas las bandas. Entonces el horizonte de supervivencia $\tau'$ no es posterior a $\tau$.

**Demostración · [Proposición 16.4](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-horizonte).** Si $\tau$ existe, $G_\tau<0$, luego $G'_\tau\le G_\tau<0$: la primera banda con $G'<0$ es, a lo sumo, $\tau$. Si $\tau$ no existe, no hay nada que probar.

∎

Fíjate en la hipótesis: se compara la **acumulada**, no banda por banda. Mover una salida de una banda lejana a una cercana baja $G$ en las bandas intermedias sin cambiar el total, y eso basta para acortar el horizonte.

Ante $G_\tau<0$ el banco tiene tres palancas: más activos líquidos, plazos de financiación más largos o menos créditos nuevos. La corrida es un **escenario de estrés** y no tiene una probabilidad asignada.

## Depósitos sin vencimiento: modelos de decaimiento y de núcleo estable

Los **depósitos sin vencimiento** (NMD, *non-maturity deposits*) son la mayor partida del pasivo y la que menos dice su contrato. El modelo habitual parte el saldo en dos.

**Definición 16.5** (núcleo estable y decaimiento). De un saldo $S_0$, una fracción $1-c$ es **volátil** y sale de inmediato; la fracción $c$ es el **núcleo estable** (*core deposits*) y se va reduciendo según $S(t)=c\,S_0\,e^{-kt}$, con **tasa de decaimiento** (*decay rate*) $k>0$. El saldo que sale entre $t$ y $t+dt$ es $kcS_0e^{-kt}dt$.

En la tabla de reprecio del banco, 120 de los 800 M salen en el primer mes y el núcleo de 680 se reparte hasta los 5 años, con un plazo medio de 2,71 años. Con $c=0{,}85$ y $k=0{,}37$ (es decir, $1/k\approx 2{,}7$ años) el modelo reproduce esas dos cifras. En la práctica $k$ se estima con el historial: la regresión de $\ln S(t)$ contra $t$ da una recta de pendiente $-k$, siempre que las tasas no hayan cambiado mucho en la ventana.

> **Laboratorio interactivo: Depósitos estables: mueve el núcleo y la tasa de decaimiento y mira las bandas y la duración del pasivo**
>
> Arranca en la tabla del banco, con un plazo medio de reprecio de 2,31 años. **Apuesta antes**: si $k$ pasa de 0,37 a 0,74 (los depositantes se van el doble de rápido), ¿el valor presente de lo que el banco les debe baja, queda igual o sube? Mira también cuándo se pasan los topes de Basilea.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-2

**Teorema 16.6** (valor y duración de un depósito que decae). Si el depósito no paga interés y se descuenta a la tasa continua $y>0$, su valor presente (**PV**, *present value*) por unidad de saldo y su duración son

$$
\begin{gathered}\frac{PV}{S_0}=1-c+\frac{ck}{k+y},\\ D=\frac{ck/(k+y)^2}{1-c+ck/(k+y)} .\end{gathered}\tag{16.1}
$$

La duración crece con $c$ y, si $k\ge y$, decrece con $k$.

**Demostración · [Teorema 16.6](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-decaimiento).** El flujo volátil vale $1-c$ (plazo cero). El núcleo vale $\int_0^\infty kce^{-kt}e^{-yt}dt=ck/(k+y)$. La duración es el plazo medio ponderado por valor presente: el numerador es $\int_0^\infty t\,kc\,e^{-(k+y)t}dt=ck/(k+y)^2$ y el denominador, $PV/S_0$. Simplificando,

$$
D=\frac{ck}{(k+y)(k+y-cy)} .
$$

Al crecer $c$ el numerador sube y el factor $k+y-cy$ baja, así que $D$ crece. Para $k$,

$$
\frac{\partial\ln D}{\partial k}=\frac1k-\frac1{k+y}-\frac1{k+y-cy}\le\frac1k-\frac{2}{k+y}=\frac{y-k}{k(k+y)},
$$

porque $k+y-cy\le k+y$. El lado derecho es $\le0$ si $k\ge y$.

∎

*Diagrama: **El núcleo que decae.** Los puntos son la tabla del banco; las curvas, el modelo con dos velocidades.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-4))

Con $c=0{,}85$, $k=0{,}37$ e $y=4\,\%$, $D=2{,}04$ años y $PV=0{,}917$ por unidad: la diferencia con 1 es el **valor de la franquicia** (*franchise value*) de tener un fondeo barato que no se va. El supervisor limita estos supuestos. El [método estandarizado del Comité de Basilea](https://www.bis.org/committees/bcbs/basel-framework/standard/srp/31/inforce/2026-01-01/published/2024-07-16) fija, por tipo de depósito, un máximo para la fracción de núcleo y para su plazo medio: 90 % y 5 años en depósitos minoristas transaccionales, 70 % y 4,5 años en minoristas no transaccionales y 50 % y 4 años en mayoristas. Los 85 % del banco caben solo si son transaccionales.

## Brechas de reprecio y la sensibilidad del margen financiero (NII) a un choque de tasas

El **margen financiero** (NII, *net interest income*) es lo que el banco cobra de intereses menos lo que paga. El **valor económico del patrimonio** (EVE, *economic value of equity*) es el valor presente de los activos menos el de los pasivos: cuánto vale hoy todo el balance. Son dos miradas sobre el mismo cambio de tasas, con horizontes distintos.

**Definición 16.7** (brecha de reprecio, NII y EVE). Sea $g_j$ la **brecha de reprecio** (*repricing gap*) de la banda $j$, activos menos pasivos que cambian de tasa en ella, y $t_j$ el punto medio de la banda en años. En el curso, el saldo de cada banda es su valor presente hoy y su flujo cae en $t_j$. Un **choque** $\delta(t)$ suma $\delta(t_j)$ a la tasa cero de la banda. Con un balance constante (cada saldo que vence se renueva), los cambios son

$$
\begin{gathered}\Delta\mathrm{NII}=\sum_j g_j\,\delta(t_j)\,(1-t_j)^+,\\ \Delta\mathrm{EVE}=\sum_j g_j\bigl(e^{-\delta(t_j)\,t_j}-1\bigr).\end{gathered}\tag{16.2}
$$

*Diagrama: **Un balance, un choque y dos cálculos.** El NII mira 12 meses; el EVE, todos los flujos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-5))

La brecha del banco, en M, es:

| banda | ≤1 m | 1-3 m | 3-12 m | 1-2 a | 2-3 a | 3-5 a | 5-10 a | >10 a |
|---|---|---|---|---|---|---|---|---|
| $g_j$ | 135 | 60 | −195 | −30 | −10 | −220 | 240 | 120 |
| acumulada | 135 | 195 | 0 | −30 | −40 | −260 | −20 | 100 |

> **Laboratorio interactivo: NII frente a EVE: sube o baja la curva y mira qué le pasa al margen y al valor**
>
> Arranca sin choque. **Apuesta antes**: con una subida paralela de 200 puntos básicos (pb), ¿qué pasa con el margen de los próximos 12 meses y con el valor económico? Prueba después otros tamaños y el signo contrario; cada punto queda dibujado.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-3

**Proposición 16.8** (de dónde salen las dos fórmulas). Con balance constante y la convención de [Definición 16.7](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-reprecio), las expresiones [(16.2)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-nii-eve) son el cambio de los intereses de los próximos 12 meses y el cambio del valor presente.

**Demostración · [Proposición 16.8](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-formulas).** Para el margen, con balance constante, el saldo $g_j$ gana la tasa vieja hasta $t_j$ y la tasa nueva durante lo que queda del año, $1-t_j$ si $t_j<1$, y nada si $t_j\ge1$. Su interés cambia en $g_j\,\delta(t_j)(1-t_j)^+$; los pasivos restan con el mismo argumento, y sumar da el cambio total. La segunda: el saldo $g_j$ es $CF_je^{-y_jt_j}$, con $CF_j$ su flujo en $t_j$ e $y_j$ la tasa base. Con la tasa $y_j+\delta(t_j)$ pasa a valer $g_je^{-\delta(t_j)t_j}$.

∎

Con $+200$ pb paralelos, $\Delta\mathrm{NII}=+2{,}13$ M y $\Delta\mathrm{EVE}=-44{,}13$ M, el 24,5 % del capital de nivel 1 ordinario, **CET1** (*Common Equity Tier 1*), de 180 M. La razón está en los pesos: el margen solo recibe las bandas de menos de un año, que suman 0; pero por los pesos $(1-t_j)$ la suma ponderada es $+106{,}3$. El valor recibe todas, con peso casi $t_j$, y las bandas largas positivas dominan.

*Diagrama: **Qué banda mueve qué.** Arriba, la brecha; abajo, lo que cada banda aporta a los dos cambios.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-6))

**Proposición 16.9** (cuándo se mueven en sentidos opuestos). Para un choque paralelo pequeño $\delta$, $\Delta\mathrm{NII}$ y $\Delta\mathrm{EVE}$ tienen signos opuestos si y solo si $AB>0$, donde $A=\sum_jg_j(1-t_j)^+$ y $B=\sum_jg_jt_j$ se suponen los dos distintos de cero.

**Demostración · [Proposición 16.9](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-signos).** Por [(16.2)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-nii-eve), $\Delta\mathrm{NII}=\delta A$ exactamente. Además $\Delta\mathrm{EVE}(0)=0$ y su derivada en $\delta=0$ es $-\sum_jg_jt_j=-B$, de modo que $\Delta\mathrm{EVE}=-\delta B+o(\delta)$. El producto es $-\delta^2AB+o(\delta^2)$, negativo para $\delta$ pequeño si $AB>0$ y positivo si $AB<0$.

∎

En el banco, $A=106{,}3$ y $B=2\,543{,}7$, los dos positivos. Nota que las tasas de los depósitos a la vista no suben en la misma medida que el mercado: la fracción que se traslada se llama **beta de depósitos** (*deposit beta*) y, si es menor que 1, mejora el margen. La tabla ya la incorpora al repartir el núcleo hasta los 5 años.

## Duración y convexidad del balance: la brecha de duración del patrimonio (la duración de un bono está en Matemática financiera)

La **duración** (*duration*) de un flujo de caja es su plazo medio ponderado por valor presente, y la **convexidad** (*convexity*), el promedio de los plazos al cuadrado; ambas se usan aquí con descuento continuo. La duración de un bono y la inmunización están en [Matemática financiera](https://aaramirez.github.io/mate-matematica-financiera/12-duracion-e-inmunizacion.html). Aquí se aplican al balance completo.

**Definición 16.10** (brecha de duración). Sean $A$ y $L$ los valores presentes de los activos y pasivos sensibles a la tasa, $D_A,D_L$ sus duraciones y $C_A,C_L$ sus convexidades. La **brecha de duración** (*duration gap*) sobre los activos es $(D_A A-D_L L)/A_{\text{total}}$, y $E=A-L$ es el patrimonio sensible.

En el banco: $A=1\,900$, $L=1\,800$, $D_A=2{,}89$, $D_L=1{,}64$, $C_A=24{,}05$ y $C_L=4{,}96$. Sobre los 2 000 M de activos totales, la brecha de duración es 1,27 años.

> **Laboratorio interactivo: Brecha de duración: cambia las duraciones de activos y pasivos y mira el patrimonio ante +200 pb**
>
> Arranca en las duraciones del balance. **Apuesta antes**: si igualas $D_L$ a $D_A$, ¿el patrimonio queda protegido ante +200 pb? Comprueba con el botón y busca después qué $D_L$ deja el cambio en cero.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-4

**Teorema 16.11** (cambio del valor económico por duración y convexidad). Para un choque paralelo $\delta$, con $K_1=D_AA-D_LL$ y $K_2=C_AA-C_LL$,

$$
\begin{gathered}\Delta\mathrm{EVE}=-K_1\,\delta+\tfrac12K_2\,\delta^2+R_3,\\ |R_3|\le\frac{|\delta|^3}{6}\sum_j|g_j|\,t_j^3e^{|\delta|t_j}.\end{gathered}\tag{16.3}
$$

**Demostración · [Teorema 16.11](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-duracion).** $f(\delta)=\Delta\mathrm{EVE}=\sum_jg_j(e^{-\delta t_j}-1)$ es infinitamente derivable, con $f(0)=0$, $f'(0)=-\sum_jg_jt_j$ y $f''(0)=\sum_jg_jt_j^2$. Como $g_j$ es activos menos pasivos de la banda, la primera suma es $D_AA-D_LL=K_1$ y la segunda, $K_2$. El teorema de Taylor con resto de Lagrange da [(16.3)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-taylor) con $R_3=\tfrac{\delta^3}{6}f'''(\xi)$ para un $\xi$ entre 0 y $\delta$, y $f'''(\xi)=-\sum_jg_jt_j^3e^{-\xi t_j}$, cuyo valor absoluto no pasa de $\sum|g_j|t_j^3e^{|\delta|t_j}$.

∎

**Corolario 16.12** (inmunizar no es igualar duraciones). El patrimonio es insensible en primer orden si $K_1=0$, es decir, si $D_L=D_A\,A/L$. La **duración del patrimonio** es $D_E=K_1/E$.

**Demostración · [Corolario 16.12](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-inmunizacion).** $K_1=D_AA-D_LL=0$ equivale a $D_L=D_AA/L$. Como $\Delta E/E\approx-K_1\delta/E$, la duración de $E$ es $K_1/E$.

∎

Con las cifras del banco, $K_1=2\,544$ y $D_E=25{,}4$ años: un patrimonio de 100 M sensibles se comporta como un bono cupón cero a 25 años. Se inmuniza con $D_L=3{,}06$, no con 2,89. A $+200$ pb la recta da $-50{,}87$ M y la parábola $-43{,}52$; el valor exacto, $-44{,}13$.

*Diagrama: **Recta, parábola y exacto.** La convexidad corrige la recta: en este balance la curva es convexa porque los activos son más largos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-7))

## Sensibilidad del valor económico del patrimonio (EVE) ante choques paralelos y no paralelos de la curva

La curva no sube siempre por igual en todos los plazos. El [estándar de Basilea sobre IRRBB](https://www.bis.org/bcbs/publ/d368.htm) (2016) pide seis escenarios para el EVE. Con $S$ el choque de corto plazo, $L_o$ el de largo y $t$ el plazo en años,

$$
\begin{gathered}\delta_{\text{corto}}(t)=S\,e^{-t/4},\\ \delta_{\text{largo}}(t)=L_o\,(1-e^{-t/4}),\end{gathered}\tag{16.4}
$$

son paralelo al alza y a la baja ($\pm P$), corto al alza y a la baja ($\pm\delta_{\text{corto}}$), **empinamiento** (*steepener*), $-0{,}65|\delta_{\text{corto}}|+0{,}9|\delta_{\text{largo}}|$, y **aplanamiento** (*flattener*), $0{,}8|\delta_{\text{corto}}|-0{,}6|\delta_{\text{largo}}|$. El curso usa los tamaños vigentes para el dólar: $P=200$, $S=300$ y $L_o=225$ pb.

**Observación 16.13** (los tamaños cambian). El Comité [recalibró los choques](https://www.bis.org/bcbs/publ/d578.htm) en julio de 2024, con aplicación desde el 1 de enero de 2026. Para el dólar, la calibración anterior era 200, 300 y 150 pb; la vigente es 200, 300 y **225** pb. El lab de abajo deja comparar las dos.

El supervisor marca un banco como **atípico** (*outlier*) si el peor de los seis escenarios hace perder más del 15 % de su capital de nivel 1. Este curso lo compara con el CET1 (180 M, umbral de 27 M), que no supera al capital de nivel 1: el criterio queda del lado prudente.

> **Laboratorio interactivo: Choques de curva: aplica los seis escenarios regulatorios y mira cuál es el peor para el banco**
>
> Antes de aplicarlos solo se ven las formas de los choques. **Apuesta** cuál hace más daño al valor y cuál al margen, aplica los seis y compáralos después con la calibración anterior (choque largo de 150 pb).
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-5

*Diagrama: **Los seis escenarios y su efecto.** Arriba, la forma de cada choque; abajo, el cambio del EVE (barras) y del NII (cifra).* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-8))

| escenario | ΔEVE (M) | % del CET1 | ΔNII (M) |
|---|---|---|---|
| paralelo al alza | −44,13 | 24,5 | +2,13 |
| paralelo a la baja | +58,93 | — | −2,13 |
| empinamiento | −51,20 | 28,4 | −2,36 |
| aplanamiento | +42,23 | — | +2,82 |
| corto al alza | +4,05 | — | +3,40 |
| corto a la baja | −4,28 | 2,4 | −3,40 |

El peor para el valor es el **empinamiento**: −51,20 M, el 28,4 % del CET1. Para el margen, el peor es el corto a la baja.

¿Por qué el empinamiento hace más daño que el paralelo, si en ninguna banda sube 200 pb? Porque importa **dónde** sube. En las bandas de más de 5 años, con brecha positiva, sube algo menos que el paralelo (141 y 193 pb) y aun así pierde 54,35 M, frente a 64,53. Pero en la banda de 3 a 5 años, con brecha de −220 M, sube solo 56 pb: la ganancia que compensaba la pérdida cae de 16,91 a 4,90 M. Y en los plazos de menos de 3 años las tasas bajan, y lo que aportan esas bandas pasa de +3,49 a −1,75 M. Con la calibración anterior ($L_o=150$) la parte larga subía menos, el empinamiento daba −36,41 M y el peor era el paralelo: la calibración decide cuál manda.

**Proposición 16.14** (los escenarios se combinan en primer orden). Para choques pequeños, $\Delta\mathrm{EVE}\approx-\sum_jg_jt_j\,\delta(t_j)$, lineal en $\delta$. En particular, el efecto del empinamiento es $-0{,}65$ veces el del corto al alza más $0{,}9$ veces el del largo al alza, hasta términos de segundo orden.

**Demostración · [Proposición 16.14](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-linealidad).** $\Delta\mathrm{EVE}(\delta)=\sum_jg_j(e^{-\delta_jt_j}-1)$, con $\delta_j=\delta(t_j)$. Cada término es $-\delta_jt_j+O(\delta_j^2t_j^2)$, de modo que la suma es lineal salvo un resto cuadrático. El empinamiento es la combinación $-0{,}65\,\delta_{\text{corto}}+0{,}9\,\delta_{\text{largo}}$, y la parte lineal respeta la combinación.

∎

### Práctica (en la terminal): NII y EVE del Banco Ejemplo con la curva del Tesoro de EE. UU.

Calcula los dos cambios ante +200 pb con la curva publicada del año. Trabaja en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `balance_tasas.py`.

```
"""Cap. 16: NII y EVE del Banco Ejemplo ante +200 pb con la curva del Tesoro de EE. UU."""
import datetime as dt
import io
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from rf import BALANCE, MEDIO, BANDAS, CET1, curva

URL = ("https://home.treasury.gov/resource-center/data-chart-center/interest-rates/"
       "daily-treasury-rates.csv/{a}/all?type=daily_treasury_yield_curve"
       "&field_tdr_date_value={a}&page&_format=csv")
PLAZOS = {"1 Mo": 1/12, "2 Mo": 1/6, "3 Mo": .25, "6 Mo": .5, "1 Yr": 1, "2 Yr": 2,
          "3 Yr": 3, "5 Yr": 5, "7 Yr": 7, "10 Yr": 10, "20 Yr": 20, "30 Yr": 30}

def curva_tesoro():
    """Última curva publicada del año, como tasas continuas en el punto medio de cada banda."""
    anio = dt.date.today().year
    for a in (anio, anio - 1):
        try:
            pet = urllib.request.Request(URL.format(a=a), headers={"User-Agent": "Mozilla/5.0"})
            texto = urllib.request.urlopen(pet, timeout=30).read().decode()
            fila = pd.read_csv(io.StringIO(texto)).iloc[0]
            cols = [c for c in PLAZOS if pd.notna(fila.get(c))]
            y = np.interp(MEDIO, [PLAZOS[c] for c in cols], [fila[c] / 100 for c in cols])
            return 2 * np.log(1 + y / 2), f"Tesoro de EE. UU., {fila['Date']}"
        except Exception as e:
            print("no se pudo leer", a, "-", e)
    return curva(MEDIO), "curva base del curso (sin conexión)"

saldos = {k: np.array(v, float) for k, v in BALANCE.items()}
brecha = sum(saldos.values())
y, fuente = curva_tesoro()
choque = 0.02
peso = np.maximum(1 - MEDIO, 0)

dnii = (brecha * choque * peso).sum()
# convención del capítulo: cada saldo ya es un valor presente
deve_vp = (brecha * (np.exp(-choque * MEDIO) - 1)).sum()
# variante: cada saldo es un pago de principal en el punto medio, descontado con la curva
deve_pago = (brecha * np.exp(-y * MEDIO) * (np.exp(-choque * MEDIO) - 1)).sum()

# empinamiento: bajan las tasas cortas (hasta 300 pb) y suben las largas (hasta 225 pb)
corto, largo = 0.03 * np.exp(-MEDIO / 4), 0.0225 * (1 - np.exp(-MEDIO / 4))
emp = -0.65 * corto + 0.9 * largo
emp_vp = (brecha * (np.exp(-emp * MEDIO) - 1)).sum()
emp_pago = (brecha * np.exp(-y * MEDIO) * (np.exp(-emp * MEDIO) - 1)).sum()

print("curva:", fuente)
print("tasas continuas (%):", np.round(100 * y, 2))
print(f"cambio del NII a 12 meses: {dnii:+.2f} M")
print(f"cambio del EVE (saldo = valor presente): {deve_vp:+.2f} M ({100 * deve_vp / CET1:+.1f} % del CET1)")
print(f"cambio del EVE (saldo = pago descontado): {deve_pago:+.2f} M ({100 * deve_pago / CET1:+.1f} % del CET1)")
print(f"empinamiento (saldo = valor presente): {emp_vp:+.2f} M ({100 * emp_vp / CET1:+.1f} % del CET1)")
print(f"empinamiento (saldo = pago descontado): {emp_pago:+.2f} M ({100 * emp_pago / CET1:+.1f} % del CET1)")

x = np.arange(len(BANDAS))
plt.bar(x - 0.2, brecha * choque * peso, 0.4, label="aporte al NII")
plt.bar(x + 0.2, brecha * np.exp(-y * MEDIO) * (np.exp(-choque * MEDIO) - 1), 0.4, label="aporte al EVE")
plt.xticks(x, BANDAS, rotation=45)
plt.axhline(0, color="black", linewidth=.8)
plt.ylabel("M")
plt.legend()
plt.tight_layout()
plt.savefig("balance_tasas.png", dpi=120)
plt.show()
```

2. Córrelo.

```
# Windows
python balance_tasas.py

# macOS y Linux
python3 balance_tasas.py
```

**Qué observar:** con el paralelo, el NII sube 2,13 M y el EVE cae en las dos variantes: los dos indicadores se mueven en sentidos opuestos. Pero la cifra del valor depende de la convención. Con la del capítulo son −44,13 M (la curva no interviene); si los saldos fueran pagos descontados con la curva del 24 de diciembre de 2026 serían −20,20 M, un 11,2 % del CET1, por debajo del umbral. El empinamiento, peor en las dos convenciones, da −51,20 M y −28,26 M (15,7 %): sigue pasando el umbral. Con otra fecha las cifras descontadas cambian. Pide siempre qué significa cada saldo antes de creer un EVE.

## Prepagos como opción: la duración efectiva y la convexidad negativa

Quien tiene una hipoteca a tasa fija puede pagarla antes y volver a endeudarse cuando las tasas bajan. Ese **prepago** (*prepayment*) es una opción que el banco vendió: el cliente la ejerce cuando le conviene a él. La duración y la convexidad que la incluyen se llaman **efectivas** (*effective duration*, *effective convexity*): se miden recalculando los flujos, no con la fórmula de un calendario fijo.

**Definición 16.15** (cartera con prepago continuo). Una cartera de saldo $1$ paga cupón continuo $c$ y se prepaga a una tasa $\lambda(y)$ que depende de la tasa de mercado $y$, con $\lambda$ decreciente. El saldo en $t$ es $e^{-\lambda t}$ y el flujo por unidad de tiempo, $(c+\lambda)e^{-\lambda t}$ (interés más principal). Descontado a $y$ vale $V(y)=(c+\lambda(y))/(y+\lambda(y))$, y la **duración efectiva** es $-V'(y)/V(y)$.

El valor sale de $\int_0^\infty(c+\lambda)e^{-(y+\lambda)t}dt$. Es un modelo muy simple: supone que la velocidad de prepago se fija con la tasa de hoy y no cambia después. El banco tiene 600 M en hipotecas; con $c=4{,}5\,\%$, $\lambda=8\,\%$ anual a la tasa de partida y $\lambda(y)=0{,}08\,e^{-\beta(y-c)}$ (con un tope de 60 %). El parámetro $\beta\ge0$ mide cuánto reaccionan los deudores.

> **Laboratorio interactivo: Prepagos: sube la sensibilidad y mira la duración, la convexidad y la asimetría entre ganar y perder**
>
> Arranca sin reacción ($\beta=0$) y a la tasa de partida. **Apuesta antes**: con $\beta=40$, si las tasas bajan 200 pb, ¿la duración efectiva se alarga, queda igual o se acorta? Compara lo que se gana y lo que se pierde.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-lab-6

**Teorema 16.16** (cuándo la convexidad es negativa). Si $\lambda$ es dos veces derivable, en la tasa a la par $y=c$ se tiene $V=1$, $V'(c)=-1/(c+\lambda(c))$ y

$$
V''(c)=\frac{2\,(1+\lambda'(c))}{(c+\lambda(c))^2}.\tag{16.5}
$$

La convexidad es negativa si y solo si $\lambda'(c)<-1$.

**Demostración · [Teorema 16.16](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-convexidad-negativa).** Escribe $V=1+(c-y)\,q(y)$ con $q=1/(y+\lambda(y))$, porque $(c+\lambda)/(y+\lambda)=1+(c-y)/(y+\lambda)$. Entonces $V'=-q+(c-y)q'$ y $V''=-2q'+(c-y)q''$. En $y=c$ se anulan los términos con $(c-y)$: $V'(c)=-q(c)$ y $V''(c)=-2q'(c)$. Como $q'=-(1+\lambda')/(y+\lambda)^2$, resulta [(16.5)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-convex). El signo de $V''(c)$ es el de $1+\lambda'(c)$.

∎

A la par, el prepago **no cambia la duración local** ($1/(c+\lambda)=8$ años), pero sí su forma: con $\lambda'(c)=-0{,}08\beta$ la convexidad es negativa a partir de $\beta=12{,}5$. Con $\beta=40$ vale $-281{,}6$. Al bajar las tasas 200 pb, el prepago sube a 17,8 % y la duración efectiva cae a 1,78 años; la ganancia es de 59,1 M, y en una subida igual se pierden 118,9 M. Sin reacción la cartera ganaría 114,3 y perdería 82,8. El banco cede la subida de valor y se queda con la caída.

*Diagrama: **La hipoteca pierde la mitad buena.** La curva con prepago se aplana al bajar las tasas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-9))

En la práctica, la velocidad de prepago se estima con el historial y depende de la tasa, de la antigüedad del préstamo y de la estación del año; los escenarios de Basilea piden moverla con la curva.

## Las razones LCR y NSFR como cocientes ponderados y su sensibilidad a los supuestos

Las brechas de arriba son el modelo propio del banco. El supervisor además exige dos razones fijas. La **razón de cobertura de liquidez** (LCR, *liquidity coverage ratio*) compara los activos líquidos de alta calidad (HQLA, *high-quality liquid assets*) con las salidas netas de 30 días de un estrés. La **razón de fondeo estable neto** (NSFR, *net stable funding ratio*) mira un año. Las dos deben ser al menos 100 %.

**Definición 16.17** (LCR y NSFR)

$$
\begin{gathered}\mathrm{LCR}=\frac{\mathrm{HQLA}}{O-\min(I,\,0{,}75\,O)},\\ \mathrm{NSFR}=\frac{\sum_ia_iF_i}{\sum_kr_kA_k},\end{gathered}\tag{16.6}
$$

con $O=\sum_iw_iB_i$ las salidas (saldo $B_i$ por su factor de retiro $w_i$), $I$ las entradas previstas, $a_i$ el factor de **fondeo estable disponible** (ASF, *available stable funding*) del pasivo $F_i$ y $r_k$ el de **fondeo estable requerido** (RSF, *required stable funding*) del activo $A_k$.

Los factores vienen del [LCR](https://www.bis.org/committees/bcbs/basel-framework/LCR/standard.pdf) y del [NSFR](https://www.bis.org/committees/bcbs/basel-framework/NSF/standard.pdf) de Basilea. El curso usa estos supuestos: HQLA 260; depósitos estables 500 con retiro de 5 %, menos estables 300 con 20 % (el mínimo de Basilea es 10 %), plazo por vencer 60 con 10 %, mayorista 60 con 100 %, líneas comprometidas 300 con 10 %; y entradas de 120 al 50 %. En el NSFR: patrimonio y fondeo de más de un año 100 %, depósitos estables 95 %, menos estables y a plazo de menos de un año 90 %, mayorista de 6 a 12 meses 50 % y de menos de 6 meses 0 %; en los activos, títulos del Estado 5 %, créditos de menos de un año 50 %, de más de un año 85 %, otros activos 100 % y líneas 5 %. El 85 % para todo crédito de más de un año es una simplificación: el NSFR pide 65 % a las hipotecas, y a otros créditos a no financieras, cuya ponderación por riesgo no pasa de 35 %.

*Diagrama: **Dos sumas ponderadas.** Arriba, qué salidas pesan en el LCR; abajo, qué aporta y qué exige fondeo estable.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#16-diagrama-10))

Resulta: salidas 181, entradas 60, $\mathrm{LCR}=260/121=214{,}9\,\%$, y $\mathrm{NSFR}=1\,732/1\,192{,}5=145{,}2\,\%$. El NSFR sale de estos saldos (M), cada uno por su factor:

| fondeo disponible | saldo × factor | M | fondeo requerido | saldo × factor | M |
|---|---|---|---|---|---|
| patrimonio | 200 × 100 % | 200 | caja | × 0 % | 0 |
| depósitos estables | 500 × 95 % | 475 | títulos del Estado | 250 × 5 % | 12,5 |
| depósitos menos estables | 300 × 90 % | 270 | créditos de menos de 1 año | 600 × 50 % | 300 |
| plazo de menos de 1 año | 530 × 90 % | 477 | créditos de más de 1 año | 900 × 85 % | 765 |
| plazo de más de 1 año | 170 × 100 % | 170 | otros activos | 100 × 100 % | 100 |
| mayorista de 6 a 12 meses | 20 × 50 % | 10 | líneas comprometidas | 300 × 5 % | 15 |
| mayorista de más de 1 año | 30 × 100 % | 30 |  |  |  |
| bonos | 100 × 100 % | 100 |  |  |  |
| **total** |  | **1 732** | **total** |  | **1 192,5** |

**Proposición 16.18** (cuánto pesa cada supuesto). Con $N=O-\min(I,0{,}75O)$ las salidas netas, si el tope de las entradas no actúa ($I<0{,}75\,O$), $\partial\,\mathrm{LCR}/\partial w_i=-\mathrm{LCR}\cdot B_i/N$; si actúa, $N=0{,}25\,O$ y la derivada es $-\mathrm{LCR}\cdot 0{,}25B_i/N$. En el NSFR, $\partial\,\mathrm{NSFR}/\partial a_i=F_i/\sum_kr_kA_k$.

**Demostración · [Proposición 16.18](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-sensibilidad).** $\mathrm{LCR}=\mathrm{HQLA}/N$, luego $\partial\mathrm{LCR}/\partial w_i=-(\mathrm{HQLA}/N^2)\,\partial N/\partial w_i$. Sin tope, $\partial N/\partial w_i=B_i$; con tope, $0{,}25B_i$. En el NSFR el denominador no depende de $a_i$ y el numerador es lineal en él.

∎

Por cada punto que suba el retiro de los depósitos estables, el LCR baja 8,9 puntos; por cada punto de los menos estables, 5,3. Para llevar el LCR al 100 % el retiro estable tendría que pasar de 5 % a 32,8 %. Con 10 % ya queda en 178 %.

Aquí aparece la advertencia del capítulo: **el LCR cumple holgado, pero la corrida del banco se queda sin caja entre 2 y 7 días**. El LCR supone salidas de 181 M en 30 días; la vista de corrida solo de los depósitos a la vista supone 340 M. El 100 % regulatorio es un piso, no un pronóstico. La quiebra de Silicon Valley Bank en 2023, con tasa y liquidez mal gestionadas, está documentada en la [revisión de la Reserva Federal](https://www.federalreserve.gov/publications/review-of-the-federal-reserves-supervision-and-regulation-of-silicon-valley-bank.htm).

> **En la práctica.** Estos cálculos viven en los sistemas de **gestión de activos y pasivos** (ALM, *asset and liability management*) del banco: cargan cada contrato desde los sistemas centrales, generan sus flujos con los supuestos de comportamiento, los reprecian bajo cada curva y arman los reportes para el comité de activos y pasivos y para el supervisor. Hay plataformas comerciales, y proyectos libres como [QuantLib](https://www.quantlib.org/) o el [Open Source Risk Engine](https://github.com/OpenSourceRisk/Engine) sirven para calcular curvas y flujos. Lo difícil no es la aritmética, sino la calidad del dato y la gobernanza de los supuestos.

## Ejercicios

**Ejercicio 16.1** ★☆☆. Con intensidad de corrida 0,5 (a medio camino entre calma y corrida), las brechas acumuladas son 98, 65, 65, −50, −145, −185 y 100. ¿Cuál es el horizonte de supervivencia?

**Pista.** Busca la primera negativa.

**Solución.** La banda de 1 a 3 meses, con −50 M.

**Ejercicio 16.2** ★☆☆. Si los depósitos estables se retiran al 10 %, ¿cuál es el LCR?

**Pista.** Salidas: se suman 25 M más.

**Solución.** $O=206$, $N=206-60=146$, $\mathrm{LCR}=260/146=178\,\%$.

**Ejercicio 16.3** ★☆☆. Calcula la duración y el valor presente por unidad de un depósito con $c=0{,}7$, $k=0{,}5$ e $y=4\,\%$.

**Pista.** Usa [(16.1)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-dep).

**Solución.** $PV=0{,}3+0{,}7\cdot0{,}5/0{,}54=0{,}948$. $D=(0{,}7\cdot0{,}5/0{,}54^2)/0{,}948=1{,}27$ años.

**Ejercicio 16.4** ★★☆. Generaliza la fórmula del NII a un horizonte de $H$ años y calcula el cambio a 2 años ante +200 pb con la brecha del banco.

**Pista.** Un saldo que se reprecia en $t_j<H$ gana la tasa nueva durante $H-t_j$.

**Solución.** Con balance constante, $\Delta\mathrm{NII}_H=\sum_jg_j\delta(t_j)(H-t_j)^+$. Con $H=2$ entran las bandas hasta 1-2 años: $135(1{,}96)+60(1{,}83)-195(1{,}375)-30(0{,}5)=91{,}3$, que por 0,02 da $+1{,}83$ M, menos que la cifra de un año porque la banda de 3 a 12 meses, negativa, pesa más.

**Ejercicio 16.5** ★★☆. Demuestra que si las salidas de una banda se adelantan a una banda anterior, sin cambiar el total, el horizonte de supervivencia no se alarga.

**Pista.** Mira la brecha acumulada antes, entre y después de las dos bandas.

**Solución.** Sea $s>0$ el monto que pasa de la banda $b$ a la banda $a<b$. La brecha acumulada no cambia para $j<a$ ni para $j\ge b$, y baja en $s$ para $a\le j<b$. Luego $G'_j\le G_j$ para todo $j$ y vale [Proposición 16.4](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-horizonte).

**Ejercicio 16.6** ★★☆. Nieves propone un **swap** que paga fija y recibe variable para proteger el valor: suma $N$ M a la banda ≤1 mes y resta $N$ a la de 3 a 5 años. ¿Qué $N$ deja la pérdida del paralelo al alza en el 15 % del CET1? ¿Sirve para el peor escenario? ¿Qué $N$ haría falta si el swap fuera de 5 a 10 años y el objetivo, el empinamiento?

**Pista.** Con el paralelo el swap aporta $N[(e^{-0{,}02\cdot0{,}04}-1)-(e^{-0{,}02\cdot4}-1)]$ al ΔEVE y hay que ganar 17,13 M. Para el segundo, usa los choques de cada banda en $t=0{,}04$ y $t=7{,}5$ y busca ganar 24,20 M.

**Solución.** El aporte es $0{,}0761N$, así que $N=225$ M. El paralelo queda en −27,0 M, pero el empinamiento, que ya era el peor, mejora poco: queda en −46,0 M (25,6 % del CET1), porque a 4 años sube solo 56 pb. Con el swap de 5 a 10 años el empinamiento baja las tasas en $t=0{,}04$ (−191 pb) y las sube 141,5 pb en $t=7{,}5$: el aporte es $0{,}1015N$ y $N=238$ M, con lo que el empinamiento queda en −27,0 M y el paralelo en −11,1 M. El NII ante +200 sube a +6,70 M, así que el margen queda más expuesto a una bajada.

**Ejercicio 16.7** ★★☆. En el modelo de prepago, con $\beta=10$, ¿la convexidad en la par es positiva o negativa? Calcúlala.

**Pista.** $\lambda'(c)=-\beta\lambda(c)$.

**Solución.** $\lambda'(c)=-0{,}8>-1$, así que es positiva: $V''(c)=2(0{,}2)/0{,}125^2=25{,}6$.

**Ejercicio 16.8** ★★★. Demuestra que si $D_A=D_L=D$ y $A>L$, una subida pequeña de tasas reduce el patrimonio, y calcula el efecto de primer orden del banco con $D=2{,}89$ y +200 pb.

**Pista.** Usa [Teorema 16.11](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#rf16-duracion).

**Solución.** $K_1=D(A-L)>0$, así que $\Delta E=-K_1\delta+O(\delta^2)<0$ para $\delta>0$ pequeño. Con $D=2{,}8946$ y $A-L=100$: $-289{,}46\cdot0{,}02=-5{,}79$ M.

**Ejercicio 16.9** ★★★. En el modelo de prepago con $\lambda$ constante, demuestra que $V(y)$ es convexa en todo $y>-\lambda$ cuando $c+\lambda>0$, y explica por qué una $\lambda$ variable puede romperlo.

**Pista.** Deriva dos veces $(c+\lambda)/(y+\lambda)$.

**Solución.** $V=(c+\lambda)/(y+\lambda)$, $V''=2(c+\lambda)/(y+\lambda)^3>0$. Si $\lambda$ depende de $y$, aparecen términos con $\lambda'$ y $\lambda''$; a la par, [(16.5)](https://aaramirez.github.io/mate-riesgo-financiero/16-liquidez-y-balance.html#eq:rf16-convex) muestra que basta $\lambda'(c)<-1$ para que la curvatura cambie de signo.

## Con la IA

### Prompt para la IA: Defiende mis supuestos de balance

```
Te doy mis supuestos de depósitos sin vencimiento (núcleo, decaimiento), de prepago y los resultados de NII y EVE. Actúa como auditor: pregúntame, de una en una, qué evidencia tengo de cada supuesto, qué pasa si se duplica la velocidad de salida y qué escenario de curva no he mirado. No inventes cifras.
```

## La idea clave

Las brechas de liquidez miran cuándo entra y sale la caja; la corrida y el comportamiento de los depositantes deciden el horizonte de supervivencia, no el contrato. El margen mira los 12 meses siguientes y depende de las bandas cortas; el valor económico mira todos los flujos y depende de la duración. Con el balance del Banco Ejemplo, +200 pb suman 2,13 M al margen y restan 44,13 M al valor. Las opciones que el banco vendió, como el prepago, hacen que la sensibilidad cambie con las tasas, y las razones regulatorias son un piso que un escenario propio puede superar.

*El mismo choque de tasas puede subir el margen del año y bajar el valor del banco: hay que mirar los dos.*

## Pruébate

### Pruébate

- **¿Cuál es la diferencia entre una brecha de liquidez y una de reprecio?**
  Respuesta: La primera usa fechas en que entra o sale el dinero; la segunda, fechas en que cambia la tasa.
- **¿Qué es el horizonte de supervivencia?**
  Respuesta: La primera banda con brecha acumulada negativa.
- **¿Por qué el NII ignora las bandas de más de un año?**
  Respuesta: Porque en 12 meses sus saldos no cambian de tasa.
- **¿Igualar las duraciones de activos y pasivos inmuniza el patrimonio?**
  Respuesta: No; hay que igualar $D_AA$ con $D_LL$.
- **¿Por qué el prepago da convexidad negativa?**
  Respuesta: Porque al bajar las tasas se prepaga más y la cartera gana menos de lo que perdería al subir.
- **¿Qué mide el LCR?**
  Respuesta: Los activos líquidos sobre las salidas netas de 30 días de estrés.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Cómo se estima la beta de depósitos con datos históricos y por qué cambia de un ciclo de tasas a otro?
   Pista: busca «deposit beta estimation».
2. ¿Qué distingue un activo líquido de nivel 1 de uno de nivel 2 en el LCR?
   Pista: busca «HQLA level 1 level 2».
3. ¿Cómo cubre un banco la tasa con swaps y qué contabilidad de cobertura necesita?
   Pista: busca «macro hedge accounting IRRBB».
4. ¿Qué es la liquidez intradía y por qué no la ve un reporte diario?
   Pista: busca «intraday liquidity Basel».
5. ¿Cómo se modela el prepago con datos de préstamos y qué es la tasa de prepago condicional?
   Pista: busca «conditional prepayment rate».

## Para saber más

### Para saber más

- [Comité de Basilea: Interest rate risk in the banking book (2016)](https://www.bis.org/bcbs/publ/d368.htm) · el estándar con los seis escenarios y el criterio de banco atípico
- [Comité de Basilea: recalibración de los choques (2024)](https://www.bis.org/bcbs/publ/d578.htm) · los tamaños vigentes desde 2026
- [Marco de Basilea: capítulo de IRRBB](https://www.bis.org/committees/bcbs/basel-framework/standard/srp/31/inforce/2026-01-01/published/2024-07-16) · el texto consolidado sobre IRRBB
- [Comité de Basilea: LCR](https://www.bis.org/publ/bcbs238.htm) · activos líquidos y factores de retiro
- [Comité de Basilea: NSFR](https://www.bis.org/bcbs/publ/d295.htm) · factores de fondeo disponible y requerido
- [Convexidad de bonos (Wikipedia)](https://en.wikipedia.org/wiki/Bond_convexity) · duración, convexidad y convexidad negativa, en inglés
- [Curva del Tesoro de EE. UU.](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve) · los datos de la práctica
- [Open Source Risk Engine](https://opensourcerisk.org/) · motor libre de valoración y riesgo

---

# Agregación de riesgos y asignación de capital

*Banco Ejemplo calcula por separado el capital de mercado, de crédito y operacional, y los tres suman 146 millones. ¿Necesita los 146? Depende de si las tres malas noticias llegan juntas, y para eso hay que decir cómo se mueve cada una con las otras. Este capítulo agrega los riesgos con una matriz de correlación, con una cópula y sin suponer ninguna dependencia, y después reparte el total entre tesorería, empresas y personas para ver quién gana lo que cuesta.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html.

El material de Matemática está en proceso de curado: puede tener errores.

Los capítulos anteriores midieron los riesgos uno por uno: el mercado de la mesa ([caps. 3 a 5](https://aaramirez.github.io/mate-riesgo-financiero/03-var-parametrico.html)), el crédito de la cartera ([caps. 12 y 13](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)), el operacional ([cap. 15](https://aaramirez.github.io/mate-riesgo-financiero/15-riesgo-operacional.html)). Un consejo de administración pregunta otras dos cosas: **¿cuánto capital necesita todo el banco?** y **¿cuánto de ese capital consume cada negocio?** La primera es la **agregación de riesgos** (*risk aggregation*); la segunda, la **asignación de capital** (*capital allocation*).

**Observación 17.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio de la región, con 2 000 millones de dólares (M) de activos. **Fausto Arismendi**, su director de riesgos, recibe tres cifras de **capital económico aislado** (*standalone economic capital*), la pérdida a un año que no se supera con 99,9 % de confianza, medida sobre su media: mercado 30 M, crédito 90 M y operacional 26 M. Son **montos dados** para este capítulo: no salen de los cálculos de los demás. Los datos están en [`rf.py`](https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py).

> **Imagínalo así.** Tres hermanos comparten un fondo para imprevistos. Si cada uno ahorrara para su peor mes por separado, juntarían más de lo que hace falta, porque rara vez les va mal a los tres a la vez. Pero si trabajan en la misma empresa, el mal mes llega junto y el ahorro desaparece. Y quien menos pone en riesgo al fondo debería pagar menos por él.

En este capítulo, $L_i$ es la pérdida **no esperada** del riesgo $i$ (pérdida menos su media, en M), $S=\sum_iL_i$, y $\alpha$ el nivel de confianza ([Teoría del riesgo](https://aaramirez.github.io/mate-teoria-del-riesgo/18-valor-en-riesgo.html) lo llama $p$). El VaR (*value at risk*, valor en riesgo) es el cuantil $\alpha$ de la pérdida, y el ES (*expected shortfall*, déficit esperado) la media de las pérdidas más allá de él ([cap. 5](https://aaramirez.github.io/mate-riesgo-financiero/05-expected-shortfall.html)).

*Diagrama: **El recorrido.** Primero se juntan los tres riesgos en un total; después se reparte el total entre los negocios.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-1))

## Sumar los VaR: la cota comonótona y el beneficio de diversificación

La regla más simple es sumar: $30+90+26=146$ M. ¿Qué supone? Que los tres riesgos se mueven como uno solo.

**Definición 17.2** (comonotonía y beneficio de diversificación). Las pérdidas $L_1,\dots,L_d$ son **comonótonas** (*comonotonic*) si existe una uniforme $U$ tal que $L_i=F_i^{-1}(U)$ para todo $i$, con $F_i^{-1}$ el cuantil de la marginal $i$: todas crecen juntas, sin excepción. Para una medida de riesgo $r$, el **beneficio de diversificación** (*diversification benefit*) es

$$
\mathcal D=\sum_{i=1}^dr(L_i)-r\Bigl(\sum_{i=1}^dL_i\Bigr).
$$

**Teorema 17.3** (el VaR es aditivo para pérdidas comonótonas). Si $L_1,\dots,L_d$ son comonótonas, $\operatorname{VaR}_\alpha\bigl(\sum_iL_i\bigr)=\sum_i\operatorname{VaR}_\alpha(L_i)$, es decir, $\mathcal D=0$. Lo mismo vale para el ES.

**Demostración · [Teorema 17.3](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-suma).** Sea $g(u)=\sum_iF_i^{-1}(u)$. Cada cuantil es no decreciente y continuo por la izquierda, luego $g$ también. Para una función así, $g(U)\le g(\alpha)$ siempre que $U\le\alpha$, de modo que $P(g(U)\le g(\alpha))\ge\alpha$. Si $y<g(\alpha)$, la continuidad por la izquierda da un $u<\alpha$ con $g(u)>y$, así que $P(g(U)\le y)\le u<\alpha$. Por tanto el cuantil $\alpha$ de $g(U)$ es $g(\alpha)=\sum_i\operatorname{VaR}_\alpha(L_i)$. El ES es el promedio de $\operatorname{VaR}_u$ para $u\in(\alpha,1)$, y el promedio de una suma es la suma de los promedios.

∎

*Diagrama: **Comonotonía.** Los tres riesgos siguen al mismo $U$ y sus cuantiles se apilan nivel a nivel.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-2))

«Comonótona» es la dependencia positiva más fuerte que existe, así que a menudo se llama a 146 M la **cota comonótona**. ¿Es el peor caso posible? Para el ES sí, porque es subaditivo (lo demuestra la [coherencia](https://aaramirez.github.io/mate-teoria-del-riesgo/19-medidas-coherentes.html)). Para el VaR la respuesta está más adelante, en la sección del reordenamiento, donde se puede apostar antes de verla.

Hay una práctica regulatoria que coincide con la suma: en Basilea III, el requerimiento mínimo suma los activos ponderados por riesgo de crédito, de mercado y operacional, sin reducción por diversificación entre ellos ([capítulo sobre activos ponderados del marco de Basilea](https://www.bis.org/committees/bcbs/basel-framework/standard/rbc/20/inforce/2023-01-01/published/2020-11-26)). La agregación con correlaciones pertenece al capital económico que el banco calcula para sí mismo.

## Agregación con una matriz de correlación entre riesgos: la fórmula de la raíz cuadrada y sus supuestos

Casi nunca los tres riesgos se mueven como uno. Lo habitual es resumir su relación en una matriz $R$ de correlaciones y combinar los capitales aislados con una raíz.

**Definición 17.4** (fórmula de la raíz cuadrada). Con $k=(k_1,\dots,k_d)^\top$ los capitales aislados y $R=(\rho_{ij})$ una matriz de correlación,

$$
K_{\text{agr}}=\sqrt{k^\top Rk}=\sqrt{\sum_{i,j}\rho_{ij}k_ik_j}.\tag{17.1}
$$

El banco usa $\rho=0{,}5$ entre mercado y crédito, y $0{,}2$ de cada uno con operacional. Con $k=(30,90,26)$ resulta $k^\top Rk=13\,624$ y $K_{\text{agr}}=116{,}72$ M: un beneficio de diversificación de 29,28 M, el 20,1 % de la suma.

> **Laboratorio interactivo: Diversificación: mueve las correlaciones entre mercado, crédito y operacional y mira el capital total frente a la suma**
>
> Arranca en la matriz del banco. **Apuesta antes**: si subes en 0,25 una sola correlación, ¿cuál encarece más el capital? Elige y pulsa «Comprobar la apuesta». Lleva las tres a 1 y luego prueba con valores muy distintos, como 1, 1 y −0,3.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-1

**Teorema 17.5** (la raíz es exacta para pérdidas normales conjuntas). Sea $L=(L_1,\dots,L_d)$ normal multivariante de media 0 y correlación $R$, $\alpha>\tfrac12$ y $k_i=\operatorname{VaR}_\alpha(L_i)$. Entonces $\operatorname{VaR}_\alpha(S)=\sqrt{k^\top Rk}$, y lo mismo ocurre con el ES.

**Demostración · [Teorema 17.5](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-exacta).** Sea $\sigma_i$ la desviación de $L_i$. Entonces $k_i=\sigma_i z_\alpha$ con $z_\alpha=\Phi^{-1}(\alpha)>0$. La suma es normal de media 0 y varianza $\mathbf 1^\top\Sigma\mathbf 1=\sum_{i,j}\rho_{ij}\sigma_i\sigma_j$. Luego $\operatorname{VaR}_\alpha(S)=z_\alpha\sqrt{\sum\rho_{ij}\sigma_i\sigma_j}=\sqrt{\sum\rho_{ij}k_ik_j}$. Para el ES cambia $z_\alpha$ por $\phi(z_\alpha)/(1-\alpha)$, que también es común a todos los $i$.

∎

El mismo argumento vale para las distribuciones **elípticas** (como la t multivariante), y está demostrado en [Teoría del riesgo, cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html). Fuera de ellas, la fórmula es una convención. Sus supuestos son: (1) marginales y conjunta elípticas, o al menos todos los cuantiles proporcionales a la desviación; (2) $\rho_{ij}$ son correlaciones lineales, que no describen la dependencia en la cola ([cap. 7](https://aaramirez.github.io/mate-riesgo-financiero/07-correlacion-y-sus-limites.html)); (3) los $k_i$ son de la misma confianza, horizonte y definición.

*Diagrama: **La raíz es un teorema del coseno.** Dos riesgos se suman como vectores cuyo ángulo es $\arccos\rho$.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-3))

| supuesto de dependencia | capital total (M) | diversificación |
|---|---|---|
| comonótonos ($\rho=1$) | 146,00 | 0 |
| matriz del banco | 116,72 | 29,28 |
| independientes ($\rho=0$) | 98,37 | 47,63 |

La matriz tiene que ser **semidefinida positiva** (ningún vector $a$ puede dar $a^\top Ra<0$, porque sería una varianza negativa). La del banco lo es: sus valores propios son 0,50, 0,87 y 1,63.

## Agregación con cópulas: simular las pérdidas de cada riesgo con su marginal y juntarlas (la agregación del capital de solvencia de una aseguradora está en Teoría del riesgo, cap. 20)

Una **cópula** (*copula*) es la función que une marginales en una distribución conjunta ([cap. 8](https://aaramirez.github.io/mate-riesgo-financiero/08-copulas.html)). Con ella cada riesgo conserva su forma y la dependencia se elige aparte. El capítulo usa estas tres marginales, **supuestas para el ejemplo**, escaladas para que cada una tenga $\operatorname{VaR}_{99{,}9\,\%}$ igual a su capital:

| riesgo | forma de la pérdida | capital (M) |
|---|---|---|
| mercado | t de Student con 4 grados de libertad | 30 |
| crédito | la de Vasicek con **PD** (*probability of default*, probabilidad de incumplimiento) del 2 % y $\rho=0{,}15$ ([cap. 12](https://aaramirez.github.io/mate-riesgo-financiero/12-vasicek-e-irb.html)) | 90 |
| operacional | lognormal con $\sigma=1{,}5$ | 26 |

Cada pérdida se centra en su media.

*Diagrama: **Agregar con una cópula.** Seis pasos, repetidos para cada año simulado.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-4))

*Diagrama: **Tres colas distintas con el mismo cuantil en una de cada mil.** Lo que pasa más allá no lo dice el capital aislado.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-5))

La cópula **t** se obtiene dividiendo las normales correlacionadas por un mismo $\sqrt{W/\nu}$, con $W$ una chi-cuadrado de $\nu$ grados de libertad: cuando $W$ sale pequeña, los tres riesgos se vuelven extremos a la vez. Eso es **dependencia de cola** (*tail dependence*), que la cópula gaussiana no tiene. En las dos se usa $R$ como parámetro de la cópula.

> **Laboratorio interactivo: Raíz cuadrada frente a cópula: compara la agregación con matriz de correlación y con una cópula t cuando las marginales tienen colas pesadas**
>
> **Apuesta antes** con la cópula gaussiana: ¿el 99,9 % simulado queda encima o debajo de la raíz? Pulsa «Simular»; después cambia a la t y baja los grados de libertad. Son 200 000 años por clic, con semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-2

Con un millón de años por caso, promediando cinco simulaciones:

| cópula | VaR 99,9 % (M) | ES 99,9 % (M) |
|---|---|---|
| gaussiana | 106,3 | 130,4 |
| t con $\nu=10$ | 111,1 | 139,3 |
| t con $\nu=4$ | 116,7 | 152,4 |
| t con $\nu=3$ | 119,3 | 155,0 |

Tres lecturas. Con la gaussiana, la raíz **sobra** en 10 M: las marginales no son normales y, además, la correlación lineal de las pérdidas es menor que el parámetro (0,42 entre mercado y crédito, 0,10 con operacional); con esas correlaciones la raíz daría 112,2 M. Con $\nu=4$ la simulación cae casi sobre los 116,7 de la raíz: es una coincidencia de esta combinación, no una propiedad. Y la cola más allá (el ES) se aleja mucho más que el VaR: la elección de la cópula pesa sobre todo en lo que no se observa. Con los datos de un banco es casi imposible distinguir $\nu=4$ de $\nu=10$, y ahí está la mitad del riesgo de modelo de este cálculo.

## Cotas para el VaR de una suma con dependencia desconocida: el algoritmo de reordenamiento

¿Y si no se sabe nada de la dependencia, solo las tres marginales? Entonces se busca el **peor VaR** (*worst VaR*) posible, el máximo de $\operatorname{VaR}_\alpha(S)$ entre todas las formas de unir esas marginales, y el mejor.

La idea para calcularlo: el peor VaR solo depende de la cola superior de cada riesgo. Se discretiza el tramo $(\alpha,1)$ en $N$ puntos por marginal y se arma una matriz de $N$ filas y $d$ columnas. Cada fila es un año malo posible; permutar una columna cambia **quién va con quién** sin tocar las marginales. Se quiere que la fila más pequeña sea lo más grande posible.

> **Laboratorio interactivo: Peor caso: corre el algoritmo de reordenamiento y mira qué le pasa al VaR de la suma**
>
> La matriz arranca ordenada de forma comonótona: la fila menor suma 146. **Apuesta antes**: ¿puede el VaR 99,9 % de la suma pasar de 146 M con otra dependencia? Reordena una columna cada vez, o hasta que no cambie, y sube $N$.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-3

**Definición 17.6** (algoritmo de reordenamiento). El **algoritmo de reordenamiento** (RA, *rearrangement algorithm*) repite, columna por columna: ordena la columna $j$ **al revés** que la suma de las otras columnas (el valor mayor de $j$ va con la fila que tiene la menor suma de las demás), hasta que ninguna columna cambie. El resultado aproxima el peor VaR con la menor suma de fila.

*Diagrama: **El algoritmo.** El bucle repite hasta que la matriz no cambia.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-6))

*Diagrama: **Cinco puntos de cola.** La misma columna de números, repartida de otra manera, sube la menor suma.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-7))

**Proposición 17.7** (el ES marginal acota el peor VaR). Para cualquier dependencia entre $L_1,\dots,L_d$ con media finita, $\operatorname{VaR}_\alpha(S)\le\sum_i\operatorname{ES}_\alpha(L_i)$.

**Demostración · [Proposición 17.7](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-cota-es).** El ES es el promedio de los VaR de niveles $u>\alpha$, así que $\operatorname{VaR}_\alpha(S)\le\operatorname{ES}_\alpha(S)$. El ES es subaditivo, luego $\operatorname{ES}_\alpha(S)\le\sum_i\operatorname{ES}_\alpha(L_i)$.

∎

Con las tres marginales del capítulo, $\alpha=99{,}9\,\%$ y $N=100\,000$, el RA da **185,08 M**: un 27 % más que la suma. La cota de la proposición es 193,5 M. Ningún supuesto de correlación lo ve: el peor caso no es «todo junto», sino una dependencia negativa en la parte de la cola que apila las pérdidas grandes de unos riesgos con las pequeñas de otros. El RA da un valor alcanzable, no una demostración de que sea el máximo; con pocas columnas como aquí es muy preciso, y con muchas puede quedarse en un óptimo local. La teoría está en el trabajo de [Embrechts, Puccetti y Rüschendorf](https://doi.org/10.1016/j.jbankfin.2013.03.014), y en R la función `RA()` del paquete [`qrmtools`](https://cran.r-project.org/package=qrmtools) lo implementa.

El **mejor VaR** usa el mismo reordenamiento sobre el resto de cada marginal, el tramo $(0,\alpha)$, y busca que la fila **mayor** sea lo más pequeña posible. Aquí da **46,6 M**: con $N=10^6$ queda entre 46,55 y 46,57 según los puntos de la discretización. Es menos que los 90 M del crédito solo, porque los peores años del crédito pueden coincidir con grandes ganancias de mercado.

Un intervalo así no sirve para pedir capital: es la anchura de la incertidumbre. Los datos de un banco no suelen permitir decidir dónde, entre 46,6 (mejor caso) y 185 (peor), cae su cifra; los 106 de la cópula gaussiana son una elección dentro de él.

## Asignación de capital: proporcional, incremental y de Euler

Ahora el total se reparte entre los negocios. El banco modela la pérdida anual de tesorería, empresas y personas como normal, con desviaciones 8, 15 y 12 M y correlaciones 0,3 (tesorería–empresas), 0,2 (tesorería–personas) y 0,6 (empresas–personas). Son otros **montos dados**: no se derivan de los 146 M por riesgo, así que los dos totales no tienen por qué coincidir. Con $\alpha=99{,}9\,\%$, $z_\alpha=3{,}0902$ y $w_i$ el tamaño de cada negocio ($w_i=1$ hoy),

$$
r(w)=z_\alpha\sqrt{w^\top Cw},\qquad C_{ij}=\sigma_i\sigma_j\rho_{ij},\tag{17.2}
$$

el capital del banco es $r(1,1,1)=85{,}16$ M y el aislado de cada negocio, $z_\alpha\sigma_i$: 24,72, 46,35 y 37,08 M.

**Definición 17.8** (tres reglas de asignación). Sea $K=r(w)$ el total y $k_i=r(w_ie_i)$ el aislado, con $e_i$ el vector que vale 1 en $i$ y 0 en lo demás.

- **Proporcional** (*pro rata*): $A_i=K\,k_i/\sum_jk_j$.
- **Incremental** (*incremental*): $A_i=K-r(w-w_ie_i)$, lo que se ahorraría si el negocio $i$ desapareciera.
- **De Euler** (*Euler allocation*): $A_i=w_i\,\partial r/\partial w_i$, el coste de la última unidad del negocio multiplicado por su tamaño.

> **Laboratorio interactivo: Tres reglas de asignación: compara la proporcional, la incremental y la de Euler para los mismos negocios y mira cuál premia la diversificación**
>
> Solo se ven el total y los capitales aislados. **Apuesta antes**: con Euler, ¿qué negocio recibe la mayor rebaja (en %) frente a su capital aislado? Pulsa «Repartir», mueve la correlación entre empresas y personas y mira la columna «suma».
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-4

Con los datos del banco:

| regla | tesorería | empresas | personas | suma |
|---|---|---|---|---|
| aislado | 24,72 | 46,35 | 37,08 | 108,16 |
| proporcional | 19,46 | 36,50 | 29,20 | 85,16 |
| incremental | 10,42 | 36,65 | 26,44 | 73,51 |
| Euler | 13,37 | 41,38 | 30,41 | 85,16 |

*Diagrama: **El mismo total, repartido de tres maneras.** La proporcional rebaja igual a todos; Euler, más a quien menos se mueve con el resto.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-8))

La proporcional cumple la suma pero no distingue: rebaja un 21,3 % a todos, aunque tesorería esté poco correlacionada. La incremental sí distingue, pero suma 73,51: quedan 11,65 M sin dueño. Euler suma exactamente y rebaja a tesorería un 45,9 %, a personas un 18,0 % y a empresas un 10,7 %. La sección siguiente explica por qué.

## El teorema de Euler para medidas homogéneas de grado uno y las contribuciones al VaR y al ES (demostración)

**Definición 17.9** (homogeneidad de grado uno). Una función $r:\mathbb R^d_+\to\mathbb R$ es **homogénea de grado uno** (*positively homogeneous*) si $r(tw)=t\,r(w)$ para todo $t>0$: si se duplica todo el banco, se duplica su riesgo. El VaR y el ES de $\sum_iw_iX_i$ lo son.

**Teorema 17.10** (Euler). Si $r$ es homogénea de grado uno y diferenciable en $w$, entonces $r(w)=\sum_iw_i\,\partial r/\partial w_i(w)$.

**Demostración · [Teorema 17.10](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-euler).** Sea $h(t)=r(tw)$ para $t>0$. Por homogeneidad, $h(t)=t\,r(w)$, así que $h'(1)=r(w)$. Por la regla de la cadena, $h'(1)=\nabla r(w)\cdot w=\sum_iw_i\,\partial_ir(w)$. Las dos expresiones son iguales.

∎

Así, las contribuciones de Euler suman el total **siempre**, sin ajustes. En el caso de [(17.2)](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#eq:rf17-r) se calculan a mano: $\partial_ir=z_\alpha(Cw)_i/\sqrt{w^\top Cw}$. Con $w=(1,1,1)$, $Cw=(119{,}2;\,369;\,271{,}2)$, $w^\top Cw=759{,}4$, y salen 13,37, 41,38 y 30,41.

> **Laboratorio interactivo: Euler en vivo: cambia el peso de cada negocio y mira que las contribuciones de Euler suman el capital total**
>
> **Apuesta antes**: si el tamaño de tesorería se duplica y los otros dos quedan igual, ¿su contribución crece menos del doble, justo el doble o más? Pulsa «Duplicar tesorería», y luego multiplica los tres por 2.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-5

*Diagrama: **Tres pendientes.** La curva es el capital al variar tesorería; Euler usa la tangente, la incremental la cuerda desde cero y la suma de aislados, una recta más empinada.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-9))

Las derivadas también son medias condicionales, lo que permite estimarlas sin fórmulas.

**Teorema 17.11** (contribución al VaR). Sea $S(w)=\sum_iw_iX_i$ con densidad conjunta de $X$ continua, $q(w)=\operatorname{VaR}_\alpha(S(w))$ y $f_{S}(q)>0$. Si se puede derivar bajo la integral, entonces

$$
\frac{\partial q}{\partial w_i}=E\bigl[X_i\mid S(w)=q(w)\bigr].\tag{17.3}
$$

**Demostración · [Teorema 17.11](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-contrib-var).** Basta probarlo para $i=1$. Escribe $S=wX+Y$, con $X=X_1$, $w=w_1$ e $Y$ el resto, y $f(x,y)$ su densidad. El cuantil cumple $\int\!\int_{-\infty}^{q(w)-wx}f(x,y)\,dy\,dx=\alpha$. Derivando respecto de $w$:

$$
\int f\bigl(x,q-wx\bigr)\,\bigl(q'(w)-x\bigr)\,dx=0,
$$

de donde $q'(w)=\int x f(x,q-wx)\,dx\big/\int f(x,q-wx)\,dx$. El denominador es $f_S(q)$, y el cociente es la definición de $E[X\mid S=q]$.

∎

**Corolario 17.12** (contribución al ES). Con las mismas hipótesis, $\displaystyle\frac{\partial}{\partial w_i}\operatorname{ES}_\alpha(S(w))=E\bigl[X_i\mid S(w)\ge\operatorname{VaR}_\alpha(S(w))\bigr]$.

**Demostración · [Corolario 17.12](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-contrib-es).** $\operatorname{ES}_\alpha=\frac1{1-\alpha}\int_\alpha^1q_u(w)\,du$. Derivando dentro de la integral y usando [Teorema 17.11](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-contrib-var), $\partial_i\operatorname{ES}_\alpha=\frac1{1-\alpha}\int_\alpha^1E[X_i\mid S=q_u]\,du$. Con el cambio $u=F_S(s)$, $du=f_S(s)\,ds$, queda $\frac1{1-\alpha}\int_{q_\alpha}^\infty E[X_i\mid S=s]f_S(s)\,ds=E[X_i\mid S\ge q_\alpha]$.

∎

Para una normal, $E[X_i\mid S=q]=\mu_i+\frac{\operatorname{Cov}(X_i,S)}{\operatorname{Var}S}(q-\mu_S)$, y con medias 0 se recupera $z_\alpha(Cw)_i/\sqrt{w^\top Cw}$.

Falta explicar por qué Euler «premia la diversificación». La clave es la **subaditividad**: con la desviación, el ES o el VaR de pérdidas elípticas, $r$ es convexa, además de homogénea.

**Proposición 17.13** (incremental ≤ Euler ≤ aislado). Si $r$ es convexa, homogénea de grado uno y diferenciable en $w$, entonces $K-r(w-w_ie_i)\le w_i\,\partial_ir(w)\le r(w_ie_i)$.

**Demostración · [Proposición 17.13](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-orden).** La convexidad dice que la función está por encima de sus planos tangentes: $r(v)\ge r(w)+\nabla r(w)\cdot(v-w)$, y por [Teorema 17.10](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-euler), $r(w)=\nabla r(w)\cdot w$, así que $r(v)\ge\nabla r(w)\cdot v$. Con $v=w_ie_i$ sale la segunda desigualdad. Con $v=w-w_ie_i$, $r(w-w_ie_i)\ge r(w)-w_i\partial_ir(w)$, que es la primera.

∎

Por eso las contribuciones de Euler nunca superan el capital aislado, y las incrementales suman **a lo sumo** el total. Cuando $r$ no es convexa (el VaR de colas muy pesadas), pueden fallar las dos cosas: es otra razón para calcular contribuciones con el ES. El [artículo de Tasche](https://arxiv.org/abs/0708.2542) reúne la teoría.

## Estimar contribuciones por simulación y la rentabilidad ajustada por riesgo (RAROC)

Con muestras, la contribución al ES es un promedio sencillo:

1. Simula $n$ años con las tres pérdidas y su total $S$.
2. Ordena por $S$ y toma los $\lfloor n(1-\alpha)\rfloor$ peores.
3. La contribución de $i$ es la media de $L_i$ en esos años. Suman el ES total por construcción.

La del VaR es más difícil: el condicional $S=q$ casi no tiene observaciones, así que se promedia una franja alrededor de $q$ y el error es grande. Por eso se usa el ES, o se suaviza con un **núcleo** (*kernel*): un peso que decae al alejarse de $q$.

*Diagrama: **La contribución es una media en la cola.** Se miran los años con la pérdida total más grande y se promedia en ellos cada riesgo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-diagrama-10))

Con el capital asignado se mide la rentabilidad. La **rentabilidad ajustada por riesgo** (**RAROC**, *risk-adjusted return on capital*) es

$$
\mathrm{RAROC}_i=\frac{\mu_i}{A_i},\tag{17.4}
$$

con $\mu_i$ el resultado anual ajustado por la pérdida esperada y $A_i$ el capital asignado. Se compara con el **costo del capital** (*cost of capital*) $h$: si $\mathrm{RAROC}_i>h$, el negocio crea valor; su **beneficio económico** (*economic profit*) es $\mu_i-hA_i$. El banco estima $\mu=(3;\,4{,}5;\,6)$ M y exige $h=12\,\%$.

> **Laboratorio interactivo: RAROC: asigna el capital con Euler y mira qué negocio crea valor y cuál lo destruye**
>
> **Apuesta antes**: con Euler, ¿qué negocio no llega al 12 %? Pulsa «Calcular». Cambia a capital aislado, sube el costo del capital y achica empresas: ¿qué pasa con el RAROC del banco?
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#17-lab-6

Con Euler, tesorería rinde un 22,4 %, personas un 19,7 % y empresas un 10,9 %; el banco, 15,85 % ($13{,}5/85{,}16$). Empresas es la única que no paga su capital: pierde 0,47 M de beneficio económico, y eso que aporta 4,5 M de resultado. Con la regla proporcional empresas saldría al 12,3 % y pasaría el listón: **la regla de asignación decide el veredicto**. Con el capital aislado, tesorería queda apenas por encima (12,1 %) y empresas en 9,7 %.

**Teorema 17.14** (Euler es compatible con la mejora del RAROC). Sean $\mu_i>0$ el resultado por unidad de tamaño del negocio $i$, $M(w)=\sum_iw_i\mu_i$ y $\mathrm{RAROC}(w)=M(w)/r(w)$, con $\partial_ir(w)>0$. Entonces $\partial\,\mathrm{RAROC}/\partial w_i>0$ si y solo si $\mu_i/\partial_ir(w)>\mathrm{RAROC}(w)$, es decir, si el RAROC de Euler del negocio supera al del banco.

**Demostración · [Teorema 17.14](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-compatible).** Por la regla del cociente, $\partial_i\mathrm{RAROC}=(\mu_i\,r-M\,\partial_ir)/r^2=\frac{\partial_ir}{r}\bigl(\mu_i/\partial_ir-M/r\bigr)$. Como $r>0$ y $\partial_ir>0$, el signo es el del paréntesis. Y $\mu_i/\partial_ir=w_i\mu_i/(w_i\partial_ir)$ es el RAROC del negocio con capital de Euler.

∎

Achicar empresas un 10 % sube el RAROC del banco de 15,85 % a 16,10 %. Ojo: la comparación correcta para **mejorar el RAROC** es contra el RAROC del banco; para **crear valor**, contra $h$. Empresas falla en las dos, pero un negocio entre 12 % y 15,85 % crearía valor y bajaría el promedio al crecer.

### Práctica (en la terminal): ES total y contribuciones de Euler con una cópula t

Simula las tres pérdidas del banco con marginales distintas y calcula el ES al 99 % y lo que aporta cada riesgo. Trabaja en la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado.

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

1. Guarda este programa como `agregacion.py`.

```
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from rf import CAPITAL, CORR_RIESGOS, RIESGOS, vasicek_cuantil

n, nu, alfa = 500_000, 4, 0.99
rng = np.random.default_rng(2026)

# cópula t: normales correlacionadas divididas por una chi-cuadrado común
z = rng.standard_normal((n, 3)) @ np.linalg.cholesky(CORR_RIESGOS).T
t = z / np.sqrt(rng.chisquare(nu, n) / nu)[:, None]
u = stats.t.cdf(t, nu)

# marginales: t(4) para mercado, forma de Vasicek para crédito, lognormal para operacional
crudo = np.column_stack([
    stats.t.ppf(u[:, 0], 4),
    vasicek_cuantil(u[:, 1], 0.02, 0.15),
    np.exp(1.5 * stats.norm.ppf(u[:, 2]))])
media = np.array([0, 0.02, np.exp(1.5**2 / 2)])
q999 = np.array([stats.t.ppf(0.999, 4), vasicek_cuantil(0.999, 0.02, 0.15),
                 np.exp(1.5 * stats.norm.ppf(0.999))])
L = (crudo - media) * CAPITAL / (q999 - media)   # pérdida no esperada, en M

S = L.sum(axis=1)
k = int(n * (1 - alfa))
peores = np.argsort(S)[::-1][:k]          # el 1 % de años con mayor pérdida total
es_total = S[peores].mean()
contrib = L[peores].mean(axis=0)          # contribución de Euler: E[L_i | S en la cola]
aislado = np.array([np.sort(L[:, i])[::-1][:k].mean() for i in range(3)])

print(f"VaR 99 % total: {np.sort(S)[::-1][k - 1]:.1f} M   ES 99 % total: {es_total:.1f} M")
print(f"{'riesgo':12s} {'ES aislado':>10s} {'Euler':>7s} {'Euler/aislado':>14s}")
for i, nombre in enumerate(RIESGOS):
    print(f"{nombre:12s} {aislado[i]:10.1f} {contrib[i]:7.1f} {contrib[i] / aislado[i]:14.2f}")
print(f"{'suma':12s} {aislado.sum():10.1f} {contrib.sum():7.1f}")

x = np.arange(3)
plt.bar(x - 0.2, aislado, 0.4, label="ES aislado")
plt.bar(x + 0.2, contrib, 0.4, label="contribución de Euler")
plt.xticks(x, RIESGOS)
plt.ylabel("M")
plt.legend()
plt.savefig("agregacion.png")
plt.show()
```

2. Ejecútalo (tarda unos 20 segundos):

```
python agregacion.py
```

El programa imprime un VaR 99 % de 60,4 M y un ES 99 % de 84,7 M, y esta tabla:

| riesgo | ES aislado | Euler | Euler / aislado |
|---|---|---|---|
| mercado | 21,7 | 14,4 | 0,66 |
| crédito | 66,7 | 64,0 | 0,96 |
| operacional | 15,8 | 6,3 | 0,40 |
| suma | 104,3 | 84,7 |  |

**Qué observar:** qué riesgo aporta una contribución más cercana a su ES aislado. Es crédito (0,96): domina la cola del total, así que casi no se diversifica. Cambia `nu` a 30 y compara las proporciones.

> **En la práctica.** En un banco, estas cuentas viven en el motor de **capital económico**: recibe las distribuciones de pérdidas de los sistemas de mercado, crédito y operacional, las junta con la dependencia elegida por un comité y devuelve contribuciones por negocio para el presupuesto, los límites y los precios ([cap. 21](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html)). El reto es menos la fórmula que el acuerdo: qué matriz, qué marginales y quién paga. El informe del Foro Conjunto (*Joint Forum*) sobre [agregación de riesgos](https://www.bis.org/publ/joint25.htm) y el del Comité de Basilea sobre [capital económico](https://www.bis.org/publ/bcbs152.htm) describen las prácticas y sus debilidades. Para seguir en la empresa, ver [Gestión de riesgos](https://aaramirez.github.io/gestion-de-riesgos/temario.html).

## Ejercicios

**Ejercicio 17.1** ★☆☆. Calcula el capital total del banco si $\rho$ entre mercado y crédito es 0,8 y las otras dos siguen en 0,2.

**Pista.** Solo cambia el término $2\rho_{12}k_1k_2$ de [(17.1)](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#eq:rf17-raiz).

**Solución.** $k^\top Rk=13\,624+2\cdot0{,}3\cdot2\,700=15\,244$, así que $K=123{,}5$ M.

**Ejercicio 17.2** ★☆☆. Calcula las contribuciones de Euler por tipo de riesgo con la matriz del banco.

**Pista.** $A_i=k_i(Rk)_i/K_{\text{agr}}$.

**Solución.** $Rk=(80{,}2;\,110{,}2;\,50)$, y $A=(20{,}61;\,84{,}97;\,11{,}14)$ M, que suman 116,72.

**Ejercicio 17.3** ★☆☆. El negocio de personas pide 3 M más de resultado sin cambiar el riesgo. ¿Cuánto cambia el RAROC del banco?

**Pista.** Solo cambia el numerador.

**Solución.** $(13{,}5+3)/85{,}16=19{,}4\,\%$, desde 15,85 %.

**Ejercicio 17.4** ★★☆. Demuestra que $\sqrt{k^\top Rk}\le\sum_ik_i$ si $k_i\ge0$ y $|\rho_{ij}|\le1$, y di cuándo hay igualdad.

**Pista.** Expande $(\sum k_i)^2$.

**Solución.** $(\sum k_i)^2-k^\top Rk=\sum_{i,j}(1-\rho_{ij})k_ik_j\ge0$. Hay igualdad si $\rho_{ij}=1$ para todo par con $k_ik_j>0$.

**Ejercicio 17.5** ★★☆. Demuestra que $\partial K_{\text{agr}}/\partial\rho_{12}=k_1k_2/K_{\text{agr}}$ y úsalo para aproximar el efecto de subir 0,25 cada correlación del banco.

**Pista.** Deriva la raíz; $\rho_{12}$ aparece dos veces.

**Solución.** $\partial K^2/\partial\rho_{12}=2k_1k_2$, así que $\partial K/\partial\rho_{12}=k_1k_2/K$. Con $0{,}25$: mercado–crédito $0{,}25\cdot2\,700/116{,}72=5{,}78$ (exacto 5,65), mercado–operacional 1,67 (1,66) y crédito–operacional 5,01 (4,91).

**Ejercicio 17.6** ★★☆. Con los negocios del banco, ¿cuál es el capital si tesorería desaparece? Verifica la contribución incremental.

**Pista.** Quita la fila y la columna de tesorería.

**Solución.** $r=3{,}0902\sqrt{225+144+216}=74{,}74$ M, y $85{,}16-74{,}74=10{,}42$.

**Ejercicio 17.7** ★★☆. Aplica [Teorema 17.14](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-compatible): ¿conviene crecer personas, cuyo RAROC de Euler es 19,73 %?

**Pista.** Compara con 15,85 %.

**Solución.** Sí: su RAROC supera el del banco, así que una pequeña expansión lo sube. Cuando crece mucho, su contribución por unidad también sube y la ventaja se reduce.

**Ejercicio 17.8** ★★★. Demuestra que, en el caso $r(w)=z\sqrt{w^\top Cw}$ con $C$ semidefinida positiva, $r$ es convexa.

**Pista.** $\sqrt{w^\top Cw}$ es la norma euclídea de $C^{1/2}w$.

**Solución.** $r(w)=z\lVert C^{1/2}w\rVert$. Una norma cumple la desigualdad triangular y es homogénea, así que $r(tu+(1-t)v)\le t\,r(u)+(1-t)\,r(v)$.

**Ejercicio 17.9** ★★★. Sea $d=2$ con $L_1,L_2$ uniformes en $(0,1)$. Halla el peor $\operatorname{VaR}_\alpha$ de la suma y compáralo con la suma de los VaR.

**Pista.** Acopla al revés una cola algo más ancha: $L_2=1+\alpha-\varepsilon-L_1$ cuando $L_1>\alpha-\varepsilon$.

**Solución.** La suma de los VaR es $2\alpha$. Toma $L_2=L_1$ si $L_1\le\alpha-\varepsilon$ y $L_2=1+\alpha-\varepsilon-L_1$ en otro caso; las dos siguen siendo uniformes. La suma vale $1+\alpha-\varepsilon$ con probabilidad $1-\alpha+\varepsilon$ y queda por debajo de ese valor en el resto, así que $\operatorname{VaR}_\alpha(S)=1+\alpha-\varepsilon$. Con $\varepsilon\to0$ se llega a $1+\alpha>2\alpha$. La cota de [Proposición 17.7](https://aaramirez.github.io/mate-riesgo-financiero/17-agregacion-y-asignacion.html#rf17-cota-es) da $2\cdot(1+\alpha)/2=1+\alpha$: el peor VaR la iguala.

## Con la IA

### Prompt para la IA: Cuestiona mi agregación

```
Te doy mis capitales por riesgo, mi matriz de correlación y mis contribuciones por negocio. Actúa como validador independiente: pregúntame, de una en una, de dónde sale cada correlación, qué pasa con una cópula de cola pesada y qué negocio cambia de signo en el RAROC si cambio la regla de asignación. No inventes cifras.
```

## La idea clave

Sumar los capitales aislados supone que todo sale mal a la vez; la raíz cuadrada exige elipticidad; la cópula deja elegir las colas, y el peor caso puede pasar de la suma. Repartir es otra decisión: la regla proporcional no ve la diversificación, la incremental no suma y la de Euler reparte el total sin sobrar ni faltar. Con el Banco Ejemplo, Euler dice que empresas no paga su capital (10,9 % frente a 12 %) y tesorería sí.

*Las contribuciones de Euler reparten el capital total de forma que suman exactamente y premian a quien diversifica.*

## Pruébate

### Pruébate

- **¿Cuándo es exacta la fórmula de la raíz cuadrada?**
  Respuesta: Cuando las pérdidas son elípticas (por ejemplo, normales conjuntas) con medias centradas y los capitales usan el mismo nivel.
- **¿El VaR de la suma puede superar la suma de los VaR?**
  Respuesta: Sí, con ciertas dependencias o colas pesadas; el ES no.
- **¿Por qué la asignación incremental no suma el total?**
  Respuesta: Porque mide lo que se ahorra al quitar un negocio entero, y con subaditividad esos ahorros suman menos que el total.
- **¿Qué es la contribución de un negocio al ES?**
  Respuesta: La media de su pérdida en los años en que la pérdida total supera su VaR.
- **¿Contra qué se compara el RAROC para saber si crear valor?**
  Respuesta: Contra el costo del capital.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué pide el pilar 2 del marco de Basilea al banco sobre su capital económico?
   Pista: busca «internal capital adequacy assessment process».
2. ¿Cómo valida un banco su modelo de capital económico si casi no tiene datos de la cola?
   Pista: busca «economic capital model validation».
3. ¿Qué es el costo del capital y cómo lo estima un banco (por ejemplo, con el modelo de valoración de activos de capital)?
   Pista: busca «cost of equity banks».
4. ¿Qué son las cópulas jerárquicas o anidadas para agregar muchos riesgos?
   Pista: busca «hierarchical Archimedean copulas aggregation».
5. ¿Cómo se usa el valor de Shapley para asignar capital y en qué se diferencia de Euler?
   Pista: busca «Shapley value capital allocation».

## Para saber más

### Para saber más

- [Tasche: Capital Allocation to Business Units and Sub-Portfolios: the Euler Principle](https://arxiv.org/abs/0708.2542) · la teoría y la estimación de las contribuciones
- [Embrechts, Puccetti y Rüschendorf: Model uncertainty and VaR aggregation](https://doi.org/10.1016/j.jbankfin.2013.03.014) · el reordenamiento y las cotas
- [Algoritmo de reordenamiento](https://sites.google.com/site/rearrangementalgorithm/) · artículos y código del algoritmo
- [Joint Forum: Developments in Modelling Risk Aggregation](https://www.bis.org/publ/joint25.htm) · cómo agregan bancos y aseguradoras
- [Comité de Basilea: capital económico, prácticas y problemas](https://www.bis.org/publ/bcbs152.htm) · los supuestos que se discuten
- [Paquete qrmtools de R](https://cran.r-project.org/package=qrmtools) · RA(), alloc_np() y agregación
- [Teoría del riesgo, cap. 20](https://aaramirez.github.io/mate-teoria-del-riesgo/20-agregacion-del-capital.html) · la fórmula estándar de Solvencia II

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

El numerador menos el denominador es $m-1>0$, así que $p'/p>1$; y como $1+o<1+mo$, el cociente es menor que $m$.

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

es decir $h(z)>-z$. En los dos casos $h'<0$, así que $h(z-k)>h(z)$. Elasticidad mayor que 1 significa que $\ell(p)=p\,\ell(p)/p$ crece.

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

suma de dos términos no negativos. Si $R$ es definida positiva, $\lambda<1$ y $\mathbf a\ne0$, el primero es estrictamente positivo.

∎

Por ejemplo, con una matriz de crisis válida (acciones-divisa 0,6, acciones-tasa 0,4, acciones-volatilidad −0,85, divisa-tasa 0,3, divisa-volatilidad −0,5, tasa-volatilidad −0,4; menor autovalor 0,14), $\lambda=1$ sube el VaR delta-normal al 99 % de 0,794 a 0,823 M, y toda mezcla intermedia es válida. Es la forma recomendable: se discute la matriz de crisis entera, una sola vez, y no hay que reparar nada.

Cuando el supuesto viene como edición de entradas, hay que reparar. El paso central es este.

**Teorema 18.8** (la semidefinida positiva más cercana). Sea $A=Q\Lambda Q^\top$ simétrica, con $Q$ ortogonal y $\Lambda=\operatorname{diag}(\lambda_i)$. Entre las matrices semidefinidas positivas $B$, la que minimiza la norma de Frobenius $\|A-B\|_F$ es $A_+=Q\,\operatorname{diag}(\max(\lambda_i,0))\,Q^\top$, y la distancia mínima es $\bigl(\sum_{\lambda_i<0}\lambda_i^2\bigr)^{1/2}$.

**Demostración · [Teorema 18.8](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-recorte).** La norma de Frobenius no cambia al multiplicar por matrices ortogonales. Con $C=Q^\top BQ$, que es semidefinida positiva si y solo si $B$ lo es,

$$
\|A-B\|_F^2=\|\Lambda-C\|_F^2=\sum_i(\lambda_i-c_{ii})^2+\sum_{i\ne j}c_{ij}^2\ge\sum_i(\lambda_i-c_{ii})^2 .
$$

Como $c_{ii}=\mathbf e_i^\top C\,\mathbf e_i\ge0$, cada término es al menos $\min(\lambda_i,0)^2$. La cota se alcanza con $C=\operatorname{diag}(\max(\lambda_i,0))$, y solo con ella.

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
(M\mathbf v)^\top(M\Sigma M^\top)^{-1}(M\mathbf v)=\mathbf v^\top M^\top M^{-\top}\Sigma^{-1}M^{-1}M\mathbf v=\mathbf v^\top\Sigma^{-1}\mathbf v.
$$

∎

La invariancia dice que da igual medir las acciones en porcentaje o en dólares. Con $n=2$, $F_{\chi^2_2}(r^2)=1-e^{-r^2/2}$, la fórmula que usa el laboratorio. A igual $r$, la probabilidad encerrada **baja** al crecer la dimensión: con 2 factores, $r=3$ encierra el 98,9 %; con 4, solo el 93,9 %. Comparar distancias entre problemas de distinto tamaño no tiene sentido sin decir $n$.

Un experto rara vez especifica todos los factores. Dice «las acciones caen 10 %», y hay que decidir qué hacen los demás. Ponerlos en cero no es neutral.

**Teorema 18.11** (completar un escenario parcial). Parte $\mathbf X=(\mathbf X_1,\mathbf X_2)$, normal de media cero y covarianza definida positiva con bloques $\Sigma_{ij}$. Entre los escenarios con $\mathbf x_1$ fijado, la distancia de Mahalanobis es mínima en $\mathbf x_2=\Sigma_{21}\Sigma_{11}^{-1}\mathbf x_1=E[\mathbf X_2\mid\mathbf X_1=\mathbf x_1]$, y vale $\sqrt{\mathbf x_1^\top\Sigma_{11}^{-1}\mathbf x_1}$.

**Demostración · [Teorema 18.11](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-completar).** Sean $B=\Sigma_{21}\Sigma_{11}^{-1}$ y $\mathbf U=\mathbf X_2-B\mathbf X_1$. Se tiene $\operatorname{Cov}(\mathbf U,\mathbf X_1)=\Sigma_{21}-B\Sigma_{11}=0$, así que $(\mathbf X_1,\mathbf U)$ tiene covarianza diagonal por bloques, con bloques $\Sigma_{11}$ y $S=\Sigma_{22}-B\Sigma_{12}$. Por la invariancia de [Teorema 18.10](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-ji),

$$
d(\mathbf x)^2=\mathbf x_1^\top\Sigma_{11}^{-1}\mathbf x_1+(\mathbf x_2-B\mathbf x_1)^\top S^{-1}(\mathbf x_2-B\mathbf x_1).
$$

$S$ es definida positiva, así que el segundo término es no negativo y se anula solo en $\mathbf x_2=B\mathbf x_1$. Como $\mathbf U$ es independiente de $\mathbf X_1$ (normales no correlacionadas), $E[\mathbf X_2\mid\mathbf X_1=\mathbf x_1]=B\mathbf x_1$.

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

con las dos igualdades solo si $\mathbf w^\top\mathbf x=\ell$ y $A^{-1}\mathbf x$ es múltiplo de $A^\top\mathbf w$: el punto hallado. Para la media condicional, $(\mathbf X,L)$ es normal con $\operatorname{Cov}(\mathbf X,L)=\Sigma\mathbf w$ y $\operatorname{Var}L=\mathbf w^\top\Sigma\mathbf w$, así que $E[\mathbf X\mid L=\ell]=\Sigma\mathbf w\,\ell/\mathbf w^\top\Sigma\mathbf w$. Por último, $L/\sqrt{\mathbf w^\top\Sigma\mathbf w}$ es normal estándar.

∎

Con las cifras de la mesa, $\mathbf x^*=$ (acciones −4,02 %; euro −1,39 %) y $d^*=3{,}52$. Un experto que solo movía las acciones habría elegido −5,58 %, con $d=4{,}68$; solo el euro, −5,00 %, con $d=8{,}74$. El más plausible **reparte** el daño según $\Sigma\mathbf w$: cada factor se mueve en proporción a su covarianza con la pérdida.

Observa las dos probabilidades. La de perder 1 M o más es $1-\Phi(3{,}52)=0{,}022\,\%$. La de caer **fuera** de la elipse que toca la recta es $e^{-3{,}52^2/2}=0{,}21\,\%$, diez veces mayor: fuera de la elipse hay muchos escenarios que no pierden 1 M, por ejemplo grandes subidas. No las confundas al informar.

*Diagrama: **La elipse que crece hasta tocar la pérdida.** Recta azul: pérdida lineal. Curva roja: con las opciones revaluadas. El punto de contacto es el escenario de estrés inverso.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#18-diagrama-7))

**Proposición 18.14** (el punto no depende de la cola). Si la densidad de $\mathbf X$ es $g(d(\mathbf x)^2)$ con $g$ estrictamente decreciente, el escenario de **máxima densidad** con $L(\mathbf x)\ge\ell$ es el mismo que minimiza $d$, sea cual sea $g$.

**Demostración · [Proposición 18.14](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-eliptico).** Como $g$ es estrictamente decreciente, $g(d(\mathbf x)^2)\ge g(d(\mathbf y)^2)$ equivale a $d(\mathbf x)\le d(\mathbf y)$. Maximizar la densidad sobre un conjunto es minimizar $d$ sobre él.

∎

La t de Student multivariante es de este tipo: cambiar la normal por una cola pesada no mueve el escenario, solo su probabilidad.

### El caso no lineal

Con las opciones vendidas, $L$ ya no es lineal. No hay fórmula, pero sí una condición que la solución debe cumplir.

**Proposición 18.15** (condición de primer orden). Sea $L$ continuamente derivable, $\ell>L(0)$ y $\mathbf x^*$ un mínimo local de $d^2$ (con $\boldsymbol\mu=0$) sobre $\{L\ge\ell\}$ con $\nabla L(\mathbf x^*)\ne0$. Entonces $L(\mathbf x^*)=\ell$ y existe $\kappa\ge0$ con $\mathbf x^*=\kappa\,\Sigma\,\nabla L(\mathbf x^*)$.

**Demostración · [Proposición 18.15](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-kkt).** $\mathbf x^*\ne0$ porque $L(0)<\ell$. Si fuera $L(\mathbf x^*)>\ell$, por continuidad los puntos $(1-t)\mathbf x^*$ con $t>0$ pequeño seguirían en el conjunto y tendrían $d$ menor: contradicción. Luego la restricción está activa y el teorema de los multiplicadores da $2\Sigma^{-1}\mathbf x^*=\lambda\nabla L(\mathbf x^*)$. Si $\lambda<0$, moverse en la dirección $-\mathbf x^*$ cambia $L$ en $-\nabla L^\top\mathbf x^*\,t=-(2/\lambda)\,d^2t>0$ a primer orden, así que se seguiría en el conjunto con $d$ menor: contradicción. Basta tomar $\kappa=\lambda/2$.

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

**Demostración · [Proposición 18.17](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-monotonia).** De [(18.6)](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#eq:rf18-capital), $C_t=C_0+\sum_{s\le t}\bigl(P-E\,p_s\ell(p_s)-M_s\bigr)$, y por [Proposición 18.6](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-amplifica) $p\,\ell(p)$ es estrictamente creciente: al subir $p_s$, $C_t$ baja. $W_t$ depende solo de $p_t$ y no decrece con ella. Un numerador positivo que baja, dividido por un denominador positivo que no baja, baja.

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

**Demostración · [Teorema 18.18](https://aaramirez.github.io/mate-riesgo-financiero/18-pruebas-de-estres.html#rf18-mezcla-var).** $\operatorname{VaR}_\alpha$ es el menor $x$ con $F(x)\ge\alpha$. Para $x<L_s$, $F(x)\ge\alpha$ equivale a $F_0(x)\ge\alpha/(1-\pi)$. En $x=L_s$, como $F_0(L_s)\ge\alpha$, es $F(L_s)\ge(1-\pi)\alpha+\pi\ge\alpha$, así que el VaR no pasa de $L_s$. Si $\pi\ge1-\alpha$, $\alpha/(1-\pi)\ge1$ y ningún $x<L_s$ cumple. Si $\pi<1-\alpha$, el primer $x$ que cumple es $q_0(\alpha/(1-\pi))$ cuando es menor que $L_s$; si no, $L_s$.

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

---

# Volatilidad realizada, volatilidad implícita, superficie y VIX

*Hay dos formas de saber cuánto se mueve un mercado: medir lo que hizo, con los precios de cada minuto, o leer lo que cobra quien vende opciones. Este capítulo construye las dos, muestra por qué el ruido y los saltos engañan a la primera y por qué la segunda se resume en una superficie y en un índice como el VIX, y compara ambas.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html.

El material de Matemática está en proceso de curado: puede tener errores.

La mesa de tesorería ha vendido opciones de compra sobre su fondo de acciones. Cobró por ellas un precio que supone una volatilidad del 20 %. Fausto Arismendi quiere saber dos cosas: **cuánto se está moviendo de verdad** el mercado y **qué volatilidad cotiza** hoy quien compra y vende opciones. Las dos se pueden medir, y casi nunca coinciden.

**Observación 19.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco mediano ficticio; **Fausto Arismendi** es su director de riesgos y **Nieves Landaeta** dirige la mesa de tesorería. La mesa vendió 0,6 M de opciones de compra sobre un fondo de acciones, con ejercicio 105, tres meses y volatilidad del 20 %. Los datos de este capítulo (1 500 días de varianza realizada y una cadena de opciones sobre un índice en 100) son **simulados**.

> **Imagínalo así.** Un meteorólogo puede contar cuántos milímetros llovieron ayer, con un pluviómetro que anota cada minuto. Una aseguradora, en cambio, le pone precio a la lluvia de mañana. La primera cifra es la volatilidad **realizada** (*realized*); la segunda, la **implícita** (*implied*).

## La varianza realizada como suma de rendimientos intradía al cuadrado y su convergencia a la variación cuadrática (demostración en el caso browniano)

El [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html) estima la volatilidad con un rendimiento por día. Con precios **intradía** (*intraday*, dentro del mismo día) se puede medir la de **un solo día**. Sea $X_t$ el logaritmo del precio, con

$$
dX_t=\mu\,dt+\sigma(t)\,dW_t,\qquad t\in[0,T],\tag{19.1}
$$

donde $W$ es un [movimiento browniano](https://aaramirez.github.io/mate-procesos-estocasticos/11-movimiento-browniano.html) y $\sigma(t)$, por ahora, una función acotada fija. Se divide el día $[0,T]$ en $n$ intervalos de largo $\Delta=T/n$ y $r_i=X_{i\Delta}-X_{(i-1)\Delta}$ son los rendimientos.

**Definición 19.2** (varianza realizada y varianza integrada). La **varianza realizada** (RV, *realized variance*) es $RV_n=\sum_{i=1}^n r_i^2$. La **varianza integrada** (IV, *integrated variance*) es $IV=\int_0^T\sigma^2(t)\,dt$.

La RV es un número que se calcula; la IV es lo que se quiere saber. Para una difusión, la IV coincide con la **variación cuadrática** (*quadratic variation*) de $X$: el límite de $\sum r_i^2$ cuando la partición se afina.

**Teorema 19.3** (la RV converge a la varianza integrada). Con [(19.1)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-difusion) y $|\sigma(t)|\le M$, $RV_n\to IV$ en $L^2$ cuando $n\to\infty$. Si además $\sigma$ es constante y $\mu=0$, $\operatorname{Var}(RV_n)=2\sigma^4T^2/n$.

La idea: cada $r_i^2$ es ruidoso, pero son muchos, independientes y pequeños.

**Demostración · [Teorema 19.3](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-converge).** Los $r_i$ son independientes y $r_i=\mu\Delta+\sqrt{v_i}\,Z_i$, con $v_i=\int_{(i-1)\Delta}^{i\Delta}\sigma^2$ y $Z_i$ normales estándar. Entonces $\mathbb E[r_i^2]=v_i+\mu^2\Delta^2$ y, al sumar, $\mathbb E[RV_n]=IV+\mu^2T\Delta$. Con $a=\mu\Delta$, $\operatorname{Var}(r_i^2)=\operatorname{Var}(2a\sqrt{v_i}Z_i+v_iZ_i^2)=2v_i^2+4a^2v_i$, porque $\operatorname{Cov}(Z,Z^2)=0$ y $\operatorname{Var}(Z^2)=2$. Como $v_i\le M^2\Delta$,

$$
\operatorname{Var}(RV_n)=\sum_i(2v_i^2+4\mu^2\Delta^2v_i)\le 2M^2\Delta\,IV+4\mu^2\Delta^2IV\to0 .
$$

El sesgo $\mu^2T\Delta$ también tiende a 0, así que $\mathbb E[(RV_n-IV)^2]\to0$. Si $\sigma$ es constante y $\mu=0$, $v_i=\sigma^2T/n$ y $\sum_i 2v_i^2=2\sigma^4T^2/n$.

∎

El error relativo es $\sqrt{2/n}$: con 13 rendimientos (cada media hora en una sesión de 6,5 horas) la desviación es el 39 % de la varianza; con 78 (cada cinco minutos), el 16 %; con 390 (cada minuto), el 7 %. En los datos del curso, el primer día tiene $RV=3{,}92\times10^{-5}$, es decir, una volatilidad diaria de 0,63 %; la media de los 1 500 días equivale a un 15,5 % anual.

*Diagrama: **Más puntos, menos error.** A la izquierda, un día muestreado cada media hora; a la derecha, el cociente RV/IV de 200 días se estrecha alrededor de 1 como $\sqrt{2/n}$.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-1))

Si el movimiento fuera exactamente una difusión, lo sensato sería muestrear cada segundo, o cada milésima. Los precios reales no lo son.

## Ruido de microestructura: por qué muestrear cada segundo sesga la varianza realizada, el gráfico de firma y los estimadores de submuestreo y de *kernel*

El precio que se observa no es el precio «verdadero». Se compra al precio de oferta y se vende al de demanda, así que las transacciones **rebotan** entre los dos; los precios se redondean; las órdenes grandes tardan en ejecutarse. Todo eso es el **ruido de microestructura** (*microstructure noise*). Un modelo sencillo: se observa

$$
y_i=x_i+\varepsilon_i,\tag{19.2}
$$

con $x_i$ el logaritmo verdadero en el instante $i\Delta$ y $\varepsilon_i$ errores independientes entre sí y de $x$, de media 0 y varianza $\omega^2$.

> **Laboratorio interactivo: Firma de la volatilidad: apuesta cuánto marca a 1 segundo y mueve la frecuencia de muestreo de 1 segundo a 30 minutos**
>
> La volatilidad verdadera de cada día simulado es del 1 % y el ruido, de 1 punto básico. Apuesta antes de ver la curva. Después mueve el intervalo y el ruido, y mira los estimadores de dos escalas y de *kernel*.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-1

Este gráfico, la RV media frente al intervalo de muestreo, se llama **gráfico de firma** (*signature plot*). Sube hacia la izquierda, y la razón es una línea de álgebra.

**Proposición 19.4** (el sesgo del ruido). Con [(19.2)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-ruido), $\mu=0$ y $\sigma$ constante, $\mathbb E[RV_n]=IV+2n\omega^2$.

**Demostración · [Proposición 19.4](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-sesgo).** El rendimiento observado es $r_i=r_i^*+\varepsilon_i-\varepsilon_{i-1}$, con $r_i^*$ el verdadero. Las tres partes son independientes, así que $\mathbb E[r_i^2]=\mathbb E[r_i^{*2}]+2\omega^2$. Al sumar las $n$ queda $IV+2n\omega^2$.

∎

El ruido no depende de $\Delta$, pero se suma una vez **por cada rendimiento**: al afinar la partición, $2n\omega^2$ crece sin tope y la RV mide ruido, no volatilidad. Con $\sigma=1\,\%$ diario y $\omega=1$ pb, a un segundo ($n=23\,400$) el valor esperado es 5,68 veces la IV: una volatilidad aparente de 2,38 %. A cinco minutos ($n=78$) es 1,0156 veces: 1,008 %. De ahí la costumbre de usar cinco minutos.

*Diagrama: **El gráfico de firma en teoría.** Sin ruido es plano; con ruido explota a la izquierda. Más ruido, más pronto.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-2))

Hay un equilibrio. Ignorando términos menores, el error cuadrático medio es $(2n\omega^2)^2+2\sigma^4T^2/n$; derivando e igualando a cero sale $n^\ast=\bigl(\sigma^4T^2/4\omega^4\bigr)^{1/3}$, unos 292 rendimientos con las cifras anteriores, cerca de uno cada 80 segundos. Pero eso desperdicia datos. Hay dos maneras de usarlos todos.

**Dos escalas** (TSRV, *two-scale realized variance*, de Zhang, Mykland y Aït-Sahalia). Se forman $K$ rejillas lentas desplazadas entre sí, se promedian sus RV y se resta el ruido estimado con la rejilla rápida. Si $\overline{RV}$ es ese promedio, con $\bar n=(n-K+1)/K$ rendimientos por rejilla en promedio, el estimador es $\bigl(\overline{RV}-\tfrac{\bar n}{n}RV_n\bigr)/(1-\bar n/n)$, donde el divisor corrige el sesgo en muestras finitas.

**Kernel realizado** (*realized kernel*, de Barndorff-Nielsen, Hansen, Lunde y Shephard). El ruido no solo infla: hace que rendimientos vecinos se correlacionen en negativo. Sean $\gamma_h=\sum_i r_ir_{i-h}$ las autocovarianzas. El más simple de estos estimadores es el de Zhou:

**Proposición 19.5** (sumar la primera autocovarianza quita casi todo el sesgo). En las condiciones de [Proposición 19.4](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-sesgo), $\mathbb E[\gamma_0+2\gamma_1]=IV+2\omega^2$.

**Demostración · [Proposición 19.5](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-zhou).** Como $r_i=r_i^*+\varepsilon_i-\varepsilon_{i-1}$, en $r_ir_{i-1}$ solo sobrevive en esperanza el producto que comparte un mismo error: $\mathbb E[-\varepsilon_{i-1}^2]=-\omega^2$. La suma $\gamma_1$ tiene $n-1$ términos, así que $\mathbb E[2\gamma_1]=-2(n-1)\omega^2$. Sumado a $\mathbb E[\gamma_0]=IV+2n\omega^2$ queda $IV+2\omega^2$.

∎

El *kernel* generaliza la idea: $\gamma_0+2\sum_{h=1}^{H}k\!\left(\frac{h-1}{H}\right)\gamma_h$, con $k$ un peso que baja de 1 a 0 (el de **Parzen** es el habitual). Soporta ruido que además está correlacionado en el tiempo.

*Diagrama: **Dos formas de no tirar datos.** Promediar rejillas y restar el ruido, o sumar autocovarianzas con pesos.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-3))

## Saltos: la variación bipotencia y la separación entre la parte continua y la de saltos

Una noticia puede mover el precio de golpe. Se añade a [(19.1)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-difusion) una suma de **saltos** (*jumps*) $J_k$. Entonces la variación cuadrática es $IV+\sum_kJ_k^2$: la RV converge a ella, porque el intervalo que contiene un salto aporta $(r+J)^2=r^2+2rJ+J^2$, con $r\to0$. Para el capital interesa distinguir las dos partes: el riesgo continuo y el de los sustos.

La idea de la **variación bipotencia** (BV, *bipower variation*, de Barndorff-Nielsen y Shephard) es no elevar ningún rendimiento al cuadrado, sino multiplicar el tamaño de cada uno por el de su vecino.

> **Laboratorio interactivo: Saltos: siembra un salto en un día simulado con semilla y mira cómo la varianza realizada lo absorbe**
>
> El día tiene 390 rendimientos de un minuto y volatilidad del 1 %. Apuesta qué le pasa a la bipotencia antes de sembrar el salto; después muévelo de minuto y cambia su tamaño.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-2

**Definición 19.6** (variación bipotencia)

$$
BV_n=\frac{\pi}{2}\,\frac{n}{n-1}\sum_{i=2}^{n}|r_i|\,|r_{i-1}| .\tag{19.3}
$$

**Teorema 19.7** (la bipotencia ignora los saltos). Con $\mu=0$ y $\sigma$ constante, sin saltos, $\mathbb E[BV_n]=IV$. Si hay un salto de tamaño fijo $J$ en un intervalo, $\mathbb E[BV_n]-IV\to0$ cuando $n\to\infty$.

La idea: el salto entra en solo dos productos, y en cada uno multiplicado por un rendimiento diminuto.

**Demostración · [Teorema 19.7](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-bvteo).** Sin saltos, $r_i=\sigma\sqrt\Delta\,Z_i$ y $\mathbb E|Z|=\sqrt{2/\pi}$, así que $\mathbb E|r_ir_{i-1}|=\sigma^2\Delta\cdot 2/\pi$. La suma tiene $n-1$ términos: $\mathbb E[BV_n]=\frac\pi2\frac n{n-1}(n-1)\sigma^2\Delta\frac2\pi=\sigma^2T$. Con el salto en el intervalo $j$, cambian a lo sumo los dos productos que contienen $r_j$. En cada uno, $\bigl||r_j+J|-|r_j|\bigr|\le|J|$, y el vecino es independiente, con $\mathbb E|r|=\sigma\sqrt{2\Delta/\pi}$. El cambio en $\mathbb E[BV_n]$ es como mucho $\frac\pi2\frac n{n-1}\cdot2|J|\sigma\sqrt{2\Delta/\pi}$, que tiende a 0 como $\sqrt\Delta$.

∎

La diferencia $\max(RV_n-BV_n,0)$ estima la parte de saltos. En el laboratorio, con un salto del 2 % la RV pasa de 1,00 a 5,28 (en $10^{-4}$) y la BV solo va de 1,04 a 1,13. Lo que añade el salto entra por los dos productos vecinos y desaparece despacio, como $1/\sqrt n$. Para decidir si la diferencia es un salto o solo ruido de muestreo existen pruebas formales, también de Barndorff-Nielsen y Shephard.

*Diagrama: **Por qué el producto aguanta.** En los cuadrados, el salto domina todo; en los productos vecinos solo aparece en dos barras pequeñas.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-4))

## Pronosticar con la volatilidad realizada: el modelo HAR de Corsi y su comparación con GARCH (GARCH está en el cap. 2)

Con una RV por día, pronosticar se vuelve una regresión, frente al **GARCH** (*generalized autoregressive conditional heteroskedasticity*, varianza condicional autorregresiva) del cap. 2, que solo usa un rendimiento diario. La volatilidad tiene memoria larga, y hay quien negocia a un día, a una semana y a un mes. Corsi propuso usar esas tres escalas: el modelo **HAR** (*heterogeneous autoregressive*, autorregresivo heterogéneo).

**Definición 19.8** (modelo HAR)

$$
RV_{t+1}=\beta_0+\beta_d\,RV_t+\beta_s\,RV_t^{(5)}+\beta_m\,RV_t^{(22)}+e_{t+1},\tag{19.4}
$$

donde $RV_t^{(k)}$ es la media de los últimos $k$ días hasta $t$.

Se estima por [mínimos cuadrados](https://aaramirez.github.io/mate-modelos-lineales/02-modelo-lineal-como-proyeccion.html), sin verosimilitud ni iteraciones. Para un mes se cambia el lado izquierdo por la media de los 22 días siguientes.

**Proposición 19.9** (un AR(22) con pocas cifras). [(19.4)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-har) es un autorregresivo de orden 22 con $\phi_1=\beta_d+\beta_s/5+\beta_m/22$, $\phi_k=\beta_s/5+\beta_m/22$ para $2\le k\le5$ y $\phi_k=\beta_m/22$ para $6\le k\le22$.

**Demostración · [Proposición 19.9](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-ar22).** $RV_t^{(5)}=\frac15\sum_{k=1}^5RV_{t+1-k}$ y $RV_t^{(22)}=\frac1{22}\sum_{k=1}^{22}RV_{t+1-k}$. Sustituyendo y agrupando por retardo salen los $\phi_k$.

∎

Con los 1 500 días del curso, la regresión a un día da $\beta_0=0{,}191\times10^{-4}$, $\beta_d=0{,}600$, $\beta_s=0{,}037$, $\beta_m=0{,}162$ y $R^2=0{,}448$.

*Diagrama: **HAR frente a GARCH.** HAR come la RV de cada día; el GARCH solo ve el rendimiento de cierre.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-5))

Para comparar de forma honesta, cada modelo se estima con los primeros 1 000 días y se juzga en los 500 restantes, a un día y a un mes. Se miden dos pérdidas sobre la varianza pronosticada $f$ frente a la realizada $y$: el error cuadrático $(y-f)^2$ y la **QLIKE** (*quasi-likelihood loss*, pérdida de cuasiverosimilitud) $y/f-\ln(y/f)-1$, que castiga más quedarse corto que pasarse.

> **Laboratorio interactivo: HAR frente a GARCH: compara el pronóstico a un día y a un mes de los dos modelos sobre una serie de volatilidad realizada**
>
> Los dos modelos se estimaron con los días 1 a 1 000. Apuesta quién gana antes de ver las curvas y las pérdidas.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-3

| Fuera de muestra | HAR | GARCH(1,1) |
|---|---|---|
| Un día: error cuadrático medio ($\times10^{-8}$) | 0,284 | 0,521 |
| Un día: QLIKE | 0,086 | 0,173 |
| Un mes: error cuadrático medio ($\times10^{-8}$) | 0,160 | 0,188 |
| Un mes: QLIKE | 0,064 | 0,077 |

A un día HAR reduce casi a la mitad las dos pérdidas. A un mes la ventaja se achica: los dos vuelven hacia un nivel medio. El GARCH estimado tiene $\alpha_1=0{,}130$ y $\beta_1=0{,}406$, una persistencia de solo 0,54: con un rendimiento al cuadrado por día, que es una medida muy ruidosa de la varianza, le cuesta seguir los cambios. Dos advertencias: estos datos son simulados, con un componente lento y uno rápido que favorecen a un modelo de varias escalas; y la comparación es justa solo porque ambos miran al mismo objetivo. Los detalles del GARCH están en el [cap. 2](https://aaramirez.github.io/mate-riesgo-financiero/02-volatilidad-condicional.html).

## La volatilidad implícita: invertir la fórmula de Black-Scholes, existencia y unicidad de la solución (demostración) y el método de Newton con la vega (Black-Scholes está en Finanzas cuantitativas)

Hasta aquí se midió el pasado. El precio de una opción mira al futuro. La fórmula de **Black-Scholes** (ver [Finanzas cuantitativas](https://aaramirez.github.io/finanzas-cuantitativas/temario.html)) da el precio de una opción de compra europea sobre un activo sin dividendos:

$$
C(\sigma)=S\,\Phi(d_1)-Ke^{-rT}\Phi(d_2),\qquad d_{1,2}=\frac{\ln(S/K)+rT}{\sigma\sqrt T}\pm\frac{\sigma\sqrt T}{2}.\tag{19.5}
$$

Todo se observa menos $\sigma$. La **volatilidad implícita** (IV en inglés, *implied volatility*; aquí $\sigma_{\text{imp}}$ para no confundirla con la varianza integrada) es la que hace $C(\sigma)=P$, el precio de mercado. La derivada respecto de $\sigma$ es la **vega**, $\nu=S\,\varphi(d_1)\sqrt T$, con $\varphi$ la densidad normal.

**Teorema 19.10** (existencia y unicidad de la volatilidad implícita). La ecuación $C(\sigma)=P$ tiene solución $\sigma>0$ si y solo si $\max(S-Ke^{-rT},0)<P<S$, y es única.

La idea: $C$ crece estrictamente de la cota inferior a $S$.

**Demostración · [Teorema 19.10](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-existe).** Como $\nu>0$, $C$ es continua y estrictamente creciente en $\sigma>0$, lo que da la unicidad. Sea $m=\ln(S/K)+rT$. Cuando $\sigma\to0$, $d_1,d_2\to\pm\infty$ según el signo de $m$: si $m>0$, $C\to S-Ke^{-rT}$; si $m<0$, $C\to0$. Si $m=0$, $d_1,d_2\to0$ y $C\to\tfrac12(S-Ke^{-rT})=0$, porque $S=Ke^{-rT}$. Así, $C\to\max(S-Ke^{-rT},0)$. Cuando $\sigma\to\infty$, $d_1\to\infty$ y $d_2\to-\infty$, y $C\to S$. Por el teorema del valor intermedio, $C$ toma cada valor de ese intervalo abierto exactamente una vez, y ninguno fuera.

∎

Un precio fuera del intervalo no tiene volatilidad implícita: hay un error en el dato o una oportunidad de arbitraje. En la cadena del curso, con $K=90$ a 23 días la cota inferior es 10,23 y el precio medio 10,33.

Para resolver se usa **Newton**: $\sigma_{k+1}=\sigma_k-\dfrac{C(\sigma_k)-P}{\nu(\sigma_k)}$.

*Diagrama: **Del precio a la volatilidad.** Primero se comprueba que hay solución; después se itera.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-6))

> **Laboratorio interactivo: Invertir Black-Scholes: mueve el precio de una opción y mira las iteraciones de Newton converger a la volatilidad implícita**
>
> Arranca en la opción a 23 días sobre el índice en 100, con ejercicio 100 y precio 2,14. Apuesta qué hace Newton con ejercicio 115 arrancando en 10 %. Luego prueba otros ejercicios y arranques.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-4

Con $K=100$ Newton llega a 20,11 % en tres pasos (la cadena se generó con 20,09 %; la diferencia es el redondeo del precio). Lejos del dinero la vega es casi nula: con $K=115$, un precio supuesto de 0,034 (el de una volatilidad del 25 %, no el de la cadena) y arranque en 10 %, el primer paso lleva a una volatilidad de casi un millón por ciento y el segundo ya no tiene valor. No es que no haya solución; es que la tangente es casi plana. Hay un arranque que no falla:

**Proposición 19.11** (el arranque de Manaster y Koehler). Sea $m=\ln(S/K)+rT$, con $m\ne0$, y $\sigma_c=\sqrt{2|m|/T}$. Si $P$ cumple la condición de [Teorema 19.10](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-existe), Newton desde $\sigma_c$ converge de forma monótona a la solución $\sigma^*$.

**Demostración · [Proposición 19.11](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-arranque).** Derivando la vega, $\partial^2C/\partial\sigma^2=\nu\,d_1d_2/\sigma$, con $d_1d_2=m^2/(\sigma^2T)-\sigma^2T/4$. Es positiva si $\sigma<\sigma_c$ y negativa si $\sigma>\sigma_c$: $C$ es convexa antes de $\sigma_c$ y cóncava después. Sea $f=C-P$ y supón $\sigma^*>\sigma_c$, de modo que $f(\sigma_c)<0$. En la zona cóncava la tangente queda por encima de $f$: $f(\sigma_1)\le f(\sigma_c)+f'(\sigma_c)(\sigma_1-\sigma_c)=0$, así que $\sigma_1\le\sigma^*$, y $\sigma_1>\sigma_c$ porque $f(\sigma_c)<0$. Por inducción, la sucesión crece y no pasa de $\sigma^*$, luego tiene un límite $L$. Como $f'$ está acotada en $[\sigma_c,\sigma^*]$, el paso $-f(\sigma_k)/f'(\sigma_k)\to0$ obliga a $f(L)=0$, y $L=\sigma^*$. Si $\sigma^*<\sigma_c$, el argumento es el mismo en la zona convexa, con la sucesión decreciente.

∎

Con $m=0$, $C$ es cóncava en todo $\sigma>0$ y basta un arranque pequeño. Los sistemas suelen combinar Newton con bisección, o usar el método de Brent, como `scipy.optimize.brentq`, que no se sale del intervalo.

La vega también dice cuánto confiar en el resultado. Con $K=90$, la vega es 2,10 (0,021 por punto) y un centavo de error en el precio mueve la volatilidad implícita medio punto; en el dinero, una décima.

## La sonrisa y el sesgo, la estructura temporal y la superficie de volatilidad; condiciones de no arbitraje en calendario y en mariposa

Si Black-Scholes fuera cierto, todas las opciones sobre un mismo activo darían la misma $\sigma_{\text{imp}}$. No la dan. Al dibujarla contra el ejercicio aparece la **sonrisa** (*volatility smile*); si cae de un lado, se llama **sesgo** (*skew*). En índices de acciones, las opciones de venta de ejercicio bajo, que protegen de una caída, son caras. En la cadena del curso a 23 días, la implícita es 32,5 % en $K=80$, 24,8 % en 90, 20,1 % en 100 y 16,6 % cerca de 122.

*Diagrama: **La sonrisa del curso.** Un sesgo marcado, casi igual a 23 y a 37 días.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-7))

La variación con el plazo es la **estructura temporal** (*term structure*), y ejercicio y plazo juntos forman la **superficie de volatilidad** (*volatility surface*). Para trabajar con ella conviene la **varianza total** $w(k,T)=\sigma_{\text{imp}}^2(k,T)\,T$, con $k=\ln(K/F_T)$ y $F_T=Se^{rT}$ el precio a plazo (*forward*). Como el mercado cotiza pocos ejercicios, se interpola, y una interpolación descuidada puede permitir ganar sin riesgo.

> **Laboratorio interactivo: Superficie de volatilidad: recorre precios de ejercicio y vencimientos y mira la sonrisa, el sesgo y dónde una superficie mal interpolada abre un arbitraje de mariposa**
>
> Apuesta primero cuánto retoque hace falta para abrir un arbitraje. Después retoca la curva de 23 días, interpola hasta 37 días en varianza total y prueba a interpolar mal entre ejercicios: con una cotización cada 10, compara la línea recta con los escalones.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-5

**Teorema 19.12** (Breeden y Litzenberger: la mariposa). Si bajo la probabilidad neutral al riesgo $S_T$ tiene densidad $q$ continua, $\dfrac{\partial^2C}{\partial K^2}=e^{-rT}q(K)\ge0$. En particular, para $h>0$, $C(K-h)-2C(K)+C(K+h)\ge0$.

**Demostración · [Teorema 19.12](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-mariposa).** $C(K)=e^{-rT}\int_K^\infty(s-K)\,q(s)\,ds$. Al derivar respecto de $K$, el término del extremo se anula y queda $-e^{-rT}\int_K^\infty q$; al derivar otra vez, $e^{-rT}q(K)$. La diferencia segunda es no negativa porque el pago $(s-K+h)^+-2(s-K)^++(s-K-h)^+$ es un triángulo que nunca es negativo, incluso sin densidad.

∎

La cartera comprar-vender dos-comprar es una **mariposa** (*butterfly*). Si su precio fuera negativo, alguien cobraría por recibir un pago que nunca es negativo. En la cadena, la mariposa $99\text{-}100\text{-}101$ vale 0,080; basta subir 0,40 puntos la volatilidad de $K=100$ para que sea negativa. Un punto de error parece poco, pero la mariposa es una diferencia segunda y lo amplifica.

*Diagrama: **La mariposa y su signo.** El pago nunca es negativo, así que el precio tampoco puede serlo.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-8))

La otra condición compara plazos.

**Teorema 19.13** (el calendario). Sin dividendos y con tasa constante, la ausencia de arbitraje implica que $w(k,T)$ es no decreciente en $T$ para cada $k$ fijo.

**Demostración · [Teorema 19.13](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-calendario).** Sea $M_T=S_T/F_T$, que bajo la probabilidad neutral al riesgo es una martingala con $\mathbb E[M_T]=1$. El precio normalizado sin descontar es $c(k,T)=\mathbb E[(M_T-e^k)^+]$. Como $x\mapsto(x-e^k)^+$ es convexa, para $T_1<T_2$ la desigualdad de Jensen condicional da $\mathbb E[(M_{T_2}-e^k)^+\mid\mathcal F_{T_1}]\ge(M_{T_1}-e^k)^+$, luego $c(k,T_2)\ge c(k,T_1)$. Por otro lado, $c=\Phi(d_1)-e^k\Phi(d_2)$, con $d_{1,2}=-k/\sqrt w\pm\sqrt w/2$, y su derivada respecto de $\sqrt w$ es $\varphi(d_1)>0$. Si $c$ no decrece en $T$, $w$ tampoco.

∎

Romperlo es más difícil: en el dinero hay que subir la curva de 23 días unos 5,5 puntos para que acumule más varianza que la de 37. Un **ajuste SVI** (*stochastic volatility inspired*), que Gatheral y Jacquier estudian con estas dos condiciones, es una forma habitual de obtener superficies sin arbitraje; bibliotecas como **QuantLib** ofrecen superficies e interpoladores.

## La varianza implícita libre de modelo: replicar un contrato de varianza con una franja de opciones fuera del dinero (demostración de Carr y Madan) y la fórmula del VIX

Cada ejercicio da una volatilidad distinta. ¿Cuál es «la» del mercado? Hay una respuesta que no supone Black-Scholes: el precio de un **contrato de varianza** (*variance swap*), que paga la varianza que se realice hasta $T$. Se puede replicar con una franja (*strip*) de opciones **fuera del dinero** (*out of the money*): ventas con ejercicio por debajo de $F$ y compras por encima.

**Lema 19.14** (cualquier pago como una cartera de opciones). Si $f$ es dos veces derivable con $f''$ continua y $F>0$, para todo $S>0$,

$$
\begin{aligned}f(S)={}&f(F)+f'(F)(S-F)\\&+\int_0^F f''(K)(K-S)^+dK+\int_F^\infty f''(K)(S-K)^+dK .\end{aligned}\tag{19.6}
$$

**Demostración · [Lema 19.14](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-descomposicion).** Por Taylor con resto integral, $f(S)-f(F)-f'(F)(S-F)=\int_F^S f''(K)(S-K)\,dK$. Si $S>F$, el integrando es $f''(K)(S-K)^+$ en $(F,\infty)$, que se anula pasado $S$; las opciones de venta con $K<F$ valen 0. Si $S<F$, al invertir los límites queda $\int_S^F f''(K)(K-S)\,dK=\int_0^Ff''(K)(K-S)^+dK$, y las compras valen 0.

∎

El pago es una constante, una posición a plazo y **opciones con peso $f''(K)$**.

**Teorema 19.15** (Carr y Madan: la varianza implícita libre de modelo). Sea $dS_t/S_t=r\,dt+\sigma_t\,dW_t$ bajo la probabilidad neutral al riesgo (sin saltos, $\sigma_t$ cualquiera, con $\mathbb E\int_0^T\sigma_t^2dt<\infty$), y $P(K)$, $C(K)$ los precios de venta y compra. Entonces

$$
\frac1T\,\mathbb E\!\int_0^T\sigma_t^2\,dt=\frac{2e^{rT}}{T}\left[\int_0^F\frac{P(K)}{K^2}dK+\int_F^\infty\frac{C(K)}{K^2}dK\right].\tag{19.7}
$$

La idea: el logaritmo del precio guarda la varianza acumulada, y $-\ln$ tiene $f''=1/K^2$.

**Demostración · [Teorema 19.15](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-carrmadan).** Por Itô, $d\ln S=(r-\sigma_t^2/2)\,dt+\sigma_t\,dW_t$. Como $F=S_0e^{rT}$, $\ln(S_T/F)=-\tfrac12\int_0^T\sigma^2dt+\int_0^T\sigma\,dW$, y la integral estocástica tiene esperanza 0. Así, $\mathbb E\int_0^T\sigma^2dt=-2\,\mathbb E\ln(S_T/F)$. Ahora aplica [Lema 19.14](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-descomposicion) con $f(S)=-\ln(S/F)$: $f(F)=0$, $f'(F)=-1/F$ y $f''(K)=1/K^2$. Al tomar esperanza, $\mathbb E[S_T]=F$ anula el término lineal, y $\mathbb E(K-S_T)^+=e^{rT}P(K)$, $\mathbb E(S_T-K)^+=e^{rT}C(K)$. Los intercambios de integral y esperanza valen porque los integrandos son no negativos.

∎

*Diagrama: **La réplica.** Sumando opciones con peso $1/K^2$ se reconstruye la curva logarítmica; con ejercicios más juntos, mejor.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-9))

En la práctica los ejercicios son discretos y no hay uno justo en $F$. Se toma $K_0$, el mayor ejercicio que no supera $F$, y se aplica el lema alrededor de $K_0$. Sale un término más, $2[\ln(F/K_0)-(F/K_0-1)]$, que a segundo orden es $-(F/K_0-1)^2$. Esa es la fórmula del **VIX**, el índice de volatilidad de Cboe sobre el S&P 500:

$$
\sigma^2=\frac{2}{T}\sum_i\frac{\Delta K_i}{K_i^2}e^{rT}Q(K_i)-\frac1T\left(\frac F{K_0}-1\right)^2,\tag{19.8}
$$

donde $Q(K_i)$ es el punto medio de la opción fuera del dinero (en $K_0$, el promedio de la venta y la compra), $\Delta K_i$ la mitad de la distancia entre sus vecinos y $F=K^*+e^{rT}(C-P)$, con $K^*$ el ejercicio donde $|C-P|$ es mínimo. Se calcula para dos vencimientos, uno de cada lado de 30 días, se **interpola la varianza total** $T\sigma^2$ y el índice es $100\sqrt{\sigma^2_{30}}$. Las opciones sin precio de compra no entran (y Cboe corta la franja tras dos seguidas sin él).

Con la cadena simulada: a 23 días, $F=100{,}26$, $K_0=100$, 28 opciones y $\sigma=20{,}612\,\%$; a 37 días, $F=100{,}41$, 45 opciones y 21,232 %. El índice a 30 días es **20,997**, por encima de la implícita en el dinero (20,1 %).

> **Laboratorio interactivo: VIX paso a paso: agrega o quita opciones de la franja y mira cómo cambia la varianza implícita y el índice a 30 días**
>
> Empieza con toda la franja. Apuesta qué ala pesa más y luego recorta los extremos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-lab-6

*Diagrama: **El índice, paso a paso.** De los precios medios a un número a 30 días.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#19-diagrama-10))

El peso $1/K^2$ y la sonrisa hacen que las ventas de ejercicio bajo pesen mucho: con la franja a 23 días aportan el 47 % de la suma, las compras el 38 % y $K_0$ el 15 %. Cortar las alas subestima la varianza; con ejercicios solo entre 95 y 105, el índice se quedaría en 18,4. Y [(19.7)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-var) supone que no hay saltos: con ellos, la franja y la varianza que se realiza difieren.

### Práctica (en la terminal): Calcula la volatilidad implícita de cada opción de una cadena y reproduce el índice a 30 días

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. No se encontró una cadena de opciones sobre un índice que se descargue gratis y sin registro (la de Cboe respondió «prohibido»), así que se usa la cadena simulada del curso, `rf.opciones()`, con tasa del 4 %.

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

1. Guarda este programa como `vix_cadena.py`.

```
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.optimize import brentq
from scipy.stats import norm
import rf

r = 0.04
o = rf.opciones()                 # cadena simulada del curso, índice en 100
o["medio"] = (o.compra + o.venta) / 2

def precio(S, K, T, sig, tipo):
    d1 = (np.log(S / K) + (r + sig**2 / 2) * T) / (sig * np.sqrt(T))
    d2 = d1 - sig * np.sqrt(T)
    call = S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    return call if tipo == "C" else call - S + K * np.exp(-r * T)

def implicita(fila):
    T = fila.dias / 365
    f = lambda s: precio(100, fila.k, T, s, fila.tipo) - fila.medio
    if fila.compra <= 0 or f(0.01) * f(3) > 0:
        return np.nan
    return brentq(f, 0.01, 3)

o["iv"] = [implicita(x) for x in o.itertuples()]

# 1) la sonrisa: opciones fuera del dinero
for dias, g in o.groupby("dias"):
    otm = g[((g.tipo == "P") & (g.k <= 100)) | ((g.tipo == "C") & (g.k > 100))].dropna()
    plt.plot(otm.k, 100 * otm.iv, ".", label=f"{dias} días")
    for k in (90, 100, 110):
        print(f"{dias} días, K={k}: {100 * otm[otm.k == k].iv.iloc[0]:.2f} %")
plt.xlabel("precio de ejercicio"); plt.ylabel("volatilidad implícita (%)"); plt.legend()
plt.savefig("sonrisa.png", dpi=110); plt.show()

# 2) la fórmula del VIX
var = {}
for dias, g in o.groupby("dias"):
    T = dias / 365
    c = g[g.tipo == "C"].set_index("k"); p = g[g.tipo == "P"].set_index("k")
    ks = (c.medio - p.medio).abs().idxmin()
    F = ks + np.exp(r * T) * (c.medio[ks] - p.medio[ks])
    K0 = c.index[c.index <= F].max()
    Q = pd.Series({k: p.medio[k] if k < K0 else c.medio[k] if k > K0 else (p.medio[k] + c.medio[k]) / 2
                   for k in c.index
                   if k == K0 or (p.compra[k] if k < K0 else c.compra[k]) > 0})
    dK = np.gradient(Q.index.to_numpy(float))
    var[T] = 2 / T * np.exp(r * T) * np.sum(dK / Q.index**2 * Q) - (F / K0 - 1)**2 / T
    print(f"{dias} días: F = {F:.2f}, K0 = {K0}, {len(Q)} opciones, volatilidad {100 * np.sqrt(var[T]):.3f} %")

(T1, v1), (T2, v2) = var.items()
T30 = 30 / 365
v30 = (T1 * v1 * (T2 - T30) + T2 * v2 * (T30 - T1)) / (T2 - T1) / T30
print(f"índice a 30 días: {100 * np.sqrt(v30):.3f}  (en el dinero: {100 * o[(o.dias == 37) & (o.k == 100) & (o.tipo == 'C')].iv.iloc[0]:.2f} %)")
```

2. Córrelo.

```
# Windows
python vix_cadena.py

# macOS y Linux
python3 vix_cadena.py
```

3. Si tienes una cadena real en un archivo **CSV** (*comma-separated values*, valores separados por comas) con las columnas `dias, k, tipo, compra, venta`, cámbiala por `rf.opciones()`, ajusta `r`, el precio del índice y el plazo, y compara tu cifra con la publicada.

**Qué observar:** la curva cae de 24,8 % en $K=90$ a 20,1 % en 100 y 17,6 % en 110 (las ventas fuera del dinero son las caras). El índice sale 20,997, casi un punto por encima de la implícita en el dinero. Como la cadena es simulada, no hay un valor publicado con el que compararlo.

## La prima de riesgo de varianza: implícita menos realizada, y su uso como señal de riesgo

La **prima de riesgo de varianza** (VRP, *variance risk premium*) es la diferencia entre la varianza que cotiza el mercado y la que se espera que ocurra:

$$
VRP_t=\sigma^2_{\text{imp},t}-\mathbb E_t\Bigl[\tfrac1T\textstyle\int_t^{t+T}\sigma_s^2ds\Bigr].\tag{19.9}
$$

La primera es neutral al riesgo; la segunda, real, y en la práctica se sustituye por un pronóstico (HAR) o por la realizada posterior. Algunos autores usan el signo contrario: conviene mirarlo antes de comparar cifras. En índices de acciones la diferencia suele ser positiva: quien teme un desplome paga por asegurarse, y quien vende el seguro cobra una prima hasta el día en que el desplome llega. Para la mesa, que **vendió** opciones, es su propio negocio.

**Proposición 19.16** (lo que gana quien vende y cubre). Si se vende una opción al precio de Black-Scholes con $\sigma_{\text{imp}}$, se cubre en continuo con la delta calculada con esa volatilidad y el precio sigue $dS_t=rS_t\,dt+\sigma_tS_t\,dW_t$, la cartera cubierta, de valor $\Pi_t$ y con $\Pi_0=0$ (la prima cobrada paga la cobertura y el resto queda en caja), cambia en

$$
d\Pi_t=r\,\Pi_t\,dt+\tfrac12\,\Gamma_t S_t^2\,(\sigma^2_{\text{imp}}-\sigma_t^2)\,dt ,\tag{19.10}
$$

es decir, $d(e^{-rt}\Pi_t)=e^{-rt}\,\tfrac12\,\Gamma_tS_t^2\,(\sigma^2_{\text{imp}}-\sigma_t^2)\,dt$.

**Demostración · [Proposición 19.16](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-gamma).** La cartera tiene la opción vendida, $\Delta_t=\partial_SC$ unidades del activo y una caja $B_t$ a la tasa $r$: $\Pi=-C+\Delta S+B$, de donde $B=\Pi+C-\Delta S$. Por Itô, $d\Pi=-(\partial_tC\,dt+\Delta\,dS+\tfrac12\Gamma\sigma_t^2S^2dt)+\Delta\,dS+r(\Pi+C-\Delta S)\,dt$. El precio cumple la ecuación de Black-Scholes con $\sigma_{\text{imp}}$: $\partial_tC=rC-rS\Delta-\tfrac12\sigma^2_{\text{imp}}S^2\Gamma$. Al sustituir se cancelan los términos con $dS$, $rC$ y $rS\Delta$ y queda [(19.10)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-gamma); la segunda forma sale de derivar $e^{-rt}\Pi_t$.

∎

Con la opción de la mesa, $\tfrac12\Gamma S^2$ por 0,6 M de opciones son 113,0 M por cada unidad de varianza anual. En un día con implícita 20 % y realizada 18 %, gana $113{,}0\cdot(0{,}04-0{,}0324)/252=0{,}0034$ M, unos 3 400 dólares; si la realizada es 30 %, **pierde** unos 22 400. La ganancia es pequeña y frecuente; la pérdida, grande y rara. Esa asimetría es la que hay que vigilar.

Como señal, la prima se sigue junto al VaR: implícitas que suben de golpe anuncian que el mercado teme algo que la ventana histórica todavía no ha visto. No es un pronóstico fiable de cuándo ocurrirá.

### Práctica (en la terminal): Mide la prima de riesgo de varianza del S&P 500 con el VIX publicado

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El guion descarga el historial del VIX de Cboe y los precios del S&P 500 del servicio de gráficos de Yahoo, sin registro.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
```

1. Guarda este programa como `prima_varianza.py`.

```
import io
import json
import urllib.request

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

def baja(url):
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(pedido, timeout=60).read()

try:
    vix = pd.read_csv(io.BytesIO(baja("https://cdn.cboe.com/api/global/us_indices/daily_prices/VIX_History.csv")),
                      parse_dates=["DATE"], index_col="DATE").CLOSE
    j = json.loads(baja("https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=20y&interval=1d"))["chart"]["result"][0]
    fechas = pd.to_datetime(j["timestamp"], unit="s").normalize()
    sp = pd.Series(j["indicators"]["quote"][0]["close"], index=fechas).dropna()
    r = np.log(sp).diff()
    # varianza realizada anualizada de los 21 días SIGUIENTES a cada fecha
    realizada = 252 * (r**2).rolling(21).mean().shift(-21)
    d = pd.DataFrame({"implicita": (vix / 100)**2, "realizada": realizada}).dropna()
except Exception as e:
    print("No se pudo descargar:", e)
    print("Vuelve a intentarlo más tarde o usa las cifras del texto.")
    raise SystemExit

prima = d.implicita - d.realizada
vol = 100 * np.sqrt(d)
print(f"{len(d)} días, de {d.index[0].date()} a {d.index[-1].date()}")
print(f"volatilidad media: implícita {vol.implicita.mean():.1f}, realizada {vol.realizada.mean():.1f}")
print(f"prima media de varianza: {prima.mean():.4f}; positiva en el {100 * (prima > 0).mean():.0f} % de los días")
peor = prima.idxmin()
print(f"peor día: {peor.date()}, implícita {vol.implicita[peor]:.1f}, realizada después {vol.realizada[peor]:.1f}")

fig, (a, b) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
a.plot(vol.index, vol.implicita, label="VIX"); a.plot(vol.index, vol.realizada, label="realizada 21 días después")
a.set_ylabel("volatilidad (%)"); a.legend()
b.plot(prima.index, prima); b.axhline(0, color="gray"); b.set_ylabel("prima de varianza")
plt.savefig("prima.png", dpi=110); plt.show()
```

2. Córrelo.

```
# Windows
python prima_varianza.py

# macOS y Linux
python3 prima_varianza.py
```

**Qué observar:** en la ejecución de diciembre de 2026 (5 010 días, de diciembre de 2006 a noviembre de 2026) la implícita media fue 19,7 % y la realizada 16,3 %; la prima salió positiva el 82 % de los días. El peor fue el 26 de febrero de 2020: el VIX cotizaba 27,6 y los 21 días siguientes realizaron 94,4. Tus cifras cambiarán con la fecha. Los días consecutivos comparten ventana, así que no son 5 010 observaciones independientes.

> **En la práctica.** Las mesas y los equipos de riesgo publican a diario la RV (con muestreo de cinco minutos o con *kernels*), la superficie implícita y la prima. Los datos intradía llegan de proveedores de mercado; las superficies se ajustan con bibliotecas como QuantLib y se revisan contra las dos condiciones de no arbitraje; índices como el VIX tienen su metodología publicada.

## Ejercicios

**Ejercicio 19.1** ★☆☆. ¿Cuál es el error relativo (desviación sobre IV) de la RV con datos cada 15 minutos en una sesión de 6,5 horas, sin ruido ni saltos y con $\sigma$ constante?

**Pista.** $n=26$ en $\sqrt{2/n}$.

**Solución.** $\sqrt{2/26}=0{,}277$: el 28 %.

**Ejercicio 19.2** ★☆☆. Con $\sigma=1\,\%$ diario y ruido de 2 pb, ¿qué volatilidad diaria aparente da muestrear cada minuto durante 6,5 horas?

**Pista.** $n=390$ y $\mathbb E[RV]=\sigma^2+2n\omega^2$.

**Solución.** $\sigma^2+2\cdot390\cdot(2\times10^{-4})^2=10^{-4}+0{,}312\times10^{-4}=1{,}312\times10^{-4}$. La raíz es 1,15 %.

**Ejercicio 19.3** ★★☆. Con $\mu=0$, $\sigma$ constante y sin ruido ni saltos, demuestra que la suma $\frac\pi2\sum_{i=2}^n|r_i||r_{i-1}|$, **sin** el factor $n/(n-1)$, tiene esperanza $IV\,(n-1)/n$. ¿Para qué sirve el factor?

**Pista.** Cuenta los términos de la suma.

**Solución.** Cada producto tiene esperanza $\sigma^2\Delta\cdot2/\pi$ y hay $n-1$: la esperanza total es $\frac\pi2(n-1)\sigma^2\Delta\frac2\pi=\sigma^2T\,(n-1)/n$, porque $n\Delta=T$. El factor repone el término que falta.

**Ejercicio 19.4** ★★☆. La opción de compra de 23 días con $K=105$ tiene precio medio 0,40 y vega 6,24 (la de la cadena). Si el precio tiene un error de $\pm0{,}01$, ¿cuánto puede variar la volatilidad implícita?

**Pista.** $\delta\sigma\approx\delta P/\nu$.

**Solución.** $0{,}01/6{,}24=0{,}0016$: 0,16 puntos.

**Ejercicio 19.5** ★★☆. Con $dS/S=r\,dt+\sigma\,dW$ y $\sigma$ constante, comprueba que [(19.7)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-var) da $\sigma^2$ sin usar la cadena: calcula $\mathbb E\ln(S_T/F)$.

**Pista.** $\ln(S_T/F)$ es normal.

**Solución.** $\ln(S_T/F)=-\sigma^2T/2+\sigma W_T$, con esperanza $-\sigma^2T/2$. Entonces $-\frac2T\mathbb E\ln(S_T/F)=\sigma^2$, que por [Lema 19.14](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#rf19-descomposicion) es el lado derecho de [(19.7)](https://aaramirez.github.io/mate-riesgo-financiero/19-volatilidad-realizada-e-implicita.html#eq:rf19-var).

**Ejercicio 19.6** ★★★. Demuestra que si $C(K)$ es la media de $e^{-rT}(S_T-K)^+$, entonces $-e^{-rT}\le\partial C/\partial K\le0$ y úsalo para decir qué precios de $C(95)$ son posibles dado $C(100)$.

**Pista.** $\partial C/\partial K=-e^{-rT}P(S_T>K)$.

**Solución.** La derivada es $-e^{-rT}$ por una probabilidad, que está en $[0,1]$. Integrando de 95 a 100: $C(100)\le C(95)\le C(100)+5e^{-rT}$. Es el no arbitraje de los diferenciales verticales.

**Ejercicio 19.7** ★★★. En el laboratorio HAR, ¿por qué no basta comparar el $R^2$ dentro de muestra de HAR con la verosimilitud del GARCH?

**Pista.** Piensa en qué objetivo mide cada uno y en qué datos.

**Solución.** El $R^2$ mide ajuste de la RV en los mismos datos con que se estimó; la verosimilitud del GARCH mide rendimientos, no RV. Hay que evaluar ambos pronósticos contra el mismo objetivo, con la misma pérdida y fuera de muestra.

## Con la IA

### Prompt para la IA: Revisar mi volatilidad implícita

```
Calculé volatilidades implícitas con brentq y algunas salen como NaN. Ayúdame a ver, opción por opción, si el precio está fuera de la cota inferior o del precio del subyacente, si la compra es cero o si el intervalo de búsqueda es corto. No inventes precios: pídeme los datos.
```

### Prompt para la IA: Otro índice a 30 días

```
Tengo dos vencimientos con varianzas 0,040 a 20 días y 0,050 a 45 días. Guíame para interpolar la varianza total a 30 días, paso a paso, y comprueba cada número antes de darlo.
```

## La idea clave

Con datos intradía la RV estima la variación cuadrática, pero el ruido la infla a frecuencias altas y los saltos se le suman; dos escalas, *kernels* y bipotencia separan cada cosa. Las opciones permiten leer una volatilidad por cada ejercicio y plazo, que forma una superficie sujeta a no arbitraje, y una sola varianza libre de modelo que resume el índice.

*La volatilidad realizada mide lo que pasó con datos finos; la implícita cotiza lo que el mercado teme, y la diferencia entre las dos es una prima por riesgo.*

## Pruébate

### Pruébate

- **¿Por qué la RV no converge a la IV cuando hay ruido, aunque se muestree cada milisegundo?**
  Respuesta: Porque el ruido suma $2\omega^2$ por cada rendimiento: al afinar la partición el sesgo $2n\omega^2$ crece sin tope y la RV mide ruido.
- **¿Qué estima $RV-BV$ y por qué se recorta en cero?**
  Respuesta: Estima la suma de los cuadrados de los saltos. Se recorta porque esa suma no puede ser negativa y, por error de muestreo, la diferencia a veces lo es.
- **¿Qué condición debe cumplir un precio para tener volatilidad implícita?**
  Respuesta: Para una opción de compra sin dividendos, estar entre $\max(S-Ke^{-rT},0)$ y $S$, sin incluir los extremos.
- **¿Por qué en el VIX las ventas fuera del dinero pesan más que las compras?**
  Respuesta: El peso $1/K^2$ es mayor en los ejercicios bajos y, además, por el sesgo las ventas de ejercicio bajo valen más que las compras igual de alejadas.
- **Si la prima de varianza es positiva el 82 % de los días, ¿por qué vender varianza no es dinero gratis?**
  Respuesta: Porque las ganancias son pequeñas y frecuentes y las pérdidas grandes y raras: en febrero de 2020 se cotizaba 27,6 y se realizó 94,4.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el diferencial entre precio de oferta y de demanda y qué determina su tamaño?
   Pista: busca «bid-ask spread inventory and adverse selection».
2. ¿De dónde viene la ventana de Parzen y en qué otra área de la estadística se usa?
   Pista: estimación de densidad espectral.
3. ¿Qué ocurre con la delta y la gamma de una opción el día de su vencimiento?
   Pista: busca «pin risk».
4. ¿Cómo se negocian los futuros sobre el VIX y por qué su curva suele tener pendiente?
   Pista: «VIX futures contango».
5. ¿Qué son los modelos de volatilidad local y estocástica que reproducen una sonrisa?
   Pista: Dupire y Heston.

## Para saber más

### Para saber más

- [Andersen, Bollerslev, Diebold y Labys: modelar y pronosticar la volatilidad realizada](https://www.nber.org/papers/w8160) · versión de trabajo en el NBER (National Bureau of Economic Research, oficina de investigación económica de EE. UU.).
- [Corsi: un modelo simple de memoria larga para la volatilidad realizada](https://econpapers.repec.org/article/oupjfinec/v_3a7_3ay_3a2009_3ai_3a2_3ap_3a174-196.htm) · ficha del artículo del modelo HAR.
- [Barndorff-Nielsen y Shephard: variación potencia y bipotencia](https://econpapers.repec.org/article/oupjfinec/v_3a2_3ay_3a2004_3ai_3a1_3ap_3a1-37.htm) · ficha del artículo, con saltos.
- [Breeden y Litzenberger: precios de estado en los precios de opciones](https://doi.org/10.1086/296025) · el origen de la condición de mariposa.
- [Gatheral y Jacquier: superficies SVI sin arbitraje](https://arxiv.org/abs/1204.0646) · condiciones de mariposa y calendario.
- [Demeterfi, Derman, Kamal y Zou: todo sobre los swaps de volatilidad](https://emanuelderman.com/wp-content/uploads/1999/02/gs-volatility_swaps.pdf) · la réplica con opciones, explicada despacio.
- [Metodología del índice VIX de Cboe](https://cdn.cboe.com/api/global/us_indices/governance/Cboe_Volatility_Index_Mathematics_Methodology.pdf) · la fórmula oficial y sus reglas de selección.
- [Carr y Wu: primas de riesgo de varianza](https://econpapers.repec.org/article/ouprfinst/v_3a22_3ay_3a2009_3ai_3a3_3ap_3a1311-1341.htm) · la medición de la prima en índices y acciones.
- [Documentación de brentq](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.brentq.html) · el método que usa la práctica.
- [QuantLib](https://www.quantlib.org/) · biblioteca libre de valoración, con superficies de volatilidad.

---

# Sobreajuste en el backtesting de estrategias: sesgo de selección, deflated Sharpe ratio y validación con purga

*La mesa de Banco Ejemplo trae una estrategia con un Sharpe anual de 1,5 en cinco años de datos simulados. Suena muy bien, hasta que alguien pregunta cuántas variantes se probaron antes de dar con ella: fueron cien. El capítulo convierte esa pregunta en estadística: el error del Sharpe cuando los rendimientos no son normales, lo que alcanza la mejor de muchas estrategias sin habilidad, el *deflated Sharpe ratio*, la probabilidad de sobreajuste, las fugas de información y la validación con purga, y las pruebas múltiples.*

> Versión en Markdown de la página, para leerla con un asistente de IA. Los laboratorios y diagramas interactivos están en https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html.

El material de Matemática está en proceso de curado: puede tener errores.

Quien prueba cien ideas sobre la misma historia y se queda con la mejor no ha hecho un experimento: ha hecho cien y ha contado solo uno. El **sobreajuste** (*overfitting*) es ajustar una regla al ruido de los datos en lugar de a algo que vaya a repetirse. Este capítulo mide cuánto engaña y cómo descontarlo.

**Observación 20.1** (El caso de Banco Ejemplo). **Banco Ejemplo** es un banco ficticio y mediano de la región; **Nieves Landaeta** dirige la mesa de tesorería y **Fausto Arismendi** es el director de riesgos. Nieves propone una estrategia con un Sharpe anual de 1,5 medido en 1 250 días, asimetría −0,5 y curtosis 6 (no en exceso). Fausto pregunta cuántas variantes se probaron: 100. Todas las cifras son inventadas.

## El *backtest* de una estrategia como prueba de hipótesis, y en qué se diferencia del *backtesting* de un modelo de riesgo

Un **backtest** (*backtest*, simulación histórica de una regla) aplica hoy una regla de compra y venta a precios pasados y mide qué habría ganado. La pregunta útil no es «¿ganó?», sino «¿ganaría una regla sin ninguna habilidad lo mismo, solo por azar?». Eso es una prueba de hipótesis: la **hipótesis nula** $H_0$ es que el rendimiento medio de la regla, por encima de la tasa libre de riesgo, es cero o negativo.

> **Imagínalo así.** Un tirador dispara a una pared y después pinta la diana alrededor del agujero más bonito. Cada disparo es real; lo falso es decir que apuntó ahí. El registro de todos los disparos es lo único que permite juzgarlo.

El [backtesting del capítulo 6](https://aaramirez.github.io/mate-riesgo-financiero/06-backtesting.html) es otra cosa. Allí el modelo de riesgo se fija **antes** y cada día hace una afirmación que se compara con lo que pasó. Aquí la misma historia sirve para inventar la regla, elegirla y evaluarla. La diferencia cambia la distribución del estadístico: no es la de una prueba, sino la del máximo de muchas.

**Definición 20.2** (registro de pruebas). Sean $N$ reglas distintas evaluadas sobre los mismos $T$ períodos, con rendimientos en exceso $r_{n,t}$. El **registro de pruebas** (*trials log*) es la tabla $T\times N$ de todos esos rendimientos, incluidas las reglas descartadas. La **estrategia seleccionada** es la que maximiza el criterio, por ejemplo el Sharpe.

**Ejemplo 20.3** (la tabla de Nieves). La mesa probó 100 variantes (ventanas, umbrales, activos). Se evalúa la ganadora, pero la prueba de hipótesis correcta se hace sobre la pregunta «¿el máximo de 100 puede llegar a 1,5 sin habilidad?».

*Diagrama: **Dos backtests distintos.** Arriba, un modelo fijado de antemano; abajo, una búsqueda que se repite sobre la misma historia.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-1))

## La razón de Sharpe y su error estándar con rendimientos no normales: el efecto de la asimetría y la curtosis

**Definición 20.4** (razón de Sharpe). Con rendimientos en exceso $r_t$ de media $\mu$ y desviación $\sigma>0$ por período, la **razón de Sharpe** (*Sharpe ratio*) es $\mathrm{SR}=\mu/\sigma$ y su estimador es $\widehat{\mathrm{SR}}=\bar r/s$, con $\bar r$ la media y $s$ la desviación muestrales. Con $q$ períodos al año y rendimientos independientes, la anualizada es $\mathrm{SR}\sqrt q$.

El estimador es un cociente de dos cosas que se calculan con los mismos datos, y por eso tiene ruido propio. Antes de la fórmula, mira cuánto cambia ese ruido cuando los rendimientos tienen colas. La **asimetría** $\gamma_3$ (*skewness*) mide si las caídas grandes son más frecuentes que las subidas grandes; la **curtosis** $\gamma_4$ (*kurtosis*), cuánto pesan las colas (3 en la normal).

> **Laboratorio interactivo: Sharpe con colas: mueve la asimetría y la curtosis de los rendimientos y mira ensancharse el intervalo de confianza del Sharpe**
>
> Arranca en el caso de la mesa (1,5 anual, cinco años de días, $\gamma_3=-0{,}5$, $\gamma_4=6$). **Apuesta antes**: con $\gamma_3=-2$, $\gamma_4=12$ y datos **mensuales**, ¿cuánto crece el error estándar frente al de rendimientos normales? Al elegir tu apuesta se activan la frecuencia y los dos momentos.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-1

**Teorema 20.5** (distribución asintótica del Sharpe (Mertens)). Sean $r_1,\dots,r_T$ independientes, con la misma distribución, $E[r^4]<\infty$, asimetría $\gamma_3$ y curtosis $\gamma_4$. Entonces

$$
\begin{gathered}\sqrt T\,(\widehat{\mathrm{SR}}-\mathrm{SR})\to N(0,F)\\F=1-\gamma_3\,\mathrm{SR}+\frac{\gamma_4-1}{4}\,\mathrm{SR}^2\end{gathered}\tag{20.1}
$$

en distribución.

La idea: $\widehat{\mathrm{SR}}$ es una función suave de la media y la varianza muestrales, y ambas son casi normales.

**Demostración · [Teorema 20.5](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-mertens).** Sean $X_t=r_t-\mu$ y $\hat v=\frac1T\sum(r_t-\bar r)^2=\frac1T\sum X_t^2-\bar X^2$. Como $\sqrt T\,\bar X$ está acotada en probabilidad, $\sqrt T\,\bar X^2\to0$ en probabilidad y

$$
\sqrt T\begin{pmatrix}\bar r-\mu\\ \hat v-\sigma^2\end{pmatrix}=\frac{1}{\sqrt T}\sum_{t=1}^T\begin{pmatrix}X_t\\ X_t^2-\sigma^2\end{pmatrix}+o_P(1).
$$

Los vectores de la suma son independientes, centrados y con varianza finita porque $E[X^4]<\infty$. Por el teorema central del límite multivariante, el lado izquierdo tiende a $N(0,V)$ con

$$
V=\begin{pmatrix}\sigma^2&\mu_3\\\mu_3&\mu_4-\sigma^4\end{pmatrix},\qquad \mu_k=E[X^k].
$$

Sea $g(m,v)=m/\sqrt v$, diferenciable en $(\mu,\sigma^2)$. Por el teorema de Taylor, $g(\bar r,\hat v)-g(\mu,\sigma^2)=\nabla g^\top(\bar r-\mu,\hat v-\sigma^2)+o_P(T^{-1/2})$, y por Slutsky el límite es $N(0,\nabla g^\top V\nabla g)$ (el **método delta**). Aquí $\nabla g=\bigl(1/\sigma,\,-\mu/(2\sigma^3)\bigr)^\top$, así que

$$
\nabla g^\top V\nabla g=1-\frac{\mu\,\mu_3}{\sigma^4}+\frac{\mu^2(\mu_4-\sigma^4)}{4\sigma^6}=1-\mathrm{SR}\,\gamma_3+\frac{\mathrm{SR}^2}{4}(\gamma_4-1).
$$

Usar $s$ (con $T-1$) en lugar de $\sqrt{\hat v}$ no cambia el límite.

∎

**Corolario 20.6** (Lo, rendimientos normales). Si además $r_t$ es normal ($\gamma_3=0$, $\gamma_4=3$), la varianza asintótica es $1+\mathrm{SR}^2/2$.

**Demostración · [Corolario 20.6](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-lo).** Sustituye en [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens): $1-0+\tfrac{3-1}{4}\mathrm{SR}^2=1+\mathrm{SR}^2/2$.

∎

El artículo de Lo llegó a esta fórmula para rendimientos independientes; Mertens observó que el caso general necesita la asimetría y la curtosis. El error estándar que se usa en la práctica es

$$
\widehat{\mathrm{se}}=\sqrt{\frac{1-\hat\gamma_3\widehat{\mathrm{SR}}+\frac{\hat\gamma_4-1}{4}\widehat{\mathrm{SR}}^2}{T-1}},\tag{20.2}
$$

en unidades **por período**. Para anualizarlo se multiplica por $\sqrt q$.

**Ejemplo 20.7** (el Sharpe de la mesa). Por día, $\widehat{\mathrm{SR}}=1{,}5/\sqrt{252}=0{,}09449$. El factor es $1+0{,}0472+0{,}0112=1{,}0584$ y $\widehat{\mathrm{se}}=\sqrt{1{,}0584/1\,249}=0{,}02911$, o $0{,}4621$ anual. El intervalo del 95 % va de $0{,}59$ a $2{,}41$. Cinco años de datos diarios no permiten decir si el Sharpe verdadero es 0,6 o 2,4. Con rendimientos normales el error sería $0{,}450$: con datos diarios las colas pesan poco, porque $\mathrm{SR}$ por período es pequeño.

*Diagrama: **Misma media, misma varianza, distinta cola.** A la izquierda, dos rendimientos que el Sharpe no distingue. A la derecha, lo que la cola añade al error según el Sharpe por período.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-2))

La independencia también importa. Si los rendimientos están autocorrelacionados (activos poco líquidos, valoraciones suavizadas), multiplicar por $\sqrt q$ es un error.

**Proposición 20.8** (anualizar con autocorrelación). Si $r_t$ es estacionario con media $\mu$, desviación $\sigma$ y autocorrelaciones $\rho_k$, el Sharpe de la suma de $q$ períodos es

$$
\mathrm{SR}_q=\frac{q}{\sqrt{q+2\sum_{k=1}^{q-1}(q-k)\rho_k}}\,\mathrm{SR}.\tag{20.3}
$$

**Demostración · [Proposición 20.8](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-anual).** La suma $S_q=\sum_{t=1}^q r_t$ tiene media $q\mu$ y varianza $\sum_{t,u}\sigma^2\rho_{|t-u|}$, con $\rho_0=1$. Hay $q$ pares con $t=u$ y $2(q-k)$ pares a distancia $k$, así que $\operatorname{Var}S_q=\sigma^2\bigl[q+2\sum(q-k)\rho_k\bigr]$. Divide la media entre la desviación.

∎

Con $\rho_k=0$ sale $\sqrt q\,\mathrm{SR}$; con autocorrelación positiva, la anualización ingenua infla la cifra.

**Definición 20.9** (Sharpe probabilístico). El **PSR** (*probabilistic Sharpe ratio*) de referencia $\mathrm{SR}^*$ (por período) es

$$
\mathrm{PSR}(\mathrm{SR}^*)=\Phi\Bigl(\frac{(\widehat{\mathrm{SR}}-\mathrm{SR}^*)\sqrt{T-1}}{\sqrt{1-\hat\gamma_3\widehat{\mathrm{SR}}+\frac{\hat\gamma_4-1}{4}\widehat{\mathrm{SR}}^2}}\Bigr).\tag{20.4}
$$

Lo propusieron Bailey y López de Prado. Es uno menos el valor p de la prueba $H_0:\mathrm{SR}\le\mathrm{SR}^*$, leído como confianza en que el Sharpe verdadero supera $\mathrm{SR}^*$; no es una probabilidad bayesiana. Para la mesa, $\mathrm{PSR}(0)=0{,}99941$: evaluada **sola**, la estrategia parece indiscutible.

## Sesgo de selección: el máximo esperado del Sharpe de N estrategias sin habilidad y el *backtest* mínimo

Si 100 reglas no saben nada, sus Sharpe estimados se reparten alrededor de cero. La mayor de ellas no está cerca de cero. Este es el **sesgo de selección** (*selection bias*): elegir por un resultado hace que ese resultado sobreestime lo que vendrá.

> **Laboratorio interactivo: Mil estrategias al azar: genera con semilla estrategias sin habilidad y mira el Sharpe de la mejor crecer con el número de pruebas**
>
> **Apuesta antes**: con 100 estrategias sin habilidad y cinco años de días (1 250), ¿cuánto tendrá la mejor? Pulsa el botón y mueve $N$ hasta 1 000; con otra semilla cambia la historia.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-2

Bajo la nula $\mathrm{SR}=0$ el factor de [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens) vale 1, sea cual sea la cola: cada $\widehat{\mathrm{SR}}_n$ es aproximadamente $N(0,1/T)$. Así que basta estudiar el máximo de normales estándar.

**Proposición 20.10** (densidad del máximo). Si $Z_1,\dots,Z_N$ son independientes $N(0,1)$ y $M_N=\max Z_n$, entonces $M_N$ tiene densidad $N\,\phi(z)\,\Phi(z)^{N-1}$ y

$$
E[M_N]=\int_{-\infty}^{\infty}z\,N\phi(z)\,\Phi(z)^{N-1}\,dz .\tag{20.5}
$$

En particular $E[M_2]=1/\sqrt\pi$.

**Demostración · [Proposición 20.10](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-maximo).** $M_N\le z$ equivale a que las $N$ sean $\le z$, y por independencia $P(M_N\le z)=\Phi(z)^N$. Derivando sale la densidad, y la esperanza es su integral (existe porque $|M_N|\le\sum|Z_n|$). Para $N=2$, integra por partes con $\phi'(z)=-z\phi(z)$:

$$
E[M_2]=2\int z\phi(z)\Phi(z)\,dz=2\int\phi(z)^2\,dz=\frac{1}{\pi}\int e^{-z^2}dz=\frac1{\sqrt\pi}.
$$

∎

*Diagrama: **El máximo de N.** Al crecer $N$, la distribución del mejor Sharpe sin habilidad se desplaza a la derecha y se angosta.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-3))

Los [estadísticos de orden](https://aaramirez.github.io/mate-inferencia/10-estadisticos-de-orden-y-distribucion-empirica.html) y los [valores extremos](https://aaramirez.github.io/mate-teoria-del-riesgo/16-estadistica-de-extremos.html) dan una aproximación cerrada.

**Teorema 20.11** (límite del máximo normal). Sean $b_N=\Phi^{-1}(1-1/N)$ y $a_N=\Phi^{-1}(1-1/(Ne))-b_N$. Entonces $P\bigl((M_N-b_N)/a_N\le x\bigr)\to\exp(-e^{-x})$, la ley de Gumbel.

La idea: cerca de $u$ grande, la cola normal decae como una exponencial de tasa $u$.

**Demostración · [Teorema 20.11](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-gumbel).** La razón de Mills da $\bar\Phi(u)=1-\Phi(u)\sim\phi(u)/u$. Entonces, para $x$ fijo,

$$
\frac{\bar\Phi(u+x/u)}{\bar\Phi(u)}\sim\frac{\phi(u+x/u)}{\phi(u)}\cdot\frac{u}{u+x/u}=e^{-x-x^2/(2u^2)}\cdot\frac{u}{u+x/u}\to e^{-x}.
$$

Toma $u=b_N$, con $N\bar\Phi(b_N)=1$. Como $\bar\Phi(b_N+a_N)=e^{-1}\bar\Phi(b_N)$ y la razón anterior es decreciente en $x$ y tiende a $e^{-x}$, necesariamente $a_Nb_N\to1$. Luego $N\bar\Phi(b_N+a_Nx)\to e^{-x}$ y

$$
P(M_N\le b_N+a_Nx)=\Bigl(1-\frac{N\bar\Phi(b_N+a_Nx)}{N}\Bigr)^N\to\exp(-e^{-x}).
$$

∎

La media de la ley de Gumbel es la **constante de Euler-Mascheroni** $\gamma\approx0{,}5772$. Que la esperanza del máximo normalizado tienda a ella se cita (Pickands, convergencia de momentos). De ahí la aproximación de Bailey y López de Prado:

$$
E[M_N]\approx z_N=(1-\gamma)\,\Phi^{-1}\Bigl(1-\frac1N\Bigr)+\gamma\,\Phi^{-1}\Bigl(1-\frac1{Ne}\Bigr).\tag{20.6}
$$

El valor exacto de [(20.5)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-emax) para $N=100$ es 2,5076 y la aproximación da 2,5306. En Sharpe anual con $T=1\,250$ días, se multiplica por $\sqrt{252/T}$: el umbral de la mesa es $1{,}136$. La mejor de 100 reglas sin habilidad **espera** un Sharpe de 1,14.

*Diagrama: **Cuánto espera la mejor sin saber nada.** Exacto, aproximación y la cota $\sqrt{2\ln N}$; a la derecha, en Sharpe anual.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-4))

Dándole la vuelta sale el **backtest mínimo** (*minimum backtest length*, MinBTL). Con $y$ años de datos, el Sharpe anual de una regla sin habilidad tiene desviación cercana a $1/\sqrt y$; para que la mejor no alcance en promedio un Sharpe anual $S$ hacen falta, como mínimo,

$$
y_{\min}=\Bigl(\frac{z_N}{S}\Bigr)^2<\frac{2\ln N}{S^2}.\tag{20.7}
$$

Para $S=1$, 45 pruebas independientes necesitan unos 5 años (la cifra que dan Bailey y sus coautores) y 100, unos 6,4. No es suficiente para confiar: es solo lo mínimo.

Las pruebas rara vez son independientes. Con correlación común la corrección es exacta.

**Proposición 20.12** (pruebas equicorreladas). Sean $Z_n=\sqrt\rho\,W+\sqrt{1-\rho}\,\varepsilon_n$ con $W,\varepsilon_1,\dots,\varepsilon_N$ independientes $N(0,1)$ y $0\le\rho<1$. Cada $Z_n$ es $N(0,1)$, la correlación entre dos es $\rho$ y

$$
E\bigl[\max_nZ_n\bigr]=\sqrt{1-\rho}\;E[M_N].\tag{20.8}
$$

**Demostración · [Proposición 20.12](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-equi).** La varianza es $\rho+1-\rho=1$ y $\operatorname{Cov}(Z_i,Z_j)=\rho$. Como $\sqrt\rho\,W$ es común, $\max Z_n=\sqrt\rho\,W+\sqrt{1-\rho}\max\varepsilon_n$. Se toma la esperanza y $E[W]=0$.

∎

Con $\rho=0{,}5$, la mejor de 100 espera $\sqrt{0{,}5}=71\,\%$ de lo que esperaría si fueran independientes.

## El *deflated Sharpe ratio* de Bailey y López de Prado: el Sharpe probabilístico con el umbral corregido por el número efectivo de pruebas

**Definición 20.13** (deflated Sharpe ratio). El **DSR** (*deflated Sharpe ratio*, Sharpe deflactado) es $\mathrm{DSR}=\mathrm{PSR}(\mathrm{SR}_0)$ con el umbral

$$
\mathrm{SR}_0=\sqrt{V}\,z_N,\tag{20.9}
$$

donde $V$ es la varianza de los Sharpe (por período) de las $N$ pruebas y $z_N$ está en [(20.6)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-zn).

El umbral es lo que se esperaría del máximo sin habilidad. $N$ es el número **efectivo** de pruebas: variantes casi idénticas cuentan menos. Los autores proponen como aproximación $\hat N=\hat\rho+(1-\hat\rho)M$, con $M$ pruebas y $\hat\rho$ la correlación media, y advierten sus límites (la correlación mide solo la dependencia lineal, y con $M>T$ su estimación misma puede estar sobreajustada). Comparada con la [(20.8)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-equi) para $\rho=0{,}5$ y $M=100$, la regla ($\hat N=50{,}5$) deja el 90 % del máximo, no el 71 %: es prudente. Ojo: si $V$ se mide entre pruebas correlacionadas, ya viene reducida en $1-\rho$; no descuentes la correlación dos veces.

*Diagrama: **Del registro de pruebas al DSR.** Dos ramas: los momentos de la ganadora y el umbral que impone la búsqueda.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-5))

> **Laboratorio interactivo: *Deflated Sharpe*: ingresa el Sharpe observado, la longitud del *backtest* y el número de pruebas y mira la probabilidad de que la habilidad sea real**
>
> Arranca en el caso: 1,5 anual, 1 250 días, $\gamma_3=-0{,}5$, $\gamma_4=6$ y 100 pruebas. **Apuesta antes**: ¿cuántos días harían falta para pasar el 95 % con esas 100 pruebas? Pulsa «Calcular», mueve $T$ para comprobarlo y, con 1 250 días, baja $N$ hasta encontrar dónde pasa. Aquí $V=1/T$, la varianza bajo la nula, porque no se guardaron los Sharpe de las pruebas.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-3

**Ejemplo 20.14** (la estrategia de la mesa, deflactada). $\mathrm{SR}_0=2{,}5306/\sqrt{1\,250}=0{,}07158$ por día ($1{,}136$ anual). Con [(20.2)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-se), $\mathrm{DSR}=\Phi\bigl((0{,}09449-0{,}07158)/0{,}02911\bigr)=\Phi(0{,}787)=0{,}784$. Con 10 pruebas sería $0{,}957$; con 1 000, $0{,}533$. Ya con 12 pruebas cae bajo 0,95. Fausto no aprueba la estrategia: no dice que no sirva, dice que estos datos no lo demuestran.

¿Cuántos datos habrían bastado? Contra una referencia $\mathrm{SR}^*$ fija, $\mathrm{PSR}(\mathrm{SR}^*)\ge0{,}95$ exige $T\ge1+F\,\bigl(z_{0{,}95}/(\widehat{\mathrm{SR}}-\mathrm{SR}^*)\bigr)^2$, con $F$ el factor de [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens): es la **longitud mínima del historial** (*minimum track record length*). Contra cero bastan 322 días. Con 100 pruebas la referencia no es fija: el umbral $\mathrm{SR}_0=z_N/\sqrt T$ también baja al crecer $T$, porque con más datos la mejor regla sin habilidad llega menos lejos. Al resolver $\mathrm{DSR}\ge0{,}95$ con los dos efectos a la vez salen 1 998 días (unos 8 años), si el Sharpe y los momentos no cambiaran.

## La probabilidad de sobreajuste del *backtest* (PBO) con validación cruzada combinatoria simétrica

El DSR pregunta si la ganadora supera lo que daría el azar. La **PBO** (*probability of backtest overfitting*, probabilidad de sobreajuste) pregunta otra cosa: ¿la que gana con unos datos sigue siendo buena con otros?

**Definición 20.15** (validación combinatoria simétrica y PBO). La **CSCV** (*combinatorially symmetric cross-validation*, validación cruzada combinatoria simétrica) parte el registro $T\times N$ en $S$ bloques consecutivos ($S$ par). Para cada uno de los $\binom{S}{S/2}$ conjuntos $J$ de la mitad de los bloques (**dentro de la muestra**, *in-sample*), con el complemento como **fuera** (*out-of-sample*): (1) se elige $n^*$ de mayor Sharpe dentro; (2) se calcula su puesto $r$ entre los $N$ fuera (1 el peor) y $\omega=r/(N+1)$; (3) se toma el logit $\lambda=\ln\frac{\omega}{1-\omega}$. La **PBO** estimada es la fracción de particiones con $\lambda\le0$, o sea, con la elegida en la mediana o bajo ella.

*Diagrama: **CSCV con cuatro bloques.** Cada partición deja la mitad dentro y la mitad fuera; el orden dentro de cada bloque se conserva.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-6))

> **Laboratorio interactivo: PBO: divide el *backtest* en bloques y mira con qué frecuencia la mejor estrategia dentro de la muestra queda bajo la mediana fuera de ella**
>
> **Apuesta antes**: si ninguna estrategia tiene habilidad, ¿cuánto da el PBO promediado sobre muchas historias? Calcula una historia, cambia la semilla, promedia muchas y luego dale habilidad a una.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-4

**Teorema 20.16** (PBO sin habilidad). Si las filas del registro son independientes e idénticamente distribuidas, las $N$ columnas son intercambiables y no hay empates, entonces para cada partición el puesto $r$ de $n^*$ es uniforme en $\{1,\dots,N\}$ y

$$
\begin{gathered}E[\mathrm{PBO}]=P\Bigl(r\le\tfrac{N+1}{2}\Bigr)\\=\tfrac12\quad(N \text{ par}).\end{gathered}\tag{20.10}
$$

**Demostración · [Teorema 20.16](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-pbo).** Fija $J$. Las filas de fuera son independientes de las de dentro, de modo que, condicionando en los datos de dentro (que fijan $n^*$), las columnas de fuera siguen siendo intercambiables: cada una ocupa cada puesto con probabilidad $1/N$. En particular lo hace $n^*$. Como $\omega\le\tfrac12$ equivale a $r\le(N+1)/2$, esa probabilidad es $\lfloor(N+1)/2\rfloor/N$. La PBO es el promedio de estos indicadores sobre las particiones, y la linealidad de la esperanza da el resultado, aunque las particiones estén correlacionadas.

∎

Un PBO cercano a 0,5 dice que la elección no informa nada. Pero en la simulación del curso, con 20 reglas sin habilidad y $S=8$, el 90 % central de las historias va de 0,19 a 0,83: **un solo PBO es un estimador ruidoso**. Además, dentro de una misma historia, lo que una regla gana de más en los bloques de dentro tiende a ser lo que le falta fuera (la suma es fija), así que la nube «dentro contra fuera» suele bajar.

## Fugas de información en series financieras: etiquetas que se solapan en el tiempo y por qué la validación cruzada clásica las ignora

Para validar un clasificador se usa la **validación cruzada** (*cross-validation*): se parte la muestra en $K$ pliegues (**K-fold**), se entrena con $K-1$ y se prueba con el que falta. Supone que las observaciones son independientes. En finanzas la etiqueta suele ser «¿sube en los próximos $h$ días?», y entonces dos días vecinos comparten casi todo su futuro. La **fuga de información** (*information leakage*) es que algo de la prueba se cuele en el entrenamiento.

*Diagrama: **Etiquetas solapadas.** Cada observación mira $h=5$ rendimientos hacia delante; las vecinas comparten cuatro.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-7))

> **Imagínalo así.** Un examen en el que las preguntas de práctica son las mismas con otro orden de palabras. El alumno aprueba sin saber la materia: la nota mide la memoria, no el aprendizaje.

> **Laboratorio interactivo: Fuga visible: compara el error de un modelo sin habilidad con validación cruzada clásica y con purga y mira desaparecer el falso acierto**
>
> Los rendimientos son puro azar. El modelo mira los 60 días anteriores y vota con sus 5 vecinos más parecidos. **Apuesta antes**: con $h=10$, ¿cuánto acierta con K pliegues barajados? Valida, mueve $h$ y cambia la semilla.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-5

¿Por qué? Si el modelo encuentra en el entrenamiento el día vecino de cada día de prueba, copia su respuesta.

**Proposición 20.17** (acuerdo de etiquetas vecinas). Sean $r_t$ independientes $N(0,\sigma^2)$, $S_t=r_{t+1}+\dots+r_{t+h}$ y $1\le k<h$. Entonces $\operatorname{Corr}(S_t,S_{t+k})=\rho=(h-k)/h$ y

$$
\begin{gathered}P\bigl(\operatorname{signo}S_t=\operatorname{signo}S_{t+k}\bigr)\\=\frac12+\frac{\arcsin\rho}{\pi}.\end{gathered}\tag{20.11}
$$

**Demostración · [Proposición 20.17](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-arcsin).** Las sumas comparten $h-k$ sumandos, así que $\operatorname{Cov}=(h-k)\sigma^2$ y cada varianza es $h\sigma^2$: sale $\rho$. El par estandarizado tiene la ley de $(X,\rho X+\sqrt{1-\rho^2}\,Y)$ con $X,Y$ independientes $N(0,1)$. El vector $(X,Y)$ tiene ángulo uniforme en $[0,2\pi)$. La condición «ambos positivos» es $\cos\theta>0$ y $\cos(\theta-\arccos\rho)>0$: un arco de longitud $\pi-\arccos\rho$. Por simetría, «ambos negativos» mide lo mismo, y la probabilidad de signos iguales es $(\pi-\arccos\rho)/\pi=\tfrac12+\arcsin\rho/\pi$.

∎

Con $h=10$ y $k=1$, $\rho=0{,}9$ y los signos coinciden el 85,6 % de las veces, sin que exista señal alguna. Con $k=5$, el 66,7 %. Los pliegues **barajados** ponen a los vecinos a ambos lados. Los bloques consecutivos sin barajar fugan solo en los bordes (por eso en la simulación quedan cerca de la purga), y ese borde pesa más cuanto más larga es la etiqueta y más cortos los bloques. Con una sola historia las cifras se mueven varios puntos: mira varias semillas.

## Validación cruzada con purga y embargo, y la validación cruzada combinatoria purgada

La cura de López de Prado es quitar del entrenamiento lo que toca la prueba. La observación $i$ tiene atributos hasta la fecha $i$ y etiqueta formada con $r_{i+1},\dots,r_{i+h}$. **Purgar** (*purging*) es eliminar las observaciones de entrenamiento cuya etiqueta usa algún rendimiento de una etiqueta de prueba. El **embargo** elimina además unas pocas después del bloque de prueba, porque los atributos de esos días miran hacia atrás y ven lo que ocurrió durante la prueba.

> **Laboratorio interactivo: Purga y embargo: mueve la duración de las etiquetas y el embargo y mira qué observaciones de entrenamiento se eliminan alrededor de cada bloque de prueba**
>
> **Apuesta antes**: con $h=10$, $e=5$ y $K=5$ sobre 100 observaciones, ¿qué parte del entrenamiento pierde un pliegue del medio? Aplica y mueve los tres.
>
> Se usa en la página: https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-lab-6

**Proposición 20.18** (purga de un bloque contiguo). Sea el bloque de prueba $\{a,\dots,b\}$. Una observación de entrenamiento $i$ comparte algún rendimiento con alguna etiqueta de prueba si, y solo si, $a-h+1\le i\le b+h-1$. Al quitar además las $e$ siguientes a $b+h-1$, se eliminan como mucho $2(h-1)+e$ observaciones fuera del bloque.

**Demostración · [Proposición 20.18](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-purga).** Las etiquetas de prueba usan los rendimientos $a+1,\dots,b+h$. La de $i$ usa $i+1,\dots,i+h$. Dos intervalos de enteros se cortan si cada inicio es menor o igual que el otro final: $i+1\le b+h$ y $a+1\le i+h$, o sea, $i\le b+h-1$ e $i\ge a-h+1$. Fuera del bloque quedan las $h-1$ de antes, las $h-1$ de después y las $e$ del embargo; en los extremos de la muestra pueden ser menos.

∎

*Diagrama: **Purga y embargo en la línea de tiempo.** El entrenamiento pierde una franja a cada lado y otra más después.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-8))

**Ejemplo 20.19** (lo que cuesta). Con $n=100$, $h=10$, $e=5$ y $K=5$, un bloque interior tiene 80 observaciones candidatas y pierde $9+9+5=23$, el 28,75 %. Es el precio de una estimación sin fuga; con etiquetas largas y muestra corta, puede dejar muy poco.

La validación con purga sigue dando **un** resultado por observación. La **validación cruzada combinatoria purgada** (**CPCV**, *combinatorial purged cross-validation*) toma $k$ de los $N$ grupos como prueba en cada partición y reensambla varios **caminos** (*paths*) completos de backtest.

**Proposición 20.20** (particiones y caminos). Hay $\binom Nk$ particiones, cada grupo está en prueba en $\binom{N-1}{k-1}=\frac kN\binom Nk$ de ellas, y con esas apariciones se forman $\frac kN\binom Nk$ caminos, cada uno con una predicción por grupo.

**Demostración · [Proposición 20.20](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-cpcv).** Elegir las pruebas es elegir $k$ grupos de $N$. Si el grupo $g$ está, faltan $k-1$ de los otros $N-1$; la identidad $\binom{N-1}{k-1}=\frac kN\binom Nk$ sale de escribir los factoriales. Numera las apariciones de cada grupo de 1 a ese número $\varphi$. El camino $j$ toma, de cada grupo, su $j$-ésima aparición: todos los grupos tienen exactamente $\varphi$, así que hay $\varphi$ caminos y cada aparición se usa una vez.

∎

Con $N=6$ y $k=2$ hay 15 particiones y 5 caminos, es decir, una distribución de Sharpe fuera de la muestra en lugar de un solo número.

*Diagrama: **CPCV con seis grupos.** El número de cada celda indica a qué camino va esa predicción.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-9))

### Práctica (en la terminal): Simula cien estrategias sin habilidad sobre el índice S&P 500, calcula el DSR de la mejor y valida un clasificador con y sin purga

En la carpeta `rfin` del [cap. 1](https://aaramirez.github.io/mate-riesgo-financiero/01-perdidas-y-factores.html), con el entorno activado. El guion usa precios públicos de Yahoo; si fallan, usa `rf.mercado()`, simulado, y lo dice.

```
# Windows
cd $HOME\rfin
.venv\Scripts\activate
curl.exe -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
pip install scikit-learn

# macOS y Linux
cd ~/rfin
source .venv/bin/activate
curl -O https://aaramirez.github.io/mate-riesgo-financiero/datos/rf.py
pip install scikit-learn
```

1. Guarda este programa como `sobreajuste.py`.

```
"""Cien estrategias sin habilidad y un clasificador con fuga. Uso: python sobreajuste.py"""
import json
import urllib.request

import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import kurtosis, norm, skew
from sklearn.metrics import balanced_accuracy_score
from sklearn.model_selection import KFold
from sklearn.neighbors import KNeighborsClassifier

import rf

try:
    u = "https://query1.finance.yahoo.com/v8/finance/chart/%5EGSPC?range=20y&interval=1d"
    pedido = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
    d = json.load(urllib.request.urlopen(pedido, timeout=30))
    p = np.array([v for v in d["chart"]["result"][0]["indicators"]["quote"][0]["close"] if v], float)
    r, fuente = np.diff(np.log(p)), "S&P 500, Yahoo"
except Exception as e:
    r, fuente = rf.mercado().acciones.to_numpy(), f"rf.mercado(), simulado (falló la descarga: {e})"
T = len(r)
print(f"{fuente}: {T} rendimientos diarios")

# 1. cien estrategias que deciden comprar o vender a cara o cruz cada 10 días
rng = np.random.default_rng(2026)
pos = np.repeat(rng.choice([-1.0, 1.0], size=(T // 10 + 1, 100)), 10, axis=0)[:T]
g = pos * r[:, None]
sr = g.mean(0) / g.std(0, ddof=1)              # Sharpe diario de cada una
i = sr.argmax()
x, s = g[:, i], sr[i]
g3, g4 = skew(x), kurtosis(x, fisher=False)
se = np.sqrt((1 - g3 * s + (g4 - 1) / 4 * s**2) / (T - 1))
n, ge = 100, 0.5772156649
s0 = sr.std(ddof=1) * ((1 - ge) * norm.ppf(1 - 1 / n) + ge * norm.ppf(1 - 1 / (n * np.e)))
a = np.sqrt(252)
print(f"mejor: Sharpe anual {s * a:.3f}, asimetría {g3:.2f}, curtosis {g4:.1f}")
print(f"PSR(0) = {norm.cdf(s / se):.4f}")
print(f"umbral sin habilidad (anual) = {s0 * a:.3f}")
print(f"DSR = {norm.cdf((s - s0) / se):.4f}")

# 2. ¿sube o baja en los próximos 10 días? Atributos: solo el pasado
L, h, emb, K = 60, 10, 10, 5
ind = np.arange(L, T - h)
X = np.array([[r[t - L:t].sum(), r[t - L:t].std()] for t in ind])
y = np.array([r[t:t + h].sum() > 0 for t in ind])
X = (X - X.mean(0)) / X.std(0)
m = len(y)

def exactitud(pliegues):
    """Exactitud balanceada: media de los aciertos en las subidas y en las bajadas (sin habilidad, 0,5)."""
    pred = np.zeros(m, bool)
    for ent, pru in pliegues:
        pred[pru] = KNeighborsClassifier(1).fit(X[ent], y[ent]).predict(X[pru])
    return balanced_accuracy_score(y, pred)

def purgados(h, emb):
    for pru in np.array_split(np.arange(m), K):
        ini, fin = pru[0], pru[-1]
        t = np.arange(m)
        yield t[(t <= ini - h) | (t >= fin + h + emb)], pru

barajada = exactitud(KFold(K, shuffle=True, random_state=2026).split(X))
bloques = exactitud(KFold(K).split(X))
purga = exactitud(purgados(h, emb))
print(f"KFold barajado:            {barajada:.3f}")
print(f"KFold por bloques:         {bloques:.3f}")
print(f"con purga y embargo:       {purga:.3f}")
print("sin habilidad:             0.500")

fig, (e1, e2) = plt.subplots(1, 2, figsize=(11, 4))
e1.hist(sr * a, bins=20)
e1.axvline(s * a, color="red", label="la mejor")
e1.axvline(s0 * a, color="black", linestyle="--", label="umbral")
e1.set_title("Sharpe anual de 100 estrategias sin habilidad")
e1.legend()
e2.bar(["barajado", "bloques", "con purga"], [barajada, bloques, purga])
e2.axhline(0.5, color="black", linestyle="--")
e2.set_ylim(0.4, barajada + 0.05)
e2.set_title("Exactitud balanceada de la validación")
plt.tight_layout()
plt.savefig("sobreajuste.png", dpi=110)
plt.show()
```

2. Ejecútalo.

```
python sobreajuste.py
```

Con los datos descargados al escribir el capítulo (5 030 rendimientos diarios) la salida fue:

```
S&P 500, Yahoo: 5030 rendimientos diarios
mejor: Sharpe anual 0.475, asimetría 0.37, curtosis 15.3
PSR(0) = 0.9835
umbral sin habilidad (anual) = 0.510
DSR = 0.4385
KFold barajado:            0.592
KFold por bloques:         0.498
con purga y embargo:       0.497
sin habilidad:             0.500
```

**Qué observar:** la mejor de las 100 reglas al azar tiene $\mathrm{PSR}(0)=0{,}98$, que se diría significativo, pero su DSR es 0,44: está por debajo de lo que el azar ya daba (un umbral anual de 0,51). El clasificador aparenta 0,59 de exactitud balanceada con pliegues barajados; con purga y embargo cae a 0,50, que es no saber nada. Las cifras cambian con la fecha de los datos.

## Pruebas múltiples: Bonferroni, Holm y la tasa de falsos descubrimientos, y el umbral t de Harvey, Liu y Zhu

Con $m$ hipótesis y pruebas al 5 %, aunque todas las nulas sean ciertas, la probabilidad de al menos un falso positivo (la **FWER**, *family-wise error rate*) es, si son independientes, $1-0{,}95^m$: 99,4 % con $m=100$. Hay que subir la vara.

**Teorema 20.21** (Bonferroni). Rechazar $H_i$ cuando $p_i\le\alpha/m$ controla $\mathrm{FWER}\le\alpha$, con cualquier dependencia.

**Demostración · [Teorema 20.21](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-bonferroni).** Sea $I_0$ el conjunto de las nulas ciertas, con $|I_0|=m_0$, y $P(p_i\le u)\le u$ para ellas. Por la desigualdad de la unión, $P(\exists i\in I_0:p_i\le\alpha/m)\le m_0\alpha/m\le\alpha$.

∎

**Teorema 20.22** (Holm). Ordena $p_{(1)}\le\dots\le p_{(m)}$ y rechaza en orden mientras $p_{(k)}\le\alpha/(m-k+1)$; al primer fallo, para. Controla $\mathrm{FWER}\le\alpha$ con cualquier dependencia.

**Demostración · [Teorema 20.22](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-holm).** Sea $k_0$ el puesto de la primera nula cierta que se ordena. Antes de ella hay solo falsas, así que $k_0\le m-m_0+1$. Si se rechaza alguna nula cierta, se rechaza la de puesto $k_0$, y entonces $p_{(k_0)}\le\alpha/(m-k_0+1)\le\alpha/m_0$. Por tanto el suceso implica que alguna nula cierta tiene $p_i\le\alpha/m_0$, de probabilidad $\le\alpha$ por la unión.

∎

Holm rechaza todo lo que rechaza Bonferroni y a veces más. Cuando se prueban muchas señales, controlar que no haya **ni un** error es demasiado exigente; la **tasa de falsos descubrimientos** (**FDR**, *false discovery rate*) controla la proporción esperada de errores entre los rechazos.

**Teorema 20.23** (Benjamini y Hochberg). El procedimiento de Benjamini y Hochberg (BH) es este. Sea $k^*=\max\{k:p_{(k)}\le\alpha k/m\}$ y recházense las $k^*$ menores. Si los $p_i$ de las nulas ciertas son uniformes e independientes entre sí y de los demás, $\mathrm{FDR}=E\bigl[V/\max(R,1)\bigr]\le\alpha m_0/m\le\alpha$, con $V$ los rechazos falsos y $R$ los totales.

La idea: al poner $p_i=0$ la decisión sobre $i$ no cambia el número de rechazos cuando $i$ ya se rechazaba.

**Demostración · [Teorema 20.23](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-bh).** Sea $i\in I_0$ y $R_i$ el número de rechazos que daría el procedimiento poniendo $p_i=0$; no depende de $p_i$. Si $H_i$ se rechaza, bajar $p_i$ a 0 no cambia el conjunto de rechazos, así que $R=R_i$. Además, $\{H_i$ rechazada, $R=k\}=\{p_i\le\alpha k/m,\ R_i=k\}$. Por la independencia,

$$
E\Bigl[\frac{\mathbf 1\{H_i \text{ rechazada}\}}{\max(R,1)}\Bigr]=\sum_{k=1}^m\frac1kP\Bigl(p_i\le\frac{\alpha k}m\Bigr)P(R_i=k)\le\frac\alpha m\sum_kP(R_i=k)\le\frac\alpha m.
$$

Sumando sobre las $m_0$ nulas ciertas sale $\mathrm{FDR}\le\alpha m_0/m$.

∎

**Ejemplo 20.24** (diez variantes de una señal). Diez variantes (valores $t$ ilustrativos de 3,25 a −0,40) dan valores p unilaterales $0{,}0006$, $0{,}0016$, $0{,}0035$, $0{,}0082$, $0{,}0179$, $0{,}0359$, $0{,}115$, … Sin corregir pasan 6; con Bonferroni ($0{,}005$), 3; con Holm, 3; con BH, 5.

*Diagrama: **Tres varas para los mismos diez valores p.** La recta de BH sube con el puesto; Bonferroni es plana.* ([ver el diagrama](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#20-diagrama-10))

Harvey, Liu y Zhu revisaron cientos de factores publicados que dicen explicar rendimientos y concluyeron que un factor nuevo debe superar una vara mucho más alta: un estadístico $t$ **mayor que 3,0**, no que 2. En la mesa, $t=\widehat{\mathrm{SR}}/\widehat{\mathrm{se}}=3{,}25$: pasa el 3, pero con 100 pruebas Bonferroni exige $t>3{,}29$ (valor p bajo $0{,}0005$; el suyo es $0{,}00059$). Con 10 pruebas habría pasado (exige $2{,}58$). El mismo resultado cambia de significado según cuántas veces se intentó.

> **En la práctica.** Antes de aprobar una estrategia se piden cuatro cosas: el registro de todas las pruebas (idealmente automático, con cada ejecución guardada), el DSR con ese $N$, la validación con purga y embargo, y un período nunca tocado. En tecnología, `scikit-learn` trae `KFold` y `TimeSeriesSplit` (con un parámetro `gap`), pero no una validación purgada con etiquetas solapadas: se programa como en la práctica. `statsmodels` (`multipletests`) y `scipy` (`false_discovery_control`) hacen las correcciones múltiples. Las plataformas de investigación de estrategias guardan cada experimento; lo que no se registra no se puede descontar.

## Ejercicios

**Ejercicio 20.1** ★☆☆. Para la estrategia de la mesa, calcula el estadístico $t$ con [(20.2)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-se) y el valor p unilateral.

**Pista.** $t=\widehat{\mathrm{SR}}/\widehat{\mathrm{se}}$ en unidades diarias.

**Solución.** $t=0{,}09449/0{,}02911=3{,}25$ y $p=1-\Phi(3{,}25)=0{,}00059$.

**Ejercicio 20.2** ★☆☆. La misma estrategia se mide con 60 meses en lugar de 1 250 días (mismo Sharpe anual, $\gamma_3$ y $\gamma_4$). Calcula el error estándar anual.

**Pista.** El Sharpe por mes es $1{,}5/\sqrt{12}$.

**Solución.** $\mathrm{SR}=0{,}433$, factor $1+0{,}217+0{,}234=1{,}451$, $\widehat{\mathrm{se}}=\sqrt{1{,}451/59}=0{,}1568$ al mes, $0{,}543$ al año.

**Ejercicio 20.3** ★★☆. Demuestra que el factor de [(20.1)](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#eq:rf20-mertens) nunca es negativo y deduce que $\gamma_4\ge\gamma_3^2+1$.

**Pista.** Calcula la varianza de $Z-\tfrac s2Z^2$ con $Z$ estandarizada.

**Solución.** $\operatorname{Var}(Z-\tfrac s2Z^2)=1-s\,E[Z^3]+\tfrac{s^2}4(E[Z^4]-1)=1-s\gamma_3+\tfrac{s^2}4(\gamma_4-1)\ge0$ para todo $s$. Como polinomio en $s$, su discriminante es $\gamma_3^2-(\gamma_4-1)\le0$.

**Ejercicio 20.4** ★★☆. Demuestra que $E[M_N]\le\sqrt{2\ln N}$.

**Pista.** Usa la desigualdad de Jensen sobre $e^{tM_N}$.

**Solución.** Para $t>0$, $e^{tE[M_N]}\le E[e^{tM_N}]\le\sum_nE[e^{tZ_n}]=Ne^{t^2/2}$. Luego $E[M_N]\le\ln N/t+t/2$. El mínimo está en $t=\sqrt{2\ln N}$ y vale $\sqrt{2\ln N}$.

**Ejercicio 20.5** ★★☆. Recalcula el umbral y el DSR de la mesa si las 100 pruebas fueran equicorreladas con $\rho=0{,}5$ y $V=1/T$.

**Pista.** El umbral se multiplica por $\sqrt{1-\rho}$.

**Solución.** $\mathrm{SR}_0=0{,}07158\sqrt{0{,}5}=0{,}05061$ ($0{,}803$ anual) y $\mathrm{DSR}=\Phi((0{,}09449-0{,}05061)/0{,}02911)=0{,}934$. Sigue bajo 0,95.

**Ejercicio 20.6** ★☆☆. Con $h=20$ y embargo de 10, ¿cuántas observaciones pierde como mucho un bloque interior?

**Pista.** [Proposición 20.18](https://aaramirez.github.io/mate-riesgo-financiero/20-sobreajuste-en-el-backtesting.html#rf20-purga).

**Solución.** $2\cdot19+10=48$.

**Ejercicio 20.7** ★★☆. ¿Cuánto vale $E[\mathrm{PBO}]$ sin habilidad si $N$ es impar? ¿Por qué importa poco cuando $N$ es grande?

**Pista.** La mediana es un puesto entero.

**Solución.** $P(r\le(N+1)/2)=(N+1)/(2N)$, porque se cuenta la mediana. Tiende a $1/2$.

**Ejercicio 20.8** ★★★. Si las $m$ pruebas son independientes y todas las nulas ciertas, halla el nivel individual que da exactamente $\mathrm{FWER}=\alpha$ (Šidák) y compáralo con Bonferroni para $m=100$.

**Pista.** $\mathrm{FWER}=1-(1-u)^m$.

**Solución.** $u=1-(1-\alpha)^{1/m}=0{,}000513$ frente a $0{,}0005$ de Bonferroni. Por Bernoulli, $(1-\alpha/m)^m\ge1-\alpha$, así que Šidák nunca es más estricto; la ganancia es mínima.

## Con la IA

### Prompt para la IA: Audita mi búsqueda

```
Te voy a describir cómo busqué una estrategia: cuántas variantes probé, sobre qué datos, cómo elegí y cómo validé. Haz de revisor escéptico: estima el número efectivo de pruebas, dime dónde puede haber fugas de información y qué necesitas para calcular el deflated Sharpe. No des por buena ninguna cifra que no te haya dado.
```

### Prompt para la IA: Fugas, con otro ejemplo

```
Explícame la fuga por etiquetas solapadas con un ejemplo que no sea financiero (sensores o salud) y ayúdame a escribir en Python una validación con purga y embargo, probándola con datos puramente aleatorios.
```

## La idea clave

Buscar es probar muchas veces, y el mejor de muchos resultados es alto por construcción. El error del Sharpe depende de la cola; el máximo sin habilidad crece como $\sqrt{2\ln N}$; el DSR compara contra ese máximo; la PBO pregunta si la ganadora aguanta fuera; la purga y el embargo evitan que la prueba se cuele en el entrenamiento; Bonferroni, Holm y BH ajustan la vara. En Banco Ejemplo, un Sharpe de 1,5 que sería indiscutible solo deja de serlo cuando se sabe que hubo cien intentos.

*Un backtest es una prueba de hipótesis repetida muchas veces: sin corregir por el número de intentos y sin purgar las fugas, el mejor resultado es casi siempre suerte.*

## Pruébate

### Pruébate

- **¿Qué distingue este backtest del backtesting de un VaR?**
  Respuesta: Aquí la misma historia sirve para elegir y para evaluar; allí el modelo se fija antes.
- **¿Qué vale la varianza asintótica del Sharpe con rendimientos normales?**
  Respuesta: $1+\mathrm{SR}^2/2$.
- **¿Qué signo de asimetría ensancha el intervalo con Sharpe positivo?**
  Respuesta: La negativa.
- **¿Qué necesita el DSR además de los datos de la ganadora?**
  Respuesta: El número efectivo de pruebas y la varianza de sus Sharpe.
- **¿Qué PBO esperas si la elección no informa nada?**
  Respuesta: 0,5.
- **¿Qué quita la purga?**
  Respuesta: Las observaciones de entrenamiento cuya etiqueta comparte rendimientos con las de prueba.
- **¿Qué controla BH que no controla Bonferroni?**
  Respuesta: La proporción esperada de falsos descubrimientos.

## Para investigar

### Para investigar

*Estas preguntas no se responden en el capítulo: búscalas por tu cuenta.*

1. ¿Qué es el **sesgo de supervivencia** (*survivorship bias*) en una base de precios?
   Pista: busca «survivorship bias delisted stocks».
2. ¿Qué es el preregistro de una investigación y cómo se aplicaría a una mesa?
   Pista: busca «preregistration research».
3. ¿Cuál es la diferencia entre «White's reality check» y la prueba de habilidad predictiva superior (SPA, *superior predictive ability*) de Hansen?
   Pista: busca «superior predictive ability test».
4. ¿Qué costos de transacción y de impacto de mercado suele omitir un backtest?
   Pista: busca «market impact implementation shortfall».
5. ¿Qué es un **walk-forward** y qué pierde frente a CPCV?
   Pista: busca «walk-forward validation trading».

## Para saber más

### Para saber más

- [Lo: The Statistics of Sharpe Ratios](https://ideas.repec.org/a/taf/ufajxx/v58y2002i4p36-52.html) · el error estándar del Sharpe y la anualización
- [Bailey y López de Prado: The Sharpe Ratio Efficient Frontier](https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf) · el Sharpe probabilístico y la longitud mínima
- [Bailey y López de Prado: The Deflated Sharpe Ratio](https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf) · el umbral por número de pruebas
- [Bailey, Borwein, López de Prado y Zhu: Pseudo-mathematics and financial charlatanism](https://www.davidhbailey.com/dhbpapers/backtest-pseudo.pdf) · el backtest mínimo
- [Bailey y coautores: The Probability of Backtest Overfitting](https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf) · CSCV y la PBO
- [Harvey, Liu y Zhu: … and the Cross-Section of Expected Returns](https://ideas.repec.org/a/oup/rfinst/v29y2016i1p5-68..html) · el umbral de 3,0
- [scikit-learn: validación cruzada](https://scikit-learn.org/stable/modules/cross_validation.html) · KFold y divisiones para series de tiempo
- [SciPy: control de falsos descubrimientos](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.false_discovery_control.html) · Benjamini y Hochberg en Python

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

Con $Q=Ap^{-\eta}$, la derivada es $\pi'(p)=Ap^{-\eta-1}\bigl[(1-\eta)p+\eta c\bigr]$. Si $\eta>1$, el corchete es positivo antes de $p^*=\eta c/(\eta-1)$ y negativo después: es el único máximo. Si $\eta\le1$, el corchete es positivo para todo $p>0$, la ganancia crece siempre y no hay máximo.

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

**Demostración · [Proposición 21.5](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-elast-logit).** Como $\Lambda'=\Lambda(1-\Lambda)$, la regla de la cadena da $P'=-bP(1-P)$. Entonces $\varepsilon=rP'/P=-br(1-P)$. Para $r>0$, $br$ y $1-P(r)$ son positivos y crecientes, así que su producto crece; tiende a 0 en $r=0$ y a infinito cuando $r\to\infty$.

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

El integrando es $e^{-e}\exp\bigl(-e^{-e}S_j\bigr)$, con $S_j=\sum_ke^{-(V_j-V_k)}$ (el término $k=j$ es el 1 que aporta $f$). Con $t=e^{-e}$, $dt=-e^{-e}de$ y $P_j=\int_0^\infty e^{-tS_j}dt=1/S_j$, que es [(21.5)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-multi).

∎

Con dos opciones ($j=1$ y no tomarlo) se recupera el logit binario con $V_1=a-br$. Para la comparación, pon $V_j=4{,}2-0{,}30\,r_j$ y tres ofertas: Banco Ejemplo a 14 %, un competidor A a 13,5 % y un competidor B a 16 % (cifras supuestas). Quedan 26,9 %, 31,3 % y 14,8 %; sin crédito, 26,9 %.

**Proposición 21.7** (independencia de alternativas irrelevantes). En el logit multinomial, $P_j/P_k=e^{V_j-V_k}$ no depende de las demás ofertas. Si $V_j=a_j-br_j$, la elasticidad cruzada de $P_k$ respecto de la tasa de $j\ne k$ es $br_jP_j$, la **misma para todo** $k$.

**Demostración · [Proposición 21.7](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-iia).** El cociente sale de dividir [(21.5)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-multi) para $j$ y para $k$: el denominador se cancela. Para la elasticidad, $\ln P_k=V_k-\ln\sum_me^{V_m}$, y al derivar respecto de $r_j$ queda $\partial\ln P_k/\partial r_j=-e^{V_j}(-b)/\sum_me^{V_m}=bP_j$. Multiplicando por $r_j$ sale $br_jP_j$, que no depende de $k$.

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

**Demostración · [Teorema 21.8](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-sesgo).** Dado $r$, la suma $\gamma u+e$ es normal con media $\gamma\kappa(r-\mu)$ y varianza $1+\gamma^2\tau^2$. Entonces $P(y=1\mid r)$ es la probabilidad de que esa normal supere $-(\alpha-\beta r)$; al estandarizar queda [(21.6)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-sesgo).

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

**Demostración · [Proposición 21.9](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-instrumento).** $\operatorname{Cov}(z,y)=-\beta\operatorname{Cov}(z,r)+\operatorname{Cov}(z,w)$ y el último término es cero.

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

Como $1/(1-P)=1+e^{a-br}$, la condición es $b(r-r_0)=1+e^{a-br}$. Con $v=b(r-r_0)-1$, queda $v=e^{a-br_0-1-v}$, es decir, $ve^v=e^{a-br_0-1}$, de donde $v=W(e^{a-br_0-1})$.

∎

Es la regla del margen inverso escrita para el logit: $(r^*-r_0)/r^*=1/|\varepsilon(r^*)|$.

**Corolario 21.11** (cuánto del costo pasa al precio)

$$
\begin{gathered}\frac{dr^*}{dr_0}=1-P(r^*)\\ \in(0,1).\end{gathered}\tag{21.11}
$$

**Demostración · [Corolario 21.11](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-traslado).** Deriva $b(r^*-r_0)=1+e^{a-br^*}$ respecto de $r_0$: $b(r^{*\prime}-1)=-be^{a-br^*}r^{*\prime}$, de donde $r^{*\prime}=1/(1+e^{a-br^*})=1-P(r^*)$.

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

porque $\lambda_ig_i(x^*)=0$ y $g_i(x)\le0$.

∎

**Proposición 21.13** (el problema de precios es cóncavo en la aceptación). Con $q_i=P_i(r_i)$ como variable, el objetivo de [(21.12)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-cartera) es estrictamente cóncavo y las tres restricciones son lineales en $q$.

**Demostración · [Proposición 21.13](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-concava).** La tasa es $r_i(q)=(a_i-\ln\frac{q}{1-q})/b_i$. El término del cliente es $(1-\mathrm{PD}_i)\,q\,(r_i(q)-r_{0i})$. Derivando dos veces $q\,r_i(q)$ queda $-1/\bigl(b_iq(1-q)^2\bigr)<0$, y el resto es lineal. Las dos primeras restricciones son lineales en $q$; $r_i\le\bar r$ equivale a $q_i\ge P_i(\bar r)$.

∎

Por eso lo que cumple las condiciones es el óptimo global. Sean $\lambda$ el multiplicador del volumen y $\nu$ el de la pérdida. Reuniendo los términos del cliente $i$ en el lagrangiano,

$$
\begin{gathered}P_i\,(1-\mathrm{PD}_i)\,(r_i-\tilde r_{0i}),\\ \tilde r_{0i}=r_{0i}-\frac{\lambda-\nu\,(c_i-\bar c)}{1-\mathrm{PD}_i},\end{gathered}\tag{21.14}
$$

donde $\tilde r_{0i}$ es el **equilibrio ajustado**. Es el problema de un solo cliente con otra tasa de equilibrio: su solución es la de [(21.10)](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#eq:rf21-lambert) con ese valor, recortada a $\bar r$. La meta de volumen **abarata** a cada cliente en $\lambda/(1-\mathrm{PD}_i)$ puntos; el límite de pérdida encarece a los de pérdida mayor que $\bar c$ y abarata a los demás. Como el traslado es $1-P$, mayor en quien acepta poco, la tasa del cliente de más PD es la que más baja. Aquí $\lambda$ va en puntos: los 96 dólares de la tabla son $\lambda=0{,}96$.

**Proposición 21.14** (el multiplicador es el precio sombra). Sea $V^*(s)$ el máximo de $f$ con $g_i(x)\le s_i$, y supón que la solución $x(s)$ y los multiplicadores son derivables cerca de $s=0$ con el mismo conjunto activo. Entonces $\partial V^*/\partial s_i=\lambda_i$.

**Demostración · [Proposición 21.14](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-sombra).** $V^*(s)=f(x(s))$, así que $\partial V^*/\partial s_i=\nabla f^\top\partial x/\partial s_i=\sum_j\lambda_j\nabla g_j^\top\partial x/\partial s_i$. Para una activa, $g_j(x(s))=s_j$, de donde $\nabla g_j^\top\partial x/\partial s_i$ vale 1 si $j=i$ y 0 si no; las inactivas tienen $\lambda_j=0$.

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

**Demostración · [Teorema 21.15](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-sustituta).** Sea $h=E[G\mid Z]$, de modo que $\hat v=\alpha+\gamma h$ y $E[h]=g$. Como $h$ es función de $Z$, $E[hG]=E[h\,E[G\mid Z]]=E[h^2]$. Entonces $E[h\mid G=1]=E[h^2]/g$ y $E[h\mid G=0]=(g-E[h^2])/(1-g)$. La resta es $(E[h^2]-g^2)/\bigl(g(1-g)\bigr)=\operatorname{Var}h/\operatorname{Var}G$.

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

**Demostración · [Proposición 21.17](https://aaramirez.github.io/mate-riesgo-financiero/21-elasticidad-y-precios.html#rf21-renovacion).** Si $p_R-p_N<\delta<p_R^*-p_N^*$, entonces $p_R<p_R^*$ o $p_N>p_N^*$. Mover un poco ese precio hacia su óptimo sigue siendo factible y gana estrictamente: contradicción. Luego $p_R=p_N+\delta$. Si $p_N<p_N^*$, entonces $p_R<p_N^*+\delta<p_R^*$ y subir los dos a la vez gana en ambos términos; el caso $p_N>p_R^*-\delta$ es simétrico.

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
