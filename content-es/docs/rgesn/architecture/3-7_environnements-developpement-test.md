---
weight: 700
title: "3.7 - Optimización de los entornos de desarrollo, preproducción y prueba"
description: "Criterio 3.7 del RGESN: por qué y cómo optimizar el uso de los entornos de desarrollo, preproducción o prueba en función de las necesidades reales (uso compartido, apagado automático)."
icon: "bedtime"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## ¿Optimiza el servicio digital el uso de los entornos de desarrollo, de preproducción o de prueba en función de sus necesidades?

Texto oficial: RGESN versión 2024 (v2), actualizado el 24 de septiembre de 2024. Traducción no oficial del [texto en francés](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Temática** | Arquitectura |
| **Criterio** | 3.7 |
| **Fase** | Diseño |
| **Prioridad** | Moderado |
| **Dificultad** | Media |
| **Aplicabilidad** | N/A si el servicio digital no se basa en el uso de servidores |
| **Perfiles implicados** | Arquitecto de sistemas, Arquitecto de software, Responsable de RSE/sostenibilidad digital |
| **Enlace permanente (en francés)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.7/ |
{{< /table >}}

---

### Ficha RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objetivo" id="Objectif" %}}

Hacer funcionar servidores o máquinas virtuales que no se utilizan consume recursos. Este criterio busca limitar esta pérdida optimizando el uso de los entornos de desarrollo, de preproducción o de prueba mediante su uso compartido o su apagado en las franjas horarias en que no se utilizan.

{{% /tab %}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Apoyarse en entornos de desarrollo, de preproducción o de prueba compartidos (por ejemplo: una máquina virtual).

Si no es posible, desactivar estos entornos en las franjas horarias en que no se utilizan (por ejemplo, por la noche). La puesta en servicio de estos entornos puede hacerse de nuevo automáticamente a una hora determinada, mediante una señal que permita saber que podrían utilizarse próximamente, o manualmente.

{{% /tab %}}
{{% tab tabName="Medios de prueba o control" id="Moyen de test ou de contrôle" %}}

El criterio se valida si el servicio se apoya en entornos de desarrollo / preproducción / pruebas compartidos, o bien si estos entornos se desactivan en las franjas horarias en que no se utilizan. Indicar en la declaración de ecodiseño del servicio digital las decisiones tomadas para limitar los recursos que utilizan los entornos de desarrollo, de preproducción o de prueba.

{{% /tab %}}
{{< /tabs >}}

---

### Complemento para aplicar esta recomendación

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Puesta en práctica" id="Mise en œuvre" %}}

Perfiles implicados: Arquitecto de sistemas, Arquitecto de software

**1. Registrar las horas de uso reales** de cada entorno que no sea de producción. Basta con el registro de acceso, en el formato por defecto de Nginx o de Apache:

```sh
awk '{ print substr($4, 14, 2) " h" }' access.log | sort | uniq -c
```

Las horas sin peticiones, una vez descontadas las de las sondas de supervisión, son posibles horas de apagado.

**2. Elegir, para cada entorno, entre compartir, apagar y destruir**:

| Uso observado | Elección | Herramientas |
|---|---|---|
| Varios equipos o ramas, de forma continua | compartir, o un entorno por merge request | [«Mutualización»](#complement-mutualisation-environnements-a-la-demande) |
| En horario de oficina | apagar fuera de él | [«Apagado programado»](#complement-extinction-planifiee-outillage-cloud-et-virtualisation) |
| Puntual: prueba de resistencia, parche urgente | crear y después destruir | [«{{< lang en >}}Infrastructure as Code{{< /lang >}}»](#complement-infrastructure-as-code-environnements-sur-mesure) |

**3. Prever la nueva puesta en servicio**, que el RGESN quiere posible «automáticamente a una hora determinada, mediante una señal […] o manualmente». Para la reactivación manual, documentar un comando, por ejemplo en Kubernetes `kubectl scale deployment --all --replicas=1 -n preproduccion`, y comunicar los horarios al equipo.

**4. Comprobar la primera noche**: tras la hora de apagado, `kubectl get pods -n preproduccion` ya no debe mostrar nada. Una máquina virtual apagada conserva su disco y su dirección IP, que a menudo se facturan: un entorno que lleva semanas sin utilizarse se destruye, no se apaga.

**5. Documentar** en la declaración de ecodiseño la lista de los entornos, la elección hecha para cada uno, la franja de apagado y el modo de volver a ponerlo en servicio.

{{% /tab %}}

{{% tab tabName="Apagado programado: herramientas de nube y virtualización" id="Extinction planifiée : outillage cloud et virtualisation" %}}

Perfiles implicados: Arquitecto de sistemas, Arquitecto de software

Para la parte de «desactivar estos entornos en las franjas horarias en que no se utilizan» y su nueva puesta en servicio automática, cada plataforma ofrece herramientas listas para usar, sin necesidad de programar un mecanismo a medida:

- **AWS**: [Instance Scheduler on AWS](https://docs.aws.amazon.com/solutions/latest/instance-scheduler-on-aws/solution-overview.html) es una solución oficial (basada en EventBridge, Lambda y etiquetas de recursos) que detiene y reinicia automáticamente instancias EC2 y RDS según una programación definida por equipo o por entorno. Limitar los entornos que no son de producción al horario de oficina (pasar de 168 h a unas 50 h por semana) permite, según la documentación, hasta un **70 % de ahorro** en estas instancias.
- **Azure**: [DevTest Labs](https://learn.microsoft.com/es-es/azure/devtest-labs/devtest-lab-auto-shutdown) integra de forma nativa políticas de [**auto-shutdown**](https://learn.microsoft.com/es-es/azure/devtest-labs/devtest-lab-auto-shutdown) y de [**auto-start**](https://learn.microsoft.com/es-es/azure/devtest-labs/devtest-lab-auto-startup-vm) aplicadas a todas las VM de un laboratorio, con la posibilidad de personalizar el horario por máquina.
- **Kubernetes**: [KEDA](https://keda.sh/) reduce un despliegue a cero réplicas fuera del horario laboral con un `ScaledObject` con desencadenador `cron` y `minReplicaCount: 0`, y lo vuelve a levantar a la hora prevista. [**DailyClean**](https://github.com/AxaFrance/dailyclean) (AXA France, licencia MIT), diseñado para este uso («{{< lang en >}}Save the planet by auto turn off your pods on kubernetes{{< /lang >}}»), apaga y enciende pods, Deployments o StatefulSets mediante CronJob, y permite una reactivación manual desde su interfaz. El operador [**kube-green**](https://kube-green.dev/) (licencia MIT) actúa sobre un espacio de nombres: un recurso `SleepInfo` fija los días, la hora de suspensión (`sleepAt`) y la de reactivación (`wakeUpAt`), y puede excluir un despliegue. En el [ejemplo de OCTO](https://blog.octo.com/arreter-ses-environnements-avec-kubernetes) (en francés), un apagado de 19:30 a 8:00 y todo el fin de semana corta el entorno 110 h 30 min de las 168 h de una semana, es decir, unos dos tercios del tiempo.
- **Virtualización VMware en instalaciones propias**: **VCF Operations** (antes VMware Aria Operations, y antes vRealize Operations) ofrece el panel [**«{{< lang en >}}Environmental Impact of Idle VMs{{< /lang >}}»**](https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-operations/8-16/vmware-aria-operations-configuration-guide-8-16/predefined-dashboards-in-vrealize-operations-manager/sustainability-dashboards/environmental-impact-of-idle-vms-dashboard.html): cuantifica la energía (Wh) y las emisiones (kg CO2) de las VM inactivas, y recomienda apagarlas o suprimirlas. No es un planificador, sino una herramienta de detección: el equipo apaga después los entornos detectados, a mano o con un script de vSphere.

**¿Cuesta más un apagado seguido de un arranque de lo que aporta?** No, en cuanto el apagado dura unos minutos. El grupo [EcoInfo](https://www.eco-info.org/spip_article132.html) (en francés) midió en 2009 la energía de un ciclo de apagado y arranque en dos servidores físicos: apagar resulta rentable a partir de unos 6 minutos de inactividad (5 min 53 s en uno, 5 min 58 s en el otro). Un apagado de noche o de fin de semana lo supera con creces.

{{% /tab %}}

{{% tab tabName="Mutualización: entornos bajo demanda" id="Mutualisation : environnements à la demande" %}}

Perfiles implicados: Arquitecto de software, Responsable de RSE/sostenibilidad digital

El criterio cita también el uso compartido como alternativa al apagado programado. Una variante moderna de esta mutualización consiste en dejar de mantener entornos de preproducción permanentes y generar uno **bajo demanda**, durante el tiempo exacto de la necesidad: las [Review Apps de GitLab](https://docs.gitlab.com/ci/review_apps/) despliegan automáticamente un entorno efímero para cada merge request y lo detienen en cuanto la rama se fusiona o se suprime, o tras un plazo definido con `auto_stop_in` (por ejemplo, una semana), para evitar que se acumulen entornos de revisión olvidados. El mismo principio existe en la mayoría de las plataformas de despliegue continuo (Vercel, Netlify, Heroku Review Apps…) con el nombre de «entornos de vista previa» o «{{< lang en >}}preview deployments{{< /lang >}}».

Este enfoque responde a la vez a los dos aspectos del criterio: comparte la infraestructura subyacente (un único mecanismo de despliegue para todos los entornos de revisión) y garantiza que ningún entorno siga activo más allá de su necesidad real, sin una programación de apagado manual.

**Las construcciones de integración continua** utilizan también entornos de prueba. El catálogo [REIPRO](https://github.com/cnumr/best-practices-packaged-software) del CNUMR (en francés), escrito para la integración de paquetes de software, propone [limitar su frecuencia](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/10_limiter-la-frequence-de-lancement-des-builds.md): reservar para cada pull request los pipelines que le afectan y ejecutar los demás, como el de la próxima versión principal, una vez al mes. Aconseja también [repartirlas en el tiempo](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/11_repartir-les-builds-dans-le-temps.md) entre proyectos: si 50 proyectos ejecutan la misma construcción al mismo tiempo, los servidores de construcción deben dimensionarse para ese pico.

{{% /tab %}}

{{% tab tabName="Infrastructure as Code: entornos a medida" id="Infrastructure as Code : environnements sur mesure" %}}

Perfiles implicados: Arquitecto de sistemas, Arquitecto de software

Las [Review Apps](#complement-mutualisation-environnements-a-la-demande) cubren el entorno de vista previa vinculado a una merge request, pero no un entorno de forma libre (número de máquinas, topología de red) que se necesite de forma puntual: validar un parche urgente en condiciones cercanas a la producción, o realizar una prueba de resistencia. Describir la infraestructura como código con [**Terraform**](https://www.hashicorp.com/en/products/terraform), su fork con licencia libre [**OpenTofu**](https://opentofu.org/) (mismos comandos: `tofu apply`, `tofu destroy`), o [**Ansible**](https://docs.ansible.com/) la hace reproducible y desechable: `terraform apply` crea el entorno necesario y `terraform destroy` lo suprime por completo, sin dejar máquinas apagadas pero todavía asignadas (almacenamiento, IP…), a diferencia de un apagado programado.

- **Terraform**: [HCP Terraform](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/settings/deletion) (antes Terraform Cloud) automatiza esta destrucción: un workspace puede destruirse en una fecha fijada o tras un periodo de inactividad, sin limpieza manual.
- **Ansible**: sin agente, es adecuado para la orquestación puntual de bancos de pruebas completos: [TestRail describe](https://www.testrail.com/blog/ansible-ephemeral-testing/) el aprovisionamiento de «cientos de VM o contenedores que representan miles de microservicios interdependientes» para una campaña de pruebas de rendimiento, que después se destruyen. Para repetir una prueba, se vuelve a aprovisionar el entorno de forma idéntica en lugar de restaurar bases de datos y sistemas de archivos.

Estas necesidades puntuales, sin horario fijo, no encajan bien con el [apagado programado](#complement-extinction-planifiee-outillage-cloud-et-virtualisation): les conviene más la creación y la destrucción bajo demanda.

{{% /tab %}}
{{< /tabs >}}

---

### Qué dicen otras fuentes

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Perfiles implicados: Arquitecto de sistemas, Arquitecto de software, Responsable de RSE/sostenibilidad digital

La [recomendación n.º 2](https://gr491.isit-europe.org/en/crit.php?id=2-architecture-apart-from-production-which-may-have-a-109349) (familia Arquitectura) del [GR491](https://gr491.isit-europe.org/en/) del Institut du Numérique Responsable, clasificada como **«recomendación imprescindible»**, plantea la misma pregunta: «¿Se apagan o se retiran los entornos que no son de producción (DEV, QA, ...) fuera de las franjas de uso?». Su justificación coincide con la del RGESN: «Cuando los entornos no se utilizan, no deben estar activos, para reducir los consumos energéticos.»

El GR491 cita como apoyo una tasa del **30 % de servidores «comatosos»**. La cifra procede de un estudio de 2015 de la consultora Anthesis y de Jonathan Koomey, investigador asociado en Stanford, [recogido por Computerworld](https://www.computerworld.com/article/2937408/1-in-3-data-center-servers-is-a-zombie.html): de cerca de 4000 servidores físicos, el 30 % no había prestado ningún servicio informático desde hacía seis meses o más. El estudio trata de servidores de producción olvidados, no de entornos de prueba.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Perfiles implicados: Arquitecto de sistemas, Arquitecto de software

Las [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) del W3C (versión del 14 de diciembre de 2026) coinciden con este criterio en la ficha [**«{{< lang en >}}Avoid maintaining unnecessary virtualized environments or containers{{< /lang >}}»**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers): «{{< lang en >}}Reduce the number of active environments by deactivating, offlining, or removing unused or redundant virtual and physical environments (e.g., containers and virtual machines) wherever this can be done without reducing required security, isolation, or compliance guarantees. Optimize active environments by tailoring resource allocations to actual workload demand, sharing common services, and eliminating duplicate tasks while maintaining necessary isolation.{{< /lang >}}»

La primera frase corresponde al apagado; «{{< lang en >}}sharing common services{{< /lang >}}», al uso compartido.

{{% /tab %}}
{{< /tabs >}}

---

### Para saber más

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Casos prácticos" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (ministerios de Territorios, Ecología y Vivienda, declaración del 3 de abril de 2025) marca este criterio como **«No validado»**, con esta justificación: «El servicio digital utiliza entornos de desarrollo, preproducción y/o pruebas que funcionan actualmente de forma continua.» Esta constatación es el punto de partida de la etapa 1 de la [«Puesta en práctica»](#complement-mise-en-oeuvre): registrar las horas de uso reales de estos entornos.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaración del 23 de abril de 2025) valida este criterio: sus entornos de preproducción por funcionalidad «se destruyen en cuanto dejan de utilizarse (PR fusionada en la rama principal)», lo que corresponde a la [«Mutualización: entornos bajo demanda»](#complement-mutualisation-environnements-a-la-demande). Su único entorno de preproducción permanente (*staging*) es «compartido en el sentido de que es único», lo que los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle) aceptan. La declaración no dice si se apaga fuera de las horas de uso, como permitiría la etapa 2 de la [«Puesta en práctica»](#complement-mise-en-oeuvre).

La [auditoría de OCTO Technology sobre la herramienta C'Bilan](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique) (en francés), que también cita el [criterio 3.2](../3-2_architecture-elastique/#plus-loin-retours-dexperience), cuantifica la supresión de los entornos de preproducción: sumada a la reducción de las réplicas, eleva la bajada de los impactos del 20 al 35 %.

El episodio 12 del programa de entrevistas [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (en francés) relata el caso de un sitio público (consulta de datos para profesionales, sin transacciones ni autenticación) que estuvo **8 meses sin ningún entorno de preproducción** entre los puestos de desarrollo y la producción. A cambio, los errores se detectaban en unos minutos con una herramienta de seguimiento de errores de tipo Sentry y se corregían en menos de una hora. Para una operación arriesgada, como una migración de base de datos, el equipo creaba una [Review App de Scalingo](https://doc.scalingo.com/platform/app/review-apps) durante unos minutos o unas horas y después la destruía. A la luz de los [«Medios de prueba o control»](#rgesn-moyen-de-test-ou-de-controle), sin entorno permanente no hay nada que apagar, y estos entornos temporales corresponden a la [«Mutualización: entornos bajo demanda»](#complement-mutualisation-environnements-a-la-demande): el criterio se validaría, siempre que se describiera esta decisión en la declaración de ecodiseño.

{{% /tab %}}

{{% tab tabName="Criterios relacionados" id="Critère associé" %}}

Perfiles implicados: Arquitecto de sistemas, Responsable de RSE/sostenibilidad digital

- el [criterio 3.2](../3-2_architecture-elastique/) (arquitectura elástica): el mismo principio para la **producción**, cuyos recursos siguen la carga, mientras que el 3.7 apaga según un horario o bajo demanda;
- el [criterio 2.7](../../specifications/2-7_maintenance-decommissionnement/) (mantenimiento y retirada del servicio): la supresión de los entornos que ya no se usan.

{{% /tab %}}
{{< /tabs >}}
