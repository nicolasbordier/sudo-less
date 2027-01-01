---
weight: 100
title: "4.1 - Désactivation de la lecture automatique"
description: "Critère 4.1 du RGESN : pourquoi et comment désactiver par défaut la lecture automatique des animations, vidéos et sons pour limiter la captation de l'attention et les ressources mobilisées."
icon: "play_disabled"
date: "2026-07-15T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique comporte-t-il uniquement des animations, vidéos et sons dont la lecture automatique est désactivée ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.1 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Faible |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Développeur, Concepteur UX / UI, Responsable Qualité |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.1/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Plus un utilisateur passe de temps sur un site ou une application, plus l'empreinte environnementale associée à cet usage sera élevée, les ressources réseaux et systèmes sur le terminal étant mobilisées plus longtemps. S'il appartient bien entendu à l'utilisateur de décider quel temps il souhaite consacrer à tel ou tel usage, les pratiques de développement du site ou de l'application concernée peuvent avoir un impact direct sur cette durée d'utilisation, en particulier par l'exploitation de pratiques de captation de l'attention.

Le lancement automatique de contenus, en particulier de vidéos, fait partie des mécanismes mis en place pour garder l'utilisateur en état d'attention. Le déclenchement de contenus et leur pré-chargement sans consentement de l'utilisateur doit être évité dans une perspective de sobriété des usages.

Ce critère permet de donner le contrôle à l'utilisateur pour limiter l'usage de ressources non nécessaires.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Désactiver par défaut le chargement et la lecture automatiques de contenus vidéo et/ou sonores dans les paramètres du service. Si ce n'est pas possible, permettre à l'utilisateur de supprimer ces fonctionnalités avec un bouton ou une interface directement accessible et visible.

Autant que possible, ne pas utiliser de graphismes animés non contrôlables, ou encore partiellement contrôlables par l'utilisateur (images gif animées notamment). Les fonds vidéo et/ou audio en lecture automatique devront en particulier être évités, s'ils sont à visée purement esthétique.

Pour les animations jugées essentielles vis-à-vis des fonctionnalités du service, proposer une possibilité à l'utilisateur de mettre en pause ces éléments. Lorsque l'animation visuelle a une durée de plus de 4 secondes ou qu'un son a une durée de plus de 2 secondes, doter systématiquement l'objet multimédia des moyens de contrôle nécessaires : démarrage, arrêt, muet ou volume. Permettre de les désactiver simplement dès lors que ces contenus dépassent 4 secondes et minimiser leur taille (voir critères 5.3, 5.4 et 5.5).

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérifier que le service n'inclut pas de lecture automatique de contenu par défaut. Si ce n'est pas possible, s'assurer que le service numérique donne la possibilité à l'utilisateur de supprimer facilement le chargement ou le lancement automatique de vidéos ou contenus audios. Les possibilités de suppression doivent être mises en évidence dans le service numérique (par exemple, avec un bouton de désactivation apparent dans l'interface utilisateur).

Il conviendra également de limiter au strict nécessaire le nombre d'animations visuelles non contrôlables et de fixer des objectifs quantitatifs à ne pas dépasser. Les animations non contrôlables jugées essentielles vis-à-vis des fonctionnalités du service devront pouvoir être mises en pause par l'utilisateur dès qu'elles dépassent 4 secondes pour l'animation visuelle et 2 secondes pour l'audio.

Le critère est validé si le service ne repose pas sur une fonctionnalité de lecture automatique par défaut et incontrôlée, limite le recours à des animations visuelles, clignotements ou défilements automatiques non contrôlables, en suivant les conditions susmentionnées.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

**1. Inventorier les médias et les animations**, modèle de page par modèle de page. Dans la console des outils de développement (`F12`), ce script liste les médias en lecture automatique et les animations en cours :

```js
console.table([...document.querySelectorAll('video, audio, iframe, img[src*=".gif"]')]
  .map(e => ({ balise: e.tagName,
               autoplay: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
               preload: e.preload, source: e.currentSrc || e.src })));
console.table(document.getAnimations().map(a => ({
  cible: a.effect?.target?.tagName, duree_ms: a.effect?.getTiming().duration,
  repetitions: a.effect?.getTiming().iterations })));
```

Le résultat se consigne dans un tableau, par exemple pour un service fictif :

| Élément | Lecture auto | Durée | Action |
|---|---|---|---|
| Vidéo de fond de l'accueil | oui, en boucle | infinie | supprimer ([critère 4.6](../4-6_contenu-porteur-information/)) |
| Vidéo de présentation | non | 2 min | ajouter `preload="none"` |
| GIF du tutoriel | oui | 6 s | convertir en vidéo, avec contrôles |
| Ouverture du menu | au clic | 0,3 s | aucune |

**2. Ne rien lancer ni précharger sans action de l'utilisateur** : retirer `autoplay` et ajouter `preload="none"`, comme le demande la fiche [RWEB 0106](#sources-rweb-greenit) :

```html
<video controls preload="none" poster="presentation.jpg" src="presentation.webm"></video>
```

Pour un lecteur tiers (YouTube, Vimeo), ne l'insérer qu'au clic sur une image d'aperçu, comme le demande le [critère 4.4](../4-4_activation-service-tiers/).

**3. Remplacer les GIF animés par une vidéo**, nettement plus légère ([RWEB 0099](#sources-rweb-greenit)). La conversion se fait avec [ffmpeg](https://ffmpeg.org/) ; les options sont détaillées dans [ce guide de conversion](https://sidneyliebrand.io/blog/converting-gif-to-web-safe-video-formats-using-ffmpeg) :

```bash
ffmpeg -i tutoriel.gif -c:v vp9 -b:v 0 -crf 40 tutoriel.webm
ffmpeg -i tutoriel.gif -movflags +faststart -pix_fmt yuv420p \
  -vf "scale=trunc(iw/2)*2:trunc(ih/2)*2" tutoriel.mp4
```

Le `scale` évite une erreur d'encodage sur les dimensions impaires, fréquentes dans les captures d'écran. Comme le GIF dure plus de 4 secondes, la vidéo garde ses contrôles et ne démarre qu'au clic :

```html
<video controls preload="none" poster="tutoriel.jpg">
  <source src="tutoriel.webm" type="video/webm">
  <source src="tutoriel.mp4" type="video/mp4">
</video>
```

**4. Respecter la préférence système** de l'utilisateur avec la media query `prefers-reduced-motion`, que cite le [W3C](#sources-w3c-web-sustainability-guidelines) :

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

**5. Doter de contrôles ce qui dure** plus de 4 secondes (animation) ou 2 secondes (son) : pause, arrêt, volume. Le RGAA demande déjà ces contrôles au-delà de 5 secondes pour un mouvement ([critère 13.8](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#13.8), repris du [critère WCAG 2.2.2 « {{< lang en >}}Pause, Stop, Hide{{< /lang >}} »](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)) et de 3 secondes pour un son ([critère 4.10](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#4.10)) : un contrôle d'accessibilité existant couvre donc une grande partie de l'exigence. Une vidéo qui sort de l'écran peut aussi être mise en pause avec l'[Intersection Observer API](https://developer.mozilla.org/fr/docs/Web/API/Intersection_Observer_API), native au navigateur, comme le propose le [GR491](#sources-inr-gr491).

**6. Documenter dans la déclaration** le résultat de l'inventaire et l'objectif chiffré demandé par le moyen de test. Par exemple : « Aucune vidéo ni aucun son ne se lance sans action de l'utilisateur. Objectif : aucune animation non contrôlable de plus de 4 secondes ; deux animations de moins d'une seconde (menu, chargement). »

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

Le critère 4.1 rejoint la [recommandation n°9 de la famille Front-end](https://gr491.isit-europe.org/?famille=frontend&num_reco=9) du [GR491](https://gr491.isit-europe.org/) (INR), « Implémenter des solutions techniques dont l'impact est le plus faible », qui pose deux critères directement transposables : « Est-ce bien une action utilisateur qui déclenche le "play" ? » et « Les vidéos ou animations hors de la zone active sont-elles automatiquement mises en pause / stoppées ? ». Cette seconde question va au-delà du texte du RGESN, qui traite du déclenchement initial mais pas explicitement du cas d'une vidéo qui continue de tourner hors du champ de vision de l'utilisateur (défilement de page, changement d'onglet).

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) couvre ce critère avec deux fiches complémentaires :

- [**RWEB 0106 — « Éviter la lecture et le chargement automatique des vidéos et des sons »**](https://rweb.greenit.fr/fr/fiches/RWEB_0106-eviter-la-lecture-et-le-chargement-automatique-des-videos-et-des-sons) : traduit la recommandation en deux attributs HTML précis — retirer l'attribut `autoplay` des balises `<video>` et `<audio>`, et ajouter `preload="none"` pour empêcher le navigateur de télécharger le fichier média tant que l'utilisateur n'a pas déclenché la lecture. Principe de validation : zéro élément `<video>` ou `<audio>` sans l'un de ces deux attributs.
  ```html
  <video src="fichiervideo.webm" preload="none"></video>
  <audio controls src="fichieraudio.mp3" preload="none"></audio>
  ```
- [**RWEB 0099 — « Limiter l'utilisation des GIFs animés »**](https://rweb.greenit.fr/fr/fiches/RWEB_0099-limiter-l-utilisation-des-gifs-animes) : le GIF animé est nettement plus lourd qu'une vidéo équivalente. La fiche cite deux exemples mesurés : 90 Ko en GIF contre 36 à 38 Ko en WebM ou MP4, et 5,45 Mo contre 266 à 274 Ko, soit un facteur supérieur à 20. Elle recommande une vidéo qui se comporte comme un GIF, `<video autoplay loop muted playsinline>`. Cette vidéo reste une animation en lecture automatique : au-delà de 4 secondes, elle doit pouvoir être mise en pause, et le RGESN demande d'éviter celles qui sont purement décoratives. La conversion est détaillée dans l'onglet [« Mise en œuvre »](#complement-mise-en-oeuvre).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Le [Guide d'écoconception de services numériques](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/) des Designers Éthiques cite **explicitement** le critère 4.1 dans deux sections :

- [**7.2 Vidéos et sons**](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/7-realiser-et-developper/7-2-videos-et-sons) : « Désactiver la lecture automatique des vidéos et des sons permet de valider en partie le critère 4.1 du référentiel général de l'écoconception des services numériques. » Le guide illustre le coût de la lecture automatique par deux cas mesurés : une page avec vidéo de fond qui transfère plus de **17,8 Mo** avant tout défilement (Hennessy), et la page d'accueil de La Chaîne Météo à **13,7 Mo**. Il rappelle aussi que désactiver la lecture automatique profite aux utilisateurs de lecteurs d'écran, perturbés par un son qui démarre sans prévenir.
- [**7.3 Animations**](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/7-realiser-et-developper/7-3-animations) : reprend l'interdiction des graphismes animés non contrôlables (GIF en particulier) et impose des moyens de contrôle dès qu'une animation visuelle dépasse **5 secondes** ou qu'un son dépasse **3 secondes**. Ces seuils sont un peu plus permissifs que ceux du RGESN (4 et 2 secondes) : ils reprennent les critères WCAG [2.2.2 « {{< lang en >}}Pause, Stop, Hide{{< /lang >}} »](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html) (5 secondes) et [1.4.2 « {{< lang en >}}Audio Control{{< /lang >}} »](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html) (3 secondes). Le guide relie aussi ce sujet au [critère 4.6](../4-6_contenu-porteur-information/) : une animation sans information utile est à supprimer plutôt qu'à doter de contrôles.

Leur [matrice de captologie](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (document de travail, version 0.1) note aussi la lecture automatique : 20 points si le service l'utilise, plus 10 sans son ou 30 avec son, dans un total converti en score de A à G. Elle permet de vérifier le critère sur un service existant, avec les autres procédés de captation de l'attention.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent ce critère à travers trois recommandations complémentaires :

- [**« {{< lang en >}}Optimize media to reduce resource use{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) : « {{< lang en >}}Disable autoplay for audio, video, and other media by default. Ensure users can control playback and resolution. Inform users about media length, format, and expected data use.{{< /lang >}} »
- [**« {{< lang en >}}Ensure animation is proportionate and easy to control{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-animation-is-proportionate-and-easy-to-control) : « {{< lang en >}}Let users start, pause, stop, or control animated and moving content{{< /lang >}} » et limiter le nombre et la fréquence des animations pour réduire la distraction et la charge de rendu.
- [**« {{< lang en >}}Use media queries that support sustainability goals{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-media-queries-that-support-sustainability-goals) : recommande d'exploiter la media query CSS `prefers-reduced-motion`, qui permet de désactiver ou d'atténuer automatiquement les animations pour les utilisateurs qui ont demandé cette préférence dans leur système d'exploitation.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Validé »** : « Le service numérique ne propose pas de contenus à base d'animations, de vidéos, ou de sons. » Sans média, le critère est rempli d'office.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère **« Validé »** (évaluation du 28 mai 2024) : « Il est assez rare de trouver des animations/vidéos/sons sur le média mais lorsque cela est fait, la lecture automatique est bien désactivée. » La justification couvre la lecture automatique, mais pas l'objectif chiffré sur les animations non contrôlables que demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle).

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marque aussi ce critère **« Validé »** : « Dès la conception, il a été décidé de ne pas inclure de composants en lecture automatique. » Sa page d'accueil charge pourtant la bibliothèque d'animation GSAP et son extension ScrollTrigger, conçue pour les animations au défilement, ainsi que la bibliothèque de carrousels Swiper (relevé du 13 décembre 2026). Le moyen de test demande de limiter les animations non contrôlables et de fixer un objectif chiffré : la déclaration ne donne ni l'un ni l'autre.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

- le [critère 4.6](../4-6_contenu-porteur-information/) (contenu porteur d'information) : un média qui ne porte pas d'information n'a pas à être lu ;
- le [critère 6.5](../../frontend/6-5_chargement-ressources/) (chargement des seules ressources utiles) : ne pas précharger un média que personne ne lance ;
- le [critère 5.5](../../contenus/5-5_ecoute-seule/) (écoute seule) : proposer le son sans l'image ;
- le [critère 4.4](../4-4_activation-service-tiers/) (activation d'un service tiers) : un lecteur vidéo tiers ne se charge qu'à la demande.

{{% /tab %}}
{{< /tabs >}}
