---
weight: 400
title: "3.4 - Mises à jour correctives des équipements"
description: "Critère 3.4 du RGESN : pourquoi et comment garantir la disponibilité de mises à jour correctives pendant toute la durée de vie prévue des équipements liés au service (IoT, objets connectés)."
icon: "security_update_good"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique garantit-il la mise à disposition de mises à jour correctives pendant toute la durée de vie prévue des équipements et des logiciels liés au service ?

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
| **Critère**  | `3.4` |
| **Phase** | `Conception` |
| **Priorité** | `Prioritaire` |
| **Difficulté** | `Moyen` |
| **Applicabilité** | `N/A pour les services numériques qui ne sont pas commercialisés avec un terminal associé` |
| **Métiers concernés** | `Porteur de projet` `Architecte Logiciel` `Responsable RSE/Numérique soutenable` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/3.4/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

L'obsolescence du logiciel commercialisé avec un équipement lié à un service numérique (par exemple : système d'exploitation, logiciel d'objet connecté, assistants vocaux…) rend souvent l'équipement inutilisable, alors que sa durée de vie pourrait être prolongée si le logiciel était maintenu plus longtemps. Cela revêt une importance particulière dans le contexte du développement de l'internet des objets (IoT), caractérisé par des équipements connectés nécessitant une maintenance continue pour garantir leur fonctionnement optimal, leur sécurité et leur interopérabilité. L'objectif est donc de limiter la contribution à l'obsolescence des équipements liés au service en assurant la disponibilité de mises à jour correctives tout au long de leur durée de vie prévue.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Maintenir le service numérique pendant toute la durée prévue de l'équipement. Cela implique de prévoir une infrastructure de support appropriée, des ressources techniques et financières, ainsi qu'une planification de la maintenance à long terme – en cohérence avec la durée de vie estimée du matériel. Par exemple, sont visés ici des équipements spécifiques et les objets connectés (IoT).

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Pour valider ce critère, indiquer la durée de maintenance du service dans la déclaration d'écoconception et vérifier que les mises à jour sont effectivement disponibles tout au long de la durée de vie des équipements associés.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Architecte Logiciel`

**1. Fixer la durée de vie prévue de l'équipement**, puis la durée de support qui en découle. Le [Cyber Resilience Act](#sources-cadre-reglementaire-europeen) (article 13, paragraphe 8) demande que la période de support reflète la durée pendant laquelle le produit devrait être utilisé, avec un minimum de cinq ans, sauf si le produit doit servir moins longtemps. Partir de la durée d'usage attendue chez les utilisateurs, pas de la date de sortie du modèle suivant.

**2. Inventorier les composants logiciels et leur fin de support.** La durée promise ne peut pas dépasser celle des briques qui reçoivent les correctifs : noyau, distribution, bibliothèques, kit de développement du fabricant de la puce. Le même article autorise d'ailleurs à tenir compte du support des composants tiers qui assurent les fonctions essentielles. L'API d'[endoflife.date](https://endoflife.date/), que cite aussi le [critère 3.5](../3-5_dissociation-mises-a-jour/#complement-support-a-long-terme-lts), donne ces dates :

```sh
curl -s https://endoflife.date/api/v1/products/yocto/ \
  | jq -r '.result.releases[] | select(.isLts) | "\(.name)  fin du support : \(.eolFrom)"'
```

Par exemple, pour un objet sous Linux embarqué mis sur le marché en décembre 2026 avec huit ans de support promis, soit jusqu'en décembre 2034 (dates relevées le 12 décembre 2026) :

| Composant | Dernière version LTS | Fin de support |
|---|---|---|
| Yocto Project | 6.0 | avril 2030 |
| Noyau Linux | 6.18 | décembre 2028 |

Les deux s'arrêtent avant l'engagement. Il faut donc prévoir, et budgéter, au moins une migration vers la version LTS suivante, ou choisir des composants à support plus long. Le projet [Civil Infrastructure Platform](https://www.cip-project.org/about/linux-kernel-core-packages) (Linux Foundation) maintient par exemple des noyaux « Super-Long-Term Stable » pendant dix ans, mais seulement pour les sous-systèmes et pilotes retenus par ses membres.

**3. Réserver les moyens**, comme le demande la mise en œuvre : qui surveille les vulnérabilités des composants inventoriés, qui produit et teste les correctifs, avec quel budget annuel et jusqu'à quelle date. La distribution des correctifs a aussi un coût durable : le Cyber Resilience Act (article 13, paragraphe 9) impose que chaque mise à jour de sécurité reste disponible au moins dix ans après sa publication, ou jusqu'à la fin du support si elle est plus tardive.

**4. Tester chaque correctif sur la plus ancienne révision matérielle encore en service.** Un correctif qui ne tient plus dans la mémoire flash, ou qui ralentit l'équipement, crée l'obsolescence que le critère veut éviter. Livrer les corrections séparément des évolutions ([critère 3.5](../3-5_dissociation-mises-a-jour/)) et, si possible, de façon incrémentielle ([critère 3.6](../3-6_mises-a-jour-incrementielles/)).

**5. Préparer la fin du support** dès la conception : une dernière mise à jour qui laisse l'équipement utilisable sans les serveurs du fabricant, et une API ouverte à des tiers ([critère 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre)). Le Cyber Resilience Act (article 13, paragraphe 19) demande en outre de prévenir l'utilisateur quand la fin du support est atteinte, si c'est techniquement possible.

**6. Documenter** dans la déclaration d'écoconception, comme le demande le moyen de test : la date de fin de support de chaque modèle, au moins le mois et l'année, que le Cyber Resilience Act impose d'indiquer à l'achat ; les composants qui la conditionnent ; l'adresse d'un journal daté des mises à jour publiées, qui permet de vérifier qu'elles restent disponibles ; et le plan de fin de support.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="1" id="sources" >}}
{{% tab tabName="Cadre réglementaire européen" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

Ce critère rejoint, sans les citer, trois textes européens qui imposent une obligation légale là où le RGESN formule une recommandation :

- Le [Cyber Resilience Act](https://digital-strategy.ec.europa.eu/en/policies/cyber-resilience-act) ([Règlement (UE) 2024/2847](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32024R2847), entré en vigueur le 10 décembre 2024, pleinement applicable au 11 décembre 2027) impose aux fabricants de produits comportant des éléments numériques de fournir des **mises à jour de sécurité gratuites pendant une durée minimale de 5 ans** après la mise sur le marché — ou pendant la durée de vie prévue du produit si elle est plus courte.
- La [directive (UE) 2019/771](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32019L0771) « Vente de biens » impose, pour tout bien comportant des éléments numériques, de fournir les **mises à jour nécessaires au maintien de la conformité** pendant la durée que le consommateur peut raisonnablement attendre, sans la chiffrer.
- Pour les smartphones et tablettes, le [règlement (UE) 2023/1670](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32023R1670) sur l'écoconception, applicable depuis le 20 juin 2025, chiffre cette durée : un fabricant qui publie des mises à jour du système d'exploitation doit les rendre disponibles gratuitement pour toutes les unités du modèle **jusqu'à au moins 5 ans après la fin de sa mise sur le marché**, et les correctifs de sécurité au plus tard quatre mois après la publication du correctif dans le système d'origine.

Ces textes se complètent : le Cyber Resilience Act cible les mises à jour de **sécurité**, la directive Vente de biens le maintien de la **conformité**, le règlement 2023/1670 la durée de mise à disposition sur les terminaux mobiles. Documenter leur respect dans la déclaration d'écoconception aide à répondre au [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle), sans le remplacer : la durée de maintenance doit couvrir toute la durée de vie prévue de l'équipement.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non applicable »**, sans autre justification. C'est le cas d'exclusion prévu par la case « Applicabilité » : FACE est un service web, commercialisé sans terminal associé.

Côté matériel grand public, [Fairphone](https://www.fairphone.com/software-longevity) publie l'historique des mises à jour de chaque modèle. Le Fairphone 3, sorti en 2019, a reçu sa dernière mise à jour en juin 2026, près de sept ans plus tard. Le Fairphone 5 (2023) est garanti au moins huit ans, avec cinq mises à jour majeures d'Android. Google (Pixel 8, octobre 2023) et Samsung (Galaxy S24, janvier 2024) ont depuis porté leur propre engagement à **7 ans** de mises à jour.

Les enceintes SoundTouch de Bose, que cite aussi le [critère 1.10](../../strategie/1-10_api-materiel/#complement-mise-en-oeuvre), montrent l'étape 5 de la [« Mise en œuvre »](#complement-mise-en-oeuvre) appliquée en fin de vie plutôt que dès la conception. Bose a publié leur API locale le 7 janvier 2026 et mis à jour l'application pour qu'elle les pilote sans ses serveurs, avant la fermeture de son cloud le 6 mai 2026. Les enceintes restent utilisables, mais ne reçoivent plus de mise à jour de sécurité.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Architecte Logiciel`, `Responsable RSE/Numérique soutenable`

- le [critère 1.10](../../strategie/1-10_api-materiel/) (API ouvertes pour le matériel) : des API qui permettent à d'autres de prendre le relais après la fin du support ;
- le [critère 3.5](../3-5_dissociation-mises-a-jour/) (dissociation des mises à jour) : des correctifs livrés sans les évolutions ;
- le [critère 3.6](../3-6_mises-a-jour-incrementielles/) (mises à jour incrémentielles) : des correctifs qui ne transfèrent que ce qui change ;
- le [critère 2.2](../../specifications/2-2_anciens-terminaux/) (anciens terminaux) : la durée pendant laquelle l'équipement reste utilisable.

{{% /tab %}}
{{< /tabs >}}
