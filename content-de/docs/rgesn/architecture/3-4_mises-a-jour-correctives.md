---
weight: 400
title: "3.4 - Korrekturupdates für Geräte"
description: "Kriterium 3.4 des RGESN: warum und wie Korrekturupdates während der gesamten vorgesehenen Lebensdauer der mit dem Dienst verbundenen Geräte (IoT, vernetzte Geräte) verfügbar bleiben."
icon: "security_update_good"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Gewährleistet der digitale Dienst, dass Korrekturupdates während der gesamten vorgesehenen Lebensdauer der mit dem Dienst verbundenen Geräte und Software bereitgestellt werden?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Architektur |
| **Kriterium** | 3.4 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar auf digitale Dienste, die nicht zusammen mit einem Endgerät vertrieben werden |
| **Betroffene Rollen** | Projektleitung, Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Die Obsoleszenz der Software, die mit einem an einen digitalen Dienst gebundenen Gerät vertrieben wird (zum Beispiel Betriebssystem, Software eines vernetzten Geräts, Sprachassistenten …), macht das Gerät oft unbrauchbar, obwohl sich seine Lebensdauer verlängern ließe, wenn die Software länger gepflegt würde. Das ist besonders wichtig angesichts der Entwicklung des Internets der Dinge (IoT) mit vernetzten Geräten, die laufende Wartung brauchen, damit sie optimal, sicher und interoperabel funktionieren. Ziel ist es also, den Beitrag zur Obsoleszenz der mit dem Dienst verbundenen Geräte zu begrenzen, indem Korrekturupdates während ihrer gesamten vorgesehenen Lebensdauer verfügbar bleiben.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Den digitalen Dienst während der gesamten vorgesehenen Lebensdauer des Geräts pflegen. Dazu gehören eine geeignete Support-Infrastruktur, technische und finanzielle Mittel sowie eine langfristige Wartungsplanung – im Einklang mit der geschätzten Lebensdauer der Hardware. Gemeint sind hier zum Beispiel spezielle Geräte und vernetzte Geräte (IoT).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Um dieses Kriterium zu erfüllen, die Wartungsdauer des Dienstes in der Ökodesign-Erklärung angeben und prüfen, dass die Updates während der gesamten Lebensdauer der zugehörigen Geräte tatsächlich verfügbar sind.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Projektleitung, Softwarearchitektur

**1. Die vorgesehene Lebensdauer des Geräts festlegen** und daraus die Supportdauer ableiten. Der [Cyber Resilience Act](#sources-cadre-reglementaire-europeen) (Artikel 13 Absatz 8) verlangt, dass der Unterstützungszeitraum die voraussichtliche Nutzungsdauer des Produkts widerspiegelt, mindestens aber fünf Jahre beträgt, es sei denn, das Produkt soll kürzer genutzt werden. Auszugehen ist von der erwarteten Nutzungsdauer bei den Nutzenden, nicht vom Erscheinungsdatum des Nachfolgemodells.

**2. Die Softwarekomponenten und ihr Supportende erfassen.** Die zugesagte Dauer kann nicht länger sein als die der Bausteine, die die Patches erhalten: Kernel, Distribution, Bibliotheken, Entwicklungskit des Chipherstellers. Derselbe Artikel erlaubt im Übrigen, den Support der Drittkomponenten zu berücksichtigen, die die Kernfunktionen übernehmen. Die API von [endoflife.date](https://endoflife.date/), die auch [Kriterium 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts) nennt, liefert diese Termine:

```sh
curl -s https://endoflife.date/api/v1/products/yocto/ \
  | jq -r '.result.releases[] | select(.isLts) | "\(.name)  Supportende : \(.eolFrom)"'
```

Ein Beispiel für ein Gerät mit Embedded Linux, das im Dezember 2026 mit acht Jahren zugesagtem Support auf den Markt kommt, also bis Dezember 2034 (Termine vom 12. Dezember 2026):

| Komponente | Neueste LTS-Version | Supportende |
|---|---|---|
| Yocto Project | 6.0 | April 2030 |
| Linux-Kernel | 6.18 | Dezember 2028 |

Beide enden vor Ablauf der Zusage. Es ist also mindestens eine Migration auf die nächste LTS-Version einzuplanen und zu budgetieren, oder es sind Komponenten mit längerem Support zu wählen. Das Projekt [Civil Infrastructure Platform](https://www.cip-project.org/about/linux-kernel-core-packages) (Linux Foundation) pflegt zum Beispiel „Super-Long-Term Stable“-Kernel zehn Jahre lang, aber nur für die von seinen Mitgliedern ausgewählten Subsysteme und Treiber.

**3. Die Mittel reservieren**, wie es die Umsetzung verlangt: Wer überwacht die Schwachstellen der erfassten Komponenten, wer erstellt und testet die Patches, mit welchem Jahresbudget und bis zu welchem Termin? Auch die Verteilung der Patches verursacht dauerhafte Kosten: Der Cyber Resilience Act (Artikel 13 Absatz 9) schreibt vor, dass jedes Sicherheitsupdate nach seiner Veröffentlichung mindestens zehn Jahre verfügbar bleibt oder bis zum Ende des Supports, falls dieses später liegt.

**4. Jeden Patch auf der ältesten noch genutzten Hardwarerevision testen.** Ein Patch, der nicht mehr in den Flash-Speicher passt oder das Gerät verlangsamt, schafft die Obsoleszenz, die das Kriterium vermeiden will. Korrekturen getrennt von Weiterentwicklungen ausliefern ([Kriterium 3.5](../3-5_dissociation-mises-a-jour/)) und möglichst inkrementell ([Kriterium 3.6](../3-6_mises-a-jour-incrementielles/)).

**5. Das Supportende** schon bei der Konzeption **vorbereiten**: ein letztes Update, mit dem das Gerät ohne die Server des Herstellers nutzbar bleibt, und eine für Dritte offene API ([Kriterium 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre)). Der Cyber Resilience Act (Artikel 13 Absatz 19) verlangt außerdem, die Nutzenden zu benachrichtigen, wenn das Ende des Supports erreicht ist, sofern das technisch möglich ist.

**6. Dokumentieren**, und zwar in der Ökodesign-Erklärung, wie es die Prüfmethode verlangt: das Supportende jedes Modells, mindestens mit Monat und Jahr, das nach dem Cyber Resilience Act beim Kauf anzugeben ist; die Komponenten, von denen es abhängt; die Adresse eines datierten Protokolls der veröffentlichten Updates, mit dem sich prüfen lässt, ob sie verfügbar bleiben; und den Plan für das Supportende.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="Europäischer Rechtsrahmen" id="Cadre réglementaire européen" %}}

Betroffene Rollen: Projektleitung, Leitung CSR/digitale Nachhaltigkeit

Dieses Kriterium deckt sich, ohne sie zu nennen, mit drei europäischen Rechtsakten, die eine gesetzliche Pflicht vorsehen, wo das RGESN eine Empfehlung ausspricht:

- Der [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/de/policies/cyber-resilience-act) ([Verordnung (EU) 2024/2847](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32024R2847), in Kraft seit dem 10. Dezember 2024, voll anwendbar ab dem 11. Dezember 2027) verpflichtet Hersteller von Produkten mit digitalen Elementen, nach dem Inverkehrbringen **mindestens 5 Jahre lang kostenlose Sicherheitsupdates** bereitzustellen – oder während der vorgesehenen Lebensdauer des Produkts, falls diese kürzer ist.
- Die [Richtlinie (EU) 2019/771](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32019L0771), die „Warenkaufrichtlinie“, schreibt für jede Ware mit digitalen Elementen vor, die **Aktualisierungen** bereitzustellen, die **für den Erhalt der Vertragsmäßigkeit nötig** sind, und zwar so lange, wie es Verbraucher vernünftigerweise erwarten können, ohne eine Zahl zu nennen.
- Für Smartphones und Tablets beziffert die [Verordnung (EU) 2023/1670](https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:32023R1670) zum Ökodesign, anwendbar seit dem 20. Juni 2025, diese Dauer: Ein Hersteller, der Betriebssystemupdates veröffentlicht, muss sie kostenlos für alle Geräte des Modells **bis mindestens 5 Jahre nach dem Ende seines Inverkehrbringens** bereitstellen, Sicherheitspatches spätestens vier Monate nach Veröffentlichung des Patches im Ursprungssystem.

Diese Rechtsakte ergänzen sich: Der Cyber Resilience Act zielt auf **Sicherheits**updates, die Warenkaufrichtlinie auf den Erhalt der **Vertragsmäßigkeit**, die Verordnung 2023/1670 auf die Dauer der Bereitstellung bei mobilen Endgeräten. Ihre Einhaltung in der Ökodesign-Erklärung zu dokumentieren, hilft bei der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle), ersetzt sie aber nicht: Die Wartungsdauer muss die gesamte vorgesehene Lebensdauer des Geräts abdecken.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht anwendbar“**, ohne weitere Begründung. Das ist der im Feld „Anwendbarkeit“ vorgesehene Ausschluss: FACE ist ein Webdienst, der ohne zugehöriges Endgerät vertrieben wird.

Bei Geräten für die breite Öffentlichkeit veröffentlicht [Fairphone](https://www.fairphone.com/software-longevity) den Updateverlauf jedes Modells. Das Fairphone 3 von 2019 hat sein letztes Update im Juni 2026 erhalten, fast sieben Jahre später. Für das Fairphone 5 (2023) gilt eine Garantie von mindestens acht Jahren, mit fünf großen Android-Updates. Google (Pixel 8, Oktober 2023) und Samsung (Galaxy S24, Januar 2024) haben ihre eigene Zusage seither auf **7 Jahre** Updates erhöht.

Die SoundTouch-Lautsprecher von Bose, die auch [Kriterium 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre) nennt, zeigen Schritt 5 der [„Umsetzung“](#complement-mise-en-oeuvre), hier am Lebensende statt schon bei der Konzeption angewendet. Bose hat ihre lokale API am 7. Januar 2026 veröffentlicht und die App so aktualisiert, dass sie die Lautsprecher ohne die eigenen Server steuert, bevor die Cloud am 6. Mai 2026 abgeschaltet wurde. Die Lautsprecher bleiben nutzbar, erhalten aber keine Sicherheitsupdates mehr.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

- [Kriterium 1.10](../../strategie/1-10_api-materiel/) (offene APIs für Hardware): APIs, mit denen andere nach dem Supportende übernehmen können;
- [Kriterium 3.5](../3-5_dissociation-mises-a-jour/) (Trennung der Updates): Patches, die ohne die Weiterentwicklungen ausgeliefert werden;
- [Kriterium 3.6](../3-6_mises-a-jour-incrementielles/) (inkrementelle Updates): Patches, die nur das übertragen, was sich ändert;
- [Kriterium 2.2](../../specifications/2-2_anciens-terminaux/) (alte Endgeräte): die Zeit, in der das Gerät nutzbar bleibt.

{{% /tab %}}
{{< /tabs >}}
