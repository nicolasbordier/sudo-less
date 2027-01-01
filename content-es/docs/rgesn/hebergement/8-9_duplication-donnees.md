---
weight: 900
title: "8.9 - Duplicación de los datos según la necesidad"
description: "Criterio 8.9 del RGESN: fijar un nivel de servicio (SLA, RPO, RTO) por funcionalidad, elegir la estrategia de recuperación más ligera que lo respete, duplicar solo los datos críticos y hacer copias de seguridad incrementales."
icon: "content_copy"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Duplica el servicio digital los datos únicamente cuando es necesario?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.9/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.9 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no utiliza alojamiento |
| **Perfiles implicados** | Responsable de alojamiento, Ingeniero de almacenamiento de datos, Responsable de seguridad informática, Arquitecto/Ingeniero de sistemas |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.9/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Reducir los recursos informáticos y los recursos de almacenamiento utilizados.

Se trata de plantearse la pregunta del nivel de servicio adecuado con respecto a la necesidad. Cuanto más alta es la tasa de disponibilidad solicitada, más moviliza una infraestructura costosa desde el punto de vista económico y ambiental.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

No duplicar sistemáticamente todos los datos, sino identificar los datos que es necesario duplicar (datos críticos o datos muy solicitados, por ejemplo). Hay que encontrar un equilibrio entre la seguridad (para evitar las pérdidas de datos) y la diseminación (tener demasiados en todas partes).

Preguntarse por la pertinencia de la redundancia del servicio, para establecer su dosis adecuada. ¿Es crítico que una de las funcionalidades del servicio no esté disponible durante cierto tiempo?

- El Backup & Restore es lo más barato, perfectamente adaptado a las aplicaciones que tienen un RTO (Recovery Time Objective) o un RPO (Recovery Point Objective) de unas horas.
- El Pilot Light, es decir, por ejemplo, una base de datos «en espejo» / duplicada, pero con máquinas virtuales apagadas. Procedimiento algo más caro que un Backup & Restore, funciona para la mayoría de las aplicaciones que no tienen exigencias extremas de SLA (Service Level Agreement) (inferiores a 1 hora).
- El Warm Standby, cuando las VM ya están en funcionamiento pero con una escalabilidad limitada, casi en tiempo real pero potencialmente con una calidad ligeramente degradada si hay un incidente.
- El Hot Standby multisitio: resiliencia total para SLA (Service Level Agreements) en tiempo real. No se tolera ninguna pérdida de servicio, pero esto tiene necesariamente un coste.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio, comprobar la presencia de un SLA (Service Level Agreement) ajustado según las necesidades.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto/Ingeniero de sistemas, Ingeniero de almacenamiento de datos

**1. Fijar el nivel de servicio por funcionalidad**, con las áreas de negocio, como pide el GR491. Por ejemplo, para adaptar:

| Funcionalidad | Disponibilidad | RPO | RTO | Estrategia |
|---|---|---|---|---|
| Consulta pública | 99,5 % | 24 h | 4 h | Copia de seguridad y restauración |
| Introducción de expedientes | 99,9 % | 1 h | 1 h | Pilot Light |
| Pago, emergencia | 99,99 % | Ninguna pérdida | Unos minutos | Warm o Hot Standby |

**2. Duplicar solo lo que lo justifica.** Las cachés, las miniaturas y las exportaciones pueden volver a calcularse: no necesitan ni replicación ni copia de seguridad.

**3. Hacer copias de seguridad incrementales**, con deduplicación y un periodo de conservación. Con restic, por ejemplo:

```sh
restic backup /srv/datos
restic forget --keep-daily 7 --keep-weekly 4 --keep-monthly 12 --prune
```

En cada copia de seguridad solo se envían los bloques modificados. El segundo comando guarda 7 copias diarias, 4 semanales y 12 mensuales, y libera el resto.

**4. Probar la restauración** al menos una vez al año y medir el RTO real. Un objetivo que nunca se ha probado no es un nivel de servicio.

**5. Documentar el SLA** en la declaración de ecodiseño, como exige el medio de prueba: la tabla de la etapa 1, la estrategia elegida y la fecha de la última prueba de restauración.

{{% /tab %}}

{{% tab tabName="Elegir el nivel de servicio" id="Choisir le niveau de service" %}}

Perfiles implicados: Responsable de alojamiento, Arquitecto/Ingeniero de sistemas

Tres magnitudes definen el nivel de servicio:

- la **disponibilidad** (SLA): la parte del tiempo en la que funciona el servicio;
- el **RPO** (*Recovery Point Objective*): la cantidad de datos que se acepta perder, expresada en tiempo;
- el **RTO** (*Recovery Time Objective*): la duración de interrupción aceptable.

Cada «9» de disponibilidad divide entre diez la interrupción admitida:

| Disponibilidad | Interrupción admitida al año |
|---|---:|
| 99 % | 3,65 días |
| 99,9 % | 8,8 horas |
| 99,99 % | 53 minutos |

Las cuatro estrategias del RGESN se ordenan según estos objetivos y según lo que mantienen en funcionamiento de forma permanente:

| Estrategia | RTO típico | Qué funciona de forma permanente |
|---|---|---|
| Copia de seguridad y restauración | Unas horas | Solo la producción, más el almacenamiento de las copias de seguridad |
| Pilot Light | Del orden de una hora | Una copia de la base de datos, sin servidores de aplicación |
| Warm Standby | Unos minutos | Una segunda producción, reducida |
| Hot Standby multisitio | Ninguna interrupción | Dos producciones completas |

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Ingeniero de almacenamiento de datos, Responsable de seguridad informática

La [recomendación n.º 3 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR) contiene dos criterios con prioridad **High**:

- [«¿Está diseñada la alta disponibilidad de manera modular?»](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-the-security-needs-are-different-depending-on-242cad), con la prueba: «¿Está definida la necesidad de seguridad para cada función?» No siempre es necesaria la misma «regla genérica de excelencia»;
- [«¿Es incremental el sistema de copias de seguridad?»](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-security-is-one-of-the-key-points-115877), con la prueba: «¿Cuál es el volumen de las copias de seguridad diarias?» Los datos no modificados «no tienen por qué ocupar inútilmente espacios de copia de seguridad».

Un consejo de la recomendación n.º 6 va en sentido contrario: disponer de [varios centros de datos separados más de 100 km](https://gr491.isit-europe.org/en/crit.php?id=6-hosting-the-impacts-of-natural-or-industrial-disasters-aadb3e). El 8.9 pide reservar este nivel para las funciones que lo exigen.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Responsable de alojamiento, Arquitecto/Ingeniero de sistemas

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula al 8.9 la ficha [**RWEB 0091: «Adaptar la calidad del servicio y el nivel de disponibilidad»**](https://rweb.greenit.fr/es/fiches/RWEB_0091-adaptar-la-calidad-del-servicio-y-el-nivel-de-disponibilidad), vinculada también a los criterios [3.1](../../architecture/3-1_architecture-composants/) y [3.2](../../architecture/3-2_architecture-elastique/). Considera inútil «replicar la base de datos de forma continua en varios centros de datos», sobre todo si los usuarios aceptan una disponibilidad del 99 % o menos para un servicio no crítico.

Recuerda por qué: cuanto más disponible es un centro de datos, mayor es su huella, porque «todo es redundante y está activo», tanto la alimentación como la refrigeración. Su principio de validación: **ningún** aumento del nivel de disponibilidad cuando el nivel actual es suficiente.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Ingeniero de almacenamiento de datos, Responsable de seguridad informática

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tratan las copias de seguridad en la ficha [**«{{< lang en >}}Back up critical data at routine intervals{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#back-up-critical-data-at-routine-intervals). Su criterio «{{< lang en >}}Data backups{{< /lang >}}» pide copias de seguridad «{{< lang en >}}secure and incremental{{< /lang >}}», con acceso limitado, y mecanismos que eviten conservar durante mucho tiempo informaciones que permitan identificar a los usuarios.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron el 13 de diciembre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Sin evaluar | — |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | Datos duplicados en tiempo real en dos servidores físicos, conmutación en 5 minutos |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No validado | «Los datos son redundantes según los criterios del proveedor de alojamiento, pero no se ha identificado ningún ajuste para este producto digital.» |

**FACE** identifica lo que falta: la redundancia es la que el proveedor de alojamiento aplica a todos, no un nivel elegido para el servicio. El criterio, por tanto, no se valida.

**El Museo de Arte de Nantes** describe un nivel elevado: una duplicación «en tiempo real en 2 servidores físicos», con una conmutación automática en 5 minutos como máximo: se acerca a un Warm Standby. La declaración no dice si sería aceptable una interrupción de unas horas; si es así, bastaría una copia de seguridad con restauración. El medio de prueba pide un SLA «ajustado según las necesidades»: falta el análisis que justifique este nivel.

**DiaLog** no evalúa el criterio. Su declaración no indica ni su disponibilidad objetivo ni su estrategia de copias de seguridad.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto/Ingeniero de sistemas

- el [criterio 3.2](../../architecture/3-2_architecture-elastique/) (arquitectura elástica): una segunda producción reducida puede crecer si hace falta;
- el [criterio 8.8](../8-8_donnees-chaudes-froides/) (datos calientes y fríos): las copias de seguridad antiguas van a un almacenamiento en frío;
- el [criterio 7.2](../../backend/7-2_durees-conservation/) (periodos de conservación): un dato suprimido permanece en las copias de seguridad hasta que estas caducan;
- el [criterio 7.1](../../backend/7-1_cache-serveur/) (caché de servidor): una caché se reconstruye, no se guarda en una copia de seguridad.

{{% /tab %}}
{{< /tabs >}}
