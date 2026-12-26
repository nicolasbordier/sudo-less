---
weight: 600
title: "Ops: Werkzeuge"
linkTitle: "Ops"
description: "Übersichtstabelle der Werkzeuge, um den Verbrauch einer Infrastruktur laufend zu überwachen und ihre Dimensionierung an den tatsächlichen Bedarf anzupassen."
icon: "monitoring"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Anders als die Werkzeuge zur Wahl der Infrastruktur auf der Seite [Architektur](../architecte/) werden die folgenden Ressourcen vor allem genutzt, wenn der Dienst im Produktivbetrieb ist: **laufende Überwachung** des Verbrauchs, Anpassung der Dimensionierung und Konfiguration der Server, nach derselben Logik des regelmäßigen Reviews wie bei [Kriterium 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/).

Die Kriterien des RGESN, die diese Rolle betreffen, stehen mit dem, was jeweils zu tun ist, auf der Seite [Ops: Kriterien des RGESN](../../../getting-started/par-metier/ops/).

Die **vorrangigen Werkzeuge** sind als Erstes einzuführen: kostenlos, für die meisten Projekte nützlich und mit einem Kriterium der Priorität „Vorrangig“ des RGESN oder mit mehreren Kriterien zugleich verknüpft. Die **ergänzenden Werkzeuge** decken einen spezielleren Bedarf (eine Art von Inhalten, ein Ökosystem oder ein bestimmter Anbieter), sind kostenpflichtig oder bieten eine Alternative zu einem vorrangigen Werkzeug.

## Vorrangige Werkzeuge {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Ergänzende Werkzeuge {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Diese Messungen sind nur sinnvoll, wenn sie zu einer Maßnahme führen: Die [Empfehlung Nr. 3 des Themenbereichs Hosting](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=3) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Die Nutzung der technischen Geräte an den Bedarf anpassen“, liefert die passende Checkliste: Arbeitsspeicher und CPU-Kerne nach der tatsächlichen Nutzung zugewiesen, ungenutzte Kerne deaktiviert, dynamische Bereitstellung und Freigabe je nach Last. Mechanismen der automatischen Skalierung (HPA/VPA in Kubernetes, Autoscaling Groups in der Cloud) sind die gängigste technische Umsetzung dieser Empfehlung, sofern ihre Schwellenwerte anhand der Metriken von Kepler oder Scaphandre statt nach willkürlichen Sicherheitsmargen festgelegt werden. Die Empfehlungen zur Dimensionierung und das geplante Abschalten der Umgebungen außerhalb der Produktion lassen sich am schnellsten umsetzen.
