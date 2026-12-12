---
weight: 400
title: "2.4 - Anciennes versions d'OS et de navigateurs"
description: "Critère 2.4 du RGESN : pourquoi et comment garantir l'utilisabilité d'un service numérique sur d'anciennes versions de systèmes d'exploitation (5 ans) et de navigateurs web (2 ans)."
icon: "update"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique est-il utilisable sur d'anciennes versions de système d'exploitation et de navigateurs web ?

{{< table "table-borderless" >}}
|  |
| ---: |
| Version 2. Dernière mise à jour le 24 septembre 2024 |
{{< /table >}}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type**  | `Spécifications` |
| **Critère**  | `2.4` |
| **Phase** | `Conception` |
| **Priorité** | `Prioritaire` |
| **Difficulté** | `Moyen` |
| **Applicabilité** | `N/A si le service numérique ne repose pas sur un système d'exploitation ou un navigateur web` |
| **Métiers concernés** | `Responsable IT` `Responsable RSE/Numérique soutenable` `Développeur` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.4/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

L'objectif est de permettre à des **systèmes d'exploitation ou navigateurs web anciens** d'être utilisés, afin d'allonger leur durée de vie. Les systèmes d'exploitation et les navigateurs étant parfois liés à un terminal, cette pratique peut donc **partiellement permettre de réduire la contribution du service numérique à leur obsolescence**.

Ce critère prend en compte les **dispositions européennes** visant à garantir la mise à disposition de mises à jour correctives pour les systèmes d'exploitation de cinq ans.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Si le service numérique est une **application native**, il doit prendre en charge les dernières versions des systèmes d'exploitation supportés et être utilisable sur les **versions anciennes** de ces systèmes d'exploitation (hors mises à jour correctives), jusqu'à **cinq ans**, en prenant en compte la première date de mise à disposition en version stable.

Si le service numérique fonctionne sur un **navigateur web**, il doit prendre en charge les dernières versions des navigateurs web (hors mises à jour correctives) et être utilisable sur les versions anciennes des principaux navigateurs web, jusqu'à **deux ans**, en prenant en compte la première date de mise à disposition en version stable.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérifier la mise en œuvre selon la nature du service :

- **Application native** : tester les fonctionnalités critiques du service sur les systèmes d'exploitation supportés ayant cinq ans, en prenant en compte la première date de mise à disposition en version stable.
- **Navigateur web** : s'assurer que les fonctionnalités critiques fonctionnent sur les principaux navigateurs web dans une version datée d'au moins deux ans, en prenant en compte la première date de mise à disposition en version stable.

La **déclaration d'écoconception** devrait spécifier :

- **Application native** : les versions minimales des systèmes d'exploitation supportés.
- **Navigateur web** : les prérequis logiciels et les versions minimales des navigateurs web compatibles, ainsi que leur année de sortie. Il est pertinent de rajouter la cause de l'incompatibilité de la version précédente, s'il est possible d'en diagnostiquer la cause.

Si certaines fonctionnalités requièrent une version plus récente, indiquer les versions minimales avec et sans support de ces fonctionnalités.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation ?

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable IT`

**1. Calculer les versions minimales à la date du test.** Le critère compte depuis la première version stable : deux ans pour les navigateurs, cinq ans pour les systèmes d'une application native. Les données de compatibilité de MDN donnent les dates de sortie des navigateurs, en quelques Ko par navigateur (sous macOS, remplacer `date -d '2 years ago'` par `date -v-2y`) :

```sh
D=$(date -d '2 years ago' +%F)
for b in chrome edge firefox safari safari_ios chrome_android; do
  curl -s "https://cdn.jsdelivr.net/gh/mdn/browser-compat-data/browsers/$b.json" \
  | jq -r --arg d "$D" '.browsers[] | .name + " " + ([.releases | to_entries[]
      | select(.value.release_date <= $d)] | max_by(.value.release_date)
      | .key + " (" + .value.release_date + ")")'
done
```

Le 12 décembre 2026, elle donne Chrome et Edge 131, Firefox 133 et Safari 18.2 (macOS et iOS), sortis en novembre et décembre 2024. Pour une application native, l'API d'endoflife.date, utilisée au [critère 3.4](../../architecture/3-4_mises-a-jour-correctives/#complement-mise-en-oeuvre), donne les systèmes sortis il y a au moins cinq ans : à la même date, Android 12 (octobre 2021) et iOS 15 (septembre 2021).

**2. Inscrire ces versions dans la configuration du projet**, pour que les outils de construction et de vérification les appliquent (voir [« Outils de test »](#complement-outils-de-test)) :

- **web** : un fichier `.browserslistrc`. La requête `baseline widely available` de Browserslist retient les versions qui gèrent toutes les fonctionnalités Baseline « Widely available », interopérables depuis au moins 30 mois dans les navigateurs principaux. Vérifier que les versions retenues remontent au moins jusqu'à celles de l'étape 1 ;
- **Android** : `minSdk = 31` (Android 12) dans `build.gradle.kts`. Google Play impose chaque année un `targetSdk` récent, mais c'est `minSdk` qui fixe la plus ancienne version installable ;
- **iOS** : la cible de déploiement, `IPHONEOS_DEPLOYMENT_TARGET = 15.0`.

**3. Tester les fonctionnalités critiques sur ces versions.** Chrome for Testing publie les anciennes versions de Chrome : `npx @puppeteer/browsers install chrome@131` en installe une à côté du navigateur habituel. Mozilla conserve toutes les versions de Firefox sur [ftp.mozilla.org](https://ftp.mozilla.org/pub/firefox/releases/). Pour Safari, il faut un appareil Apple resté sur la bonne version, ou un service comme BrowserStack.

**4. Utiliser les fonctionnalités récentes sans exclure les anciennes versions**, par amélioration progressive : `@supports` en CSS, test de l'API avant de l'appeler en JavaScript (`if ('share' in navigator)`). La fonctionnalité récente reste un plus, pas une condition d'accès.

**5. Documenter** dans la déclaration d'écoconception, comme le demande le moyen de test : les versions minimales et leur année de sortie, et la cause de l'incompatibilité de la version précédente quand elle est connue. Les messages d'eslint-plugin-compat et de doiuse nomment la fonctionnalité en cause. Par exemple, pour un service fictif : « Fonctionne avec Chrome et Edge 131, Firefox 133 et Safari 18.2 (fin 2024) et les versions suivantes. Les transitions animées entre écrans utilisent l'API View Transitions, que Firefox gère depuis sa version 144 (octobre 2025) ; avec une version antérieure, l'écran change sans animation. »

{{% /tab %}}

{{% tab tabName="Outils de test" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable IT`

Pour définir et vérifier une plage de compatibilité logicielle plutôt que de la découvrir après coup :

- [Browserslist](https://browsersl.ist/) (open source) permet de déclarer, dans un seul fichier de configuration partagé par tout l'écosystème JavaScript/CSS (Autoprefixer, Babel, ESLint, PostCSS...), la plage exacte de navigateurs supportés (ex. `> 0.5%, last 2 versions, not dead`). Les outils de build appliquent alors automatiquement les polyfills et préfixes CSS nécessaires à cette plage — la compatibilité devient une configuration explicite plutôt qu'un test manuel a posteriori.
- [BrowserStack](https://www.browserstack.com/) (payant), déjà cité au [critère 2.2](../2-2_anciens-terminaux/), donne aussi accès à un catalogue de **versions anciennes de navigateurs et d'OS réels**, utile pour valider manuellement les fonctionnalités critiques sur les versions limites définies dans Browserslist.
- Pour **automatiser cette vérification en CI/CD** plutôt que de la découvrir en production, [eslint-plugin-compat](https://github.com/amilajack/eslint-plugin-compat) (open source) lit directement la configuration Browserslist du projet et fait échouer le lint dès qu'une API JavaScript non supportée par la plage déclarée est utilisée dans le code. Son équivalent côté CSS, [doiuse](https://github.com/anandthakker/doiuse) (plugin PostCSS), fonctionne sur le même principe pour les propriétés CSS. Les deux s'exécutent comme n'importe quel linter dans un pipeline existant, sans navigateur réel à provisionner.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Responsable IT`, `Développeur`

Le critère 2.4 rejoint la même [recommandation n°4 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=4) du [GR491](https://gr491.isit-europe.org/) (INR), « Réduire les effets d'obsolescence », déjà citée au [critère 2.2](../2-2_anciens-terminaux/) pour le matériel : la plage de rétro-compatibilité visée est-elle définie ? Ici appliquée aux versions logicielles plutôt qu'au matériel, la question devient : jusqu'à quelle ancienneté de navigateur ou d'OS le service reste-t-il garanti fonctionnel, et cette limite est-elle documentée ?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable IT`

Le chapitre [« Tester, évaluer et maintenir »](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/8-tester-evaluer-et-maintenir) du guide des Designers Éthiques mentionne explicitement ce critère, dans la continuité directe du [critère 2.2](../2-2_anciens-terminaux/) : « il conviendra aussi au critère 2.4 de tester sur de vieilles versions de navigateurs et systèmes d'exploitation ». Le même effort de test sur matériel ancien (2.2) doit donc être complété par un test sur **versions logicielles anciennes**, les deux dimensions (matériel et logiciel) pouvant diverger : un terminal ancien peut tourner un navigateur à jour, et inversement.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin :

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 17 janvier 2025) documente précisément le niveau d'information attendu par ce critère, avec une liste chiffrée de versions minimales et leur date de sortie : « Le service numérique, sous forme d'application web, s'affiche correctement sur les navigateurs suivants : Firefox 109.0 (janvier 2023) ou supérieur, Chrome/Chromium/Edge 110.0 (janvier 2023) ou supérieur, Safari 14.1 (avril 2021) ou supérieur, c'est-à-dire sur des ordinateurs Apple datant de 2012 ou au-delà. » Le seuil de janvier 2023 pour Firefox/Chrome, comparé à la date de déclaration (janvier 2025), correspond exactement aux deux ans de rétro-compatibilité minimale exigés par le critère — et la mention explicite de Safari illustre le lien direct entre version de navigateur et âge du terminal (ici, des Mac de 2012), qui rejoint le [critère 2.2](../2-2_anciens-terminaux/).

La [déclaration d'écoconception de « Les entreprises s'engagent »](https://lesentreprises-sengagent.gouv.fr/eco-conception) (dernière mise à jour le 25 novembre 2022) va au-delà du minimum exigé par ce critère : « Le service supporte toutes les versions navigateurs qui ont moins de **5 ans** et qui couvrent plus de 0,2 % des parts de marché en France » — soit deux fois et demi la rétro-compatibilité minimale de deux ans demandée par le RGESN. À noter que cette déclaration s'appuie sur la version 1 du référentiel (79 critères) plutôt que sur la v2 utilisée dans ce guide, sans table de correspondance fiable entre les deux versions.

Le [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, sur la v2 du RGESN) marque ce critère « Validé » avec une précision comparable à FACE, en listant six navigateurs et leur version minimale exacte : Google Chrome 63+, Internet Explorer 9+, Microsoft Edge 16+, Mozilla Firefox 52+, Firefox Quantum ESR 60+, Safari 11+ — une liste publiée dans les mentions légales du site plutôt que dans la seule déclaration d'écoconception, ce qui la rend directement vérifiable par n'importe quel visiteur.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (site porté par l'ADEME, audit Conserto) formule sa politique sous forme de règle plutôt que de liste figée — « compatibilité avec les navigateurs années N à N-3 » — validée avec [BrowserStack](https://www.browserstack.com/) sur des configurations réelles, jusqu'à un cas extrême rarement documenté ailleurs : **Windows XP avec Chrome 49 ou Opera 36**, jugé compatible avec des PC de 15 ans et plus. L'audit note cependant une limite honnête : le calculateur d'empreinte carbone intégré montre une faiblesse de performance sous contrainte CPU réduite, ce qui illustre qu'une compatibilité large côté navigateur ne garantit pas à elle seule une bonne performance sur tous les composants de la page.

L'[analyse de cycle de vie de la messagerie Treebal](https://gauthierroussilhe.com/book/treebal/CONCLUSION.html) (Eric Fourboul et Gauthier Roussilhe pour Treebal, 2021-2022) décrit une pratique rarement documentée. Un système qui ne reçoit plus de mises à jour garde la même liste de certificats racines. Quand l'un d'eux expire, les connexions HTTPS échouent, alors que l'application elle-même fonctionnerait encore. Treebal embarque donc dans son application mobile les certificats racines dont elle a besoin. L'étude recommande de pérenniser ce type de pratique, avec la rétrocompatibilité et les solutions de repli. Le [critère 2.2](../2-2_anciens-terminaux/) donne le gain qu'elle chiffre pour la durée de vie des smartphones.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Responsable IT`, `Développeur`

- le [critère 2.2](../2-2_anciens-terminaux/) (anciens terminaux) : les deux critères se testent ensemble ;
- le [critère 1.9](../../strategie/1-9_technologies-standard/) (technologies standard) : les standards restent pris en charge par les anciennes versions ;
- le [critère 5.1](../../contenus/5-1_format-images/) (format des images) : un format récent demande une solution de repli ;
- le [critère 3.4](../../architecture/3-4_mises-a-jour-correctives/) (mises à jour correctives des équipements) : la durée pendant laquelle un système reçoit encore des correctifs.

{{% /tab %}}
{{< /tabs >}}
