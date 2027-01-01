---
weight: 700
title: "8.7 - Behandlung der von den Servern erzeugten Wärme"
description: "Kriterium 8.7 des RGESN: einen Hosting-Anbieter wählen, der die Abwärme seiner Server zurückgewinnt oder dessen tatsächlicher PUE andernfalls unter 1,3 liegt, und seinen inzwischen gesetzlich geregelten Faktor der Energiewiederverwendung (ERF) erfragen."
icon: "heat_pump"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst ein Hosting, das die von den Servern erzeugte Wärme wirksam behandelt?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.7 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Hoch |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst kein Hosting nutzt |
| **Betroffene Rollen** | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Initiativen fördern, mit denen sich die erzeugte Energie verringern oder zurückgewinnen lässt, zum Beispiel um im Winter Gebäude zu heizen. Siehe die [Definition der Abwärme der ADEME](https://fondschaleur.ademe.fr/chaleur-fatale-2/).

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Einen Hosting-Anbieter auswählen, der Verpflichtungen zur Rückgewinnung oder Wiederverwendung der erzeugten Abwärme eingegangen ist (zum Beispiel, um die Büros oder andere Anlagen in der Nähe direkt zu heizen) oder alternative Mechanismen einführt, mit denen sich die Temperatur der Server steuern und der Umweltfußabdruck des Hostings minimieren lässt.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der Hosting-Anbieter Initiativen eingeführt hat, die die Rückgewinnung und Wiederverwendung der von seiner Anlage erzeugten Abwärme gewährleisten, und wenn diese in der Ökodesign-Erklärung des digitalen Dienstes dokumentiert sind. Damit das Kriterium erfüllt ist, muss die gesamte Umweltbilanz der Wiederverwendung der erzeugten Wärme positiv sein, unter Berücksichtigung der Anfangsinvestition für den Bau oder die Anpassung der Anlagen.

Alternativ kann das Kriterium erfüllt werden, wenn das für den Dienst genutzte Rechenzentrum einen tatsächlichen PUE unter 1,3 hat (oder einen PUE {{< lang en >}}by design{{< /lang >}} von höchstens 1,2, wenn die Anlagen des Hosting-Anbieters seit weniger als zwei Jahren in Betrieb sind – das Kriterium ist daher nach Ablauf dieser zwei Betriebsjahre der Anlagen neu zu bewerten). Ein Rechenzentrum mit niedrigem PUE kann – obwohl es energieeffizient ist – diese Wiederverwendung der Abwärme unmöglich oder schwierig machen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Hosting

**1. Den Hosting-Anbieter fragen, ob er die Wärme zurückgewinnt**, und in welcher Form: ERF, jährlich gelieferte Wärmemenge, Verwendung (Wärmenetz, benachbarte Gebäude, Gewächshäuser) und Datum der Inbetriebnahme.

**2. Die Gesamtbilanz prüfen**, wie es die Prüfmethode verlangt. Die Wärme der Server hat eine niedrige Temperatur: Oft muss eine Wärmepumpe sie anheben, die selbst Strom verbraucht. Die Bilanz kann positiv sein, wenn die Wärme eine Heizung mit höheren Emissionen ersetzt, Gas oder Heizöl, sobald die Wärmepumpe und die Investition in die Anlagen mitgezählt sind.

Ein Beispiel: Equinix hatte 2022 den Anschluss seines Rechenzentrums PA10 in Saint-Denis an das städtische Wärmenetz angekündigt, um das städtische Schwimmbad zu heizen ([Next, 19. Januar 2022](https://next.ink/brief-article/pa10-equinix-ouvre-un-dixieme-datacenter-a-saint-denis-avec-recuperation-de-la-chaleur/), auf Französisch). 2024 trug diese Wärme zum Heizen des Beckens des olympischen Wassersportzentrums bei ([Fox Business, 8. August 2024](https://www.foxbusiness.com/technology/olympic-swimming-pool-heated-ai-data-center)).

**3. Andernfalls den tatsächlichen PUE** des Standorts **prüfen**: unter 1,3 oder höchstens 1,2 „{{< lang en >}}by design{{< /lang >}}“ bei einem weniger als zwei Jahre alten Standort (siehe [Kriterium 8.3](../8-3_pue/)). Das RGESN räumt ein, dass ein sehr niedriger PUE die Rückgewinnung „unmöglich oder schwierig“ machen kann.

**4. In der Ökodesign-Erklärung dokumentieren**: das Bestehen der Rückgewinnung, ihre Verwendung und ihren ERF oder andernfalls den tatsächlichen PUE mit seinem Zeitraum.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Leitung Hosting

Die [Empfehlung Nr. 1 des Themenbereichs Hosting](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=1) des [GR491](https://gr491.isit-europe.org/en/) (INR) stellt die Frage: „Wird indirekt erzeugte Energie (Wärme) wiederverwendet?“ Am 30. Oktober 2026 wurde die Seite dieses Ratschlags nicht angezeigt; sein Titel steht in der Liste der Empfehlung.

Drei benachbarte Kriterien betreffen die Effizienz der Kühlung: eine auf „eine genaue Temperaturanalyse“ eingestellte Kühlung, eine Anordnung der Räume, die die Kühlung erleichtert, und effiziente Servernetzteile.

Weder RWEB noch die Web Sustainability Guidelines des W3C behandeln die Wärme der Server.

{{% /tab %}}

{{% tab tabName="Was das Gesetz vorschreibt" id="Ce que la loi impose" %}}

Betroffene Rollen: Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit

Die Wärmerückgewinnung ist für große Rechenzentren in Frankreich Pflicht. Artikel L. 236-2 des französischen Energiegesetzbuchs, geschaffen durch das Gesetz Nr. 2025-391 vom 30. April 2025, schreibt sie laut der [Kanzlei CMS](https://cms.law/en/fra/publication/performances-energetiques-des-data-centers-de-nouvelles-obligations) (auf Französisch) Rechenzentren vor, „deren installierte Leistung mindestens ein (1) Megawatt beträgt“. Das seit dem 1. Januar 2026 geltende [Dekret Nr. 2025-1382 vom 29. Dezember 2025](https://aida.ineris.fr/reglementation/decret-ndeg-2025-1382-291225-relatif-a-transposition-directive-ue-ndeg-20231791) (auf Französisch) legt die Einzelheiten fest (Artikel R. 237-4 bis R. 237-6 desselben Gesetzbuchs):

- Ein Rechenzentrum gilt als wärmerückgewinnend, wenn sein Faktor der Energiewiederverwendung (ERF) mindestens **0,20** beträgt. Dieser Schwellenwert kann per Erlass auf bis zu 0,40 angehoben werden;
- eine Ausnahme ist möglich, wenn die technischen und wirtschaftlichen Bedingungen es nicht erlauben, diesen Schwellenwert zu erreichen; das Rechenzentrum bleibt dann verpflichtet, den rückgewinnbaren Teil der Wärme zurückzugewinnen;
- Rechenzentren, deren Bauantrag vor 2026 gestellt wurde und die ihre Wärme nicht zurückgewinnen, haben bis zum 1. Oktober 2027 Zeit, eine Kosten-Nutzen-Analyse zu übermitteln.

Der ERF, definiert durch die Norm ISO/IEC 30134-6, setzt die außerhalb des Rechenzentrums wiederverwendete Energie ins Verhältnis zu dessen gesamtem Energieverbrauch. Ein ERF von 0,20 bedeutet, dass ein Fünftel der verbrauchten Energie danach zum Beispiel zum Heizen von Gebäuden dient.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen.

| Website | Erklärung | Begründung |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht erfüllt | Keine Rückgewinnung; PUE von 1,64 |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | In Prüfung | Kaltgänge zur Optimierung der Klimatisierung |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Erfüllt | „Nicht nötig, da der PUE des Hosting-Anbieters höchstens 1,2 beträgt“ |

**FACE** erfüllt das Kriterium über den Weg des PUE, aber die eigene Erklärung nennt bei [Kriterium 8.3](../8-3_pue/) einen PUE von 1,46. Mit diesem Wert ist der alternative Weg, der weniger als 1,3 verlangt, nicht möglich. Bei [Kriterium 8.2](../8-2_gestion-equipements/) nennt FACE jedoch „die Rückgewinnung der Abwärme“ unter den Verpflichtungen seines Hostings. Diese Rückgewinnung, mit ihrer Verwendung und ihrem Umfang, müsste 8.7 begründen.

**Das Kunstmuseum Nantes** beschreibt Kaltgänge, die den Verbrauch der Klimatisierung „um 15 bis 20 %“ verringern. Das ist eine Maßnahme zur Effizienz der Kühlung, die sich auf den PUE auswirkt, keine Rückgewinnung der Wärme.

**DiaLog** übernimmt die Antwort von Scalingo: Die Rückgewinnung „erfolgt auf der Ebene der Rechenzentren und liegt daher in der Verantwortung des Rechenzentrumsanbieters“. Das stimmt, und deshalb ist die Frage an diesen Anbieter zu richten.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung Hosting

- [Kriterium 8.3](../8-3_pue/) (PUE): Der alternative Weg von 8.7 hängt davon ab;
- [Kriterium 8.1](../8-1_demarche-hebergeur/) (Ansatz des Hosting-Anbieters): Das RGESN führt dort die Rückgewinnung der Abwärme unter den erwarteten Verpflichtungen auf;
- [Kriterium 8.4](../8-4_wue/) (WUE): Die Art der Kühlung bestimmt sowohl die rückgewinnbare Wärme als auch das verbrauchte Wasser.

{{% /tab %}}
{{< /tabs >}}
