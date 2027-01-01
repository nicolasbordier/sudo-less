---
weight: 600
title: "2.6 - Design- und Code-Review"
description: "Kriterium 2.6 des RGESN: warum und wie die Verringerung der Umweltauswirkungen für jede Funktion in ein Design-Review und dann in ein Code-Review aufgenommen wird."
icon: "rate_review"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-19"
draft: false
toc: true
---

---

## Wurde der digitale Dienst mit einem Design-Review und einem Code-Review entwickelt, zu deren Zielen die Verringerung der Umweltauswirkungen jeder Funktion gehört?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.6/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.6 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | Softwarearchitektur, Entwicklung, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.6/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Um eine möglichst sparsame Lösung zu finden, die zugleich den Bedarf deckt, muss man auf die **kollektive Intelligenz** des ganzen Teams setzen. Dafür genügt es nicht, die Konzeption nur durch das Code-Review zu bestätigen, eine inzwischen recht verbreitete gute Praxis.

Es ist notwendig und für Team und Projekt von Vorteil, **vor der Entwicklung** über die Entscheidungen zu Konzeption und Architektur **nachzudenken**, insbesondere mit dem Ziel, **die Umweltauswirkungen zu minimieren**.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Unter Einbeziehung des gesamten Teams und aller Rollen findet vor der Entwicklung ein **Design-Review** statt, um die Lösung zu wählen, die den Bedarf deckt und zugleich die Umweltauswirkungen minimiert.

Wurde dann Code zur Umsetzung der Lösung geschrieben, folgt nach der Entwicklung ein **Code-Review**.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Welcher Entwicklungsprozess ist eingerichtet? Das Kriterium ist **erfüllt**, wenn:

- ein **Design-Review** stattgefunden hat, das den ökologischen Fußabdruck des Dienstes berücksichtigt: Schon bei der Konzeption sollte das Projektteam einen **Wirkungsbaum** des digitalen Dienstes aufstellen können, der für jede Funktion die direkten und indirekten Auswirkungen des digitalen Dienstes darstellt, damit das ganze Team die Funktionen in Kenntnis der möglichen Umweltauswirkungen freigibt (siehe die Methode **Empreinte Projet** der ADEME).
- bei Diensten, die auf Programmcode beruhen, nach der Konzeption ein **Code-Review** stattgefunden hat, das die Umweltkosten des Dienstes minimieren soll.

Diese Reviews werden – gegebenenfalls – in der **Ökodesign-Erklärung** des Dienstes aufgeführt.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

**1. Das Design-Review vor die Entwicklung jeder Funktion legen**, zum Beispiel in das Backlog Refinement, mit allen betroffenen Rollen: Produkt, Design, Entwicklung, Betrieb. Die Prüfmethode verlangt einen Wirkungsbaum pro Funktion, dessen Form die Methode Empreinte Projet der ADEME vorgibt (Tab [„Empreinte Projet (ADEME)“](#sources-empreinte-projet-ademe)). Für eine Funktion genügen wenige Äste: direkte Effekte (Daten, Rechenleistung, Endgeräte), indirekte Effekte und Risiken von Rebound-Effekten.

**2. Jede Funktion mit denselben Fragen prüfen**, die jeweils auf ein Kriterium verweisen:

| Frage | Kriterien |
|---|---|
| Welchem beobachteten Bedarf dient sie? | [1.2](../../strategie/1-2_cibles-utilisatrices/#complement-mise-en-oeuvre) |
| Welche Daten erhebt sie, und wie lange behält sie sie? | [1.6](../../strategie/1-6_collecte-donnees/), [7.2](../../backend/7-2_durees-conservation/) |
| Wie schwer ist der Bildschirm, mit wie vielen Anfragen? | [6.1](../../frontend/6-1_poids-requetes-ecran/) |
| Welche Medien, in welchem Format? | [4.6](../../ux-ui/4-6_contenu-porteur-information/), [4.7](../../ux-ui/4-7_choix-sobre-format/) |
| Welche Bibliothek oder welchen Drittanbieterdienst fügt sie hinzu? | [2.9](../2-9_composants-interface/), [2.10](../2-10_services-tiers/) |
| Welche Serververarbeitung, in welcher Häufigkeit? | [7.3](../../backend/7-3_traitement-arriere-plan/) |

**3. Die Entscheidung festhalten**, zum Beispiel in einem Architecture Decision Record, dem in [Kriterium 1.3](../../strategie/1-3_referent-ecoconception/#complement-mise-en-oeuvre) vorgeschlagenen Format.

**4. Das Code-Review mit einer Vorlage für Pull Requests unterstützen.** Bei GitHub füllt eine Datei `.github/pull_request_template.md` jeden Pull Request vor:

```markdown
## Ökodesign
- [ ] Neue Abhängigkeit: Gewicht gemessen, native Alternative geprüft (Kriterien 2.9, 4.5)
- [ ] Bilder im richtigen Format und in der richtigen Größe (5.1, 6.4)
- [ ] Keine Abfrage in einer Schleife, kein vermeidbares Polling
- [ ] Antworten gecacht, wo es möglich ist (6.2, 7.1)
- [ ] Aufbewahrungsdauer für Daten und Protokolle festgelegt (7.2)
```

Automatische Prüfungen wie das Budget des Kriteriums 6.1 und die Linter laufen vor dem Review, das sich auf das konzentriert, was die Werkzeuge nicht sehen (siehe [„Werkzeuge“](#complement-outils)).

**5. Die Reviews in der Ökodesign-Erklärung aufführen**, wie es die Prüfmethode verlangt: wo die Wirkungsbäume und Entscheidungen liegen und welche Checkliste beim Code-Review verwendet wird.

{{% /tab %}}

{{% tab tabName="Werkzeuge" id="Outils" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

Dieses zweistufige Review braucht je nach Phase andere Werkzeuge:

- **Design-Review**: [EcoSimulateur](https://www.figma.com/community/plugin/1430170108116488365/ecosimulateur) (Figma-Plugin) gibt sofort Rückmeldung zu den Auswirkungen eines Entwurfs, solange sich die Entscheidungen noch ändern lassen. Um eine andere Lösung zu suchen, bevor eine schwer rückgängig zu machende Wahl feststeht, dienen die [40 Innovationsprinzipien von TRIZ](https://innover-malin.com/triz-pour-les-nuls-partie-2-40-principes-d-innovation/) (auf Französisch; segmentieren, vereinfachen, anders machen …) als Raster für einen Workshop. Siehe die Seite [Werkzeuge > UX-Design](../../../outils/par-metier/ux-designer/).
- **Code-Review**: Mit [GreenIT-Analysis](https://github.com/cnumr/GreenIT-Analysis), [EcoSonar](https://github.com/green-code-initiative/EcoSonar) und den Messwerkzeugen pro Prozess (Scaphandre, GreenFrame) lassen sich die Umweltkosten des geschriebenen Codes objektivieren – alle Einzelheiten auf den Seiten [Werkzeuge > Frontend](../../../outils/par-metier/dev-front/) und [Werkzeuge > Backend](../../../outils/par-metier/dev-back/).

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Empreinte Projet (ADEME)" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Die Prüfmethode verweist auf diese Methode, um den **Wirkungsbaum** jeder Funktion aufzubauen. Das Webwerkzeug Empreinte Projet der ADEME und sein Methodenleitfaden werden im Tab [„Empreinte Projet (ADEME)“](../../strategie/1-1_evaluation-utilite/#sources-empreinte-projet-ademe) des Kriteriums 1.1 vorgestellt. Nur der Umfang ändert sich: 1.1 hinterfragt vor Projektbeginn den Nutzen des Dienstes insgesamt; 2.6 wendet denselben Baum im Design-Review auf **jede Funktion** an.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

Kriterium 2.6 entspricht der [Empfehlung Nr. 1 des Themenbereichs Frontend](https://gr491.isit-europe.org/en/?famille=frontend&num_reco=1) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Umfang und funktionale Abdeckung des Projekts bestätigen“, die über den Wirkungsbaum hinausgeht: Wird jede Funktion nach ihrer tatsächlichen Bedeutung betrachtet? Haben Nebenfunktionen geringere Auswirkungen als Hauptfunktionen? Werden Ökobilanzdaten bei der Anpassung eines bestehenden Dienstes wiederverwendet, statt jedes Mal neu berechnet zu werden? Bestimmt die Funktion die technischen Entscheidungen und nicht der Reiz einer Modetechnologie?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Softwarearchitektur, Leitung CSR/digitale Nachhaltigkeit

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) setzen dieses Review schon in der Ideenphase an, in [**„{{< lang en >}}Integrate sustainability into every stage of the ideation process{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#integrate-sustainability-into-every-stage-of-the-ideation-process). Das Erfolgskriterium „{{< lang en >}}Wireframes and prototypes{{< /lang >}}“ verlangt, Ideen früh mit schnellen Entwürfen und Prototypen zu testen, um „{{< lang en >}}avoid unnecessary development work and resource use{{< /lang >}}“ zu erreichen. „{{< lang en >}}Environmental ideation{{< /lang >}}“ verlangt, die planetaren Grenzen schon in dieser Phase zu berücksichtigen, zum Beispiel mit klimabezogenen User Stories („{{< lang en >}}climate-specific user stories{{< /lang >}}“).

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“**, begründet mit einem einzigen Satz: „Bislang wurde kein Design-Review festgestellt.“ Zum Code-Review sagt die Erklärung nichts. Damit es für dieses Kriterium zählt, muss es wie das Design-Review auf den ökologischen Fußabdruck des Dienstes zielen.

Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt dieses Kriterium als „In Prüfung“: „Ein Design-Review hat in Form einer Durchsicht der Website-Entwürfe stattgefunden“. Die Erklärung erwähnt kein Code-Review. Sie sagt auch nicht, ob das Design-Review den ökologischen Fußabdruck berücksichtigt hat, mit dem Wirkungsbaum, den die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangt.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen dieses Kriterium als **„Nicht erfüllt“**: „Standardmäßig gestalten wir jede Funktion nach Ökodesign-Prinzipien, aber wir haben kein eigenes externes Review durch Menschen für jede Ergänzung.“ Das Kriterium verlangt jedoch kein externes Review, sondern ein Design-Review mit dem gesamten Team und danach ein Code-Review. Ökodesign-Gewohnheiten im Arbeitsalltag genügen nicht; mit einem formalisierten, auch internen Review ließe sich das Kriterium erfüllen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Softwarearchitektur, Entwicklung

- [Kriterium 1.4](../../strategie/1-4_revue-ecoconception/) (Ökodesign-Review): das Gesamtreview in regelmäßigen Abständen;
- [Kriterium 3.1](../../architecture/3-1_architecture-composants/) (Komponenten mit Ökodesign): Die Wahl der Bausteine wird im Design-Review besprochen;
- [Kriterium 2.9](../2-9_composants-interface/) (Oberflächenkomponenten): Ihre Auswirkungen werden vor der Einbindung geprüft;
- [Kriterium 6.1](../../frontend/6-1_poids-requetes-ecran/) (Gewicht und Anfragen pro Bildschirm): ein Schwellenwert, der sich bei jeder Änderung automatisch prüfen lässt.

{{% /tab %}}
{{< /tabs >}}
