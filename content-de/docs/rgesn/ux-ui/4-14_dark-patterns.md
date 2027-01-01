---
weight: 1400
title: "4.14 - Keine manipulativen Verfahren (Dark Patterns)"
description: "Kriterium 4.14 des RGESN: warum Dark Patterns ökologische Kosten haben, wie man sie erkennt (labyrinthische Wege, vorangekreuzte Kästchen, falsche Dringlichkeit) und behebt, mit Bezug zu Artikel 25 des DSA."
icon: "psychology_alt"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Vermeidet der digitale Dienst manipulative Verfahren in seiner Benutzeroberfläche?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.14/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.14 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Mensch-Maschine-Schnittstelle (HMI) umfasst |
| **Betroffene Rollen** | UX/UI-Design, Entwicklung, Leitung Marketing |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.14/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Dark Patterns oder manipulative Verfahren in der Benutzeroberfläche verhindern, damit die Nutzenden die Kontrolle über ihre digitale Nutzung behalten. Dark Patterns sind Gestaltungselemente, die absichtlich eingesetzt werden, um Nutzende zu täuschen oder zu manipulieren und ihr Verhalten zu beeinflussen. Seit dem Inkrafttreten des Gesetzespakets über digitale Dienste (DSA oder „{{< lang en >}}Digital Services Act{{< /lang >}}“, [Verordnung 2022/2065](https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32022R2065)) im Jahr 2022 ist es Anbietern von Online-Plattformen untersagt, Online-Schnittstellen zu konzipieren oder zu betreiben, die täuschen oder die Nutzer des Dienstes manipulieren sollen. In Fortführung dieser gesetzlichen Pflichten ist es Ziel dieses Kriteriums, manipulative Elemente in der Benutzeroberfläche zu vermeiden, die zu einer übermäßigen Online-Nutzung führen können und damit zusätzliche ökologische Kosten verursachen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Es geht darum, Dark Patterns bei der Gestaltung der Benutzeroberfläche zu verhindern. Ist der Dienst bereits in Betrieb, seine Benutzeroberfläche untersuchen, um Dark Patterns zu erkennen und zu beseitigen. Einige Beispiele für zu vermeidende Dark Patterns:

- „Labyrinthische“ Navigationswege, die den Nutzenden bestimmte Aktionen erschweren (Kündigung, Abmeldung) oder den Zugang zu Informationen wie dem Impressum oder dem ökologischen Fußabdruck des Dienstes behindern;
- Anzeige getarnter Werbung oder von Exit-Pop-ups mit Werbung ohne Auswahl oder Entscheidung der Nutzenden;
- Festlegung einer für die Nutzenden vorausgewählten Option, oft als vorangekreuztes Kästchen, um sie dazu zu bewegen, etwas zu akzeptieren, das sie bewusst vielleicht nicht gewählt hätten;
- Anzeige eines Countdowns für ein Sonderangebot, der jedes Mal, wenn er null erreicht, von vorn beginnt und so eine falsche Dringlichkeit erzeugt.

Der Leitfaden des Vereins [Designers Éthiques](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/1-introduction) kann ebenfalls helfen, täuschende Elemente der Benutzeroberfläche zu erkennen und zu korrigieren.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Keine Dark Patterns in das Design des Dienstes aufnehmen und die Benutzeroberfläche regelmäßig bewerten, um sie zu erkennen und zu verhindern. Diese Bewertung muss die Arbeiten der Europäischen Kommission berücksichtigen (einschließlich der nach Artikel 25 der Verordnung 2022/2065 veröffentlichten Leitlinien).

Das Kriterium ist erfüllt, wenn die Benutzeroberfläche keine Dark Patterns enthält.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

**1. Ein Auditraster** für die von der [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) verlangte regelmäßige Bewertung, ausgehend von den vier Beispielen des RGESN:

| Vom RGESN genannte Praxis | Wie man sie erkennt | Korrektur |
|---|---|---|
| „Labyrinthischer“ Weg (Kündigung, Impressum, ökologischer Fußabdruck) | Bildschirme und Klicks bis zur Abmeldung zählen und mit denen der Anmeldung vergleichen | Ein direkter Link im persönlichen Bereich und in jeder E-Mail; nicht mehr Schritte als bei der Anmeldung |
| Getarnte Werbung, Exit-Pop-up | Den Dienst durchgehen und so tun, als würde man die Seite verlassen; prüfen, ob jeder gesponserte Inhalt gekennzeichnet ist | Exit-Pop-ups entfernen; Werbung klar kennzeichnen |
| Vorangekreuztes Kästchen | Standardmäßig angekreuzte Kästchen im Code der Formulare suchen (siehe unten) | Nichts vorankreuzen bei einer Einwilligung oder einer kostenpflichtigen Option |
| Falsche Dringlichkeit (Countdown, der neu beginnt) | Die Seite neu laden oder im privaten Modus öffnen: Beginnt der Countdown von vorn? | Eine echte, serverseitig berechnete Frist oder kein Countdown |

**2. Vorangekreuzte Kästchen im Code finden**, zum Beispiel in den HTML-Templates:

```bash
grep -rn 'type="checkbox"' templates/ | grep 'checked'
```

Jeder Treffer ist zu prüfen. Ein vorangekreuztes Kästchen, das eine von den Nutzenden bereits gespeicherte Einstellung wiedergibt, ist legitim. Ein vorangekreuztes Kästchen für eine Einwilligung, die die Nutzenden nie erteilt haben, ist es nicht:

```html
<!-- Zu vermeiden: vorausgewählte Einwilligung -->
<label>
  <input type="checkbox" name="partnerangebote" checked>
  Angebote unserer Partner erhalten
</label>

<!-- Zu bevorzugen: Die Nutzenden wählen selbst und kennen die Häufigkeit -->
<label>
  <input type="checkbox" name="partnerangebote">
  Angebote unserer Partner erhalten (höchstens eine E-Mail pro Monat)
</label>
```

**3. Die Auswahlmöglichkeiten gleichwertig darstellen**, um das erste Beispiel aus [Artikel 25 des DSA](#sources-cadre-reglementaire-dsa) zu beachten („dass bestimmte Auswahlmöglichkeiten stärker hervorgehoben werden“):

```html
<p>Möchten Sie unseren monatlichen Newsletter erhalten?</p>
<button type="button" class="button-sekundaer">Nein danke</button>
<button type="button" class="button-sekundaer">Ja, abonnieren</button>
```

Beide Schaltflächen haben denselben Stil und neutrale Beschriftungen. Vermieden werden so eine hervorgehobene Schaltfläche „Ja“ neben einem kleinen grauen Link und Beschriftungen, die Schuldgefühle wecken, wie „Nein, ich verpasse lieber die guten Angebote“.

**4. In der Erklärung dokumentieren**: das verwendete Raster, das Datum der Bewertung und ihre Häufigkeit. Zum Beispiel: „Bewertung vom 13. Dezember 2026 mit einem Raster der vier vom RGESN genannten Praktiken und der Captology-Matrix der Designers Éthiques: kein vorangekreuztes Kästchen, Abmeldung in 2 Klicks wie die Anmeldung. Nächste Bewertung bei jeder Neugestaltung und mindestens einmal pro Jahr.“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Kriterium 4.14 hat eine direkte Entsprechung in der [Empfehlung Nr. 10 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=10) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Wert: einen ethischen digitalen Dienst im Einklang mit Ihren Werten gestalten“. Ihr Kriterium [„Vermeidet der Dienst Dark Patterns?“](https://gr491.isit-europe.org/en/crit.php?id=10-uxui-some-services-are-designed-to-create-some-3d95d3) ist als **unverzichtbar** eingestuft, mit Priorität **High**. Seine Tests nennen konkrete Praktiken, von denen mehrere in den Beispielen des RGESN fehlen:

- „Kann die Force Continuity (Fortführung eines Abonnements) aus den angebotenen Diensten verbannt werden?“
- „Ist das Prinzip des ‚Friend spam‘ ausgeschlossen?“
- „Ist das fortlaufende Autoplay von Videos standardmäßig deaktiviert (Binge watching)?“

Die Erläuterungen des Kriteriums stellen den Bezug zum Ökodesign her: „Manche Dienste sind darauf ausgelegt, eine gewisse Form von Abhängigkeit zu erzeugen. Die Nutzenden dürfen bestimmten Mechanismen des digitalen Überkonsums nicht unterworfen und ausgesetzt werden.“

In derselben Empfehlung schlägt das Kriterium [„Inwieweit wird die Aufmerksamkeit der Nutzenden vom Dienst kontrolliert?“](https://gr491.isit-europe.org/en/crit.php?id=10-uxui-the--users-attention-is-an-asset-08e7f2) eine vorbeugende Methode vor: „Wurde in den Ideenfindungssitzungen das schlimmste Szenario für die Nutzenden durchgespielt?“ Es geht darum, sich schon bei der Konzeption zu fragen, wie eine Funktion gegen die Nutzenden verwendet werden könnte.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Leitung Marketing

Das RGESN verweist selbst auf den Leitfaden der Designers Éthiques [**„Gestalten ohne Dark Patterns“**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/1-introduction), veröffentlicht unter der Lizenz CC-BY. Er definiert ein Dark Pattern als „Gestaltungselement, das die Nutzenden dazu bringen soll, Dinge zu tun, die sie ursprünglich nicht unbedingt getan hätten“.

Seine Einleitung widmet dem **ökologischen Aspekt** einen eigenen Teil: „Die Verringerung der Auswirkungen der Digitalisierung wird unweigerlich über eine Form digitaler Suffizienz führen. Dabei werden Werbung und Datensammlung zwangsläufig hinterfragt.“ Er veranschaulicht das mit einer auf das Wesentliche beschränkten Zugbuchung, bei der die Nutzenden „weder Werbung für Hotels oder Autos noch Zusatzoptionen für nicht verlangte Versicherungen“ sehen.

Mehrere Abschnitte decken sich direkt mit den Beispielen des RGESN:

- [**6.9 Formulare**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/6-concevoir/6-9-formulaires): „Es ist wesentlich, keine Optionen vorauszuwählen.“ Der Leitfaden differenziert mit einem Sonderfall, der Steuererklärung. Dort sind Optionen vorausgewählt, um „die im Voraus bekannten Angaben zu ergänzen“, und die Nutzenden können sie alle ändern. Bereits Bekanntes vorauszufüllen, ist also nicht manipulativ. Eine Einwilligung vorankreuzen ist es.
- [**6.10 Abonnement**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/6-concevoir/6-10-abonnement): „nicht zum Abonnement drängen; den Ausstieg aus dem Abonnement erleichtern; vor einer bevorstehenden Abbuchung informieren“. Das ist die Antwort auf den vom RGESN genannten „labyrinthischen“ Weg zur Kündigung.

Für die von der Prüfmethode verlangte regelmäßige Bewertung schlägt der Leitfaden in seinem Teil [**7. Bewerten und verbessern**](https://designersethiques.org/en/topics/persuasive-design/designing-without-dark-patterns/7-evaluer-et-ameliorer) vor, die [**Captology-Matrix**](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (auf Französisch) der Designers Éthiques zu verwenden (siehe auch die Seite [Werkzeuge > UX-Design](../../../outils/par-metier/ux-designer/)). Dieser Fragenkatalog liefert „die Gesamtnote des Dienstes und die zu verbessernden Elemente“.

{{% /tab %}}

{{% tab tabName="Rechtsrahmen: DSA" id="Cadre réglementaire : DSA" %}}

Betroffene Rollen: Leitung Marketing, UX/UI-Design

Das RGESN stützt sich auf [Artikel 25 des Digital Services Act](https://eur-lex.europa.eu/legal-content/DE/TXT/HTML/?uri=CELEX:32022R2065) (Verordnung 2022/2065), „Gestaltung und Organisation der Online-Schnittstelle“, dessen erster Absatz lautet: „Anbieter von Online-Plattformen dürfen ihre Online-Schnittstellen nicht so konzipieren, organisieren oder betreiben, dass Nutzer getäuscht, manipuliert oder anderweitig in ihrer Fähigkeit, freie und informierte Entscheidungen zu treffen, maßgeblich beeinträchtigt oder behindert werden.“

Sein dritter Absatz sieht vor, dass die Kommission „Leitlinien [...] herausgeben“ kann, insbesondere in Bezug auf drei Praktiken:

- „dass bestimmte Auswahlmöglichkeiten stärker hervorgehoben werden, wenn der Nutzer eine Entscheidung treffen muss“;
- „dass der Nutzer wiederholt aufgefordert wird, eine Auswahl zu treffen, obwohl eine solche Auswahl bereits getroffen wurde, insbesondere durch die Einblendung eines Fensters, mit der die Nutzererfahrung beeinträchtigt wird“;
- „dass das Verfahren zur Beendigung eines Dienstes schwieriger als das Verfahren zur Anmeldung bei diesem Dienst gestaltet wird“.

Zwei Grenzen von Artikel 25 erklären den Nutzen des RGESN-Kriteriums:

- **Sein Geltungsbereich**: Er betrifft nur „Anbieter von Online-Plattformen“. Eine institutionelle Website, ein öffentlicher Onlinedienst oder eine Fachanwendung unterliegen ihm nicht. Das RGESN weitet dieselbe Anforderung auf jeden digitalen Dienst aus.
- **Seine Ausnahmen**: Sein zweiter Absatz schließt Praktiken aus, die bereits unter die Richtlinie über unlautere Geschäftspraktiken (2005/29/EG) und die DSGVO fallen. Diese Texte gelten weiterhin, aber auf anderem Weg.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: UX/UI-Design, Leitung Marketing

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) enthalten ein eigenes Blatt, [**„{{< lang en >}}Avoid being manipulative or deceptive{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#avoid-being-manipulative-or-deceptive). Sein erstes Erfolgskriterium, „{{< lang en >}}Deceptive design patterns{{< /lang >}}“, verlangt: „{{< lang en >}}Avoid deceptive design patterns that pressure or mislead users. This includes practices such as bait and switch, hidden fees, or fake scarcity.{{< /lang >}}“

Das Blatt weitet das Thema auf drei Bereiche aus, die das RGESN nicht diesem Kriterium zuordnet:

- **{{< lang en >}}Advertisements{{< /lang >}}**: „{{< lang en >}}Clearly label advertisements and sponsored content. Deliver advertising in a lightweight and minimally disruptive way{{< /lang >}}“. Das entspricht dem Beispiel der „getarnten Werbung“ im RGESN, zusätzlich mit der Forderung nach geringem Gewicht.
- **{{< lang en >}}Analytics and tracking{{< /lang >}}**: „{{< lang en >}}Remove unnecessary analytics and tracking, and respect user consent over tracking analytics.{{< /lang >}}“
- **Search Engine Optimization**: keine minderwertigen oder doppelten Inhalte erstellen „{{< lang en >}}only to influence search rankings{{< /lang >}}“.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt dieses Kriterium als **„Erfüllt“**: „Es wurde kein manipulatives Verfahren vom Typ Dark Pattern festgestellt.“ Die Begründung nennt das Ergebnis, aber weder die Methode noch das verwendete Raster. Die Prüfmethode verlangt jedoch eine „regelmäßige“ Bewertung, die die Arbeiten der Europäischen Kommission berücksichtigt. Das Auditraster anzugeben (das aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre) oder die Captology-Matrix der Designers Éthiques), würde die Bewertung bei der nächsten Überarbeitung reproduzierbar machen.

Auch [DiaLog](https://dialog.beta.gouv.fr/files/2025-03-06%20-%20D%C3%A9claration%20%C3%A9coconception%20DiaLog%20-%20D%C3%A9tail.pdf) (beta.gouv.fr, auf Französisch) führt dieses Kriterium in der detaillierten Tabelle seines Audits (Bewertung vom 17. Februar 2025) als **„Erfüllt“**, ohne es in seiner öffentlichen Erklärung zu kommentieren. Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es ebenso knapp wie FACE als erfüllt: „Keine manipulativen Verfahren auf der Website.“

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als erfüllt (Bewertung vom 28. Mai 2024) und weisen selbst auf einen Punkt hin, der zu beobachten ist: „Zu bestimmten Zeiten des Jahres können wir bei der Weitergabe von Informationen, die für den Verein wichtig sind, wie Spendenkampagnen, nachdrücklicher sein.“ Ein Spendenaufruf ist an sich kein Dark Pattern. Er wird dazu, wenn er nach einer Ablehnung erneut erscheint, eine der drei Praktiken, die [Artikel 25 des DSA](#sources-cadre-reglementaire-dsa) nennt: „dass der Nutzer wiederholt aufgefordert wird, eine Auswahl zu treffen, obwohl eine solche Auswahl bereits getroffen wurde“.

In größerem Maßstab haben die Europäische Kommission und die nationalen Verbraucherschutzbehörden am 30. Januar 2023 die Ergebnisse einer [Kontrolle von 399 Onlineshops](https://ec.europa.eu/commission/presscorner/detail/de/ip_23_418) veröffentlicht: **148** enthielten mindestens ein Dark Pattern. Die Kontrolle zielte auf drei Praktiken: **42** Websites verwendeten falsche Countdowns, **54** lenkten die Verbraucherinnen und Verbraucher durch die visuelle Darstellung oder die Formulierung zu bestimmten Entscheidungen, und **70** verbargen wichtige Informationen oder machten sie weniger sichtbar. Falsche Countdowns sind genau das vierte Beispiel des RGESN: Die Praxis ist verbreitet genug, um eine ausdrückliche Kontrolle zu rechtfertigen, selbst bei einem Dienst, der nichts von einem Onlineshop hat.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Kriterium 4.14 ist das allgemeinste Kriterium des RGESN zur Bindung von Aufmerksamkeit. Mehrere andere Kriterien behandeln besondere Formen davon:

- [Kriterium 4.1](../4-1_lecture-automatique/) (Autoplay), das das GR491 ausdrücklich zu den Dark Patterns zählt („{{< lang en >}}Binge watching{{< /lang >}}“);
- [Kriterium 4.2](../4-2_defilement-infini/) (Endlos-Scrollen);
- [Kriterium 4.3](../4-3_parcours-navigation/) (Nutzungswege). Dort ist ein optimierter Weg das Ziel, während der „labyrinthische“ Weg aus 4.14 dessen absichtliche Verkehrung ist;
- [Kriterium 4.4](../4-4_activation-service-tiers/) (Aktivierung von Drittanbieterdiensten), dessen Prinzip der vorherigen Einwilligung das genaue Gegenteil des vorangekreuzten Kästchens ist;
- [Kriterium 4.13](../4-13_notifications/) (Benachrichtigungen): Eine Benachrichtigung, die die Nutzenden zum Beispiel durch falsche Dringlichkeit zurückholen soll, fällt unter beide Kriterien zugleich.

Ein Dienst, der diese speziellen Kriterien erfüllt, kann trotzdem Dark Patterns enthalten, etwa ein vorangekreuztes Kästchen oder einen falschen Countdown. Das rechtfertigt ein allgemeines Kriterium.

{{% /tab %}}
{{< /tabs >}}
