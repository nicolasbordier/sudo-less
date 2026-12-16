---
weight: 100
title: "2.1 - Profils de matériels"
description: "Critère 2.1 du RGESN : pourquoi et comment définir les profils de matériels supportés par un service numérique, en privilégiant la compatibilité avec les équipements anciens."
icon: "devices"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique a-t-il défini la liste des profils de matériels que les utilisateurs vont pouvoir employer pour y accéder ?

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
| **Critère**  | `2.1` |
| **Phase** | `Exploration` |
| **Priorité** | `Prioritaire` |
| **Difficulté** | `Moyen` |
| **Applicabilité** | `Applicable à tous les services` |
| **Métiers concernés** | `Responsable IT` `Responsable RSE/Numérique soutenable` `Développeur` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.1/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Un service numérique n'exploitant que des **ressources techniques de toute dernière génération** peut conduire les utilisateurs à **renouveler leurs équipements** afin d'y accéder — c'est l'**obsolescence matérielle** induite par le logiciel. Certaines utilisations peuvent ainsi être contraintes par les terminaux des utilisateurs.

Pour permettre un choix plus large d'équipements, même anciens, et limiter le renouvellement de matériel, il est important de **connaître les profils de matériel** que les utilisateurs vont pouvoir employer, aujourd'hui et demain : débit minimum de connexion, taille d'écran, vitesse du microprocesseur, mémoire vive, écran tactile ou non, smartphone, tablette, ordinateur portable ou de bureau, etc.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

**Définir le profil des matériels supportés**, en assurant la compatibilité avec les équipements **aussi anciens que possible**, afin d'éviter toute obsolescence matérielle induite par le service.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le critère est **validé** si le profil des matériels supportés par le service est établi de façon à **privilégier les équipements aussi anciens que possible**, et que ce profil minimum matériel est **affiché dans la déclaration d'écoconception** du service.

Si certaines fonctionnalités nécessitent une version plus récente, **indiquer les versions minimales** avec et sans support de ces fonctionnalités. Il convient également d'indiquer les **éventuelles évolutions à venir** sur la configuration matérielle minimum.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Responsable IT`, `Développeur`

**1. Recenser les équipements réels des cibles** définies au [critère 1.2](../../strategie/1-2_cibles-utilisatrices/). La source dépend du service :

- **service interne** : l'inventaire du parc tenu par la DSI, avec GLPI par exemple ([critère 2.7](../2-7_maintenance-decommissionnement/#complement-cartographie-des-dependances)), donne le modèle exact du plus vieux poste ;
- **service existant ouvert au public** : les rapports de l'outil de mesure d'audience sur douze mois (type et modèle de terminal, système, navigateur, résolution), en tenant compte du biais du survivant décrit dans l'onglet [« Outils de test » du critère 2.2](../2-2_anciens-terminaux/#complement-outils-de-test) ;
- **nouveau service** : les entretiens du critère 1.2 et le [Baromètre du numérique](#sources-arcep-barometre-du-numerique).

**2. Choisir le terminal de référence** : le plus ancien que le service s'engage à faire fonctionner, et non la machine de l'équipe. Noter son année de sortie, puis en déduire le reste du profil. Sur iPhone, Safari est mis à jour avec iOS : la dernière version d'iOS que reçoit un modèle fixe aussi la version de son navigateur.

**3. Écrire le profil**, pour chacune des dimensions que cite l'objectif du critère. Par exemple, pour un service fictif :

| Dimension | Profil minimum | D'où vient la valeur |
|---|---|---|
| Type de terminal | smartphone, tablette, ordinateur ; écran tactile ou souris | cibles du critère 1.2 |
| Ancienneté | terminaux sortis en 2017 ou après | relevé de l'étape 1 |
| Système et navigateur | Android 8, iOS 15, Windows 10, et leurs navigateurs | [critère 2.4](../2-4_anciennes-versions-os/) |
| Processeur et mémoire | ceux du terminal de référence, par exemple 2 Go de RAM | fiche technique du terminal |
| Écran | 320 px CSS de large, la largeur du [critère RGAA 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) | [critère 2.5](../2-5_terminaux-affichage/) |
| Connexion | débit et latence minimaux | [critère 2.3](../2-3_connexion-bas-debit/) |

**4. Se procurer le terminal de référence** pour les tests du [critère 2.2](../2-2_anciens-terminaux/), dont l'onglet [« Outils de test »](../2-2_anciens-terminaux/#complement-outils-de-test) indique où trouver un équipement de réemploi.

**5. Documenter** dans la déclaration d'écoconception, comme le demande le moyen de test :

- le profil minimum ;
- les fonctionnalités qui demandent davantage, avec leur version minimale, par exemple « la visioconférence demande Android 10 » ;
- les évolutions prévues : à quelle date le profil minimum changera et comment les utilisateurs en seront prévenus.

Revoir ce profil à chaque revue du [critère 1.4](../../strategie/1-4_revue-ecoconception/), plutôt que de le laisser monter au fil des mises à jour des dépendances.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Responsable IT`, `Responsable RSE/Numérique soutenable`

Le critère 2.1 du RGESN rejoint la [recommandation n°5 de la famille Spécifications](https://gr491.isit-europe.org/?famille=specifications&num_reco=5) du [GR491](https://gr491.isit-europe.org/) (INR) : « Préparer le suivi du cycle de vie du projet et des indicateurs de performance / bénéfice NR ». Elle pousse le questionnement au-delà de la seule définition initiale du profil matériel :

- **État des lieux** : les équipements actuels des utilisateurs sont-ils évalués ?
- **Impact des mises à jour** : la gestion des impacts des mises à jour logicielles sur la mise en obsolescence des matériels est-elle évaluée ?
- **Durée de vie visée** : le produit cible-t-il une durée de vie déterminée ?

{{% /tab %}}

{{% tab tabName="ARCEP - Baromètre du numérique" %}}

Profil(s) métier concerné(s) : `Responsable RSE/Numérique soutenable`, `Développeur`

Pour fonder le profil sur le parc réel plutôt que sur les derniers modèles, le [Baromètre du numérique](https://www.arcep.fr/cartes-et-donnees/nos-publications-chiffrees/barometre-du-numerique/le-barometre-du-numerique-edition-2026.html) (Arcep, Arcom, CGE et ANCT, enquête du CRÉDOC auprès de 4 145 personnes, édition de février 2026) donne l'équipement des Français en 2025 :

- 91 % des 12 ans et plus ont un smartphone, mais les 70 ans et plus restent les moins équipés (73 %), comme les retraités (79 %) ;
- 20 % de la population a acquis un smartphone d'occasion ou reconditionné, un taux stable depuis 2022 ;
- 38 % ont fait réparer au moins un équipement numérique au cours des trois dernières années.

Un profil calé sur le matériel de l'équipe projet exclut d'abord ces terminaux d'occasion, réparés ou gardés longtemps.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Responsable IT`, `Développeur`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) demandent, dans [**« Provide cross-platform compatibility support »**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support), de documenter les terminaux, systèmes et navigateurs pris en charge, avec leurs plages de versions (« Document supported devices, operating systems, and browsers, including version ranges »), et de revoir cette liste à chaque nouvelle version. C'est le profil minimum que le critère 2.1 demande d'afficher dans la déclaration d'écoconception.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) publie un profil complet. Son produit, « destiné à des professionnels en situation bureautique standard », demande un processeur à 2 cœurs à 2 GHz, 4 Go de mémoire vive et un écran de 1 200 × 800, et la déclaration précise que « l'affichage n'est pas adapté aux smartphones ». Elle donne aussi les versions minimales de navigateurs, Firefox 109, Chromium 110 et Safari 14.1, testées « soit en direct, soit par émulation/virtualisation ». Ce profil contredit pourtant la ligne 2.5 de la même déclaration : à 1 200 × 800, le composant « Notes » déborde de la fenêtre et ne s'affiche correctement qu'à partir d'environ 1 760 pixels (voir les [« Retours d'expériences »](../2-5_terminaux-affichage/#plus-loin-retours-dexperiences) du critère 2.5). Un profil minimum ne vaut que s'il a été testé.

[SPOTE](https://spote.developpement-durable.gouv.fr/article/declaration-d-ecoconception) (Pôle ministériel Écologie), une application web elle aussi, publie un profil mobile : « **Appareil mobile Android 6.0 ou plus (terminaux mobile de 2015 ou plus)** » et « **Appareil mobile IOS 10.3 ou plus (terminaux de 2012 ou plus)** ». Donner à la fois la version du système et l'année des terminaux permet de choisir le terminal de test du [critère 2.2](../2-2_anciens-terminaux/).

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Responsable IT`, `Développeur`

- le [critère 1.2](../../strategie/1-2_cibles-utilisatrices/) (cibles utilisatrices) : les profils de matériels se déduisent des cibles ;
- le [critère 2.2](../2-2_anciens-terminaux/) (anciens terminaux) : le profil le plus ancien fixe ce qu'il faut tester ;
- le [critère 2.3](../2-3_connexion-bas-debit/) (connexion bas débit) : le profil de connexion, à côté du profil de matériel ;
- le [critère 2.4](../2-4_anciennes-versions-os/) (anciennes versions d'OS et de navigateurs) : les versions logicielles de ces matériels ;
- le [critère 2.5](../2-5_terminaux-affichage/) (terminaux d'affichage) : les tailles d'écran de ces matériels.

{{% /tab %}}
{{< /tabs >}}
