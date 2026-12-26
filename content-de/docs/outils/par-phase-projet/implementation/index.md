---
weight: 300
title: "Implementierung: Werkzeuge"
linkTitle: "Implementierung"
description: "Übersichtstabelle der Werkzeuge für die Implementierungsphase: die Auswirkungen des Codes messen, während er entsteht, vor dem Release."
icon: "code_blocks"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Sobald die Entscheidungen der [Konzeption](../conception/) feststehen, besteht die **Implementierungsphase** darin, den Code zu schreiben und die Inhalte zu produzieren und dabei laufend zu prüfen, dass sie die zuvor festgelegten Budgets und Standards einhalten: siehe die Seiten [Frontend-Entwicklung](../../par-metier/dev-front/), [Backend-Entwicklung](../../par-metier/dev-back/), [Mobile Entwicklung](../../par-metier/dev-mobile/) und [Data Science](../../par-metier/data-scientist/) für alle Einzelheiten nach Rolle.

Die Kriterien des RGESN, die in dieser Phase anzuwenden sind, stehen mit dem, was jeweils zu tun ist, auf der Seite [Implementierung: Kriterien des RGESN](../../../getting-started/par-phase-projet/implementation/).

Die **vorrangigen Werkzeuge** sind als Erstes einzuführen: kostenlos, für die meisten Projekte nützlich und mit einem Kriterium der Priorität „Vorrangig“ des RGESN oder mit mehreren Kriterien zugleich verknüpft. Die **ergänzenden Werkzeuge** decken einen spezielleren Bedarf (eine Art von Inhalten, ein Ökosystem oder ein bestimmter Anbieter), sind kostenpflichtig oder bieten eine Alternative zu einem vorrangigen Werkzeug.

## Vorrangige Werkzeuge {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Ergänzende Werkzeuge {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Diesen Werkzeugen ist gemeinsam, dass sie genutzt werden, **solange sich der Code noch mit geringem Aufwand ändern lässt**, anders als die Werkzeuge der Phase [Betrieb](../run/), die nur ein bereits bereitgestelltes System beobachten. Werden diese Prüfungen in die CI integriert (Lighthouse CI, EcoSonar), statt sie bei einem punktuellen Review von Hand vorzunehmen, lässt sich eine Verschlechterung genau in dem Moment erkennen, in dem sie entsteht. Die Werkzeuge zur Medienbearbeitung folgen derselben Logik: Ein Bild oder Video wird einmal vor der Veröffentlichung kodiert und nicht bei jeder Anzeige. Ebenso wird ein KI-Modell gemessen (CodeCarbon, EcoLogits) und verkleinert (LoRA, Quantisierung), bevor es bereitgestellt wird.
