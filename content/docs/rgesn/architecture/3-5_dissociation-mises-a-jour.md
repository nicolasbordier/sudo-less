---
weight: 500
title: "3.5 - Dissociation des mises à jour correctives et évolutives"
description: "Critère 3.5 du RGESN : pourquoi et comment dissocier les mises à jour correctives des mises à jour évolutives, avec changelog et politique de support à long terme."
icon: "manage_history"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique propose-t-il d'installer des mises à jour correctives indépendamment des mises à jour évolutives de façon transparente ?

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
| **Critère**  | `3.5` |
| **Phase** | `Conception` |
| **Priorité** | `Modéré` |
| **Difficulté** | `Moyen` |
| **Applicabilité** | `N/A si le service numérique ne propose pas de mises à jour évolutives (non essentielles)` |
| **Métiers concernés** | `Architecte Logiciel` `Porteur de projet` `Responsable Qualité` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.5/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Depuis l'ordonnance n° 2021-1247 en date du 29 septembre 2021 relative à la garantie légale de conformité pour les biens, les contenus numériques et les services numériques, le Code de la consommation prévoit plusieurs obligations concernant les mises à jour logicielles afin de garantir la réception des mises à jour nécessaires à la conformité des biens pendant toute la durée de garantie légale de conformité (deux ans ou plus), ou toute la durée du contrat si la fourniture du bien est garantie au-delà de deux ans. Par ailleurs, plusieurs obligations sont définies pour les vendeurs concernant les mises à jour non nécessaires à la conformité du bien en termes d'information au consommateur et de possibilité de refus et de désinstallation de la mise à jour par ce dernier.

Dans la continuité de ces dispositions, l'objectif de ce critère est donc de limiter la contribution à l'obsolescence des équipements en permettant à l'utilisateur d'opter uniquement pour les mises à jour nécessaires au bon fonctionnement, à la sécurité et à la conformité du service ou de l'appareil. Cette dissociation peut aussi éviter l'ajout de fonctionnalités « de confort » pouvant être inutilisables sur son appareil ou exiger des ressources matérielles ou informatiques supplémentaires susceptibles de favoriser une obsolescence rapide des terminaux.

Ce critère vise également à promouvoir les politiques de support à long terme (« long-term support ») et le fonctionnement du service numérique sur des systèmes d'exploitation d'ancienne génération. Il s'agira également d'accroître la transparence de l'information sur le type de mises à jour installées et de prévenir les risques d'**obésiciel** (ce terme désigne la surallocation de ressources systèmes ou matérielles pour un service, en particulier avec l'inclusion de nouvelles versions ou de fonctionnalités qui ne sont pas indispensables).

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Ce critère est en particulier pertinent pour un service numérique de type API / composants / bibliothèque / framework / outils open source et plus rarement pour un service destiné à des utilisateurs finals.

Il est possible d'installer de façon dissociée les mises à jour correctives, ou toute autre mise à jour essentielle à la conformité et à la sécurité du service numérique ou du terminal de l'utilisateur, et les mises à jour évolutives qui ne sont pas nécessaires à la conformité du bien.

Par ailleurs, la fréquence des mises à jour évolutives non nécessaires doit être suivie. Si la nature du service le permet, il convient de laisser la possibilité d'installer les mises à jour correctives indépendamment des mises à jour évolutives, sur demande de l'utilisateur.

De façon générale, les mises à jour évolutives ne doivent pas empêcher le service numérique de fonctionner sur toute la durée de maintenance des systèmes d'exploitation supportés (sous réserve d'absence de contraintes techniques ou de sécurité). La transparence des changements effectués doit être garantie avec la mise à disposition d'un journal de modifications (ou changelog). De plus, une stratégie de gestion de versions optimale devrait être encouragée, avec par exemple la proposition de versions « long-term support ».

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Pour valider ce critère :

- Indiquer, dans la description des mises à jour d'une application (changelog ou journal des modifications), s'il s'agit d'une mise à jour de sécurité/maintenance (« corrective ») ou s'il s'agit d'une mise à jour évolutive ajoutant des fonctionnalités.
- S'assurer que les mises à jour évolutives non essentielles à la conformité du service n'empêchent pas le service de fonctionner pendant toute la durée de maintenance des systèmes d'exploitation supportés.
- Garantir, lorsque cela est possible, la possibilité d'installer de façon dissociée les mises à jour essentielles à la conformité et à la sécurité du service numérique ou du terminal de l'utilisateur aux mises à jour évolutives non nécessaires à la conformité du bien.
- Si possible, vérifier la présence d'une stratégie de gestion des versions du service visant à l'optimisation des mises à jour à effectuer, avec par exemple la fourniture de versions du service « Long-term support ».

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable Qualité`

**1. Classer chaque modification dès le commit.** La convention [Conventional Commits](https://www.conventionalcommits.org/fr/v1.0.0/) préfixe chaque message : `fix:` pour une correction, `feat:` pour une fonctionnalité, `BREAKING CHANGE` pour une rupture de compatibilité. Ces préfixes correspondent aux niveaux du [« Semantic Versioning »](#complement-semantic-versioning) : `fix` donne une version PATCH, `feat` une version MINOR. Des outils comme [release-please](https://github.com/googleapis/release-please) ou [semantic-release](https://github.com/semantic-release/semantic-release) en déduisent le numéro de version et génèrent le [« Changelog »](#complement-changelog), corrections et nouveautés séparées : le premier point du moyen de test est rempli sans saisie manuelle.

**2. Publier les correctifs sans les évolutions.** Garder une branche de maintenance pour la dernière version mineure et y reporter chaque correction :

```sh
git switch maintenance/2.4
git cherry-pick 3f2c1ab
git tag v2.4.8
```

L'utilisateur qui reste en 2.4 reçoit la correction sans les fonctionnalités de la 2.5. Côté dépendances, une contrainte comme `~2.4.0` (npm) n'accepte que les versions correctives de la 2.4 : c'est l'installation dissociée demandée par le critère.

**3. Annoncer à l'avance le retrait d'une fonctionnalité d'API**, pour que les clients ne soient pas forcés de suivre toutes les évolutions. Les en-têtes `Deprecation` ([RFC 9745](https://www.rfc-editor.org/rfc/rfc9745)) et `Sunset` ([RFC 8594](https://www.rfc-editor.org/rfc/rfc8594)) indiquent, dans chaque réponse, à partir de quand un point d'accès est déprécié et à quelle date il disparaîtra :

```http
Deprecation: @1798761600
Sunset: Fri, 31 Dec 2027 23:59:59 GMT
Link: <https://exemple.fr/docs/migration-v3>; rel="deprecation"
```

**4. Suivre la fréquence des évolutions**, comme le demande la mise en œuvre. Avec la convention de l'étape 1, une commande suffit :

```sh
git log --since=2026-01-01 --format=%s | grep -oE '^(feat|fix)' | sort | uniq -c
```

Une forte hausse des `feat` d'une année à l'autre est un signal d'obésiciel à examiner lors de la revue d'écoconception ([critère 1.4](../../strategie/1-4_revue-ecoconception/)).

**5. Tester chaque version sur la plus ancienne plateforme supportée**, puisque les évolutions ne doivent pas empêcher le service de fonctionner pendant toute la durée de maintenance des systèmes supportés : ajouter cette version à la matrice de l'intégration continue ([critère 2.4](../../specifications/2-4_anciennes-versions-os/#complement-mise-en-oeuvre)).

**6. Documenter la politique de versions** dans la déclaration d'écoconception et la documentation du projet : les versions qui reçoivent encore des correctifs, jusqu'à quand (voir [« Support à long terme (LTS) »](#complement-support-a-long-terme-lts)) et comment ne recevoir que les correctifs. Par exemple, pour un service fictif :

| Version | Statut | Correctifs jusqu'au |
|---|---|---|
| 3.x | actuelle | sortie de la 4.0 |
| 2.4 | maintenance | 31/12/2027 |
| 2.3 et avant | fin de vie | — |

{{% /tab %}}

{{% tab tabName="Semantic Versioning" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable Qualité`

Pour les API, bibliothèques et frameworks que vise en priorité le critère, la convention de numérotation de référence est le [Semantic Versioning](https://semver.org/lang/fr/) (SemVer), `MAJOR.MINOR.PATCH`, suivie par npm et la plupart des gestionnaires de paquets :

- **PATCH** (ex. 2.1.3 → 2.1.4) : correction de bug rétrocompatible, sans nouvelle fonctionnalité — c'est la « mise à jour corrective » du critère.
- **MINOR** (ex. 2.1.4 → 2.2.0) : ajout de fonctionnalité rétrocompatible — une « mise à jour évolutive » qui ne casse rien d'existant.
- **MAJOR** (ex. 2.2.0 → 3.0.0) : changement non rétrocompatible.

L'utilisateur, ou son gestionnaire de dépendances, distingue ainsi une mise à jour corrective d'une évolutive **par le seul numéro de version** : c'est ce qui rend possible l'installation dissociée.

{{% /tab %}}

{{% tab tabName="Changelog" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Porteur de projet`

Le critère demande explicitement un « journal de modifications (changelog) ». [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/) est la convention la plus largement adoptée pour structurer ce document : chaque version y liste ses changements sous des catégories fixes — `Ajouté`, `Modifié`, `Déprécié`, `Supprimé`, `Corrigé`, `Sécurité` — la catégorie `Corrigé`/`Sécurité` correspondant directement aux mises à jour correctives du critère, les autres aux mises à jour évolutives.

L'utilisateur voit ainsi, pour chaque version, si elle ne contient que des corrections et peut s'installer sans changement de comportement.

{{% /tab %}}

{{% tab tabName="Support à long terme (LTS)" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable Qualité`

Le critère encourage explicitement les « versions long-term support ». Cette politique se traduit très différemment d'un langage ou runtime à l'autre, à connaître avant de calquer une politique de version sur un seul exemple :

| Langage / Runtime | Politique de support | Détail |
|---|---|---|
| [Node.js](https://nodejs.org/en/about/previous-releases) | LTS explicite | Jusqu'à Node.js 26, une version majeure tous les 6 mois, dont une sur deux devient **LTS** : elle ne reçoit plus de fonctionnalités, seulement des correctifs de sécurité et de bugs, pendant **30 mois**. À partir de Node.js 27 (avril 2027), le projet [ne publie plus qu'une version majeure par an](https://nodejs.org/en/blog/announcements/evolving-the-nodejs-release-schedule), qui devient LTS en octobre : Node.js 27 recevra des correctifs jusqu'en avril 2030. Dans les deux cas, une cible stable sur laquelle ne recevoir que des mises à jour correctives. |
| [Java](https://www.oracle.com/java/technologies/java-se-support-roadmap.html) | LTS explicite | Une version LTS tous les 2 ans (8, 11, 17, 21, 25…) avec un support à paliers : 5 ans de correctifs (Premier Support), +3 ans supplémentaires (Extended Support), puis un support illimité mais sans correctif (Sustaining Support). |
| [Python](https://devguide.python.org/versions/) | Support équivalent, sans le nom « LTS » | Chaque version bénéficie d'un cycle de 5 ans normalisé par [PEP 602](https://peps.python.org/pep-0602/) : 2 ans de correctifs de bugs, puis 3 ans supplémentaires en corrections de sécurité uniquement. |
| C / C++ | Pas de LTS au niveau du langage | Une norme ISO (C++17, C++20, C++23…) n'est **jamais dépréciée ni mise en fin de vie** en tant que telle — la notion de support à long terme s'applique au **compilateur** (GCC, Clang…) ou à la distribution qui le fournit, pas au standard lui-même. Vérifier le [statut de support C++ de GCC](https://gcc.gnu.org/projects/cxx-status.html), pas une hypothétique « version LTS du C++ ». |
| [Rust](https://github.com/rust-lang/rfcs/pull/2483) | Aucun LTS | Une version stable toutes les 6 semaines, et seule la dernière est supportée. Une RFC proposant un canal LTS a été discutée mais jamais adoptée. Les *editions* (2015, 2018, 2021, 2024) ne sont pas un support dans la durée : elles évitent de casser la compatibilité, sans recevoir de correctifs propres. |
| [Go](https://go.dev/doc/devel/release) | Aucun LTS | Politique différente de Rust pour un résultat similaire : **les deux dernières versions majeures** sont supportées en permanence (nouvelle version majeure tous les 6 mois, donc environ 1 an de support glissant par version), avec des correctifs de sécurité mineurs (1.26.1, 1.26.2…). Pas de branche LTS séparée : l'équipe Go encourage explicitement la mise à jour continue plutôt qu'un engagement de support long sur une version figée. |

Le même principe existe aussi au niveau des systèmes d'exploitation, avec là encore des politiques très variées :

| Système d'exploitation | Politique de support | Détail |
|---|---|---|
| [Ubuntu](https://ubuntu.com/about/release-cycle) | LTS explicite | Une version LTS tous les deux ans, avec **5 ans de mises à jour de sécurité** (extensible à 10 ans via Ubuntu Pro), contre 9 mois seulement pour une version standard. |
| [Debian](https://www.debian.org/releases/) | LTS explicite, à paliers | Une version stable tous les ~2 ans : **3 ans** de support standard par l'équipe sécurité Debian, puis **2 ans** supplémentaires de LTS assurés par une équipe de volontaires/entreprises distincte, et enfin une **Extended LTS (ELTS)** commerciale (via [Freexian](https://www.freexian.com/lts/extended/)) qui peut porter le total à 10 ans. |
| [RHEL](https://access.redhat.com/support/policy/updates/errata) | LTS le plus long du marché | Cycle de **10 ans** en 3 phases (Full Support, Maintenance Support, Extended Life Phase), extensible via l'add-on **Extended Life Cycle Support (ELS)** de 1 à 3 ans supplémentaires — jusqu'à 14 ans de couverture cumulée sur certaines versions mineures. |
| [Windows](https://learn.microsoft.com/en-us/windows/whats-new/ltsc/overview) | Deux canaux distincts | Le canal grand public (General Availability Channel) reçoit une mise à jour de fonctionnalités par an, supportée 2 à 3 ans. Le canal **LTSC** (Long-Term Servicing Channel), réservé aux systèmes spécialisés (matériel médical, caisses enregistreuses, guichets automatiques), ne reçoit aucune mise à jour de fonctionnalités mais un support figé de **5 ans** (10 ans pour la variante IoT). |
| macOS | Pas de politique LTS publiée | Apple ne publie **aucun engagement officiel de durée de support** — une nouvelle version majeure par an, avec des correctifs de sécurité généralement maintenus sur les **deux versions précédentes** en plus de la dernière (donc ~3 ans de facto), sans annonce publique de fin de support ni garantie contractuelle (suivi communautaire via [endoflife.date](https://endoflife.date/macos)). |

Le signal à retenir : une politique « LTS » n'est pas un standard universel — elle doit être définie et documentée pour le langage/framework/OS réellement utilisé, plutôt que supposée par analogie avec Node.js ou Ubuntu.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable Qualité`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 11 décembre 2026) recoupent ce critère dans la fiche [**« Provide cross-platform compatibility support »**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), critère de succès « Maintaining compatibility » :

- « Clearly explain whether updates are major changes that may affect performance or smaller updates that fix issues or improve security » : c'est le premier point du [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle), le journal des modifications qui sépare corrections et évolutions ;
- « Maintain compatibility for as long as reasonably possible » : c'est le deuxième point, des évolutions qui n'empêchent pas le service de fonctionner pendant la durée de maintenance des systèmes supportés.

Les WSG ne demandent ni l'installation dissociée des correctifs ni de versions à support long.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non applicable »**, sans autre justification. La case « Applicabilité » ne prévoit pourtant cette exclusion que pour un service qui ne propose pas de mises à jour évolutives, et la déclaration ne dit pas que FACE n'en reçoit plus. La [« Mise en œuvre »](#rgesn-mise-en-oeuvre) indique seulement que le critère concerne « plus rarement » un service destiné aux utilisateurs finals. Pour un service web, l'installation dissociée n'a guère de sens, puisque le navigateur charge toujours la dernière version. Le premier point du [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) reste en revanche applicable : un journal des modifications qui indique, pour chaque version, s'il s'agit d'une correction ou d'une évolution.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable Qualité`

- le [critère 3.4](../3-4_mises-a-jour-correctives/) (mises à jour correctives des équipements) : la durée pendant laquelle les correctifs sont fournis ;
- le [critère 3.6](../3-6_mises-a-jour-incrementielles/) (mises à jour incrémentielles) : des mises à jour qui ne transfèrent que ce qui change ;
- le [critère 2.4](../../specifications/2-4_anciennes-versions-os/) (anciennes versions d'OS et de navigateurs) : un correctif séparé reste installable sur une version ancienne.

{{% /tab %}}
{{< /tabs >}}
