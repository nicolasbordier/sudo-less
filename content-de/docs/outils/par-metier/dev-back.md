---
weight: 200
title: "Backend-Entwicklung: Werkzeuge"
linkTitle: "Backend-Entwicklung"
description: "Übersichtstabelle der kostenlosen und kostenpflichtigen Werkzeuge, um das Ökodesign einer Anwendung bei Backend, API und Infrastruktur zu messen und zu steuern."
icon: "dns"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Diese Seite fasst die bereits in den RGESN-Merkblättern vorgestellten Werkzeuge speziell für Backend-Entwicklung, APIs und Batch-Verarbeitung zusammen: Messung des Verbrauchs pro Prozess, Messung in CI/CD, Schätzung des Hardware-Fußabdrucks, Gewicht der Abhängigkeiten und Verringerung dessen, was der Server sendet (siehe insbesondere [Kriterium 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Die Kriterien des RGESN, die diese Rolle betreffen, stehen mit dem, was jeweils zu tun ist, auf der Seite [Backend-Entwicklung: Kriterien des RGESN](../../../getting-started/par-metier/dev-back/).

Die **vorrangigen Werkzeuge** sind als Erstes einzuführen: kostenlos, für die meisten Projekte nützlich und mit einem Kriterium der Priorität „Vorrangig“ des RGESN oder mit mehreren Kriterien zugleich verknüpft. Die **ergänzenden Werkzeuge** decken einen spezielleren Bedarf (eine Art von Inhalten, ein Ökosystem oder ein bestimmter Anbieter), sind kostenpflichtig oder bieten eine Alternative zu einem vorrangigen Werkzeug.

## Vorrangige Werkzeuge {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Ergänzende Werkzeuge {id="outils-complémentaires"}

{{< outils complementaires >}}

---

**Scaphandre** und **PowerAPI** decken denselben Bedarf (Messung des Verbrauchs pro Prozess) mit unterschiedlichen Ansätzen: Scaphandre stützt sich auf die RAPL-Zähler des Prozessors, PowerAPI bevorzugt einen Modellansatz, der portabler, aber weniger direkt mit der realen Hardware verbunden ist. **GreenFrame** unterscheidet sich dadurch, dass es ein vollständiges Anwendungsszenario (API + Abhängigkeiten) statt eines einzelnen Prozesses misst, was in der CI vor dem Release sinnvoll ist. **Boaviztapi** und **Cloud Carbon Footprint** setzen auf einer anderen Ebene an: bei der Wahl und Dimensionierung der Infrastruktur statt beim Anwendungscode selbst; Einzelheiten zu diesen Werkzeugen finden Sie auch bei [Kriterium 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/). Die Werkzeuge für Komprimierung, Bilder und Dokumente messen nichts: Sie verringern direkt das Volumen dessen, was der Server sendet.
