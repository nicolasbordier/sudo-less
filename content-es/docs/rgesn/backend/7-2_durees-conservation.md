---
weight: 200
title: "7.2 - Periodos de conservación de los datos"
description: "Criterio 7.2 del RGESN: dar una fecha de caducidad a cada dato, archivar en un soporte frío lo que se consulta pocas veces, ayudar a los usuarios a detectar sus datos obsoletos, depurar automáticamente y seguir la evolución del almacenamiento."
icon: "inventory_2"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Implanta el servicio digital periodos de conservación de los datos y documentos con vistas a su supresión o archivo una vez superado este plazo?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Backend |
| **Criterio** | 7.2 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no se basa en el uso de un servidor |
| **Perfiles implicados** | Administrador de sistemas, Desarrollador, Responsable de producto, Arquitecto de software |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/7.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El almacenamiento de los datos no es ni ilimitado ni gratuito, tiene un impacto ambiental y debe optimizarse. Ciertos servicios tratan grandes cantidades de datos que nunca se consultan, porque el usuario ha dejado de utilizar el producto (pero no ha suprimido la cuenta, por ejemplo) o porque los datos son obsoletos desde hace mucho tiempo. La limitación de los periodos de conservación de los datos personales figura, de hecho, en las obligaciones del RGPD.

El objetivo es aligerar las bases de datos y los servidores físicos de datos no útiles.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Definir fechas de caducidad en los datos (archivos, entradas en base de datos...) que permitan después archivar y/o suprimir estos datos. Implementar funcionalidades que ayuden a los usuarios a identificar datos obsoletos gracias a indicadores y/o sugerencias de ubicación donde pueden suprimirse los datos.

Implantar un proceso (preferiblemente automático) de archivo o supresión de los datos (archivos, entradas en base de datos...) cuyo periodo de conservación se haya superado.

En la medida de lo posible, archivar las informaciones que se consultan pocas veces e integrar una interfaz de «recuperación a partir del archivo» en las interacciones del usuario. Suprimir los archivos no utilizados después de un plazo comunicado al usuario.

Trasladar, en su caso, los archivos (datos «fríos») a un soporte distinto del utilizado para los datos activos (datos «calientes»), véase el criterio 8.8.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio, definir fechas de caducidad para las informaciones obsoletas e implantar un mecanismo de archivo o de supresión de los datos que superen el periodo de conservación definido. Un seguimiento de la evolución del peso de los archivos almacenados y de las bases de datos.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

El [criterio 5.8](../../contenus/5-8_archivage-suppression/) trata de los **contenidos** publicados: detalla el inventario de los plazos, el marco del RGPD y de los archivos públicos, la depuración en SQL, las particiones, la rotación de los registros y la medición del tamaño de las bases. El 7.2 extiende el enfoque a **todos los datos** del servidor y añade tres exigencias: el archivo en un soporte frío, una interfaz de recuperación e indicadores para el usuario.

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Administrador de sistemas, Desarrollador

**1. Completar el inventario de los plazos** del [criterio 5.8](../../contenus/5-8_archivage-suppression/) con los datos que el servicio produce sin publicarlos: cuentas, archivos entregados, colas de tareas, archivos temporales, cachés, exportaciones generadas, registros y copias de seguridad. Cada uno recibe un plazo y una acción al vencer: archivar o suprimir.

**2. Incluir la fecha de caducidad en el dato**, en cuanto se conoce el vencimiento, al crearlo o al cerrarlo, en lugar de volver a calcularla en la depuración:

```sql
ALTER TABLE expediente ADD COLUMN archivado_el timestamptz,
                    ADD COLUMN suprimir_el timestamptz;

-- Al cerrar un expediente: se archiva y se suprime un año después
UPDATE expediente SET archivado_el = now(), suprimir_el = now() + interval '1 year' WHERE id = $1;

-- Depuración diaria
DELETE FROM expediente WHERE suprimir_el < now();
```

La fecha `suprimir_el` es la que muestra la interfaz de la pestaña [«Del lado del usuario»](#complement-cote-utilisateur). La depuración se lanza con una tarea programada, como en el 5.8.

**3. Trasladar los archivos fríos a otro soporte.** En un almacenamiento de objetos compatible con S3, una regla de ciclo de vida hace el trabajo sin código. Por ejemplo, en Scaleway, que ofrece una clase de archivo `GLACIER`:

```json
{
  "Rules": [{
    "ID": "adjuntos",
    "Filter": { "Prefix": "adjuntos/" },
    "Status": "Enabled",
    "Transitions": [{ "Days": 90, "StorageClass": "GLACIER" }],
    "Expiration": { "Days": 1095 }
  }]
}
```

```sh
aws s3api put-bucket-lifecycle-configuration --bucket mi-servicio \
  --lifecycle-configuration file://ciclo-de-vida.json --endpoint-url https://s3.fr-par.scw.cloud
```

Los archivos adjuntos pasan al archivo al cabo de 90 días y se suprimen al cabo de tres años. En Scaleway, una regla creada desde abril de 2026 debe dejar un archivo al menos 90 días en la clase estándar antes de su paso a `GLACIER`. El comando sustituye además toda la configuración de ciclo de vida del bucket: debe incluir las reglas existentes ([documentación](https://www.scaleway.com/en/docs/object-storage/storage-classes/lifecycle-rules/)). Las clases y los plazos varían según el proveedor de alojamiento. La restauración de un archivo archivado lleva tiempo, lo que conviene a los datos que se consultan pocas veces.

**4. Calcular el indicador del usuario**:

```sql
SELECT count(*), pg_size_pretty(sum(tamano)) FROM archivo
WHERE propietario = $1 AND abierto_el < now() - interval '2 years';
```

**5. Seguir la evolución del peso**, como pide el medio de prueba. Basta una línea al mes:

```sql
CREATE TABLE seguimiento_almacenamiento (medido_el date PRIMARY KEY, base bigint, archivos bigint);

-- Cada mes, con el tamaño de los archivos obtenido con du -sb o con el almacenamiento de objetos:
INSERT INTO seguimiento_almacenamiento VALUES (current_date, pg_database_size(current_database()), $1);
```

Una curva que deja de subir muestra que la depuración funciona. PostgreSQL no devuelve de inmediato al disco el espacio liberado (véase el 5.8).

**6. Documentar** en la declaración de ecodiseño: la tabla de los plazos, las tareas de depuración y de archivo con su frecuencia, el soporte de los archivos y la curva de seguimiento.

{{% /tab %}}

{{% tab tabName="Del lado del usuario" id="Côté utilisateur" %}}

Perfiles implicados: Responsable de producto, Desarrollador

El 7.2 pide también funcionalidades: los usuarios saben mejor que el servidor lo que ya no les sirve. Designers Éthiques, en [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do), vincula estas decisiones a los criterios [5.8](../../contenus/5-8_archivage-suppression/) y 7.2 y pide tomarlas desde el diseño: «¿cuánto tiempo se guardan estos datos?»

Tres elementos de interfaz responden al criterio:

- **un indicador**, en el área del usuario. Por ejemplo: «312 archivos (1,2 GB) no se han abierto desde hace dos años», con un enlace a la lista ordenada por tamaño;
- **un archivo recuperable**: un expediente cerrado pasa al archivo, fuera de la vista habitual, con un botón «Restaurar». El plazo antes de la supresión se muestra en la página, por ejemplo, «Archivo que se suprimirá el 30 de octubre de 2027»;
- **una papelera con un plazo anunciado**, por ejemplo, «Los elementos suprimidos hace más de 30 días se borran definitivamente».

El plazo anunciado debe ser el que se aplica realmente. Por defecto, Nextcloud conserva los archivos de la papelera «{{< lang en >}}for at least 30 days{{< /lang >}}», y después solo los borra «{{< lang en >}}if space is needed{{< /lang >}}» ([documentación](https://docs.nextcloud.com/server/latest/admin_manual/configuration_server/config_sample_php_parameters.html)). Sin cuota, el límite es el espacio libre del disco: la papelera puede crecer durante años. El ajuste `'trashbin_retention_obligation' => '30, 30'` borra los archivos al cabo de 30 días.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de software, Administrador de sistemas

El [GR491](https://gr491.isit-europe.org/en/) (INR) recuerda los datos que nadie ve. El criterio [«¿Tienen los datos una fecha de caducidad en la que se suprimen?»](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-specifications-reveal-data-collections-of-asynchronous-44a117), con prioridad **High**, se refiere a los datos de los «procedimientos asíncronos o de las tareas periódicas». Son «casi siempre invisibles», por lo que: «Cada uno de estos elementos debe llevar su propia información de fin de vida.»

Dos criterios de la [recomendación n.º 2 de la familia Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=2) dan ejemplos:

- [«¿Se incluyen los archivos temporales en los "logrotate"?»](https://gr491.isit-europe.org/en/crit.php?id=2-backend-during-the-runtime-temporary-files-are-produced.-0d119d), con el indicador «Archivos temporales vigilados / archivos temporales»;
- [«¿Está adaptado el nivel de los logs al entorno?»](https://gr491.isit-europe.org/en/crit.php?id=2-backend-the-deployment-of-services-is-linked-to-fbe34a): las trazas de depuración «recogidas para ser ignoradas» son un despilfarro en producción.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Administrador de sistemas, Arquitecto de software

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula dos fichas al criterio 7.2.

[**RWEB 0079: «Establecer una política de caducidad y eliminación de datos»**](https://rweb.greenit.fr/es/fiches/RWEB_0079-establecer-una-politica-de-caducidad-y-eliminacion-de-datos) pide un plazo de retención para «cada dato almacenado». Su principio de validación: **ningún** dato almacenado sin utilizar.

Su ejemplo, presentado como «una base Oracle en Java», utiliza en realidad Berkeley DB Java Edition, una base clave-valor de Oracle. La ficha afirma también que «numerosos SGBDR» gestionan una vida útil nativa, lo que no es el caso ni de PostgreSQL ni de MySQL (véase el 5.8).

[**RWEB 0023: «Reducir el volumen de datos almacenados a lo estrictamente necesario»**](https://rweb.greenit.fr/es/fiches/RWEB_0023-reducir-el-volumen-de-datos-almacenados-a-lo-estrictamente-necesario), que también cita el criterio [5.8](../../contenus/5-8_archivage-suppression/), describe el ciclo de un informe anual: almacenado en SSD cuando se publica, archivado en un almacenamiento clásico un mes después y suprimido al cabo de diez años. Su plazo de «18 meses» para respetar el RGPD no tiene un valor general: cada plazo se deduce de la finalidad del tratamiento.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Administrador de sistemas

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) cubren el 7.2 en dos fichas:

- en [**«{{< lang en >}}Store data according to the needs of users{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users), que también cita el criterio [5.8](../../contenus/5-8_archivage-suppression/), el criterio de éxito «{{< lang en >}}Lifecycle management{{< /lang >}}» pide clasificar los datos para fijar sus reglas de «{{< lang en >}}retention, expiration, and archiving{{< /lang >}}», y trasladar los menos consultados «{{< lang en >}}to energy-efficient storage{{< /lang >}}». Es el soporte frío del 7.2;
- en [**«{{< lang en >}}Reduce the number and complexity of database queries{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-number-and-complexity-of-database-queries), el criterio «{{< lang en >}}Data lifecycle controls{{< /lang >}}» cita la vida útil («{{< lang en >}}Time-to-Live (TTL){{< /lang >}}»), la anonimización y la minimización de los datos almacenados.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

Las declaraciones se releyeron y el código fuente de DiaLog se consultó el 30 de octubre de 2026.

| Sitio | Declaración | Justificación |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | No validado | «Por hacer: definir una política de supresión de datos» |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | No validado | «Los datos tienen marca de tiempo, pero no se ha identificado ninguna estrategia de supresión o archivo.» |
| [Museo de Arte de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En curso de validación | «Por ver con el cliente.» |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) | Sin detallar | — |

**Ninguno de los servicios valida el criterio.** El 7.2 pide una decisión sobre el plazo de cada dato, que el equipo técnico no puede tomar solo. El Museo remite la cuestión al cliente, como en el [5.8](../../contenus/5-8_archivage-suppression/).

**DiaLog** ya tiene el mecanismo: su archivo `cron.json` lanza cada noche `app:user_tokens:purge`, que suprime los tokens caducados. Las otras tres tareas programadas actualizan una clasificación, envían recordatorios o regeneran una exportación: ninguna suprime datos. La regla de archivo de los borradores al cabo de seis meses, anunciada para el 5.8, todavía no está en el código. Queda también por fijar el plazo de los demás datos, como las cuentas inactivas.

**FACE** ha dado el primer paso: sus datos tienen marca de tiempo. Una fecha de creación no basta por sí sola. Para cada tipo de dato, hacen falta además un plazo y una tarea que compare esta fecha con el plazo.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software, Responsable de producto

- el [criterio 5.8](../../contenus/5-8_archivage-suppression/) (archivo y supresión de los contenidos): el mismo trabajo para los contenidos publicados;
- el [criterio 1.6](../../strategie/1-6_collecte-donnees/) (recogida de datos): el dato más fácil de suprimir es el que no se ha recogido;
- el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (pesos y formatos de archivo esperados): el límite de peso frena el crecimiento y el periodo de conservación lo detiene;
- el [criterio 7.4](../7-4_mecanisme-consensus/) (mecanismo de consenso): un dato inscrito en una blockchain ya no puede suprimirse;
- el [criterio 8.8](../../hebergement/8-8_donnees-chaudes-froides/) (datos calientes y fríos): el 7.2 remite a él para el almacenamiento de los archivos;
- el [criterio 8.9](../../hebergement/8-9_duplication-donnees/) (duplicación de los datos): un dato suprimido permanece en las copias de seguridad hasta que estas caducan.

{{% /tab %}}
{{< /tabs >}}
