---
weight: 300
title: "8.3 - PUE de l'hébergement"
description: "Critère 8.3 du RGESN : obtenir le PUE réel du centre de données qui héberge le service, avec sa méthode, sa catégorie et sa période, et vérifier qu'il est inférieur à 1,5."
icon: "bolt"
date: "2026-10-30T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique utilise-t-il un hébergement dont le PUE (Power Usage Effectiveness) est minimisé ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Hébergement |
| **Critère** | 8.3 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service n'utilise pas d'hébergement |
| **Métiers concernés** | Responsable de l'hébergement, Responsable RSE/Numérique soutenable, Responsable des achats |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/8.3/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Il s'agit de connaître le PUE de son hébergement et favoriser la réduction de la consommation d'énergie nécessaire au bon fonctionnement et au refroidissement des serveurs nécessaires à l'hébergement.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Il est recommandé de prendre en compte le PUE du centre de données dans le choix de la solution d'hébergement. Pour les hébergements en activité depuis plus de deux ans, le PUE devra être mesuré sur leur valeur dite « réelle » et non « {{< lang en >}}by design{{< /lang >}} » sur la base d'une méthodologie se référant à des normes et standards internationalement reconnus (par exemple normes ISO).

Sélectionner un hébergeur qui indique son PUE et la stratégie mise en œuvre pour le réduire. La communication de cet indicateur s'accompagne de la communication de la méthodologie utilisée pour le mesurer, basée sur des standards internationalement reconnus (par exemple ISO/IEC 30134) et notamment sur le type de PUE qui est mesuré (type 1, 2 ou 3).

Le PUE est un indicateur d'efficacité énergétique qui consiste en un ratio entre l'énergie totale consommée par l'ensemble du centre d'exploitation (avec entre autres, le refroidissement, le traitement d'air, les onduleurs...) et la partie qui est effectivement consommée par les systèmes informatiques que ce centre exploite (serveurs, stockage, réseau). Un PUE proche de 1 indique une excellente performance énergétique du centre de données. Généralement, il est constaté un PUE à 1,1 pour les hyperscalers et de 2 pour les plus anciens centres de données. Cependant, améliorer cet indicateur peut dégrader d'autres indicateurs, sans que cela ne réduise ni l'impact global, ni la consommation d'énergie ; d'où l'intérêt de suivre plusieurs indicateurs (consommation d'énergie, consommation d'eau, politique de gestion du matériel, etc. Voir critère 8.1.).

À noter : Les centres de données les plus récents n'ont pas encore le taux de remplissage suffisant pour que le PUE réel soit l'indicateur approprié. Ainsi, en dessous de deux ans d'activité, le PUE {{< lang en >}}by design{{< /lang >}} est un meilleur indicateur auquel se référer, mais dans ce cas uniquement pour éviter les risques d'obsolescence.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Quel est le PUE de l'hébergeur du service numérique ? Vérifier la publication de cet indicateur de performance énergétique par l'hébergeur du service numérique. Pour valider le critère, il faut choisir un hébergeur avec un PUE inférieur à 1,5 en réel (ou un PUE {{< lang en >}}by design{{< /lang >}} inférieur ou égal à 1,3 si les installations de l'hébergeur sont entrées en activité depuis moins de deux ans – en conséquence, le critère devra être réévalué passé ce délai de deux ans d'activité des installations).

Si possible, fournir un lien ou justificatif incluant le PUE de l'hébergement dans la déclaration d'écoconception du service.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Responsable des achats, Responsable de l'hébergement

**1. Identifier le centre de données** qui héberge le service, au bout de la chaîne d'hébergement ([critère 8.1](../8-1_demarche-hebergeur/)). Une plateforme peut s'appuyer sur plusieurs sites, avec un PUE chacun.

**2. Demander le PUE réel de ce site**, avec les cinq points de l'onglet [« Lire un PUE »](#complement-lire-un-pue). Un centre de données de 500 kW de puissance informatique ou plus publie chaque année, au plus tard le 15 mai, les données de son PUE (voir l'onglet « Ce que la loi impose » du [critère 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**3. Comparer au seuil** : moins de 1,5 en réel. Pour un site récent, 1,3 au plus « {{< lang en >}}by design{{< /lang >}} », avec une date de réévaluation deux ans après la mise en service.

**4. Choisir l'offre ou la région.** Quand un hébergeur publie un PUE par site, la région du service peut se choisir en conséquence.

**5. Documenter** dans la déclaration d'écoconception : la valeur, le site, la période, la catégorie, la vérification éventuelle et le lien vers la publication de l'hébergeur.

{{% /tab %}}

{{% tab tabName="Lire un PUE" %}}

Profil(s) métier concerné(s) : Responsable de l'hébergement, Responsable RSE/Numérique soutenable

Un PUE de 1,5 signifie que pour 1 kWh consommé par les serveurs, le centre de données en consomme 0,5 de plus en refroidissement, onduleurs et éclairage. Avant de comparer deux valeurs, vérifier cinq points :

| Point | Pourquoi |
|---|---|
| **Réel ou « {{< lang en >}}by design{{< /lang >}} »** | La valeur de conception est un objectif. Le RGESN n'accepte qu'un PUE réel au-delà de deux ans d'activité |
| **Période** | Le PUE se calcule sur l'énergie d'une année entière : une valeur instantanée, mesurée un jour froid, est meilleure qu'elle ne sera en été |
| **Catégorie** | La norme ISO/IEC 30134-2 distingue trois catégories, selon l'endroit où l'énergie informatique est mesurée : en sortie d'onduleur (1), en sortie de distribution électrique (2) ou à l'entrée des équipements (3). Plus la catégorie est élevée, plus la mesure est précise |
| **Périmètre** | Une moyenne de groupe ou « pondérée » mélange des sites différents. Il faut le PUE du site qui héberge le service |
| **Vérification** | Une valeur publiée sans rapport d'audit ne dit pas si le calcul suit la norme (ISO/IEC 30134-2, ou la série européenne EN 50600-4). Demander si un tiers l'a vérifiée |

**Le PUE ne mesure pas tout.** Il ne dit rien de l'efficacité des serveurs eux-mêmes. Il peut aussi baisser au prix de plus d'eau consommée, par un refroidissement par évaporation ([critère 8.4](../8-4_wue/)), ou rendre la récupération de chaleur plus difficile ([critère 8.7](../8-7_chaleur-fatale/)).

**Un ratio n'est pas une consommation.** D'après son [rapport environnemental 2026](https://sustainability.google/google-2026-environmental-report/), Google a gardé un PUE moyen de 1,09 en 2025. Dans le même temps, l'électricité consommée par ses centres de données est passée de 30,6 à 42,4 TWh, soit 38 % de plus. Un bon PUE ne dit rien de la croissance du parc.

**Un exemple de publication complète.** Les [indicateurs 2025 d'OVHcloud](https://www.ovhcloud.com/sites/default/files/external_files/kpis_fy25.pdf), sur l'exercice clos fin août 2025, donnent pour chaque site le PUE, sa catégorie, le WUE et la part d'électricité renouvelable, avec l'historique du PUE sur trois ans. En France : Roubaix 1,30, Gravelines 1,21, Strasbourg 1,19, tous en catégorie 2.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Responsable de l'hébergement, Responsable des achats

Le [GR491](https://gr491.isit-europe.org/) (INR) demande le PUE en priorité **High**, avec un test plus exigeant que le RGESN : [« Le PUE est-il inférieur ou égal à 1,2 ? »](https://gr491.isit-europe.org/crit.php?id=1-hebergement-la-puissance-totale-consommee-par-le-datacenter-dc3f58) La note passe de 100 à 1,2 ou moins, à 0 au-delà de 1,8. Un hébergement à 1,4 valide le RGESN, qui demande moins de 1,5 en réel, mais n'obtient que 75 points sur 100 au GR491.

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Responsable de l'hébergement, Responsable des achats

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) rattache au 8.3 la fiche [**RWEB 0096 — « Choisir un hébergeur "éco-responsable" »**](https://rweb.greenit.fr/fr/fiches/RWEB_0096-choisir-un-hebergeur-eco-responsable). Son principe de validation demande un PUE de l'hébergeur de 1,5 au plus, le seuil du RGESN pour un PUE réel. Elle ne prévoit pas le seuil de 1,3 que le RGESN fixe pour un PUE « {{< lang en >}}by design{{< /lang >}} ».

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Responsable de l'hébergement, Responsable des achats

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) demandent, dans le critère de succès « {{< lang en >}}Provider selection{{< /lang >}} » de la fiche [**« {{< lang en >}}Use sustainable hosting{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-hosting), de privilégier les fournisseurs qui publient leur PUE. Elles ne fixent pas de seuil.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

Les déclarations ont été relues le 13 décembre 2026.

| Site | Déclaration | PUE déclaré | Méthode et période |
|---|---|---:|---|
| [DiaLog](https://dialog.beta.gouv.fr/) | Non validé | 1,64 | Moyenne pondérée des fournisseurs d'Outscale, 2021 |
| [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) | En cours de validation | — | — |
| [FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) | Validé | 1,46 | Non précisées |

**DiaLog** est le plus précis sur la méthode, et c'est ce qui montre la limite de sa valeur. D'après la [page RGESN de Scalingo](https://doc.scalingo.com/compliance/rgesn), ce PUE pondéré est « une moyenne des PUE des fournisseurs de datacentre, proportionnellement au nombre de baies ». Il date de 2021 et dépasse le seuil de 1,5. Le PUE du site qui héberge réellement le service reste inconnu.

**Le Musée d'arts de Nantes** écrit que « Le PUE dépend des fournisseurs de Data Centers d'Ecritel ». Le musée peut le leur demander : pour un site de 500 kW de puissance informatique ou plus, l'exploitant publie désormais chaque année les données du PUE (voir le [critère 8.1](../8-1_demarche-hebergeur/#sources-ce-que-la-loi-impose)).

**FACE** déclare un PUE de 1,46, sous le seuil, mais sans période ni catégorie. Sa déclaration justifie aussi le [critère 8.7](../8-7_chaleur-fatale/) par un PUE « inférieur ou égal à 1,2 », qui contredit cette valeur.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Responsable de l'hébergement

- le [critère 8.1](../8-1_demarche-hebergeur/) (démarche de l'hébergeur) : le PUE est l'un des indicateurs à publier ;
- le [critère 8.4](../8-4_wue/) (WUE) : à lire avec le PUE, car l'un peut baisser aux dépens de l'autre ;
- le [critère 8.7](../8-7_chaleur-fatale/) (chaleur) : un PUE réel inférieur à 1,3 permet aussi de valider le 8.7.

{{% /tab %}}
{{< /tabs >}}
