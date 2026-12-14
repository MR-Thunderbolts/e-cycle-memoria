<!--CH resumen|00|Resumen|Abstract e introducción-->

## Resumen {#resumen}

En Chile, los residuos electrónicos de los hogares casi no llegan al circuito formal. En 2017, solo el 5,5 % de lo recolectado (313 de 5.677 toneladas) llegó por canales de entrega directa y puntos verdes, y el 94 % por convenios con empresas; el aporte de los hogares es una parte de ese 5,5 %. Además, apenas el 3,4 % de los RAEE generados se trató formalmente ([MMA, Fundación Chile y E2BIZ, 2019](#ref-mma2)). Además, el 94 % de la población se declara poco o nada informada sobre la Ley REP ([IPP UNAB, 2024](#ref-unab)).

e-cycle es una plataforma web que conecta a los hogares con los operadores que recolectan y valorizan residuos de aparatos eléctricos y electrónicos (RAEE). Su promesa combina clasificación, trazabilidad y educación. El proyecto se desarrolló con el Doble Diamante y un enfoque sistémico.

Hoy existe un MVP de la capa ciudadana publicado en Vercel, con un backend de prueba que registra entregas y retiros (los pasos del operador se simulan); muestra 11 puntos reales de recolección en cinco comunas del sur de la Región Metropolitana y mantiene de ejemplo solo los comercios del canje. Se evaluó con usuarios en dos ciclos —un focus group presencial con cerca de 15 estudiantes de INACAP y un test no moderado en Maze con 12 personas— y con una revisión experta de diseño de producto. Las capas de Gestión y Conductor existen como diseño en Figma y quedan como proyección: no hubo conversación con un operador, por lo que la tesis B2B se declara no validada.

<div class="stats">
  <div class="stat"><b>5,5 %</b><span>de lo recolectado en 2017 llegó por entrega directa y puntos verdes (proxy, no solo hogares)</span><small><a href="#ref-mma2">MMA, FCh y E2BIZ, 2019</a></small></div>
  <div class="stat"><b>94 %</b><span>se declara poco o nada informado sobre la Ley REP</span><small><a href="#ref-unab">IPP UNAB, 2024</a></small></div>
  <div class="stat"><b>91,7 %</b><span>completó la tarea de pedir un retiro en el test de Maze (11 de 12)</span><small>Evidencia propia, n = 12[^maze]</small></div>
</div>

<p class="todo">Pendiente: reescribir el resumen con la voz del autor al cerrar el capítulo 6.</p>

## Abstract {#abstract}

In Chile, household e-waste rarely reaches the formal system. In 2017, only 5.5% of the e-waste collected (313 of 5,677 tonnes) came through direct drop-off channels and green points, while 94% came from agreements with companies; households account for part of that 5.5%. Just 3.4% of the e-waste generated was formally treated (MMA, Fundación Chile & E2BIZ, 2019). In addition, 94% of the population reports knowing little or nothing about Chile's Extended Producer Responsibility law (IPP UNAB, 2024). e-cycle is a web platform that connects households with the operators that collect and recover waste electrical and electronic equipment (WEEE), built around classification, traceability and education. The citizen layer exists as a published MVP web app with a test backend that records drop-offs and pick-up requests (operator steps are simulated), tested with users in two cycles (an in-person focus group with about 15 students and an unmoderated Maze study with 12 participants) and reviewed by a senior product designer. The Management and Driver layers remain Figma designs; with no operator conversation, the B2B thesis is declared unvalidated.

## Introducción {#introduccion}

Esta Memoria documenta el desarrollo de e-cycle, Proyecto de Título del autor en la carrera de Diseño Digital Profesional de INACAP. El proyecto aborda un problema concreto: los aparatos eléctricos y electrónicos en desuso se quedan guardados en los hogares y casi no llegan al circuito formal de reciclaje y reutilización, justo cuando el DS 22/2025 fija metas de recolección que se exigirán desde mayo de 2028.

La idea nació en 2025 y se retomó en 2026. En el camino pasó de ser una aplicación pensada solo para el ciudadano a una plataforma para los operadores que recolectan y valorizan residuos electrónicos, con una capa ciudadana que es hoy la única construida en código.

El documento se organiza en ocho capítulos. El primero delimita el tema, el caso, el problema, los objetivos y la metodología. El segundo reúne los antecedentes normativos, el ecosistema de actores y el estado del arte, y el diagnóstico general resume las necesidades del ciudadano y los análisis FODA y PESTEL. El tercero presenta el marco teórico y el cuarto, los instrumentos de investigación y su análisis. El quinto desarrolla la propuesta de diseño, desde los objetivos hasta la evaluación con usuarios, el presupuesto y la gestión del proyecto. Los capítulos 6 a 8 recogen las conclusiones, la bibliografía y los anexos.

<!--CH c1|01|Delimitación de la investigación|Qué problema se estudia, dónde, con qué pregunta y con qué método.-->

## 1.1 Tema {#s1-1}

Gestión de los residuos de aparatos eléctricos y electrónicos (RAEE) de origen doméstico en la Región Metropolitana, en el marco de la [Ley 20.920](#ref-ley) (Ley REP) y del [Decreto Supremo N.º 22 de 2025](#ref-ds22).

La solución es una plataforma web de clasificación, trazabilidad y educación, planteada como software configurado para un operador piloto (Pañiwe es el operador objetivo, aún sin contacto) que además le facilita organizar su logística de retiro: agrupar solicitudes por sector, ordenar rutas y registrar cada aparato. e-cycle no es Sistema de Gestión (Art. 20 de la [Ley 20.920](#ref-ley)) ni opera una flota propia. Quien usa la capa ciudadana es el hogar que tiene aparatos en desuso.

**Quién paga es una hipótesis, no validada con operadores.** Se plantea un modelo híbrido: el operador piloto usa el software y el sistema de gestión (o el productor), que es a quien la ley obliga a financiar la gestión ([Fundación Chile y MMA, 2019](#ref-fch), p. 7) y que contrata a los operadores, pagaría por el dato trazado. El modelo es una proyección. <span class="chip c-pro">Proyección</span>

## 1.2 Caso de investigación {#s1-2}

**Caso (11/10/2026):** Pañiwe, un operador que recolecta y valoriza RAEE, en comunas del sur de Santiago. **Acotación (21/10/2026):** el caso se acota a **La Florida**, más la comunidad de **INACAP** como segundo grupo de usuarios, porque el autor no tenía contactos suficientes para trabajar en tres comunas.

**Por qué La Florida.** En la visita a terreno del 20/10/2026 se constató que el punto limpio cercano al domicilio del autor ya no estaba; según los vecinos, lo retiraron unas dos semanas antes y sin aviso. En la junta de vecinos se informó que los contenedores de RAEE reciben cualquier tipo de residuo.[^terreno] <span class="chip c-int">Relato de vecinos</span>

El 17/11/2026, Valeria Gutiérrez, de la Dirección de Medio Ambiente, Aseo, Ornato y Operaciones de la Municipalidad, confirmó ese problema: en los puntos fijos llegan otros desechos porque los vecinos ven un contenedor y creen que es para basura. La Municipalidad trabaja solo con Pañiwe para retirar RAEE.[^muni] <span class="chip c-ver">Entrevista aplicada</span>

## 1.3 Problema de investigación {#s1-3}

<!--LADDER-->

**Pregunta de investigación.** ¿Cómo puede una plataforma web de clasificación y trazabilidad facilitar que los RAEE de los hogares del sur de la Región Metropolitana ingresen al circuito formal de gestión y contribuyan al cumplimiento de las metas del DS 22?


## 1.4 Fundamentación de la oportunidad {#s1-4}

**Motivación.** El proyecto nace en 2025 como una idea del autor y se retoma en 2026 como Proyecto de Título. La motivación es también personal: la convicción de que la gestión responsable de los dispositivos electrónicos impacta en la relación entre las personas, la economía y el medioambiente.

<!--GAP-->

<!--FIGS-->

**Innovación.** En la información pública revisada (Reciclapp, ReBits y New Hope Ecotech) no se encontró una oferta que combine a la vez la clasificación por categoría legal del DS 22, la trazabilidad por aparato y una capa ciudadana. Es una lectura del autor, no una revisión sistemática. <span class="chip c-int">Interpretación del autor</span>

**Viabilidad.** *Legal:* e-cycle no puede ser Sistema de Gestión, porque el Art. 20 de la Ley 20.920 exige que los sistemas colectivos se integren exclusivamente por productores; se posiciona como software configurado para un operador piloto, sin flota propia. *Técnica:* existe un MVP de la capa ciudadana publicado y probado con usuarios. *Económica:* depende de validar quién paga (operador piloto o productor y su sistema de gestión) y a qué tarifa (ver 5.9); es una proyección no validada con operadores.

## 1.5 Objetivo general {#s1-5}

Diseñar una plataforma web de clasificación y trazabilidad de aparatos eléctricos y electrónicos en desuso que conecte a los hogares del sur de la Región Metropolitana con un operador de gestión de RAEE, para que esos aparatos dejen de hibernar en las casas y entren al circuito formal de reutilización y reciclaje.

## 1.6 Objetivos específicos {#s1-6}

1. **Identificar** las barreras y necesidades de los hogares del sur de la RM y del operador de gestión, mediante encuesta, entrevistas y análisis de antecedentes.
2. **Diseñar** el sistema en tres interfaces (ciudadano, conductor y panel del operador), con sus flujos de clasificación, retiro y trazabilidad por aparato.
3. **Evaluar** los prototipos con usuarios y con expertos, para verificar que el recorrido ciudadano se completa sin ayuda.

**Resultado del corte del 2 de noviembre (H1).** Hasta esa fecha no hubo conversación con un operador. Según el criterio fijado de antemano, la tesis B2B se declara **no validada**. Como este es un proyecto académico, el alcance no cambia: la capa ciudadana es la que se construye y evalúa, y Gestión y Conductor se mantienen como **proyección diseñada** en Figma. <span class="chip c-pro">Proyección</span>

**Actualización al 17 de noviembre.** El contacto directo de Pañiwe obtenido por la Municipalidad el 17/11 no tuvo respuesta.[^muni] No hubo conversación con ningún operador y no se hará más contacto con Pañiwe, MSUR ni TRAEE para esta entrega: la información disponible es la definitiva y la tesis B2B queda **no validada**.

## 1.7 Metodología de diseño {#s1-7}

El proyecto sigue el **Doble Diamante** con **enfoque sistémico**. El enfoque sistémico explica por qué el problema no se resuelve tocando un solo eslabón: hogares, operadores, sistema de gestión y productores dependen unos de otros.

<!--DIAMOND-->

<!--CH c2|02|Antecedentes generales|El marco legal que fija fechas, los actores del sistema y lo que ya existe.-->

## 2.1 Marco normativo chileno {#s2-1}

La [Ley 20.920](#ref-ley) obliga a los productores de productos prioritarios, entre ellos los aparatos eléctricos y electrónicos, a financiar y organizar la gestión de sus residuos. El [DS 22/2025](#ref-ds22) fija las metas de recolección y valorización: se publicó en el Diario Oficial el 07/05/2026 y sus metas se exigen desde el **07/05/2028**. La meta general sube del 3 % en el primer año al 45 % desde el décimo.

<!--TIMELINE-->

- **Art. 20 (Ley 20.920).** Los sistemas colectivos de gestión se integran exclusivamente por productores: e-cycle no puede ser uno.
- **Art. 29 (DS 22).** Los comercializadores de más de 400 m² deben convenir con un sistema de gestión una instalación de recepción de residuos, sin costo para el consumidor.
- **Art. 32 (DS 22).** Recolección domiciliaria por los GRANSIC, al menos dos veces al año: el horizonte hacia 2028.
- **Art. 36 (DS 22).** Los gestores deben inscribirse en la Ventanilla Única del RETC.

**Posición del proyecto.** e-cycle es un "sistema operativo de operadores": software de gestión y trazabilidad, configurado para un operador piloto, que además le facilita organizar su logística de retiro (la flota es del operador). La ventana 2026–2028 permite madurar el producto antes de que el cumplimiento del canal doméstico sea exigible. Según la Municipalidad de La Florida, Pañiwe participa en la mesa de trabajo del decreto y el orden entre actores llegará con el DS 22, porque hoy "no hay incentivo".[^muni] <span class="chip c-int">Según la entrevistada</span>

**Metas por categoría.** El DS 22 agrupa los AEE en tres categorías (aparatos de intercambio de temperatura, paneles fotovoltaicos y otros AEE) y deja las pilas como una categoría aparte (art. 4). Cada porcentaje es de recolección y valorización en conjunto y se calcula sobre el promedio de toneladas puestas en el mercado en los tres años anteriores; en los paneles, sobre la generación estimada de residuos (arts. 21 a 26, [DS 22](#ref-ds22)).

| Meta de recolección y valorización | Año 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 y más |
|---|---|---|---|---|---|---|---|---|---|---|
| General: pilas y AEE, salvo paneles (art. 21) | 3 % | 5 % | 8 % | 12 % | 16 % | 20 % | 24 % | 30 % | 37 % | 45 % |
| Intercambio de temperatura, adicional (art. 23) | — | — | 6 % | 9 % | 13 % | 17 % | 21 % | 25 % | 30 % | 30 % |
| Paneles fotovoltaicos (art. 25) | — | — | 10 % | 14 % | 18 % | 22 % | 28 % | 34 % | 42 % | 50 % |

Lo que declara la capa ciudadana (celulares, notebooks, cables y baterías) cae en «otros AEE» y pilas, que solo tienen la meta general. <span class="chip c-int">Lectura del autor</span>

## 2.2 Ecosistema y mapa de actores {#s2-2}

<!--ACTORS-->

Pañiwe es el único operador con que trabaja la Municipalidad de La Florida y el operador objetivo del proyecto. Entre febrero y julio de 2026 participó, junto a TRAEE y la asociación de municipios MSUR, en un piloto de recolección de RAEE y pilas en Santiago, La Florida y San Bernardo ([Oyarzún, 2026a](#ref-desc-traee)). Ese piloto es público; e-cycle no participó en él y no tuvo contacto con Pañiwe, que no respondió al contacto obtenido por la Municipalidad el 17/11: no hay alianza y no se hará más contacto para esta entrega. Midas Chile, valorizador de RAEE certificado bajo la norma R2 desde 2016 ([Oyarzún, 2026b](#ref-desc-midas)), y Chilenter, fundación vinculada al reciclaje electrónico ([Contenidos HN, 2018](#ref-chilenter)), están aguas abajo. TRAEE opera el primer sistema de gestión colectivo (GRANSIC) de RAEE y pilas, impulsado por la Cámara de Comercio de Santiago y la ASCC ([Oyarzún, 2026a](#ref-desc-traee)). Reciclapp ofrece retiros a domicilio en campañas puntuales ([Ducret, 2025](#ref-chocale)) y es referencia en el espacio ciudadano; ReSimple, sistema de gestión de envases, licita la recolección a terceros ([Fajardo, 2023](#ref-latercera)) y sirve de referencia de cómo fluye el financiamiento de la REP. Los recicladores de base son actores del sistema: la Ley 20.920 los define como quienes se dedican en forma directa y habitual a la recolección selectiva de residuos domiciliarios o asimilables e incluye su integración en la gestión ([Ley 20.920](#ref-ley)); el DS 22 exige que el plan de gestión incluya un plan de formalización de recicladores de base (art. 11 q) ([DS 22](#ref-ds22)), y para participar de la REP deben estar en el Registro Nacional de Recicladores de Base y certificar sus competencias con ChileValora ([MMA, 2026a](#ref-mma-rb)). e-cycle los considera parte del sistema y no competencia; derivarles aparatos sería una propuesta no validada con ellos.


<blockquote class="pull"><p>«¿Pero dónde llegan? ¿Qué se hace?»</p><footer>Maricel Oñate, Electrónica Circular, sobre la trazabilidad de los puntos de recepción · <a href="#ref-desc-traee">Oyarzún, 2026a</a></footer></blockquote>

## 2.3 Estado del arte {#s2-3}

Se revisaron casos y actores con información pública verificable, citados en cada afirmación ([Anexo A](#anexos)). Dejan dos lecciones:

1. **El hogar no es quien paga.** La Ley 20.920 obliga a los productores a organizar y financiar la gestión ([Fundación Chile y MMA, 2019](#ref-fch), p. 7), y la literatura sobre REP describe el mismo diseño: el productor financia mediante un sistema colectivo y el cumplimiento de todos los actores, incluidos los que recolectan, es un problema de diseño del sistema ([Khetriwal et al., 2009](#ref-khetriwal)); el ingreso de un software de trazabilidad tiene que venir del operador o del productor obligado. <span class="chip c-int">Interpretación del autor</span>
2. **El dinero de la REP baja desde el productor.** Los sistemas de gestión se financian con aportes de los productores y contratan operadores por licitación (ReSimple, [Fajardo, 2023](#ref-latercera)). El software de cumplimiento REP se ofrece a las empresas obligadas con suscripción anual (ReBits, [Llompart, 2023](#ref-rebits)); Rubicon, en Estados Unidos, cobra suscripción de software y opera con transportistas externos, sin activos propios ([Rosengren, 2021](#ref-rubicon)). Cómo cobraría e-cycle es una hipótesis por validar.

En el espacio ciudadano, Reciclapp resuelve la entrega con campañas de retiro ([Ducret, 2025](#ref-chocale)). Hasta donde alcanza la información pública revisada, no conecta lo que entrega el ciudadano con la información que el operador necesita para cumplir la REP. <span class="chip c-int">Interpretación del autor</span>

El caso más cercano es el piloto de 2026 de TRAEE, MSUR y Pañiwe en La Florida, Santiago y San Bernardo ([Oyarzún, 2026a](#ref-desc-traee)): muestra que en la comuna ya hay un sistema de gestión y un operador recolectando, y que quien contrata al operador es el sistema de gestión. e-cycle no participó.

**Tendencias.** Cuatro tendencias empujan hacia un software de trazabilidad: la obligación legal con fecha (DS 22, 2028), el canal de entrega directa y puntos verdes casi vacío (5,5 %, proxy), el software de cumplimiento que ya se ofrece al obligado (ReBits, [Llompart, 2023](#ref-rebits); New Hope Ecotech, [s. f.](#ref-newhope)) y los incentivos digitales al reciclaje ([Mugerwa et al., 2025](#ref-mugerwa)). Por eso el modelo se plantea como híbrido: el operador usa el software y el sistema de gestión o el productor pagaría por el dato trazado (hipótesis, no validada con operadores).

<!--CH dg|DG|Diagnóstico general|Necesidades del ciudadano y el estado del proyecto frente a su entorno.-->

## Necesidades del ciudadano {#dg-1}

| Necesidad | Prioridad | Cómo responde el MVP | Estado |
|---|---|---|---|
| Saber dónde llevar el aparato | Crítica | Mapa y lista de puntos, con la ficha de cada punto | Resuelta: 11 puntos reales en 5 comunas del sur |
| Un esfuerzo proporcional al objeto | Alta | Retiro a domicilio desde 5 kg | Probada: 91,7 % de éxito <span class="chip c-sup">Quién retira: supuesto</span> |
| Recibir algo a cambio | Alta | Beneficios y canje en comercios | Probada: 75 % de éxito, la tarea más débil |
| Ver que la acción tuvo efecto | Alta | Dato educativo al terminar el escaneo | Parcial: no hay seguimiento tras la entrega |
| No exponer datos personales | Crítica | Sin flujo de borrado seguro | Requerimiento futuro ([NIST SP 800-88](#ref-nist)) |

## FODA {#dg-2}

<!--FODA-->

## PESTEL {#dg-3}

| Dimensión | Análisis |
|---|---|
| Político-legal | Ley 20.920 y DS 22/2025, con metas exigibles desde el 07/05/2028 |
| Económico | El financiamiento de la REP recae en los productores; el software de cumplimiento se ofrece al obligado con suscripción anual ([Llompart, 2023](#ref-rebits)) |
| Social | El 94 % se declara poco o nada informado sobre la Ley REP |
| Tecnológico | Plataformas de trazabilidad para productores ya existen en el ecosistema ([New Hope Ecotech, s. f.](#ref-newhope); [Llompart, 2023](#ref-rebits)) |
| Ecológico | Solo el 3,4 % de los RAEE se trató formalmente en 2017 |
| Legal | e-cycle no puede ser Sistema de Gestión (Art. 20 de la Ley 20.920) |

<!--CH c3|03|Marco teórico|Las fuentes que explican el problema y respaldan las decisiones de diseño.-->

## 3.1 Magnitud del problema {#s3-1}

En 2022 el mundo generó 62 millones de toneladas de RAEE y solo el 22,3 % se recolectó y recicló formalmente ([ITU y UNITAR, 2024](#ref-gem)). En Chile, la generación se estimó en 9,6 kg por habitante en 2017, con una proyección de 13,9 kg en 2027 ([MMA, FCh y E2BIZ, 2019](#ref-mma1), resumen ejecutivo).

## 3.2 El canal de entrega directa y puntos verdes {#s3-2}

<blockquote class="pull"><p>«Entrega directa a plantas de pretratamiento: para el caso de industrias, comercio y comunidades»</p><footer>MMA, FCh y E2BIZ (2019), Informe N.º 2, p. 23 · <a href="#ref-mma2">ver referencia</a></footer></blockquote>

En 2017, de las 5.677 toneladas de RAEE recolectadas en Chile, 5.364 (94 %) llegaron por convenios con empresas gestoras y 313 (5,5 %) por los canales de entrega directa, puntos verdes y campañas ([MMA, FCh y E2BIZ, 2019](#ref-mma2), Cuadro 1, p. 10). El informe define la entrega directa como la de "industrias, comercio y comunidades" (p. 23), por lo que ese 5,5 % no mide solo a los hogares: es un proxy, y el aporte residencial es menor o igual a esa cifra. Apenas el 3,4 % de los RAEE generados recibió tratamiento formal (p. 10).

## 3.3 Responsabilidad Extendida del Productor {#s3-3}

La REP nace como un principio de política ambiental: extender la responsabilidad del fabricante a todo el ciclo de vida del producto, y en especial a su recuperación, reciclaje y disposición final después del consumo ([Lindhqvist, 2000](#ref-lindhqvist)). Chile la adopta con la [Ley 20.920](#ref-ley): los productores de aparatos eléctricos y electrónicos deben organizar y financiar la recolección y valorización por medio de sistemas de gestión, con metas que el [DS 22](#ref-ds22) hace exigibles desde 2028.

**Qué implica para el diseño.** Si la obligación y el costo recaen en el productor y en quien gestiona por él, el que paga no es el hogar. Por eso e-cycle no cobra al ciudadano y se plantea como software configurado para un operador piloto; si el pagador resulta ser el sistema de gestión o el productor, el producto no cambia, cambia el cliente. Además, como el Art. 20 de la ley exige que los sistemas colectivos se integren exclusivamente por productores, e-cycle solo puede ser proveedor tecnológico. <span class="chip c-int">Lectura del autor</span>

## 3.4 Comportamiento: por qué no se recicla {#s3-4}

La teoría del comportamiento planificado explica la intención de actuar a partir de tres factores: la actitud hacia la conducta, la presión social percibida y el control que la persona cree tener para realizarla ([Ajzen, 1991](#ref-ajzen)). Un metaanálisis de 37 muestras (18.410 personas) sobre reciclaje de RAEE encontró que la comodidad (ρ = 0,49) y las actitudes (ρ = 0,42) son los correlatos más fuertes de la intención de reciclar, y que la intención se asocia con la conducta (ρ = 0,42); son correlaciones con la intención, no mediciones de conducta ([Puzzo y Prati, 2024](#ref-puzzo1)). Un estudio posterior de los mismos autores analizó el efecto de los factores situacionales de comodidad en la conducta de reciclaje de RAEE ([Puzzo y Prati, 2025](#ref-puzzo2)).

<div class="stats">
  <div class="stat"><b>7 de 12</b><span>guardan su último aparato en un cajón</span><small>Encuesta exploratoria, 2025, no representativa; declarado, sin registro[^encuesta]</small></div>
  <div class="stat"><b>62,5 %</b><span>de quienes no reciclaron no supo dónde llevarlo (5 de 8)</span><small>Encuesta exploratoria, 2025, no representativa; declarado, sin registro</small></div>
  <div class="stat"><b>10 de 12</b><span>dejan de usar un aparato cada 2 o 3 años o casi nunca</span><small>Maze, nov. 2026, n = 12[^maze]</small></div>
</div>

La evidencia propia apunta en la misma dirección: el competidor real de e-cycle no es otro punto de reciclaje, sino la inercia de acumular. El 58,3 % guarda el aparato en un cajón y el 62,5 % de quienes no reciclaron no supo dónde llevarlo (encuesta exploratoria, n = 12, 2025; cifras declaradas por el autor, cuyo registro no se conservó). En Maze, 10 de 12 personas dejan de usar un aparato cada 2 o 3 años o casi nunca.

Fuera de Chile se observa lo mismo. En una encuesta a 181 jóvenes británicos, solo el 33,7 % de los teléfonos que tuvieron volvió al sistema y los que se guardan pasan más tiempo guardados (3 años) que en uso (1 año y 11 meses) ([Wilson et al., 2017](#ref-wilson)). En Polonia, la razón más frecuente para acumular es un posible uso futuro ([Nowakowski, 2019](#ref-nowakowski)). Son muestras de otros contextos: respaldan la barrera, no su magnitud en Chile.

**Qué implica para el diseño.** La barrera no parece ser la actitud, sino el control percibido: no saber dónde ni cómo. Por eso e-cycle invierte en encontrar el punto, saber qué recibe y pedir retiro, más que en convencer. <span class="chip c-int">Lectura del autor</span>

## 3.5 Incentivos {#s3-5}

[Shevchenko, Laitala y Danko (2019)](#ref-shevchenko) proponen un bono electrónico que compensa a los consumidores por los costos de transacción de entregar correctamente el aparato, y [Mugerwa, Chen, Kachule y Nakanwagi (2025)](#ref-mugerwa) diseñaron e implementaron una app móvil de recompensas para aumentar la participación en el reciclaje en ciudades en desarrollo. e-cycle mantiene beneficios y canje, pero eliminó la gamificación: la motivación medida está dividida (41,7 % ambiental, 33,3 % por recompensa) y en Maze el beneficio concreto fue el segundo motivo de uso.

## 3.6 Economía circular: reparar antes de reciclar {#s3-6}

[Potting, Hekkert, Worrell y Hanemaaijer (2017)](#ref-potting) ordenan las estrategias de circularidad en una escalera de diez niveles, de R0 a R9: mientras más arriba, más se conserva el valor del producto y menor es el impacto ambiental. Reciclar (R8) y recuperar energía (R9) están abajo; reutilizar, reparar y restaurar están por encima.

<!--NINER-->

**Qué implica para el diseño.** La recolección de e-cycle opera en R8, pero los beneficios se orientan a reparar (descuentos en servicio técnico, cables y cargadores) y el destino aguas abajo puede incluir la reutilización. Así, el producto empuja hacia los niveles altos sin dejar de cumplir la meta de recolección. <span class="chip c-sup">Hipótesis · comercios de ejemplo</span>

## 3.7 Confianza y trazabilidad {#s3-7}

En un análisis conjunto con 184 residentes en China, la confianza en el reciclador fue el atributo más importante para decidir reciclar residuos electrónicos (27,78 % de importancia) ([Wang, Wang y Chen, 2023](#ref-wang)). El contexto es distinto al chileno, pero coincide con lo observado aquí: en Maze, ver el impacto quedó último como motivo de uso, y aun así 6 de 10 respuestas abiertas piden saber qué pasó con el aparato después de entregarlo.

En una encuesta a 271 hogares de India que ya reciclan, la confianza y seguridad percibidas y el valor percibido predijeron la adopción de una app de reciclaje de RAEE, y la facilidad de uso no fue un predictor significativo ([Verma et al., 2025](#ref-verma)).

**Qué implica para el diseño.** La trazabilidad no se ofrece como un panel de impacto, sino como respuesta a una pregunta concreta: «¿qué pasó con mi aparato?». Es también el dato que el operador necesita para reportar sus metas. <span class="chip c-int">Lectura del autor</span>

## 3.8 Síntesis del marco teórico {#s3-8}

| Concepto | Fuente | Decisión de diseño |
|---|---|---|
| REP | Lindhqvist (2000); Ley 20.920 | No cobrar al hogar; ser proveedor tecnológico, no sistema de gestión; quién paga (operador o productor) es una hipótesis |
| Comportamiento planificado y comodidad | Ajzen (1991); Puzzo y Prati (2024, 2025) | Encontrar el punto, saber qué recibe y pedir retiro, antes que persuadir |
| Incentivos | Shevchenko et al. (2019); Mugerwa et al. (2025) | Beneficio directo y canje; sin gamificación |
| Escalera de circularidad | Potting et al. (2017) | Beneficios orientados a reparar; reutilización aguas abajo |
| Confianza | Wang et al. (2023) | Trazabilidad como respuesta a «¿qué pasó con mi aparato?» |

<!--CH c4|04|Marco metodológico|Qué instrumentos se aplicaron, a quién, y qué dijeron.-->

## 4.1 Instrumentos aplicados {#s4-1}

| Instrumento | Fecha | Participantes | Qué aportó | Registro |
|---|---|---|---|---|
| Encuesta exploratoria a ciudadanos | 21/09/2025 | 12 | Barreras y motivaciones del hogar | <span class="chip c-int">Registro no conservado</span> |
| Investigación documental y benchmark | Ago–dic 2026 | Fuentes públicas | Antecedentes y estado del arte | [Referencias](#s7) |
| Entrevista técnica a Daniel Muñoz <span class="chip c-sup">Simulada</span> | 15/09/2026 | Consultor técnico | Operación de retiro y trazabilidad. Simulada a partir del feedback que Daniel ya había dado al proyecto; no es una entrevista aplicada | Anexo C (PDF entregado) |
| Visita a terreno en La Florida | 20/10/2026 | Vecinos y junta de vecinos | Puntos retirados y contenedores mal usados | <span class="chip c-int">Registro no conservado</span> |
| Reunión con la Municipalidad de La Florida | 17/11/2026 | Valeria Gutiérrez | Cómo opera la recolección y contacto de Pañiwe | <span class="chip c-ver">Registro disponible (archivo del autor)</span> |
| Sesión presencial de navegación con Daniel Muñoz | Nov. 2026 | Consultor técnico | Observación del uso del MVP | <span class="chip c-int">Registro no conservado</span> (sin registro escrito) |
| Focus group sobre el MVP (ciclo 1) | 12/11/2026 | ~15 estudiantes INACAP | Fricciones del recorrido | <span class="chip c-ver">Registro disponible (archivo del autor)</span> |
| Revisión experta (Diego Guajardo) | Nov. 2026 | Aliado del proyecto | Ajustes de retiro y beneficios | <span class="chip c-int">Verbal, sin registro escrito</span> |
| Test no moderado en Maze (ciclo 2) | 23–24/11/2026 | 12 | Éxito, abandono y motivos de uso | [Reporte en Maze ↗](https://app.maze.co/report/e-cycle-Retiro-y-beneficios/xX_q6E2r_UXWw9OS7qy0dwz89ydK1-zR/intro){target=_blank} |

<aside class="reg"><span class="reg-l">Registros</span> «Registro disponible (archivo del autor)» indica que el autor conserva el registro; «registro no conservado» indica que no existe. El reporte de Maze está en el enlace de la tabla. Prototipo en Vercel: <a href="https://e-cycle-tau.vercel.app" target="_blank" rel="noopener">e-cycle-tau.vercel.app</a>. Diseño en <a href="https://www.figma.com/design/JZAtWuWnesyXYAVKl7o0G4/02-Producto?node-id=0-1" target="_blank" rel="noopener">Figma</a>. Las instancias presenciales no tienen registro fotográfico.</aside>

Los guiones de entrevista para operadores (Pañiwe, Midas, TRAEE y Reuse Chile) se diseñaron pero no se aplicaron: el contacto directo de Pañiwe obtenido el 17/11 no tuvo respuesta. Van en el [Anexo C](#anexos).

## 4.2 Análisis de datos {#s4-2}

**Encuesta exploratoria (2025, n = 12).** 7 de 12 guardan su último aparato en un cajón; 5 de 8 que no reciclaron no supieron dónde llevarlo; 4 de 8 mencionan distancia u horarios. Son cifras declaradas por el autor: el registro de la encuesta no se conservó.[^encuesta]

**Terreno y Municipalidad.** El problema del ciudadano es de acceso e información, y los puntos cambian sin aviso. La Municipalidad lo confirma: la difusión funciona en los eventos ("Recicla en tu sede", ferias), pero no en los puntos fijos, donde llegan otros desechos.[^terreno][^muni] Lo que Pañiwe no recibe, como los refrigeradores, queda sin derivación. Valeria no pidió ni sugirió una capa tecnológica: su criterio para elegir operador es la confiabilidad logística. <span class="chip c-int">Lectura del autor</span>

**Ciclos de testeo.** Ver resultados en [5.8](#s5-8).

**Limitaciones.** Muestras pequeñas y por conveniencia; ninguna entrevista aplicada a un operador; el MVP no tiene datos de uso real.

## 4.3 Protoarquetipos de usuario {#s4-3}

Cuatro perfiles de trabajo armados solo con datos que ya están en esta Memoria. No son personas validadas ni tienen nombre, edad ni ocupación inventados: describen un comportamiento. <span class="chip c-int">Protoarquetipo, no persona validada</span>

<div class="arqs">
<article class="arq"><h4>El del cajón</h4><dl><dt>Hace hoy</dt><dd>Guarda el aparato y no sabe dónde llevarlo.</dd><dt>Evidencia</dt><dd>Encuesta exploratoria (n = 12, declarada, sin registro)[^encuesta]: 7 de 12 lo guardan en un cajón; 5 de 8 que no reciclaron no supieron dónde llevarlo; 4 de 8 mencionan distancia u horarios.</dd><dt>e-cycle responde</dt><dd>Explorar: mapa y lista de puntos con la ficha de cada punto.</dd></dl></article>
<article class="arq"><h4>El que espera que se lo retiren</h4><dl><dt>Hace hoy</dt><dd>Deja de usar un aparato cada 2 o 3 años o casi nunca y quiere un esfuerzo proporcional.</dd><dt>Evidencia</dt><dd>Maze (n = 12)[^maze]: 10 de 12 descartan cada 2 o 3 años o casi nunca; «que lo retiren en mi casa» lidera el ranking (2,0); 6 de 10 respuestas abiertas piden saber qué pasó con el aparato.</dd><dt>e-cycle responde</dt><dd>Retiro desde 5 kg (91,7 % completó la tarea); el seguimiento posterior es solo diseño.</dd></dl></article>
<article class="arq"><h4>El vecino del punto fijo</h4><dl><dt>Hace hoy</dt><dd>Ve un contenedor y cree que es para basura; los puntos cambian sin aviso.</dd><dt>Evidencia</dt><dd>Visita a terreno del 20/10[^terreno] y reunión con la Municipalidad del 17/11[^muni]: llegan otros desechos a los puntos fijos y la difusión funciona en eventos, no en puntos fijos.</dd><dt>e-cycle responde</dt><dd>Pre-clasificación por categoría.</dd></dl></article>
<article class="arq hyp"><h4>El operador que prioriza la confiabilidad logística</h4><dl><dt>Hace hoy</dt><dd>Elige por confiabilidad logística, según el criterio que declaró la Municipalidad.</dd><dt>Evidencia</dt><dd>Una sola fuente indirecta. No hubo entrevista con ningún operador.</dd><dt>e-cycle responde</dt><dd>Capa Gestión, solo en Figma.</dd></dl><span class="chip c-sup">Hipótesis B2B · sin validar</span></article>
</div>

<!--CH c5|05|Propuesta de diseño|Del objetivo de diseño al prototipo: qué se construyó, cómo se probó y qué cambió.-->

## 5.1 Objetivos de diseño {#s5-1}

| Interfaz | Requerimiento | Objetivo de diseño |
|---|---|---|
| Ciudadano | Búsqueda de puntos | Encontrar un punto que reciba su aparato sin ayuda |
| Ciudadano | Clasificación funcional | Declarar el aparato en la categoría correcta |
| Ciudadano | Retiro a domicilio | Pedir un retiro sabiendo antes de avanzar si alcanza el mínimo |
| Ciudadano | Trazabilidad visible | Entender qué pasa con el aparato después de entregarlo |
| Conductor | Ruta y agendamiento por sector | <span class="chip c-pro">Proyección</span> |
| Operador | Segunda clasificación y reportes REP | <span class="chip c-pro">Proyección</span> |

## 5.2 Referentes de diseño {#s5-2}

Los referentes de diseño no vienen del reciclaje, sino de productos que ya resolvieron bien las mismas tareas:

<!--REFS-->


## 5.3 Propuesta de valor {#s5-3}

<div class="vp">
<div><span class="eyebrow">Clasificar</span><p>Que cada aparato llegue al destino correcto.</p><small>Hoy: pre-clasificación por categoría al declarar.</small></div>
<div><span class="eyebrow">Trazar</span><p>Que la persona sepa qué pasó con lo que entregó.</p><small>Hoy: un backend de prueba registra la declaración y la entrega con un código; los pasos siguientes se simulan.</small></div>
<div><span class="eyebrow">Educar</span><p>Que entienda qué se puede reciclar y por qué.</p><small>Hoy: un dato educativo al terminar el escaneo.</small></div>
</div>

| Segmento | Propuesta | Evidencia |
|---|---|---|
| Operador piloto (usa el software; podría pagar) | Información por aparato y categoría para operar y cumplir metas, y herramientas para organizar su logística de retiro (agrupar por sector, rutas); el camión es suyo | <span class="chip c-sup">Supuesto</span> sin conversación con un operador |
| Sistema de gestión o productor (podría pagar el dato trazado) | Trazabilidad por aparato para reportar metas, un tipo de producto que ya se ofrece a los obligados ([New Hope Ecotech, s. f.](#ref-newhope)) | <span class="chip c-sup">Supuesto</span> sin conversación con un productor |
| Ciudadano (usa) | Saber dónde y qué entregar, pedir retiro y recibir un beneficio | Dos ciclos de testeo |

**Pertinencia.** Responde al problema real (el aparato se guarda por inercia y el retiro a domicilio fue el motivo de uso n.º 1); llena un vacío del estado del arte (en la información pública revisada, ninguna oferta devuelve al ciudadano el destino del aparato, y 6 de 10 lo piden); y va con la tendencia que paga (la REP exige metas desde 2028 y el costo recae en el productor, no en el hogar).

## 5.3.1 Cómo funciona la solución {#s5-3-1}

**Visión.** e-cycle es un software configurado para un operador piloto de RAEE, no un servicio de recolección: la capa ciudadana ayuda al hogar a declarar y entregar sus aparatos, y las capas de gestión y de conductor, hoy solo diseñadas, ayudarían al operador a organizar sus retiros y a registrar cada aparato. e-cycle no es sistema de gestión, porque el Art. 20 de la [Ley 20.920](#ref-ley) reserva esa figura a los productores, y no opera flota propia: el camión y el personal son del operador. Quién pagaría por el software es una hipótesis híbrida no validada con operadores: el operador usaría el software y el sistema de gestión o el productor, a quien la ley obliga a financiar la gestión ([Fundación Chile y MMA, 2019](#ref-fch), p. 7), pagaría por el dato trazado. <span class="chip c-pro">Proyección</span>

**Cómo leer esta sección.** Cada función lleva un rótulo: <span class="chip c-ver">Existe hoy</span> es lo que hace el prototipo publicado; <span class="chip c-sup">Propuesto · no implementado</span> es lo diseñado o planteado que no se programó; <span class="chip c-pro">Proyección · tesis B2B no validada</span> depende de que un operador o un productor adopte el software, algo que no se ha conversado con ninguno.

### Las tres capas

**Capa Ciudadano.** <span class="chip c-ver">Existe hoy</span> Es una web app progresiva; la interfaz corre en el navegador y, desde diciembre de 2026, registra entregas y solicitudes en un backend de prueba ([5.3.2](#s5-3-2)). Tiene cuatro destinos. *Explorar* muestra un mapa y una lista de puntos de recolección, con buscador por comuna o dirección; los puntos corresponden a lugares reales de La Florida, Puente Alto, La Cisterna, El Bosque y San Bernardo, mientras las distancias, las posiciones en el mapa y los comercios del canje son datos de ejemplo. *Retiro* guía en cuatro pasos (qué, dónde, cuándo y revisión) una solicitud de retiro a domicilio, muestra el peso estimado y el avance hacia los 5 kg que lo hacen gratuito, y señala cuánta carga lleva el sector. La solicitud queda registrada en el backend de prueba, que también calcula la carga del sector con las solicitudes pendientes, pero no hay operador que reciba el pedido: el retiro sigue siendo una propuesta. *Escanear*, solo en celular, simula la lectura del QR de un punto (el QR no se interpreta y el prototipo usa siempre el mismo punto), pide declarar cuántos aparatos de cada categoría se entregan (celulares, baterías, notebooks, cables), registra la entrega en el backend de prueba con un código de seguimiento, simula una verificación y suma puntos, con un dato educativo sobre el material de mayor puntaje. *Beneficios* muestra el saldo, los premios canjeables, un código de canje generado en el propio navegador y un historial; los comercios son ejemplos. La cuenta es opcional, se crea con teléfono y código SMS (en el prototipo el código es fijo y existe una cuenta demostrativa) y, sin cuenta, los puntos se guardan 30 días en el navegador.

**Capa Gestión.** <span class="chip c-pro">Proyección · tesis B2B no validada</span> Es el panel que usaría el operador piloto, en escritorio y en una tablet del centro de acopio. Existe como diseño en Figma, sin código ni prueba con un operador: recibe los avisos de entrega y las solicitudes de retiro, registra en recepción el peso y una segunda clasificación (la que podría corregir lo que el ciudadano declaró), agrupa lo recibido en lotes, sigue cada lote hasta el valorizador y emite el reporte que el sistema de gestión necesita para las metas del [DS 22](#ref-ds22). Sus pantallas están en [5.3.2](#s5-3-2).

**Capa Conductor.** <span class="chip c-pro">Proyección · tesis B2B no validada</span> Es la app de quien conduce el camión del operador. También existe solo como diseño: ruta del día por sector, confirmación de cada retiro con peso y foto, y motivos tipificados cuando no se pudo retirar. Es la fuente del dato de retiro que alimentaría a Gestión ([5.3.2](#s5-3-2)).

<!--B2B-->

### Recorrido de un aparato, de punta a punta

<!--FLOW-->

Los siete pasos son los mismos que registra el backend de prueba ([5.3.2](#s5-3-2)). Los dos primeros ocurren en la capa ciudadana y quedan registrados de verdad; del tercero en adelante no hay operador que los ejecute, así que solo se simulan en la [consola de trazabilidad](https://e-cycle-tau.vercel.app/trazabilidad.html).

1. **Declarar.** <span class="chip c-ver">Existe hoy · backend de prueba</span> La persona indica qué aparato entrega, en una categoría y una cantidad, en Escanear o en el paso «qué» de Retiro. Esa categoría es la única clasificación del prototipo, una pre-clasificación simple: sirve para que el aparato vaya al destino que el punto acepta y evita mezclar residuos, el problema que describió la Municipalidad en los puntos fijos. Al terminar el escaneo se muestra un dato educativo. No hay reconocimiento del aparato ni validación del contenido. Una clasificación asistida, en la que un modelo de IA (por ejemplo, Claude Haiku) identifique el aparato desde una foto y sugiera su destino, es una **hipótesis futura sin prototipo ni prueba**, y no forma parte de lo que hoy hace e-cycle. <span class="chip c-sup">Hipótesis · no implementado</span>
2. **Entregar o pedir retiro.** <span class="chip c-ver">Existe hoy · backend de prueba</span> La entrega en un punto y la solicitud de retiro quedan registradas con un código de seguimiento (EC-XXXXXX), y el punto rechaza las categorías que no recibe. Nadie recibe todavía esos registros: el retiro a domicilio es una propuesta, y que el pedido llegue a un operador real y que la entrega se confirme queda por implementar. <span class="chip c-sup">Retiro: propuesta</span>
3. **Retirar.** El conductor del operador retira lo entregado en el punto o lo solicitado en el sector, con peso aproximado y foto. Hoy solo se simula. <span class="chip c-sup">Propuesto · no implementado</span>
4. **Recibir y pesar.** El operador pesa, revisa y registra cada aparato en recepción, y corrige la categoría si hace falta (la segunda clasificación). Hoy solo se simula. <span class="chip c-pro">Proyección · tesis B2B no validada</span>
5. **Armar lote.** Lo recibido se agrupa por categoría y peso en lotes con identificador, lo que mantiene el vínculo entre el aparato, el punto de entrega y el lote. Hoy solo se simula. <span class="chip c-pro">Proyección · tesis B2B no validada</span>
6. **Valorizador.** El lote pasa a una planta de valorización, como las que operan aguas abajo en el ecosistema (por ejemplo, [Midas Chile](#ref-desc-midas)). Es otro actor y está fuera del software; e-cycle solo registraría la entrega, que hoy se simula.
7. **Reporte REP.** Con los registros de lotes se arma la información que el sistema de gestión o el productor presentaría para acreditar el cumplimiento. El backend de prueba ya suma kilos por categoría, pero sobre pasos simulados. <span class="chip c-pro">Proyección · tesis B2B no validada</span>

## 5.3.2 El sistema completo: e-cycle como paquete {#s5-3-2}

e-cycle no es solo la app del ciudadano: es un paquete de tres capas que comparten un mismo registro por aparato. La capa ciudadana existe y se probó con usuarios; las capas del operador están diseñadas en Figma; y un backend de prueba ya implementa el registro que las uniría, con los pasos del operador simulados. Esta sección muestra cómo funcionaría el sistema completo para que el alcance de la propuesta se vea entero, sin presentarlo como construido ni validado. <span class="chip c-pro">Proyección · tesis B2B no validada</span>

### Gestión y Conductor, pantalla por pantalla

Las dos capas del operador tienen 13 pantallas en Figma (6 de Gestión y 7 de Conductor), hechas con el mismo sistema de diseño que la capa ciudadana. Responden a dos contextos distintos: Gestión es trabajo de escritorio y de bodega, con tablas, metas y una tablet junto a la báscula; Conductor es trabajo en la calle, con una mano, a pleno sol y a veces sin señal, por eso tiene modo de alto contraste, botones grandes, confirmación manteniendo presionado y una cola de envíos pendientes.

<!--SCREENS-->

### Arquitectura propuesta

Los tres clientes hablarían con una sola API. Cada vez que algo le pasa a un aparato o a un lote (se declara, se retira, se pesa, se agrupa, se entrega) la API escribe un evento, y de esos eventos salen la trazabilidad, el saldo de puntos del ciudadano y el reporte REP. Por eso el registro de eventos es la pieza central: no se edita, solo se agrega, y así cada cifra del reporte puede rastrearse hasta su origen. <span class="chip c-sup">Propuesto · versión de prueba parcial</span> El registro de eventos, la base de datos y los módulos de declaraciones y retiros ya existen en el backend de prueba; el resto de la API sigue siendo propuesta.

<!--SYSARQ-->

**Stack sugerido.** <span class="chip c-sup">Propuesto · en parte probado</span> Mantener TypeScript en todo el sistema, que es el lenguaje de la capa ciudadana; una base de datos relacional (PostgreSQL) con una tabla de eventos; almacenamiento de archivos para fotos y certificados; y un proveedor de SMS para el código de acceso. Gestión y Conductor reutilizarían el sistema de diseño de la capa ciudadana. Es una opción razonable para un equipo pequeño, no una decisión técnica validada; el backend de prueba ya usa PostgreSQL con una tabla de eventos.

**Backend de prueba.** <span class="chip c-ver">Existe hoy · prueba técnica</span> En diciembre de 2026 se construyó una versión mínima de esta arquitectura en Supabase (PostgreSQL administrado), para comprobar que el principio funciona y no solo se dibuja. Tiene el catálogo (las cuatro categorías del punto con su destino y su dato educativo, los 11 puntos reales del prototipo y lo que acepta cada uno), las declaraciones con un código de seguimiento, las solicitudes de retiro con la carga del sector, los lotes, las recepciones y una tabla de eventos que **solo se agrega**: una regla de la base de datos impide editar o borrar un evento. Cada promesa queda en un lugar concreto: *clasificar* es la regla que rechaza lo que el punto no recibe y la segunda clasificación en recepción; *trazar* es la tabla de eventos y la consulta que arma la historia de un código; *educar* es el destino y el dato que la entrega devuelve al terminar. Los pasos 1 y 2 se registran de verdad desde la capa ciudadana; los pasos 3 a 7 no tienen quien los ejecute, así que una función los **simula** y marca cada evento simulado. La [consola de trazabilidad](https://e-cycle-tau.vercel.app/trazabilidad.html) permite entregar un aparato y seguir su recorrido. <span class="chip c-pro">Pasos 3 a 7 simulados</span>

Lo que este backend no demuestra: no ha tenido usuarios reales, no envía SMS (usa un identificador anónimo del navegador), no está conectado a ningún operador y el reporte suma kilos de pasos simulados. Comprueba que el modelo de datos y la trazabilidad por eventos funcionan, no que alguien los use o los pague.

### Qué queda registrado en cada paso

<!--TRACE-->

El valor del dato trazado es la hipótesis central del modelo. La Ley 20.920 pone en el productor la obligación de organizar y financiar la gestión, y el sistema de gestión colectivo contrata a los operadores ([Fajardo, 2023](#ref-latercera)); ese sistema necesita información para reportar metas, y ya existen ofertas de software de cumplimiento para las empresas obligadas ([Llompart, 2023](#ref-rebits); [New Hope Ecotech, s. f.](#ref-newhope)). Un registro por aparato desde el hogar hasta el valorizador podría ser un insumo de ese reporte, pero no se ha comprobado que un sistema de gestión o un productor lo necesite ni que lo pague. <span class="chip c-int">Interpretación del autor</span>

### Modelo de datos básico

<!--DMODEL-->

La Persona es opcional: el recorrido funciona sin cuenta y la trazabilidad se apoya en la declaración, la recepción y el lote, no en la identidad de quien entregó. Qué datos personales se guardan, por cuánto tiempo y con qué consentimiento queda por definir.

### Cómo ayudaría al operador a organizar su logística

El software no transporta nada: ordena la información para que el operador decida. Se propone que reúna las solicitudes de retiro por sector, muestre cuántos kilos acumula cada sector frente a la capacidad del camión (hoy el prototipo ya muestra esa barra al ciudadano, con un valor de ejemplo), sugiera rutas para el día, entregue a cada conductor su lista y registre la confirmación. Con ello, el operador controla cuándo sale el camión, con qué carga y por qué ruta, y e-cycle no necesita camiones, conductores ni autorización de transporte propia. El patrón de un software que coordina transportistas externos sin tener activos propios existe en otros mercados ([Rubicon, en Rosengren, 2021](#ref-rubicon)). <span class="chip c-sup">Propuesto · no implementado</span> Que esta ayuda ahorre trabajo al operador es un supuesto: no se conoce cómo agrupa hoy sus pedidos ni cuánto le cuesta hacerlo.

### Límites y qué falta validar

- **Alcance del prototipo.** Hay un backend de prueba que registra los pasos 1 y 2 y simula el resto, pero no hay conexión con un operador ni datos de uso real; Gestión y Conductor siguen siendo diseño. El código SMS, la cuenta, los premios, los comercios y la carga del sector son de ejemplo, y el QR del punto es simulado. Lo evaluado con usuarios fue la capa ciudadana, en dos ciclos ([5.8](#s5-8)).
- **Clasificación.** Solo existe la categoría declarada por la persona, que puede equivocarse. La clasificación asistida con IA es una hipótesis: faltaría definir qué modelo, con qué datos, con qué exactitud y qué ocurre cuando el modelo duda.
- **Operador.** No hubo conversación con Pañiwe ni con otro operador; el contacto obtenido por la Municipalidad el 17/11[^muni] no tuvo respuesta. Falta saber cómo agrupa hoy sus retiros, qué registra, si querría cambiar su forma de operar y si pagaría.
- **Pagador.** El modelo híbrido (operador que usa y sistema de gestión o productor que pagaría) no se ha probado con ninguno de los dos. Los precios y la forma de cobro son hipótesis sin cifra.
- **Trazabilidad real.** El seguimiento hasta el valorizador y el reporte REP dependen de que el operador registre, y de acuerdos con el valorizador y el sistema de gestión que hoy no existen.
- **Datos personales.** Un registro por aparato asociado a una persona exige definir qué se guarda, por cuánto tiempo y con qué consentimiento; no está resuelto en el prototipo.
- **Backend.** El backend de prueba corre en el plan gratuito de Supabase, sin autenticación real ni almacenamiento de fotos. No se ha contrastado con un desarrollador de backend ni con la operación real; el volumen de datos, el costo de operación y quién lo mantendría están por estimar.

## 5.4 Escalabilidad y sostenibilidad {#s5-4}

<div class="cards4">
<div><h4>Retiro colectivo por sector</h4><p>El camión del operador sale cuando el sector completa el peso mínimo (5 kg por solicitud): menos viajes por kilo recolectado. e-cycle no opera flota propia.</p><span class="chip c-sup">Por validar con el operador</span></div>
<div><h4>Web app sin tienda de apps</h4><p>Quienes respondieron dejan de usar un aparato cada 2 o 3 años o casi nunca: no se justifica una app instalada todo el año.</p><span class="chip c-ver">10 de 12 en Maze</span></div>
<div><h4>Reparar antes de reciclar</h4><p>Los beneficios son descuentos en reparación de celulares, cables o cargadores: alargan la vida útil antes del reciclaje. Servicios técnicos y tiendas podrían ser además puntos de recolección: los «embajadores e-cycle». El sello SEC certifica productos, no talleres (<a href="#ref-sec">SEC, s. f.</a>): como criterio propuesto, los comercios del canje que vendan cargadores o cables deberían exhibir productos con sello SEC. Un diagnóstico de CONADECUS no encontró información primaria sobre servicios de reparación de Santiago (<a href="#ref-conadecus">CONADECUS, 2024</a>), así que e-cycle tendría que definir sus propios criterios.</p><span class="chip c-sup">Hipótesis · comercios de ejemplo</span></div>
<div><h4>Que llegue al destino correcto</h4><p>La pre-clasificación por categoría evita mezclar residuos, el problema que la Municipalidad describe en los puntos fijos.</p><span class="chip c-ver">Terreno y Municipalidad</span></div>
</div>

**Escalabilidad.** El modelo escala por operador, no por usuario: cada operador que adopta el software (hoy, un operador piloto) suma sus puntos, campañas y comunas, y la capa ciudadana se replica sin costo marginal relevante. El horizonte es la recolección domiciliaria del Art. 32 hacia 2028. El piloto de 2026 de TRAEE, MSUR y Pañiwe en La Florida ([Oyarzún, 2026a](#ref-desc-traee)) indica que el sistema de gestión y el operador ya operan en la comuna del caso; una eventual entrada de e-cycle pasaría por ellos, sin contacto hasta hoy. <span class="chip c-pro">Proyección</span>

**Propuesta futura · no aplicada ni evaluada.** Como complemento educativo fuera de la plataforma, se diseñó una propuesta de campaña barrial para reducir la brecha de información sobre qué es un RAEE, dónde dejarlo y qué pasa después: el vecino no sabe qué es ni dónde dejarlo (encuesta exploratoria, n = 12, no representativa) y la confianza en el destino de lo entregado es baja en el reciclaje en general. La propuesta tiene tres piezas base: un afiche para sedes vecinales con la dirección escrita del punto más cercano y un QR al mapa (el QR no es la única vía de acceso), una guía «Sí va / No va» para el contenedor y un carrusel de cinco láminas para redes. Su lema de trabajo es «Sácalo del cajón, despeja tu casa». La propuesta no promete retiro a domicilio, rotula como proyección cualquier mención al destino de los aparatos y no se ejecutó ni se midió; si se aplicara, se mediría con QR parametrizados por punto físico y con una revisión de la pureza del material en los puntos. No forma parte de lo entregado ni de lo evaluado con usuarios.

**Línea futura · no propuesta ni evaluada.** El canje de puntos en servicios técnicos (formales o informales, con productos certificados por la SEC) queda como una línea futura de beneficios. No forma parte de la solución actual ni se probó con usuarios: hoy el canje funciona con comercios de ejemplo.

<!--SIM-->

## 5.5 Conceptualización {#s5-5}

**Tres canales, un mismo recorrido.** El hogar busca y pide retiro en la web app; en el punto físico escanea el QR del contenedor y entrega; en el comercio adherido muestra su código y canjea. La cuenta se crea al final, con teléfono y SMS.

<!--USERFLOW-->

**Mapa de navegación.** Cuatro destinos en la barra inferior, cada uno con una sola tarea; la cuenta no es un destino, aparece cuando hace falta.

<!--NAVMAP-->

## 5.6 Desarrollo formal {#s5-6}

**Antes del pivote (2025).** La primera versión de e-cycle nació en un ramo de 2025, junto con la encuesta exploratoria (21/09/2025), como una app ciudadana para encontrar dónde reciclar y ganar recompensas. Se trabajó en el orden clásico: bocetos a mano, wireframes en gris en Figma y, después, un prototipo en código. Estos registros se conservan y se muestran tal cual.

<!--PREPIVOT-->

**Versión previa (descartada con el pivote de septiembre de 2026).** Apostaba por la gamificación: niveles, multiplicadores, misiones e insignias. El código se reemplazó el 13/10/2026. Para entonces ya existía parte del sistema de diseño, y eso hizo fácil seguir iterando directamente en código y en Figma. En la evaluación 2 de Diseño de Experiencia la recompensa del escaneo no se entendía; se simplificó a un beneficio directo y un dato educativo. En Maze, 1 de 12 pidió misiones y ligas: no se aplica, con fundamento.

**Sistema visual compartido.** Un paso, una decisión: cada pantalla pide una sola decisión con su dato clave a la vista. Plus Jakarta Sans e íconos Material Symbols Rounded; modos claro, oscuro y alto contraste; áreas táctiles de 44 × 44.

**Antes y después.** Cinco pantallas de la capa ciudadana, de la versión con gamificación a la publicada hoy. El flujo base (mapa, declarar, cerrar, canjear) sobrevivió al pivote; lo que cambió es qué se premia y qué se explica.

<!--ANTESDESPUES-->

## 5.7 Prototipo y ficha técnica {#s5-7}

<!--PROTO-->

| Ficha técnica | |
|---|---|
| Plataforma | Web app progresiva (PWA), sin tienda de apps; móvil primero y adaptada a escritorio |
| Stack | React 19 · TypeScript · Vite · Framer Motion 11 |
| Despliegue | Vercel · [e-cycle-tau.vercel.app](https://e-cycle-tau.vercel.app) |
| Destinos | Explorar (mapa y lista de puntos) · Retiro (4 pasos, gratis desde 5 kg) · Escanear (QR simulado) · Beneficios (saldo, canje e historial) |
| Cuenta | Opcional, con teléfono y código SMS; sin cuenta, los puntos se guardan 30 días en el navegador |
| Datos | 11 puntos reales de recolección en La Florida, Puente Alto, La Cisterna, El Bosque y San Bernardo. Los comercios del canje siguen siendo de ejemplo |
| Accesibilidad | Áreas táctiles de 44 × 44, respeta "reducir movimiento", textos en español de Chile |
| Diseño | Figma «E-Cycle V2.1» · Design System v2 · [archivo de diseño en Figma](https://www.figma.com/design/JZAtWuWnesyXYAVKl7o0G4/02-Producto?node-id=0-1) |

## 5.8 Evaluación del proyecto {#s5-8}

La capa ciudadana se evaluó en dos ciclos con método y muestra distintos, con una revisión experta entre ellos.

<!--CYCLES-->

**Revisión experta.** Diego Guajardo (Senior Product Designer, LATAM Airlines; líder de Friends of Figma Chile) sugirió mostrar el peso estimado siempre, los beneficios desde el inicio, guardar la dirección y sopesar el impacto frente a la baja frecuencia de uso. Tres de sus cuatro sugerencias se aplicaron y se midieron en el ciclo 2.[^guajardo]

<!--RESULTS-->

[Ver el reporte completo en Maze ↗](https://app.maze.co/report/e-cycle-Retiro-y-beneficios/xX_q6E2r_UXWw9OS7qy0dwz89ydK1-zR/intro){target=_blank}

### Iteración entre ciclos

<!--ITER-->

## 5.9 Presupuesto {#s5-9}

Etapa académica, precios consultados el 2 de diciembre de 2026 ([Vercel, s. f.](#ref-vercel); [Anthropic, s. f.](#ref-claude); [Figma, s. f.](#ref-figma)). Dólares a $940 más 19 % de IVA.

| Partida | Monto mensual (CLP) |
|---|---|
| Claude Pro | $22.372 |
| Figma Professional | $22.372 |
| Vercel Pro | $22.372 |
| Alimentación, transporte y gastos comunes del autor | $145.000 |
| **Total directo** | **$212.116** |
| Horas del autor (16 h/semana, valorizadas con el supuesto de abajo) | $205.333 |
| **Costo mensual total** | **$417.449** |

Claude Pro cuesta US$20 al mes con pago mensual ([Anthropic, s. f.](#ref-claude)); Figma Professional, US$20 al mes con pago mensual y US$16 con pago anual ([Figma, s. f.](#ref-figma)). Las páginas muestran los precios sin impuestos; el IVA de 19 % y el dólar a $940 son supuestos del autor. Figma es gratuito para estudiantes verificados ([Figma, s. f.](#ref-figma)), por lo que esa partida podría ser cero; no se confirmó en la cuenta del autor. **Valor de la hora del autor (supuesto).** No se encontró una referencia pública del valor hora de un estudiante de diseño, así que se valoriza la hora al ingreso mínimo mensual como piso conservador: $539.000 desde el 1 de enero de 2026 ([Ministerio del Trabajo y Previsión Social, 2025](#ref-mintrab)), sobre la jornada de 42 horas semanales vigente desde el 26 de abril de 2026 ([Galarce Mascaró, 2026](#ref-pauta)). Fórmula: valor hora = $539.000 ÷ (42 h × 4,33 semanas) ≈ $2.964; horas del autor = 16 h × 4,33 = 69,28 h al mes; costo = $539.000 × 16 ÷ 42 = $205.333. Los $212.116 directos más $205.333 dan $417.449 al mes. La versión anterior usaba $5.307 la hora sin fuente y daba $579.774. <span class="chip c-sup">Supuesto del autor</span>

**Modelo de negocio (proyección, no validada con operadores).** Combina dos piezas. *A, puerta de entrada:* software configurado para un operador piloto (Pañiwe es el operador objetivo, aún sin contacto), con un pago de configuración y una licencia. *D, extensión:* el mismo software le facilita organizar su logística de retiro (agrupar solicitudes por sector, ordenar rutas y registrar cada aparato); el camión y el conductor son del operador.

**Sin flota propia.** El Fondo para el Reciclaje 2026 del MMA lo postulan solo municipalidades o asociaciones de municipalidades y excluye la compra de vehículos ([MMA, 2025](#ref-fpr)), por lo que no financiaría una flota de e-cycle.

**Quién paga es una hipótesis: híbrido dentro de A+D, no validado con operadores.** El operador piloto usa el software (configuración y licencia) y el sistema de gestión, o el productor, pagaría por el dato trazado, con un cobro variable por aparato o tonelada trazada. El respaldo es indirecto: el productor financia mediante el sistema de gestión, que contrata al operador ([Fundación Chile y MMA, 2019](#ref-fch), p. 7; [Khetriwal et al., 2009](#ref-khetriwal)); a los obligados ya se les ofrece software de cumplimiento ([Llompart, 2023](#ref-rebits); [New Hope Ecotech, s. f.](#ref-newhope)); y un estudio europeo recomienda crear herramientas que simplifiquen el reporte de los operadores de tratamiento al sistema ([Ahlers et al., 2021](#ref-ahlers), p. VII; fue encargado por European Recycling Platform, un sistema colectivo). Las alternativas son que pague solo el operador o solo el sistema de gestión. Referencia externa: Rubicon cobra suscripción de software y opera con transportistas externos ([Rosengren, 2021](#ref-rubicon)). Ningún operador ni productor dijo que pagaría; los montos de este capítulo son referencias de mercado, no precios validados. <span class="chip c-sup">Validar con un operador</span>


### Caso de compra: por qué alguien pagaría

**Proyección, no validada.** Ningún productor, sistema de gestión ni operador fue consultado, y ningún software chileno de cumplimiento REP traza el aparato; los que publican precio sirven solo como referencia de monto. Lo que sigue es el razonamiento que sostendría la compra, no una evidencia de que ocurra.

**Por qué ahora.** Las metas del DS 22/2025 son exigibles desde el 7 de mayo de 2028 y se cumplen mediante sistemas de gestión ([DS 22](#ref-ds22); [Oyarzún, 2026c](#ref-foro)). El colectivo que cumple por los productores debe ser una persona jurídica sin fines de lucro integrada solo por productores, por lo que e-cycle no puede ser sistema de gestión y se ofrece como herramienta para ellos. La brecha es medible: entre el 4,1 % y el 4,9 % de lo descartado se valoriza ([Oyarzún, 2026c](#ref-foro)), cifra que la nota no atribuye a un expositor.

**Por qué el productor pagaría.** En Chile un software de cumplimiento ya se vende a los obligados por suscripción anual ([Llompart, 2023](#ref-rebits)), y BeLoop busca ampliar su plataforma de responsabilidad extendida textil a electrónicos ([Donoso, 2026](#ref-beloop)), lo que confirma el mercado y anuncia competencia. Fuera de Chile se repite el patrón: en Brasil las marcas pagan créditos de reciclaje respaldados por notas fiscales ([Brazil Journal, 2022](#ref-eureciclo)) y, en India, una plataforma de trazabilidad declara más de 650 marcas ([Recykal, s. f.](#ref-recykal)).

<!--PAYFLOW-->

**Las tres objeciones más duras.**

1. *«No hablaron con ningún cliente.»* Es cierto y esta Memoria lo declara. Lo que existe es el mecanismo legal que crea al pagador, un precedente local de suscripción de cumplimiento y benchmarks externos. Lo primero que habría que hacer después de la defensa es validar la disposición a pagar.
2. *«ReBits, BeLoop o los sistemas de gestión pueden hacerlo solos.»* Pueden. La apuesta de e-cycle es el tramo que esos productos no muestran: del aparato en la casa del ciudadano hasta el operador. Es una hipótesis y no hay evidencia de que el productor valore ese tramo.
3. *«¿De dónde sale el volumen?»* No está demostrado. El retiro a domicilio es una propuesta sin operador que la ejecute y el canal ciudadano fue mínimo en 2017 (313 t no-B2B de 5.677 t), por eso H1 no depende solo del ciudadano.

### Indicadores económicos (proyección con supuestos propios)

**Precio de referencia.** Dos software chilenos de cumplimiento REP publican su precio: SmartREP cobra $1.500.000 al año en su plan inicial ([SmartREP, s. f.](#ref-smartrep)) y RepSimple, entre 1 y 26 UF al mes según volumen y servicio ([RepSimple, s. f.-a](#ref-repsimple-e), [s. f.-b](#ref-repsimple-p)). No hacen lo mismo que e-cycle, porque declaran y no trazan el aparato, pero muestran cuánto paga hoy un obligado por software REP en Chile. Con esa referencia, e-cycle se cobraría en UF: 12 UF al mes al sistema de gestión o al productor (H1, unos $6 M al año, en medio del rango de RepSimple) y 4 UF al mes al operador (H2, unos $166.000). Como contraste, un operador con dos a cuatro camiones pagaría entre US$80 y 160 al mes solo por ruteo en SimpliRoute ([SimpliRoute, s. f.](#ref-simpliroute)). <span class="chip c-sup">Supuesto del autor</span>

**Punto de equilibrio: 10 UF al mes.** El costo mensual de la tabla anterior ($417.449) equivale a 10,05 UF, con la UF de $41.542 del 14 de diciembre de 2026 ([Servicio de Impuestos Internos, 2026](#ref-sii)). Lo cubre un solo sistema de gestión a 12 UF, tres operadores a 4 UF o siete productores al precio inicial de SmartREP. Con el dólar observado de diciembre de 2026 (cerca de $1.030) en lugar de $940, el costo sube 1,5 % y el equilibrio queda en 10,2 UF.

**Inversión inicial: unos $7 M.** Tres meses de un desarrollador full stack al piso del rango de mercado de 2026, $2,2 M líquidos al mes ([Portal Innova, 2026](#ref-ithunters)), suman $6,6 M. Se agregan la infraestructura del piloto (Supabase y Vercel, unos $165.000 en tres meses; [Supabase, s. f.](#ref-supabase); [Vercel, s. f.](#ref-vercel)) y 2.000 SMS de verificación (unos $195.000; [Twilio, s. f.](#ref-twilio)). Total: unos $6.960.000. Con el techo del rango ($4,5 M al mes) la inversión se duplica. El frontend ciudadano y el backend de prueba ya existen; lo que falta construir es Gestión, Conductor y el registro real de los pasos 3 a 7.

**Retorno.** Con un sistema de gestión y un operador (16 UF, $664.672 al mes), el margen sobre el costo es de $247.223 al mes y la inversión se recupera en unos 28 meses de operación.

**Equipo pequeño, alcance amplio.** El piloto no necesita una empresa grande: una persona de producto y un desarrollador, apoyados por IA, pueden construirlo y operarlo, como se hizo con esta etapa. Lo acotado es el equipo, no el territorio: el piloto queda definido por la cobertura de un operador como Pañiwe, que declara retiro en las 16 regiones, desde Arica a Punta Arenas, con centro de operaciones en Pudahuel ([Pañiwe, s. f.](#ref-paniwe-empresa); cobertura declarada por la empresa). Pañiwe ya documenta su propio proceso, desde la solicitud de la empresa hasta el certificado; el tramo que agrega e-cycle es el anterior, desde la casa del ciudadano hasta el operador. <span class="chip c-sup">Supuesto del autor</span>

**Si e-cycle fuera una empresa constituida.** Un equipo de cuatro personas a costo empresa (líder técnico, desarrollador, diseño de producto y comercial; sueldos de [Portal Innova, 2026](#ref-ithunters) y [Get on Board, s. f.](#ref-getonbrd), más el aporte del empleador de 3,5 % desde agosto de 2026, [Reyes, 2026](#ref-biobio)), una base de datos con plan certificado SOC 2 e ISO 27001 ([Supabase, s. f.](#ref-supabase)) y los gastos de una empresa formal suman unos $17,4 M al mes, cerca de 420 UF, y unos $105 M para seis meses de construcción. Ese escenario solo cierra si los sistemas de gestión pagan contratos de escala empresa (del orden de 80 UF al mes, sin referencia pública) y se suman decenas de operadores. Por eso el siguiente paso no es construir más, sino validar el precio. <span class="chip c-sup">Supuesto del autor</span>

**Escenarios a cinco años.** Mismos clientes por año en cada escenario, inversión de $6,96 M y costos de crecimiento de $1,5 M, $3 M y $4,5 M en los años 3 a 5.

| Escenario | H1 al mes | Clientes H1 (años 1 a 5) | VAN 12 % | VAN 50 % | TIR | Payback |
|---|---|---|---|---|---|---|
| Conservador | 3 UF | 0, 1, 1, 2, 2 | −$16,9 M | −$12,4 M | negativa | no recupera en 5 años |
| Base | 12 UF | 0, 1, 2, 3, 4 | $19,3 M | −$0,4 M | 48 % | 3 años |
| Optimista | 25 UF | 0, 1, 3, 5, 7 | $115,7 M | $30,2 M | 128 % | 2 años |

**Tasa de descuento.** El 12 % es el costo de capital de una empresa de riesgo promedio en Chile: bono del Banco Central en pesos a 10 años de 6,03 % ([Banco Central de Chile, 2026](#ref-bcch)) más una prima de mercado para Chile de 5,33 % ([Damodaran, 2026](#ref-damodaran-crp)), lo que da 11,4 %. A una startup en etapa inicial, el capital de riesgo le exige entre 50 % y 70 % ([Damodaran, 2009](#ref-damodaran-young), p. 14). Con esa vara, el escenario base queda justo en el límite (TIR de 48 %): el proyecto es viable solo si se cumple el precio y se consigue el cliente ancla. Como el costo incluye las horas del autor, el VAN mide costo de oportunidad y no caja real. Son un análisis de sensibilidad, no un pronóstico.

<!--BMC-->

## 5.10 Gestión del proyecto {#s5-10}

El plan de implementación (Unidad 2) organizó seis actividades y cuatro hitos. Así se cumplió:

<!--HITOS-->

**H1 · Corte B2B.** Sin conversación con un operador, la tesis B2B se declara no validada; el alcance académico no cambia. **H2.** El MVP y el test estuvieron listos para el focus group del 12/11; desde el 24/11 el MVP muestra puntos reales. **H3.** En vez de 5 sesiones individuales hubo dos ciclos: un focus group (12/11, ~15 personas) y Maze (23–24/11, n = 12), difundido con QR. **H4 · Marcha blanca.** No se realizó, ni con vecinos ni en INACAP: el hito no se cumplió dentro del plazo. <span class="chip c-sup">No realizada</span>

<!--CH c6|06|Conclusiones|Lo que el proyecto demuestra, lo que no, y hacia dónde sigue.-->

## Conclusiones {#s6}

<p class="todo">Se redactan al cierre del ciclo 3, con la voz del autor.</p>

- La capa ciudadana tiene evidencia de dos ciclos de testeo: el retiro se completa (91,7 %) y el canje es el punto débil (75 %).
- El diferenciador de clasificación, trazabilidad y educación es defendible, pero hoy existe en una versión simple.
- La pertinencia para el operador sigue siendo un supuesto: no hubo conversación con Pañiwe.
- Proyecciones: recolección domiciliaria (Art. 32) hacia 2028, otros operadores de la RM y borrado seguro de datos.

<!--CH c7|07|Bibliografía|Solo fuentes verificadas, en formato APA.-->

## Referencias {#s7}

<ol class="refs">
<li id="ref-ahlers">Ahlers, J., Hemkhaus, M., Hibler, S., & Hannak, J. (2021). <em>Analysis of extended producer responsibility schemes: Assessing the performance of selected schemes in European and EU countries with a focus on WEEE, waste packaging and waste batteries</em>. adelphi consult GmbH. <a href="https://erp-recycling.org/wp-content/uploads/sites/43/2021/07/adelphi_study_Analysis_of_EPR_Schemes_July_2021.pdf">https://erp-recycling.org/wp-content/uploads/sites/43/2021/07/adelphi_study_Analysis_of_EPR_Schemes_July_2021.pdf</a></li>
<li id="ref-ajzen">Ajzen, I. (1991). The theory of planned behavior. <em>Organizational Behavior and Human Decision Processes, 50</em>(2), 179–211. <a href="https://doi.org/10.1016/0749-5978(91)90020-T">https://doi.org/10.1016/0749-5978(91)90020-T</a></li>
<li id="ref-claude">Anthropic. (s. f.). <em>Claude pricing</em>. Recuperado el 2 de diciembre de 2026 de <a href="https://claude.com/es/pricing">https://claude.com/es/pricing</a></li>
<li id="ref-bcch">Banco Central de Chile. (2026, 27 de noviembre). <em>Informativo diario de operaciones financieras nacionales</em>. <a href="https://si3.bcentral.cl/estadisticas/Diario1/aplicaciones/Informativo/inf20261127.pdf">https://si3.bcentral.cl/estadisticas/Diario1/aplicaciones/Informativo/inf20261127.pdf</a></li>
<li id="ref-nist">Chandramouli, R., & Hibbard, E. (2025). <em>Guidelines for media sanitization</em> (NIST Special Publication 800-88, Rev. 2). National Institute of Standards and Technology. <a href="https://doi.org/10.6028/NIST.SP.800-88r2">https://doi.org/10.6028/NIST.SP.800-88r2</a></li>
<li id="ref-chilenter">Contenidos HN. (2018, 14 de junio). <em>En Chile aún no hay conciencia de que los residuos electrónicos son contaminantes</em> [Entrevista a Gonzalo Lagos, director ejecutivo de Fundación Chilenter]. HN Datacenter. <a href="https://www.hn.cl/blog/en-chile-no-hay-conciencia-de-que-los-residuos-electronicos-son-contaminantes/">https://www.hn.cl/blog/en-chile-no-hay-conciencia-de-que-los-residuos-electronicos-son-contaminantes/</a></li>
<li id="ref-conadecus">Corporación Nacional de Consumidores y Usuarios. (2024). <em>Diagnóstico de índice de reparación de pequeños electrodomésticos en Chile</em>. CONADECUS; Fondo Concursable SERNAC. <a href="https://www.conadecus.cl/content/uploads/2024/12/DIAGNOSTICO_DE_INDICE_DE_REPARACION_DE_PEQUE%C3%91OS_ELECTRODOMESTICOS_EN_CHILE-2024_FINAL.pdf">https://www.conadecus.cl/content/uploads/2024/12/DIAGNOSTICO_DE_INDICE_DE_REPARACION_DE_PEQUE%C3%91OS_ELECTRODOMESTICOS_EN_CHILE-2024_FINAL.pdf</a></li>
<li id="ref-damodaran-young">Damodaran, A. (2009). <em>Valuing young, start-up and growth companies: Estimation issues and valuation challenges</em>. Stern School of Business, New York University. <a href="https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/younggrowth09.pdf">https://pages.stern.nyu.edu/~adamodar/pdfiles/papers/younggrowth09.pdf</a></li>
<li id="ref-damodaran-crp">Damodaran, A. (2026). <em>Country default spreads and risk premiums</em> [Conjunto de datos]. Actualizado el 5 de enero de 2026. <a href="https://pages.stern.nyu.edu/adamodar/New_Home_Page/datafile/ctryprem.html">https://pages.stern.nyu.edu/adamodar/New_Home_Page/datafile/ctryprem.html</a></li>
<li id="ref-chocale">Ducret, F. (2025, 7 de enero). <em>Reset 1.0: Reciclapp presentó campaña para reciclar aparatos electrónicos</em>. Chocale. <a href="https://chocale.cl/2025/01/reset-1-0-reciclapp-presento-campana-para-reciclar-aparatos-electronicos/">https://chocale.cl/2025/01/reset-1-0-reciclapp-presento-campana-para-reciclar-aparatos-electronicos/</a></li>
<li id="ref-latercera">Fajardo Cabello, D. (2023, 22 de julio). Isidro Pereda, de ReSimple: “Vamos a vivir una revolución del reciclaje en Chile”. <em>La Tercera</em>. <a href="https://www.latercera.com/pulso-pm/noticia/isidro-pereda-de-resimple-vamos-a-vivir-una-revolucion-del-reciclaje-en-chile/HBUO7JG57JDEXFYYJ7L4EEGH2M/">https://www.latercera.com/pulso-pm/noticia/isidro-pereda-de-resimple-vamos-a-vivir-una-revolucion-del-reciclaje-en-chile/HBUO7JG57JDEXFYYJ7L4EEGH2M/</a></li>
<li id="ref-figma">Figma. (s. f.). <em>Pricing</em>. Recuperado el 2 de diciembre de 2026 de <a href="https://www.figma.com/pricing/">https://www.figma.com/pricing/</a></li>
<li id="ref-fch">Fundación Chile & Ministerio del Medio Ambiente. (2019). <em>Manual REP y RAEE</em> [Guía informativa]. <a href="https://fch.cl/content/uploads/2026/05/manual-rep-y-raee_digital.pdf">https://fch.cl/content/uploads/2026/05/manual-rep-y-raee_digital.pdf</a></li>
<li id="ref-pauta">Galarce Mascaró, M. (2026, 27 de abril). Entra en vigencia jornada laboral de 42 horas: Qué cambia y a quiénes afecta. <em>Pauta</em>. <a href="https://www.pauta.cl/dato-en-pauta/2026/04/27/entra-en-vigencia-jornada-laboral-de-42-horas-que-cambia-y-a-quienes-afecta.html">https://www.pauta.cl/dato-en-pauta/2026/04/27/entra-en-vigencia-jornada-laboral-de-42-horas-que-cambia-y-a-quienes-afecta.html</a></li>
<li id="ref-getonbrd">Get on Board. (s. f.). <em>Top 10 empleos en UX/UI y diseño con sueldos de hasta 3.500 USD</em>. Recuperado el 14 de diciembre de 2026 de <a href="https://www.getonbrd.com/blog/top-10-empleos-en-ux-ui-y-diseno-con-sueldos-de-hasta-3500-usd">https://www.getonbrd.com/blog/top-10-empleos-en-ux-ui-y-diseno-con-sueldos-de-hasta-3500-usd</a></li>
<li id="ref-unab">Instituto de Políticas Públicas, Universidad Andrés Bello. (2024). <em>Sondeo percepción de conocimiento de la Ley REP y reciclaje de aparatos eléctricos y electrónicos</em> [Informe de resultados]. Universidad Andrés Bello. <a href="https://noticias.unab.cl/assets/uploads/2024/04/20240109-IPP-UNAB-Resultados-encuesta-Ley-REP.pdf">https://noticias.unab.cl/assets/uploads/2024/04/20240109-IPP-UNAB-Resultados-encuesta-Ley-REP.pdf</a></li>
<li id="ref-gem">International Telecommunication Union & United Nations Institute for Training and Research. (2024). <em>The Global E-waste Monitor 2024</em> (2.ª ed.). ITU y UNITAR. <a href="https://www.itu.int/en/ITU-D/Environment/Documents/Publications/2025/d-gen-e_waste.01-2024-pdf-e.pdf">https://www.itu.int/en/ITU-D/Environment/Documents/Publications/2025/d-gen-e_waste.01-2024-pdf-e.pdf</a></li>
<li id="ref-khetriwal">Khetriwal, D. S., Kraeuchi, P., & Widmer, R. (2009). Producer responsibility for e-waste management: Key issues for consideration – Learning from the Swiss experience. <em>Journal of Environmental Management, 90</em>(1), 153–165. <a href="https://doi.org/10.1016/j.jenvman.2007.08.019">https://doi.org/10.1016/j.jenvman.2007.08.019</a></li>
<li id="ref-lindhqvist">Lindhqvist, T. (2000). <em>Extended producer responsibility in cleaner production: Policy principle to promote environmental improvements of product systems</em> [Tesis doctoral, Lund University]. International Institute for Industrial Environmental Economics (IIIEE). <a href="https://lup.lub.lu.se/record/19692">https://lup.lub.lu.se/record/19692</a></li>
<li id="ref-rebits">Llompart, V. (2023, 11 de mayo). ReBits, la startup que desarrolló un software para que las empresas cumplan con la Ley REP. <em>DF LAB</em>. <a href="https://www.df.cl/df-lab/sostenibilidad/rebits-la-startup-que-desarrollo-un-software-para-que-las-empresas">https://www.df.cl/df-lab/sostenibilidad/rebits-la-startup-que-desarrollo-un-software-para-que-las-empresas</a></li>
<li id="ref-ley">Ministerio del Medio Ambiente. (2016, 1 de junio). <em>Ley 20.920: Establece marco para la gestión de residuos, la responsabilidad extendida del productor y fomento al reciclaje</em>. Diario Oficial de la República de Chile. <a href="https://www.bcn.cl/leychile/navegar?idNorma=1090894">https://www.bcn.cl/leychile/navegar?idNorma=1090894</a></li>
<li id="ref-fpr">Ministerio del Medio Ambiente. (2025). <em>Bases Fondo para el Reciclaje 2026</em>. <a href="https://fondos.mma.gob.cl/wp-content/uploads/2025/09/Bases_Fondo_para_el_Reciclaje_2026.pdf">https://fondos.mma.gob.cl/wp-content/uploads/2025/09/Bases_Fondo_para_el_Reciclaje_2026.pdf</a></li>
<li id="ref-mma-rb">Ministerio del Medio Ambiente. (2026a, 21 de octubre). <em>56 recicladores de base certifican sus competencias laborales</em>. <a href="https://mma.gob.cl/56-recicladores-de-base-certifican-sus-competencias-laborales/">https://mma.gob.cl/56-recicladores-de-base-certifican-sus-competencias-laborales/</a></li>
<li id="ref-ds22">Ministerio del Medio Ambiente. (2026b, 7 de mayo). Decreto Supremo N.º 22 de 2025. <em>Diario Oficial de la República de Chile</em> (N.º 44.443). <a href="https://www.diariooficial.interior.gob.cl/publicaciones/2026/05/07/44443/01/2805526.pdf">https://www.diariooficial.interior.gob.cl/publicaciones/2026/05/07/44443/01/2805526.pdf</a></li>
<li id="ref-mma1">Ministerio del Medio Ambiente, Fundación Chile & E2BIZ. (2019). <em>Informe N.º 1 final: Antecedentes para la elaboración de análisis económicos de metas de recolección y valorización para el producto prioritario "Aparatos Eléctricos y Electrónicos" contenidos en la ley 20.920</em>. <a href="https://rechile.mma.gob.cl/wp-content/uploads/2021/06/Informe-No1-RAEE-FINAL-2019-03-29.pdf">https://rechile.mma.gob.cl/wp-content/uploads/2021/06/Informe-No1-RAEE-FINAL-2019-03-29.pdf</a></li>
<li id="ref-mma2">Ministerio del Medio Ambiente, Fundación Chile & E2BIZ. (2019). <em>Informe N.º 2: Análisis económico de metas de recolección y valorización de RAEE</em>. <a href="https://rechile.mma.gob.cl/wp-content/uploads/2021/06/INFORME-No2-FINAL-RAEE-2019-07-04.pdf">https://rechile.mma.gob.cl/wp-content/uploads/2021/06/INFORME-No2-FINAL-RAEE-2019-07-04.pdf</a></li>
<li id="ref-mintrab">Ministerio del Trabajo y Previsión Social. (2025, 30 de junio). <em>Ya es una realidad: Diario Oficial publica Ley 21.751 que reajusta el monto del Ingreso Mínimo Mensual</em>. <a href="https://www.mintrab.gob.cl/ya-es-una-realidad-diario-oficial-publica-ley-21-751-que-reajusta-el-monto-del-ingreso-minimo-mensual/">https://www.mintrab.gob.cl/ya-es-una-realidad-diario-oficial-publica-ley-21-751-que-reajusta-el-monto-del-ingreso-minimo-mensual/</a></li>
<li id="ref-mugerwa">Mugerwa, I., Chen, J., Kachule, E. P., & Nakanwagi, O. (2025). Incentivizing recycling in developing urban cities: Design and implementation of a mobile reward app for enhanced participation and sustainability. <em>Journal of Material Cycles and Waste Management</em>. <a href="https://doi.org/10.1007/s10163-025-02239-y">https://doi.org/10.1007/s10163-025-02239-y</a></li>
<li id="ref-newhope">New Hope Ecotech. (s. f.). <em>Servicios</em>. Recuperado el 2 de diciembre de 2026 de <a href="https://newhope.cl/servicios">https://newhope.cl/servicios</a></li>
<li id="ref-nowakowski">Nowakowski, P. (2019). Investigating the reasons for storage of WEEE by residents – A potential for removal from households. <em>Waste Management, 87</em>, 192–203. <a href="https://doi.org/10.1016/j.wasman.2019.02.008">https://doi.org/10.1016/j.wasman.2019.02.008</a></li>
<li id="ref-desc-traee">Oyarzún, P. (2026a, 30 de julio). Avanza el reciclaje electrónico: Nuevas empresas se suman a TRAEE y hay 700 puntos de recepción de aparatos. <em>El Desconcierto</em>. <a href="https://eldesconcierto.cl/hoja-ruta/avanza-el-reciclaje-electronico-nuevas-empresas-se-suman-traee-y-hay-700-puntos-recepcion-aparatos-n5460934">https://eldesconcierto.cl/hoja-ruta/avanza-el-reciclaje-electronico-nuevas-empresas-se-suman-traee-y-hay-700-puntos-recepcion-aparatos-n5460934</a></li>
<li id="ref-desc-midas">Oyarzún, P. (2026b, 5 de agosto). Minería urbana en Chile: La empresa que desde 2019 funciona 100% con energía solar de su propia planta. <em>El Desconcierto</em>. <a href="https://eldesconcierto.cl/hoja-ruta/mineria-urbana-chile-la-empresa-que-2019-funciona-100-energia-solar-su-propia-planta-n5461089">https://eldesconcierto.cl/hoja-ruta/mineria-urbana-chile-la-empresa-que-2019-funciona-100-energia-solar-su-propia-planta-n5461089</a></li>
<li id="ref-foro">Oyarzún, P. (2026c, 23 de octubre). Foro REP 2026 expone brecha del reciclaje electrónico a la espera del decreto 22 que obligará a valorizar residuos desde 2028. <em>El Desconcierto</em>. <a href="https://eldesconcierto.cl/hoja-ruta/foro-rep-2026-expone-brecha-reciclaje-electronico-la-espera-del-decreto-22-que-obligara-valorizar-residuos-2028-n5463436">https://eldesconcierto.cl/hoja-ruta/foro-rep-2026-expone-brecha-reciclaje-electronico-la-espera-del-decreto-22-que-obligara-valorizar-residuos-2028-n5463436</a></li>
<li id="ref-beloop">Donoso, N. (2026, 27 de agosto). Residuos textiles: La plataforma chilena que automatiza el cumplimiento ambiental de la Ley REP. <em>El Desconcierto</em>. <a href="https://eldesconcierto.cl/hoja-ruta/residuos-textiles-la-plataforma-chilena-que-automatiza-el-cumplimiento-ambiental-la-ley-rep-n5461739">https://eldesconcierto.cl/hoja-ruta/residuos-textiles-la-plataforma-chilena-que-automatiza-el-cumplimiento-ambiental-la-ley-rep-n5461739</a></li>
<li id="ref-eureciclo">Brazil Journal. (2022, 13 de octubre). Eureciclo, a cleantech que está revolucionando a cadeia de reciclagem. <a href="https://braziljournal.com/brands/eureciclo-a-cleantech-que-esta-revolucionando-a-cadeia-de-reciclagem">https://braziljournal.com/brands/eureciclo-a-cleantech-que-esta-revolucionando-a-cadeia-de-reciclagem</a></li>
<li id="ref-paniwe-empresa">Pañiwe Sustentable. (s. f.). <em>Empresas</em>. Recuperado el 14 de diciembre de 2026 de <a href="http://www.paniwe.cl/empresa.html">http://www.paniwe.cl/empresa.html</a></li>
<li id="ref-ithunters">Portal Innova. (2026, 25 de febrero). <em>Salarios de especialistas en Desarrollo llegan hasta 4,8 millones de pesos</em> [Sobre la XIII Guía Salarial TI 2026 de IT Hunters]. <a href="https://portalinnova.cl/salarios-de-especialistas-en-desarrollo-llegan-hasta-48-millones-de-pesos/">https://portalinnova.cl/salarios-de-especialistas-en-desarrollo-llegan-hasta-48-millones-de-pesos/</a></li>
<li id="ref-recykal">Recykal. (s. f.). Extended producer responsibility (EPR). <a href="https://www.recykal.com/epr">https://www.recykal.com/epr</a></li>
<li id="ref-repsimple-e">RepSimple. (s. f.-a). <em>Planes empresas</em>. Recuperado el 14 de diciembre de 2026 de <a href="https://repsimple.cl/planes-empresas/">https://repsimple.cl/planes-empresas/</a></li>
<li id="ref-repsimple-p">RepSimple. (s. f.-b). <em>Planes pymes</em>. Recuperado el 14 de diciembre de 2026 de <a href="https://repsimple.cl/planes-pymes/">https://repsimple.cl/planes-pymes/</a></li>
<li id="ref-biobio">Reyes, V. (2026, 30 de julio). A partir de agosto sube la cotización previsional: quién paga el aumento y qué cambia con la reforma. <em>BioBioChile</em>. <a href="https://www.biobiochile.cl/noticias/economia/actualidad-economica/2026/07/30/a-partir-de-agosto-sube-la-cotizacion-previsional-quien-paga-el-aumento-y-que-cambia-con-la-reforma.shtml">https://www.biobiochile.cl/noticias/economia/actualidad-economica/2026/07/30/a-partir-de-agosto-sube-la-cotizacion-previsional-quien-paga-el-aumento-y-que-cambia-con-la-reforma.shtml</a></li>
<li id="ref-routific">Routific. (s. f.). Pricing. <a href="https://routific.com/pricing">https://routific.com/pricing</a></li>
<li id="ref-sii">Servicio de Impuestos Internos. (2026). <em>Valores y fechas: Unidad de Fomento 2026</em> y <em>Dólar observado 2026</em>. <a href="https://www.sii.cl/valores_y_fechas/uf/uf2026.htm">https://www.sii.cl/valores_y_fechas/uf/uf2026.htm</a>; <a href="https://www.sii.cl/valores_y_fechas/dolar/dolar2026.htm">https://www.sii.cl/valores_y_fechas/dolar/dolar2026.htm</a></li>
<li id="ref-simpliroute">SimpliRoute. (s. f.). <em>Precios</em>. Recuperado el 14 de diciembre de 2026 de <a href="https://simpliroute.com/precios">https://simpliroute.com/precios</a></li>
<li id="ref-smartrep">SmartREP. (s. f.). <em>Precios</em>. Recuperado el 14 de diciembre de 2026 de <a href="https://smartrep.cl/precios">https://smartrep.cl/precios</a></li>
<li id="ref-spoke">Spoke. (s. f.). Dispatch pricing. <a href="https://spoke.com/dispatch/pricing">https://spoke.com/dispatch/pricing</a></li>
<li id="ref-potting">Potting, J., Hekkert, M., Worrell, E., & Hanemaaijer, A. (2017). <em>Circular economy: Measuring innovation in the product chain</em>. PBL Netherlands Environmental Assessment Agency. <a href="https://www.pbl.nl/en/publications/circular-economy-measuring-innovation-in-product-chains">https://www.pbl.nl/en/publications/circular-economy-measuring-innovation-in-product-chains</a></li>
<li id="ref-puzzo1">Puzzo, G., & Prati, G. (2024). Psychological correlates of e-waste recycling intentions and behaviors: A meta-analysis. <em>Resources, Conservation and Recycling, 204</em>, Artículo 107462. <a href="https://doi.org/10.1016/j.resconrec.2024.107462">https://doi.org/10.1016/j.resconrec.2024.107462</a></li>
<li id="ref-puzzo2">Puzzo, G., & Prati, G. (2025). Unraveling the influence of convenience situational factors on e-waste recycling behaviors: A goal-framing theory approach. <em>Sustainable Development, 33</em>(1), 1174–1191. <a href="https://doi.org/10.1002/sd.3164">https://doi.org/10.1002/sd.3164</a></li>
<li id="ref-rubicon">Rosengren, C. (2021, 16 de diciembre). Rubicon going public in $1.7B SPAC deal as 'digital challenger' to waste industry's 'status quo'. <em>Waste Dive</em>. <a href="https://www.wastedive.com/news/rubicon-founder-spac-public-digital-waste-recycling/611637/">https://www.wastedive.com/news/rubicon-founder-spac-public-digital-waste-recycling/611637/</a></li>
<li id="ref-shevchenko">Shevchenko, T., Laitala, K., & Danko, Y. (2019). Understanding consumer e-waste recycling behavior: Introducing a new economic incentive to increase the collection rates. <em>Sustainability, 11</em>(9), Artículo 2656. <a href="https://www.mdpi.com/2071-1050/11/9/2656">https://www.mdpi.com/2071-1050/11/9/2656</a></li>
<li id="ref-supabase">Supabase. (s. f.). <em>Pricing</em>. Recuperado el 14 de diciembre de 2026 de <a href="https://supabase.com/pricing">https://supabase.com/pricing</a></li>
<li id="ref-sec">Superintendencia de Electricidad y Combustibles. (s. f.). <em>Sello SEC: Consulte por su producto</em>. <a href="https://www.sec.cl/sello-sec/">https://www.sec.cl/sello-sec/</a></li>
<li id="ref-twilio">Twilio. (s. f.). <em>SMS pricing: Chile</em>. Recuperado el 14 de diciembre de 2026 de <a href="https://www.twilio.com/en-us/sms/pricing/cl">https://www.twilio.com/en-us/sms/pricing/cl</a></li>
<li id="ref-verma">Verma, S., Yadav, R., Andrade, H. D. S., & Yadav, S. K. (2025). Understanding household hesitancy: Analysis of e-waste recycling application adoption among Indian recyclers. <em>Cleaner Waste Systems, 11</em>, Artículo 100265. <a href="https://doi.org/10.1016/j.clwas.2025.100265">https://doi.org/10.1016/j.clwas.2025.100265</a></li>
<li id="ref-vercel">Vercel. (s. f.). <em>Pricing</em>. Recuperado el 2 de diciembre de 2026 de <a href="https://vercel.com/pricing">https://vercel.com/pricing</a></li>
<li id="ref-wang">Wang, J., Wang, C., & Chen, Y. (2023). Promoting residents’ willingness to recycle electronic ICT waste in China: An empirical study using conjoint analysis. <em>Sustainability, 15</em>(16), Artículo 12258. <a href="https://doi.org/10.3390/su151612258">https://doi.org/10.3390/su151612258</a></li>
<li id="ref-wilson">Wilson, G. T., Smalley, G., Suckling, J. R., Lilley, D., Lee, J., & Mawle, R. (2017). The hibernating mobile phone: Dead storage as a barrier to efficient electronic waste recovery. <em>Waste Management, 60</em>, 521–533. <a href="https://doi.org/10.1016/j.wasman.2016.12.023">https://doi.org/10.1016/j.wasman.2016.12.023</a></li>
</ol>


<!--CH anexos|08|Anexos|Las entregas del proceso que respaldan esta memoria.-->

## Anexos {#anexos}

<!--ANNEX-->

## Anexo K · Testeo y validación {#ax-test}

Registro de las instancias con personas reales que respaldan el capítulo 5. Los resultados cuantitativos del ciclo 2 están en [5.8](#s5-8).

<!--ANNEXTEST-->

## Declaración de uso de IA {#ia}

| Herramienta | Para qué se usó | Qué no hizo |
|---|---|---|
| Claude (Anthropic) | Ordenar contenido, verificar fuentes y cifras, configurar el test en Maze, organizar sus resultados, diagramar láminas y esta memoria | No tomó decisiones de diseño, no generó datos de terreno ni de testeo |
| Claude Code | Programar el MVP en Vercel a partir del diseño en Figma, y el backend de prueba en Supabase y su consola a partir del modelo de datos de 5.3.2 | No definió flujos ni arquitectura de información |
| Figma y Maze | Diseño del prototipo y test no moderado | — |

Las decisiones, los datos de terreno y testeo, y la autoría del proyecto son de Amaro Latoja. El uso de IA respeta el límite declarado por cada ramo.
