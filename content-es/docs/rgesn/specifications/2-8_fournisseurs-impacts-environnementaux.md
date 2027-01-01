---
weight: 800
title: "2.8 - Proveedores e impactos ambientales"
description: "Criterio 2.8 del RGESN: por qué y cómo exigir a los proveedores un proceso de reducción de sus impactos ambientales."
icon: "handshake"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## ¿Exige el servicio digital a sus proveedores que garanticen un proceso de reducción de sus impactos ambientales?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Especificaciones |
| **Criterio** | 2.8 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital no recurre a proveedores externos |
| **Perfiles implicados** | Responsable de alianzas, Responsable de RSE/sostenibilidad digital, Responsable del proyecto |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.8/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Un proyecto rara vez se realiza con un alcance cubierto totalmente dentro de la organización. Durante el proyecto se movilizan numerosos recursos externos, que deben estar alineados con el planteamiento. El ecodiseño de un servicio digital debería apoyarse en la responsabilidad ambiental de toda la cadena de valor, incluidos los proveedores externos. Es esencial velar por que los proveedores adopten un enfoque de reducción de sus impactos ambientales.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Identificar los recursos necesarios y asociarles exigencias ambientales. El alcance del proceso se refiere al diseño del servicio digital (no al propio proveedor).

Consultar los siguientes documentos:

- {{< lang fr >}}Guide pratique pour des achats numériques responsables{{< /lang >}} (guía práctica francesa de compras digitales responsables, PDF, 2 MB);
- ISO 20400, Compras sostenibles. Directrices, norma internacional publicada en abril de 2017 por la ISO, que da recomendaciones para alcanzar objetivos de responsabilidad social a lo largo de toda la cadena de suministro.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si las características ambientales de los proveedores para el diseño del servicio digital se tienen en cuenta en la política de compras o de colaboración del servicio, con vistas a los impactos ambientales asociados, y se documentan en la declaración de ecodiseño.

Podrán considerarse, en particular, las recomendaciones de la {{< lang fr >}}Guide pratique pour des achats numériques responsables{{< /lang >}} y/o la norma ISO 20400.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable de alianzas, Responsable del proyecto

**1. Enumerar los proveedores que intervienen en el diseño del servicio**, ya que el criterio se refiere al diseño y no al proveedor en su conjunto: proveedores de desarrollo y de diseño, mantenimiento externalizado, proveedor de alojamiento ([criterio 8.1](../../hebergement/8-1_demarche-hebergeur/)), servicios de terceros integrados ([criterio 2.10](../2-10_services-tiers/)), proveedores de hardware.

**2. Traducir las exigencias en cláusulas verificables**, vinculadas a los criterios del RGESN y no a compromisos generales. Por ejemplo:

| Proveedor | Exigencia | Prueba esperada | Control |
|---|---|---|---|
| Desarrollo | aplicar el RGESN a los entregables | autoevaluación actualizada en cada versión principal | aceptación |
| Desarrollo | presupuesto de peso y de peticiones por pantalla ([criterio 6.1](../../frontend/6-1_poids-requetes-ecran/)) | control bloqueante en integración continua | cada entrega |
| Mantenimiento externalizado | compatibilidad con los dispositivos y navegadores antiguos ([criterios 2.2](../2-2_anciens-terminaux/) y [2.4](../2-4_anciennes-versions-os/)) | informe de pruebas | revisión anual |
| Proveedor de alojamiento | indicadores publicados: PUE, WUE, origen de la electricidad ([criterios 8.3](../../hebergement/8-3_pue/) a [8.5](../../hebergement/8-5_electricite-renouvelable/)) | valores anuales por emplazamiento | renovación del contrato |
| Hardware | ecoetiqueta ([«Herramientas de evaluación de proveedores»](#complement-outils-devaluation-fournisseurs)) | certificado | recepción |

**3. En un contrato público, convertirlo en un criterio de adjudicación**, ahora obligatorio en Francia (véase [«Guía práctica / ISO 20400»](#sources-guide-pratique-iso-20400)). Puntuar el método que propone el candidato para esta prestación: cómo aplicará el RGESN y con qué herramientas de medición.

**4. Seguir la ejecución**: la prueba esperada forma parte de los entregables, igual que el código, y una exigencia incumplida se trata como una anomalía de aceptación.

**5. Documentar** en la declaración de ecodiseño los proveedores afectados, las exigencias impuestas a cada uno y su estado, como pide el medio de prueba.

{{% /tab %}}

{{% tab tabName="Herramientas de evaluación de proveedores" id="Outils d'évaluation fournisseurs" %}}

Perfiles implicados: Responsable de alianzas, Responsable de RSE/sostenibilidad digital

Para objetivar el enfoque ambiental de un proveedor en lugar de fiarse de una declaración de intenciones:

- [EcoVadis](https://ecovadis.com/) es la plataforma de calificación de RSE de la cadena de suministro más utilizada (más de 130 000 empresas evaluadas en 180 países): una puntuación sobre 21 criterios repartidos en 4 temas (medio ambiente, social, ética, compras responsables), con medallas, permite comparar objetivamente varios proveedores candidatos en una licitación. En un contrato público francés, esta nota no puede servir por sí sola de criterio de adjudicación (véase la pestaña [«Guía práctica / ISO 20400»](#sources-guide-pratique-iso-20400)).
- Para el hardware en concreto, las ecoetiquetas [TCO Certified](https://tcocertified.com/) y [EPEAT](https://www.epeat.net/) evalúan el ciclo de vida completo de los equipos (eficiencia energética, sustancias peligrosas, durabilidad) y dan un criterio de selección verificable por un tercero en lugar de una simple declaración del proveedor.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Guía práctica / ISO 20400" id="Guide pratique / ISO 20400" %}}

Perfiles implicados: Responsable de alianzas, Responsable del proyecto

El texto del criterio remite explícitamente a dos recursos:

- la [{{< lang fr >}}Guide pratique pour des achats numériques responsables{{< /lang >}}](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/) (en francés; Dirección de Compras del Estado, INR, Ministerio de Transición Ecológica, DINUM), que ofrece fichas prácticas por segmento de compra (material ofimático, soluciones de impresión, redes y telecomunicaciones, infraestructuras y nube, servicios intelectuales, software) directamente trasladables a cláusulas de licitación;
- la norma [ISO 20400 «Compras sostenibles. Directrices»](https://www.iso.org/standard/63026.html) (2017), norma de referencia no certificable que estructura una política de compras que integra las cuestiones ambientales, sociales y económicas a lo largo de toda la cadena de suministro.

**Para un comprador público francés, ya no es opcional.** El artículo 35 de la ley francesa {{< lang fr >}}Climat et résilience{{< /lang >}} se aplica desde el 21 de agosto de 2026 (decreto n.º 2022-767 del 2 de mayo de 2022). Impone al menos un criterio de adjudicación que tenga en cuenta las características ambientales de la oferta (artículo L2152-7 del código francés de contratación pública). Solo quedan excluidos los contratos de defensa o de seguridad. La [ficha de la dirección de asuntos jurídicos del Ministerio de Economía francés](https://www.economie.gouv.fr/files/files/directions_services/daj/media-document/Fiches_oui_non_article_35_loi_climat_resilience.pdf) (en francés) pide «vincular las exigencias a las prestaciones o a sus condiciones de ejecución, y no a la política general de la empresa». El tribunal administrativo de Caen lo recordó respecto a un criterio ambiental (3 de agosto de 2026, n.º 2602552). Las preguntas de la ficha P2i que se presenta a continuación se prestan a ello.

Para un servicio digital, la ficha [«Prestations Intellectuelles (P2i)»](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/fiches-pratiques/prestations-intellectuelles/) (en francés, servicios intelectuales) es la más directamente aplicable: cubre las prestaciones de desarrollo y de TMA (mantenimiento externalizado de aplicaciones), exactamente el tipo de proveedor al que se refiere el [caso práctico de FACE](#plus-loin-retours-dexperience). Propone un método en cuatro tiempos (normativa existente, consulta previa a los operadores económicos, ejemplos de cláusulas adaptables, ejemplo de cuestionario) y aporta preguntas tipo directamente reutilizables en una licitación, por ejemplo: «¿Están formados en las buenas prácticas de diseño responsable de servicios digitales los empleados asignados a la realización de las prestaciones?» o «¿Aplica buenas prácticas que permitan garantizar un diseño responsable de los servicios digitales objeto del proyecto de compra?».

Para el segmento «Material ofimático», la guía propone una palanca más directa que un cuestionario: exigir una **ecoetiqueta reconocida** en el pliego de condiciones, más fácil de comprobar que una declaración de intenciones. A las etiquetas de la pestaña [«Herramientas de evaluación de proveedores»](#complement-outils-devaluation-fournisseurs) se suma [Blue Angel](https://www.blauer-engel.de/en) (Ángel Azul), la ecoetiqueta alemana que cubre también los equipos informáticos y de oficina.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Responsable del proyecto, Responsable de alianzas

El criterio 2.8 coincide con la [recomendación n.º 5 de la familia Especificaciones](https://gr491.isit-europe.org/en/?famille=specifications&num_reco=5) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Preparar el seguimiento del ciclo de vida del proyecto y de los indicadores de rendimiento / beneficio de la tecnología digital responsable», que plantea la pregunta casi en los mismos términos: «En el proceso de compra (licitación), ¿se piden a los proveedores externos exigencias de compromiso con la tecnología digital responsable?», un criterio clasificado como «Imprescindible» por el GR491.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Responsable de alianzas, Responsable de RSE/sostenibilidad digital, Responsable del proyecto

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) dedican al tema una recomendación específica, [**«{{< lang en >}}Work with suppliers to improve sustainability{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#work-with-suppliers-to-improve-sustainability): aplicar principios de sostenibilidad en la selección y la gobernanza de los proveedores, con políticas claras de verificación y evaluación de los posibles socios, y hacer públicas estas colaboraciones y su impacto colectivo.

Otra recomendación, [**«{{< lang en >}}Use sustainable hosting{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), completa el criterio en cuanto al hardware. Su criterio de éxito «{{< lang en >}}Equipment longevity{{< /lang >}}» precisa: «{{< lang en >}}New hardware should be sourced from suppliers that commit to device longevity, patching, and repair options.{{< /lang >}}» Un proveedor de hardware solo es una buena elección si se compromete con la vida útil y la reparabilidad de sus productos.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**, con una justificación que nombra con precisión al proveedor afectado: «Hasta la fecha no se ha identificado ninguna disposición coherente con la guía práctica de compras digitales responsables con el proveedor de servicios CGI, que se encarga del TMA (mantenimiento externalizado de aplicaciones) del producto FACE.»

En este caso, el servicio tiene un proveedor de mantenimiento externalizado claramente identificado, lo que hace que el criterio sea directamente aplicable (una cláusula ambiental que añadir en la próxima renovación del contrato), a diferencia de los servicios cuyos proveedores son más difusos o están mal inventariados.

El [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) señala un límite organizativo distinto, y marca el criterio como «En curso de validación»: «este proceso debería definirse a nivel de Nantes Métropole y aplicarse al conjunto de los proyectos», una constatación que coincide con el [criterio 2.10](../2-10_services-tiers/) en este mismo servicio (justificado de forma idéntica). A diferencia del caso de FACE, donde el proveedor está identificado pero falta la cláusula, aquí falta la **propia gobernanza**: sin una política de compras definida a nivel de la administración local, cada proyecto se ve obligado a reinventarla por su cuenta.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Responsable de alianzas, Responsable de RSE/sostenibilidad digital

- el [criterio 2.10](../2-10_services-tiers/) (servicios de terceros): el mismo proceso para los servicios integrados en el producto;
- el [criterio 8.1](../../hebergement/8-1_demarche-hebergeur/) (compromiso del proveedor de alojamiento): el proveedor de alojamiento suele ser el primero que hay que evaluar;
- el [criterio 8.2](../../hebergement/8-2_gestion-equipements/) (equipos del proveedor de alojamiento): la gestión del hardware, una pregunta que plantear a cada proveedor de infraestructura;
- el [criterio 1.5](../../strategie/1-5_objectifs-environnementaux/) (objetivos ambientales): los objetivos del servicio se extienden a los proveedores.

{{% /tab %}}
{{< /tabs >}}
