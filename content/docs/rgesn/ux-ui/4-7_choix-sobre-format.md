---
weight: 700
title: "4.7 - Choix du format le plus sobre"
description: "Critère 4.7 du RGESN : pourquoi et comment choisir le format le plus sobre entre texte, image, audio ou vidéo selon les besoins utilisateurs."
icon: "compress"
date: "2026-07-16T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique opte-t-il pour les choix les plus sobres entre le texte, l'image, l'audio ou la vidéo, selon les besoins utilisateurs ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.7 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Faible |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Développeur, Designer, Responsable Qualité |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.7/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Réduire la taille des ressources utilisées, sachant qu'une vidéo, même encodée avec le procédé le plus efficace, pèse généralement beaucoup plus lourd qu'un texte contenant des images.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Mettre en question et documenter le besoin d'afficher un média (vidéo, animation ou enregistrement audio). Le cas échéant, choisir la solution la plus sobre possible tout en répondant au besoin de l'utilisateur. À titre indicatif, de façon générale : un texte pèse moins qu'une image, une image pèse moins qu'un audio et un audio pèse moins qu'une vidéo.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Évaluer la pertinence du choix d'affichage d'une vidéo, d'une animation ou d'un enregistrement audio.

Le critère est validé si le service n'utilise pas de contenu vidéo, audio ou animé, ou si le recours à la vidéo, à l'audio ou à l'animation a été décidé en optant pour le choix de la solution la plus sobre disponible, au regard des besoins et des fonctionnalités essentiels du service. Les choix effectués sont à justifier dans un document public (par exemple, dans la déclaration d'écoconception). La justification prendra en compte les besoins des cibles utilisatrices (voir le critère 1.2.) et à l'impact environnemental du contenu audiovisuel choisi.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Designer, Développeur, Responsable Qualité

Ce critère intervient une fois le média jugé utile au [critère 4.6](../4-6_contenu-porteur-information/#complement-mise-en-oeuvre).

**1. Partir du format le plus léger, et ne passer au suivant que si l'information se perd.** Pour chaque contenu, essayer dans l'ordre le texte, l'image, l'audio puis la vidéo, et s'arrêter au premier format qui transmet l'information aux cibles du [critère 1.2](../../strategie/1-2_cibles-utilisatrices/). Quelques repères :

| Information à transmettre | Format qui suffit le plus souvent | Ce qui justifie un format plus lourd |
|---|---|---|
| Une procédure dans un logiciel | texte et captures d'écran annotées | un geste continu : glisser, dessiner |
| Un geste physique (montage, réparation) | photos des étapes | le mouvement lui-même : vitesse, force, enchaînement |
| Une conférence, un entretien | transcription, puis audio seul | ce qui se voit porte le message : démonstration, langue des signes |
| Des données chiffrées | tableau HTML ou graphique SVG | — |

**2. Comparer les poids sur le contenu réel.** Par exemple, pour un tutoriel de deux minutes en six étapes, avec les réglages recommandés aux critères [5.4](../../contenus/5-4_compression-videos/) et [5.6](../../contenus/5-6_compression-audio/) :

| Format | Poids | Calcul |
|---|---|---|
| Vidéo 720p, débit plafonné à 1,5 Mbit/s, son Opus à 24 kbit/s ([critère 5.4](../../contenus/5-4_compression-videos/#complement-mise-en-oeuvre)) | jusqu'à 23 Mo | 1 524 kbit/s × 120 s ÷ 8 |
| Audio seul, Opus mono à 24 kbit/s ([critère 5.6](../../contenus/5-6_compression-audio/#complement-mise-en-oeuvre)) | 0,36 Mo | 24 kbit/s × 120 s ÷ 8 |
| Six captures d'écran 1280 × 720 en WebP | 0,23 à 0,32 Mo | 39 à 54 Ko par capture, mesurés |
| Texte de 300 mots | environ 2 Ko | environ 6 octets par mot |

Les captures ont été mesurées le 12 décembre 2026 sur trois pages publiques (service-public.gouv.fr, DiaLog et la page du critère 4.7 sur le site du RGESN) : de 100 à 216 Ko en PNG, de 39 à 54 Ko en WebP. Sur la page la plus textuelle, le WebP sans perte (39 Ko) était plus léger que le WebP avec perte en qualité 75 (45 Ko) : pour une capture d'interface, essayer les deux.

Le texte et les captures pèsent ensemble 70 à 100 fois moins que la vidéo à son débit maximal. Le plafond donne un maximum : mesurer aussi le fichier encodé, qui peut être nettement plus léger pour un enregistrement d'écran. L'audio seul pèse à peu près autant que les captures mais ne montre rien : il ne convient pas à ce contenu. Les ordres de grandeur de la fiche [RWEB 0030](#sources-rweb-greenit) vont dans le même sens.

**3. Afficher le format léger d'abord, et le format lourd à la demande.** Quand la vidéo reste utile à une partie des utilisateurs, mettre le texte et les images dans la page, et la vidéo en `preload="none"` avec son poids annoncé (code au [critère 4.12](../4-12_impacts-fonctionnalites/#complement-mise-en-oeuvre)). La transcription est de toute façon due au titre de l'accessibilité : le [critère RGAA 4.1](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.1) demande, si nécessaire, une transcription textuelle ou une audiodescription pour chaque média temporel préenregistré. Pour une animation courte, une vidéo sans son reste bien plus légère qu'un GIF (fiche [RWEB 0099](https://rweb.greenit.fr/fr/fiches/RWEB_0099-limiter-l-utilisation-des-gifs-animes), citée au [critère 4.1](../4-1_lecture-automatique/#sources-rweb-greenit)).

**4. Documenter dans la déclaration** les choix de format, ou dans un autre document public, comme le demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle), en tenant compte des besoins des cibles et du poids. Le `Responsable Qualité` peut inscrire ce tableau dans la charte éditoriale, avec une ligne à remplir avant chaque publication. Par exemple, pour un service fictif :

| Média | Besoin des cibles | Alternatives examinées | Format retenu |
|---|---|---|---|
| Tutoriel « Remplacer la batterie » | geste de déclipsage, cité comme difficile en entretien | photos des étapes : geste mal compris en test | vidéo 720p de 40 s sans son, 7,5 Mo au plus, avec photos et texte dans la page |
| Podcast mensuel | écoute en déplacement | transcription seule | audio Opus mono à 24 kbit/s, avec sa transcription |

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Le critère 4.7 rejoint la [recommandation n°3 de la famille Contenus](https://gr491.isit-europe.org/crit.php?id=3-contenus-les-informations-apportees-par-la-video-sont-e14597) du [GR491](https://gr491.isit-europe.org/) (INR) : « Est-ce que l'information portée par la vidéo peut être remplacée par une alternative (infographie…) ? ». Il ne traite que le passage de la vidéo à une alternative statique, là où le RGESN compare texte, image, audio et vidéo.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Développeur, Designer

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) a une correspondance directe et explicitement étiquetée « RGESN 4.7 » : la fiche [**RWEB 0030 — « Fournir une transcription textuelle aux contenus multimédias »**](https://rweb.greenit.fr/fr/fiches/RWEB_0030-fournir-une-alternative-textuelle-aux-contenus-multimedias), notée à **5/5** sur l'échelle d'impact environnemental. Elle chiffre l'écart entre les formats évoqué par le RGESN : une vidéo de 30 minutes pèse en moyenne **500 Mo**, un podcast équivalent **30 Mo**, et le texte correspondant **moins de 1 Mo** — un rapport de poids qui dépasse 500 entre la vidéo et le texte pour transmettre une information de nature comparable. La fiche ajoute un double bénéfice : accessibilité (les personnes sourdes accèdent au contenu, et les personnes malvoyantes aussi si la transcription décrit ce qui n'est que visible) et référencement (les moteurs de recherche indexent mieux le texte que l'audio ou la vidéo). Principe de validation : le nombre de fichiers multimédias sans transcription textuelle doit rester inférieur ou égal à 10 %.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Les Designers Éthiques ont publié une ressource dédiée, [**« RGESN, ce que doivent faire les designers »**](https://designersethiques.org/fr/thematiques/ecoconception/rgesn-ce-que-doivent-faire-les-designers), distincte de leur guide d'écoconception : une sélection des critères du RGESN qui concernent les designers, classés par phase de projet. Le passage consacré au critère 4.7 reprend le RGESN et ajoute un cas qu'il ne cite pas, l'animation plutôt que la vidéo : « Privilégier le texte ou l'image au lieu de l'animation, la vidéo ou le son lorsque cela est possible. Choisir la solution au besoin utilisateur la plus sobre possible (texte plutôt qu'image, animation plutôt que vidéo par exemple). »

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) n'ont pas de fiche dédiée au choix entre texte, image, audio et vidéo. La fiche [**« {{< lang en >}}Optimize media to reduce resource use{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use), que cite aussi le [critère 4.6](../4-6_contenu-porteur-information/), en couvre deux aspects :

- « {{< lang en >}}Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.{{< /lang >}} »
- « {{< lang en >}}Provide the option to disable data-intensive media or offer lower-bandwidth alternatives.{{< /lang >}} »

La seconde phrase correspond à l'étape 3 de l'onglet [« Mise en œuvre »](#complement-mise-en-oeuvre) : proposer le format léger d'abord, et le format lourd à la demande.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Validé »** : « Les contenus apportés par le service numérique sont essentiellement textuels, et via des pièces jointes bureautique de taille modérée à moyenne. » La justification décrit le format retenu, mais pas les besoins des cibles qui le justifient.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) le valident en décrivant plusieurs choix (évaluation du 20 février 2025) : le texte est prioritaire ; les infographies sont développées en HTML et CSS, ou à défaut en SVG ; un composant remplace les captures d'écran de ChatGPT, « afin d'avoir un contenu plus léger qu'une image ». La déclaration signale elle-même une limite : les images de couverture sont « trop grande[s] pour l'usage actuel ».

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) le valide par une « utilisation choisie et limitée de certaines images en page d'accueil », sans préciser à quels besoins des cibles ces images répondent.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Designer

- le [critère 4.6](../4-6_contenu-porteur-information/) (contenu porteur d'information) : le 4.6 demande si un média est utile, le 4.7 quel format le plus léger porte la même information ;
- le [critère 4.12](../4-12_impacts-fonctionnalites/) (fonctionnalités à fort impact) : annoncer le poids du format lourd proposé à la demande ;
- le [critère 4.1](../4-1_lecture-automatique/) (lecture automatique) : une animation courte en vidéo plutôt qu'en GIF ;
- le [critère 5.1](../../contenus/5-1_format-images/) (format des images) : une fois l'image retenue, son format de fichier.

{{% /tab %}}
{{< /tabs >}}
