---
weight: 400
title: "9.4 - Datos de aprendizaje limitados a lo necesario"
description: "Criterio 9.4 del RGESN: reutilizar conjuntos de datos existentes, medir la cantidad de datos realmente útil con una curva de aprendizaje y aplicar caché, compresión y periodos de conservación a los datos de entrenamiento."
icon: "dataset"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-10-31"
draft: false
toc: true
---

---

## ¿Limita el servicio digital la cantidad de datos utilizados para la fase de aprendizaje a lo estrictamente necesario?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Algoritmia |
| **Criterio** | 9.4 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Baja |
| **Aplicabilidad** | N/A si el servicio digital no incluye una fase de entrenamiento |
| **Perfiles implicados** | Data Scientist, Arquitecto de software, Responsable de RSE/sostenibilidad digital, Responsable de protección de datos, Desarrollador |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Se trata de preguntarse por los datos recogidos y de minimizar los impactos ambientales asociados a su recogida y a su tratamiento para la fase de entrenamiento, dando preferencia a datos existentes y limitando la recogida de nuevos datos. Este criterio es pertinente para la fase de aprendizaje, caracterizada la mayoría de las veces por una fuerte obsolescencia de las bases de datos utilizadas.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Procurar reutilizar, si es posible, datos existentes (en particular, libres de derechos) a fin de limitar la recogida de nuevos datos y la potencia de cálculo necesaria para el análisis incremental de datos. Cuestionar la huella ambiental de la adquisición de nuevo hardware de almacenamiento frente a la de la descarga sistemática de los datos cuando sea necesario.

Procurar limitar la captación de nuevos datos para la fase de aprendizaje.

Aplicar los criterios 7.1 y 7.2 para la implantación de caché, de compresión y de política de gestión para los datos de la fase de aprendizaje.

Como subraya el informe de la CNIL «{{< lang fr >}}Données, Empreinte et Libertés{{< /lang >}}» (2023), ciertos imperativos de respeto de la vida privada y objetivos de ecodiseño coinciden.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Utilizar bases de datos existentes para el entrenamiento del servicio digital. Comprobar que la recogida de datos está minimizada y mencionar los métodos aplicados en la declaración de ecodiseño del servicio digital.

Examinar también la aplicación de los criterios 7.1 y 7.2 para la implantación de caché, de compresión y de política de gestión para los datos utilizados en la fase de aprendizaje.

El criterio se valida si el servicio utiliza, siempre que sea posible, bases de datos existentes y aplica los criterios 7.1 y 7.2 en la fase de aprendizaje, documentando al mismo tiempo su gestión de datos, y la inclusión de los retos de sobriedad, en su declaración de ecodiseño.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Data Scientist, Desarrollador

**1. Buscar datos existentes antes de recogerlos**: conjuntos abiertos de [data.gouv.fr](https://www.data.gouv.fr/) (el portal francés de datos abiertos), catálogos de conjuntos de datos para el aprendizaje (la pestaña [«RIA (GreenIT)»](#sources-ria-greenit) cita varios), datos que ya posee el servicio.

**2. Trazar la curva de aprendizaje** de la pestaña [«¿Cuántos datos bastan?»](#complement-combien-de-donnees-suffisent), para conocer la cantidad útil.

**3. Recoger solo los campos que sirven al modelo**, con el [criterio 1.6](../../strategie/1-6_collecte-donnees/) y el responsable de protección de datos. Un campo que no mejora la precisión no tiene cabida en el conjunto de entrenamiento.

**4. Descargar una vez y reutilizar después.** Las bibliotecas guardan los conjuntos de datos en una caché local: `data_home` en scikit-learn, `HF_HOME` en las bibliotecas de Hugging Face. Compartir esta caché entre los ensayos y los miembros del equipo evita descargar los mismos datos en cada entrenamiento ([criterio 7.1](../../backend/7-1_cache-serveur/)).

**5. Comprimir y fechar los conjuntos de entrenamiento**: un formato comprimido como Parquet para el almacenamiento, un periodo de conservación para cada versión y la supresión de las versiones que ya no sirven ([criterio 7.2](../../backend/7-2_durees-conservation/)).

**6. Documentar** en la declaración de ecodiseño: los conjuntos reutilizados, los datos recogidos y por qué, la cantidad elegida y la regla de conservación.

{{% /tab %}}

{{% tab tabName="¿Cuántos datos bastan?" id="Combien de données suffisent ?" %}}

Perfiles implicados: Data Scientist

La precisión no aumenta en proporción a los datos. Prueba realizada el 16 de diciembre de 2026 en el conjunto **20 Newsgroups**, con el modelo Naive Bayes y los ajustes del [criterio 9.2](../9-2_methode-apprentissage/). El modelo se entrena con una parte creciente de los textos, los primeros del conjunto, ya mezclado, y la representación TF-IDF se rehace solo con esos textos, como si no se dispusiera de más:

| Parte de los datos | Textos | Precisión |
|---:|---:|---:|
| 10 % | 1131 | 57,5 % |
| 25 % | 2828 | 64,9 % |
| 50 % | 5657 | 69,0 % |
| 75 % | 8485 | 70,2 % |
| 100 % | 11 314 | 71,4 % |

La segunda mitad de los datos solo aporta 2,4 puntos. Si el nivel de satisfacción fijado en el [criterio 9.1](../9-1_necessite-entrainement/) es del 68 %, basta la mitad de los textos: la mitad de datos que recoger, almacenar y tratar.

Esta curva de aprendizaje se traza antes de cualquier nueva recogida, con los datos ya disponibles. Si es plana, recoger más no servirá.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Perfiles implicados: Data Scientist, Arquitecto de software

El [RIA](https://ria.greenit.fr/) del Collectif GreenIT (en francés), en su ficha [0020 «Minimizar el tamaño de los conjuntos de datos de entrenamiento»](https://ria.greenit.fr/fr/fiches/RIA_0020-minimiser-la-taille-des-jeux-de-donnees-d-entrainement), no admite ningún entrenamiento sin haber evaluado el tamaño y la calidad del conjunto de datos. Cita conjuntos abiertos que pueden reutilizarse antes de recoger datos: los de Kaggle, de Hugging Face y de TensorFlow, y el portal de datos abiertos de la ADEME.

{{% /tab %}}

{{% tab tabName="CNIL" %}}

Perfiles implicados: Responsable de protección de datos, Data Scientist

El informe que cita el RGESN es el noveno cuaderno «Innovation et prospective» de la CNIL, [**«{{< lang fr >}}Données, empreinte et libertés{{< /lang >}}»**](https://www.cnil.fr/sites/cnil/files/2023-07/cnil_cahier_ip9_0.pdf) (junio de 2023, en francés). Muestra que varios principios del RGPD reducen también la huella: la **minimización** de los datos, la limitación de los **periodos de conservación** y la limitación de las **finalidades**. El **responsable de protección de datos** y el data scientist persiguen aquí, por tanto, el mismo objetivo.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Data Scientist, Responsable de RSE/sostenibilidad digital

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) piden, en el criterio de éxito «{{< lang en >}}AI and data collection{{< /lang >}}» de la ficha [**«{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), conjuntos de datos «{{< lang en >}}no larger than necessary for the task{{< /lang >}}».

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 16 de diciembre de 2026.

| Sitio | Declaración |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No aplicable |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | No aplicable |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No aplicable |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | Familia «Aprendizaje automático» al 100 % (autodiagnóstico de diciembre de 2025) |

**compar:IA** está del lado de quienes suministran los datos. Las preguntas planteadas y los votos se publican con una licencia abierta en [data.gouv.fr](https://www.data.gouv.fr/datasets/compar-ia) y en [Hugging Face](https://huggingface.co/datasets/ministere-culture/comparia-fr-arena), donde el acceso requiere una cuenta y la aceptación de condiciones. Según la ficha del conjunto en Hugging Face, están excluidas las conversaciones en las que una detección automática ha encontrado datos personales. El servicio presenta estos datos como un recurso para mejorar las IA conversacionales en francés. Para un servicio que quiere adaptar un modelo al francés, es un conjunto existente que reutilizar en lugar de una recogida que emprender.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Data Scientist, Responsable de protección de datos

- el [criterio 1.6](../../strategie/1-6_collecte-donnees/) (recogida de datos): la misma minimización, para todo el servicio;
- los criterios [7.1](../../backend/7-1_cache-serveur/) (caché de servidor) y [7.2](../../backend/7-2_durees-conservation/) (periodos de conservación), que el 9.4 pide aplicar a los datos de entrenamiento;
- el [criterio 9.3](../9-3_quantite-entrainement/) (cantidad de entrenamiento): menos datos es también menos cálculo.

{{% /tab %}}
{{< /tabs >}}
