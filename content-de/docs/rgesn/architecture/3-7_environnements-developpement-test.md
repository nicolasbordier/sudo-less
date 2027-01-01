---
weight: 700
title: "3.7 - Optimierung der Entwicklungs-, Vorproduktions- und Testumgebungen"
description: "Kriterium 3.7 des RGESN: warum und wie die Nutzung von Entwicklungs-, Vorproduktions- oder Testumgebungen nach dem tatsächlichen Bedarf optimiert wird (gemeinsame Nutzung, automatisches Abschalten)."
icon: "bedtime"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Optimiert der digitale Dienst die Nutzung der Entwicklungs-, Vorproduktions- oder Testumgebungen nach seinem Bedarf?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Architektur |
| **Kriterium** | 3.7 |
| **Phase** | Konzeption |
| **Priorität** | Moderat |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst nicht auf der Nutzung von Servern beruht |
| **Betroffene Rollen** | Systemarchitektur, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ungenutzte Server oder virtuelle Maschinen zu betreiben, verbraucht Ressourcen. Dieses Kriterium soll diesen Verlust begrenzen, indem Entwicklungs-, Vorproduktions- oder Testumgebungen durch gemeinsame Nutzung oder durch Abschalten in ungenutzten Zeiten besser ausgelastet werden.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Gemeinsam genutzte Entwicklungs-, Vorproduktions- oder Testumgebungen einsetzen (zum Beispiel eine virtuelle Maschine).

Ist das nicht möglich, diese Umgebungen in den Zeiten deaktivieren, in denen sie nicht genutzt werden (zum Beispiel nachts). Diese Umgebungen können automatisch zu einer bestimmten Uhrzeit, über ein Signal, das auf eine baldige Nutzung hinweist, oder manuell wieder in Betrieb genommen werden.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der Dienst gemeinsam genutzte Entwicklungs-/Vorproduktions-/Testumgebungen einsetzt oder wenn diese Umgebungen in den Zeiten deaktiviert sind, in denen sie nicht genutzt werden. In der Ökodesign-Erklärung des digitalen Dienstes angeben, welche Entscheidungen getroffen wurden, um die von den Entwicklungs-, Vorproduktions- oder Testumgebungen genutzten Ressourcen zu begrenzen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemarchitektur, Softwarearchitektur

**1. Die tatsächlichen Nutzungszeiten** jeder Umgebung außerhalb der Produktion **erheben**. Das Zugriffsprotokoll im Standardformat von Nginx oder Apache genügt:

```sh
awk '{ print substr($4, 14, 2) " h" }' access.log | sort | uniq -c
```

Die Stunden ohne Anfrage sind, abzüglich der Anfragen des Monitorings, mögliche Abschaltzeiten.

**2. Für jede Umgebung wählen, ob sie gemeinsam genutzt, abgeschaltet oder gelöscht wird**:

| Festgestellte Nutzung | Entscheidung | Werkzeuge |
|---|---|---|
| Mehrere Teams oder Branches, durchgehend | gemeinsam nutzen oder eine Umgebung pro Merge Request | [„Gemeinsame Nutzung“](#complement-mutualisation-environnements-a-la-demande) |
| Zu Bürozeiten | außerhalb abschalten | [„Geplantes Abschalten“](#complement-extinction-planifiee-outillage-cloud-et-virtualisation) |
| Punktuell: Dauertest, dringender Patch | erstellen und danach löschen | [„{{< lang en >}}Infrastructure as Code{{< /lang >}}“](#complement-infrastructure-as-code-environnements-sur-mesure) |

**3. Die Wiederinbetriebnahme vorsehen**, die nach dem RGESN „automatisch zu einer bestimmten Uhrzeit, über ein Signal […] oder manuell“ möglich sein soll. Für das manuelle Wecken einen Befehl dokumentieren, zum Beispiel unter Kubernetes `kubectl scale deployment --all --replicas=1 -n recette`, und dem Team die Zeiten mitteilen.

**4. Die erste Nacht kontrollieren**: Nach der Abschaltzeit darf `kubectl get pods -n recette` nichts mehr auflisten. Eine angehaltene virtuelle Maschine behält ihre Festplatte und ihre IP-Adresse, die oft berechnet werden: Eine seit Wochen ungenutzte Umgebung wird besser gelöscht als abgeschaltet.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung: die Liste der Umgebungen, die Entscheidung für jede, die Abschaltzeiten und die Art der Wiederinbetriebnahme.

{{% /tab %}}

{{% tab tabName="Geplantes Abschalten: Werkzeuge für Cloud und Virtualisierung" id="Extinction planifiée : outillage cloud et virtualisation" %}}

Betroffene Rollen: Systemarchitektur, Softwarearchitektur

Für den Teil „diese Umgebungen in den Zeiten deaktivieren, in denen sie nicht genutzt werden“ und die automatische Wiederinbetriebnahme bietet jede Plattform fertige Werkzeuge, sodass kein eigener Mechanismus geschrieben werden muss:

- **AWS** – [Instance Scheduler on AWS](https://docs.aws.amazon.com/de_de/solutions/latest/instance-scheduler-on-aws/solution-overview.html) ist eine offizielle Lösung (auf Basis von EventBridge, Lambda und Ressourcen-Tags), die EC2- und RDS-Instanzen nach einem pro Team oder Umgebung festgelegten Zeitplan automatisch anhält und neu startet. Umgebungen außerhalb der Produktion auf Bürozeiten zu beschränken (von 168 Std. auf etwa 50 Std. pro Woche), spart bei diesen Instanzen laut Dokumentation bis zu **70 %**.
- **Azure** – [DevTest Labs](https://learn.microsoft.com/de-de/azure/devtest-labs/devtest-lab-auto-shutdown) enthält nativ Richtlinien für [**Auto-Shutdown**](https://learn.microsoft.com/de-de/azure/devtest-labs/devtest-lab-auto-shutdown) und [**Auto-Start**](https://learn.microsoft.com/de-de/azure/devtest-labs/devtest-lab-auto-startup-vm), die für alle VMs eines Labs gelten, wobei sich die Uhrzeit pro Maschine anpassen lässt.
- **Kubernetes** – [KEDA](https://keda.sh/) fährt ein Deployment außerhalb der Arbeitszeiten auf null Replikate herunter, mit einem `ScaledObject` mit `cron`-Trigger und `minReplicaCount: 0`, und zur vorgesehenen Zeit wieder hoch. [**DailyClean**](https://github.com/AxaFrance/dailyclean) (AXA France, MIT-Lizenz), für diesen Zweck entwickelt („{{< lang en >}}Save the planet by auto turn off your pods on kubernetes{{< /lang >}}“), schaltet Pods, Deployments oder StatefulSets per CronJob aus und wieder ein und erlaubt ein manuelles Wecken über seine Oberfläche. Der Operator [**kube-green**](https://kube-green.dev/) (MIT-Lizenz) wirkt auf einen Namespace: Eine Ressource `SleepInfo` legt darin die Tage, die Zeit des Ruhezustands (`sleepAt`) und die des Weckens (`wakeUpAt`) fest und kann ein Deployment ausnehmen. Im [Beispiel von OCTO](https://blog.octo.com/arreter-ses-environnements-avec-kubernetes) (auf Französisch) schaltet ein Stopp von 19:30 bis 8 Uhr und am ganzen Wochenende die Umgebung 110 Std. 30 der 168 Std. einer Woche ab, also etwa zwei Drittel der Zeit.
- **VMware-Virtualisierung vor Ort** – **VCF Operations** (früher VMware Aria Operations und davor vRealize Operations) bietet das Dashboard [**„{{< lang en >}}Environmental Impact of Idle VMs{{< /lang >}}“**](https://techdocs.broadcom.com/us/en/vmware-cis/aria/aria-operations/8-16/vmware-aria-operations-configuration-guide-8-16/predefined-dashboards-in-vrealize-operations-manager/sustainability-dashboards/environmental-impact-of-idle-vms-dashboard.html): Es beziffert Energie (Wh) und Emissionen (kg CO2) der inaktiven VMs und empfiehlt, sie abzuschalten oder zu löschen. Das ist kein Scheduler, sondern ein Erkennungswerkzeug: Das Team schaltet die gefundenen Umgebungen danach von Hand oder mit einem vSphere-Skript ab.

**Kostet Abschalten und Neustarten mehr, als es bringt?** Nein, sobald die Abschaltung einige Minuten dauert. Die Gruppe [EcoInfo](https://www.eco-info.org/spip_article132.html) (auf Französisch) hat 2009 an zwei physischen Servern die Energie eines Zyklus aus Abschalten und Neustart gemessen: Das Abschalten lohnt sich ab etwa 6 Minuten Inaktivität (5 min 53 s beim einen, 5 min 58 s beim anderen). Eine Abschaltung über Nacht oder am Wochenende liegt weit darüber.

{{% /tab %}}

{{% tab tabName="Gemeinsame Nutzung: Umgebungen auf Abruf" id="Mutualisation : environnements à la demande" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Das Kriterium nennt neben der geplanten Abschaltung auch die gemeinsame Nutzung. Eine moderne Form davon besteht darin, gar keine dauerhaften Vorproduktionsumgebungen mehr zu unterhalten, sondern **auf Abruf** eine für die genaue Dauer des Bedarfs zu erzeugen: Die [Review Apps von GitLab](https://docs.gitlab.com/ci/review_apps/) stellen für jeden Merge Request automatisch eine kurzlebige Umgebung bereit und beenden sie, sobald der Branch zusammengeführt oder gelöscht ist – oder nach einer mit `auto_stop_in` festgelegten Frist (zum Beispiel einer Woche), damit sich keine vergessenen Review-Umgebungen ansammeln. Dasselbe Prinzip gibt es bei den meisten Plattformen für Continuous Deployment (Vercel, Netlify, Heroku Review Apps …) unter der Bezeichnung „Vorschauumgebungen“ oder „{{< lang en >}}preview deployments{{< /lang >}}“.

Dieser Ansatz erfüllt beide Teile des Kriteriums zugleich: Er nutzt die zugrunde liegende Infrastruktur gemeinsam (ein einziger Deployment-Mechanismus für alle Review-Umgebungen) und stellt sicher, dass keine Umgebung länger aktiv bleibt, als sie gebraucht wird, ohne manuellen Abschaltplan.

**Auch die Builds der Continuous Integration** beanspruchen Testumgebungen. Der Referenzrahmen [REIPRO](https://github.com/cnumr/best-practices-packaged-software) des CNUMR, für die Integration von Standardsoftware geschrieben, schlägt vor, [ihre Häufigkeit zu begrenzen](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/10_limiter-la-frequence-de-lancement-des-builds.md): jedem Pull Request nur die Pipelines zuordnen, die ihn betreffen, und die anderen, etwa die der nächsten Hauptversion, einmal im Monat starten. Er rät auch, [sie zeitlich zu verteilen](https://github.com/cnumr/best-practices-packaged-software/blob/main/practices/11_repartir-les-builds-dans-le-temps.md), und zwar zwischen den Projekten: Starten 50 Projekte denselben Build gleichzeitig, müssen die Build-Server für diese Spitze ausgelegt sein.

{{% /tab %}}

{{% tab tabName="Infrastructure as Code: Umgebungen nach Maß" id="Infrastructure as Code : environnements sur mesure" %}}

Betroffene Rollen: Systemarchitektur, Softwarearchitektur

Die [Review Apps](#complement-mutualisation-environnements-a-la-demande) decken die an einen Merge Request gebundene Vorschauumgebung ab, nicht aber eine frei gestaltete Umgebung (Zahl der Maschinen, Netztopologie), die nur punktuell gebraucht wird: einen dringenden Patch unter produktionsnahen Bedingungen bestätigen oder einen Dauertest durchführen. Die Infrastruktur als Code zu beschreiben, mit [**Terraform**](https://www.hashicorp.com/en/products/terraform), seinem frei lizenzierten Fork [**OpenTofu**](https://opentofu.org/) (dieselben Befehle: `tofu apply`, `tofu destroy`) oder [**Ansible**](https://docs.ansible.com/), macht sie reproduzierbar und wegwerfbar: `terraform apply` erstellt die nötige Umgebung, `terraform destroy` löscht sie vollständig, ohne abgeschaltete, aber weiterhin zugewiesene Maschinen zu hinterlassen (Speicher, IP …), anders als eine geplante Abschaltung.

- **Terraform** – [HCP Terraform](https://developer.hashicorp.com/terraform/cloud-docs/workspaces/settings/deletion) (früher Terraform Cloud) automatisiert dieses Löschen: Ein Workspace kann zu einem festen Termin oder nach einer Zeit der Inaktivität gelöscht werden, ohne manuelles Aufräumen.
- **Ansible** – kommt ohne Agent aus und eignet sich für die punktuelle Orchestrierung vollständiger Testumgebungen: [TestRail beschreibt](https://www.testrail.com/blog/ansible-ephemeral-testing/) die Bereitstellung von „Hunderten von VMs oder Containern, die Tausende voneinander abhängiger Microservices darstellen“, für eine Leistungstestreihe, die danach gelöscht werden. Um einen Test zu wiederholen, wird die Umgebung identisch neu bereitgestellt, statt Datenbanken und Dateisysteme wiederherzustellen.

Dieser punktuelle Bedarf ohne feste Zeiten passt schlecht zum [geplanten Abschalten](#complement-extinction-planifiee-outillage-cloud-et-virtualisation): Erstellen und Löschen auf Abruf eignen sich dafür besser.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Systemarchitektur, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Die [Empfehlung Nr. 2](https://gr491.isit-europe.org/en/crit.php?id=2-architecture-apart-from-production-which-may-have-a-109349) (Themenbereich Architektur) des [GR491](https://gr491.isit-europe.org/en/) des Institut du Numérique Responsable, eingestuft als **„unverzichtbare Empfehlung“**, stellt dieselbe Frage: „Werden andere Umgebungen als die Produktion (DEV, QA, ...) außerhalb der Nutzungszeiten abgeschaltet oder stillgelegt?“. Ihre Begründung deckt sich mit der des RGESN: „Werden Umgebungen nicht genutzt, dürfen sie nicht aktiv sein, um den Energieverbrauch zu senken.“

Das GR491 führt dafür einen Anteil von **30 % „komatöser“ Server** an. Die Zahl stammt aus einer Studie von 2015 des Beratungsunternehmens Anthesis und von Jonathan Koomey, Forscher an der Stanford University, [über die Computerworld berichtet](https://www.computerworld.com/article/2937408/1-in-3-data-center-servers-is-a-zombie.html): Von fast 4000 physischen Servern hatten 30 % seit mindestens sechs Monaten keinerlei IT-Dienst erbracht. Die Studie betrifft vergessene Produktionsserver, nicht Testumgebungen.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Systemarchitektur, Softwarearchitektur

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) decken sich mit diesem Kriterium im Blatt [**„{{< lang en >}}Avoid maintaining unnecessary virtualized environments or containers{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-maintaining-unnecessary-virtualized-environments-or-containers): „{{< lang en >}}Reduce the number of active environments by deactivating, offlining, or removing unused or redundant virtual and physical environments (e.g., containers and virtual machines) wherever this can be done without reducing required security, isolation, or compliance guarantees. Optimize active environments by tailoring resource allocations to actual workload demand, sharing common services, and eliminating duplicate tasks while maintaining necessary isolation.{{< /lang >}}“

Der erste Satz entspricht dem Abschalten, „{{< lang en >}}sharing common services{{< /lang >}}“ der gemeinsamen Nutzung.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**, mit dieser Begründung: „Der digitale Dienst nutzt Entwicklungs-, Vorproduktions- und/oder Testumgebungen, die derzeit durchgehend laufen.“ Diese Feststellung ist der Ausgangspunkt für Schritt 1 der [„Umsetzung“](#complement-mise-en-oeuvre): die tatsächlichen Nutzungszeiten dieser Umgebungen erheben.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) erfüllt dieses Kriterium: Seine Vorproduktionsumgebungen pro Funktion „werden gelöscht, sobald sie nicht mehr genutzt werden (PR in den Hauptzweig zusammengeführt)“, was der [„Gemeinsamen Nutzung: Umgebungen auf Abruf“](#complement-mutualisation-environnements-a-la-demande) entspricht. Seine einzige dauerhafte Vorproduktionsumgebung (*Staging*) ist „in dem Sinne gemeinsam genutzt, dass es nur eine gibt“, was die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) zulässt. Die Erklärung sagt nicht, ob sie außerhalb der Nutzungszeiten abgeschaltet wird, was Schritt 2 der [„Umsetzung“](#complement-mise-en-oeuvre) ermöglichen würde.

Das [Audit von OCTO Technology für das Werkzeug C'Bilan](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique) (auf Französisch), das auch [Kriterium 3.2](../3-2_architecture-elastique/#plus-loin-retours-dexperience) nennt, beziffert die Abschaffung der Vorproduktionsumgebungen: Zusammen mit der Verringerung der Replikate steigert sie die Senkung der Auswirkungen von 20 auf 35 %.

Folge 12 der Talkshow [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (auf Französisch) berichtet von einer öffentlichen Website (Datenabruf für Fachleute, ohne Transaktion oder Anmeldung), die **8 Monate lang ohne jede Vorproduktionsumgebung** zwischen den Entwicklungsrechnern und der Produktion auskam. Im Gegenzug wurden Fehler von einem Werkzeug zur Fehlerverfolgung wie Sentry innerhalb weniger Minuten erkannt und in weniger als einer Stunde behoben. Für einen riskanten Vorgang wie eine Datenbankmigration erstellte das Team für einige Minuten oder Stunden eine [Review App von Scalingo](https://doc.scalingo.com/platform/app/review-apps) und löschte sie danach. Nach der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) gibt es ohne dauerhafte Umgebung nichts abzuschalten, und diese vorübergehenden Umgebungen gehören zur [„Gemeinsamen Nutzung: Umgebungen auf Abruf“](#complement-mutualisation-environnements-a-la-demande): Das Kriterium wäre erfüllt, sofern diese Entscheidung in der Ökodesign-Erklärung beschrieben ist.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Systemarchitektur, Leitung CSR/digitale Nachhaltigkeit

- [Kriterium 3.2](../3-2_architecture-elastique/) (elastische Architektur): dasselbe Prinzip für die **Produktion**, deren Ressourcen der Last folgen, während 3.7 nach Zeitplan oder auf Abruf abschaltet;
- [Kriterium 2.7](../../specifications/2-7_maintenance-decommissionnement/) (Wartung und Stilllegung): das Löschen von Umgebungen, die nicht mehr gebraucht werden.

{{% /tab %}}
{{< /tabs >}}
