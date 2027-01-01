---
weight: 600
title: "2.6 - Revue de conception et de code"
description: "Critère 2.6 du RGESN : pourquoi et comment intégrer la réduction des impacts environnementaux, par fonctionnalité, dans une revue de conception puis une revue de code."
icon: "rate_review"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique a-t-il été conçu avec une revue de conception et une revue de code comprenant parmi ses objectifs la réduction des impacts environnementaux de chaque fonctionnalité ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Spécifications |
| **Critère** | 2.6 |
| **Phase** | Conception |
| **Priorité** | Recommandé |
| **Difficulté** | Moyen |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Architecte Logiciel, Développeur, Responsable RSE/Numérique soutenable |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.6/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Afin d'aboutir à une solution la plus sobre possible tout en répondant au besoin, il faut miser sur l'**intelligence collective** de toute l'équipe. Et pour cela, il ne suffit pas seulement de valider la conception par la revue de code, une bonne pratique maintenant assez répandue.

Il est nécessaire, et cela sera positif pour l'équipe et pour le projet, de **réfléchir en amont du développement** aux choix de conception et d'architecture, en ayant notamment pour objectif la **minimisation des impacts environnementaux**.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

En impliquant l'ensemble de l'équipe, l'ensemble des métiers, une **revue de conception** en amont du développement est réalisée pour choisir la solution répondant au besoin tout en minimisant les impacts environnementaux.

Puis, si du code a été produit pour implémenter la solution, une **revue de code** est faite en aval du développement.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Quel est le processus de développement mis en place ? Le critère est **validé** si :

- Une **revue de conception** prenant en compte l'empreinte environnementale du service a été réalisée : dès sa conception, l'équipe projet devrait pouvoir définir un **arbre des conséquences** du service numérique en représentant, par fonctionnalité, les impacts directs et indirects du service numérique pour que toute l'équipe valide les fonctionnalités en connaissance des impacts environnementaux potentiels (voir la méthodologie **Empreinte Projet** de l'ADEME).
- Une **revue de code** visant à minimiser le coût environnemental du service a été produite en aval de la conception, pour les services reposant sur du code informatique.

Ces revues sont — le cas échéant — référencées dans la **déclaration d'écoconception** du service.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Développeur

**1. Placer la revue de conception avant le développement de chaque fonctionnalité**, par exemple lors de l'affinage du backlog, avec tous les métiers concernés : produit, design, développement, exploitation. Le moyen de test demande un arbre des conséquences par fonctionnalité, dont la méthode Empreinte Projet de l'ADEME donne la forme (onglet [« Empreinte Projet (ADEME) »](#sources-empreinte-projet-ademe)). Pour une fonctionnalité, quelques branches suffisent : effets directs (données, calcul, terminaux), effets indirects et risques d'effets rebond.

**2. Passer chaque fonctionnalité au crible des mêmes questions**, qui renvoient chacune à un critère :

| Question | Critères |
|---|---|
| Quel besoin observé sert-elle ? | [1.2](../../strategie/1-2_cibles-utilisatrices/#complement-mise-en-oeuvre) |
| Quelles données collecte-t-elle, et combien de temps les garde-t-elle ? | [1.6](../../strategie/1-6_collecte-donnees/), [7.2](../../backend/7-2_durees-conservation/) |
| Combien pèse l'écran, en combien de requêtes ? | [6.1](../../frontend/6-1_poids-requetes-ecran/) |
| Quels médias, dans quel format ? | [4.6](../../ux-ui/4-6_contenu-porteur-information/), [4.7](../../ux-ui/4-7_choix-sobre-format/) |
| Quelle bibliothèque ou quel service tiers ajoute-t-elle ? | [2.9](../2-9_composants-interface/), [2.10](../2-10_services-tiers/) |
| Quel traitement serveur, à quelle fréquence ? | [7.3](../../backend/7-3_traitement-arriere-plan/) |

**3. Garder la trace de la décision**, par exemple dans un enregistrement de décision d'architecture, le format proposé au [critère 1.3](../../strategie/1-3_referent-ecoconception/#complement-mise-en-oeuvre).

**4. Outiller la revue de code avec un modèle de demande de fusion.** Sous GitHub, un fichier `.github/pull_request_template.md` préremplit chaque pull request :

```markdown
## Écoconception
- [ ] Nouvelle dépendance : poids mesuré, alternative native examinée (critères 2.9, 4.5)
- [ ] Images au bon format et aux bonnes dimensions (5.1, 6.4)
- [ ] Aucune requête dans une boucle, aucune interrogation périodique évitable
- [ ] Réponses mises en cache quand c'est possible (6.2, 7.1)
- [ ] Durée de conservation définie pour les données et les journaux (7.2)
```

Les contrôles automatiques, comme le budget du critère 6.1 et les linters, passent avant la revue, qui se concentre sur ce que les outils ne voient pas (voir [« Outils »](#complement-outils)).

**5. Référencer les revues dans la déclaration d'écoconception**, comme le demande le moyen de test : où se trouvent les arbres des conséquences et les décisions, et quelle liste de contrôle sert à la revue de code.

{{% /tab %}}

{{% tab tabName="Outils" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Développeur

Cette revue en deux temps s'outille différemment selon la phase :

- **Revue de conception** : [EcoSimulateur](https://www.figma.com/community/plugin/1430170108116488365/ecosimulateur) (plugin Figma) donne un retour immédiat sur l'impact d'une maquette pendant que les choix sont encore modifiables. Pour chercher une autre solution avant de figer un choix coûteux à défaire, les [40 principes d'innovation de TRIZ](https://innover-malin.com/triz-pour-les-nuls-partie-2-40-principes-d-innovation/) (segmenter, simplifier, faire autrement…) servent de grille d'atelier. Voir la page [Outils > UX Designer](../../../outils/par-metier/ux-designer/).
- **Revue de code** : [GreenIT-Analysis](https://github.com/cnumr/GreenIT-Analysis), [EcoSonar](https://github.com/green-code-initiative/EcoSonar) et les outils de mesure par processus (Scaphandre, GreenFrame) permettent d'objectiver le coût environnemental du code produit — voir le détail complet sur les pages [Outils > Dev Front](../../../outils/par-metier/dev-front/) et [Outils > Dev Back](../../../outils/par-metier/dev-back/).

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Empreinte Projet (ADEME)" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Responsable RSE/Numérique soutenable

Le moyen de test renvoie à cette méthode pour construire l'**arbre des conséquences** de chaque fonctionnalité. L'outil web Empreinte Projet de l'ADEME et son guide méthodologique sont présentés dans l'onglet [« Empreinte Projet (ADEME) »](../../strategie/1-1_evaluation-utilite/#sources-empreinte-projet-ademe) du critère 1.1. Seul le périmètre change : le 1.1 questionne l'utilité du service dans son ensemble, en amont du projet ; le 2.6 applique le même arbre à **chaque fonctionnalité**, lors de la revue de conception.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Développeur

Le critère 2.6 rejoint la [recommandation n°1 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=1) du [GR491](https://gr491.isit-europe.org/) (INR), « Valider le périmètre et la couverture fonctionnelle du projet », qui pousse la question au-delà du seul arbre des conséquences : chaque fonction est-elle appréhendée en regard de son importance réelle ? Les fonctions secondaires ont-elles un impact moindre que les fonctions principales ? Les données d'analyse de cycle de vie sont-elles réutilisées en cas d'adaptation d'un service existant plutôt que recalculées à chaque fois ? Est-ce la fonctionnalité qui guide les choix techniques, plutôt que l'attrait d'une technologie à la mode ?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Responsable RSE/Numérique soutenable

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) placent cette revue dès l'idéation, dans [**« {{< lang en >}}Integrate sustainability into every stage of the ideation process{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#integrate-sustainability-into-every-stage-of-the-ideation-process). Le critère de succès « {{< lang en >}}Wireframes and prototypes{{< /lang >}} » demande de tester les idées tôt, avec des maquettes et des prototypes rapides, pour « {{< lang en >}}avoid unnecessary development work and resource use{{< /lang >}} ». « {{< lang en >}}Environmental ideation{{< /lang >}} » demande de prendre en compte les limites planétaires dès cette phase, par exemple avec des récits utilisateur propres au climat (« {{< lang en >}}climate-specific user stories{{< /lang >}} »).

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non validé »**, avec une justification en une seule phrase : « Aucune revue de conception identifiée à ce jour. » La déclaration ne dit rien de la revue de code. Pour compter dans ce critère, celle-ci doit, comme la revue de conception, viser l'empreinte environnementale du service.

Le [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) marque ce critère « En cours de validation » : « une revue de conception a bien été effectuée sous la forme d'une revue de design sur les maquettes du site ». La déclaration ne mentionne pas de revue de code. Elle ne dit pas non plus si la revue de design a pris en compte l'empreinte environnementale, avec l'arbre des conséquences que demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère **« Non validé »** : « par défaut, nous éco-concevons chaque fonctionnalité, mais nous n'avons pas de revue humaine externe dédiée pour chaque ajout. » Le critère ne demande pourtant pas de revue externe, mais une revue de conception menée avec l'ensemble de l'équipe, puis une revue de code. Des réflexes d'écoconception au fil de l'eau ne suffisent pas ; une revue formalisée, même interne, permettrait de valider le critère.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Architecte Logiciel, Développeur

- le [critère 1.4](../../strategie/1-4_revue-ecoconception/) (revue d'écoconception) : la revue d'ensemble, à intervalles réguliers ;
- le [critère 3.1](../../architecture/3-1_architecture-composants/) (composants écoconçus) : le choix des briques se discute en revue de conception ;
- le [critère 2.9](../2-9_composants-interface/) (composants d'interface) : leur impact s'examine avant de les intégrer ;
- le [critère 6.1](../../frontend/6-1_poids-requetes-ecran/) (poids et requêtes par écran) : un seuil vérifiable automatiquement à chaque modification.

{{% /tab %}}
{{< /tabs >}}
