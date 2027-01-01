---
weight: 700
title: "3.7 - Optimising development, preproduction and test environments"
description: "RGESN criterion 3.7: why and how to optimise the use of development, preproduction and test environments according to actual needs (pooling, automatic shutdown)."
icon: "bedtime"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Does the digital service optimise the use of development, preproduction and test environments according to its needs?

Official text: RGESN version 2024 (v2), updated 24 September 2024. [English translation by Arcep](https://en.arcep.fr/uploads/tx_gspublication/general_policy_framework_for_the_ecodesign_of_digital_services_version_2024.pdf) (CC BY-SA 4.0)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Theme** | Architecture |
| **Criterion** | 3.7 |
| **Phase** | Design |
| **Priority** | Moderate |
| **Difficulty** | Medium |
| **Applicability** | N/A if the digital service does not use a server |
| **Occupations concerned** | Systems architect, Software architect, CSR/digital sustainability manager |
| **Permanent link (in French)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.7/ |
{{< /table >}}

---

### RGESN factsheet

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Goal" id="Objectif" %}}

Running unused servers or virtual machines consumes resources. This criterion aims to limit this loss by optimising the use of development, pre-production or test environments by pooling or shutting down their operation during the time slots when they are not used.

{{% /tab %}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Rely on multi-tenant development, pre-production, or test environments (e.g., virtual machines). If this is not possible, disable them during time slots when they are not used (e.g. at night). The return to service can be done automatically at a given time, via a signal indicating that it could be used soon, or manually.

{{% /tab %}}
{{% tab tabName="Testing and monitoring methods" id="Moyen de test ou de contrôle" %}}

The criterion is validated if the service relies on multi-tenant development/pre-production/test environments, or if these environments are disabled during time slots when they are not used. Indicate the choices made to limit the resources used by the development, pre-production or test environments in the digital service’s Ecodesign declaration of conformity.

{{% /tab %}}
{{< /tabs >}}

---

### Putting this recommendation into practice

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Implementation" id="Mise en œuvre" %}}

Occupation(s) concerned: Systems architect, Software architect

**1. Record the actual hours of use** of each non-production environment. The access log is enough, in the default format of Nginx or Apache:

```sh
awk '{ print substr($4, 14, 2) " h" }' access.log | sort | uniq -c
```

The hours without requests, once those from monitoring probes have been removed, are possible shutdown hours.

**2. For each environment, choose between pooling, switching off and destroying**:

| Observed use | Choice | Tools |
|---|---|---|
| Several teams or branches, continuously | pool, or one environment per merge request | [“Pooling”](#complement-mutualisation-environnements-a-la-demande) |
| During office hours | switch off outside those hours | [“Scheduled shutdown”](#complement-extinction-planifiee-outillage-cloud-et-virtualisation) |
| Occasional: endurance test, urgent fix | create then destroy | [“Infrastructure as Code”](#complement-infrastructure-as-code-environnements-sur-mesure) |

**3. Plan the return to service**, which according to the RGESN can be done “automatically at a given time, via a signal […] or manually”. For manual wake-up, document a command, for example on Kubernetes `kubectl scale deployment --all --replicas=1 -n staging`, and tell the team what the hours are.

**4. Check the first night**: after the shutdown time, `kubectl get pods -n staging` should no longer list anything. A virtual machine that has been stopped keeps its disk and its IP address, which are often billed: an environment that has not been used for weeks should be destroyed rather than switched off.

**5. Document** in the ecodesign declaration the list of environments, the choice made for each one, the shutdown hours and how they return to service.

{{% /tab %}}

{{% tab tabName="Scheduled shutdown: cloud and virtualisation tools" id="Extinction planifiée : outillage cloud et virtualisation" %}}

Occupation(s) concerned: Systems architect, Software architect

To “disable them during time slots when they are not used” and bring them back automatically, each platform offers ready-made tools, so there is no need to script a custom mechanism:
- **AWS** — [Instance Scheduler on AWS](https://docs.aws.amazon.com/solutions/latest/instance-scheduler-on-aws/solution-overview.html) is an official solution (based on EventBridge, Lambda and resource tags) that automatically stops and restarts EC2 and RDS instances according to a schedule defined per team or per environment. According to the documentation, limiting non-production environments to office hours (from 168 hours to about 50 hours a week) can bring **savings of up to 70%** on these instances.
- **Azure** — [DevTest Labs](https://learn.microsoft.com/en-us/azure/devtest-labs/devtest-lab-auto-shutdown) natively includes [**auto-shutdown**](https://learn.microsoft.com/en-us/azure/devtest-labs/devtest-lab-auto-shutdown) and [**auto-start**](https://learn.microsoft.com/en-us/azure/devtest-labs/devtest-lab-auto-startup-vm) policies applied to all the VMs in a lab, with the option of customising the schedule for each machine.
- **Kubernetes** — [KEDA](https://keda.sh/) scales a deployment down to zero replicas outside working hours with a `ScaledObject` that has a `cron` trigger and `minReplicaCount: 0`, then brings it back up at the scheduled time. [**DailyClean**](https://github.com/AxaFrance/dailyclean) (AXA France, MIT licence), designed for this purpose (“Save the planet by auto turn off your pods on kubernetes”), switches pods, Deployments or StatefulSets off and on by CronJob, and allows a manual wake-up from its interface. The [**kube-green**](https://kube-green.dev/) operator (MIT licence) acts on a namespace: a `SleepInfo` resource sets the days, the time of going to sleep (`sleepAt`) and of waking up (`wakeUpAt`), and can exclude a deployment. In [OCTO's example](https://blog.octo.com/arreter-ses-environnements-avec-kubernetes) (in French), a shutdown from 7.30 pm to 8 am and throughout the weekend switches the environment off for 110 hours 30 out of the 168 hours in a week, i.e. about two thirds of the time.
- **On-premises VMware virtualisation** — **VCF Operations** (formerly VMware Aria Operations, and before that vRealize Operations) offers the [**“Environmental Impact of Idle VMs”**](https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-operations/8-16/vmware-aria-operations-configuration-guide-8-16/predefined-dashboards-in-vrealize-operations-manager/sustainability-dashboards/environmental-impact-of-idle-vms-dashboard.html) dashboard: it quantifies the energy (Wh) and emissions (kg CO2) of idle VMs, and recommends switching them off or deleting them. It is not a scheduler but a detection tool: the team then switches off the environments identified, by hand or with a vSphere script.

**Does stopping and then restarting cost more than it saves?** No, as soon as the shutdown lasts a few minutes. In 2009, the [EcoInfo](https://www.eco-info.org/spip_article132.html) group (in French) measured the energy of a shutdown and restart cycle on two physical servers: switching off becomes worthwhile beyond about 6 minutes of inactivity (5 min 53 s for one, 5 min 58 s for the other). A night-time or weekend shutdown is far above that.

{{% /tab %}}

{{% tab tabName="Pooling: on-demand environments" id="Mutualisation : environnements à la demande" %}}

Occupation(s) concerned: Software architect, CSR/digital sustainability manager

The criterion also mentions pooling as an alternative to scheduled shutdown. A modern version of this pooling is to stop maintaining permanent preproduction environments altogether, and to generate one **on demand**, for exactly as long as it is needed: [GitLab's Review Apps](https://docs.gitlab.com/ci/review_apps/) automatically deploy a temporary environment for each merge request, then stop it as soon as the branch is merged or deleted — or after a period defined with `auto_stop_in` (one week, for example), to avoid a build-up of forgotten review environments. The same principle exists on most continuous deployment platforms (Vercel, Netlify, Heroku Review Apps…) under the name of “preview environments” or “preview deployments”.

This approach covers both sides of the criterion at once: it pools the underlying infrastructure (a single deployment mechanism for all review environments) while guaranteeing that no environment stays active beyond its actual need, without a shutdown schedule to maintain by hand.

**Continuous integration builds** also use test environments. The CNUMR's [REIPRO](https://github.com/cnumr/best-practices-packaged-software) guidelines, written for the integration of software packages, suggest [limiting their frequency](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/10_limiter-la-frequence-de-lancement-des-builds.md): keep for each pull request only the pipelines that concern it, and run the others, such as the one for the next major version, once a month. They also recommend [spreading them over time](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/11_repartir-les-builds-dans-le-temps.md) between projects: if 50 projects run the same build at the same time, the build servers have to be sized for this peak.

{{% /tab %}}

{{% tab tabName="Infrastructure as Code: tailor-made environments" id="Infrastructure as Code : environnements sur mesure" %}}

Occupation(s) concerned: Systems architect, Software architect

[Review Apps](#complement-mutualisation-environnements-a-la-demande) cover the preview environment linked to a merge request, but not a free-form environment (number of machines, network topology) that is needed occasionally: validating an urgent fix in conditions close to production, or running an endurance test. Describing the infrastructure as code with [**Terraform**](https://www.hashicorp.com/en/products/terraform), its fork under a free licence [**OpenTofu**](https://opentofu.org/) (same commands: `tofu apply`, `tofu destroy`), or [**Ansible**](https://docs.ansible.com/) makes it reproducible and disposable: `terraform apply` creates the environment required, `terraform destroy` removes it entirely, without leaving behind machines that are switched off but still allocated (storage, IP…), unlike a scheduled shutdown.
- **Terraform** — [HCP Terraform](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/settings/deletion) (formerly Terraform Cloud) automates this destruction: a workspace can be destroyed on a set date or after a period of inactivity, without manual clean-up.
- **Ansible** — agentless, it is suitable for the occasional orchestration of complete test benches: [TestRail describes](https://www.testrail.com/blog/ansible-ephemeral-testing/) provisioning hundreds of VMs or containers representing thousands of interdependent microservices for a performance test campaign, then destroying them. To replay a test, an identical environment is provisioned again instead of restoring databases and file systems.

These occasional needs, with no fixed hours, are not well suited to [scheduled shutdown](#complement-extinction-planifiee-outillage-cloud-et-virtualisation): on-demand creation and destruction suit them better.

{{% /tab %}}
{{< /tabs >}}

---

### What other sources say

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Occupation(s) concerned: Systems architect, Software architect, CSR/digital sustainability manager

[Recommendation 2](https://gr491.isit-europe.org/en/crit.php?id=2-architecture-apart-from-production-which-may-have-a-109349) (Architecture family) of the Institut du Numérique Responsable's [GR491](https://gr491.isit-europe.org/en/), “Anticipate the operation of services”, contains a criterion classed as **“Essential”** that asks the same question: “Are the environments other than production (DEV, QA, ...) switched off or decommissioned outside the ranges of use”? Its justification matches that of the RGESN: when environments are not being used, they must not be active, in order to reduce energy consumption.

In support of this, the GR491 mentions a rate of **30% of “comatose” servers**. The figure comes from a 2015 study by the consultancy Anthesis and Jonathan Koomey, a research fellow at Stanford, [reported by Computerworld](https://www.computerworld.com/article/2937408/1-in-3-data-center-servers-is-a-zombie.html): out of almost 4,000 physical servers, 30% had not delivered any computing service for six months or more. The study concerns forgotten production servers, not test environments.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Occupation(s) concerned: Systems architect, Software architect

The W3C's [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) (version of 14 December 2026) overlap with this criterion in the guideline [**“Avoid maintaining unnecessary virtualized environments or containers”**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers): “Reduce the number of active environments by deactivating, offlining, or removing unused or redundant virtual and physical environments (e.g., containers and virtual machines) wherever this can be done without reducing required security, isolation, or compliance guarantees. Optimize active environments by tailoring resource allocations to actual workload demand, sharing common services, and eliminating duplicate tasks while maintaining necessary isolation.”

The first sentence corresponds to shutdown, “sharing common services” to pooling.

{{% /tab %}}
{{< /tabs >}}

---

### Going further

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Case studies" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Regional Planning, Ecology and Housing ministries, declaration of 3 April 2025) marks this criterion **“Not validated”**, with this justification: “The digital service uses development, preproduction and/or test environments, which currently run continuously.” This observation is the starting point of step 1 of the [“Implementation”](#complement-mise-en-oeuvre) tab: recording the actual hours of use of these environments.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, declaration of 23 April 2025) validates this criterion: its preproduction environments for each feature “are destroyed as soon as they are no longer used (PR merged into the main branch)”, which corresponds to [“Pooling: on-demand environments”](#complement-mutualisation-environnements-a-la-demande). Its only permanent preproduction environment (*staging*) is “shared in the sense that there is only one”, which the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle) accept. The declaration does not say whether it is switched off outside hours of use, which step 2 of the [“Implementation”](#complement-mise-en-oeuvre) tab would allow.

[OCTO Technology's audit of the C'Bilan tool](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique) (in French), also mentioned under [criterion 3.2](../3-2_architecture-elastique/#plus-loin-retours-dexperience), quantifies the removal of preproduction environments: added to the reduction in replicas, it takes the decrease in impacts from 20 to 35%.

Episode 12 of the French talk show [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (in French) reports the case of a public site (data consultation for professionals, without transactions or authentication) that spent **8 months without any preproduction environment** between the development machines and production. In return, errors were detected within a few minutes by a Sentry-type error tracking tool and fixed in less than an hour. For a risky operation, such as a database migration, the team created a [Scalingo Review App](https://doc.scalingo.com/platform/app/review-apps) for a few minutes or a few hours, then destroyed it. In terms of the [“Testing and monitoring methods”](#rgesn-moyen-de-test-ou-de-controle), without a permanent environment there is nothing to switch off, and these temporary environments come under [“Pooling: on-demand environments”](#complement-mutualisation-environnements-a-la-demande): the criterion would be validated, provided that this choice is described in the ecodesign declaration.

{{% /tab %}}

{{% tab tabName="Related criteria" id="Critère associé" %}}

Occupation(s) concerned: Systems architect, CSR/digital sustainability manager

- [criterion 3.2](../3-2_architecture-elastique/) (elastic architecture): the same principle for **production**, whose resources follow the load, whereas 3.7 switches off according to a schedule or on demand;
- [criterion 2.7](../../specifications/2-7_maintenance-decommissionnement/) (maintenance and decommissioning): the removal of environments that are no longer used.

{{% /tab %}}
{{< /tabs >}}
