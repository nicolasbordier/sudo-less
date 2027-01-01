---
weight: 1500
title: "4.15 - Kontrolle der Nutzung und sparsamer Modus"
description: "Kriterium 4.15 des RGESN: die Nutzenden über den ökologischen Fußabdruck ihrer Nutzung informieren und ihnen einen dokumentierten und gemessenen sparsamen Anzeige- und Nutzungsmodus anbieten."
icon: "tune"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-13"
draft: false
toc: true
---

---

## Bietet der digitale Dienst den Nutzenden ein Mittel zur Kontrolle ihrer Nutzung, um die damit verbundenen Umweltauswirkungen zu verfolgen und zu verringern?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.15/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Nutzererlebnis und Benutzeroberfläche (UX/UI) |
| **Kriterium** | 4.15 |
| **Phase** | Konzeption |
| **Priorität** | Empfohlen |
| **Schwierigkeit** | Mittel |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Mensch-Maschine-Schnittstelle (HMI) umfasst |
| **Betroffene Rollen** | UX/UI-Design, Entwicklung, Leitung CSR/digitale Nachhaltigkeit |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.15/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Ziel ist es, die Umweltauswirkungen zu begrenzen, indem den Nutzenden die Möglichkeit gegeben wird, die Umweltauswirkungen ihrer Nutzung selbst zu verringern.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Der digitale Dienst sollte die Nutzenden über ihre Nutzungsdauer und die mit der Nutzung des Dienstes verbundenen Umweltauswirkungen informieren. Diese Information muss, wie jede Umweltaussage, anerkannte Normen und Standards zur Quantifizierung und Berechnung von Auswirkungen verwenden (zum Beispiel die von der ADEME für digitale Dienste entwickelten „{{< lang en >}}Product Category Rules{{< /lang >}}“). Die Nutzenden sollten außerdem standardmäßig oder auf Wunsch „sparsame“ Anzeige- und Nutzungsmodi wählen können, mit denen sich die verwendeten Ressourcen und der Energieverbrauch verringern lassen.

Für Videodienste und -inhalte wird geraten, die [Empfehlung nach Artikel 26 des französischen Gesetzes vom 15. November 2021 zur Verringerung des ökologischen Fußabdrucks der Digitalisierung (Loi REEN)](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (auf Französisch) heranzuziehen, die die Arcom zusammen mit der Arcep und der ADEME veröffentlicht hat. Sie betrifft die Information der Verbraucherinnen und Verbraucher durch Fernsehdienste, audiovisuelle Mediendienste auf Abruf und Video-Sharing-Plattformen über den Energieverbrauch und die entsprechenden Treibhausgasemissionen des mit der Nutzung dieser Dienste verbundenen Datenverbrauchs.

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Das Kriterium ist erfüllt, wenn der digitale Dienst alle folgenden Bedingungen erfüllt:

- Der Dienst zeigt in seiner Oberfläche eine Information für die Nutzenden über den ökologischen Fußabdruck der Nutzung des Dienstes an.
- Der digitale Dienst bietet einen sparsamen Anzeige- und Nutzungsmodus an, standardmäßig oder nach Ermessen der Nutzenden aktivierbar, um den mit seiner Nutzung verbundenen ökologischen Fußabdruck zu verringern. Die Nutzenden können Informationen abrufen, die die Einstellungen dieses Modus „Energiesuffizienz“ und die damit verbundenen Umweltvorteile erläutern.
- Die eingeleiteten Maßnahmen in der Ökodesign-Erklärung dokumentieren, insbesondere die den Nutzenden gegebene Umweltinformation und die Einstellungen des Modus „Energiesuffizienz“, einschließlich der damit verbundenen Umweltvorteile.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, UX/UI-Design

Die [„Prüfung oder Kontrolle“](#rgesn-moyen-de-test-ou-de-controle) stellt drei kumulative Bedingungen: eine Information über den Fußabdruck der Nutzung, einen sparsamen Modus und deren Dokumentation.

**1. Festlegen, was der Sparmodus ändert**, und dann das übertragene Gewicht jeder Hauptseite in beiden Modi messen (Tab **Netzwerk**, Cache deaktiviert). Zum Beispiel für einen fiktiven Dienst:

| Element | Standardmodus | Sparmodus |
|---|---|---|
| Videos | 720p | 360p |
| Illustrationsbilder | angezeigt | auf Klick angezeigt |
| Animationen | aktiv | deaktiviert |
| Startseite | 1,8 MB | 0,4 MB |

**2. Eine Schaltfläche „Sparmodus“ anbieten**, mit einem Klick erreichbar, wie es die [Arcom](#sources-arcom-et-rcp-de-lademe) empfiehlt. Ihr Standardwert folgt den Einstellungen des Browsers, wenn es sie gibt:

```html
<button type="button" id="sparmodus" aria-pressed="false">Sparmodus</button>
<a href="/sparmodus">Was der Sparmodus ändert</a>

<video controls preload="none" poster="vortrag.jpg"
       data-src-sparsam="vortrag-360p.mp4"
       data-src-standard="vortrag-720p.mp4"></video>
```

```js
const schalter = document.querySelector('#sparmodus');
const browserEinstellung = navigator.connection?.saveData === true;

function anwenden(aktiv) {
  document.documentElement.classList.toggle('sparsam', aktiv);
  schalter.setAttribute('aria-pressed', String(aktiv));
  for (const video of document.querySelectorAll('video[data-src-sparsam]')) {
    video.src = aktiv ? video.dataset.srcSparsam : video.dataset.srcStandard;
  }
}

const auswahl = localStorage.getItem('sparmodus');
anwenden(auswahl === null ? browserEinstellung : auswahl === 'ja');

schalter.addEventListener('click', () => {
  const aktiv = !document.documentElement.classList.contains('sparsam');
  localStorage.setItem('sparmodus', aktiv ? 'ja' : 'nein');
  anwenden(aktiv);
});
```

```css
.sparsam *, .sparsam *::before, .sparsam *::after {
  animation: none !important;
  transition: none !important;
}
```

- **`aria-pressed`** teilt Screenreadern den Zustand des Schalters mit.
- **`localStorage`** bewahrt die Auswahl im Browser auf, ohne Konto, ohne Cookie und ohne Anfrage.
- **`navigator.connection?.saveData`** aktiviert den Sparmodus standardmäßig, wenn der Browser eine Einstellung zum Datensparen übermittelt (siehe den Tab [W3C](#sources-w3c-web-sustainability-guidelines)).
- **Videos**: Mit `preload="none"` wird vor der Wiedergabe nichts heruntergeladen, und der Sparmodus wählt die Quelle in 360p.

Ein `<img>`-Tag über eine CSS-Klasse auszublenden, verhindert sein Herunterladen nicht (siehe [Kriterium 6.5](../../frontend/6-5_chargement-ressources/)). Um Bilder erst auf Klick anzuzeigen, muss die sparsame Version serverseitig erzeugt werden oder die Bilder müssen auf Anforderung per JavaScript eingefügt werden, wie beim Low-tech Lab (siehe die [Praxisbeispiele](#plus-loin-retours-dexperience)).

**3. Über den Fußabdruck der Nutzung informieren**, und zwar auf der Seite „Was der Sparmodus ändert“, auf die der Link der Schaltfläche verweist: das Gewicht der Hauptseiten in beiden Modi und, falls sie in Energie oder CO2 umgerechnet werden, die verwendete anerkannte Methode (siehe den Tab [„Arcom und PCR der ADEME“](#sources-arcom-et-rcp-de-lademe)).

**4. In der Erklärung dokumentieren**: die gegebene Information, die Einstellungen des Sparmodus und die gemessenen Einsparungen, wie es die Prüfmethode verlangt. Zum Beispiel: „Sparmodus auf jeder Seite mit einem Klick aktivierbar, standardmäßig aktiviert, wenn der Browser Datensparen anfordert: Videos in 360p, Bilder und Animationen auf Klick. Startseite: 1,8 MB im Standardmodus, 0,4 MB im Sparmodus (Messung vom 13. Dezember 2026).“

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Kriterium 4.15 entspricht der [Empfehlung Nr. 6 des Themenbereichs UX/UI](https://gr491.isit-europe.org/en/?famille=uxui&num_reco=6) des [GR491](https://gr491.isit-europe.org/en/) (INR), „Den Nutzenden ermöglichen, ihre Auswirkungen zu verringern“. Ihr [wichtigstes Kriterium](https://gr491.isit-europe.org/en/crit.php?id=6-uxui-users-equipement-is-increasingly-more-efficient-and-c6f928) bringt zwei Präzisierungen:

- „Wird den Nutzenden schon bei der ersten Verwendung über eine Installations- und/oder Onboarding-Phase ein ‚reduzierter‘, Offline- oder weniger energieintensiver Oberflächenmodus des Dienstes nahegelegt?“ Der sparsame Modus kann also schon beim ersten Besuch angeboten werden, statt in den Einstellungen versteckt zu sein;
- „Haben die Nutzenden einen einfachen und klar erkennbaren Zugang, um die Qualität der Medien zu steuern?“

Es ergänzt ein soziales Argument: Dienste, die neuere Endgeräte ausreizen, verstärken „die digitale Kluft“. Ein sparsamer Modus nützt auch denen, die sich solche Geräte nicht leisten können.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Betroffene Rollen: UX/UI-Design, Entwicklung

Die Ressource [**„RGESN: was Designer tun müssen“**](https://designersethiques.org/en/topics/eco-design/the-rgesn-and-what-designers-should-try-to-do) der Designers Éthiques nennt drei Beispiele für einen sparsamen Modus: „geringere Auflösung der Videos, Anzeige der Bilder auf Klick, seltenere Aktualisierung des Posteingangs …“. Das letzte zeigt, dass ein sparsamer Modus auch den Austausch mit dem Server verringern kann, ohne etwas Sichtbares zu ändern.

Der Abschnitt [**7.10 Standardoptionen**](https://designersethiques.org/en/topics/eco-design/eco-design-guide-for-digital-services/7-designing-and-developing/7-10-default-options) ihres Leitfadens erklärt, warum der Standardwert zählt: Es sind die Optionen, die „am häufigsten verwendet werden und daher die größten Auswirkungen haben“. Auf Unsplash bietet der Schnell-Download nur die Originalgröße an, obwohl die Größe „Small“ „etwa 20-mal leichter“ ist, bei fast 100 Millionen Downloads pro Monat. Ein standardmäßig aktivierter sparsamer Modus wirkt also deutlich stärker als einer, den man selbst aktivieren muss; das RGESN lässt beides zu.

{{% /tab %}}

{{% tab tabName="Arcom und PCR der ADEME" id="Arcom et RCP de l'ADEME" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit, UX/UI-Design

**Die Empfehlung der Arcom.** Das RGESN verweist auf die [Empfehlung der Arcom](https://www.arcom.fr/se-documenter/espace-juridique/textes-juridiques/recommandation-de-larcom-sur-larticle-26-de-la-loi-visant-reduire-lempreinte-environnementale-du-numerique-loi-reen) (französische Regulierungsbehörde für audiovisuelle und digitale Kommunikation) vom 26. Juli 2023 (Loi REEN, auf Französisch). Sie richtet sich an Videodienste und beschreibt eine übertragbare Lösung:

- eine **eigene Rubrik** zu den Umweltauswirkungen, „leicht zugänglich“ und beim Zugang zum Dienst angezeigt;
- eine Funktion **„Energiesuffizienz“**, erreichbar „mit einem oder zwei ‚Klicks‘“, die „automatisch sämtliche umweltfreundlichsten Einstellungen“ anwendet;
- „das standardmäßige Angebot […] einer energiesparsamen Bildqualität“.

Sie gibt damit Anhaltspunkte, die das RGESN nicht beziffert: **ein oder zwei Klicks** und **alle** sparsamen Einstellungen auf einmal.

**Die PCR der ADEME.** Um eine Umweltinformation anzuzeigen, verlangt das RGESN eine anerkannte Methode, etwa die [Produktkategorieregeln (PCR) für einen digitalen Dienst](https://librairie.ademe.fr/societe-et-politiques-publiques/9418-methodologie-d-evaluation-environnementale-basee-sur-l-analyse-du-cycle-de-vie-acv-pour-un-service-numerique.html) der ADEME (Version 2, Juni 2026, auf Französisch). Der Tab „Vergleichswerte“ von [Kriterium 4.12](../4-12_impacts-fonctionnalites/#complement-equivalences-sources-et-methodologie) zeigt, warum eine Information ohne anerkannte Methode in die Irre führen kann.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Entwicklung

Das Blatt [**„{{< lang en >}}Use media queries that support sustainability goals{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#use-media-queries-that-support-sustainability-goals) der [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) schlägt vor, die im System oder Browser **bereits** geäußerten Einstellungen zu beachten. Ihre Unterstützung ist sehr ungleich:

- **`prefers-reduced-motion`** wird überall unterstützt. Als Einstellung der Barrierefreiheit beseitigt sie auch rechenintensive Animationen;
- **`prefers-reduced-data`** wird laut [MDN](https://developer.mozilla.org/de/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-data) von keinem Browser unterstützt, und der Header **`Save-Data`** ist weiterhin [experimentell](https://developer.mozilla.org/de/docs/Web/HTTP/Reference/Headers/Save-Data).

Der Dienst muss also eine eigene Einstellung anbieten, deren Standardwert diese Angaben festlegen können.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, Erklärung vom 23. April 2025, auf Französisch) führt dieses Kriterium als **„Nicht erfüllt“** und begründet es: „Für diesen Dienst wäre es nicht sinnvoll, für mehr Verwirrung zu sorgen und Funktionen zu ergänzen, um eine Auswirkung abzuschätzen, die in jedem Fall geringer wäre. […] Die Oberfläche ist so konzipiert, dass sie standardmäßig sparsam ist.“ Bei einem bereits leichten Dienst fügt ein sparsamer Modus Code für einen geringen Gewinn hinzu. Was vor allem fehlt, ist die Umweltinformation in der Oberfläche und die Dokumentation der Einsparungen durch diese standardmäßige Sparsamkeit.

Auch [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (französische Ministerien für Raumordnung, Ökologie und Wohnungswesen, Erklärung vom 3. April 2025, auf Französisch) führt es als **„Nicht erfüllt“**: „Der digitale Dienst bietet weder eine Verfolgung noch ein Mittel zur Kontrolle, um seine Umweltauswirkungen zu verringern.“ Das [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, auf Französisch) führt es als **„In Prüfung“**: „Diese Funktion wird noch nicht angeboten.“

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (Vereinsmedium zu verantwortungsvoller Digitalisierung, auf Französisch) führen es als **„Erfüllt“** (Bewertung vom 28. Mai 2024): ein EcoIndex-Badge im Footer, eine Seite zum Ökodesign und eine Browsererweiterung, die dieses Badge auf jeder beliebigen Website anzeigt. Das Badge bewertet die aufgerufene Seite und schätzt ihren Fußabdruck: Es kann die erste Bedingung erfüllen. Aber die Prüfmethode stellt drei kumulative Bedingungen, und die Website bietet keinen sparsamen Modus an.

**Zwei Beispiele für einen sparsamen Modus**, untersucht am 20. Oktober 2026, veranschaulichen die beiden Optionen des Kriteriums, ohne Konformitätserklärungen zum RGESN zu sein:

- [Niji](https://www.niji.fr/en/) bietet einen **„Mode éco+“** an, den die Nutzenden mit einem Schalter unten auf jeder Seite aktivieren, mit einem Klick, wie es die Arcom empfiehlt. Die Fotos werden dort durch SVG-Illustrationen ersetzt und nicht heruntergeladen. Die Auswahl wird gespeichert, und der Schalter wird Screenreadern angekündigt (`role="switch"`). Der Modus ist standardmäßig deaktiviert: „Wir wollen nichts aufzwingen, sondern einfach die Frage nach dem Nutzen stellen“ ([„Unsere Website ist nach Ökodesign-Prinzipien gestaltet“](https://www.niji.fr/en/we/our-site-is-eco-designed));
- das [Low-tech Lab](https://lowtechlab.org/en/news-blog) **blendet Bilder auf seiner Nachrichtenseite standardmäßig aus**, mit einem erklärenden Hinweis und einem Schalter „Bilder anzeigen“. Die `<img>`-Tags enthalten nur ein transparentes Bild, die tatsächliche Adresse steht in `data-src`: Die Bilder werden erst auf Anforderung heruntergeladen. Die Einstellung wird allerdings nicht gespeichert.

Keiner der beiden veröffentlicht eine bezifferte Einsparung für seinen sparsamen Modus, obwohl die Prüfmethode sie verlangt. Das Gewicht der Seiten in beiden Modi zu messen, würde genügen.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Leitung CSR/digitale Nachhaltigkeit, UX/UI-Design

- [Kriterium 4.12](../4-12_impacts-fonctionnalites/) (Funktionen mit hohen Auswirkungen): 4.12 informiert **in dem Moment**, in dem eine aufwendige Funktion genutzt wird, 4.15 gibt eine **globale** Information und eine **dauerhafte** Einstellung für den gesamten Dienst;
- [Kriterium 1.5](../../strategie/1-5_objectifs-environnementaux/) (Umweltziele): Die Information über den Fußabdruck setzt voraus, dass der des Dienstes bewertet wurde;
- [Kriterium 4.1](../4-1_lecture-automatique/) (Autoplay), [Kriterium 4.7](../4-7_choix-sobre-format/) (sparsamstes Format) und [Kriterium 4.8](../4-8_polices-caracteres/) (Schriftarten): Ein sparsamer Modus kann Autoplay deaktivieren, leichte Formate bevorzugen oder auf heruntergeladene Schriften verzichten. Ein Dienst, der diese Kriterien bereits **standardmäßig** anwendet, hat weniger zu gewinnen: Das ist das Argument von DiaLog.

{{% /tab %}}
{{< /tabs >}}
