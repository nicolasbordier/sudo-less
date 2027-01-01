---
weight: 600
title: "8.6 - Standort des Hostings"
description: "Kriterium 8.6 des RGESN: den Dienst in einem Land hosten, dessen Strom weniger als 100 g CO2e/kWh verursacht, vorzugsweise nahe an den Nutzenden, prüfen, wo die Server tatsächlich stehen, und die Quelle der CO2-Intensität angeben."
icon: "location_on"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst ein Hosting, dessen geografischer Standort zu seinen Aktivitäten passt und das seinen Umweltfußabdruck minimiert?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Hosting |
| **Kriterium** | 8.6 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der Dienst kein Hosting nutzt |
| **Betroffene Rollen** | Leitung Hosting, Leitung CSR/digitale Nachhaltigkeit, Leitung Logistik |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ziel ist es, vorrangig ein Hosting in einem Land mit niedriger CO2-Intensität zu bevorzugen und in zweiter Linie in einer Region, in der sich die Mehrheit der Kunden befindet, um die von den Daten zurückgelegte Strecke und damit die beanspruchte Netzinfrastruktur und deren Umweltfußabdruck zu verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Einen Hosting-Anbieter bevorzugen, dessen Server in einem Land mit CO2-armem Strom stehen (Quelle: [Electricity Maps](https://app.electricitymaps.com/map)). Soweit möglich, ist es auch sinnvoll, einen Hosting-Anbieter zu bevorzugen, der nahe an den Nutzenden oder an den ermittelten Aktivitäten liegt (das bedeutet nicht, Edge-Computing-Technologien einzusetzen, sondern ein Rechenzentrum nahe an den Nutzenden zu wählen).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Den Standort der Nutzenden und den der Hosting-Server ermitteln.

Um dieses Kriterium zu erfüllen, ist zu prüfen, dass sich der Hosting-Anbieter des digitalen Dienstes in einem Land befindet, in dem die CO2-Intensität des Stromverbrauchs minimal ist. Dazu prüfen, dass diese Intensität unter dem Jahresschwellenwert von 100 g CO₂e/kWh liegt, im Einklang mit dem Pfad zur Verringerung der Treibhausgasemissionen, wie ihn die Science-Based Targets Initiative (SBTi) definiert, und mit den Zielen des Übereinkommens von Paris (ab 2030 gilt ein Schwellenwert von 80 g CO₂e/kWh, ab 2050 dann 0 g CO₂e/kWh – Quelle: [{{< lang en >}}Quick start guide for electric utilities{{< /lang >}}](https://files.sciencebasedtargets.org/production/legacy/2020/06/SBTi-Power-Sector-15C-guide-FINAL.pdf) (PDF – 2 MB)). Ergänzend (für die Erfüllung dieses Kriteriums nicht nötig) ein Hosting in dem Land bevorzugen, in dem sich die Mehrheit der Nutzenden befindet …

In der Ökodesign-Erklärung den Standort (Land, Stadt) des Hostings des digitalen Dienstes dokumentieren.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Leitung Hosting

**1. Den Standort der Nutzenden bestimmen**, mit der Reichweitenmessung des Dienstes: Land und, falls nötig, Region.

**2. Den Standort der Server bestimmen.** Der Hosting-Anbieter gibt die gewählte Region an (zum Beispiel `osc-fr1` bei Scalingo). Um zu prüfen, wem die Adresse einer Website gehört und in welchem Land sie registriert ist:

```sh
ip=$(dig +short beispiel.de | tail -n 1)
curl -sL "https://rdap.db.ripe.net/ip/$ip" | jq -r '.name, .country'
```

Die RDAP-Abfrage wurde am 30. Oktober und am 13. Dezember 2026 an den Websites der Praxisbeispiele getestet. Bei einer außerhalb Europas registrierten Adresse wird die Abfrage an das zuständige Register weitergeleitet, das nicht immer das Land angibt. Das angezeigte Land ist das der Registrierung der Adresse, nicht unbedingt das des Servers. Hinter einem CDN ist die Adresse die des den Besuchenden nächstgelegenen Cache-Servers, und der Ursprung ist beim Hosting-Anbieter zu erfragen.

Um das Rechenzentrum selbst zu verorten, erfasst die [DCWatch-Karte](https://datacenters.hubblo.org/) von Hubblo mehr als 2200 europäische Rechenzentren in Betrieb, mit Betreiber und Koordinaten, als offene Daten unter ODbL-Lizenz.

**3. Alles erfassen, was für den Dienst rechnet**: geplante Aufgaben, Continuous Integration, Drittanbieterdienste zur Verarbeitung. Eine Aufgabe, die anderswo als beim angegebenen Hosting-Anbieter läuft, hat ihren eigenen Standort (siehe den Tab [„Praxisbeispiele“](#plus-loin-retours-dexperience)).

**4. Die CO2-Intensität des Landes** auf [Electricity Maps](https://app.electricitymaps.com/map) **prüfen**: Jahresdurchschnitt unter 100 g CO2e/kWh.

**5. In der Ökodesign-Erklärung dokumentieren**: Land und Stadt der Server, Land der Nutzenden und CO2-Intensität mit Quelle, Jahr und Methode.

{{% /tab %}}

{{% tab tabName="Welche CO2-Intensität?" id="Quelle intensité carbone ?" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit

Der Schwellenwert von 100 g CO2e/kWh gilt für den Jahresdurchschnitt des Landes. Für Frankreich nennen die Quellen unterschiedliche Werte, je nachdem, was sie zählen:

| Quelle | Jahr | Was gezählt wird | Intensität |
|---|---|---|---:|
| [Electricity Maps](https://www.electricitymaps.com/grid-in-review-2025/france) | 2024 | Verbrauchter Strom einschließlich Importen | 33,5 g |
| Electricity Maps | 2025 | Verbrauchter Strom einschließlich Importen | 32,0 g |
| [RTE](https://analysesetdonnees.rte-france.com/en/annual-review-2025/ghg-emissions) | 2025 | Erzeugter Strom, direkte Emissionen | 19,6 g |
| RTE | 2025 | Erzeugter Strom, Lebenszyklus | 29,0 g |
| Base Empreinte der ADEME, [übernommen von Nos Gestes Climat](https://nosgestesclimat.fr/documentation/commun/mix-%C3%A9lectrique/empreinte-carbone) (auf Französisch) | 2025 | Verbrauchter Strom, einschließlich Vorketten der Brennstoffe und Bau der Kraftwerke | 46,1 g |

Alle liegen weit unter dem Schwellenwert von 100 g und unter dem von 80 g, der ab 2030 gilt. Der Unterschied zwischen ihnen zählt beim Vergleich von Ländern: Zu vergleichen sind Werte derselben Quelle, desselben Jahres und derselben Methode.

Der Link des RGESN zum SBTi-Leitfaden, auf den diese Schwellenwerte zurückgehen, beginnt mit `chrome-extension://`: Er öffnet sich nur im Browser der Person, die ihn kopiert hat. Die direkte Adresse steht im Tab [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle).

{{% /tab %}}

{{% tab tabName="Nah an den Nutzenden" id="Proche des utilisateurs" %}}

Betroffene Rollen: Leitung Hosting

Die Nähe ist für die Erfüllung zweitrangig, aber dennoch nützlich. Bei einem französischen Publikum verringert ein Hosting in Frankreich die von den Daten zurückgelegte Strecke und die Antwortzeit. Es macht auch ein weltweites CDN überflüssig, das die Kopien der Ressourcen vervielfacht, ohne dass ein lokales Publikum etwas davon hat.

Die Nähe darf nicht schwerer wiegen als die CO2-Intensität. Ein benachbartes Rechenzentrum in einem Land, dessen Strom 300 g/kWh verursacht, emittiert für dieselbe Arbeit zehnmal so viel wie ein weiter entferntes mit 30 g.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Leitung Hosting, Leitung Logistik

Das [GR491](https://gr491.isit-europe.org/en/) (INR) fügt ein Argument hinzu, das sich an die **Logistikverantwortlichen** richtet: [„Liegt das Rechenzentrum in der Nähe der Haupttätigkeit?“](https://gr491.isit-europe.org/en/crit.php?id=2-hosting-physical-trips-to-datacenters-are-by-nature-e27365) Die technischen Teams müssen manchmal vor Ort sein, und die Entfernung „muss minimiert werden, um die Auswirkungen dieser Fahrten zu verringern“. Ein benachbarter Ratschlag fragt, ob die Wege „mit öffentlichen Verkehrsmitteln oder sanfter Mobilität“ möglich sind.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Leitung Hosting

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Blatt [**„{{< lang en >}}Use sustainable hosting{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), die CO2-Intensität mit den Daten des lokalen Netzes zu messen („{{< lang en >}}Low-carbon electricity{{< /lang >}}“). Das Blatt [**„{{< lang en >}}Use Content Delivery Networks (CDNs) when beneficial{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-content-delivery-networks-cdns-when-beneficial) rät in seinem Erfolgskriterium „Global CDNs“ außerdem, bei einem rein lokalen Publikum ein geografisch nahes Hosting einem CDN vorzuziehen (siehe [Kriterium 6.7](../../frontend/6-7_domaine-unique/)).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Die Erklärungen wurden am 13. Dezember 2026 erneut gelesen und die Adressen der Websites geprüft.

| Website | Erklärung | Netz der Adresse (RDAP) | Angegebener Standort | Angegebene CO2-Intensität |
|---|---|---|---|---:|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Erfüllt | Outscale, Frankreich | Île-de-France | 33 g |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | Erfüllt | Ecritel, Frankreich | Clichy | 56 g, „2023“ |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Erfüllt | Nicht prüfbar (Anmeldung nötig) | Grenoble, drei Rechenzentren | 53 g |
| [SPOTE](https://spote.developpement-durable.gouv.fr/) (auf Französisch) | Nicht im Einzelnen angegeben | Französisches Umweltministerium, Frankreich | — | — |
| [Website des RGESN](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/) (auf Französisch) | Nicht konform (RGESN 2022) | GitHub, USA | „Weiß nicht“ | — |

**DiaLog, das Museum und FACE erfüllen das Kriterium, mit drei Werten** für dasselbe Land: 33, 53 und 56 g. Sie stammen aus verschiedenen Jahren und nennen nicht alle ihre Methode. Das Kriterium ist in allen drei Fällen erfüllt, denn alle liegen unter 100 g.

**DiaLog** lässt einen Teil seiner Berechnungen anderswo als bei Outscale ausführen. Laut seinem [Quellcode](https://github.com/MTES-MCT/dialog) läuft der Import der Anordnungen aus Litteralis an jedem Werktag auf einem Server von GitHub Actions (`runs-on: ubuntu-latest`), der sich dann mit der Datenbank bei Scalingo verbindet. Der Standort dieses Servers ist weder gewählt noch angegeben.

**Die Website des RGESN** wird von GitHub Pages ausgeliefert. Ihre am 28. Februar 2023 zur Fassung 2022 des Referenzrahmens veröffentlichte [Ökodesign-Erklärung](https://ecoresponsable.numerique.gouv.fr/declaration-ecoconception/) (auf Französisch) bewertet das Standortkriterium, damals mit der Nummer 8.8, in ihrer [Diagnosetabelle](https://ecoresponsable.numerique.gouv.fr/docs/2023/NumEcoDiag-site-ecoresponsable-numerique-gouv-fr-2023-02-28.ods) (auf Französisch) als „nicht konform“, mit der Begründung „Weiß nicht“, wie bei den elf anderen Hosting-Kriterien. Die Adresse ist in den USA registriert, aber die Antwort kommt aus einem Cache in Paris (`X-Served-By: cache-par-…`). Bei einer statischen Website bedient dieser Cache die französischen Besuchenden; der Ursprung ist nicht veröffentlicht.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung Hosting

- [Kriterium 8.5](../8-5_electricite-renouvelable/) (erneuerbarer Strom): CO2-armer Strom ist nicht unbedingt erneuerbar;
- [Kriterium 8.4](../8-4_wue/) (WUE): Auch der Wasserstress hängt vom Ort ab;
- [Kriterium 6.7](../../frontend/6-7_domaine-unique/) (einzige Domain): Ein CDN ist nur nützlich, wenn es einen klaren Vorteil bringt;
- [Kriterium 8.10](../8-10_decalage-asynchrone/) (zeitversetzte Verarbeitung): Über den Ort hinaus verändert auch der Zeitpunkt der Berechnung die CO2-Intensität.

{{% /tab %}}
{{< /tabs >}}
