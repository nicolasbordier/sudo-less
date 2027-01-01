---
weight: 900
title: "1.9 - Technologies standard et interopérables"
description: "Critère 1.9 du RGESN : pourquoi privilégier des technologies standard et interopérables (web plutôt que natif) pour lutter contre l'obsolescence des terminaux."
icon: "integration_instructions"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique a-t-il été conçu avec des technologies standard interopérables plutôt que des technologies spécifiques et fermées ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Stratégie |
| **Critère** | 1.9 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Moyen |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Responsable IT, Développeur |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.9/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

L'objectif est de **lutter contre l'obsolescence des équipements induite par le logiciel**. Tout service numérique qui s'attachera à être le plus **stable et pérenne dans le temps** permettra l'allongement de la durée pendant laquelle les terminaux restent utilisables.

Typiquement, le recours à de **nouvelles interfaces de programmation (API)** ou de **nouveaux standards non supportés par les terminaux plus anciens** sont susceptibles de favoriser une obsolescence rapide des terminaux. Ainsi, l'**interopérabilité des standards** est un vecteur pour allonger la durée d'utilisation et de vie de ces derniers. De même, les **applications natives** peuvent avoir besoin des dernières versions d'OS (système d'exploitation) ou même les dernières versions des équipements pour fonctionner, ce qui induit une obsolescence des matériels.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Évaluer, **bien en amont du développement**, la faisabilité de concevoir le service avec des **technologies standard** (par exemple, web plutôt que des applications natives) pour répondre au besoin des utilisateurs et des métiers. Il s'agit aussi de s'assurer que les **API utilisées sont standard et bien supportées** (API JavaScript dans les navigateurs web par exemple).

S'appuyer sur des technologies interopérables permet de lutter contre l'**obsolescence logicielle**. De même, construire son service à partir de **composants open source** permet de garder la main sur la maintenance du code utilisé, par conséquent d'améliorer la durabilité du code et de réduire le risque d'obsolescence induite par le logiciel sur le matériel.

Dans le cas où une **application native est nécessaire** (par exemple, si le service numérique nécessite des traitements de données particulièrement sensibles), s'assurer qu'elle utilise des standards **compatibles avec les principaux systèmes d'exploitation**.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérifier que le service numérique est **utilisable par une même interface sur l'ensemble des terminaux pertinents** (par exemple : une Web App). Si le service numérique est une application native, évaluer la **nécessité d'avoir choisi de développer une application native** : contraintes techniques, matériel cible maîtrisé ?

Le critère est **validé** si le service s'appuie sur des **standards interopérables communs aux principaux écosystèmes** (terminaux, systèmes d'exploitation, navigateurs...).

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur

**1. Vérifier le statut Baseline d'une API avant de l'adopter.** Le W3C WebDX Community Group publie les statuts de toutes les fonctionnalités web dans le paquet [web-features](https://github.com/web-platform-dx/web-features), lisible sans Node.js :

```sh
curl -sL https://cdn.jsdelivr.net/npm/web-features/data.json -o web-features.json
for f in intl structured-clone share; do
  jq -r --arg f "$f" '.features[$f].status | "\($f) : \(.baseline) \(.baseline_high_date // "")"' web-features.json
done
```

```
intl : high 2020-03-28
structured-clone : high 2024-09-14
share : false
```

`high`, `low` et `false` correspondent aux statuts « {{< lang en >}}Widely available{{< /lang >}} » (depuis la date indiquée), « {{< lang en >}}Newly available{{< /lang >}} » et « Limited », définis dans l'onglet [« Outils »](#complement-outils). Testé le 30 octobre 2026 avec web-features 3.44.0. Pour vérifier tout le code d'un coup, eslint-plugin-compat, présenté au [critère 2.4](../../specifications/2-4_anciennes-versions-os/), compare les API utilisées à la liste de navigateurs visée.

**2. Remplacer une bibliothèque par une API standard**, dans l'esprit de la recommandation n°3 du GR491 (onglet [« INR - GR491 »](#sources-inr-gr491)) :

| Besoin | Bibliothèque courante | API standard | Widely available depuis |
|---|---|---|---|
| Formater dates et nombres | Moment.js, Numeral.js | `Intl` | mars 2020 |
| Requêtes HTTP annulables | Axios | `fetch()` et `AbortController` | septembre 2021 |
| Copier un objet en profondeur | `cloneDeep` de Lodash | `structuredClone()` | septembre 2024 |

Pour les composants d'interface (`<dialog>`, `<details>`…), voir le [critère 4.5](../../ux-ui/4-5_composants-natifs/).

**3. Détecter la fonctionnalité, pas le navigateur**, pour une API encore « Limited ». `navigator.share()` ouvre le menu de partage du système, mais n'existe pas partout. Le lien fonctionne pour tous ; le menu du système le remplace là où il existe :

```html
<a id="partager" href="mailto:?body=https://exemple.fr/fiche">Partager par e-mail</a>
<script>
  if ('share' in navigator) {
    document.querySelector('#partager').addEventListener('click', (e) => {
      e.preventDefault();
      navigator.share({ title: document.title, url: location.href });
    });
  }
</script>
```

Testé le 30 octobre 2026 dans Chromium 155 sous Linux, qui n'a pas `navigator.share` : le lien reste un simple lien. Avec un `navigator.share` simulé, le clic appelle le partage avec le titre et l'adresse de la page.

**4. Pour une application native**, justifier ce choix dans la déclaration (contrainte technique, matériel cible maîtrisé), comme le demande le moyen de test, avec les versions minimales d'Android et d'iOS (voir l'onglet [« Outils »](#complement-outils)).

**5. Documenter** dans la déclaration d'écoconception : les standards retenus (HTML, CSS, API JavaScript « {{< lang en >}}Widely available{{< /lang >}} »), les exceptions et leur solution de repli.

{{% /tab %}}

{{% tab tabName="Outils" %}}

Profil(s) métier concerné(s) : Développeur

Pour vérifier concrètement qu'une API ou une fonctionnalité web est « standard et bien supportée » avant de l'adopter :

- [**Baseline**](https://web.dev/baseline) (initiative intersectorielle du W3C WebDX Community Group, soutenue par Google, Microsoft, Apple et Mozilla) donne un verdict unique et normalisé par fonctionnalité web : **Widely available** (supportée par tous les navigateurs majeurs depuis au moins 2,5 ans), **Newly available** (récente, pas encore fiable sur les anciens terminaux) ou **Limited** (support partiel). Ce statut est directement visible sur les pages [MDN Web Docs](https://developer.mozilla.org/) et [Can I Use](https://caniuse.com/).
- Une **Web App** (voire une [Progressive Web App](https://web.dev/learn/pwa/progressive-web-apps)) reste, par construction, la façon la plus directe de répondre au critère : une seule base de code HTML/CSS/JS, interopérable nativement entre systèmes d'exploitation et terminaux, sans passer par un magasin d'applications ni imposer de version d'OS minimale. Deux retours d'expérience chiffrés le confirment (voir les [« Retours d'expérience »](#plus-loin-retours-dexperience)).

Côté mobile, trois repères complémentaires :

- [**Can I Use**](https://caniuse.com/) et **Baseline** couvrent aussi les navigateurs mobiles (Chrome Android, Safari iOS, Samsung Internet) : une fonctionnalité « {{< lang en >}}Widely available{{< /lang >}} » l'est aussi sur mobile, pas seulement sur desktop.
- **Android System WebView**, le moteur de rendu utilisé par les applications embarquant du contenu web, est mis à jour **via le Play Store indépendamment de la version d'Android** depuis Android 5 (2014) — un argument concret en faveur du web embarqué : un téléphone bloqué sur une ancienne version d'Android garde un moteur de rendu à jour, contrairement aux API natives figées par la version du système, mais seulement tant que Google prend cette version en charge. Depuis sa version 139 (août 2025), le code de Chromium, sur lequel reposent Chrome et WebView, demande au moins Android 10 ([Chromium](https://groups.google.com/a/chromium.org/g/chromium-dev/c/vEZz0721rUY)).
- [**PWABuilder**](https://www.pwabuilder.com/) (Microsoft, open source) empaquette une Progressive Web App existante en application installable pour le Play Store, via [Bubblewrap](https://github.com/GoogleChromeLabs/bubblewrap), et pour l'App Store — utile lorsqu'une présence en magasin d'applications est requise, sans pour autant renoncer à une base de code web unique et interopérable.

Si une application réellement native reste nécessaire, éviter de fixer un `minSdkVersion` (Android) ou une version minimale d'iOS supérieure au strict besoin technique : chaque palier relevé sans justification exclut immédiatement les terminaux plus anciens du service, à rebours de l'objectif du critère.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Responsable IT, Développeur

Le critère 1.9 du RGESN correspond directement à la [recommandation n°4 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=4) du [GR491](https://gr491.isit-europe.org/) (INR) : « Réduire les effets d'obsolescence », dont le premier critère est classé **« Incontournable »**. Elle pousse le questionnement au-delà du simple choix web/natif :

- **Rétrocompatibilité** : la plage de rétro-compatibilité visée est-elle explicitement définie ?
- **Version allégée** : une version plus légère du service existe-t-elle pour les équipements anciens ou les connexions limitées ?
- **Compatibilité future** : les équipements plus anciens resteront-ils compatibles, et dans quelles limites ?

La [recommandation n°3](https://gr491.isit-europe.org/?famille=frontend&num_reco=3) (« Utiliser les environnements et outils qui permettent de limiter les impacts ») de la même famille ajoute un critère directement actionnable : la fonctionnalité visée pourrait-elle être couverte par une **capacité native du navigateur**, plutôt que par une dépendance externe ?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C demandent, dans [**« {{< lang en >}}Provide cross-platform compatibility support{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), de documenter les terminaux, systèmes et navigateurs pris en charge, avec leurs plages de versions, et de maintenir cette compatibilité « {{< lang en >}}for as long as reasonably possible{{< /lang >}} ». Elles demandent aussi de tester le service sur des connexions lentes ou instables et sur des terminaux anciens ou peu puissants, comme les critères [2.2](../../specifications/2-2_anciens-terminaux/) et [2.3](../../specifications/2-3_connexion-bas-debit/).

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) valide ce critère avec une justification simple et directement transposable : « Le service numérique est une application web qui s'appuie sur des standards interopérables communs aux principaux écosystèmes (terminaux, systèmes d'exploitation, navigateurs…). »

Ce cas illustre bien la logique du critère : contrairement à d'autres critères de cette famille (1.7, 1.8) où la conformité demande un effort dédié, le choix d'une **architecture web standard dès la conception** rend ce critère 1.9 quasiment automatique — alors qu'une application native nécessiterait, a posteriori, de justifier ce choix et d'en documenter les limites de compatibilité dans la déclaration d'écoconception.

Deux retours d'expérience chiffrés, documentés par leurs propres équipes d'ingénierie, confirment le gain de légèreté et de compatibilité d'une Web App :

- [**Twitter Lite**](https://web.dev/case-studies/twitter) (2017) : la PWA ne pesait que **600 Ko** contre **23,5 Mo** pour l'application Android native équivalente — 1 à 3 % de sa taille — avec un temps de chargement moyen réduit de 30 % pour les utilisateurs connectés, et jusqu'à 70 % de données en moins grâce à l'optimisation des images.
- [**Uber (m.uber.com)**](https://www.uber.com/GB/en/blog/m-uber/) (2017) : conçue pour ne peser que **50 Ko** afin de rester utilisable sur des réseaux 2G, l'équipe d'ingénierie la décrit comme « {{< lang en >}}compatible with all modern browsers{{< /lang >}} », avec une expérience proche de l'application sur les terminaux d'entrée de gamme, « {{< lang en >}}including those not supported by our native client{{< /lang >}} ». C'est l'illustration la plus directe du gain de rétrocompatibilité visé par ce critère.

Plus radical encore, [Low-tech Magazine](https://solar.lowtechmagazine.com/fr/2018/09/how-to-build-a-low-tech-website/) pousse la même logique de sobriété technologique à l'extrême, tout en restant sur des standards ouverts : site **statique** (pas de génération à chaque visite), pas de framework JavaScript, poids d'images réduit au minimum, aucun logo, aucune vidéo, aucun cookie ni publicité. Le site va jusqu'à être hébergé sur un **serveur alimenté à 100 % à l'énergie solaire** — ce qui implique une disponibilité dépendante de l'ensoleillement, revendiquée comme telle plutôt que masquée (source : [ADEME, État des lieux et perspectives des démarches low-tech — fiche Numérique](https://librairie.ademe.fr/economie-circulaire-et-dechets/5421-demarches-low-tech.html), 2021).

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Responsable IT, Développeur

- le [critère 1.8](../1-8_efforts-open-source/) (open source) : des technologies ouvertes, que chacun peut maintenir ;
- le [critère 1.10](../1-10_api-materiel/) (API ouvertes pour le matériel) : des interfaces documentées pour le matériel ;
- le [critère 2.4](../../specifications/2-4_anciennes-versions-os/) (anciennes versions d'OS et de navigateurs) : les standards restent pris en charge par les anciennes versions ;
- le [critère 4.5](../../ux-ui/4-5_composants-natifs/) (composants natifs) : les composants standard du navigateur ou du système.

{{% /tab %}}
{{< /tabs >}}
