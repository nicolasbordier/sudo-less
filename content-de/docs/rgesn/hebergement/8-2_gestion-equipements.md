---
weight: 200
title: "8.2 - Nachhaltige Verwaltung der Geräte des Hosting-Anbieters"
description: "Kriterium 8.2 des RGESN: einen Hosting-Anbieter wählen, der die Lebensdauer seiner Geräte veröffentlicht, mehr als acht Jahre anstrebt, repariert und wiederverwendet und das Lebensende seiner Hardware nachverfolgt."
icon: "recycling"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst ein Hosting, das Regeln für eine nachhaltige Verwaltung der Geräte bereitstellt?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.2/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.2 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst kein Hosting nutzt |
| **Betroffene Rollen** | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Einkauf |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.2/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ein Hosting bevorzugen, das bei der Verwaltung seiner Geräte Verpflichtungen zugunsten der Umwelt eingegangen ist: Umweltauswirkungen des Kaufs dieser Geräte, Einkaufspolitik (nachhaltiger Einkauf, reparierbar), Nutzungspolitik (zum Beispiel Upgrade, Reparatur) und Politik am Nutzungsende (Wiederverwendung und Umgang mit Elektro- und Elektronik-Altgeräten).

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Einen Hosting-Anbieter auswählen, der seine Geräte transparent und umweltgerecht verwaltet, oder entsprechende Verpflichtungen verlangen: Information über deren Lebensdauer (Server, Netzwerk-Switches, Firewalls, Router …) und über die Verwaltung des Lebenszyklus seines Bestands. Zum Beispiel wäre es interessant, wenn der Hosting-Anbieter eine Gesamtlebensdauer seiner Geräte von mehr als acht Jahren angibt (oder ein entsprechendes Ziel, falls die Anlagen des Hosting-Anbieters jünger als acht Jahre sind).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Prüfen, ob der Hosting-Anbieter einen Plan zur nachhaltigen Verwaltung der IT-Geräte eingeführt hat. Der Plan muss Informationen über die Lebensdauer der Geräte, die nachhaltige Einkaufspolitik und die Maßnahmen zur Minimierung des Umweltfußabdrucks des Lebenszyklus der vom Hosting-Anbieter verwendeten Hardware enthalten. Damit das Kriterium erfüllt ist, muss die Ökodesign-Erklärung des digitalen Dienstes auf diesen Plan verweisen.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Einkauf, Leitung Hosting

**1. Den Plan zur Verwaltung der Geräte anfordern**, auf den laut Prüfmethode zu verweisen ist. Er muss fünf Fragen beantworten:

| Frage | Was einzuholen ist |
|---|---|
| Wie lange bleiben die Geräte in Betrieb? | Die mittlere Lebensdauer pro Art (Server, Speicher, Netz) und das Ziel |
| Wie werden sie eingekauft? | Die Einkaufskriterien: Garantie, Verfügbarkeit von Ersatzteilen, Reparierbarkeit |
| Werden sie repariert? | Die Reparaturquote, wie es das GR491 verlangt |
| Was wird aus ihren Komponenten? | Der wiederverwendete Anteil. OVHcloud zum Beispiel [gibt an](https://corporate.ovhcloud.com/en/newsroom/press-kit/sustainability/), dass jedes Jahr 20 bis 30 % der Serverkomponenten wiederverwendet werden |
| Wo landen sie am Ende? | Der Weg der Aufbereitung oder des Recyclings, mit Nachweisen |

**2. Mit dem Ziel von acht Jahren** des RGESN **vergleichen**. Eine mittlere Lebensdauer, die nicht veröffentlicht ist oder ohne Ziel unter acht Jahren liegt, genügt nicht, um das Kriterium zu erfüllen.

**3. Beim eigenen Anteil ansetzen.** Der Dienst wählt nicht die Server des Hosting-Anbieters, aber er wählt, wie viele er belegt. Die Instanzen nach dem tatsächlichen Bedarf zu dimensionieren ([Kriterium 3.2](../../architecture/3-2_architecture-elastique/)) und ungenutzte Umgebungen abzuschalten ([Kriterium 3.7](../../architecture/3-7_environnements-developpement-test/)), verringert den beanspruchten Anteil der Hardware.

**4. In der Ökodesign-Erklärung dokumentieren**: den Link zum Plan des Hosting-Anbieters, die angegebene Lebensdauer und ihr Datum.

{{% /tab %}}

{{% tab tabName="Warum acht Jahre" id="Pourquoi huit ans" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit

Die [API von Boavizta](https://api.boavizta.org/) (Version 3.0.0, abgefragt am 13. Dezember 2026) schätzt für einen typischen Server Dell PowerEdge R740:

- die Herstellung auf **1200 kg CO2e**, ohne Lebensende, in einer Spanne von 634 bis 2102 kg;
- eine mittlere Leistungsaufnahme von **557 W**, also etwa 4900 kWh pro Jahr.

Boavizta rechnet französischen Strom mit 98 g CO2e/kWh, einem 2021 veröffentlichten Wert. Mit 46 g, dem Wert 2025 der Base Empreinte der ADEME für den durchschnittlich verbrauchten Mix einschließlich Vorketten ([übernommen von Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone), auf Französisch), verursacht die Nutzung etwa 225 kg CO2e pro Jahr, ohne Kühlung:

| Lebensdauer | Herstellung | Nutzung | Insgesamt pro Jahr |
|---|---:|---:|---:|
| 4 Jahre | 1200 kg | 898 kg | 525 kg |
| 8 Jahre | 1200 kg | 1797 kg | 375 kg |

Über 4 Jahre macht die Herstellung mehr als die Hälfte des Fußabdrucks des Servers aus (57 %). Ihn 8 Jahre zu behalten, verringert seinen jährlichen Fußabdruck um fast 30 %. Ein neuer Server, der 20 % weniger verbraucht, würde nur 45 kg pro Jahr einsparen; es würde also 27 Jahre dauern, bis seine Herstellung ausgeglichen ist.

Die Rechnung betrifft nur das Klima. Noch schwerer wiegt die Herstellung bei der Erschöpfung abiotischer Ressourcen, die laut [8.1](../8-1_demarche-hebergeur/) ebenfalls zu verfolgen ist.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit

Die [Empfehlung Nr. 4 des Themenbereichs Hosting](https://gr491.isit-europe.org/en/?famille=hosting&num_reco=4) des [GR491](https://gr491.isit-europe.org/en/) (INR) verfolgt den Lebenszyklus der Hardware:

- [„Werden die Geräte repariert statt ersetzt?“](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-repairability-of-equipment-and-the-effective-bec25d) (Priorität **Medium**), mit einem Test: „Wird die Reparaturquote mitgeteilt?“;
- [„Werden Geräte am Lebensende verwertet (Verkauf / Spende / Recycling …)?“](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-the-renewal-of-the-technical-park-is-cab234), mit dem Test „Ist die Kette nachverfolgbar?“.

Ein dritter Ratschlag scheint in die andere Richtung zu gehen: [„Werden Server und Router erneuert, wenn die Technik eine bessere Energieeffizienz ermöglicht?“](https://gr491.isit-europe.org/en/crit.php?id=4-hosting-technological-advances-and-the-efficiency-of-technical-1825e4) In Frankreich, wo der Strom CO2-arm ist, gleicht ein effizienterer Server die Herstellung des Ersatzgeräts selten aus (Tab [„Warum acht Jahre“](#complement-pourquoi-huit-ans)).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Betroffene Rollen: Leitung Einkauf, Leitung Hosting

Der Referenzrahmen [RWEB des Collectif GreenIT](https://rweb.greenit.fr/en) ordnet 8.2 das Blatt [**RWEB 0096 – „Einen ‚umweltverantwortlichen‘ Hosting-Anbieter wählen“**](https://rweb.greenit.fr/en/fiches/RWEB_0096-choose-an-eco-friendly-web-host) zu, von dem zwei Punkte die Geräte betreffen: der Umgang mit Elektroschrott und die „verantwortungsvolle Einkaufspolitik“. Die Lebensdauer, den Kern von 8.2, erwähnt es nicht.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Leitung Einkauf, Leitung Hosting

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) machen die Lebensdauer der Hardware zu einem Erfolgskriterium, „{{< lang en >}}Equipment longevity{{< /lang >}}“, im Blatt [**„{{< lang en >}}Use sustainable hosting{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting): „{{< lang en >}}Extend the lifespan of hardware{{< /lang >}}“ und neue Hardware bei Anbietern kaufen, die sich zu Lebensdauer, Updates und Reparatur verpflichten.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen.

| Website | Erklärung | Veröffentlichte Lebensdauer |
|---|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht erfüllt | Nein |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | In Prüfung | Nein |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Erfüllt | Nein |

**DiaLog** übernimmt die Antwort von Scalingo: „Outscale hat keine Regeln für eine nachhaltige Verwaltung der Geräte“. Die Reparatur hat Vorrang, danach wird die Hardware der Cloud „an einen Dienstleister weiterverkauft“. Das Kriterium ist also nicht erfüllt.

**Das Kunstmuseum Nantes** beschreibt den Plan von Ecritel: Er umfasst die „mittlere Lebensdauer des Gerätebestands“, die Auswirkungen des Einkaufs und das Lebensende. Die nachhaltige Einkaufspolitik wird „gerade verfasst“. Den Plan gibt es, aber die Erklärung nennt weder den Link noch die Lebensdauer: Beides wäre zu ergänzen, um das Kriterium zu erfüllen.

**FACE** führt das Kriterium mit drei Verpflichtungen seines Hostings als erfüllt, darunter „die Verlängerung der Lebensdauer der Hardware“ bei einer Infrastruktur „von mehr als 5 Jahren“. Laut Prüfmethode muss die Erklärung jedoch auf den Plan verweisen, was nicht der Fall ist.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung Hosting, Leitung Einkauf

- [Kriterium 8.1](../8-1_demarche-hebergeur/) (Ansatz des Hosting-Anbieters): Der Plan zur Verwaltung der Geräte ist ein Teil davon;
- [Kriterium 2.8](../../specifications/2-8_fournisseurs-impacts-environnementaux/) (Anbieter): dieselben Fragen, an alle Anbieter gestellt;
- [Kriterium 2.2](../../specifications/2-2_anciens-terminaux/) (alte Endgeräte): dieselbe Logik der Lebensdauer, aufseiten der Nutzenden.

{{% /tab %}}
{{< /tabs >}}
