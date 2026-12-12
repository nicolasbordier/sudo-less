---
weight: 600
title: "3.6 - Mises à jour incrémentielles"
description: "Critère 3.6 du RGESN : pourquoi et comment proposer des mises à jour incrémentielles plutôt que de remplacer tout le code du service à chaque mise à jour."
icon: "difference"
date: "2026-07-15T00:00:00+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique propose-t-il les mises à jour incrémentielles, afin de ne pas remplacer tout le code à chaque mise à jour ?

{{< table "table-borderless" >}}
|  |
| ---: |
| Version 2. Dernière mise à jour le 24 septembre 2024 |
{{< /table >}}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type**  | `Architecture` |
| **Critère**  | `3.6` |
| **Phase** | `Conception` |
| **Priorité** | `Modéré` |
| **Difficulté** | `Moyen` |
| **Applicabilité** | `N/A si le service numérique ne propose pas de mise à jour` |
| **Métiers concernés** | `Architecte Logiciel` `Porteur de projet` `Responsable Qualité` `Responsable RSE/Numérique soutenable` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.6/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

La mise à jour des applications peut consommer beaucoup de données si l'ensemble du code du service numérique est mis à jour. Ce critère vise à réduire drastiquement la quantité de données nécessaire pour une mise à jour. Cela implique de limiter les mises à jour aux ajouts incrémentaux.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Favoriser les mises à jour incrémentielles (seules les données modifiées sont transférées) ou la séparation du code binaire en petites entités qui ne sont téléchargées que si leur code a changé. L'objectif est de ne pas remplacer tout le code du programme à chaque fois qu'une mise à jour est livrée.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Il faut utiliser, lorsque cela est possible, un mécanisme de mise à jour qui ne nécessite pas de remplacer tout le code du programme à chaque mise à jour. Le cas échéant, il est possible de proposer une mise à jour complète du code du programme pour les fonctionnalités de « réinitialisation » ou « d'autoréparation ». Le critère est validé si les mises à jour incrémentielles sont favorisées pour le service numérique, en dehors des fonctionnalités de « réinitialisation » et « d'autoréparation ».

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable Qualité`

**1. Mesurer ce qu'une mise à jour fait retélécharger.** Pour un service web, un visiteur qui revient ne retélécharge que les fichiers dont l'adresse a changé, si leur nom contient une empreinte de leur contenu (`app.33cc.js`) et s'ils sont mis en cache longtemps ([critère 6.2](../../frontend/6-2_cache-navigateur/)). Comparer les fichiers produits par deux versions successives donne la taille du différentiel :

```sh
(cd v1/dist && find . -type f -exec sha256sum {} + | sort) > v1.txt
(cd v2/dist && find . -type f -exec sha256sum {} + | sort) > v2.txt
comm -13 v1.txt v2.txt | awk '{ print $2 }' | (cd v2/dist && xargs du -cb) | tail -1
```

La dernière ligne donne le total, en octets avant compression, des fichiers nouveaux ou modifiés, à rapporter au poids de `v2/dist`. Si une petite correction change presque tous les fichiers, la cause est souvent un fichier unique qui regroupe tout le code : séparer les dépendances, qui changent rarement, du code de l'application avec l'option de découpage (*chunks*) du bundler.

**2. Ordonner les couches des images de conteneur.** Une image ([Docker](https://docs.docker.com/build/cache/), OCI) est un empilement de couches immuables, chacune identifiée par une somme de contrôle : seules les couches modifiées sont reconstruites, envoyées au registre et retéléchargées par les serveurs. Les placer de la moins à la plus souvent modifiée :

```dockerfile
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
```

Une modification du code ne reconstruit et ne transfère que la dernière couche ; les dépendances ne sont réinstallées que si `requirements.txt` change. Sur un serveur qui exécute déjà la version précédente, `docker pull` ne télécharge que les couches absentes (« Pull complete ») : si toutes le sont à chaque version, l'ordre est à revoir.

**3. Découper les applications installées**, sur mobile avec les mécanismes des magasins ([« Mises à jour applicatives (mobile) »](#complement-mises-a-jour-applicatives-mobile)), sur poste de travail avec un différentiel binaire ([« Mises à jour logicielles »](#complement-mises-a-jour-logicielles-navigateurs-desktop)).

**4. Réserver le téléchargement complet à la réinitialisation**, seule exception admise par le moyen de test : une fonction explicite « réinitialiser » ou « réparer », qui vide le cache ou réinstalle tout, et jamais le comportement par défaut d'une mise à jour.

**5. Documenter** dans la déclaration d'écoconception le mécanisme retenu pour chaque canal (web, conteneurs, mobile, poste de travail) et la part retéléchargée lors de la dernière version. Par exemple, pour un service fictif : « la version 2.5 a fait retélécharger 180 Ko sur 1,2 Mo, soit 15 % ».

{{% /tab %}}

{{% tab tabName="Mises à jour applicatives (mobile)" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Porteur de projet`

Les deux principaux magasins d'applications mobiles ont chacun développé un mécanisme de découpage du binaire qui illustre concrètement la « séparation du code binaire en petites entités » demandée par le critère :

- **Android** — le format [Android App Bundle](https://developer.android.com/guide/app-bundle) (obligatoire pour les nouvelles applications publiées sur Google Play depuis août 2021, à la place de l'APK monolithique) permet à Google Play de générer et servir des **APK optimisés par appareil** (architecture processeur, densité d'écran, langue), puis d'utiliser le [Play Feature Delivery](https://developer.android.com/guide/playcore/feature-delivery) pour ne télécharger certains modules qu'à la demande (installation conditionnelle ou différée). Lors d'une mise à jour, Google Play calcule en plus un **patch delta** entre la version installée et la nouvelle version : seules les portions binaires modifiées sont retransmises, au lieu de l'APK complet. À son lancement en 2018, Google annonçait une réduction de taille de **23 % pour LinkedIn** et de **35 % pour Twitter** ([TechCrunch](https://techcrunch.com/2018/05/08/googles-new-android-app-bundles-promise-to-make-apps-radically-smaller/)). En 2021, une application publiée en App Bundle pesait en moyenne **15 %** de moins qu'un APK universel ([Google](https://android-developers.googleblog.com/2021/06/the-future-of-android-app-bundles-is.html)).
- **iOS** — le mécanisme d'[« App Thinning »](https://help.apple.com/xcode/mac/current/en.lproj/devbbdc5ce4f.html) d'Apple combine deux techniques pertinentes pour ce critère : le **Slicing**, qui ne délivre à chaque appareil que les ressources correspondant à sa configuration (résolution d'écran, architecture) plutôt qu'un binaire universel contenant toutes les variantes, et les **On-Demand Resources**, qui permettent de ne télécharger certains contenus (niveaux de jeu, assets volumineux) qu'au moment où l'utilisateur en a effectivement besoin, sans attendre une mise à jour complète de l'application.

Dans les deux cas, le principe est le même que celui demandé par le critère : plus le binaire est découpé finement en amont, plus une mise à jour ultérieure peut se limiter aux seules entités réellement modifiées.

{{% /tab %}}

{{% tab tabName="Mises à jour logicielles (navigateurs, desktop)" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable RSE/Numérique soutenable`

Pour les logiciels installés sur poste de travail, le cas le plus documenté est celui du **différentiel binaire** (binary diffing) : un patch qui ne contient que les octets modifiés entre deux versions d'un exécutable, au lieu du binaire complet.

[**Courgette**](https://www.chromium.org/developers/design-documents/software-updates-courgette/), l'algorithme développé par Google pour les mises à jour de Chrome, améliore l'algorithme générique [bsdiff](https://www.daemonology.net/bsdiff/) : il désassemble d'abord le code exécutable pour normaliser les adresses relatives, puis calcule le différentiel. Sur l'exemple documenté par [le blog Chromium](https://blog.chromium.org/2009/07/smaller-is-faster-and-safer-too.html), le patch est passé de **6,7 % de la taille du binaire complet avec bsdiff seul à 0,76 % avec Courgette**, soit environ 9 fois moins. Le code de Chromium contient aujourd'hui son successeur, [Zucchini](https://chromium.googlesource.com/chromium/src/+/HEAD/components/zucchini/README.md), conçu pour le même usage.

Ce mécanisme correspond directement à la première option citée dans la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du critère : des « mises à jour incrémentielles » où « seules les données modifiées sont transférées », par opposition à la séparation du binaire en modules indépendants (approche illustrée par [« Mises à jour applicatives (mobile) »](#complement-mises-a-jour-applicatives-mobile)).

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable RSE/Numérique soutenable`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 11 décembre 2026) n'ont pas de fiche dédiée aux mécanismes de mise à jour, mais la recommandation [**« Modularize bandwidth-heavy components »**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components) recoupe le principe de fond du critère : « Split large or bandwidth-heavy components into smaller modules that load only when needed. Avoid excessive splitting, as it can increase overhead, reduce caching efficiency, and make code harder to maintain. »

Le W3C vise le chargement initial, le critère 3.6 les mises à jour, mais le découpage sert les deux : un code découpé en modules indépendants ne fait retransférer que les modules modifiés, comme avec Android App Bundle ou iOS App Thinning ([« Mises à jour applicatives (mobile) »](#complement-mises-a-jour-applicatives-mobile)). La mise en garde contre un découpage excessif vaut aussi pour les mises à jour : chaque module ajoute une requête et une version à suivre.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non applicable »**, sans autre justification. La case « Applicabilité » n'exclut pourtant que les services sans mises à jour. FACE est une application web monopage, écrite avec Angular ([critère 3.1](../3-1_architecture-composants/#plus-loin-retours-dexperiences)) : à chaque déploiement, les navigateurs de ses utilisateurs retéléchargent les fichiers modifiés, ce qui est le cas web de l'étape 1 de la [« Mise en œuvre »](#complement-mise-en-oeuvre). La déclaration pouvait indiquer si ces fichiers portent une empreinte de leur contenu, ce qui limite le retéléchargement aux seuls fichiers modifiés.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable Qualité`

- le [critère 3.5](../3-5_dissociation-mises-a-jour/) (dissociation des mises à jour) : la **nature** de la mise à jour, corrective ou évolutive, quand le 3.6 porte sur le **volume** transféré ;
- le [critère 6.2](../../frontend/6-2_cache-navigateur/) (cache navigateur) : des fichiers mis en cache et nommés d'après leur contenu, pour qu'un déploiement ne fasse retélécharger que ceux qui changent ;
- le [critère 3.4](../3-4_mises-a-jour-correctives/) (mises à jour correctives des équipements) : des correctifs fournis pendant toute la durée de vie de l'équipement, que les mises à jour incrémentielles rendent moins lourds.

{{% /tab %}}
{{< /tabs >}}
