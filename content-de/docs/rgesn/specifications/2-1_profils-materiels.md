---
weight: 100
title: "2.1 - Hardwareprofile"
description: "Kriterium 2.1 des RGESN: warum und wie die von einem digitalen Dienst unterstützten Hardwareprofile festgelegt werden, mit Vorrang für die Kompatibilität mit alten Geräten."
icon: "devices"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-26"
draft: false
toc: true
---

---

## Hat der digitale Dienst die Liste der Hardwareprofile festgelegt, mit denen die Nutzenden darauf zugreifen können?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.1/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Spezifikationen |
| **Kriterium** | 2.1 |
| **Phase** | Exploration |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Auf alle Dienste anwendbar |
| **Betroffene Rollen** | IT-Leitung, Leitung CSR/digitale Nachhaltigkeit, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.1/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ein digitaler Dienst, der nur **technische Ressourcen der allerneuesten Generation** nutzt, kann die Nutzenden dazu bringen, **ihre Geräte zu erneuern**, um darauf zuzugreifen (**Obsoleszenz der Hardware**). Bestimmte Nutzungen können also durch die Endgeräte der Nutzenden eingeschränkt sein. Um eine größere Auswahl auch alter Geräte zu ermöglichen und die Erneuerung von Hardware zu begrenzen, ist es wichtig, **die Hardwareprofile zu kennen**, die die Nutzenden heute und morgen einsetzen können: Mindestbandbreite der Internetverbindung, Bildschirmgröße, Prozessorgeschwindigkeit, Arbeitsspeicher in GB, Touchscreen oder nicht, Smartphone, Tablet, Laptop, Desktop-Computer usw.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

**Das Profil der unterstützten Hardware festlegen** und dabei die Kompatibilität mit **möglichst alten** Geräten sicherstellen, um jede Obsoleszenz der Hardware zu vermeiden.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist **erfüllt**, wenn das Profil der vom Dienst unterstützten Hardware so festgelegt ist, dass **möglichst alte Geräte Vorrang haben**, und das Mindestprofil der Hardware **in der Ökodesign-Erklärung** des Dienstes **angegeben ist**.

Erfordern bestimmte Funktionen eine neuere Version, sind die **Mindestversionen** mit und ohne Unterstützung dieser Funktionen anzugeben.

Anzugeben sind auch die **etwaigen künftigen Änderungen** der Mindesthardware.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

**1. Die tatsächlichen Geräte der Zielgruppen erfassen**, die in [Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/) festgelegt sind. Die Quelle hängt vom Dienst ab:

- **interner Dienst**: Das von der IT-Abteilung geführte Inventar, zum Beispiel mit GLPI ([Kriterium 2.7](../2-7_maintenance-decommissionnement/#complement-cartographie-des-dependances)), liefert das genaue Modell des ältesten Arbeitsplatzes;
- **bestehender, öffentlich zugänglicher Dienst**: die Berichte des Werkzeugs zur Reichweitenmessung über zwölf Monate (Typ und Modell des Endgeräts, System, Browser, Auflösung), unter Berücksichtigung des Survivorship Bias, den der Tab [„Testwerkzeuge“ des Kriteriums 2.2](../2-2_anciens-terminaux/#complement-outils-de-test) beschreibt;
- **neuer Dienst**: die Interviews aus Kriterium 1.2 und das [Baromètre du numérique](#sources-arcep-barometre-du-numerique).

**2. Das Referenzgerät wählen**: das älteste, auf dem der Dienst garantiert laufen soll, nicht den Rechner des Teams. Sein Erscheinungsjahr notieren und daraus den Rest des Profils ableiten. Auf dem iPhone wird Safari zusammen mit iOS aktualisiert: Die letzte iOS-Version, die ein Modell erhält, bestimmt auch seine Browserversion.

**3. Das Profil aufschreiben**, für jede der Dimensionen, die das Ziel des Kriteriums nennt. Ein Beispiel für einen fiktiven Dienst:

| Dimension | Mindestprofil | Herkunft des Werts |
|---|---|---|
| Art des Endgeräts | Smartphone, Tablet, Computer; Touchscreen oder Maus | Zielgruppen aus Kriterium 1.2 |
| Alter | Endgeräte, die 2017 oder später erschienen sind | Erfassung aus Schritt 1 |
| System und Browser | Android 8, iOS 15, Windows 10 und ihre Browser | [Kriterium 2.4](../2-4_anciennes-versions-os/) |
| Prozessor und Speicher | die des Referenzgeräts, zum Beispiel 2 GB RAM | technisches Datenblatt des Endgeräts |
| Bildschirm | 320 CSS-px breit, die Breite aus [RGAA-Kriterium 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) (auf Französisch) | [Kriterium 2.5](../2-5_terminaux-affichage/) |
| Verbindung | Mindestbandbreite und Latenz | [Kriterium 2.3](../2-3_connexion-bas-debit/) |

**4. Das Referenzgerät beschaffen**, für die Tests des [Kriteriums 2.2](../2-2_anciens-terminaux/), dessen Tab [„Testwerkzeuge“](../2-2_anciens-terminaux/#complement-outils-de-test) zeigt, wo gebrauchte Geräte zu finden sind.

**5. Dokumentieren**, und zwar in der Ökodesign-Erklärung, wie es die Prüfmethode verlangt:

- das Mindestprofil;
- die Funktionen, die mehr verlangen, mit ihrer Mindestversion, zum Beispiel „die Videokonferenz verlangt Android 10“;
- die geplanten Änderungen: wann sich das Mindestprofil ändert und wie die Nutzenden davon erfahren.

Dieses Profil bei jedem Review nach [Kriterium 1.4](../../strategie/1-4_revue-ecoconception/) überprüfen, statt es mit den Updates der Abhängigkeiten schleichend steigen zu lassen.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: IT-Leitung, Leitung CSR/digitale Nachhaltigkeit

Kriterium 2.1 des RGESN entspricht der [Empfehlung Nr. 5 des Themenbereichs Spezifikationen](https://gr491.isit-europe.org/en/?famille=specifications&num_reco=5) des [GR491](https://gr491.isit-europe.org/en/) (INR): „Die Verfolgung des Projektlebenszyklus und der Leistungs- und Nutzenindikatoren verantwortungsvoller Digitalisierung vorbereiten“. Sie geht über die anfängliche Festlegung des Hardwareprofils hinaus:

- **Bestandsaufnahme**: Werden die aktuellen Geräte der Nutzenden bewertet?
- **Auswirkung der Updates**: Wird bewertet, wie sich Softwareupdates auf die Obsoleszenz der Hardware auswirken?
- **Angestrebte Lebensdauer**: Ist das Produkt auf eine bestimmte Lebensdauer ausgelegt?

{{% /tab %}}

{{% tab tabName="ARCEP - Baromètre du numérique" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit, Entwicklung

Um das Profil auf den tatsächlichen Gerätebestand statt auf die neuesten Modelle zu stützen, gibt das [Baromètre du numérique](https://www.arcep.fr/cartes-et-donnees/nos-publications-chiffrees/barometre-du-numerique/le-barometre-du-numerique-edition-2026.html) (Arcep, Arcom, CGE und ANCT, Umfrage des CRÉDOC unter 4145 Personen, Ausgabe Februar 2026, auf Französisch) Auskunft über die Ausstattung in Frankreich im Jahr 2025:

- 91 % der Personen ab 12 Jahren haben ein Smartphone, doch Personen ab 70 Jahren sind weiterhin am schlechtesten ausgestattet (73 %), ebenso wie Menschen im Ruhestand (79 %);
- 20 % der Bevölkerung haben ein gebrauchtes oder generalüberholtes Smartphone erworben, ein seit 2022 stabiler Anteil;
- 38 % haben in den letzten drei Jahren mindestens ein digitales Gerät reparieren lassen.

Ein Profil nach den Geräten des Projektteams schließt zuerst diese gebrauchten, reparierten oder lange genutzten Endgeräte aus.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen in [**„{{< lang en >}}Provide cross-platform compatibility support{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), die unterstützten Endgeräte, Systeme und Browser mit ihren Versionsbereichen zu dokumentieren („{{< lang en >}}Document supported devices, operating systems, and browsers, including version ranges{{< /lang >}}“) und diese Liste bei jeder neuen Version zu überprüfen. Das ist das Mindestprofil, das Kriterium 2.1 in der Ökodesign-Erklärung verlangt.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) veröffentlicht ein vollständiges Profil. Das Produkt, „für Fachkräfte an einem üblichen Büroarbeitsplatz bestimmt“, verlangt einen Prozessor mit 2 Kernen und 2 GHz, 4 GB Arbeitsspeicher und einen Bildschirm mit 1200 × 800, und die Erklärung stellt klar, dass „die Darstellung nicht für Smartphones geeignet ist“. Sie nennt auch die Mindestversionen der Browser, Firefox 109, Chromium 110 und Safari 14.1, getestet „entweder direkt oder per Emulation/Virtualisierung“. Dieses Profil widerspricht jedoch der Zeile 2.5 derselben Erklärung: Bei 1200 × 800 ragt die Komponente „Notes“ aus dem Fenster heraus und wird erst ab etwa 1760 Pixeln korrekt dargestellt (siehe die [„Praxisbeispiele“](../2-5_terminaux-affichage/#plus-loin-retours-dexperience) des Kriteriums 2.5). Ein Mindestprofil taugt nur, wenn es getestet wurde.

[SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (Ministerialbereich Ökologie, auf Französisch), ebenfalls eine Webanwendung, veröffentlicht ein mobiles Profil: „**Mobilgerät mit Android 6.0 oder höher (Mobilgeräte ab 2015)**“ und „**Mobilgerät mit iOS 10.3 oder höher (Geräte ab 2012)**“. Wer sowohl die Systemversion als auch das Gerätejahr angibt, kann das Testgerät für [Kriterium 2.2](../2-2_anciens-terminaux/) auswählen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: IT-Leitung, Entwicklung

- [Kriterium 1.2](../../strategie/1-2_cibles-utilisatrices/) (Zielgruppen): Die Hardwareprofile ergeben sich aus den Zielgruppen;
- [Kriterium 2.2](../2-2_anciens-terminaux/) (alte Endgeräte): Das älteste Profil bestimmt, was zu testen ist;
- [Kriterium 2.3](../2-3_connexion-bas-debit/) (langsame Verbindung): das Verbindungsprofil neben dem Hardwareprofil;
- [Kriterium 2.4](../2-4_anciennes-versions-os/) (alte OS- und Browserversionen): die Softwareversionen dieser Hardware;
- [Kriterium 2.5](../2-5_terminaux-affichage/) (Anzeigegeräte): die Bildschirmgrößen dieser Hardware.

{{% /tab %}}
{{< /tabs >}}
