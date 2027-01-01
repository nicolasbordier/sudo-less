---
weight: 300
title: "8.3 - PUE des Hostings"
description: "Kriterium 8.3 des RGESN: den tatsächlichen PUE des Rechenzentrums einholen, das den Dienst hostet, mit Methode, Kategorie und Zeitraum, und prüfen, dass er unter 1,5 liegt."
icon: "bolt"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst ein Hosting, dessen PUE (Power Usage Effectiveness) minimiert ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.3/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.3 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst kein Hosting nutzt |
| **Betroffene Rollen** | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.3/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Es geht darum, den PUE des eigenen Hostings zu kennen und die Verringerung des Energieverbrauchs zu fördern, der für den ordnungsgemäßen Betrieb und die Kühlung der für das Hosting nötigen Server erforderlich ist.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Es wird empfohlen, bei der Wahl der Hosting-Lösung den PUE des Rechenzentrums zu berücksichtigen. Bei Hostings, die seit mehr als zwei Jahren in Betrieb sind, muss der PUE als „tatsächlicher“ und nicht als „{{< lang en >}}by design{{< /lang >}}“-Wert gemessen werden, nach einer Methode, die sich auf international anerkannte Normen und Standards bezieht (zum Beispiel ISO-Normen).

Einen Hosting-Anbieter auswählen, der seinen PUE und die Strategie zu dessen Verringerung angibt. Zusammen mit diesem Indikator wird die zu seiner Messung verwendete Methode mitgeteilt, die auf international anerkannten Standards beruht (zum Beispiel ISO/IEC 30134), und insbesondere die Art des gemessenen PUE (Typ 1, 2 oder 3).

Der PUE ist ein Indikator für Energieeffizienz, der aus dem Verhältnis zwischen der vom gesamten Betriebszentrum verbrauchten Energie (unter anderem mit Kühlung, Luftaufbereitung, USV-Anlagen …) und dem Teil besteht, den die von diesem Zentrum betriebenen IT-Systeme tatsächlich verbrauchen (Server, Speicher, Netz). Ein PUE nahe 1 zeigt eine ausgezeichnete Energieeffizienz des Rechenzentrums an. Im Allgemeinen wird bei Hyperscalern ein PUE von 1,1 und bei den ältesten Rechenzentren von 2 festgestellt. Die Verbesserung dieses Indikators kann jedoch andere Indikatoren verschlechtern, ohne dass dies die Gesamtauswirkungen oder den Energieverbrauch verringert; daher ist es sinnvoll, mehrere Indikatoren zu verfolgen (Energieverbrauch, Wasserverbrauch, Regeln für die Verwaltung der Hardware usw. Siehe Kriterium 8.1.).

Hinweis: Die neuesten Rechenzentren sind noch nicht ausreichend ausgelastet, damit der tatsächliche PUE der geeignete Indikator ist. Bei einer Betriebsdauer von weniger als zwei Jahren ist der PUE {{< lang en >}}by design{{< /lang >}} daher ein besserer Bezugsindikator, aber in diesem Fall nur, um Obsoleszenzrisiken zu vermeiden.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Wie hoch ist der PUE des Hosting-Anbieters des digitalen Dienstes? Prüfen, ob der Hosting-Anbieter des digitalen Dienstes diesen Indikator der Energieeffizienz veröffentlicht. Um das Kriterium zu erfüllen, muss ein Hosting-Anbieter mit einem tatsächlichen PUE unter 1,5 gewählt werden (oder mit einem PUE {{< lang en >}}by design{{< /lang >}} von höchstens 1,3, wenn die Anlagen des Hosting-Anbieters seit weniger als zwei Jahren in Betrieb sind – folglich ist das Kriterium nach Ablauf dieser zwei Betriebsjahre der Anlagen neu zu bewerten).

Wenn möglich, in der Ökodesign-Erklärung des Dienstes einen Link oder Nachweis mit dem PUE des Hostings angeben.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Einkauf, Leitung Hosting

**1. Das Rechenzentrum ermitteln**, das den Dienst hostet, am Ende der Hosting-Kette ([Kriterium 8.1](../8-1_demarche-hebergeur/)). Eine Plattform kann sich auf mehrere Standorte stützen, jeder mit einem eigenen PUE.

**2. Den tatsächlichen PUE dieses Standorts anfragen**, mit den fünf Punkten aus dem Tab [„Einen PUE-Wert lesen“](#complement-lire-un-pue). Ein Rechenzentrum ab 500 kW IT-Leistung veröffentlicht jedes Jahr spätestens am 15. Mai die Daten seines PUE (siehe den Tab „Was das Gesetz vorschreibt“ in [Kriterium 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**3. Mit dem Schwellenwert vergleichen**: tatsächlich unter 1,5. Bei einem neuen Standort höchstens 1,3 „{{< lang en >}}by design{{< /lang >}}“, mit einem Datum für die Neubewertung zwei Jahre nach der Inbetriebnahme.

**4. Das Angebot oder die Region wählen.** Veröffentlicht ein Hosting-Anbieter einen PUE pro Standort, lässt sich die Region des Dienstes entsprechend wählen.

**5. In der Ökodesign-Erklärung dokumentieren**: den Wert, den Standort, den Zeitraum, die Kategorie, die etwaige Überprüfung und den Link zur Veröffentlichung des Hosting-Anbieters.

{{% /tab %}}

{{% tab tabName="Einen PUE-Wert lesen" id="Lire un PUE" %}}

Betroffene Rollen: Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit

Ein PUE von 1,5 bedeutet, dass das Rechenzentrum für 1 kWh, die die Server verbrauchen, weitere 0,5 für Kühlung, USV-Anlagen und Beleuchtung verbraucht. Vor dem Vergleich zweier Werte fünf Punkte prüfen:

| Punkt | Warum |
|---|---|
| **Tatsächlich oder „{{< lang en >}}by design{{< /lang >}}“** | Der Auslegungswert ist ein Ziel. Nach mehr als zwei Betriebsjahren akzeptiert das RGESN nur einen tatsächlichen PUE |
| **Zeitraum** | Der PUE wird aus der Energie eines ganzen Jahres berechnet: Ein an einem kalten Tag gemessener Momentanwert ist besser, als er im Sommer sein wird |
| **Kategorie** | Die Norm ISO/IEC 30134-2 unterscheidet drei Kategorien, je nachdem, wo die IT-Energie gemessen wird: am Ausgang der USV (1), am Ausgang der Stromverteilung (2) oder am Eingang der Geräte (3). Je höher die Kategorie, desto genauer die Messung |
| **Abgrenzung** | Ein Konzerndurchschnitt oder „gewichteter“ Wert vermischt verschiedene Standorte. Nötig ist der PUE des Standorts, der den Dienst hostet |
| **Überprüfung** | Ein ohne Prüfbericht veröffentlichter Wert sagt nicht, ob die Berechnung der Norm folgt (ISO/IEC 30134-2 oder die europäische Reihe EN 50600-4). Fragen, ob ein Dritter ihn überprüft hat |

**Der PUE misst nicht alles.** Er sagt nichts über die Effizienz der Server selbst. Er kann auch um den Preis eines höheren Wasserverbrauchs sinken, durch Verdunstungskühlung ([Kriterium 8.4](../8-4_wue/)), oder die Wärmerückgewinnung erschweren ([Kriterium 8.7](../8-7_chaleur-fatale/)).

**Ein Verhältnis ist kein Verbrauch.** Laut seinem [Umweltbericht 2026](https://sustainability.google/google-2026-environmental-report/) (auf Französisch) hat Google 2025 einen mittleren PUE von 1,09 beibehalten. In derselben Zeit stieg der Stromverbrauch seiner Rechenzentren von 30,6 auf 42,4 TWh, also um 38 %. Ein guter PUE sagt nichts über das Wachstum des Bestands.

**Ein Beispiel für eine vollständige Veröffentlichung.** Die [Indikatoren 2025 von OVHcloud](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), für das Ende August 2025 abgeschlossene Geschäftsjahr, geben für jeden Standort den PUE, seine Kategorie, den WUE und den Anteil an erneuerbarem Strom an, mit dem Verlauf des PUE über drei Jahre. In Frankreich: Roubaix 1,30, Gravelines 1,21, Straßburg 1,19, alle in Kategorie 2.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Leitung Hosting, Leitung Einkauf

Das [GR491](https://gr491.isit-europe.org/en/) (INR) verlangt den PUE mit Priorität **High**, mit einem strengeren Test als das RGESN: [„Ist der PUE kleiner oder gleich 1,2?“](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-the-total-power-consumed-by-the-data-2afccb) Die Note geht von 100 bei höchstens 1,2 bis 0 bei mehr als 1,8. Ein Hosting mit 1,4 erfüllt das RGESN, das tatsächlich weniger als 1,5 verlangt, erhält beim GR491 aber nur 75 von 100 Punkten.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Leitung Hosting, Leitung Einkauf

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet 8.3 das Blatt [**RWEB 0096 – „Einen ‚umweltverantwortlichen‘ Hosting-Anbieter wählen“**](https://rweb.greenit.fr/en/fiches/RWEB_0096-choose-an-eco-friendly-web-host) zu. Sein Validierungsprinzip verlangt einen PUE des Hosting-Anbieters von höchstens 1,5, den Schwellenwert des RGESN für einen tatsächlichen PUE. Den Schwellenwert von 1,3, den das RGESN für einen PUE „{{< lang en >}}by design{{< /lang >}}“ festlegt, sieht es nicht vor.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Leitung Hosting, Leitung Einkauf

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Erfolgskriterium „{{< lang en >}}Provider selection{{< /lang >}}“ des Blatts [**„{{< lang en >}}Use sustainable hosting{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), Anbieter zu bevorzugen, die ihren PUE veröffentlichen. Einen Schwellenwert legen sie nicht fest.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen.

| Website | Erklärung | Angegebener PUE | Methode und Zeitraum |
|---|---|---:|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht erfüllt | 1,64 | Gewichteter Durchschnitt der Anbieter von Outscale, 2021 |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | In Prüfung | — | — |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Erfüllt | 1,46 | Nicht angegeben |

**DiaLog** ist bei der Methode am genauesten, und gerade das zeigt die Grenze seines Werts. Laut der [RGESN-Seite von Scalingo](https://doc.scalingo.com/compliance/rgesn) ist dieser gewichtete PUE „ein Durchschnitt der PUE-Werte der Rechenzentrumsanbieter, im Verhältnis zur Zahl der Racks“. Er stammt aus dem Jahr 2021 und überschreitet den Schwellenwert von 1,5. Der PUE des Standorts, der den Dienst tatsächlich hostet, bleibt unbekannt.

**Das Kunstmuseum Nantes** schreibt: „Der PUE hängt von den Rechenzentrumsanbietern von Ecritel ab“. Das Museum kann ihn dort anfragen: Bei einem Standort ab 500 kW IT-Leistung veröffentlicht der Betreiber die Daten des PUE inzwischen jedes Jahr (siehe [Kriterium 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**FACE** gibt einen PUE von 1,46 an, unter dem Schwellenwert, aber ohne Zeitraum und Kategorie. Die Erklärung begründet auch [Kriterium 8.7](../8-7_chaleur-fatale/) mit einem PUE von „höchstens 1,2“, was diesem Wert widerspricht.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung Hosting

- [Kriterium 8.1](../8-1_demarche-hebergeur/) (Ansatz des Hosting-Anbieters): Der PUE ist einer der zu veröffentlichenden Indikatoren;
- [Kriterium 8.4](../8-4_wue/) (WUE): zusammen mit dem PUE zu lesen, denn der eine kann auf Kosten des anderen sinken;
- [Kriterium 8.7](../8-7_chaleur-fatale/) (Wärme): Mit einem tatsächlichen PUE unter 1,3 lässt sich auch 8.7 erfüllen.

{{% /tab %}}
{{< /tabs >}}
