---
weight: 400
title: "3.4 - Actualizaciones correctivas de los equipos"
description: "Criterio 3.4 del RGESN: por qué y cómo garantizar la disponibilidad de actualizaciones correctivas durante toda la vida útil prevista de los equipos vinculados al servicio (IoT, objetos conectados)."
icon: "security_update_good"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Garantiza el servicio digital la disponibilidad de actualizaciones correctivas durante toda la vida útil prevista de los equipos y del software vinculados al servicio?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Arquitectura |
| **Criterio** | 3.4 |
| **Fase** | Diseño |
| **Prioridad** | Prioritario |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A para los servicios digitales que no se comercializan con un dispositivo asociado |
| **Perfiles implicados** | Responsable del proyecto, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.4/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

La obsolescencia del software comercializado con un equipo vinculado a un servicio digital (por ejemplo: sistema operativo, software de un objeto conectado, asistentes de voz…) hace a menudo que el equipo quede inutilizable, cuando su vida útil podría prolongarse si el software se mantuviera más tiempo. Esto adquiere una importancia especial en el contexto del desarrollo del internet de las cosas (IoT), caracterizado por equipos conectados que necesitan un mantenimiento continuo para garantizar su funcionamiento óptimo, su seguridad y su interoperabilidad. El objetivo es, por tanto, limitar la contribución a la obsolescencia de los equipos vinculados al servicio, garantizando la disponibilidad de actualizaciones correctivas durante toda su vida útil prevista.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Mantener el servicio digital durante toda la vida prevista del equipo. Esto implica prever una infraestructura de soporte adecuada, recursos técnicos y financieros, y una planificación del mantenimiento a largo plazo, en coherencia con la vida útil estimada del hardware. Por ejemplo, se incluyen aquí los equipos específicos y los objetos conectados (IoT).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio, indicar la duración del mantenimiento del servicio en la declaración de ecodiseño y comprobar que las actualizaciones están efectivamente disponibles durante toda la vida útil de los equipos asociados.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Responsable del proyecto, Arquitecto de software

**1. Fijar la vida útil prevista del equipo** y después el periodo de soporte que se deriva de ella. El [Reglamento de Ciberresiliencia](#sources-cadre-reglementaire-europeen) (artículo 13, apartado 8) pide que el periodo de soporte refleje el tiempo durante el cual se espera que se utilice el producto, con un mínimo de cinco años, salvo si el producto debe servir menos tiempo. Partir del periodo de uso esperado por parte de los usuarios, no de la fecha de salida del modelo siguiente.

**2. Inventariar los componentes de software y su fin de soporte.** El periodo prometido no puede superar el de los componentes que reciben los parches: núcleo, distribución, bibliotecas, kit de desarrollo del fabricante del chip. El mismo artículo autoriza, de hecho, a tener en cuenta el soporte de los componentes de terceros que garantizan las funciones esenciales. La API de [endoflife.date](https://endoflife.date/), que también cita el [criterio 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts), da estas fechas:

```sh
curl -s https://endoflife.date/api/v1/products/yocto/ \
  | jq -r '.result.releases[] | select(.isLts) | "\(.name)  fin del soporte: \(.eolFrom)"'
```

Por ejemplo, para un objeto con Linux embebido comercializado en diciembre de 2026 con ocho años de soporte prometido, es decir, hasta diciembre de 2034 (fechas consultadas el 12 de diciembre de 2026):

| Componente | Última versión LTS | Fin de soporte |
|---|---|---|
| Yocto Project | 6.0 | abril de 2030 |
| Núcleo Linux | 6.18 | diciembre de 2028 |

Ambos terminan antes del compromiso. Hay que prever, por tanto, y presupuestar, al menos una migración a la versión LTS siguiente, o elegir componentes con un soporte más largo. El proyecto [Civil Infrastructure Platform](https://www.cip-project.org/about/linux-kernel-core-packages) (Linux Foundation) mantiene, por ejemplo, núcleos «Super-Long-Term Stable» durante diez años, pero solo para los subsistemas y controladores elegidos por sus miembros.

**3. Reservar los medios**, como pide la puesta en práctica: quién vigila las vulnerabilidades de los componentes inventariados, quién produce y prueba los parches, con qué presupuesto anual y hasta qué fecha. La distribución de los parches tiene también un coste duradero: el Reglamento de Ciberresiliencia (artículo 13, apartado 9) impone que cada actualización de seguridad siga disponible al menos diez años después de su publicación, o hasta el fin del soporte si es más tarde.

**4. Probar cada parche en la revisión de hardware más antigua todavía en servicio.** Un parche que ya no cabe en la memoria flash, o que ralentiza el equipo, crea la obsolescencia que el criterio quiere evitar. Entregar las correcciones por separado de las evoluciones ([criterio 3.5](../3-5_dissociation-mises-a-jour/)) y, si es posible, de forma incremental ([criterio 3.6](../3-6_mises-a-jour-incrementielles/)).

**5. Preparar el fin del soporte** desde el diseño: una última actualización que deje el equipo utilizable sin los servidores del fabricante, y una API abierta a terceros ([criterio 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre)). El Reglamento de Ciberresiliencia (artículo 13, apartado 19) pide además avisar al usuario cuando se llegue al fin del soporte, si es técnicamente posible.

**6. Documentar** en la declaración de ecodiseño, como pide el medio de prueba: la fecha de fin de soporte de cada modelo, al menos el mes y el año, que el Reglamento de Ciberresiliencia obliga a indicar en la compra; los componentes que la condicionan; la dirección de un registro fechado de las actualizaciones publicadas, que permita comprobar que siguen disponibles; y el plan de fin de soporte.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="Marco normativo europeo" id="Cadre réglementaire européen" %}}

Perfiles implicados: Responsable del proyecto, Responsable de RSE/sostenibilidad digital

Este criterio coincide, sin citarlos, con tres textos europeos que imponen una obligación legal allí donde el RGESN formula una recomendación:

- El [Reglamento de Ciberresiliencia](https://digital-strategy.ec.europa.eu/es/policies/cyber-resilience-act) ([Reglamento (UE) 2024/2847](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32024R2847), en vigor desde el 10 de diciembre de 2024 y plenamente aplicable el 11 de diciembre de 2027) impone a los fabricantes de productos con elementos digitales que proporcionen **actualizaciones de seguridad gratuitas durante un periodo mínimo de 5 años** tras la comercialización, o durante la vida útil prevista del producto si es más corta.
- La [Directiva (UE) 2019/771](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32019L0771) sobre la compraventa de bienes impone, para todo bien con elementos digitales, proporcionar las **actualizaciones necesarias para mantener la conformidad** durante el tiempo que el consumidor pueda razonablemente esperar, sin cuantificarlo.
- Para los smartphones y las tabletas, el [Reglamento (UE) 2023/1670](https://eur-lex.europa.eu/legal-content/ES/TXT/?uri=CELEX:32023R1670) sobre el diseño ecológico, aplicable desde el 20 de junio de 2025, cuantifica este periodo: un fabricante que publique actualizaciones del sistema operativo debe ponerlas a disposición de forma gratuita para todas las unidades del modelo **hasta al menos 5 años después del final de su comercialización**, y los parches de seguridad, a más tardar cuatro meses después de la publicación del parche en el sistema de origen.

Estos textos se complementan: el Reglamento de Ciberresiliencia se centra en las actualizaciones de **seguridad**; la Directiva sobre la compraventa de bienes, en el mantenimiento de la **conformidad**; y el Reglamento 2023/1670, en el periodo de disponibilidad en los dispositivos móviles. Documentar su cumplimiento en la declaración de ecodiseño ayuda a responder a los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle), sin sustituirlos: el periodo de mantenimiento debe cubrir toda la vida útil prevista del equipo.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No aplicable»**, sin más justificación. Es el caso de exclusión que prevé la casilla «Aplicabilidad»: FACE es un servicio web, que se comercializa sin ningún dispositivo asociado.

En cuanto al hardware para el gran público, [Fairphone](https://www.fairphone.com/software-longevity) publica el historial de actualizaciones de cada modelo. El Fairphone 3, lanzado en 2019, recibió su última actualización en junio de 2026, casi siete años después. El Fairphone 5 (2023) tiene garantizados al menos ocho años, con cinco actualizaciones principales de Android. Google (Pixel 8, octubre de 2023) y Samsung (Galaxy S24, enero de 2024) han elevado desde entonces su propio compromiso a **7 años** de actualizaciones.

Los altavoces SoundTouch de Bose, que también cita el [criterio 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre), muestran la etapa 5 de la [«Puesta en práctica»](#complement-mise-en-oeuvre) aplicada al final de la vida y no desde el diseño. Bose publicó su API local el 7 de enero de 2026 y actualizó la aplicación para que los controle sin sus servidores, antes del cierre de su nube el 6 de mayo de 2026. Los altavoces siguen siendo utilizables, pero ya no reciben actualizaciones de seguridad.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

- el [criterio 1.10](../../strategie/1-10_api-materiel/) (API abiertas para el hardware): unas API que permiten a otros tomar el relevo tras el fin del soporte;
- el [criterio 3.5](../3-5_dissociation-mises-a-jour/) (disociación de las actualizaciones): unos parches entregados sin las evoluciones;
- el [criterio 3.6](../3-6_mises-a-jour-incrementielles/) (actualizaciones incrementales): unos parches que solo transfieren lo que cambia;
- el [criterio 2.2](../../specifications/2-2_anciens-terminaux/) (dispositivos antiguos): el tiempo durante el cual el equipo sigue siendo utilizable.

{{% /tab %}}
{{< /tabs >}}
