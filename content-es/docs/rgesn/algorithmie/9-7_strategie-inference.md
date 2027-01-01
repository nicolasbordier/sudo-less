---
weight: 700
title: "9.7 - Estrategia de inferencia sobria"
description: "Criterio 9.7 del RGESN: elegir el modelo más pequeño que sea suficiente, limitar la longitud de las respuestas, el contexto enviado y el número de peticiones, reutilizar las respuestas idénticas, alojar la inferencia allí donde la electricidad tiene pocas emisiones de carbono y estimar la energía de cada respuesta."
icon: "query_stats"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## ¿Utiliza el servicio digital una estrategia de inferencia optimizada en términos de consumo de recursos y de público objetivo?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Algoritmia |
| **Criterio** | 9.7 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no incluye una fase de inferencia |
| **Perfiles implicados** | Responsable del proyecto, Data Scientist, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir la huella ambiental de los modelos algorítmicos utilizados en el ámbito de la inteligencia artificial optimizando la necesidad de recursos de su fase de inferencia. Este criterio es especialmente importante para la inteligencia artificial (IA) generativa. Si bien la fase de entrenamiento se ha percibido durante mucho tiempo como la que más energía consume, el desarrollo de la IA generativa tiende a aumentar la parte del consumo de energía de la fase de inferencia, debido al número de peticiones de los usuarios en los servicios que el gran público consume masivamente. La optimización de la fase de inferencia es necesaria para lograr modelos de inteligencia artificial más frugales.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Definir una estrategia de inferencia que minimice la necesidad de recursos y responda estrictamente a la necesidad del público objetivo. Implantar indicadores de seguimiento del consumo de energía y de la necesidad de recursos de cálculo que requiere la fase de inferencia. Estas métricas deben analizarse con respecto a la satisfacción de los usuarios. Fijar objetivos de minimización del consumo de recursos, teniendo en cuenta el ratio entre recursos consumidos y satisfacción de los usuarios. Asegurarse de que la fase de inferencia permite optimizar el número de peticiones de los usuarios.

Utilizar CPU, GPU o TPU eficientes, cuya localización geográfica sea coherente con sus actividades y minimice la huella ambiental (en particular, en un país con la intensidad de carbono más baja posible).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

La estrategia de inferencia del servicio está adaptada al público objetivo, minimizando los recursos necesarios para su funcionamiento y las peticiones inútiles. Se implantan indicadores de seguimiento del consumo de recursos y de la satisfacción de los usuarios para ajustar la fase de inferencia, con el objetivo de la frugalidad del modelo subyacente al servicio.

El criterio se valida si el servicio digital demuestra en su declaración de ecodiseño la aplicación de principios de ecodiseño en su fase de inferencia, adaptada a las necesidades de los usuarios.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Desarrollador, Data Scientist

**1. Elegir el modelo más pequeño que alcance el nivel de satisfacción** del [criterio 9.1](../9-1_necessite-entrainement/), comparando varios tamaños con preguntas reales del servicio. Para una tarea de clasificación o de extracción, probar primero un modelo especializado ([criterio 9.2](../9-2_methode-apprentissage/)). Para una primera selección, el [AI Energy Score](https://huggingface.github.io/AIEnergyScore/) de Hugging Face compara, tarea por tarea, la energía medida de numerosos modelos en una misma tarjeta gráfica, con una nota de una a cinco estrellas; no dice nada de la calidad de las respuestas.

**2. Limitar la longitud de las respuestas y del contexto enviado**: un límite de tokens (`max_tokens` en la mayoría de las API) adaptado a la necesidad, y una consigna de concisión en las instrucciones del modelo. En la entrada, enviar solo los fragmentos útiles de un documento en lugar del documento entero. En una conversación larga, resumir o truncar el historial en lugar de volver a enviarlo entero con cada pregunta (véase la pestaña [«Órdenes de magnitud»](#complement-ordres-de-grandeur)).

**3. Llamar al modelo solo con una acción del usuario**, nunca con cada pulsación de tecla ([criterio 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/)).

**4. Reutilizar las respuestas a las preguntas idénticas**, con una caché de duración limitada ([criterio 7.1](../../backend/7-1_cache-serveur/)), como hace compar:IA (véanse los [«Casos prácticos»](#plus-loin-retours-dexperience)).

**5. Fijar cuotas** por usuario o por dirección, para descartar los usos automatizados.

**6. Alojar la inferencia en Francia**, o en un país cuya electricidad tenga pocas emisiones de carbono ([criterio 8.6](../../hebergement/8-6_localisation/)), con modelos comprimidos si es posible ([criterio 9.6](../9-6_compression-modeles/)).

**7. Estimar la energía de cada respuesta**, a partir de los tokens que el servicio ya registra. Con EcoLogits:

```python
from ecologits.estimations import text_impacts

impacts = text_impacts("mistralai/mistral-small-latest",
                       input_tokens=1200, output_tokens=400,
                       datacenter_location="FRA", request_latency=5.0)
print(impacts.energy.value, impacts.gwp.value)   # kWh, kgCO2eq
```

Probado el 16 de diciembre de 2026 con EcoLogits 0.12.0, que sustituye la antigua función `llm_impacts`: 0,099 Wh y 0,007 gCO2eq para esta respuesta. En el caso de un modelo cuya arquitectura no está publicada, EcoLogits devuelve una horquilla. La función pide el número de tokens leídos, pero todavía no lo tiene en cuenta: registrarlo permite ya seguir el tamaño del contexto enviado.

**8. Relacionar la energía con la satisfacción**, como pide el RGESN: por ejemplo, la energía por respuesta que el usuario considera útil, en lugar de por petición.

**9. Documentar** en la declaración de ecodiseño: modelo y tamaño, lugar de alojamiento, límite de tokens, caché, cuotas y energía estimada por respuesta con su método.

{{% /tab %}}

{{% tab tabName="Órdenes de magnitud" id="Ordres de grandeur" %}}

Perfiles implicados: Responsable del proyecto, Desarrollador

Estimaciones del método [EcoLogits](https://ecologits.ai/latest/) (versión 0.12.0), que utiliza compar:IA, calculadas de nuevo el 16 de diciembre de 2026. Las hipótesis son las del método: tarjetas gráficas de 80 GB, 64 peticiones procesadas en paralelo, parámetros de 16 bits. El PUE utilizado es de 1,2.

| Tamaño del modelo | Tarjetas | Respuesta de 100 tokens | Respuesta de 400 tokens |
|---|---:|---:|---:|
| 8000 millones de parámetros | 1 | 0,009 Wh | 0,036 Wh |
| 24 000 millones | 1 | 0,011 Wh | 0,043 Wh |
| 70 000 millones | 4 | 0,066 Wh | 0,26 Wh |
| 123 000 millones | 4 | 0,091 Wh | 0,37 Wh |

Se desprenden tres palancas:

- **la longitud de la respuesta**: la energía es proporcional al número de tokens producidos, cuatro veces más para una respuesta cuatro veces más larga;
- **el tamaño del modelo**: un modelo de 70 000 millones de parámetros consume unas siete veces más que un modelo de 8000 millones, porque ocupa cuatro tarjetas en lugar de una;
- **el lugar**: para el modelo de 123 000 millones y 400 tokens, las emisiones debidas a la electricidad son de 0,015 g en Francia, frente a 0,12 g en Alemania y 0,14 g en Estados Unidos. En Francia, la fabricación de las tarjetas (0,032 g) pesa más que la electricidad. A escala mundial, la [asociación Green IT](https://greenit.eco/wp-content/uploads/2026/10/29092026-rapport-etude-2026-impacts-environnementaux-intelligence-artificielle-dans-le-monde-association-green-it-compressedpdf.pdf) (2026) atribuye el 92 % de los impactos de la IA en 2025 a la electricidad y el 7 % a la fabricación, con un reparto de los centros de datos de IA del 56 % en Estados Unidos y el 16 % en China: es el lugar de alojamiento el que decide cuál de los dos domina.

Estos valores son órdenes de magnitud para comparar opciones, no mediciones.

**EcoLogits solo contabiliza los tokens producidos.** Su [método](https://ecologits.ai/latest/methodology/llm_inference/) calcula la energía a partir del número de tokens producidos y del tamaño del modelo. Los tokens leídos no entran en él: instrucciones, documentos adjuntos, historial de la conversación. Sin embargo, consumen energía. En un modelo de 30 000 millones de parámetros, [Caravaca et al.](https://arxiv.org/abs/2511.05597) (2025) miden:

| Tokens leídos | Tokens producidos | Energía medida |
|---:|---:|---:|
| 100 | 100 | 0,0137 Wh |
| 900 | 100 | 0,08 Wh |
| 100 | 900 | 0,3 Wh |

Un token leído cuesta, por tanto, unas cuatro veces menos que un token producido. Pero un servicio puede enviar cientos de ellos por cada token producido. La consultora Nuageo aplicó EcoLogits a su propio uso diario de un asistente de IA generativa: contabilizó [189 tokens leídos por cada token producido](https://nuageo.fr/2026/11/mesurer-limpact-de-lia-generative-avec-les-donnees-quon-a/) (en francés), el 95 % de ellos releídos desde la caché del proveedor. Un contexto largo cuesta también por la memoria que ocupa en la tarjeta gráfica: reduce el número de peticiones procesadas en paralelo, lo que encarece cada una de ellas, según el mismo estudio. Para un servicio que envía contextos largos, la estimación de EcoLogits es, por tanto, un mínimo. El análisis del ciclo de vida de Mistral AI, que se refiere a un modelo de 123 000 millones de parámetros, publica de hecho unas emisiones veinticuatro veces más altas para una respuesta de 400 tokens, en parte por el lugar de los centros de datos que utiliza (pestaña [«Mistral AI»](#sources-mistral-ai)).

{{% /tab %}}

{{% tab tabName="Informar al usuario" id="Informer l'utilisateur" %}}

Perfiles implicados: Responsable del proyecto, Desarrollador

El 9.7 se refiere también al número de peticiones, y el usuario decide una parte de ellas. Mostrar un orden de magnitud de la energía de cada respuesta, como compar:IA, ayuda a elegir un modelo más pequeño o una pregunta más precisa. El [criterio 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) pide informar al usuario de las funcionalidades de gran impacto; una generación larga con un modelo grande es una de ellas.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Perfiles implicados: Desarrollador, Responsable del proyecto

El [RIA](https://ria.greenit.fr/) del Collectif GreenIT (en francés), catálogo de buenas prácticas para la utilización de la IA generativa, cubre la mayoría de las etapas de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre):

| Etapa | Fichas del RIA |
|---|---|
| 1. Modelo más pequeño | [0003](https://ria.greenit.fr/fr/fiches/RIA_0003-choisir-le-modele-le-plus-leger): el modelo más ligero que responda a la necesidad, elegido mediante comparación |
| 2. Longitud de las respuestas | [0009 «Minimizar el tamaño de las respuestas»](https://ria.greenit.fr/fr/fiches/RIA_0009-minimiser-la-taille-des-reponses) |
| 3. Llamada con una acción del usuario | [0014](https://ria.greenit.fr/fr/fiches/RIA_0014-optimiser-par-defaut-le-nombre-d-appels-et-le-modele.) y [0015](https://ria.greenit.fr/fr/fiches/RIA_0015-permettre-a-l%27utilisateur-d%27eviter-les-appels-a-l-ia.): una llamada que activa el usuario, con un botón que anuncia el recurso a la IA |
| 4. Caché de las respuestas | [0008](https://ria.greenit.fr/fr/fiches/RIA_0008-mettre-en-cache-les-resultats-des-requetes), que señala la dificultad: encontrar la clave de la caché en una pregunta en lenguaje natural |
| 5. Cuotas | [0017](https://ria.greenit.fr/fr/fiches/RIA_0017-mettre-en-place-un-mecanisme-de-quota): por ejemplo, 420 llamadas al día para una herramienta a la que se consulta como máximo una vez por minuto |
| 6. Alojamiento | [0004](https://ria.greenit.fr/fr/fiches/RIA_0004-choisir-un-modele-heberge-ou-le-kwh-a-un-impact-minimal), [0005](https://ria.greenit.fr/fr/fiches/RIA_0005-choisir-centre-de-donnees-avec-une-bonne-performance-environnementale) y [0006](https://ria.greenit.fr/fr/fiches/RIA_0006-choisir-un-hebergeur-avec-des-engagements-ambitieux): electricidad, PUE y WUE, compromisos del proveedor de alojamiento |
| 7. Estimar la energía | [0016](https://ria.greenit.fr/fr/fiches/RIA_0016-reporter-les-impacts-environnementaux-generes-par-l-ia): mostrar después de cada llamada una estimación de sus impactos |

Añade cuatro palancas:

- [0007](https://ria.greenit.fr/fr/fiches/RIA_0007-minimiser-le-nombre-de-requetes): obtener el resultado esperado con un mínimo de peticiones, cuidando la formulación de las instrucciones; su principio de validación fija como máximo 1,5 peticiones de media por resultado;
- [0013](https://ria.greenit.fr/fr/fiches/RIA_0013-maximiser-le-prompt-caching), el almacenamiento en caché de los prompts: repetir de forma idéntica las instrucciones comunes, en el mismo lugar del prompt, para que el proveedor las guarde en caché;
- [0010](https://ria.greenit.fr/fr/fiches/RIA_0010-regrouper-les-taches-a-effectuer): agrupar varias tareas en una sola petición, a costa de una caché menos eficaz;
- [0011](https://ria.greenit.fr/fr/fiches/RIA_0011-eviter-de-generer-des-images) y [0012](https://ria.greenit.fr/fr/fiches/RIA_0012-eviter-de-generer-des-videos): evitar generar imágenes y vídeos, mucho más costosos que el texto.

El RIA vincula ciertas fichas a criterios web en lugar de a la familia 9: relaciona, por ejemplo, el almacenamiento en caché con el 6.2, la caché del navegador, cuando corresponde al [criterio 7.1](../../backend/7-1_cache-serveur/).

{{% /tab %}}

{{% tab tabName="El estado de la técnica" id="L'état de l'art" %}}

Perfiles implicados: Responsable del proyecto, Data Scientist

El estudio [«{{< lang en >}}Power Hungry Processing{{< /lang >}}»](https://arxiv.org/abs/2311.16863) (FAccT 2024), citado en el [criterio 9.2](../9-2_methode-apprentissage/), mide precisamente el coste de la inferencia, para 1000 peticiones. Un modelo generativo polivalente cuesta en él órdenes de magnitud más que un modelo especializado para la misma tarea.

{{% /tab %}}

{{% tab tabName="Mistral AI" %}}

Perfiles implicados: Responsable del proyecto, Data Scientist

El [análisis del ciclo de vida](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/) que Mistral AI publicó el 22 de julio de 2025, presentado en el [criterio 9.3](../9-3_quantite-entrainement/#sources-afnor-spec-2314) para el conjunto del ciclo de vida, da también los impactos marginales de la inferencia: para una respuesta de 400 tokens de su asistente Le Chat, 1,14 gCO2eq, 45 mL de agua y 0,16 mg Sb eq. Estas cifras incluyen la fabricación de los servidores, pero no el entrenamiento.

El estudio se refiere a Mistral Large 2, un modelo de 123 000 millones de parámetros. Para un modelo de este tamaño alojado en Francia, EcoLogits estima 0,047 gCO2eq para la misma respuesta, fabricación incluida (pestaña [«Órdenes de magnitud»](#complement-ordres-de-grandeur)): veinticuatro veces menos. Las dos cifras no se comparan término a término: Mistral AI parte de los centros de datos que utiliza, cuyos procesadores están «situados a menudo en regiones en las que la electricidad tiene muchas emisiones de carbono». La diferencia recuerda, no obstante, que la estimación de EcoLogits es baja.

El estudio confirma también la etapa 1 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre): «un modelo diez veces más grande generará un impacto de un orden de magnitud superior al de un modelo más pequeño, y ello para una misma cantidad de tokens generados».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable del proyecto, Data Scientist

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026), en la ficha [**«{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), piden «{{< lang en >}}Optimize models and deployment processes for efficiency{{< /lang >}}». Para los modelos que suministran terceros, aceptan «{{< lang en >}}credible estimates{{< /lang >}}» cuando faltan los datos directos.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

El [código fuente](https://github.com/betagouv/ComparIA) de compar:IA se consultó, y las declaraciones se releyeron, el 16 de diciembre de 2026.

| Sitio | Declaración |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No aplicable |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | No aplicable |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No aplicable |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | Familia «Aprendizaje automático» al 100 % (autodiagnóstico de diciembre de 2025) |

DiaLog, el Museo de Arte de Nantes y FACE no utilizan modelos.

**compar:IA**, servicio del ministerio francés de Cultura, permite comparar dos modelos conversacionales y muestra la energía estimada de cada respuesta, con EcoLogits. Su [declaración de ecodiseño](https://arene.comparia.beta.gouv.fr/eco-design), del 26 de agosto de 2026, y su código muestran varias palancas de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre):

| Palanca | En compar:IA |
|---|---|
| Varios tamaños de modelos | «la presentación de modelos de tamaños y características diferentes» |
| Caché de las respuestas idénticas | Para la primera pregunta de una conversación: hasta 5 respuestas guardadas por par de modelo y pregunta, servidas una de cada dos veces para mantener la variedad, durante 48 horas después de la última solicitud. La caché está desactivada por defecto en el código y se activa por configuración |
| Cuotas | Por defecto en el código, 20 conversaciones por hora y por dirección, 5 como máximo con el mismo par de modelos. Cada sesión tiene también un presupuesto de 100 000 caracteres para los modelos más costosos y de 500 000 en total, que se pone a cero dos horas después del último mensaje. Un mismo mensaje largo (500 caracteres o más) solo puede enviarse 30 veces por hora, sumando todos los usuarios, lo que frena los envíos automatizados |
| Longitud de las respuestas | Límite de 16 384 tokens por respuesta |
| Información al usuario | Energía y emisiones estimadas, presentadas como un «orden de magnitud, no una medición directa» |

El límite de 16 384 tokens es alto, pero corresponde al uso: comparar las respuestas completas de los modelos. Un servicio que responde a una pregunta precisa puede fijarse un límite mucho más bajo.

En cuanto a la caché, el código se aparta de la declaración, que la califica de «temporal» y prevé medir su eficacia «sin prolongación indefinida». Cada solicitud reinicia las 48 horas, y es intencionado: «{{< lang en >}}popular prompts stay cached as long as they're asked{{< /lang >}}», precisa un comentario del código. Una pregunta que se plantea a menudo puede permanecer, por tanto, en caché indefinidamente. Una duración máxima contada desde el primer almacenamiento en caché, que las solicitudes no reinicien, cumpliría el compromiso.

La declaración reconoce también sus límites: no se conocen el hardware ni el centro de datos de cada proveedor, y el enrutamiento a través de prestadores dificulta la estimación. Su plan de mejora prevé «el seguimiento de la longitud de las preguntas y respuestas» y «la documentación de los proveedores, regiones y modelos realmente utilizados».

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Desarrollador, Data Scientist

- el [criterio 9.1](../9-1_necessite-entrainement/) (necesidad de un entrenamiento): la pregunta de la necesidad vale también para la inferencia;
- el [criterio 9.6](../9-6_compression-modeles/) (compresión de los modelos): un modelo comprimido ocupa menos tarjetas;
- el [criterio 7.1](../../backend/7-1_cache-serveur/) (caché de servidor): una respuesta reutilizada no cuesta casi nada;
- el [criterio 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (peticiones durante la introducción de datos): ninguna llamada al modelo con cada pulsación de tecla;
- el [criterio 8.6](../../hebergement/8-6_localisation/) (localización): el lugar de la inferencia fija la intensidad de carbono de la electricidad.

{{% /tab %}}
{{< /tabs >}}
