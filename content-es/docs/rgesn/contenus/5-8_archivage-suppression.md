---
weight: 800
title: "5.8 - Archivo y supresión de los contenidos obsoletos"
description: "Criterio 5.8 del RGESN: fijar una vida útil para cada tipo de contenido, depurar automáticamente lo que caduca, prever una revisión manual, respetar el RGPD y el derecho de los archivos públicos, y seguir la ocupación del almacenamiento."
icon: "auto_delete"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Tiene el servicio digital una estrategia de archivo y supresión, automática o manual, de los contenidos obsoletos o caducados?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.8/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Contenidos |
| **Criterio** | 5.8 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio no gestiona contenidos |
| **Perfiles implicados** | Arquitecto de software, Data Scientist, Responsable de seguridad informática, Responsable jurídico |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/5.8/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Aligerar las bases de datos y los servidores físicos de datos no útiles.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Definir una estrategia de archivo y supresión de los contenidos obsoletos, caducados, superados o que no sea útil conservar en el servicio digital. Esta estrategia puede ser automática, definiendo una fecha de caducidad y un proceso de archivo y/o de depuración automática.

De forma complementaria a los mecanismos de archivo automático, prever también mecanismos de supresión manual para los contenidos específicos que necesiten una evaluación humana.

Esta estrategia es obligatoria para el subconjunto de los datos personales que recogen los servicios, lo que obliga a definir y comunicar un periodo de conservación de los datos personales (art. 13.2 del RGPD).

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

Para validar este criterio, comprobar la existencia de una estrategia de archivo y supresión claramente definida, la existencia de mecanismos automáticos y de procesos manuales para los contenidos cuyo tratamiento requiera una intervención humana. El seguimiento de esta estrategia podrá realizarse evaluando periódicamente la tasa de ocupación de las bases de datos y de los servidores físicos.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de software, Data Scientist

**1. Elaborar el inventario de los contenidos y de su vida útil.** Es la «estrategia claramente definida» del medio de prueba. Por ejemplo, para adaptar:

| Tipo de contenido | Tiempo en base activa | Al vencer | Mecanismo |
|---|---|---|---|
| Borradores abandonados | 6 meses sin modificaciones | Supresión | Automático |
| Tokens y enlaces de acceso | Su fecha de caducidad | Supresión | Automático |
| Cuentas inactivas | 2 años sin iniciar sesión | Recordatorio y después supresión | Automático |
| Registros técnicos (logs) | 12 meses | Supresión | Automático (rotación) |
| Noticias, eventos | Revisión anual | Archivo aligerado o supresión | Manual |
| Archivos entregados | Duración del expediente al que están vinculados | Supresión con el expediente | Automático |

Estos plazos son ejemplos, que hay que fijar según la finalidad y, en un servicio público, con el servicio de archivos.

**2. Fijar la fecha de caducidad en el momento de la creación y depurar cada noche.** PostgreSQL y MySQL no tienen una caducidad nativa: la depuración es una tarea programada.

```sql
ALTER TABLE borrador ADD COLUMN caduca_el timestamptz;

-- Cada vez que se modifica un borrador: caduca_el = now() + interval '6 months'

-- Depuración diaria
DELETE FROM borrador WHERE caduca_el < now();
```

La depuración se lanza con una tarea programada (`cron`, temporizador de systemd, tareas del proveedor de alojamiento), como hace DiaLog con sus tokens.

**3. Para los datos voluminosos con marca de tiempo**, como los registros de acceso o las mediciones, particionar la tabla por meses y suprimir las particiones enteras:

```sql
CREATE TABLE registro_accesos (
  creado_el timestamptz NOT NULL,
  ruta      text
) PARTITION BY RANGE (creado_el);

CREATE TABLE registro_accesos_2026_10 PARTITION OF registro_accesos
  FOR VALUES FROM ('2026-10-01') TO ('2026-11-01');

-- Un año después
DROP TABLE registro_accesos_2025_10;
```

Suprimir una partición «{{< lang en >}}is far faster than a bulk operation{{< /lang >}}» ([PostgreSQL](https://www.postgresql.org/docs/current/ddl-partitioning.html)) y evita el `VACUUM` de un `DELETE` masivo. Para los registros en archivos, `logrotate` hace el mismo trabajo:

```text
/var/log/mi-servicio/*.log {
    weekly
    rotate 52
    compress
    missingok
    notifempty
}
```

Se conservan 52 archivos semanales, es decir, un año.

**4. Configurar los CMS.** WordPress guarda por defecto todas las revisiones de las entradas ([documentación](https://developer.wordpress.org/advanced-administration/wordpress/wp-config/)). Una línea en `wp-config.php` las limita:

```php
define( 'WP_POST_REVISIONS', 5 );
```

Es la ficha [RWP 4.03](https://rwp.greenit.fr/fr/fiches/RWP_4.03-limiter-le-nombre-de-revisions) del catálogo [RWP](https://rwp.greenit.fr/) (en francés), la adaptación de RWEB a WordPress. Su ficha [RWP 8.01](https://rwp.greenit.fr/fr/fiches/RWP_8.01-entretenir-son-site-regulierement), versión para WordPress de [RWEB 0116](#sources-rweb-greenit), añade tres limpiezas: los elementos multimedia no utilizados de la biblioteca, los residuos en la base de datos (comentarios no deseados, borradores, datos de extensiones suprimidas) y las copias de seguridad antiguas.

**5. Prever la revisión manual** de los contenidos cuya obsolescencia requiere un juicio: una fecha de última revisión en cada contenido y, cada año, la lista de los contenidos sin revisar desde hace más de un año. Un contenido antiguo que sigue siendo útil puede aligerarse y presentarse como un archivo.

**6. Seguir la tasa de ocupación**, como propone el medio de prueba:

```sql
SELECT pg_size_pretty(pg_database_size(current_database()));

SELECT relname, pg_size_pretty(pg_total_relation_size(relid)) AS tamano
FROM pg_catalog.pg_statio_user_tables
ORDER BY pg_total_relation_size(relid) DESC
LIMIT 10;
```

Después de un `DELETE`, PostgreSQL no devuelve el espacio al sistema: el `VACUUM` estándar «{{< lang en >}}will not return the space to the operating system{{< /lang >}}» ([documentación](https://www.postgresql.org/docs/current/routine-vacuuming.html)). Una depuración lograda se ve primero, por tanto, en un tamaño que **deja de crecer**. Para los archivos entregados, un `du -sh` anotado cada mes cumple la misma función.

**7. No olvidar las copias de seguridad.** Un dato suprimido subsiste en las copias de seguridad hasta que caducan: su duración fija el plazo real de desaparición.

**8. Documentar en la declaración** la estrategia, como exige el medio de prueba: la tabla de la etapa 1, los mecanismos automáticos (tarea, frecuencia), el proceso manual (quién, cuándo) y el periodo de conservación de las copias de seguridad.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de software

El [GR491](https://gr491.isit-europe.org/en/) (INR) aborda el tema desde tres ángulos.

**Los contenidos.** [«¿Se aplican un calendario de archivo y una versión aligerada de los contenidos antiguos consultables?»](https://gr491.isit-europe.org/en/crit.php?id=5-uxui-often-a-significant-amount-of-files-often-2ba955) propone un indicador, «Volumen suprimido / Volumen de los contenidos inactivos», y una vía entre conservar y suprimir: una **versión aligerada** de los contenidos antiguos. El consejo [«¿Está asociado cada contenido de vídeo a una vida útil?»](https://gr491.isit-europe.org/en/crit.php?id=4-contents-videos-can-be-news-stories-that-are-35b86f) recuerda que la fecha de fin se conoce a menudo «en el momento de la creación».

**Los datos.** En la [familia Backend](https://gr491.isit-europe.org/en/?famille=backend&num_reco=1), dos criterios con prioridad **High** preguntan si [los datos tienen una fecha de caducidad](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-specifications-reveal-data-collections-of-asynchronous-44a117) y si [se gestiona la supresión de los datos obsoletos](https://gr491.isit-europe.org/en/crit.php?id=1-backend-the-regulations-require-control-of-the-data-0b5888). Antes de la supresión, el GR491 propone también reducir la precisión de los datos antiguos.

**El almacenamiento.** [«¿Se gestionan de manera diferente los datos "vivos" y "muertos" (p. ej.: almacenamiento lento para los datos "muertos")?»](https://gr491.isit-europe.org/en/crit.php?id=1-backend-historical-data-must-be-retained-for-legal-3761e0): los datos inactivos no justifican un almacenamiento de alto rendimiento.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Arquitecto de software

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) tiene tres fichas etiquetadas «RGESN 5.8». La más directa es [**RWEB 0114: «Tener una estrategia de fin de vida de los contenidos»**](https://rweb.greenit.fr/es/fiches/RWEB_0114-tener-una-estrategia-de-fin-de-vida-de-los-contenidos). Se refiere a los contenidos **despublicados**, que hay que suprimir de los soportes activos o conservar, si es necesario, «en soportes de almacenamiento fríos». Su principio de validación: **ningún** contenido almacenado y no accesible en las páginas web.

Las otras dos amplían el alcance:

- [**RWEB 0023: «Reducir el volumen de datos almacenados a lo estrictamente necesario»**](https://rweb.greenit.fr/es/fiches/RWEB_0023-reducir-el-volumen-de-datos-almacenados-a-lo-estrictamente-necesario), etiquetada también 7.2, da un ciclo completo: un informe anual en SSD cuando se publica, archivado un mes después y suprimido al cabo de diez años. Su plazo de «18 meses» para respetar el RGPD no tiene un valor general: cada plazo se deduce de la finalidad del tratamiento;
- [**RWEB 0115: «Establecer un plan de fin de vida del sitio»**](https://rweb.greenit.fr/es/fiches/RWEB_0115-establecer-un-plan-de-fin-de-vida-del-sitio), etiquetada también 2.7, trata el fin de vida del sitio entero: la lista de «todos los recursos que hay que retirar, suprimir o guardar», con un responsable y una fecha para cada uno.

Dos fichas no vinculadas al 5.8 completan el dispositivo:

- [**RWEB 0116: «Mantener su sitio regularmente»**](https://rweb.greenit.fr/es/fiches/RWEB_0116-mantener-su-sitio-regularmente) aporta el aspecto **manual**: cero contenidos sin revisar desde hace más de **un año**;
- [**RWEB 0079: «Establecer una política de caducidad y eliminación de datos»**](https://rweb.greenit.fr/es/fiches/RWEB_0079-establecer-una-politica-de-caducidad-y-eliminacion-de-datos) afirma que «numerosos SGBDR» gestionan de forma nativa una vida útil. No es el caso de PostgreSQL ni de MySQL, que necesitan una tarea programada.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Perfiles implicados: Arquitecto de software, Responsable jurídico

El recurso [**«RGESN, lo que deben hacer los diseñadores»**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) de Designers Éthiques pide «identificar los periodos de conservación de los contenidos que necesitan los usuarios: borradores, publicaciones, historial...» desde la fase de investigación, porque «más vale fijar las reglas de gestión antes de la recogida de los datos». Tres preguntas que hay que resolver:

- «¿cuánto tiempo se guardan estos datos?»
- «¿qué proceso hay que implantar para acordarse de suprimirlos al vencer (si es manual)?»
- «¿se archivan o se suprimen a la larga?»

La decisión se toma al diseñar los recorridos; la depuración se programa después.

{{% /tab %}}

{{% tab tabName="RGPD y archivos públicos" id="RGPD et archives publiques" %}}

Perfiles implicados: Responsable jurídico, Arquitecto de software

El **responsable jurídico** se ve afectado por dos regímenes, que la CNIL (autoridad francesa de protección de datos) articula en su [guía práctica sobre los periodos de conservación](https://www.cnil.fr/sites/cnil/files/atoms/files/guide_durees_de_conservation.pdf) (en francés), redactada con el servicio interministerial de los archivos de Francia.

**El RGPD** no fija ningún plazo: según la [página de la CNIL sobre el tema](https://www.cnil.fr/fr/passer-laction/les-durees-de-conservation-des-donnees) (en francés), el responsable del tratamiento debe determinarlo «en función de la finalidad del tratamiento». La guía distingue tres fases:

| Fase | Qué abarca |
|---|---|
| Base activa | «Los datos son accesibles, en el entorno de trabajo inmediato» |
| Archivo intermedio | Datos que ya no sirven para el objetivo fijado, pero que todavía son útiles (litigios) o que exige la ley, consultados «de manera puntual y motivada por personas específicamente habilitadas» |
| Archivo definitivo | Conservación sin límite de tiempo, solo para los archivos de interés público |

Es el esquema del criterio 5.8. La anonimización puede sustituir a la supresión.

**Los archivos públicos.** En Francia, los datos que produce un servicio público son archivos públicos (Código del Patrimonio francés, artículo L. 211-1), cuya eliminación está sujeta a «la autorización de eliminación del responsable del control científico y técnico». Un servicio público fija, por tanto, sus plazos con su servicio de archivos; la depuración automática aplica después reglas autorizadas. Sin esta autorización, es una eliminación no autorizada.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de software, Responsable de seguridad informática

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen un criterio de éxito que corresponde casi palabra por palabra al 5.8, «{{< lang en >}}Outdated content{{< /lang >}}», en la ficha [**«{{< lang en >}}Promote responsible data practices{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#promote-responsible-data-practices):

> «{{< lang en >}}Archive and delete outdated or otherwise expired product content and data via automated expiration dates and scheduled product audits.{{< /lang >}}»

La ficha [**«{{< lang en >}}Store data according to the needs of users{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#store-data-according-to-the-needs-of-users) añade la supresión de los datos no utilizados («dark data»), reglas de ciclo de vida por tipo de dato y la rotación de los **registros** (logs), una categoría que a menudo se olvida y que crece sin fin si nadie fija su duración.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) marca el criterio como **«No validado»**: «Está prevista una regla de archivo automático de los borradores después de 6 meses y se implantará próximamente.» Su [código fuente](https://github.com/MTES-MCT/dialog), consultado el 20 de octubre de 2026, todavía no la contiene. Sin embargo, el mecanismo existe para otro tipo de dato: `cron.json` lanza cada noche `app:user_tokens:purge`, que suprime los tokens caducados. La regla de los borradores cabe en el mismo esquema.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) también lo marca como **«No validado»**: «Ninguna estrategia identificada a día de hoy.» El inventario de la etapa 1 de la pestaña [«Puesta en práctica»](#complement-mise-en-oeuvre) es el punto de partida.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) lo marcan como **«Validado»** (evaluación del 28 de mayo de 2024): «Intervenimos manualmente para suprimir el contenido no útil, basándonos en el número de visitas de las páginas o en si ya no se mantiene.» Conservan sus artículos, porque «es primordial para un medio conservar su memoria histórica». Sin embargo, el medio de prueba pide mecanismos automáticos **y** procesos manuales: sin depuración automática, la revisión manual por sí sola no basta.

[PeerTube](https://joinpeertube.org/) muestra una estrategia que se puede ajustar por tipo de dato, según su [archivo de configuración](https://github.com/Chocobozzz/PeerTube/blob/develop/config/production.yaml.example) por defecto:

| Dato | Plazo por defecto |
|---|---|
| Estadísticas de visitas de los vídeos de otras instancias | 30 días (`views.videos.remote.max_age`) |
| Archivos de exportación de cuenta | 2 días (`export_expiration`) |
| Estadísticas de visitas de los vídeos locales | Sin límite (`views.videos.local.max_age: -1`) |
| Historial de visualización de los usuarios | Sin límite (`history.videos.max_age: -1`) |

El historial de visualización es un dato personal, cuyo plazo obliga a fijar el RGPD: basta una línea de configuración (por ejemplo, `'6 months'`) para depurarlo.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de software, Responsable jurídico

- el [criterio 1.6](../../strategie/1-6_collecte-donnees/) (recogida de datos): el dato más fácil de suprimir es el que no se ha recogido;
- el [criterio 2.7](../../specifications/2-7_maintenance-decommissionnement/) (mantenimiento y retirada del servicio): el fin de vida del **servicio** entero, que la ficha [RWEB 0115](#sources-rweb-greenit) vincula también al 5.8;
- el [criterio 4.11](../../ux-ui/4-11_poids-formats-fichiers/) (pesos y formatos de archivo esperados): el límite de peso frena el crecimiento del almacenamiento y la vida útil lo detiene;
- el [criterio 5.7](../5-7_format-documents/) (formato de los documentos): un documento comprimido sigue almacenado mientras no se suprime;
- el [criterio 7.2](../../backend/7-2_durees-conservation/) (periodos de conservación): el equivalente del 5.8 para los datos, en la familia Backend.

{{% /tab %}}
{{< /tabs >}}
