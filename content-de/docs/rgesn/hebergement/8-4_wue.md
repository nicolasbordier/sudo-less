---
weight: 400
title: "8.4 - WUE des Hostings"
description: "Kriterium 8.4 des RGESN: den tatsächlichen WUE des Standorts einholen, der den Dienst hostet, ihn zusammen mit dem PUE und der Art der Kühlung lesen können und den lokalen Wasserstress berücksichtigen."
icon: "water_drop"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst ein Hosting, dessen WUE (Water Usage Effectiveness) minimiert ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.4/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.4 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst kein Hosting nutzt |
| **Betroffene Rollen** | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.4/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Den WUE* des eigenen Hostings kennen, einen oft wenig beachteten Indikator, und den für die Kühlung der Server nötigen Wasserverbrauch verringern oder begrenzen. Wasserstress (das heißt Trinkwasserknappheit) vermeiden. Auch der lokale Wasserstress kann berücksichtigt werden: Ein hoher WUE in einem Gebiet ohne Wasserstress ist weniger problematisch.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Einen Hosting-Anbieter auswählen, der seinen WUE und die zu dessen Messung verwendete Methode angibt, die auf international anerkannten Standards beruht (zum Beispiel ISO/IEC 30134). Dieser Indikator ist ein Verhältnis zwischen der verbrauchten Wassermenge und der vom Rechenzentrum insgesamt genutzten Energie. Er wird in L/kWh gemessen. Bei Hostings, die seit mehr als zwei Jahren in Betrieb sind, muss der WUE – wenn möglich – als „tatsächlicher“ und nicht als „{{< lang en >}}by design{{< /lang >}}“-Wert gemessen werden, nach einer Methode, die sich auf international anerkannte Normen und Standards bezieht (zum Beispiel ISO-Normen).

NB: Derzeit gibt es wenige oder keine offenen Daten zum lokalen Wasserstress. Wie beim PUE kann die Verbesserung dieses Indikators andere Indikatoren verschlechtern, ohne dass dies die Gesamtauswirkungen oder den Energieverbrauch verringert; daher ist es sinnvoll, mehrere Indikatoren zu verfolgen (Energieverbrauch, Wasserverbrauch, Regeln für die Verwaltung der Hardware usw.).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der Hosting-Anbieter des digitalen Dienstes nachweist, dass er seinen Wasserverbrauch minimiert, indem er die relevanten Indikatoren verfolgt, insbesondere seinen WUE. Angestrebt werden kann ein WUE von höchstens 0,4 L/kWh (wenn möglich tatsächlich berechnen, andernfalls den WUE {{< lang en >}}by design{{< /lang >}} heranziehen, insbesondere bei Rechenzentren, die seit weniger als zwei Jahren in Betrieb sind – das Kriterium ist daher nach Ablauf dieser zwei Betriebsjahre der Anlagen neu zu bewerten).

Die Berechnungsmethode und die Art des berechneten WUE – tatsächlich oder {{< lang en >}}by design{{< /lang >}} – werden zusammen mit dem mitgeteilten Wert angegeben. Wenn möglich, ist in der Ökodesign-Erklärung des Dienstes ein Link oder Nachweis mit dem WUE des Hostings anzugeben.

- Der Wasserverbrauch ist zum Zeitpunkt der Erstellung dieses Referenzrahmens noch relativ wenig dokumentiert. Bei der Beurteilung dieses Kriteriums, insbesondere hinsichtlich des bezifferten WUE-Ziels, sind daher die technischen Besonderheiten und die möglichen laufenden Entwicklungen der Vorschriften zu berücksichtigen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Einkauf, Leitung Hosting

**1. Den tatsächlichen WUE des Standorts anfragen**, der den Dienst hostet, mit Methode, Zeitraum, Nenner (IT-Energie oder Gesamtenergie) und dem gezählten Wasser, entnommen oder verbraucht (siehe den Tab [„Einen WUE-Wert lesen“](#complement-lire-un-wue)). Wie beim PUE veröffentlicht ein Rechenzentrum ab 500 kW IT-Leistung die Daten dazu jedes Jahr spätestens am 15. Mai (siehe den Tab „Was das Gesetz vorschreibt“ in [Kriterium 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**2. Die Art der Kühlung** und die Herkunft des Wassers **erfragen**: Trinkwassernetz, Brunnen, Regenwasser oder Industriewasser.

**3. Mit dem Ziel von 0,4 L/kWh** und dem französischen Durchschnitt von 0,25 L/kWh IT **vergleichen**, unter Berücksichtigung des PUE desselben Standorts ([Kriterium 8.3](../8-3_pue/)) und des lokalen Wasserstresses.

**4. In der Ökodesign-Erklärung dokumentieren**: den Wert, tatsächlich oder „{{< lang en >}}by design{{< /lang >}}“, die Methode, den Zeitraum und den Link zur Veröffentlichung des Hosting-Anbieters. Wird der WUE nicht verfolgt, dies schreiben, mit dem Datum, zu dem der Hosting-Anbieter ihn veröffentlichen will.

{{% /tab %}}

{{% tab tabName="Einen WUE-Wert lesen" id="Lire un WUE" %}}

Betroffene Rollen: Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit

**Der Nenner ist die IT-Energie.** Das RGESN beschreibt den WUE als Verhältnis zur „vom Rechenzentrum insgesamt genutzten Energie“. Die Norm ISO/IEC 30134-9 definiert ihn mit der Energie der **IT-Geräte**, wie beim PUE: OVHcloud [veröffentlicht seinen Wert übrigens](https://corporate.ovhcloud.com/en/newsroom/press-kit/sustainability/) in „L/kWh IT“. Für denselben Standort ist der WUE nach der Norm also höher, und zwar im Verhältnis des PUE.

**Entnommenes oder verbrauchtes Wasser.** Ein Rechenzentrum entnimmt Wasser, gibt einen Teil davon wieder ab und verbraucht den Rest, vor allem durch Verdunstung bei der Kühlung. Laut dem [Artikel von Hubblo zum Wasserfußabdruck von Rechenzentren](https://hubblo.org/articles/data-center-water-consumption-assessment/) (27. August 2026) misst das verdunstete Wasser den Verbrauch, und die Bedingungen der Einleitung sind weiterhin wenig bekannt. Ein veröffentlichter Wert kann sich auf das eine oder das andere beziehen: Es ist zu erfragen, auf welches.

**Der WUE zählt nur das Wasser des Standorts.** Die meisten veröffentlichten WUE-Werte sind „Standort“-Werte. Sie lassen das zur Stromerzeugung verbrauchte Wasser außer Acht, das die Norm ISO/IEC 30134-9 in ihrer Stufe 3 („Quellen“-WUE) zählt und das laut Hubblo oft um ein Mehrfaches größer ist. Sie lassen auch das Wasser für die Herstellung des Gebäudes und der Geräte außer Acht. In der Ökobilanz eines Rechenzentrums von Data4 (siehe [Kriterium 8.1](../8-1_demarche-hebergeur/#complement-empreinte-complete)) macht der direkte Verbrauch weniger als 0,1 % der Auswirkungen auf die Wasserressourcen aus, der Betrieb (vor allem die Stromerzeugung) 57 % und die Herstellung der Materialien und Geräte 35 %.

**Der WUE hängt von der Kühlung ab.** Eine Verdunstungskühlung (adiabatisch) verbraucht Wasser und dafür weniger Strom: Sie verbessert den PUE und verschlechtert den WUE. Eine Trockenkühlung oder eine Kühlung im geschlossenen Kreislauf verbraucht wenig Wasser, aber mehr Strom. Beide Indikatoren werden also zusammen gelesen. Kühltürme, in den USA weit verbreitet, sind in Frankreich selten; dort unterliegen sie dem Recht der umweltrelevanten Anlagen (ICPE, Rubrik 2921).

**Ein Vergleichswert: 0,25 L/kWh IT in Frankreich.** Der [erste technische Bericht der Europäischen Kommission](https://op.europa.eu/de/publication-detail/-/publication/83be4c3e-5c79-11f0-a9d0-01aa75ed71a1) (Juli 2025) wertet die 2024 im Rahmen der Energieeffizienzrichtlinie gemeldeten Daten aus, die etwa die Hälfte der französischen Rechenzentren übermittelt hat. Er nennt für Frankreich einen nach Energie gewichteten mittleren WUE von 0,25 L/kWh IT, der nur das Wasser des Standorts zählt. Der Durchschnitt schwankt mit der Größe: 0,04 von 100 bis 500 kW, 0,43 von 500 kW bis 1 MW, 0,34 über 10 MW.

**Derselbe Hosting-Anbieter kann sehr unterschiedliche Standorte haben.** Die [Indikatoren 2025 von OVHcloud](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf) nennen einen Konzern-WUE von 0,34 L/kWh, unter dem Ziel des RGESN, je nach Standort aber von 0,18 (Erith, Vereinigtes Königreich) bis 1,31 L/kWh:

| Standort | WUE (L/kWh IT) |
|---|---:|
| Gravelines | 0,20 |
| Roubaix | 0,29 |
| Straßburg | 0,39 |
| Beauharnois (Kanada) | 0,86 |
| Hillsboro (USA) | 1,31 |

**Der Ort zählt.** Derselbe WUE wiegt dort schwerer, wo Wasser fehlt. Das RGESN merkt an, dass es „wenige oder keine offenen Daten“ zum lokalen Wasserstress gibt: Der Aqueduct-Atlas des World Resources Institute liefert eine Schätzung pro Einzugsgebiet, die sich der Hosting-Anbieter für seinen Standort bestätigen lassen sollte.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit

Die [Empfehlung Nr. 1 des Themenbereichs Hosting](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=1) des [GR491](https://gr491.isit-europe.org/en/) (INR) betrachtet das Wasser aus mehreren Blickwinkeln:

- [„Ist der WUE (Water Usage Effectivness) verfügbar?“](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-the-total-water-consumed-by-the-data-80eb08), mit Priorität **High**, mit einem Schwellenwert von **1 L/kWh**, zweieinhalbmal weniger streng als die 0,4 L/kWh des RGESN;
- [„Kommt das verwendete Wasser nicht aus dem Trinkwassernetz?“](https://gr491.isit-europe.org/en/crit.php?id=1-hosting-there-is-no-unnecessary-water-treatment-required-873ae8): Mit Trinkwasser zu kühlen, heißt, es umsonst aufzubereiten;
- zwei Ratschläge zum Grundwasser und zur Qualität des eingeleiteten Wassers.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet 8.4 das Blatt [**RWEB 0096 – „Einen ‚umweltverantwortlichen‘ Hosting-Anbieter wählen“**](https://rweb.greenit.fr/en/fiches/RWEB_0096-choose-an-eco-friendly-web-host) zu. Es zählt den WUE mit dem PUE und dem CUE zu den Effizienzindikatoren des Rechenzentrums, legt aber keinen Schwellenwert dafür fest.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Erfolgskriterium „{{< lang en >}}Provider selection{{< /lang >}}“ des Blatts [**„{{< lang en >}}Use sustainable hosting{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), Hosting-Anbieter zu bevorzugen, die ihren WUE veröffentlichen. Einen Schwellenwert legen sie nicht fest.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen.

| Website | Erklärung | Angegebener WUE |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht erfüllt | „Unbekannt“ |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | In Prüfung | „Der WUE hängt von den Rechenzentrumsanbietern von Ecritel ab“ |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht erfüllt | „Es laufen Studien, um den WUE zu bewerten und zu minimieren.“ |

**Keiner der drei Dienste kennt den WUE seines Hostings.** Das RGESN hatte es angekündigt: Der Wasserverbrauch ist „noch relativ wenig dokumentiert“.

**DiaLog** stützt sich auf die [RGESN-Seite von Scalingo](https://doc.scalingo.com/compliance/rgesn), nach der der WUE „nicht verfolgt wird“ und „dennoch ein Verbesserungsansatz für das Jahr 2023 sein kann“. Die Seite wurde seit dem 26. Mai 2023 nicht aktualisiert.

Für diese drei Dienste schafft das Gesetz von 2025 eine Quelle: Erreichen ihre Rechenzentren 500 kW IT-Leistung, veröffentlicht der Betreiber ihren Wasserverbrauch inzwischen jedes Jahr (siehe [Kriterium 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung Hosting

- [Kriterium 8.3](../8-3_pue/) (PUE): zusammen mit dem WUE zu lesen, denn die Kühlung verändert beide in entgegengesetzter Richtung;
- [Kriterium 8.1](../8-1_demarche-hebergeur/) (Ansatz des Hosting-Anbieters): Der Wasserverbrauch ist einer der vier Indikatoren, die der Hosting-Anbieter verfolgen muss;
- [Kriterium 8.6](../8-6_localisation/) (Standort): Der Wasserstress hängt vom Ort des Rechenzentrums ab.

{{% /tab %}}
{{< /tabs >}}
