---
weight: 550
title: "Data Science: Werkzeuge"
linkTitle: "Data Science"
description: "Übersichtstabelle der Werkzeuge, um zu entscheiden, ob ein KI-Modell trainiert werden muss, die Energie von Training und Inferenz zu messen und sie zu verringern."
icon: "model_training"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

Die folgenden Ressourcen helfen zu entscheiden, ob ein Modell trainiert werden muss, zu messen, was Training und Inferenz kosten, und diese Kosten dann zu verringern (siehe den Themenbereich [Algorithmik](../../../rgesn/algorithmie/) des RGESN). Sie ergänzen die Werkzeuge zur Anwendungsmessung der Seite [Backend-Entwicklung](../dev-back/) und die Infrastrukturwerkzeuge der Seite [Architektur](../architecte/).

Die Kriterien des RGESN, die diese Rolle betreffen, stehen mit dem, was jeweils zu tun ist, auf der Seite [Data Science: Kriterien des RGESN](../../../getting-started/par-metier/data-scientist/).

Die **vorrangigen Werkzeuge** sind als Erstes einzuführen: kostenlos, für die meisten Projekte nützlich und mit einem Kriterium der Priorität „Vorrangig“ des RGESN oder mit mehreren Kriterien zugleich verknüpft. Die **ergänzenden Werkzeuge** decken einen spezielleren Bedarf (eine Art von Inhalten, ein Ökosystem oder ein bestimmter Anbieter), sind kostenpflichtig oder bieten eine Alternative zu einem vorrangigen Werkzeug.

## Vorrangige Werkzeuge {id="outils-prioritaires"}

{{< outils prioritaires >}}

## Ergänzende Werkzeuge {id="outils-complémentaires"}

{{< outils complementaires >}}

---

Zwei Logiken ergänzen sich. **Vor dem Training** helfen die Alternativen ohne maschinelles Lernen, der Hub von Hugging Face und compar:IA zu prüfen, ob ein vorhandenes Modell oder gar kein Modell genügt; der AI Energy Score hilft, das sparsamste zu wählen, und Green Algorithms schätzt, was die Berechnung kosten wird. **Währenddessen und danach** messen CodeCarbon und EcoLogits, was Training und Inferenz kosten, und scikit-learn, LoRA und die Quantisierung verringern diese Kosten. Die Referenzrahmen für diese Entscheidungen, etwa das RIA des Collectif GreenIT und die AFNOR SPEC 2314 zu frugaler KI, werden auf der Seite [Andere Referenzrahmen](../../../autres-referentiels/) vorgestellt (Tab „KI“).
