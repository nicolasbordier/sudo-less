---
weight: 200
title: "3.2 - Arquitectura elástica y adaptación de los recursos"
description: "Criterio 3.2 del RGESN: por qué y cómo adaptar dinámicamente los recursos de servidor al consumo real del servicio, en lugar de sobredimensionar la infraestructura."
icon: "auto_graph"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Funciona el servicio digital en una arquitectura capaz de adaptar la cantidad de recursos utilizados al consumo del servicio?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Arquitectura |
| **Criterio** | 3.2 |
| **Fase** | Diseño |
| **Prioridad** | Recomendado |
| **Dificultad** | Alta |
| **Aplicabilidad** | N/A si el servicio no se basa en recursos de servidor |
| **Perfiles implicados** | Arquitecto de sistemas, Desarrollador, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.2/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

El objetivo es evitar una arquitectura sobredimensionada y dar preferencia a una arquitectura capaz de ajustar dinámicamente la cantidad de recursos utilizados en función de la demanda del servicio, y de escalar. Esto contribuye a optimizar la eficiencia energética y a evitar el derroche de recursos innecesarios.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

En un primer momento, evaluar con precisión la necesidad y el número de usuarios para adaptar los recursos informáticos necesarios. En un segundo momento, asegurarse de que la arquitectura puede adaptarse de forma óptima para que se asignen los recursos informáticos estrictamente necesarios para responder a la demanda fluctuante del servicio.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El servicio digital funciona en una arquitectura que puede adaptar los recursos asignados a la demanda. Para asegurarse de ello, pueden contemplarse varios medios de prueba, por ejemplo:

- **Seguimiento de la evolución de la relación entre recursos asignados y consumidos**: elaborar una comparativa entre los recursos asignados y los consumidos durante un periodo de tiempo y corregir los defectos existentes en materia de adaptación. También pueden implantarse herramientas de supervisión de los recursos para recoger datos sobre el uso del procesador, de la memoria, del ancho de banda, etc.
- **Simulación de aumentos de carga**: comprobar si la arquitectura es capaz de detectar automáticamente el aumento de la demanda y de asignar dinámicamente los recursos necesarios para mantener el rendimiento. También son útiles las pruebas de aumento de carga en situación real.
- **Mecanismos de autoajuste**: estos mecanismos se activan automáticamente en función de las condiciones de carga (por ejemplo: uso de mecanismos de auto-scaling para crear dinámicamente instancias del servicio en función de la demanda).

Demostrar en la declaración de ecodiseño la adaptación del consumo de recursos de la arquitectura en función de las necesidades del servicio.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

**1. Medir la curva de carga real** antes de dimensionar, como pide la puesta en práctica. El registro de acceso del servidor web basta para una primera medición: con el formato por defecto de Nginx o de Apache, este comando cuenta las peticiones por hora.

```sh
awk '{ print substr($4, 2, 14) }' access.log | sort | uniq -c
```

La diferencia entre la hora con más carga y la de menos carga indica lo que puede hacer ganar la elasticidad. Un servicio que se consulta en horario de oficina, casi vacío por la noche y el fin de semana, es el caso más favorable.

**2. Calcular la relación entre recursos asignados y consumidos**, el primer medio de prueba citado. En Kubernetes, con Prometheus, cAdvisor y kube-state-metrics:

```promql
sum(rate(container_cpu_usage_seconds_total{namespace="production", container!=""}[5m]))
  / sum(kube_pod_container_resource_requests{namespace="production", resource="cpu"})
```

Una relación que se mantiene baja de forma duradera, por ejemplo por debajo del 50 %, indica un sobredimensionamiento. Para las máquinas virtuales, las herramientas de recomendación de los proveedores (pestaña [«Herramientas»](#complement-outils)) dan la misma información, máquina por máquina.

**3. Elegir el mecanismo de ajuste** según esta curva: escalado horizontal para una carga variable, reducción a cero para un servicio a menudo inactivo, reducción programada para una carga previsible, redimensionamiento periódico para una máquina de tamaño fijo. Por ejemplo, con el Horizontal Pod Autoscaler de Kubernetes:

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: api
spec:
  scaleTargetRef: { apiVersion: apps/v1, kind: Deployment, name: api }
  minReplicas: 1
  maxReplicas: 6
  metrics:
    - type: Resource
      resource: { name: cpu, target: { type: Utilization, averageUtilization: 70 } }
```

El porcentaje se calcula sobre los recursos solicitados por cada contenedor (`resources.requests`): sin ellos, el autoscaler no puede funcionar.

**4. Comprobar con un aumento de carga**, el segundo medio de prueba: ejecutar el escenario de k6 del [criterio 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) y seguir el número de réplicas con `kubectl get hpa api --watch`. Comprobar también la bajada tras la prueba: por defecto, el autoscaler espera cinco minutos de carga baja antes de retirar réplicas.

**5. Demostrar la adaptación en la declaración de ecodiseño**, como pide el medio de prueba: la curva de carga, la relación entre recursos asignados y consumidos durante un periodo, el mecanismo de ajuste y el resultado del aumento de carga.

{{% /tab %}}

{{% tab tabName="Herramientas" id="Outils" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

**Ajustar los recursos en tiempo real según la carga:**

- En Kubernetes, el [Horizontal Pod Autoscaler](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) (nativo) ajusta el número de pods según la CPU o la memoria. [KEDA](https://keda.sh/) (CNCF, código abierto) permite además el **scale-to-zero**: un servicio sin tráfico baja a cero réplicas y se reinicia con el primer evento. Es el equivalente automatizado del apagado nocturno que cita la ficha [RWEB 0027](#sources-rweb-greenit).
- Fuera de Kubernetes, los grupos de auto-scaling de los proveedores de nube ([AWS Auto Scaling](https://aws.amazon.com/autoscaling/), equivalentes en GCP y Azure) siguen la misma lógica.
- El **serverless** (AWS Lambda, Google Cloud Functions, Cloudflare Workers…) no asigna ningún recurso entre dos invocaciones: es la forma más completa del aprovisionamiento dinámico en función de la carga que pide el [GR491](#sources-inr-gr491). Su inconveniente es el **cold start**: cada nueva instancia creada tras una inactividad añade latencia y un consumo que puede compensar una parte de la ganancia, en especial con llamadas poco frecuentes pero regulares.
- Los **servicios gestionados** (bases de datos gestionadas, Kubernetes gestionado…) comparten los recursos entre numerosos clientes, como la virtualización de la ficha [RWEB 0092](#sources-rweb-greenit), pero operada por el proveedor.

**Redimensionar periódicamente una máquina de tamaño fijo** según su uso real responde a la pregunta del [GR491](#sources-inr-gr491): «¿Se asigna el número de núcleos en función del uso real?». Las plataformas ofrecen una herramienta de recomendación:

| Herramienta | Regla documentada |
|---|---|
| [VCF Operations](https://blogs.vmware.com/cloud-foundation/2025/08/12/vmware-cloud-foundation-helps-you-optimally-size-vms-and-keep-your-infrastructure-and-workloads-running-smoothly/) (antes VMware Aria Operations): página «Rightsizing» | VM sobredimensionadas e infradimensionadas enumeradas con su tamaño recomendado; una reducción propuesta no supera el 50 % del tamaño actual |
| [AWS Compute Optimizer](https://aws.amazon.com/compute-optimizer/) | 14 días de métricas de CloudWatch; cada instancia EC2 clasificada como infradimensionada, sobredimensionada, óptima o inactiva |
| [Azure Advisor](https://learn.microsoft.com/es-es/azure/advisor/advisor-cost-recommendations) | 7 días de métricas; apagado recomendado si la CPU se mantiene por debajo del 3 % (percentil 95), por debajo del 2 % de media en los últimos 3 días, y el tráfico saliente por debajo del 2 % |
| [GCP Recommender](https://docs.cloud.google.com/compute/docs/instances/apply-machine-type-recommendations-for-instances) | 8 días de métricas de Cloud Monitoring; tipo de máquina recomendado según el uso de la CPU y de la memoria |

[**IBM Turbonomic**](https://www.ibm.com/products/turbonomic) (comercial) reúne los dos enfoques en un motor continuo: redimensionamiento de las VM y de los contenedores, ubicación de las cargas y réplicas de Kubernetes, en VMware, AWS, Azure, GCP y OpenShift. Cada acción se simula antes de ejecutarse.

Para comprobar a lo largo del tiempo que estos mecanismos funcionan, véanse las herramientas de seguimiento continuo de la página [Herramientas > Run](../../../outils/par-phase-projet/run/) (Kepler, Scaphandre, paneles de los proveedores de nube).

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de sistemas

El criterio 3.2 coincide con la [recomendación n.º 3 de la familia Alojamiento](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) del [GR491](https://gr491.isit-europe.org/en/) (INR), «Adaptar el uso de los equipos técnicos a las necesidades», que también citan el [criterio 2.7](../../specifications/2-7_maintenance-decommissionnement/) y la página [Herramientas > Run](../../../outils/par-phase-projet/run/). Sus criterios se pueden trasladar directamente a pruebas para este criterio: «¿Son dinámicos el aprovisionamiento y el desaprovisionamiento en función de la carga?», «¿Se asigna el número de núcleos en función del uso real?», «¿Se desactivan los núcleos no utilizados?», «¿Es adecuado el tamaño del parque físico al volumen de máquinas virtuales que se deben ejecutar?»

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Perfiles implicados: Arquitecto de sistemas

El catálogo [RWEB del Collectif GreenIT](https://rweb.greenit.fr/es) vincula ocho fichas al criterio 3.2; tres de ellas cubren cada una un aspecto:

- [**RWEB 0027: «Establecer una arquitectura elástica»**](https://rweb.greenit.fr/es/fiches/RWEB_0027-establecer-una-arquitectura-elastica-): corresponde al criterio casi de forma idéntica. No obstante, la ficha advierte de que la elasticidad tiene un coste de implantación (carga de trabajo, mayor complejidad) y no es indispensable para una aplicación con carga baja o estable; ejemplo dado: redimensionar automáticamente según una programación horaria (apagado nocturno) o según el número de peticiones.
- [**RWEB 0091: «Adaptar la calidad del servicio y el nivel de disponibilidad»**](https://rweb.greenit.fr/es/fiches/RWEB_0091-adaptar-la-calidad-del-servicio-y-el-nivel-de-disponibilidad): con una eficiencia energética equivalente, un centro de datos con mayor disponibilidad tiene una huella ambiental más elevada (redundancia de las cadenas de alimentación y de frío). La ficha cita a los gigantes de la web, que no utilizan una disponibilidad Tier IV en todas partes: un tiempo de conmutación de unos segundos en caso de avería de un servidor sigue siendo aceptable para el usuario final.
- [**RWEB 0092: «Usar servidores virtualizados»**](https://rweb.greenit.fr/es/fiches/RWEB_0092-usar-servidores-virtualizados): la virtualización ([VMware](https://www.vmware.com/), [Xen](https://xenproject.org/), [KVM](https://www.linux-kvm.org/)) y el uso de contenedores ([Docker](https://www.docker.com/), [Kubernetes](https://kubernetes.io/)) permiten compartir recursos infrautilizados; ejemplo dado: sustituir cuatro servidores dedicados con una carga del 20 % cada uno por un solo hipervisor que preste el mismo servicio.

Las otras cinco tratan de las conexiones a las bases de datos ([RWEB 0024](https://rweb.greenit.fr/es/fiches/RWEB_0024-conectarse-a-una-base-de-datos-solo-si-es-necesario), que también cita el [criterio 7.1](../../backend/7-1_cache-serveur/)), la división en módulos ([RWEB 0028](https://rweb.greenit.fr/es/fiches/RWEB_0028-crear-una-arquitectura-de-aplicaciones-modular)), los procesamientos de JavaScript demasiado largos ([RWEB 0053](https://rweb.greenit.fr/es/fiches/RWEB_0053-evitar-los-tiempos-de-bloqueo-con-tratamientos-de-javascript-demasiado-largos), que también cita el [criterio 6.1](../../frontend/6-1_poids-requetes-ecran/)), el ensamblaje de las páginas mediante un Service Worker ([RWEB 0060](https://rweb.greenit.fr/es/fiches/RWEB_0060-ahorrar-ancho-de-banda-con-un-serviceworker)) y el almacenamiento de los archivos en la nube ([RWEB 0080](https://rweb.greenit.fr/es/fiches/RWEB_0080-almacenar-datos-en-la-nube)).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) tienen una recomendación que corresponde a los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) del criterio, en el criterio de éxito «{{< lang en >}}Automated scaling{{< /lang >}}» de la ficha [**«{{< lang en >}}Use automation wisely{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#use-automation-wisely): «{{< lang en >}}Regularly review infrastructure utilization and reduce allocated capacity when resources are consistently underused. […] Use autoscaling, buffering, throttling and other techniques to scale resource utilization to avoid overprovisioning.{{< /lang >}}»

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**: «El alojamiento lo asegura el Ministerio mediante la oferta ECO en modo Legacy basada en máquinas virtuales, sin elasticidad.» El alojamiento depende aquí de una oferta interna compartida, en la que el equipo de proyecto no puede activar por sí mismo un mecanismo de elasticidad: la no conformidad se debe tanto a la oferta de alojamiento como al equipo de producto.

Por el contrario, una [auditoría de ecodiseño realizada por OCTO Technology sobre la herramienta C'Bilan (ICDC Informatique)](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique) (en francés), documentada mediante un análisis del ciclo de vida (ACV) completo, cuantifica con precisión el interés de compartir recursos. Se compararon tres escenarios acumulativos: la optimización de los contenedores (supresión de las réplicas superfluas en un servicio considerado no crítico, vCPU 10,4 → 5,6, **-20 % de impactos**), el paso a «{{< lang en >}}Prod Only{{< /lang >}}» (supresión de los entornos de preproducción, vCPU 10,4 → 1,4, **-35 % de impactos**) y, por último, el **uso compartido de la base de datos con otros 4 servicios** (**-80 % de impactos**): el servidor de base de datos dedicado a C'Bilan permanecía encendido todo el tiempo para un uso puntual y pocas solicitudes. Ninguno de los tres es elasticidad en sentido estricto: el primero retira capacidad inútil, el segundo corresponde al [criterio 3.7](../3-7_environnements-developpement-test/) (entornos que no son de producción) y el tercero, a la mutualización de la ficha [RWEB 0092](#sources-rweb-greenit). Todos parten de la constatación a la que apunta el primer medio de prueba: unos recursos asignados muy por encima de los consumidos.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (medio asociativo sobre tecnología digital responsable) marcan este criterio como **«No aplicable»**: «no utilizamos una solución Docker o Kubernetes, nuestra configuración de servidor es suficiente para gestionar un flujo medio de usuarios [...] adaptamos el servicio con el paso de los años en función de la demanda.» Sin embargo, la casilla «Aplicabilidad» del criterio solo excluye los servicios que no se basan en recursos de servidor, y este medio tiene uno. Que la elasticidad no sea indispensable con una carga baja o estable lo dice la ficha [RWEB 0027](#sources-rweb-greenit), no el RGESN. En cambio, el ajuste que se hace de un año a otro podría servir para el primer medio de prueba: la relación entre recursos asignados y consumidos, seguida a lo largo del tiempo.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) valida este criterio porque su proveedor de alojamiento, Scalingo, «permite modular la cantidad de recursos», con herramientas de autoscaling «no utilizadas a día de hoy». Sin embargo, los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) piden demostrar la adaptación, no la posibilidad de activarla. El caso siguiente, con el mismo proveedor de alojamiento, muestra una adaptación realmente implantada.

El episodio 12 del programa de entrevistas [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (en francés) comparte la experiencia de un sitio público dirigido a profesionales (consulta de datos, sin transacciones), alojado en [Scalingo](https://scalingo.com/): el propio contenedor de **producción** se **reduce a cero entre las 22 h y las 7 h** mediante la API de la plataforma, ya que el uso del servicio se limita al horario de oficina de sus usuarios. El cliente aceptó este apagado nocturno (9 h de 24, es decir, el 37,5 % del tiempo), pero no el del fin de semana, ya que algunos usuarios podían conectarse fuera del horario habitual. La reducción de los costes, con una facturación por minuto, pesó tanto como el argumento ambiental. El contenedor se dimensionó además con el tamaño más pequeño de la plataforma (tamaño «S») y se validó con una prueba de carga de 1000 peticiones enviadas seguidas, sin que hiciera falta un tamaño superior para unos 80 usuarios.

El [análisis del ciclo de vida de la mensajería Treebal](https://gauthierroussilhe.com/book/treebal/SENSIBILITES.html) (Eric Fourboul y Gauthier Roussilhe para Treebal, 2021-2022) cuantifica el coste de una infraestructura infrautilizada. En la fecha del estudio, sus 6 nodos de Kubernetes procesaban 13 000 mensajes al día y pueden absorber 429 000, es decir, 33 veces más. Cuanto más aumenta la carga, más baja la huella de carbono del centro de datos por mensaje, hasta un mínimo un 97,5 % inferior al medido con la carga actual. Por encima de 429 000 mensajes, la arquitectura añade un nodo por cada 71 500 mensajes diarios, para mantener lo más bajo posible el impacto por mensaje. Esta cifra solo se refiere al cálculo y al almacenamiento: la huella total de un mensaje sigue estando dominada por los smartphones (véase el [criterio 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de sistemas, Desarrollador

- el [criterio 3.7](../3-7_environnements-developpement-test/) (entornos de desarrollo y de prueba): la misma adaptación, para los entornos que no son de producción;
- el [criterio 7.1](../../backend/7-1_cache-serveur/) (caché de servidor): una caché absorbe los picos sin añadir servidores;
- el [criterio 8.9](../../hebergement/8-9_duplication-donnees/) (duplicación de los datos): el nivel de disponibilidad previsto fija la capacidad de reserva;
- el [criterio 8.10](../../hebergement/8-10_decalage-asynchrone/) (procesamientos diferidos): aplazar los cálculos suaviza la carga.

{{% /tab %}}
{{< /tabs >}}
