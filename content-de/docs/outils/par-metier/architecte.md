---
weight: 500
title: "Architektur: Werkzeuge"
linkTitle: "Architektur"
description: "Übersichtstabelle der Werkzeuge, um eine Infrastruktur zu dimensionieren, einen Hosting-Anbieter zu wählen und einen Dienst unter Berücksichtigung des ökologischen Fußabdrucks abzusichern."
icon: "account_tree"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Anders als die Werkzeuge zur Anwendungsmessung der Seiten [Backend-Entwicklung](../dev-back/) und [Mobile Entwicklung](../dev-mobile/) setzen die folgenden Ressourcen bei der **Wahl von Infrastruktur, Komponenten und Dimensionierung** an: Instanztyp, Hosting-Anbieter, Drittanbieterdienste, Frameworks, Protokolle, Verschlüsselungsalgorithmus (siehe [Kriterium 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/), den Themenbereich [Architektur](../../../rgesn/architecture/) und die Einzelheiten zur Infrastruktur bei [Kriterium 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Die Kriterien des RGESN, die diese Rolle betreffen, stehen mit dem, was jeweils zu tun ist, auf der Seite [Architektur: Kriterien des RGESN](../../../getting-started/par-metier/architecte/).

Die **vorrangigen Werkzeuge** sind als Erstes einzuführen: kostenlos, für die meisten Projekte nützlich und mit einem Kriterium der Priorität „Vorrangig“ des RGESN oder mit mehreren Kriterien zugleich verknüpft. Die **ergänzenden Werkzeuge** decken einen spezielleren Bedarf (eine Art von Inhalten, ein Ökosystem oder ein bestimmter Anbieter), sind kostenpflichtig oder bieten eine Alternative zu einem vorrangigen Werkzeug.

## Vorrangige Werkzeuge {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Ergänzende Werkzeuge {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Für die Infrastruktur bestehen zwei verschiedene Logiken nebeneinander: Mit den Werkzeugen von **Boavizta** (Boaviztapi, Datavizta, Cloud Scanner) und **Cloud Carbon Footprint** lässt sich eine Entscheidung *vor* oder *nach* der Bereitstellung objektiv begründen, unabhängig vom Anbieter, was beim Vergleich mehrerer Optionen hilft. Die **nativen Dashboards** sind schneller abrufbar, binden aber an das Ökosystem eines einzigen Anbieters. Der **Leitfaden der ANSSI** schließlich misst nichts: Er verhindert, einen Sicherheitsmechanismus auf Kosten der Suffizienz überzudimensionieren; die vollständige Vergleichstabelle der Algorithmen steht bei [Kriterium 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/). Die übrigen ergänzenden Werkzeuge decken einzelne Entscheidungen ab: Rechenzentrum (DCFootprint, DCWatch), Frameworks (TechEmpower), Protokolle (TLS- und IPv6-Werkzeuge), Versionen und Updates (endoflife.date, SemVer, bsdiff), Umgebungen außerhalb der Produktion (Review Apps, Terraform).
