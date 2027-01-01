---
weight: 200
title: "3.2 - Elastic architecture and resource adaptation"
description: "RGESN criterion 3.2: why and how to adapt server resources dynamically to the service's actual consumption, rather than oversizing the infrastructure."
icon: "auto_graph"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service run on an architecture that can tailor resource use to the service’s consumption?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Architecture |
| **Criterion** | 3.2 |
| **Phase** | Design |
| **Priority** | Recommended |
| **Difficulty** | High |
| **Applicability** | N/A if the service does not use server resources |
| **Occupations concerned** | Systems architect, Developer, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.2/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

The goal is to avoid an oversized architecture and opt one that can dynamically adjust resource use based on demand from the service, and scale up when necessary. This helps to optimise energy efficiency and avoid wasting unnecessary resources.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Obtain a detailed assessment of the need and the number of users to adapt the required IT resources accordingly. Ensure that the architecture can adapt in an optimal fashion, so that only IT resources that are strictly necessary to meeting the service’s fluctuating demand are allocated.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The digital service runs on an architecture that can adapt allocated resources to demand. Several means of testing can be considered to ensure this, for instance:

- **Monitoring the evolution of the ratio between allocated and consumed resources**: build a comparison between allocated and consumed resources over a period of time and correct existing shortcomings in terms of adaptation. Resource monitoring tools can also be set up to collect data on CPU usage, memory, bandwidth, etc.
- **Scale-up simulation**: Verify whether the architecture is able to automatically detect increased demand and dynamically allocate the resources needed to maintain performance. Real-world scalability tests are also useful.
- **Self-tuning mechanisms**: These self-tuning mechanisms are triggered automatically based on load conditions (e.g., using auto-scaling mechanisms to dynamically create instances of the service based on demand).

Demonstrate that the architecture's resource consumption is tailored to the service’s needs in the Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems architect, Developer

**1. Measure the actual load curve** before sizing anything, as the implementation section requires. The web server's access log is enough for an initial reading: with the default format of Nginx or Apache, this command counts requests per hour.

```sh
awk '{ print substr($4, 2, 14) }' access.log | sort | uniq -c
```

The gap between the busiest and the quietest hour shows what elasticity can save. A service used during office hours, almost empty at night and at weekends, is the most favourable case.

**2. Calculate the ratio between allocated and consumed resources**, the first testing method mentioned. On Kubernetes, with Prometheus, cAdvisor and kube-state-metrics:

```promql
sum(rate(container_cpu_usage_seconds_total{namespace="production", container!=""}[5m]))
  / sum(kube_pod_container_resource_requests{namespace="production", resource="cpu"})
```

A ratio that stays low over time, for example below 50%, is a sign of oversizing. For virtual machines, the providers' recommendation tools ([“Tools”](#complement-outils) tab) give the same information, machine by machine.

**3. Choose the adjustment mechanism** based on this curve: horizontal scaling for a variable load, scaling to zero for a service that is often idle, scheduled reduction for a predictable load, periodic resizing for a fixed-size machine. For example, with Kubernetes' Horizontal Pod Autoscaler:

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

The percentage is calculated on the resources requested by each container (`resources.requests`): without them, the autoscaler cannot work.

**4. Check with a load ramp-up**, the second testing method: run the k6 scenario from [criterion 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) and watch the number of replicas with `kubectl get hpa api --watch`. Also check that it scales back down after the test: by default, the autoscaler waits for five minutes of low load before removing replicas.

**5. Demonstrate the adaptation in the ecodesign declaration**, as the testing methods require: the load curve, the ratio between allocated and consumed resources over a period, the adjustment mechanism and the result of the ramp-up.

{{% /tab %}}

{{% tab tabName="Tools" id="Outils" %}}

Occupation(s) concerned: Systems architect, Developer

**Adjusting resources in real time according to the load:**
- On Kubernetes, the [Horizontal Pod Autoscaler](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) (built in) adjusts the number of pods according to CPU or memory. [KEDA](https://keda.sh/) (CNCF, open source) also allows **scale-to-zero**: a service without traffic goes down to zero replicas, then restarts at the first event. This is the automated equivalent of the night-time shutdown mentioned in [RWEB factsheet 0027](#sources-rweb-greenit).
- Outside Kubernetes, the cloud providers' auto-scaling groups ([AWS Auto Scaling](https://aws.amazon.com/autoscaling/), with equivalents at GCP and Azure) follow the same logic.
- **Serverless** (AWS Lambda, Google Cloud Functions, Cloudflare Workers…) allocates no resources between two invocations: it is the most advanced form of the load-based dynamic provisioning that the [GR491](#sources-inr-gr491) asks for. Its drawback is the **cold start**: each new instance created after a period of inactivity adds latency and consumption that can offset part of the gain, particularly for calls that are infrequent but regular.
- **Managed services** (managed databases, managed Kubernetes…) pool resources between many customers, like the virtualisation described in [RWEB factsheet 0092](#sources-rweb-greenit), but operated by the provider.

**Periodically resizing a fixed-size machine** in light of its actual use answers a question in the [GR491](#sources-inr-gr491): is the number of cores allocated based on actual use? The platforms offer a recommendation tool:

| Tool | Documented rule |
|---|---|
| [VCF Operations](https://blogs.vmware.com/cloud-foundation/2025/08/12/vmware-cloud-foundation-helps-you-optimally-size-vms-and-keep-your-infrastructure-and-workloads-running-smoothly/) (formerly VMware Aria Operations): “Rightsizing” page | oversized and undersized VMs listed with their recommended size; a suggested reduction does not exceed 50% of the current size |
| [AWS Compute Optimizer](https://aws.amazon.com/compute-optimizer/) | 14 days of CloudWatch metrics; each EC2 instance classed as under-provisioned, over-provisioned, optimised or idle |
| [Azure Advisor](https://learn.microsoft.com/en-us/azure/advisor/advisor-cost-recommendations) | 7 days of metrics; shutdown recommended if CPU stays below 3% (95th percentile), below 2% on average over the last 3 days, and outbound traffic below 2% |
| [GCP Recommender](https://docs.cloud.google.com/compute/docs/instances/apply-machine-type-recommendations-for-instances) | 8 days of Cloud Monitoring metrics; machine type recommended according to CPU and memory use |

[**IBM Turbonomic**](https://www.ibm.com/products/turbonomic) (commercial) combines the two approaches in a continuous engine: resizing of VMs and containers, workload placement and Kubernetes replicas, on VMware, AWS, Azure, GCP and OpenShift. Each action is simulated before being executed.

To check over time that these mechanisms work, see the continuous monitoring tools on the [Tools > Run](../../../outils/par-phase-projet/run/) page (Kepler, Scaphandre, cloud providers' dashboards).

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Systems architect

Criterion 3.2 echoes [recommendation 3 of the Hosting family](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) of the [GR491](https://gr491.isit-europe.org/en/) (INR), “Adapt the use of technical equipment to needs”, also mentioned under [criterion 2.7](../../specifications/2-7_maintenance-decommissionnement/) and on the [Tools > Run](../../../outils/par-phase-projet/run/) page. Its criteria can be used directly as tests for this one: are provisioning and deprovisioning dynamic, according to the load? Is the number of cores allocated based on actual use? Are unused cores disabled? Does the size of the physical fleet match the volume of virtual machines to be run?

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Occupation(s) concerned: Systems architect

The [RWEB guidelines by the Collectif GreenIT](https://rweb.greenit.fr/en) link eight factsheets to criterion 3.2; three of them each cover one facet:
- [**RWEB 0027 — “Set up an elastic architecture”**](https://rweb.greenit.fr/en/fiches/RWEB_0027-set-up-an-elastic-architecture): matches the criterion almost word for word. However, the factsheet warns that elasticity has an implementation cost (workload, increased complexity) and is not essential for an application with a low or stable load — example given: automatic resizing according to a schedule (night-time shutdown) or to the number of requests.
- [**RWEB 0091 — “Adapt quality of service and availability level”**](https://rweb.greenit.fr/en/fiches/RWEB_0091-adapt-quality-of-service-and-availability-level): for the same energy efficiency, a data centre with higher availability has a larger environmental footprint (redundant power and cooling chains). The factsheet mentions the web giants, which do not use Tier IV availability everywhere — a failover time of a few seconds if a server goes down remains acceptable for the end user.
- [**RWEB 0092 — “Use virtualized servers”**](https://rweb.greenit.fr/en/fiches/RWEB_0092-use-virtualized-servers): virtualisation ([VMware](https://www.vmware.com/), [Xen](https://xenproject.org/), [KVM](https://www.linux-kvm.org/)) and containerisation ([Docker](https://www.docker.com/), [Kubernetes](https://kubernetes.io/)) make it possible to pool underused resources — example given: replacing four dedicated servers, each loaded at 20%, with a single hypervisor providing the same service.

The other five deal with database connections ([RWEB 0024](https://rweb.greenit.fr/en/fiches/RWEB_0024-avoid-opening-database-connections-when-not-necessary), also mentioned under [criterion 7.1](../../backend/7-1_cache-serveur/)), splitting into modules ([RWEB 0028](https://rweb.greenit.fr/en/fiches/RWEB_0028-create-a-modular-application-architecture)), JavaScript processing that takes too long ([RWEB 0053](https://rweb.greenit.fr/en/fiches/RWEB_0053-avoid-blocking-times-caused-by-long-running-javascript-processes), also mentioned under [criterion 6.1](../../frontend/6-1_poids-requetes-ecran/)), page assembly by a Service Worker ([RWEB 0060](https://rweb.greenit.fr/en/fiches/RWEB_0060-save-bandwidth-with-service-workers)) and storing files in the cloud ([RWEB 0080](https://rweb.greenit.fr/en/fiches/RWEB_0080-store-resources-and-data-in-the-cloud)).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Systems architect, Developer

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) contain a recommendation that matches the criterion's [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle), in the “Automated scaling” success criterion of the guideline [**“Use automation wisely”**](https://www.w3.org/TR/web-sustainability-guidelines/#use-automation-wisely): “Regularly review infrastructure utilization and reduce allocated capacity when resources are consistently underused. […] Use autoscaling, buffering, throttling and other techniques to scale resource utilization to avoid overprovisioning.”

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**: “Hosting is provided by the Ministry through the ECO offer in Legacy mode, based on virtual machines, without elasticity.” Hosting here depends on a shared internal offer, in which the project team cannot enable an elasticity mechanism itself: the non-compliance is as much a matter for the hosting offer as for the product team.

By contrast, an [ecodesign audit by OCTO Technology of the C'Bilan tool (ICDC Informatique)](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique) (in French), documented through a complete life cycle assessment (LCA), gives precise figures for the benefits of pooling. Three cumulative scenarios were compared: optimising the containers (removing superfluous replicas on a service considered non-critical, vCPU 10.4 → 5.6, **-20% impacts**), switching to “Prod Only” (removing the pre-production environments, vCPU 10.4 → 1.4, **-35% impacts**), and finally **sharing the database with 4 other services** (**-80% impacts**): C'Bilan's dedicated database server stayed on permanently for occasional use and few requests. None of the three is elasticity in the strict sense: the first removes unnecessary capacity, the second comes under [criterion 3.7](../3-7_environnements-developpement-test/) (non-production environments), the third is the pooling described in [RWEB factsheet 0092](#sources-rweb-greenit). All start from the situation targeted by the first testing method: resources allocated far beyond those consumed.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (a non-profit media outlet on sustainable digital technology) mark this criterion **“Not applicable”**: “we do not use a Docker or Kubernetes solution, our server configuration is sufficient to handle an average flow of users [...] we adapt the service as the years go by, according to demand.” Yet the criterion's “Applicability” line only excludes services that do not use server resources, and this media outlet has some. It is [RWEB factsheet 0027](#sources-rweb-greenit), not the RGESN, that says elasticity is not essential for a low or stable load. The adjustment made year after year could, however, be used for the first testing method: the ratio between allocated and consumed resources, tracked over time.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) validates this criterion because its hosting provider, Scalingo, “makes it possible to adjust the amount of resources”, with autoscaling tools “not used to date”. Yet the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) ask for the adaptation to be demonstrated, not for the possibility of enabling it. The next case, with the same hosting provider, shows an adaptation that is really in place.

Episode 12 of the French talk show [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (in French) shares experience from a public site for professionals (data consultation, no transactions), hosted on [Scalingo](https://scalingo.com/): the **production** container itself is **scaled down to zero between 10 pm and 7 am** through the platform's API, as the service is only used during its users' office hours. The client accepted this night-time shutdown (9 hours out of 24, i.e. 37.5% of the time), but not at weekends, as some users might log in outside normal hours. The reduction in costs, with billing by the minute, mattered as much as the environmental argument. The container was also sized on the platform's smallest template (size “S”) and validated by a load test of 1,000 requests sent in a row; no larger template was needed for around 80 users.

The [life cycle assessment of the Treebal messaging service](https://gauthierroussilhe.com/book/treebal/SENSIBILITES.html) (Eric Fourboul and Gauthier Roussilhe for Treebal, 2021-2022) quantifies the cost of underused infrastructure. At the time of the study, its 6 Kubernetes nodes processed 13,000 messages a day and could handle 429,000, i.e. 33 times more. The higher the load, the lower the carbon footprint of the data centre per message, down to a floor 97.5% lower than the one measured at the current load. Beyond 429,000 messages, the architecture adds a node for every 71,500 daily messages, to keep the impact per message as low as possible. This figure only concerns computing and storage: the total footprint of a message is still dominated by smartphones (see [criterion 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Systems architect, Developer

- [criterion 3.7](../3-7_environnements-developpement-test/) (development and test environments): the same adaptation, for non-production environments;
- [criterion 7.1](../../backend/7-1_cache-serveur/) (server cache): a cache absorbs peaks without adding servers;
- [criterion 8.9](../../hebergement/8-9_duplication-donnees/) (data duplication): the availability level required determines the backup capacity;
- [criterion 8.10](../../hebergement/8-10_decalage-asynchrone/) (deferred processing): deferring computations smooths out the load.

{{% /tab %}}
{{< /tabs >}}
