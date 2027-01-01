---
weight: 600
title: "4.6 - Contenu vidéo, audio et animé porteur d'information"
description: "Critère 4.6 du RGESN : pourquoi et comment limiter le contenu vidéo, audio et animé aux seuls usages porteurs d'information, plutôt que purement décoratifs."
icon: "smart_display"
date: "2026-07-16T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique utilise-t-il uniquement du contenu vidéo, audio et animé porteur d'informations ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.6 |
| **Phase** | Conception |
| **Priorité** | Recommandé |
| **Difficulté** | Faible |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Développeur, Designer |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.6/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Une partie importante du trafic sur internet est liée au visionnage de vidéos. Les contenus audio et animés représentent également une taille plus importante que le texte et l'image.

Dans une démarche d'écoconception, il est pertinent de minimiser le recours à des contenus médias lourds ayant un but purement esthétique, pour favoriser des solutions alternatives quand elles sont possibles.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Vérifier la pertinence de l'usage de vidéos, animations et contenus audio, c'est-à-dire que ces médias sont fournis dans le cadre des fonctions critiques du service et/ou sont porteurs d'information. Ne pas recourir à des contenus vidéo, animés ou audio purement décoratifs et n'apportant aucune information à l'utilisateur.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Évaluer la pertinence du choix d'afficher une animation ou une vidéo ou encore un contenu audio.

Le critère est validé si le service ne contient pas de contenu vidéo, audio ou d'animation à but purement décoratif, c'est-à-dire ne concernant pas les fonctions critiques du service. Dans la déclaration d'écoconception du service, il faudra documenter le motif d'utilisation des contenus vidéo, animés et audio afin de démontrer qu'ils servent les fonctions critiques du service et/ou apportent de l'information à l'utilisateur.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Designer, Développeur

**1. Inventorier les médias et les animations**, page par page ou par modèle de page. Ce script, à coller dans la console des outils de développement (`F12`), liste les vidéos, les sons, les lecteurs intégrés et les GIF, puis les animations en cours, CSS ou JavaScript (Web Animations) :

```js
const medias = document.querySelectorAll(
  'video, audio, iframe[src*="youtube"], iframe[src*="vimeo"], iframe[src*="dailymotion"], img[src*=".gif"]'
);
console.table([...medias].map(e => ({
  balise: e.tagName.toLowerCase(),
  source: e.currentSrc || e.src || e.querySelector('source')?.src,
  lecture_auto: e.tagName === 'IMG' || (e.autoplay ?? /autoplay=1/.test(e.src)),
  boucle: e.loop,
})));
console.table(document.getAnimations().map(a => ({
  element: a.effect?.target?.tagName.toLowerCase(),
  classe: a.effect?.target?.getAttribute('class'),
  nom: a.animationName ?? a.transitionProperty,
  duree_ms: a.effect?.getTiming().duration,
  repetitions: a.effect?.getTiming().iterations,
})));
```

Testé le 13 décembre 2026 dans Chromium 158. `document.getAnimations()` ne voit que les animations en cours : faire défiler la page et ouvrir les menus avant de lancer le script. Une valeur `Infinity` dans `repetitions` signale une animation qui tourne en continu ; une source vide, un média dont le fichier est chargé plus tard par un script. Les animations dessinées image par image par une bibliothèque, comme Lottie, n'apparaissent pas. Le panneau **Réseau**, trié par taille, complète l'inventaire : il donne le poids de chaque fichier, y compris celui des animations Lottie (fichiers `.json` ou `.lottie`).

**2. Qualifier chaque élément** avec trois questions : quelle information porte-t-il ? Que perd l'utilisateur sans lui ? Sert-il une fonction critique du service ? Si l'utilisateur ne perd rien, l'élément est décoratif. Quelques cas courants :

| Élément | Information portée | Verdict |
|---|---|---|
| Vidéo en boucle en fond de page d'accueil | aucune, une ambiance | décoratif |
| Barre de progression, indicateur de chargement | l'avancement d'une opération | porteur, comme le note le [guide des Designers Éthiques](#sources-designers-ethiques) |
| Tutoriel qui montre un geste | le geste lui-même | porteur ; format à choisir au [critère 4.7](../4-7_choix-sobre-format/) |
| Animation d'ouverture d'un panneau | d'où vient le panneau, où il se range | porteur, si elle reste brève |
| Mascotte animée, GIF d'illustration | aucune | décoratif |
| Son au clic sur un bouton | aucune | décoratif |

**3. Retirer les éléments décoratifs**, ou les remplacer par une image fixe quand la mise en page en a besoin. Pour les éléments porteurs, s'en tenir au nécessaire : lecture à la demande ([critère 4.1](../4-1_lecture-automatique/)) et format le plus léger (critère 4.7).

**4. Documenter dans la déclaration** le motif de chaque média conservé, comme l'exige le moyen de test. Par exemple : « Les vidéos des pages Tutoriels montrent des gestes de montage qu'un texte décrit mal ; elles se lancent à la demande. Le service n'a pas d'animation décorative ; l'indicateur de chargement signale l'envoi d'un fichier. »

**5. Empêcher le retour des éléments décoratifs** : ajouter la question « quelle information porte ce média ? » aux revues de conception du [critère 2.6](../../specifications/2-6_revue-conception-code/) et aux consignes des contributeurs du site.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Designer

Le critère 4.6 rejoint la [recommandation n°8 de la famille UX/UI](https://gr491.isit-europe.org/?famille=uxui&num_reco=8) du [GR491](https://gr491.isit-europe.org/) (INR), « Ingénierie média : alléger au maximum les médias du service numérique (images, animations, contenu…) ». L'un de ses critères pose une question voisine, centrée sur la valeur pour l'utilisateur plutôt que sur l'information portée, et sans mention du son : « Les vidéos et animations sont-elles utilisées uniquement lorsqu'elles apportent une valeur pour l'utilisateur ? »

La même recommandation pose deux questions proches du [critère 4.5](../4-5_composants-natifs/) :

- « Est ce que la fonctionnalité peut être proposée sans l'appel de scripts ou de bibliothèques externes (JS, AJAX, ...) ? »
- « Est-ce que les fonctionnalités et composants natifs du système peuvent correspondre au besoin ? »

La pertinence d'un média (4.6) et le poids technique de son implémentation (4.5) se traitent donc souvent ensemble.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Le [Guide d'écoconception de services numériques](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/) des Designers Éthiques cite **explicitement le critère 4.6** dans sa section [**7.3 Animations**](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/7-realiser-et-developper/7-3-animations) : « Utiliser des animations uniquement si elles apportent de l'information permet de valider en partie le critère 4.6 du référentiel général de l'écoconception des services numériques (il conviendra de faire la même chose pour les vidéos et sons). »

Le guide note que les animations, « souvent utilisées comme simple "fioritures décoratives" », gênent certains utilisateurs et alourdissent la page. À l'inverse, il cite la **barre de chargement** comme exemple d'animation qui améliore l'expérience utilisateur : elle transmet une information, l'avancement d'une opération.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Profil(s) métier concerné(s) : Développeur, Designer

Le [guide d'écoconception rédigé par Gauthier Roussilhe et son équipe pour l'ADEME](https://gauthierroussilhe.com/book/ademe/VIDEOS.html) (accompagnement de la startup d'État « Territoires en Transitions », 2020-2022) pose la question du critère dans sa fiche sur les vidéos : « Est-ce que ma vidéo a une réelle valeur pour l'utilisateur ou sert-elle plutôt à capter des données ? »

Le guide relie aussi la question à la captation de l'attention, et pas seulement au poids technique :

- « La vidéo est parfois utilisée comme mécanisme de captation de l'attention à des fins commerciales » ;
- « Une vidéo qui attire l'attention de l'utilisateur n'est pas forcément une vidéo qui lui est utile ».

Sa recommandation pratique : « Il est plus important d'avoir les bons mots plutôt qu'une vidéo de remplissage ». Un texte bien écrit peut parfois remplacer une vidéo, plutôt que la compléter ou l'habiller.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur, Designer

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent ce critère à travers deux recommandations complémentaires :

- [**« {{< lang en >}}Optimize media to reduce resource use{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-media-to-reduce-resource-use) : « {{< lang en >}}Only include media when it supports user experience or improves understanding and keep the number of media items to a minimum.{{< /lang >}} »
- [**« {{< lang en >}}Design to assist and not to distract{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract) (que cite aussi le [critère 4.2](../4-2_defilement-infini/)) : « {{< lang en >}}Use decorative design only when it improves the user experience, and make optional assets removable or turned off by default.{{< /lang >}} »

Plutôt que d'interdire le contenu décoratif, les deux fiches conditionnent sa présence à une amélioration de l'expérience utilisateur. Cette justification est à documenter, comme le demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) du RGESN.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Validé »** : « Le service numérique n'intègre pas de contenu vidéo, audio et animé. » Pour un service de consultation de données (tableaux, graphiques), le critère est rempli par l'absence de média, sans arbitrage à faire.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) le marque **« Validé »** avec une formule proche : le service « n'intègre pas de contenu vidéo, audio et animé à titre purement décoratif ».

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) le valident en donnant la raison des vidéos conservées (évaluation du 28 mai 2024) : ce sont des « interview réalisés par nos soins ou des vidéos utiles d'illustration de l'article ». C'est le motif que le moyen de test demande de documenter, donné ici par catégorie plutôt que vidéo par vidéo.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le valide : « Aucun média purement décoratif n'est présenté, ce qui devrait être intégré directement dans la charte éditoriale. » Inscrire la règle dans la charte éditoriale correspond à l'étape 5 de l'onglet [« Mise en œuvre »](#complement-mise-en-oeuvre). La justification ne dit rien en revanche des animations au défilement que permettent GSAP et son extension ScrollTrigger, chargées par la page d'accueil (relevé du 13 décembre 2026).

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Designer

- le [critère 4.1](../4-1_lecture-automatique/) (lecture automatique) : un média utile se lance à la demande ;
- le [critère 4.7](../4-7_choix-sobre-format/) (format le plus sobre) : le format le plus léger qui porte la même information ;
- le [critère 5.1](../../contenus/5-1_format-images/) (format des images) : le format de fichier de chaque image ;
- le [critère 6.4](../../frontend/6-4_dimensions-images/) (dimensions des images) : des images à la taille de leur affichage.

{{% /tab %}}
{{< /tabs >}}
