---
weight: 600
title: "3.6 - Mises à jour incrémentielles"
description: "Critère 3.6 du RGESN : pourquoi et comment proposer des mises à jour incrémentielles plutôt que de remplacer tout le code du service à chaque mise à jour."
icon: "difference"
date: "2026-07-15T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique propose-t-il les mises à jour incrémentielles, afin de ne pas remplacer tout le code à chaque mise à jour ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Architecture |
| **Critère** | 3.6 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service numérique ne propose pas de mise à jour |
| **Métiers concernés** | Architecte Logiciel, Porteur de projet, Responsable Qualité, Responsable RSE/Numérique soutenable |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.6/ |
{{< /table >}}

---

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

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Responsable Qualité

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

Profil(s) métier concerné(s) : Architecte Logiciel, Porteur de projet

Les deux principaux magasins d'applications mobiles ont chacun développé un mécanisme de découpage du binaire qui illustre concrètement la « séparation du code binaire en petites entités » demandée par le critère :

- **Android** : le format [Android App Bundle](https://developer.android.com/guide/app-bundle), obligatoire pour les nouvelles applications publiées sur Google Play depuis août 2021, permet à Google Play de servir à chaque appareil un APK limité à son processeur, à sa densité d'écran et à sa langue ; [Play Feature Delivery](https://developer.android.com/guide/playcore/feature-delivery) ne télécharge certains modules qu'à la demande. Pour une mise à jour, Google Play n'envoie qu'un correctif entre la version installée et la nouvelle. Depuis le correctif fichier par fichier introduit en 2016, une mise à jour pèse en moyenne **65 % de moins** que l'application complète, contre 47 % avec bsdiff ([Google](https://android-developers.googleblog.com/2016/12/saving-data-reducing-the-size-of-app-updates-by-65-percent.html)).
- **iOS** : l'[« {{< lang en >}}App Thinning{{< /lang >}} »](https://help.apple.com/xcode/mac/current/en.lproj/devbbdc5ce4f.html) d'Apple ne livre à chaque appareil que les ressources de sa configuration (résolution d'écran, architecture), au lieu d'un binaire universel. Les **On-Demand Resources**, qui téléchargeaient certains contenus seulement au moment où l'utilisateur en avait besoin, ont été déclarées en voie d'abandon à la WWDC 2025, au profit de [Background Assets](https://developer.apple.com/videos/play/wwdc2025/325/), qui suit le même principe.

Dans les deux cas, le principe est le même que celui demandé par le critère : plus le binaire est découpé finement en amont, plus une mise à jour ultérieure peut se limiter aux seules entités réellement modifiées.

{{% /tab %}}

{{% tab tabName="Mises à jour logicielles (navigateurs, desktop)" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Responsable RSE/Numérique soutenable

Pour les logiciels installés sur poste de travail, le cas le plus documenté est celui du **différentiel binaire** (binary diffing) : un patch qui ne contient que les octets modifiés entre deux versions d'un exécutable, au lieu du binaire complet.

[**Courgette**](https://www.chromium.org/developers/design-documents/software-updates-courgette/), l'algorithme développé par Google pour les mises à jour de Chrome, améliore l'algorithme générique [bsdiff](https://www.daemonology.net/bsdiff/) : il désassemble d'abord le code exécutable pour normaliser les adresses relatives, puis calcule le différentiel. Sur l'exemple documenté par [le blog Chromium](https://blog.chromium.org/2009/07/smaller-is-faster-and-safer-too.html), le patch est passé de **6,7 % de la taille du binaire complet avec bsdiff seul à 0,76 % avec Courgette**, soit environ 9 fois moins. Le code de Chromium contient aujourd'hui son successeur, [Zucchini](https://chromium.googlesource.com/chromium/src/+/HEAD/components/zucchini/README.md), conçu pour le même usage.

Ce mécanisme correspond directement à la première option citée dans la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du critère : des « mises à jour incrémentielles » où « seules les données modifiées sont transférées », par opposition à la séparation du binaire en modules indépendants (approche illustrée par [« Mises à jour applicatives (mobile) »](#complement-mises-a-jour-applicatives-mobile)).

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Responsable RSE/Numérique soutenable

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) n'ont pas de fiche dédiée aux mécanismes de mise à jour, mais la recommandation [**« {{< lang en >}}Modularize bandwidth-heavy components{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#modularize-bandwidth-heavy-components) recoupe le principe de fond du critère : « {{< lang en >}}Split large or bandwidth-heavy components into smaller modules that load only when needed. Avoid excessive splitting, as it can increase overhead, reduce caching efficiency, and make code harder to maintain.{{< /lang >}} »

Le W3C vise le chargement initial, le critère 3.6 les mises à jour, mais le découpage sert les deux : un code découpé en modules indépendants ne fait retransférer que les modules modifiés, comme avec Android App Bundle ou iOS App Thinning ([« Mises à jour applicatives (mobile) »](#complement-mises-a-jour-applicatives-mobile)). La mise en garde contre un découpage excessif vaut aussi pour les mises à jour : chaque module ajoute une requête et une version à suivre.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non applicable »**, sans autre justification. La case « Applicabilité » n'exclut pourtant que les services sans mises à jour. FACE est une application web monopage, écrite avec Angular ([critère 3.1](../3-1_architecture-composants/#plus-loin-retours-dexperience)) : à chaque déploiement, les navigateurs de ses utilisateurs retéléchargent les fichiers modifiés, ce qui est le cas web de l'étape 1 de la [« Mise en œuvre »](#complement-mise-en-oeuvre). La déclaration pouvait indiquer si ces fichiers portent une empreinte de leur contenu, ce qui limite le retéléchargement aux seuls fichiers modifiés.

Trois autres services web montrent que la déclaration et le fonctionnement réel ne coïncident pas toujours. Constats du 13 décembre 2026 :

- [Les e-novateurs](https://les-enovateurs.com/eco-conception) jugent que le critère « ne s'adresse pas à un service web » et le marquent « Non applicable ». Pourtant Next.js nomme leurs fichiers d'après leur contenu (`/_next/static/css/bde73138bb0390cb.css`) et les sert avec `Cache-Control: public, max-age=31536000, immutable` : un lecteur ne retélécharge que ce qui a changé.
- [DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) ne traite pas le critère, alors que ses fichiers suivent le même principe (`/build/app.69ef393d.css`, mis en cache un an).
- Le [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le valide, ses mises à jour étant selon lui incrémentielles « comme pour la plupart des sites web ». Ses fichiers ne portent pourtant qu'un numéro de version (`jquery.min.js?ver=3.7.1`) et arrivent sans `Cache-Control` ni `Expires` : le navigateur doit deviner combien de temps les garder. Sa déclaration le reconnaît au [critère 6.2](../../frontend/6-2_cache-navigateur/) : « Le cache côté client n'est pas mis en place. »

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Responsable Qualité

- le [critère 3.5](../3-5_dissociation-mises-a-jour/) (dissociation des mises à jour) : la **nature** de la mise à jour, corrective ou évolutive, quand le 3.6 porte sur le **volume** transféré ;
- le [critère 6.2](../../frontend/6-2_cache-navigateur/) (cache navigateur) : des fichiers mis en cache et nommés d'après leur contenu, pour qu'un déploiement ne fasse retélécharger que ceux qui changent ;
- le [critère 3.4](../3-4_mises-a-jour-correctives/) (mises à jour correctives des équipements) : des correctifs fournis pendant toute la durée de vie de l'équipement, que les mises à jour incrémentielles rendent moins lourds.

{{% /tab %}}
{{< /tabs >}}
