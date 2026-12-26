---
weight: 200
title: "Konzeption: Werkzeuge"
linkTitle: "Konzeption"
description: "Übersichtstabelle der Werkzeuge für die Konzeptionsphase: Datenminimierung, Dimensionierung der Verschlüsselung, Wahl von Standardtechnologien und Offenheit der Hardware-APIs."
icon: "draw"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

In der **Konzeptionsphase** fallen die grundlegenden technischen Entscheidungen, bei denen es nicht mehr um „weitermachen oder aufhören“ geht ([Explorationsphase](../exploration/)), die sich aber vor dem Schreiben des Codes noch ändern lassen: welche Daten erhoben werden ([Kriterium 1.6](../../../rgesn/strategie/1-6_collecte-donnees/)), welches Verschlüsselungsniveau ([Kriterium 1.7](../../../rgesn/strategie/1-7_niveau-chiffrement/)), welche Standardtechnologien ([Kriterium 1.9](../../../rgesn/strategie/1-9_technologies-standard/)) und welche Hardware-APIs geöffnet werden ([Kriterium 1.10](../../../rgesn/strategie/1-10_api-materiel/)), aber auch, welche Anbieter, Komponenten und Drittanbieterdienste gewählt werden ([Kriterien 2.8](../../../rgesn/specifications/2-8_fournisseurs-impacts-environnementaux/) bis [2.10](../../../rgesn/specifications/2-10_services-tiers/)), welche Architektur (Themenbereich [Architektur](../../../rgesn/architecture/)), welche Oberflächenmuster (Themenbereich [UX/UI](../../../rgesn/ux-ui/)), welches Hosting (Themenbereich [Hosting](../../../rgesn/hebergement/)) und, bei einem Dienst mit KI, ob ein Modell trainiert werden muss (Themenbereich [Algorithmik](../../../rgesn/algorithmie/)). Siehe auch die Seiten [Architektur](../../par-metier/architecte/), [Backend-Entwicklung](../../par-metier/dev-back/) und [Data Science](../../par-metier/data-scientist/) für eine Ansicht nach Rolle.

Die Kriterien des RGESN, die in dieser Phase anzuwenden sind, stehen mit dem, was jeweils zu tun ist, auf der Seite [Konzeption: Kriterien des RGESN](../../../getting-started/par-phase-projet/conception/).

Die **vorrangigen Werkzeuge** sind als Erstes einzuführen: kostenlos, für die meisten Projekte nützlich und mit einem Kriterium der Priorität „Vorrangig“ des RGESN oder mit mehreren Kriterien zugleich verknüpft. Die **ergänzenden Werkzeuge** decken einen spezielleren Bedarf (eine Art von Inhalten, ein Ökosystem oder ein bestimmter Anbieter), sind kostenpflichtig oder bieten eine Alternative zu einem vorrangigen Werkzeug.

## Vorrangige Werkzeuge {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Ergänzende Werkzeuge {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Anders als in der Explorationsphase, in der die Werkzeuge vor allem Fragenkataloge sind, stützt sich diese Phase auf **genaue technische Referenzrahmen** (ANSSI, GR491, Data Act) für Entscheidungen, die sich nach Beginn der Entwicklung nur mit hohem Aufwand rückgängig machen lassen: kryptografische Dimensionierung, Datenschema, Web oder nativ. Deshalb empfiehlt Kriterium 1.9, diese Entscheidungen „weit vor der Entwicklung“ zu bewerten und nicht erst bei der Auslieferung. Dasselbe gilt für Drittanbieterdienste, Abhängigkeiten und Anbieter: Eine integrierte Komponente oder ein unterzeichneter Vertrag lässt sich weit schwerer ersetzen als auswählen.
