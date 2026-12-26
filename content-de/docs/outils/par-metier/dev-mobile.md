---
weight: 300
title: "Mobile Entwicklung: Werkzeuge"
linkTitle: "Mobile Entwicklung"
description: "Übersichtstabelle der kostenlosen und kostenpflichtigen Werkzeuge, um das Ökodesign einer mobilen App für Android und iOS zu messen und zu steuern."
icon: "smartphone"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Diese Seite fasst die bereits in den RGESN-Merkblättern vorgestellten Werkzeuge speziell für die mobile Entwicklung zusammen: Energiemessung auf einem echten Endgerät, Automatisierung von Nutzungswegen, native Verfolgung im Produktivbetrieb und native Mechanismen, die die ausgetauschten Daten verringern (siehe insbesondere [Kriterium 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/)).

Die Kriterien des RGESN, die diese Rolle betreffen, stehen mit dem, was jeweils zu tun ist, auf der Seite [Mobile Entwicklung: Kriterien des RGESN](../../../getting-started/par-metier/dev-mobile/).

Die **vorrangigen Werkzeuge** sind als Erstes einzuführen: kostenlos, für die meisten Projekte nützlich und mit einem Kriterium der Priorität „Vorrangig“ des RGESN oder mit mehreren Kriterien zugleich verknüpft. Die **ergänzenden Werkzeuge** decken einen spezielleren Bedarf (eine Art von Inhalten, ein Ökosystem oder ein bestimmter Anbieter), sind kostenpflichtig oder bieten eine Alternative zu einem vorrangigen Werkzeug.

## Vorrangige Werkzeuge {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Ergänzende Werkzeuge {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Diese Werkzeuge ergänzen sich eher, als dass sie einander ersetzen: **Maestro** automatisiert den Nutzungsweg, **Flashlight** oder **Proxyman** messen, was währenddessen geschieht (CPU/RAM/FPS oder Netzwerk), während **Android Vitals** und **MetricKit** nach der Veröffentlichung der App übernehmen, fortlaufend und ohne Instrumentierung. **GreenSpector** bleibt die einzige Option, die einen tatsächlichen Energieverbrauch auf einem Prüfstand mit physischen Endgeräten misst; die anderen, kostenlosen Werkzeuge liefern nur Näherungswerte (Netzwerk, CPU, Wake Locks). Die Offline-Bibliotheken und die Mechanismen für inkrementelle Updates messen nichts: Sie verringern direkt die ausgetauschten Daten. Alle Einzelheiten zu dieser Logik stehen bei [Kriterium 1.4](../../../rgesn/strategie/1-4_revue-ecoconception/), die Wahl der Standardtechnologien bei [Kriterium 1.9](../../../rgesn/strategie/1-9_technologies-standard/).
