---
weight: 800
title: "8.8 - Datos calientes y fríos alojados por separado"
description: "Criterio 8.8 del RGESN: por encima de 10 TB, separar los datos utilizados de los archivos y copias de seguridad, y colocar estos últimos en un almacenamiento en frío adaptado a su frecuencia de consulta."
icon: "ac_unit"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Aloja el servicio digital de forma separada los datos «calientes» y «fríos»?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Alojamiento |
| **Criterio** | 8.8 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio digital se basa en el alojamiento del equivalente a menos de 10 TB de datos |
| **Perfiles implicados** | Responsable de alojamiento, Responsable de RSE/sostenibilidad digital, Arquitecto de bases de datos |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.8/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Los datos «calientes» son datos utilizados, mientras que los datos «fríos» son datos archivados. Utilizar alojamientos diferentes permitiría reducir los impactos ambientales.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Separar los datos calientes de los datos «fríos» utilizando soluciones técnicas adaptadas al contexto de utilización. Conviene reflexionar sobre el modo de almacenamiento de los datos «fríos»: existen varias tecnologías en el mercado y no todas tienen necesariamente el mismo impacto.

Por ejemplo, los archivos y las copias de seguridad que deben conservarse a lo largo del tiempo pueden colocarse en un almacenamiento «en frío».

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Comprobar la separación de los datos «calientes» y «fríos» en la arquitectura del servicio digital, por ejemplo examinando la configuración de los sistemas y asegurándose de que son distintos para los dos tipos de datos.

Para validar este criterio, asegurarse de que se han implantado estrategias de almacenamiento apropiadas para los datos «fríos», teniendo en cuenta su huella ambiental.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

El [criterio 7.2](../../backend/7-2_durees-conservation/) fija **cuándo** un dato pasa a ser frío y cuándo se suprime. El 8.8 se refiere a **dónde** se almacena entre ambos momentos.

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de bases de datos, Responsable de alojamiento

**1. Medir el volumen** para saber si se aplica el criterio: bases de datos, archivos entregados, copias de seguridad y archivos históricos. Por debajo de 10 TB, no es aplicable.

**2. Clasificar los datos por frecuencia de acceso**, a partir de los registros o de las fechas de última lectura: activos, consultados ocasionalmente, archivados.

**3. Colocar los archivos fríos en una clase de archivo.** En un almacenamiento de objetos compatible con S3, una regla de ciclo de vida traslada los archivos al cabo de un plazo y después los suprime. En la etapa 3 del [criterio 7.2](../../backend/7-2_durees-conservation/) figura un ejemplo completo.

**4. Separar también en la base de datos.** Con PostgreSQL, las particiones antiguas de una tabla con marca de tiempo (véase el [criterio 5.8](../../contenus/5-8_archivage-suppression/)) pueden pasar a discos más lentos:

```sql
CREATE TABLESPACE frio LOCATION '/srv/discos-lentos/postgresql';
ALTER TABLE registro_accesos_2025_10 SET TABLESPACE frio;
```

El traslado bloquea la partición durante la copia: conviene planificarlo fuera de las horas de uso.

**5. Sacar las copias de seguridad de la producción.** Las copias de más de unas semanas van al soporte frío; las más recientes siguen accesibles para una restauración rápida.

**6. Probar una restauración** desde el almacenamiento en frío, para conocer su plazo real.

**7. Documentar** en la declaración de ecodiseño: el volumen total, las clases de almacenamiento utilizadas y la regla de paso de una a otra.

{{% /tab %}}

{{% tab tabName="¿Qué almacenamiento en frío?" id="Quel stockage froid ?" %}}

Perfiles implicados: Responsable de alojamiento, Arquitecto de bases de datos

El RGESN pide reflexionar sobre el soporte, porque «no todas tienen necesariamente el mismo impacto». Los principales, de los más calientes a los más fríos:

| Soporte | Uso | En reposo | Tiempo de acceso |
|---|---|---|---|
| SSD | Datos activos, bases de datos | Consumo bajo | Inmediato |
| Disco duro | Datos templados, copias de seguridad recientes | Consume mientras gira | Inmediato |
| Clase de archivo de un almacenamiento de objetos | Archivos históricos, copias de seguridad antiguas | Según la tecnología del proveedor de alojamiento | De unos minutos a unas horas |
| Cinta magnética | Archivos a largo plazo | Ningún consumo fuera de la lectura | Varios minutos, a menudo horas |

**El almacenamiento se elige según la frecuencia de consulta.** Un archivo que se lee una vez al año no necesita un soporte inmediato, y le conviene una restauración de unas horas. A la inversa, unos datos que se leen cada día, colocados en un archivo, cuestan restauraciones repetidas.

**El volumen también cuenta.** Menos copias y unas copias de seguridad incrementales reducen el propio almacenamiento en frío (véase el [criterio 8.9](../8-9_duplication-donnees/)).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de bases de datos, Responsable de alojamiento

El [GR491](https://gr491.isit-europe.org/en/) (INR) plantea la pregunta en la familia Backend, [«¿Se gestionan los datos "vivos" y "muertos" de manera diferente?»](https://gr491.isit-europe.org/en/crit.php?id=1-backend-historical-data-must-be-retained-for-legal-3761e0), con el ejemplo de un «almacenamiento lento para los datos "muertos"». En la familia Alojamiento, [«¿Permiten las soluciones de almacenamiento reducir el número de componentes?»](https://gr491.isit-europe.org/en/crit.php?id=3-hosting-the-density-of-the-storage-space-determines-b39c01) (prioridad **Medium**) propone un indicador: el «ratio entre el espacio consumido y el volumen de datos».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de bases de datos, Responsable de alojamiento

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) piden, en la ficha [**«{{< lang en >}}Store data according to the needs of users{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users), adaptar el almacenamiento a la frecuencia de acceso, trasladando los datos poco consultados «{{< lang en >}}to energy-efficient storage{{< /lang >}}».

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
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Validado | Sitio en servidores LXC, copias de seguridad en un servidor de copias de seguridad |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No aplicable | «El servicio digital se basa en el alojamiento del equivalente a menos de 10 TB de datos.» |

**FACE** aplica la regla de aplicabilidad como está previsto: por debajo de 10 TB, el criterio no se aplica.

**El Museo de Arte de Nantes** valida el criterio al separar el sitio de sus copias de seguridad. La declaración no da el volumen alojado: por debajo de 10 TB, el criterio no sería aplicable. Si se aplica, un servidor de copias de seguridad distinto separa efectivamente los datos, pero el medio de prueba pide también un almacenamiento adaptado a su huella: queda por precisar el tipo de soporte.

**DiaLog** no evalúa el criterio en su declaración. Habría que indicar al menos el volumen, para declararlo no aplicable si está por debajo de 10 TB.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de bases de datos

- el [criterio 7.2](../../backend/7-2_durees-conservation/) (periodos de conservación): fija la fecha de paso al frío y después la supresión;
- el [criterio 5.8](../../contenus/5-8_archivage-suppression/) (archivo y supresión de los contenidos): el mismo enfoque para los contenidos publicados;
- el [criterio 8.9](../8-9_duplication-donnees/) (duplicación de los datos): cada copia adicional se suma al almacenamiento, caliente o frío.

{{% /tab %}}
{{< /tabs >}}
