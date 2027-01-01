---
weight: 700
title: "9.7 - Sparsame Inferenzstrategie"
description: "Kriterium 9.7 des RGESN: das kleinste Modell wählen, das genügt, die Länge der Antworten, den gesendeten Kontext und die Zahl der Anfragen begrenzen, identische Antworten wiederverwenden, die Inferenz dort hosten, wo der Strom CO2-arm ist, und die Energie jeder Antwort schätzen."
icon: "query_stats"
date: "2026-12-26T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
source_lastmod: "2026-12-12"
draft: false
toc: true
---

---

## Verwendet der digitale Dienst eine Inferenzstrategie, die im Hinblick auf den Ressourcenverbrauch und die Zielgruppen optimiert ist?

Amtlicher Text: RGESN Version 2024 (v2), aktualisiert am 24. September 2024. Nicht amtliche Übersetzung des [französischen Textes](https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.7/)
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Themenbereich** | Algorithmik |
| **Kriterium** | 9.7 |
| **Phase** | Konzeption |
| **Priorität** | Vorrangig |
| **Schwierigkeit** | Gering |
| **Anwendbarkeit** | Nicht anwendbar, wenn der digitale Dienst keine Inferenzphase umfasst |
| **Betroffene Rollen** | Projektleitung, Data Science, Entwicklung |
| **Permalink (auf Französisch)** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.7/ |
{{< /table >}}

---

### RGESN-Merkblatt

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Ziel" id="Objectif" %}}

Den Umweltfußabdruck der im Bereich der künstlichen Intelligenz verwendeten algorithmischen Modelle verringern, indem der Ressourcenbedarf ihrer Inferenzphase optimiert wird. Dieses Kriterium ist für generative künstliche Intelligenz (KI) besonders wichtig. Während lange die Trainingsphase als die energieintensivste galt, erhöht die Entwicklung der generativen KI tendenziell den Anteil der Inferenzphase am Energieverbrauch, bedingt durch die Zahl der Nutzeranfragen bei Diensten, die von der breiten Öffentlichkeit massenhaft genutzt werden. Die Optimierung der Inferenzphase ist nötig, um zu sparsameren KI-Modellen zu gelangen.

{{% /tab %}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Eine Inferenzstrategie festlegen, die den Ressourcenbedarf minimiert und strikt den Bedarf der Zielgruppen deckt. Indikatoren einführen, um den für die Inferenzphase nötigen Energieverbrauch und Bedarf an Rechenressourcen zu verfolgen. Diese Metriken sind im Verhältnis zur Zufriedenheit der Nutzenden auszuwerten. Ziele zur Minimierung des Ressourcenverbrauchs festlegen und dabei das Verhältnis zwischen verbrauchten Ressourcen und Zufriedenheit der Nutzenden berücksichtigen. Sicherstellen, dass die Inferenzphase es ermöglicht, die Zahl der Nutzeranfragen zu optimieren.

Effiziente CPUs, GPUs oder TPUs verwenden, deren geografischer Standort zu ihren Aktivitäten passt und den Umweltfußabdruck minimiert (insbesondere in einem Land mit möglichst niedriger CO2-Intensität).

{{% /tab %}}
{{% tab tabName="Prüfung oder Kontrolle" id="Moyen de test ou de contrôle" %}}

Die Inferenzstrategie des Dienstes ist an die Zielgruppen angepasst und minimiert die für seinen Betrieb nötigen Ressourcen und die unnötigen Anfragen. Indikatoren zur Verfolgung des Ressourcenverbrauchs und der Zufriedenheit der Nutzenden sind eingeführt, um die Inferenzphase anzupassen, mit dem Ziel eines sparsamen Modells als Grundlage des Dienstes.

Das Kriterium ist erfüllt, wenn der digitale Dienst in seiner Ökodesign-Erklärung nachweist, dass in seiner Inferenzphase Grundsätze des Ökodesigns umgesetzt sind, die an die Bedürfnisse der Nutzenden angepasst sind.

{{% /tab %}}
{{< /tabs >}}

---

### Ergänzung für die praktische Umsetzung dieser Empfehlung

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Umsetzung" id="Mise en œuvre" %}}

Betroffene Rollen: Entwicklung, Data Science

**1. Das kleinste Modell wählen, das das Zufriedenheitsniveau** aus [Kriterium 9.1](../9-1_necessite-entrainement/) **erreicht**, indem mehrere Größen an echten Fragen des Dienstes verglichen werden. Bei einer Aufgabe zur Klassifizierung oder Extraktion zuerst ein spezialisiertes Modell ausprobieren ([Kriterium 9.2](../9-2_methode-apprentissage/)). Für eine erste Auswahl vergleicht der [AI Energy Score](https://huggingface.github.io/AIEnergyScore/) von Hugging Face Aufgabe für Aufgabe die gemessene Energie zahlreicher Modelle auf derselben Grafikkarte, mit einer Note von einem bis fünf Sternen; über die Qualität der Antworten sagt er nichts.

**2. Die Länge der Antworten und des gesendeten Kontexts begrenzen**: eine an den Bedarf angepasste Obergrenze für Token (`max_tokens` in den meisten APIs) und eine Vorgabe zur Kürze in den Anweisungen des Modells. Als Eingabe nur die nützlichen Passagen eines Dokuments senden statt des ganzen Dokuments. Bei einem langen Gespräch den Verlauf zusammenfassen oder kürzen, statt ihn bei jeder Frage vollständig erneut zu senden (siehe den Tab [„Größenordnungen“](#complement-ordres-de-grandeur)).

**3. Das Modell nur auf eine Aktion der Nutzenden hin aufrufen**, nie bei jedem Tastendruck ([Kriterium 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/)).

**4. Antworten auf identische Fragen wiederverwenden**, mit einem zeitlich begrenzten Cache ([Kriterium 7.1](../../backend/7-1_cache-serveur/)), wie es compar:IA tut (siehe die [„Praxisbeispiele“](#plus-loin-retours-dexperience)).

**5. Kontingente festlegen**, pro Person oder pro Adresse, um automatisierte Nutzungen auszuschließen.

**6. Die Inferenz in Frankreich hosten** oder in einem anderen Land mit CO2-armem Strom ([Kriterium 8.6](../../hebergement/8-6_localisation/)), möglichst mit komprimierten Modellen ([Kriterium 9.6](../9-6_compression-modeles/)).

**7. Die Energie jeder Antwort schätzen**, anhand der Token, die der Dienst bereits protokolliert. Mit EcoLogits:

```python
from ecologits.estimations import text_impacts

impacts = text_impacts("mistralai/mistral-small-latest",
                       input_tokens=1200, output_tokens=400,
                       datacenter_location="FRA", request_latency=5.0)
print(impacts.energy.value, impacts.gwp.value)   # kWh, kg CO2e
```

Getestet am 16. Dezember 2026 mit EcoLogits 0.12.0, das die alte Funktion `llm_impacts` ersetzt: 0,099 Wh und 0,007 g CO2e für diese Antwort. Bei einem Modell, dessen Architektur nicht veröffentlicht ist, gibt EcoLogits eine Spanne zurück. Die Funktion verlangt die Zahl der gelesenen Token, berücksichtigt sie aber noch nicht: Sie zu protokollieren, ermöglicht es bereits, die Größe des gesendeten Kontexts zu verfolgen.

**8. Die Energie ins Verhältnis zur Zufriedenheit setzen**, wie es das RGESN verlangt: zum Beispiel die Energie pro Antwort, die die Nutzenden als nützlich beurteilen, statt pro Anfrage.

**9. In der Ökodesign-Erklärung dokumentieren**: Modell und Größe, Ort des Hostings, Obergrenze für Token, Cache, Kontingente und geschätzte Energie pro Antwort mit der verwendeten Methode.

{{% /tab %}}

{{% tab tabName="Größenordnungen" id="Ordres de grandeur" %}}

Betroffene Rollen: Projektleitung, Entwicklung

Schätzungen nach der Methode [EcoLogits](https://ecologits.ai/latest/) (Version 0.12.0), die compar:IA verwendet, neu berechnet am 16. Dezember 2026. Die Annahmen sind die der Methode: Grafikkarten mit 80 GB, 64 parallel verarbeitete Anfragen, Parameter mit 16 Bit. Der angesetzte PUE beträgt 1,2.

| Größe des Modells | Karten | Antwort von 100 Token | Antwort von 400 Token |
|---|---:|---:|---:|
| 8 Milliarden Parameter | 1 | 0,009 Wh | 0,036 Wh |
| 24 Milliarden | 1 | 0,011 Wh | 0,043 Wh |
| 70 Milliarden | 4 | 0,066 Wh | 0,26 Wh |
| 123 Milliarden | 4 | 0,091 Wh | 0,37 Wh |

Daraus ergeben sich drei Hebel:

- **die Länge der Antwort**: Die Energie ist proportional zur Zahl der erzeugten Token, viermal so viel für eine viermal so lange Antwort;
- **die Größe des Modells**: Ein Modell mit 70 Milliarden Parametern verbraucht etwa siebenmal so viel wie ein Modell mit 8 Milliarden, denn es belegt vier Karten statt einer;
- **der Ort**: Beim Modell mit 123 Milliarden und 400 Token betragen die Emissionen durch Strom 0,015 g in Frankreich, gegenüber 0,12 g in Deutschland und 0,14 g in den USA. In Frankreich wiegt die Herstellung der Karten (0,032 g) schwerer als der Strom. Weltweit schreibt die [Association Green IT](https://greenit.eco/wp-content/uploads/2026/10/29092026-rapport-etude-2026-impacts-environnementaux-intelligence-artificielle-dans-le-monde-association-green-it-compressedpdf.pdf) (2026) 92 % der Auswirkungen der KI im Jahr 2025 dem Strom und 7 % der Herstellung zu, unter der Annahme, dass 56 % der KI-Rechenzentren in den USA und 16 % in China stehen: Der Ort des Hostings entscheidet, welcher der beiden Anteile überwiegt.

Diese Werte sind Größenordnungen, um Entscheidungen zu vergleichen, keine Messungen.

**EcoLogits zählt nur die erzeugten Token.** Seine [Methode](https://ecologits.ai/latest/methodology/llm_inference/) berechnet die Energie aus der Zahl der erzeugten Token und der Größe des Modells. Die gelesenen Token gehen nicht ein: Anweisungen, angehängte Dokumente, Gesprächsverlauf. Dabei verbrauchen sie Energie. An einem Modell mit 30 Milliarden Parametern messen [Caravaca et al.](https://arxiv.org/abs/2511.05597) (2025):

| Gelesene Token | Erzeugte Token | Gemessene Energie |
|---:|---:|---:|
| 100 | 100 | 0,0137 Wh |
| 900 | 100 | 0,08 Wh |
| 100 | 900 | 0,3 Wh |

Ein gelesener Token kostet also etwa ein Viertel eines erzeugten Tokens. Ein Dienst kann aber für jeden erzeugten Token Hunderte davon senden. Das Beratungsunternehmen Nuageo hat EcoLogits auf seine eigene tägliche Nutzung eines Assistenten mit generativer KI angewandt: Es stellte [189 gelesene Token pro erzeugtem Token](https://nuageo.fr/2026/11/mesurer-limpact-de-lia-generative-avec-les-donnees-quon-a/) (auf Französisch) fest, davon 95 % aus dem Cache des Anbieters erneut gelesen. Ein langer Kontext kostet auch durch den Speicher, den er auf der Grafikkarte belegt: Er verringert die Zahl der parallel verarbeiteten Anfragen, was laut derselben Studie jede einzelne verteuert. Bei einem Dienst, der lange Kontexte sendet, ist die Schätzung von EcoLogits also eine Untergrenze. Die Ökobilanz von Mistral AI zu einem Modell mit 123 Milliarden Parametern veröffentlicht übrigens vierundzwanzigmal so hohe Emissionen für eine Antwort von 400 Token, teilweise wegen des Standorts der genutzten Rechenzentren (Tab [„Mistral AI“](#sources-mistral-ai)).

{{% /tab %}}

{{% tab tabName="Nutzende informieren" id="Informer l'utilisateur" %}}

Betroffene Rollen: Projektleitung, Entwicklung

9.7 betrifft auch die Zahl der Anfragen, und einen Teil davon bestimmen die Nutzenden. Wie compar:IA eine Größenordnung der Energie jeder Antwort anzuzeigen, hilft dabei, ein kleineres Modell oder eine genauere Frage zu wählen. [Kriterium 4.12](../../ux-ui/4-12_impacts-fonctionnalites/) verlangt, die Nutzenden über Funktionen mit hohen Auswirkungen zu informieren; eine lange Generierung durch ein großes Modell ist eine davon.

{{% /tab %}}
{{< /tabs >}}

---

### Was andere Quellen dazu sagen

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Betroffene Rollen: Entwicklung, Projektleitung

Das [RIA](https://ria.greenit.fr/) des Collectif GreenIT, ein Referenzrahmen mit guten Praktiken für die Nutzung generativer KI, deckt die meisten Schritte aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre) ab. Alle hier genannten Blätter sind auf Französisch:

| Schritt | RIA-Blätter |
|---|---|
| 1. Kleinstes Modell | [0003](https://ria.greenit.fr/fr/fiches/RIA_0003-choisir-le-modele-le-plus-leger): das leichteste Modell, das den Bedarf deckt, durch Vergleich gewählt |
| 2. Länge der Antworten | [0009 „Die Länge der Antworten minimieren“](https://ria.greenit.fr/fr/fiches/RIA_0009-minimiser-la-taille-des-reponses) |
| 3. Aufruf auf eine Aktion der Nutzenden hin | [0014](https://ria.greenit.fr/fr/fiches/RIA_0014-optimiser-par-defaut-le-nombre-d-appels-et-le-modele.) und [0015](https://ria.greenit.fr/fr/fiches/RIA_0015-permettre-a-l%27utilisateur-d%27eviter-les-appels-a-l-ia.): ein von den Nutzenden ausgelöster Aufruf, über eine Schaltfläche, die den Einsatz von KI ankündigt |
| 4. Cache der Antworten | [0008](https://ria.greenit.fr/fr/fiches/RIA_0008-mettre-en-cache-les-resultats-des-requetes), das die Schwierigkeit benennt: den Schlüssel des Caches in einer Frage in natürlicher Sprache zu finden |
| 5. Kontingente | [0017](https://ria.greenit.fr/fr/fiches/RIA_0017-mettre-en-place-un-mecanisme-de-quota): zum Beispiel 420 Aufrufe pro Tag für ein Werkzeug, das höchstens einmal pro Minute befragt wird |
| 6. Hosting | [0004](https://ria.greenit.fr/fr/fiches/RIA_0004-choisir-un-modele-heberge-ou-le-kwh-a-un-impact-minimal), [0005](https://ria.greenit.fr/fr/fiches/RIA_0005-choisir-centre-de-donnees-avec-une-bonne-performance-environnementale) und [0006](https://ria.greenit.fr/fr/fiches/RIA_0006-choisir-un-hebergeur-avec-des-engagements-ambitieux): Strom, PUE und WUE, Verpflichtungen des Hosting-Anbieters |
| 7. Die Energie schätzen | [0016](https://ria.greenit.fr/fr/fiches/RIA_0016-reporter-les-impacts-environnementaux-generes-par-l-ia): nach jedem Aufruf eine Schätzung seiner Auswirkungen anzeigen |

Es fügt vier Hebel hinzu:

- [0007](https://ria.greenit.fr/fr/fiches/RIA_0007-minimiser-le-nombre-de-requetes): das erwartete Ergebnis mit möglichst wenigen Anfragen erreichen, indem die Anweisungen sorgfältig formuliert werden; sein Validierungsprinzip legt höchstens 1,5 Anfragen im Durchschnitt pro Ergebnis fest;
- [0013](https://ria.greenit.fr/fr/fiches/RIA_0013-maximiser-le-prompt-caching), das Prompt-Caching: gemeinsame Anweisungen identisch und an derselben Stelle des Prompts wiederholen, damit der Anbieter sie im Cache behält;
- [0010](https://ria.greenit.fr/fr/fiches/RIA_0010-regrouper-les-taches-a-effectuer): mehrere Aufgaben in einer einzigen Anfrage bündeln, um den Preis eines weniger wirksamen Caches;
- [0011](https://ria.greenit.fr/fr/fiches/RIA_0011-eviter-de-generer-des-images) und [0012](https://ria.greenit.fr/fr/fiches/RIA_0012-eviter-de-generer-des-videos): vermeiden, Bilder und Videos zu erzeugen, die weit aufwendiger sind als Text.

Das RIA ordnet manche Blätter Webkriterien statt dem Themenbereich 9 zu: So verbindet es das Caching mit 6.2, dem Browser-Cache, obwohl es zu [Kriterium 7.1](../../backend/7-1_cache-serveur/) gehört.

{{% /tab %}}

{{% tab tabName="Stand der Technik" id="L'état de l'art" %}}

Betroffene Rollen: Projektleitung, Data Science

Die in [Kriterium 9.2](../9-2_methode-apprentissage/) zitierte Studie [„{{< lang en >}}Power Hungry Processing{{< /lang >}}“](https://arxiv.org/abs/2311.16863) (FAccT 2024) misst genau die Kosten der Inferenz, für 1000 Anfragen. Ein generatives Mehrzweckmodell kostet dort um Größenordnungen mehr als ein für dieselbe Aufgabe spezialisiertes Modell.

{{% /tab %}}

{{% tab tabName="Mistral AI" %}}

Betroffene Rollen: Projektleitung, Data Science

Die von Mistral AI am 22. Juli 2025 veröffentlichte [Ökobilanz](https://mistral.ai/news/our-contribution-to-a-global-environmental-standard-for-ai/), die [Kriterium 9.3](../9-3_quantite-entrainement/#sources-afnor-spec-2314) für den gesamten Lebenszyklus vorstellt, nennt auch die marginalen Auswirkungen der Inferenz: für eine Antwort von 400 Token seines Assistenten Le Chat 1,14 g CO2e, 45 ml Wasser und 0,16 mg Sb-Äquivalente. Diese Zahlen umfassen die Herstellung der Server, nicht aber das Training.

Die Studie betrifft Mistral Large 2, ein Modell mit 123 Milliarden Parametern. Für ein Modell dieser Größe, das in Frankreich gehostet wird, schätzt EcoLogits 0,047 g CO2e für dieselbe Antwort, Herstellung eingeschlossen (Tab [„Größenordnungen“](#complement-ordres-de-grandeur)): nur ein Vierundzwanzigstel davon. Die beiden Zahlen lassen sich nicht eins zu eins vergleichen: Mistral AI geht von den Rechenzentren aus, die es nutzt und deren Prozessoren „oft in Regionen stehen, in denen der Strom sehr CO2-intensiv ist“. Der Abstand erinnert jedoch daran, dass die Schätzung von EcoLogits niedrig ist.

Die Studie bestätigt auch Schritt 1 aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre): „Ein zehnmal so großes Modell verursacht Auswirkungen, die um eine Größenordnung über denen eines kleineren Modells liegen, und das bei gleicher Menge erzeugter Token“.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Betroffene Rollen: Projektleitung, Data Science

Die [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) des W3C (Fassung vom 14. Dezember 2026) verlangen im Blatt [**„{{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}}“**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies): „{{< lang en >}}Optimize models and deployment processes for efficiency{{< /lang >}}“. Bei von Dritten bereitgestellten Modellen akzeptieren sie „{{< lang en >}}credible estimates{{< /lang >}}“, wenn direkte Daten fehlen.

{{% /tab %}}
{{< /tabs >}}

---

### Weiterführendes

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Praxisbeispiele" id="Retours d'expérience" %}}

Am 16. Dezember 2026 wurden der [Quellcode](https://github.com/betagouv/ComparIA) von compar:IA eingesehen und die Erklärungen erneut gelesen.

| Website | Erklärung |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) (auf Französisch) | Nicht anwendbar |
| [Kunstmuseum Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (auf Französisch) | Nicht anwendbar |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (auf Französisch) | Nicht anwendbar |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) (auf Französisch) | Themenbereich „Maschinelles Lernen“ zu 100 % (Selbstdiagnose vom Dezember 2025) |

DiaLog, das Kunstmuseum Nantes und FACE verwenden kein Modell.

**compar:IA**, ein Dienst des französischen Kulturministeriums, lässt zwei Konversationsmodelle vergleichen und zeigt die mit EcoLogits geschätzte Energie jeder Antwort an. Seine [Ökodesign-Erklärung](https://arene.comparia.beta.gouv.fr/eco-design) (auf Französisch) vom 26. August 2026 und sein Code zeigen mehrere Hebel aus dem Tab [„Umsetzung“](#complement-mise-en-oeuvre):

| Hebel | Bei compar:IA |
|---|---|
| Mehrere Modellgrößen | „die Vorstellung von Modellen unterschiedlicher Größe und Eigenschaften“ |
| Cache identischer Antworten | Für die erste Frage eines Gesprächs: bis zu 5 gespeicherte Antworten pro Paar aus Modell und Frage, in jedem zweiten Fall ausgeliefert, um Abwechslung zu bewahren, bis 48 Stunden nach der letzten Anfrage. Der Cache ist im Code standardmäßig deaktiviert und wird über die Konfiguration aktiviert |
| Kontingente | Im Code standardmäßig 20 Gespräche pro Stunde und Adresse, davon höchstens 5 mit demselben Modellpaar. Jede Sitzung hat außerdem ein Budget von 100 000 Zeichen für die aufwendigsten Modelle und von insgesamt 500 000, das zwei Stunden nach der letzten Nachricht zurückgesetzt wird. Dieselbe lange Nachricht (ab 500 Zeichen) kann nur 30-mal pro Stunde gesendet werden, über alle Nutzenden hinweg, was automatisierte Sendungen bremst |
| Länge der Antworten | Obergrenze von 16 384 Token pro Antwort |
| Information der Nutzenden | Geschätzte Energie und Emissionen, vorgestellt als „Größenordnung, keine direkte Messung“ |

Die Obergrenze von 16 384 Token ist hoch, entspricht aber der Nutzung: die vollständigen Antworten der Modelle zu vergleichen. Ein Dienst, der eine genaue Frage beantwortet, kann viel niedriger ansetzen.

Beim Cache weicht der Code von der Erklärung ab, die ihn als „vorübergehend“ bezeichnet und vorsieht, seine Wirksamkeit „ohne unbegrenzte Verlängerung“ zu messen. Jede Anfrage startet die 48 Stunden neu, und das ist gewollt: „{{< lang en >}}popular prompts stay cached as long as they're asked{{< /lang >}}“, erläutert ein Kommentar im Code. Eine oft gestellte Frage kann also unbegrenzt im Cache bleiben. Eine ab dem ersten Speichern gezählte Höchstdauer, die Anfragen nicht neu starten, würde die Zusage einhalten.

Die Erklärung räumt auch ihre Grenzen ein: Hardware und Rechenzentrum jedes Anbieters sind nicht bekannt, und das Routing über Dienstleister verfälscht die Schätzung. Ihr Verbesserungsplan sieht „die Verfolgung der Länge der Fragen und Antworten“ und „die Dokumentation der tatsächlich genutzten Anbieter, Regionen und Modelle“ vor.

{{% /tab %}}

{{% tab tabName="Verwandte Kriterien" id="Critère associé" %}}

Betroffene Rollen: Entwicklung, Data Science

- [Kriterium 9.1](../9-1_necessite-entrainement/) (Notwendigkeit): Die Frage nach dem Bedarf gilt auch für die Inferenz;
- [Kriterium 9.6](../9-6_compression-modeles/) (Komprimierung): Ein komprimiertes Modell belegt weniger Karten;
- [Kriterium 7.1](../../backend/7-1_cache-serveur/) (Server-Cache): Eine wiederverwendete Antwort kostet fast nichts;
- [Kriterium 4.9](../../ux-ui/4-9_requetes-saisie-utilisateur/) (Anfragen bei der Eingabe): kein Aufruf des Modells bei jedem Tastendruck;
- [Kriterium 8.6](../../hebergement/8-6_localisation/) (Standort): Der Ort der Inferenz bestimmt die CO2-Intensität des Stroms.

{{% /tab %}}
{{< /tabs >}}
