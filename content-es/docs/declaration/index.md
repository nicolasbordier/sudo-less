---
weight: 250
title: "Redactar mi declaración"
description: "Cómo redactar una declaración de ecodiseño RGESN y calcular su puntuación de avance: contenido obligatorio, modelos oficiales, fórmula de cálculo y ejemplos reales."
icon: "edit_document"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

La publicación de una **declaración de ecodiseño** es un requisito previo para poder afirmar que se aplica el [RGESN](../rgesn/): documenta, criterio por criterio, los esfuerzos realizados y permite calcular una **puntuación de avance**. Esta página explica cómo redactar la primera y calcular la segunda.

{{< tabs tabTotal="3">}}

{{% tab tabName="Redactar la declaración" id="Rédiger sa déclaration" %}}

El marco recomienda indicar, en la primera página de la declaración:

- El **nombre del servicio evaluado**, la fecha de redacción y la de la última actualización.
- La **lista de los criterios validados y no validados** (el número de la ficha práctica basta para identificarlos).
- La **puntuación de avance** del servicio (véase la pestaña «Calcular la puntuación de avance») y, si es posible, la puntuación calculada anteriormente y la puntuación que se desea alcanzar (por ejemplo, en un plazo de 2 años).
- El **plan de avance**: los compromisos asumidos y las acciones implantadas para reducir los impactos ambientales del servicio, en particular la reducción de la contribución a la obsolescencia de los dispositivos.
- Los **caminos críticos y unidades funcionales evaluados**: las funcionalidades principales del servicio deben formar parte de la muestra probada.
- La **documentación detallada** de la aplicación de cada criterio aplicable, en coherencia con las fichas prácticas del marco.

La declaración debería estar **fechada y actualizarse periódicamente**, idealmente con cada modificación significativa del servicio. Puede publicarse en el sitio del propio servicio o en el del organismo responsable, por ejemplo en el aviso legal, junto a una declaración de accesibilidad, o en una página específica.

**Modelos oficiales** (RGESN, DINUM/Arcep; en francés):

- Ejemplo de declaración en versión de texto: [.docx](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.docx), [.odt](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.odt), [.html](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_example.html)
- Herramienta de autoevaluación en hoja de cálculo, que permite a la vez redactar la declaración y calcular automáticamente la puntuación: [.xlsx](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.xlsx), [.ods](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.ods)

{{% /tab %}}

{{% tab tabName="Calcular la puntuación de avance" id="Calculer le score d'avancement" %}}

La puntuación de avance **no es un indicador de impacto ambiental**: es un indicador de seguimiento de la aplicación del marco, que permite a quien diseña un servicio medir de forma dinámica su progresión.

Cada criterio validado cuenta según la **ponderación de su nivel de prioridad**:

| Nivel de prioridad | Ponderación |
|---|---|
| Prioritario | × 1,5 |
| Recomendado | × 1,25 |
| Moderado | × 1,0 |

**Fórmula oficial:**

```
Puntuación = [Σ(criterios validados × ponderación) / Σ(criterios aplicables × ponderación)] × 100
```

Es decir, detallando cada nivel:

```
[(n.º criterios validados Prioritario × 1,5) + (n.º criterios validados Recomendado × 1,25) + (n.º criterios validados Moderado × 1,0)]
──────────────────────────────────────────────────────────────────────────────────────────────────────────────────── × 100
[(n.º criterios aplicables Prioritario × 1,5) + (n.º criterios aplicables Recomendado × 1,25) + (n.º criterios aplicables Moderado × 1,0)]
```

Puntos de atención para un cálculo fiable:

- Un criterio marcado como **«Aplicable a todos los servicios»** en su ficha práctica no debe contabilizarse **nunca** como «N/A», aunque su aplicación parezca difícil en el contexto del servicio evaluado.
- En caso de **validación parcial** de los medios de prueba de un criterio, este **no** debe considerarse validado.
- Las condiciones precisas de validación o de no aplicabilidad de cada criterio se detallan en las pestañas «Puesta en práctica» y «Medios de prueba o control» de su ficha RGESN: véanse las fichas [Estrategia](../rgesn/strategie/) y [Especificaciones](../rgesn/specifications/) de este sitio.

En la práctica, la [hoja de cálculo oficial](https://www.arcep.fr/fileadmin/user_upload/nos-sujets/environnement/rgesn_2024_ecodesign_declaration_tool.xlsx) aplica esta fórmula automáticamente a partir de las respuestas introducidas criterio por criterio: no es necesario, por tanto, calcular esta puntuación manualmente.

{{% /tab %}}

{{% tab tabName="Ejemplos reales" id="Exemples réels" %}}

Estas declaraciones públicas (en francés) permiten ver qué aspecto tienen una puntuación de avance y una documentación por criterio realmente publicadas:

- [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda): declaración completa criterio por criterio, con criterios no validados que se asumen como tales, citada varias veces en las fichas de este sitio (por ejemplo, en los criterios [2.2](../rgesn/specifications/2-2_anciens-terminaux/), [2.3](../rgesn/specifications/2-3_connexion-bas-debit/) y [2.5](../rgesn/specifications/2-5_terminaux-affichage/)).
- [SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (polo ministerial de Ecología): declaración con una correspondencia detallada con los ODS y ejemplos de retirada de funcionalidades poco utilizadas.
- [DiaLog](https://dialog.beta.gouv.fr/ecoconception) (beta.gouv.fr): declaración pública con justificación de la necesidad del servicio y consideración explícita de las limitaciones de accesibilidad y de conectividad degradada.
- [Territoires en Transitions](https://beta.gouv.fr/startups/territoires-en-transitions.html) (beta.gouv.fr, impulsado por la ADEME): revisión de ecodiseño integrada en el ritmo de los sprints en lugar de una auditoría puntual aislada.

Para situar un servicio incluso antes de redactar una declaración completa, [NumEcoDiag](https://ecoresponsable.numerique.gouv.fr/ressources/documents-reference/referentiel-general-ecoconception/numecodiag/) (MiNumEco/DINUM, extensión de navegador gratuita, en francés) permite una autoevaluación rápida de los 79 criterios (versión de 2022) y genera un distintivo HTML y una exportación CSV reutilizable como punto de partida.

{{% /tab %}}

{{< /tabs >}}
