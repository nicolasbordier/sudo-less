---
weight: 200
title: "3.2 - Elastische Architektur und Anpassung der Ressourcen"
description: "Kriterium 3.2 des RGESN: warum und wie Serverressourcen dynamisch an den tatsächlichen Verbrauch des Dienstes angepasst werden, statt die Infrastruktur zu überdimensionieren."
icon: "auto_graph"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Läuft der digitale Dienst auf einer Architektur, die die Menge der genutzten Ressourcen an den Verbrauch des Dienstes anpassen kann?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Architektur |
| **Kriterium** | 3.2 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst nicht auf Serverressourcen beruht |
| **Betroffene Rollen** | Systemarchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ziel ist es, eine überdimensionierte Architektur zu vermeiden und eine Architektur zu bevorzugen, die die Menge der genutzten Ressourcen dynamisch an die Nachfrage nach dem Dienst anpassen und skalieren kann. Das trägt dazu bei, die Energieeffizienz zu optimieren und die Verschwendung unnötiger Ressourcen zu vermeiden.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Zunächst den Bedarf und die Zahl der Nutzenden genau ermitteln, um die nötigen IT-Ressourcen anzupassen. Dann sicherstellen, dass sich die Architektur optimal anpassen kann, sodass nur die IT-Ressourcen zugewiesen werden, die für die schwankende Nachfrage nach dem Dienst unbedingt nötig sind.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Der digitale Dienst läuft auf einer Architektur, die die zugewiesenen Ressourcen an die Nachfrage anpassen kann. Um das sicherzustellen, kommen mehrere Prüfmethoden infrage, zum Beispiel:

- **Verfolgung des Verhältnisses zwischen zugewiesenen und verbrauchten Ressourcen**: über einen Zeitraum die zugewiesenen mit den verbrauchten Ressourcen vergleichen und bestehende Mängel der Anpassung beheben. Auch Werkzeuge zur Ressourcenüberwachung können eingesetzt werden, um Daten über die Nutzung von Prozessor, Arbeitsspeicher, Bandbreite usw. zu erheben.
- **Simulation von Lastanstiegen**: prüfen, ob die Architektur eine steigende Nachfrage automatisch erkennt und die Ressourcen, die zum Erhalt der Leistung nötig sind, dynamisch zuweist. Auch echte Lasttests unter realen Bedingungen sind nützlich.
- **Mechanismen zur Selbstanpassung**: Diese Mechanismen werden je nach Lastbedingungen automatisch ausgelöst (zum Beispiel Auto-Scaling-Mechanismen, die Instanzen des Dienstes je nach Nachfrage dynamisch erzeugen).

In der Ökodesign-Erklärung nachweisen, dass sich der Ressourcenverbrauch der Architektur an den Bedarf des Dienstes anpasst.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

**1. Die tatsächliche Lastkurve messen**, bevor dimensioniert wird, wie es die Umsetzung verlangt. Für eine erste Erhebung genügt das Zugriffsprotokoll des Webservers: Mit dem Standardformat von Nginx oder Apache zählt dieser Befehl die Anfragen pro Stunde.

```sh
awk '{ print substr($4, 2, 14) }' access.log | sort | uniq -c
```

Der Abstand zwischen der am stärksten und der am schwächsten belasteten Stunde zeigt, was Elastizität einsparen kann. Ein Dienst, der zu Bürozeiten genutzt wird und nachts und am Wochenende fast leer ist, ist der günstigste Fall.

**2. Das Verhältnis zwischen zugewiesenen und verbrauchten Ressourcen berechnen**, die erste genannte Prüfmethode. Unter Kubernetes mit Prometheus, cAdvisor und kube-state-metrics:

```promql
sum(rate(container_cpu_usage_seconds_total{namespace="production", container!=""}[5m]))
  / sum(kube_pod_container_resource_requests{namespace="production", resource="cpu"})
```

Ein dauerhaft niedriges Verhältnis, zum Beispiel unter 50 %, weist auf eine Überdimensionierung hin. Bei virtuellen Maschinen liefern die Empfehlungswerkzeuge der Anbieter (Tab [„Werkzeuge“](#complement-outils)) dieselbe Information, Maschine für Maschine.

**3. Den Anpassungsmechanismus** nach dieser Kurve **wählen**: horizontale Skalierung bei schwankender Last, Skalierung auf null bei einem oft inaktiven Dienst, geplante Verkleinerung bei vorhersehbarer Last, regelmäßige Größenanpassung bei einer Maschine fester Größe. Zum Beispiel mit dem Horizontal Pod Autoscaler von Kubernetes:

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

Der Prozentsatz bezieht sich auf die von jedem Container angeforderten Ressourcen (`resources.requests`): Ohne sie kann der Autoscaler nicht funktionieren.

**4. Mit einem Lastanstieg prüfen**, der zweiten Prüfmethode: das k6-Szenario aus [Kriterium 1.4](../../strategie/1-4_revue-ecoconception/#complement-mise-en-oeuvre) starten und die Zahl der Replikate mit `kubectl get hpa api --watch` verfolgen. Auch den Rückgang nach dem Test prüfen: Standardmäßig wartet der Autoscaler fünf Minuten mit geringer Last, bevor er Replikate entfernt.

**5. Die Anpassung in der Ökodesign-Erklärung nachweisen**, wie es die Prüfmethode verlangt: die Lastkurve, das Verhältnis zwischen zugewiesenen und verbrauchten Ressourcen über einen Zeitraum, den Anpassungsmechanismus und das Ergebnis des Lasttests.

{{% /tab %}}

{{% tab tabName="Werkzeuge" id="Outils" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

**Ressourcen in Echtzeit an die Last anpassen:**

- Unter Kubernetes passt der [Horizontal Pod Autoscaler](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) (nativ) die Zahl der Pods an CPU oder Arbeitsspeicher an. [KEDA](https://keda.sh/) (CNCF, Open Source) ermöglicht zusätzlich **Scale-to-Zero**: Ein Dienst ohne Zugriffe sinkt auf null Replikate und startet beim ersten Ereignis neu. Das ist die automatisierte Entsprechung der nächtlichen Abschaltung aus dem Blatt [RWEB 0027](#sources-rweb-greenit).
- Außerhalb von Kubernetes folgen die Auto-Scaling-Gruppen der Cloud-Anbieter ([AWS Auto Scaling](https://aws.amazon.com/de/autoscaling/), Entsprechungen bei GCP und Azure) derselben Logik.
- **Serverless** (AWS Lambda, Google Cloud Functions, Cloudflare Workers …) weist zwischen zwei Aufrufen keine Ressourcen zu: Das ist die ausgereifteste Form der dynamischen Bereitstellung nach Last, die das [GR491](#sources-inr-gr491) verlangt. Der Nachteil ist der **Kaltstart**: Jede neue Instanz, die nach einer Inaktivität entsteht, bringt Latenz und einen Verbrauch mit sich, der einen Teil des Gewinns aufheben kann, vor allem bei seltenen, aber regelmäßigen Aufrufen.
- **Managed Services** (verwaltete Datenbanken, verwaltetes Kubernetes …) teilen die Ressourcen auf viele Kunden auf, wie die Virtualisierung aus dem Blatt [RWEB 0092](#sources-rweb-greenit), aber vom Anbieter betrieben.

**Eine Maschine fester Größe regelmäßig** anhand ihrer tatsächlichen Nutzung **anzupassen**, beantwortet die Frage des [GR491](#sources-inr-gr491): „Richtet sich die Zahl der zugewiesenen Kerne nach der tatsächlichen Nutzung?“. Die Plattformen bieten dafür ein Empfehlungswerkzeug:

| Werkzeug | Dokumentierte Regel |
|---|---|
| [VCF Operations](https://blogs.vmware.com/cloud-foundation/2025/08/12/vmware-cloud-foundation-helps-you-optimally-size-vms-and-keep-your-infrastructure-and-workloads-running-smoothly/) (früher VMware Aria Operations): Seite „Rightsizing“ | über- und unterdimensionierte VMs mit empfohlener Größe aufgelistet; eine vorgeschlagene Verkleinerung übersteigt nie 50 % der aktuellen Größe |
| [AWS Compute Optimizer](https://aws.amazon.com/de/compute-optimizer/) | 14 Tage CloudWatch-Metriken; jede EC2-Instanz als unterdimensioniert, überdimensioniert, optimal oder inaktiv eingestuft |
| [Azure Advisor](https://learn.microsoft.com/de-de/azure/advisor/advisor-cost-recommendations) | 7 Tage Metriken; Abschaltung empfohlen, wenn die CPU unter 3 % bleibt (95. Perzentil), in den letzten 3 Tagen im Mittel unter 2 % und der ausgehende Verkehr unter 2 % |
| [GCP Recommender](https://docs.cloud.google.com/compute/docs/instances/apply-machine-type-recommendations-for-instances) | 8 Tage Metriken aus Cloud Monitoring; Maschinentyp nach CPU- und Speichernutzung empfohlen |

[**IBM Turbonomic**](https://www.ibm.com/products/turbonomic) (kommerziell) vereint beide Ansätze in einer kontinuierlich arbeitenden Engine: Größenanpassung von VMs und Containern, Platzierung der Lasten und Kubernetes-Replikate, auf VMware, AWS, Azure, GCP und OpenShift. Jede Aktion wird vor der Ausführung simuliert.

Um dauerhaft zu prüfen, ob diese Mechanismen funktionieren, siehe die Werkzeuge zur laufenden Überwachung auf der Seite [Werkzeuge > Betrieb](../../../outils/par-phase-projet/run/) (Kepler, Scaphandre, Dashboards der Cloud-Anbieter).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Systemarchitektur

Kriterium 3.2 entspricht der [Empfehlung Nr. 3 des Themenbereichs Hosting](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Die Nutzung der technischen Geräte an den Bedarf anpassen“, die auch [Kriterium 2.7](../../specifications/2-7_maintenance-decommissionnement/) und die Seite [Werkzeuge > Betrieb](../../../outils/par-phase-projet/run/) zitieren. Ihre Kriterien lassen sich direkt in Tests für dieses Kriterium übertragen: „Erfolgen Bereitstellung und Freigabe dynamisch je nach Last?“, „Richtet sich die Zahl der zugewiesenen Kerne nach der tatsächlichen Nutzung?“, „Werden ungenutzte Kerne deaktiviert?“, „Passt die Größe des physischen Bestands zur Zahl der auszuführenden virtuellen Maschinen?“

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Systemarchitektur

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet dem Kriterium 3.2 acht Blätter zu; drei behandeln jeweils eine Facette:

- [**RWEB 0027 – „Eine elastische Architektur einrichten“**](https://rweb.greenit.fr/en/fiches/RWEB_0027-set-up-an-elastic-architecture): entspricht dem Kriterium fast wörtlich. Das Blatt weist allerdings darauf hin, dass Elastizität einen Umsetzungsaufwand hat (Arbeitslast, höhere Komplexität) und bei einer Anwendung mit geringer oder stabiler Last nicht unbedingt nötig ist – genanntes Beispiel: automatische Größenanpassung nach Zeitplan (nächtliche Abschaltung) oder nach Zahl der Anfragen.
- [**RWEB 0091 – „Dienstqualität und Verfügbarkeitsniveau anpassen“**](https://rweb.greenit.fr/en/fiches/RWEB_0091-adapt-quality-of-service-and-availability-level): Bei gleicher Energieeffizienz hat ein höher verfügbares Rechenzentrum einen größeren ökologischen Fußabdruck (Redundanz von Stromversorgung und Kühlung). Das Blatt nennt die großen Webkonzerne, die nicht überall eine Verfügbarkeit nach Tier IV nutzen – eine Umschaltzeit von wenigen Sekunden bei einem Serverausfall bleibt für die Endnutzenden akzeptabel.
- [**RWEB 0092 – „Virtualisierte Server verwenden“**](https://rweb.greenit.fr/en/fiches/RWEB_0092-use-virtualized-servers): Virtualisierung ([VMware](https://www.vmware.com/), [Xen](https://xenproject.org/), [KVM](https://www.linux-kvm.org/)) und Containerisierung ([Docker](https://www.docker.com/), [Kubernetes](https://kubernetes.io/)) ermöglichen es, wenig ausgelastete Ressourcen gemeinsam zu nutzen – genanntes Beispiel: vier dedizierte Server mit jeweils 20 % Auslastung durch einen einzigen Hypervisor ersetzen, der dasselbe leistet.

Die fünf anderen betreffen die Verbindungen zu Datenbanken ([RWEB 0024](https://rweb.greenit.fr/en/fiches/RWEB_0024-avoid-opening-database-connections-when-not-necessary), das auch [Kriterium 7.1](../../backend/7-1_cache-serveur/) nennt), die Aufteilung in Module ([RWEB 0028](https://rweb.greenit.fr/en/fiches/RWEB_0028-create-a-modular-application-architecture)), zu lange JavaScript-Verarbeitungen ([RWEB 0053](https://rweb.greenit.fr/en/fiches/RWEB_0053-avoid-blocking-times-caused-by-long-running-javascript-processes), das auch [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) nennt), das Zusammensetzen der Seiten durch einen Service Worker ([RWEB 0060](https://rweb.greenit.fr/en/fiches/RWEB_0060-save-bandwidth-with-service-workers)) und die Speicherung von Dateien in der Cloud ([RWEB 0080](https://rweb.greenit.fr/en/fiches/RWEB_0080-store-resources-and-data-in-the-cloud)).

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten eine Empfehlung, die der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) des Kriteriums entspricht, im Erfolgskriterium „{{< lang en >}}Automated scaling{{< /lang >}}“ des Blatts [**„{{< lang en >}}Use automation wisely{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-automation-wisely): „{{< lang en >}}Regularly review infrastructure utilization and reduce allocated capacity when resources are consistently underused. […] Use autoscaling, buffering, throttling and other techniques to scale resource utilization to avoid overprovisioning.{{< /lang >}}“

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**: „Das Hosting übernimmt das Ministerium über das Angebot ECO im Legacy-Modus auf Basis virtueller Maschinen, ohne Elastizität.“ Das Hosting hängt hier von einem internen gemeinsamen Angebot ab, bei dem das Projektteam keinen Elastizitätsmechanismus aktivieren kann: Die Nichtkonformität liegt ebenso am Hosting-Angebot wie am Produktteam.

Umgekehrt beziffert ein [Ökodesign-Audit von OCTO Technology für das Werkzeug C'Bilan (ICDC Informatique)](https://blog.octo.com/compte-rendu-comptoir-qu%27apporte-l%27analyse-de-cycle-de-vie-lors-d%27un-audit-d%27eco-conception-de-service-numerique) (auf Französisch), dokumentiert mit einer vollständigen Ökobilanz, den Nutzen der gemeinsamen Nutzung genau. Drei aufeinander aufbauende Szenarien wurden verglichen: die Optimierung der Container (Entfernen überflüssiger Replikate bei einem als unkritisch eingestuften Dienst, vCPU 10,4 → 5,6, **-20 % Auswirkungen**), der Wechsel zu „{{< lang en >}}Prod Only{{< /lang >}}“ (Entfernen der Vorproduktionsumgebungen, vCPU 10,4 → 1,4, **-35 % Auswirkungen**) und schließlich die **gemeinsame Nutzung der Datenbank mit 4 anderen Diensten** (**-80 % Auswirkungen**): Der C'Bilan vorbehaltene Datenbankserver lief ständig, bei nur gelegentlicher Nutzung und wenigen Zugriffen. Keines der drei ist Elastizität im engeren Sinne: Das erste entfernt unnötige Kapazität, das zweite gehört zu [Kriterium 3.7](../3-7_environnements-developpement-test/) (Umgebungen außerhalb der Produktion), das dritte zur gemeinsamen Nutzung aus dem Blatt [RWEB 0092](#sources-rweb-greenit). Alle gehen von der Feststellung aus, auf die die erste Prüfmethode zielt: Es sind weit mehr Ressourcen zugewiesen als verbraucht werden.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als **„Nicht anwendbar“**: „Wir nutzen weder Docker noch Kubernetes, unsere Serverkonfiguration reicht für einen durchschnittlichen Zustrom von Nutzenden aus [...] wir passen den Dienst im Lauf der Jahre an die Nachfrage an.“ Das Feld „Anwendbarkeit“ des Kriteriums schließt jedoch nur Dienste aus, die nicht auf Serverressourcen beruhen, und dieses Medium hat eine solche. Dass Elastizität bei geringer oder stabiler Last nicht unbedingt nötig ist, sagt das Blatt [RWEB 0027](#sources-rweb-greenit), nicht das RGESN. Die Anpassung von Jahr zu Jahr könnte dagegen der ersten Prüfmethode dienen: dem im Zeitverlauf verfolgten Verhältnis zwischen zugewiesenen und verbrauchten Ressourcen.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) erfüllt dieses Kriterium, weil der Hosting-Anbieter Scalingo „es ermöglicht, die Menge der Ressourcen anzupassen“, mit Autoscaling-Werkzeugen, die „bislang nicht genutzt werden“. Die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt jedoch, die Anpassung nachzuweisen, nicht die Möglichkeit, sie zu aktivieren. Der folgende Fall, beim selben Hosting-Anbieter, zeigt eine tatsächlich eingerichtete Anpassung.

Folge 12 der Talkshow [Instant Coding](https://www.youtube.com/watch?v=uEp7hPIRBC0) (auf Französisch) berichtet von einer öffentlichen Website für Fachleute (Abruf von Daten, ohne Transaktionen), gehostet bei [Scalingo](https://scalingo.com/): Der **Produktions**-Container selbst wird **zwischen 22 und 7 Uhr auf null gefahren**, über die API der Plattform, da der Dienst nur zu den Bürozeiten seiner Nutzenden gebraucht wird. Der Kunde hat diese nächtliche Abschaltung akzeptiert (9 von 24 Stunden, also 37,5 % der Zeit), nicht aber die am Wochenende, da sich manche Nutzende außerhalb der üblichen Zeiten anmelden könnten. Die Kostensenkung, bei minutengenauer Abrechnung, zählte ebenso viel wie das Umweltargument. Der Container wurde außerdem auf die kleinste Größe der Plattform ausgelegt (Größe „S“) und mit einem Lasttest von 1000 direkt nacheinander gesendeten Anfragen bestätigt, ohne dass für etwa 80 Nutzende eine größere Ausführung nötig gewesen wäre.

Die [Ökobilanz des Messengers Treebal](https://gauthierroussilhe.com/book/treebal/SENSIBILITES.html) (Eric Fourboul und Gauthier Roussilhe für Treebal, 2021-2022) beziffert die Kosten einer wenig ausgelasteten Infrastruktur. Zum Zeitpunkt der Studie verarbeiteten ihre 6 Kubernetes-Knoten 13 000 Nachrichten pro Tag und können 429 000 aufnehmen, also 33-mal mehr. Je höher die Last, desto geringer der CO2-Fußabdruck des Rechenzentrums pro Nachricht, bis zu einer Untergrenze, die 97,5 % unter dem bei aktueller Last gemessenen Wert liegt. Oberhalb von 429 000 Nachrichten fügt die Architektur je 71 500 tägliche Nachrichten einen Knoten hinzu, um die Auswirkung pro Nachricht so gering wie möglich zu halten. Diese Zahl betrifft nur Rechenleistung und Speicher: Den Gesamtfußabdruck einer Nachricht bestimmen weiterhin die Smartphones (siehe [Kriterium 2.2](../../specifications/2-2_anciens-terminaux/)).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Systemarchitektur, Entwicklung

- [Kriterium 3.7](../3-7_environnements-developpement-test/) (Entwicklungs- und Testumgebungen): dieselbe Anpassung für die Umgebungen außerhalb der Produktion;
- [Kriterium 7.1](../../backend/7-1_cache-serveur/) (Server-Cache): Ein Cache fängt Spitzen ab, ohne dass ein Server hinzukommt;
- [Kriterium 8.9](../../hebergement/8-9_duplication-donnees/) (Duplizierung der Daten): Das angestrebte Verfügbarkeitsniveau bestimmt die Reservekapazität;
- [Kriterium 8.10](../../hebergement/8-10_decalage-asynchrone/) (zeitversetzte Verarbeitung): Berechnungen zu verschieben, glättet die Last.

{{% /tab %}}
{{< /tabs >}}
