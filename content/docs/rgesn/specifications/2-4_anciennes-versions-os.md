---
weight: 400
title: "2.4 - Anciennes versions d'OS et de navigateurs"
description: "Critère 2.4 du RGESN : pourquoi et comment garantir l'utilisabilité d'un service numérique sur d'anciennes versions de systèmes d'exploitation (5 ans) et de navigateurs web (2 ans)."
icon: "update"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique est-il utilisable sur d'anciennes versions de système d'exploitation et de navigateurs web ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Spécifications |
| **Critère** | 2.4 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service numérique ne repose pas sur un système d'exploitation ou un navigateur web |
| **Métiers concernés** | Responsable IT, Responsable RSE/Numérique soutenable, Développeur |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.4/ |
{{< /table >}}

---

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

Vérifier la mise en œuvre selon la nature du service en vérifiant les points suivants :

- Si le service numérique est une **application native** : tester les fonctionnalités critiques du service numérique sur les systèmes d'exploitation supportés ayant cinq ans, en prenant en compte la première date de mise à disposition en version stable.
- Si le service numérique fonctionne sur un **navigateur web** : s'assurer que les fonctionnalités critiques fonctionnent sur les principaux navigateurs web dans une version datée d'au moins deux ans, en prenant en compte la première date de mise à disposition en version stable.

La **déclaration d'écoconception** du service numérique devrait spécifier :

- Si le service numérique est une **application native** : les versions minimales des systèmes d'exploitation supportés.
- Si le service numérique fonctionne sur un **navigateur web** : lister les prérequis logiciels et les versions minimales des navigateurs web compatibles et leur année de sortie. Il est pertinent de rajouter la cause de l'incompatibilité de la version précédente, s'il est possible d'en diagnostiquer la cause.

Si certaines fonctionnalités requièrent une version plus récente, indiquer les versions minimales avec et sans support de ces fonctionnalités.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

**1. Calculer les versions minimales à la date du test.** Le critère compte depuis la première version stable : deux ans pour les navigateurs, cinq ans pour les systèmes d'une application native. Les données de compatibilité de MDN donnent les dates de sortie des navigateurs, en quelques dizaines de Ko par navigateur (sous macOS, remplacer `date -d '2 years ago'` par `date -v-2y`) :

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

- **web** : un fichier `.browserslistrc`. La requête `baseline widely available` de Browserslist retient les versions qui gèrent toutes les fonctionnalités Baseline « {{< lang en >}}Widely available{{< /lang >}} », interopérables depuis au moins 30 mois dans les navigateurs principaux. Vérifier que les versions retenues remontent au moins jusqu'à celles de l'étape 1 ;
- **Android** : `minSdk = 31` (Android 12) dans `build.gradle.kts`. Google Play impose chaque année un `targetSdk` récent, mais c'est `minSdk` qui fixe la plus ancienne version installable ;
- **iOS** : la cible de déploiement, `IPHONEOS_DEPLOYMENT_TARGET = 15.0`.

**3. Tester les fonctionnalités critiques sur ces versions.** Chrome for Testing publie les anciennes versions de Chrome : `npx @puppeteer/browsers install chrome@131` en installe une à côté du navigateur habituel. Mozilla conserve toutes les versions de Firefox sur [ftp.mozilla.org](https://ftp.mozilla.org/pub/firefox/releases/). Pour Safari, il faut un appareil Apple resté sur la bonne version, ou un service comme BrowserStack.

**4. Utiliser les fonctionnalités récentes sans exclure les anciennes versions**, par amélioration progressive : `@supports` en CSS, test de l'API avant de l'appeler en JavaScript (`if ('share' in navigator)`). La fonctionnalité récente reste un plus, pas une condition d'accès.

**5. Documenter** dans la déclaration d'écoconception, comme le demande le moyen de test : les versions minimales et leur année de sortie, et la cause de l'incompatibilité de la version précédente quand elle est connue. Les messages d'eslint-plugin-compat et de doiuse nomment la fonctionnalité en cause. Par exemple, pour un service fictif : « Fonctionne avec Chrome et Edge 131, Firefox 133 et Safari 18.2 (fin 2024) et les versions suivantes. Les transitions animées entre écrans utilisent l'API View Transitions, que Firefox gère depuis sa version 144 (octobre 2025) ; avec une version antérieure, l'écran change sans animation. »

{{% /tab %}}

{{% tab tabName="Outils de test" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Pour définir et vérifier une plage de compatibilité logicielle plutôt que de la découvrir après coup :

- [Browserslist](https://browsersl.ist/) (open source) déclare, dans un seul fichier partagé par Autoprefixer, Babel, ESLint ou PostCSS, la plage de navigateurs pris en charge, par exemple la requête `baseline widely available` de l'étape 2 de la [« Mise en œuvre »](#complement-mise-en-oeuvre). Les outils de construction appliquent alors les préfixes CSS et les polyfills nécessaires à cette plage, et le site browsersl.ist affiche les versions que retient une requête.
- [eslint-plugin-compat](https://github.com/amilajack/eslint-plugin-compat) et [doiuse](https://github.com/anandthakker/doiuse) (plugin PostCSS), open source, lisent cette configuration et font échouer le lint dès qu'une API JavaScript ou une propriété CSS n'est pas prise en charge par la plage déclarée, sans navigateur réel à provisionner.
- [BrowserStack](https://www.browserstack.com/) (payant) donne accès à d'anciennes versions réelles de navigateurs et de systèmes, pour vérifier à la main les fonctionnalités critiques sur les versions limites.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Responsable IT, Développeur

Le critère 2.4 rejoint la [recommandation n°4 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=4) du [GR491](https://gr491.isit-europe.org/) (INR), « Réduire les effets d'obsolescence », que cite aussi le [critère 2.2](../2-2_anciens-terminaux/) pour le matériel : la plage de rétro-compatibilité visée est-elle définie ? Ici appliquée aux versions logicielles plutôt qu'au matériel, la question devient : jusqu'à quelle ancienneté de navigateur ou d'OS le service reste-t-il garanti fonctionnel, et cette limite est-elle documentée ?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Le chapitre [« Tester, évaluer et maintenir »](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/8-tester-evaluer-et-maintenir) du guide des Designers Éthiques mentionne explicitement ce critère, dans la continuité directe du [critère 2.2](../2-2_anciens-terminaux/) : « il conviendra aussi au critère 2.4 de tester sur de vieilles versions de navigateurs et systèmes d'exploitation ». Le même effort de test sur matériel ancien (2.2) doit donc être complété par un test sur **versions logicielles anciennes**, les deux dimensions (matériel et logiciel) pouvant diverger : un terminal ancien peut faire tourner un navigateur à jour, et inversement.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) demandent, dans [**« {{< lang en >}}Provide cross-platform compatibility support{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), de maintenir la compatibilité « {{< lang en >}}for as long as reasonably possible{{< /lang >}} », tant que les composants encore utilisés respectent les exigences de sécurité et d'exploitation. Elles demandent aussi d'indiquer si une mise à jour est majeure, au risque de dégrader les performances, ou si elle corrige seulement des défauts ou des failles (« {{< lang en >}}smaller updates that fix issues or improve security{{< /lang >}} »).

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) liste ses versions minimales et leur date de sortie : « Le service numérique, sous forme d'application web, s'affiche correctement sur les navigateurs suivants : Firefox 109.0 (janvier 2023) ou supérieur, Chrome/Chromium/Edge 110.0 (janvier 2023) ou supérieur (TODO a vérifier), Safari 14.1 (Avril 2021) ou supérieur, c'est-à-dire sur des ordinateurs Apple datant de 2012 ou au-delà. » La note « TODO a vérifier » était justifiée : d'après les données de MDN, Chrome 110 et Edge 110 sont sortis les 7 et 9 février 2023. Les critères ayant été évalués le 17 janvier 2025, seul Firefox 109, sorti le 17 janvier 2023, a exactement les deux ans demandés ; Chrome et Edge 110 en ont un peu moins. La mention de Safari relie la version du navigateur à l'âge du terminal (des Mac de 2012), comme le [critère 2.2](../2-2_anciens-terminaux/).

La [déclaration d'écoconception de « Les entreprises s'engagent »](https://lesentreprises-sengagent.gouv.fr/eco-conception) (dernière mise à jour le 25 novembre 2022) va au-delà du minimum exigé par ce critère : « Le service supporte toutes les versions navigateurs qui ont moins de **5 ans** et qui couvrent plus de 0,2 % des parts de marché en France » — soit deux fois et demie la rétro-compatibilité minimale de deux ans demandée par le RGESN. Cette déclaration suit la version 1 du référentiel (2022).

Le [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole, sur la v2 du RGESN) marque ce critère « Validé » en renvoyant à une liste de navigateurs publiée dans ses mentions légales : Google Chrome 63+, Internet Explorer 9+, Microsoft Edge 16+, Mozilla Firefox 52+, Firefox Quantum ESR 60+, Safari 11+. Ces versions datent de 2011 à 2018, et Microsoft ne maintient plus Internet Explorer depuis juin 2022 : une telle liste doit dire quand et comment elle a été testée, puisque le moyen de test demande de vérifier les fonctionnalités critiques.

[Alt Impact](https://altimpact.fr/ecoconception-du-site/) (site porté par l'ADEME, audit Conserto) formule sa politique sous forme de règle plutôt que de liste figée — « compatibilité avec les navigateurs années N à N-3 » — validée avec [BrowserStack](https://www.browserstack.com/) sur des configurations réelles, jusqu'à un cas extrême : **Windows XP avec Chrome 49 ou Opera 36**, jugé compatible avec des PC de 15 ans et plus. L'audit note cependant une limite : le calculateur d'empreinte carbone intégré montre une faiblesse de performance sous contrainte CPU réduite, ce qui illustre qu'une compatibilité large côté navigateur ne garantit pas à elle seule une bonne performance sur tous les composants de la page.

L'[analyse de cycle de vie de la messagerie Treebal](https://gauthierroussilhe.com/book/treebal/CONCLUSION.html) (Eric Fourboul et Gauthier Roussilhe pour Treebal, 2021-2022) décrit une cause d'incompatibilité moins visible. Un système qui ne reçoit plus de mises à jour garde la même liste de certificats racines. Quand l'un d'eux expire, les connexions HTTPS échouent, alors que l'application elle-même fonctionnerait encore. Treebal embarque donc dans son application mobile les certificats racines dont elle a besoin. L'étude recommande de pérenniser ce type de pratique, avec la rétrocompatibilité et les solutions de repli. Le [critère 2.2](../2-2_anciens-terminaux/) donne le gain qu'elle chiffre pour la durée de vie des smartphones.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Responsable IT, Développeur

- le [critère 2.2](../2-2_anciens-terminaux/) (anciens terminaux) : les deux critères se testent ensemble ;
- le [critère 1.9](../../strategie/1-9_technologies-standard/) (technologies standard) : les standards restent pris en charge par les anciennes versions ;
- le [critère 5.1](../../contenus/5-1_format-images/) (format des images) : un format récent demande une solution de repli ;
- le [critère 3.4](../../architecture/3-4_mises-a-jour-correctives/) (mises à jour correctives des équipements) : la durée pendant laquelle un système reçoit encore des correctifs.

{{% /tab %}}
{{< /tabs >}}
