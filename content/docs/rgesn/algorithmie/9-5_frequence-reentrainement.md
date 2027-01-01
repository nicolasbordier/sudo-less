---
weight: 500
title: "9.5 - Fréquence de réentraînement des modèles"
description: "Critère 9.5 du RGESN : déclencher un réentraînement sur un signal mesuré (baisse de qualité, dérive des données, retours des utilisateurs, contrainte légale) plutôt que sur un calendrier fixe, et documenter ces conditions."
icon: "event_repeat"
date: "2026-10-30T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique optimise-t-il l'occurrence de mise à jour et de réentraînement des modèles en fonction de ses besoins et des cibles utilisatrices ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Algorithmie |
| **Critère** | 9.5 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Faible |
| **Applicabilité** | N/A si le service numérique n'inclut pas de phase d'entraînement |
| **Métiers concernés** | Porteur de projet, Data Scientist, Chef de produit marketing |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.5/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Il s'agit de questionner la fréquence des mises à jour et des réentraînements des modèles sous-jacents au service numérique en fonction des besoins réels du service (en termes de qualité et de vérifiabilité) et des besoins des cibles utilisatrices. Chaque mise à jour ou nouvel entraînement est consommateur en ressources et génère des émissions de gaz à effet de serre.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Etablir dès la conception du service les paramètres de déclenchement d'un réentraînement du modèle. Ces paramètres devront tenir compte des besoins réels du service et des utilisateurs, notamment en termes de qualité, de fiabilité et de vérifiabilité. Analyser les données d'utilisation du service numérique pour ajuster en continu les besoins en termes de mise à jour des modèles. Prendre en compte les retours des utilisateurs, les évolutions technologiques et les changements dans l'environnement concurrentiel pour déterminer la fréquence optimale des mises à jour et de réentraînement. Minimiser autant que possible le réentraînement des modèles algorithmiques du service.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Fixer les conditions de déclenchement du réentraînement ou de la mise à jour des modèles algorithmiques du service en se basant sur les besoins réels des utilisateurs ou sur d'éventuelles contraintes légales. Minimiser la fréquence de ces opérations dans une démarche de sobriété. Documenter ces périmètres et les choix effectués dans la déclaration d'écoconception du service, en justifiant la prise en compte des principes d'écoconception.

Le critère est validé s'il est démontré que la fréquence de réentraînement est proportionnelle aux besoins du service et des cibles utilisatrices et est, autant que possible, minimisée grâce au suivi d'indicateurs (de performance, de satisfaction et de consommation en ressources).

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Data Scientist, Porteur de projet

**1. Constituer un échantillon de contrôle** : quelques centaines d'entrées récentes, annotées, renouvelées régulièrement. C'est lui qui montre si le modèle se dégrade.

**2. Écrire les conditions de déclenchement**, sur le modèle du tableau de l'onglet [« Déclencher sur un signal »](#complement-declencher-sur-un-signal), avec leurs seuils, avant la mise en production.

**3. Suivre les trois familles d'indicateurs** que cite le moyen de test : performance (précision sur l'échantillon), satisfaction (retours, corrections) et consommation (énergie de chaque entraînement, mesurée par exemple avec [CodeCarbon](https://github.com/mlco2/codecarbon) comme au [critère 9.3](../9-3_quantite-entrainement/)).

**4. Préférer un affinage à un réentraînement complet** quand un signal se déclenche : le modèle apprend les nouvelles données, avec un échantillon des anciennes pour ne pas oublier ce qu'il savait. Pour un réseau de neurones pré-entraîné, [LoRA](https://arxiv.org/abs/2106.09685), disponible dans la bibliothèque [PEFT](https://github.com/huggingface/peft) de Hugging Face, n'entraîne qu'une petite partie des paramètres : pour GPT-3, ses auteurs indiquent 10 000 fois moins de paramètres entraînables et 3 fois moins de mémoire GPU qu'un affinage complet.

**5. Planifier l'entraînement au bon moment**, quand l'électricité est peu carbonée ([critère 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. Documenter** dans la déclaration d'écoconception : les conditions de déclenchement, les seuils, et la date et la raison des derniers réentraînements.

{{% /tab %}}

{{% tab tabName="Déclencher sur un signal" %}}

Profil(s) métier concerné(s) : Data Scientist, Chef de produit marketing

Un réentraînement « tous les mois » se déclenche même quand le modèle fonctionne encore. Le RGESN demande au contraire des **conditions de déclenchement**, fixées dès la conception. Un exemple, à adapter :

| Signal | Mesure | Seuil de déclenchement |
|---|---|---|
| Baisse de qualité | Précision sur un échantillon récent, annoté chaque mois | Sous le niveau de satisfaction du [critère 9.1](../9-1_necessite-entrainement/) |
| Dérive des données | Part des entrées inconnues du modèle : nouveaux termes, nouvelles catégories | Au-delà d'une part fixée à la conception, 10 % par exemple |
| Retours des utilisateurs | Signalements d'erreurs, taux de correction manuelle | Hausse durable sur plusieurs semaines |
| Contrainte légale | Nouvelle réglementation, données à retirer | Dès qu'elle s'applique |

Une **évolution technologique**, comme un nouveau modèle publié, n'est un signal que si elle apporte un gain mesuré sur l'une de ces lignes. L'onglet [« RIA (GreenIT) »](#sources-ria-greenit) propose d'autres déclencheurs.

**Le chef de produit marketing** a ici un rôle, car la pression concurrentielle pousse à mettre à jour plus souvent. Le RGESN la cite parmi les éléments à considérer, mais demande de minimiser la fréquence : une nouvelle version doit apporter un gain que l'utilisateur perçoit.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="2" id="sources" >}}
{{% tab tabName="RIA (GreenIT)" %}}

Profil(s) métier concerné(s) : Data Scientist, Chef de produit marketing

Le [RIA](https://ria.greenit.fr/) du Collectif GreenIT propose des déclencheurs proches dans sa fiche [0019 « Définir des critères stricts justifiant un réentrainement »](https://ria.greenit.fr/fr/fiches/RIA_0019-definir-des-criteres-stricts-justifiant-un-reentrainement) : données de bien meilleure qualité, retours des utilisateurs, nouveaux publics ou nouvelles fonctionnalités. Son principe de validation : aucun entraînement sans que son retour sur investissement ait été qualifié. Il rattache cette fiche au critère 9.3, mais elle relève du 9.5.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Porteur de projet, Data Scientist

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) posent une règle proche pour les données, dans la fiche [**« {{< lang en >}}Define the frequency of data refreshes{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#define-the-frequency-of-data-refreshes) : fixer le rythme de mise à jour « {{< lang en >}}based on user needs, accuracy requirements, and resource efficiency{{< /lang >}} ». Le 9.5 applique la même logique aux modèles.

Dans la fiche [**« {{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), le critère « {{< lang en >}}Environmental responsibilities{{< /lang >}} » demande de mesurer les impacts « {{< lang en >}}throughout their lifecycle{{< /lang >}} » : chaque réentraînement en fait partie.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

Les déclarations ont été relues le 16 décembre 2026.

| Site | Déclaration |
|---|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Non applicable |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | Non applicable |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Non applicable |
| [compar:IA](https://arene.comparia.beta.gouv.fr/eco-design) | Famille « Apprentissage automatique » à 100 % (autodiagnostic de décembre 2025) |

Aucun des services relevés n'entraîne ni ne réentraîne de modèle. **compar:IA** pose la même question pour la liste des modèles qu'il propose : sa [déclaration d'écoconception](https://arene.comparia.beta.gouv.fr/eco-design) cite « la sélection et le suivi des modèles proposés » parmi ses actions.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Data Scientist

- le [critère 9.3](../9-3_quantite-entrainement/) (quantité d'entraînement) : chaque réentraînement se mesure comme le premier ;
- le [critère 9.4](../9-4_donnees-apprentissage/) (données) : un affinage n'a besoin que des données nouvelles ou corrigées, et d'un échantillon des anciennes ;
- le [critère 8.10](../../hebergement/8-10_decalage-asynchrone/) (traitements décalés) : un réentraînement peut presque toujours attendre quelques heures.

{{% /tab %}}
{{< /tabs >}}
