---
weight: 300
title: "1.3 - Référent écoconception"
description: "Critère 1.3 du RGESN : pourquoi et comment désigner un ou plusieurs référents en écoconception numérique au sein d'un projet ou d'une organisation."
icon: "article"
date: "2025-12-21T13:29:09+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique a-t-il au moins un référent identifié en écoconception numérique ?

{{< table "table-borderless" >}}
|  |
| ---: |
| Version 2. Dernière mise à jour le 24 septembre 2024 |
{{< /table >}}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type**  | `Stratégie` |
| **Critère**  | `1.3` |
| **Phase** | `Toutes les phases` |
| **Priorité** | `Recommandé` |
| **Difficulté** | `Faible` |
| **Applicabilité** | `Applicable à tous les services` |
| **Métiers concernés** | `Porteur de projet` `Responsable RSE/Numérique soutenable` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/1.3/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

L’écoconception numérique adresse un très large périmètre, qu’il est difficile d’appréhender complètement dans chaque phase du projet. 

Il est indispensable que les professionnels intervenant sur ce dernier puissent s’appuyer à tout moment sur une ou des **personnes référentes** qui puissent les **assister** dans les meilleures pratiques à déployer. 

La fonction de référent écoconception est importante pour **garantir une cohérence entre la mise en œuvre des mesures d’écoconception, leur suivi et leur pérennité**.


{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Le ou les référent(s), internes ou externes, s’assurent de l’**acculturation des équipes projet** à l’écoconception de service numérique, afin **d’encourager sa prise en compte**.

Le référent écoconception fera maintenir une **documentation technique** interne, afin que les **techniques d’écoconception soient écrites** et **partagées** dans l’équipe en charge du service numérique, pour en garantir la pérennité.

Il s’assure également de la mise en place de **revue régulière** rendant compte de la démarche d’écoconception du service, et de la **mise à jour de sa déclaration d’écoconception**.

Il **vérifie que les équipes** impliquées dans la conception du service numérique ont été **sensibilisées** (voire **formées**) à l’écoconception.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Vérifier le nom du ou des référents et les **certifications ou qualifications obtenues**.

Le référent pourra notamment être chargé du suivi de la mise en œuvre du référentiel général de l’écoconception des services numériques.

Le critère est validé si un **contact** (nominal ou générique) est **précisé dans la déclaration d’écoconception** du service ou tout autre document public aisément accessible.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

**1. Écrire le mandat du référent.** Sans mandat, le rôle reste symbolique, comme le montrent les [« Retours d'expériences »](#plus-loin-retours-dexperiences) des ministères. Une lettre de mission d'une page suffit :

- le périmètre : quels services, quelles équipes ;
- le temps alloué, en jours ou en part du temps de travail ;
- le pouvoir de décision, que questionne le [GR491](#sources-inr-gr491) : le référent peut-il, par exemple, retarder une mise en production qui dépasse le budget fixé au [critère 6.1](../../frontend/6-1_poids-requetes-ecran/) ?
- le rattachement hiérarchique et un suppléant, pour que le rôle survive à un départ.

**2. Publier un contact générique.** Le moyen de test accepte un contact nominal ou générique. Une adresse fonctionnelle, par exemple `ecoconception@exemple.fr`, reste valable quand la personne change de poste ; son nom figure dans la documentation interne.

**3. Tenir un registre des qualifications**, que le moyen de test demande de vérifier. Le critère ne désigne aucune certification : noter pour chaque référent les formations suivies, leur date et l'attestation obtenue, et situer son niveau dans le [référentiel de compétences de la DINUM](#sources-referentiel-de-competences).

**4. Intervenir à chaque phase**, puisque le critère les concerne toutes :

| Phase | Rôle du référent | Critères |
|---|---|---|
| Exploration | questionner l'utilité et les besoins avant tout développement | [1.1](../1-1_evaluation-utilite/), [1.2](../1-2_cibles-utilisatrices/) |
| Conception | participer aux revues de conception | [2.6](../../specifications/2-6_revue-conception-code/) |
| Implémentation | faire vérifier le budget de chaque page en intégration continue | [6.1](../../frontend/6-1_poids-requetes-ecran/) |
| Run | organiser la revue régulière et mettre à jour la déclaration | [1.4](../1-4_revue-ecoconception/) |

**5. Écrire les décisions**, pour que les techniques d'écoconception soient « écrites et partagées », comme le demande la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du critère. Un format léger est l'enregistrement de décision d'architecture (ADR), proposé par [Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) : un court fichier Markdown par décision, versionné avec le code. Par exemple, pour un service fictif :

```markdown
# 7. Pas de vidéo en fond de page d'accueil

Date : 2026-12-12. Statut : acceptée.

## Contexte
La maquette prévoit une vidéo en boucle de 12 Mo en fond de la page d'accueil.

## Décision
La remplacer par une image fixe en WebP (critères RGESN 4.1 et 4.6).

## Conséquences
La page d'accueil respecte le budget de poids du critère 6.1.
```

**6. Documenter** dans la déclaration d'écoconception : le contact, le périmètre du référent, les formations suivies et la date de la dernière revue.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

Le guide des Designers Éthiques [« Comment initier une démarche d'écoconception en tant que designer ? »](https://designersethiques.org/fr/thematiques/ecoconception/comment-initier-une-demarche-d-ecoconception) s'adresse aux designers, mais ses trois étapes peuvent guider un référent d'un autre métier (`dev`, `ops`, `archi`…) :

- [1. Monter en compétences](https://designersethiques.org/fr/thematiques/ecoconception/comment-initier-une-demarche-d-ecoconception/monter-en-competences) ;
- [2. Appliquer](https://designersethiques.org/fr/thematiques/ecoconception/comment-initier-une-demarche-d-ecoconception/appliquer), surtout pour un `designer` ou un `dev front`, mais qui peut inspirer un `dev back`, un `archi` ou un `ops` ;
- [3. Sensibiliser et embarquer](https://designersethiques.org/fr/thematiques/ecoconception/comment-initier-une-demarche-d-ecoconception/sensibiliser-et-embarquer).

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

Le critère 1.3 du RGESN fait écho à la [recommandation n°2](https://gr491.isit-europe.org/?famille=strategie&num_reco=2) du [GR491](https://gr491.isit-europe.org/) (INR) : « Prévoir, préparer et valider les disponibilités des ressources humaines du Numérique Responsable ».

Cette recommandation va plus loin que la seule désignation d'un référent et interroge, entre autres :

- **Identification** : les référents NR sont-ils listés et la liste communiquée aux acteurs du projet ?
- **Sensibilisation** : les parties prenantes internes et externes sont-elles sensibilisées, voire formées/certifiées au NR ?
- **Compétences techniques** : dispose-t-on des compétences les plus pertinentes sur chaque brique du projet ?
- **Pouvoir de décision** : les parties prenantes ont-elles la latitude pour prendre des décisions ayant un impact NR ?
- **Amélioration continue** : existe-t-il une stratégie de sensibilisation des collègues/partenaires/clients avec des paliers de progression ?

{{% /tab %}}

{{% tab tabName="MiNumEco / DINUM" %}}

Profil(s) métier concerné(s) : `Responsable RSE/Numérique soutenable`, `Porteur de projet`

À l'échelle de l'État, la [mission interministérielle numérique éco-responsable (MiNumEco)](https://ecoresponsable.numerique.gouv.fr/a-propos/), co-pilotée par la DINUM et le Ministère de la Transition écologique, anime un **réseau de référents numérique éco-responsable**, à raison d'un référent par ministère. Ce réseau assure le suivi des feuilles de route ministérielles et la remontée des indicateurs d'empreinte environnementale du numérique public.

Ce fonctionnement en réseau (référent local + coordination interministérielle) est directement transposable à l'échelle d'une organisation ou d'un grand programme comportant plusieurs équipes produit.

Pour aller plus loin, MiNumEco a publié une série de vidéos où des référents ministériels témoignent concrètement de leur rôle : [Série « Référents »](https://ecoresponsable.numerique.gouv.fr/ressources/videos/serie/referents/) (présentation du réseau, enjeux du numérique responsable, actions menées dans les ministères, rôle de la DINUM).

{{% /tab %}}

{{% tab tabName="Référentiel de compétences" %}}

Profil(s) métier concerné(s) : `Responsable RSE/Numérique soutenable`, `Porteur de projet`

Pour outiller la prise de poste d'un référent (ou objectiver les compétences déjà présentes dans l'équipe), la DINUM a publié un [référentiel de compétences numérique éco-responsable (beta, décembre 2024)](https://ecoresponsable.numerique.gouv.fr/actualites/referentiel-competences-beta/), sous forme de fichier Excel téléchargeable.

Il couvre **9 domaines** (usages quotidiens, green IT, écoconception applicative, données/IA, matériel, hébergement, réseaux/télécoms, mesure d'impact environnemental, achats) évalués sur **5 niveaux**, du « non nécessaire » à « expert capable de définir une stratégie ». Il cible l'ensemble des métiers du numérique public (nomenclature DGAFP) et peut servir de base à une fiche de poste de référent écoconception ou à un plan de montée en compétences.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C consacrent deux recommandations à ce rôle :

- [**« Assign a sustainability advocate »**](https://www.w3.org/TR/web-sustainability-guidelines/#assign-a-sustainability-advocate) : nommer un responsable de la sobriété numérique, doté d'une expertise numérique, et lui donner « the resources, budget, tools, and time » nécessaires à ses objectifs, au besoin avec un groupe de travail. C'est le mandat de l'étape 1 de la [« Mise en œuvre »](#complement-mise-en-oeuvre) ;
- [**« Inform, raise awareness, and train for sustainability »**](https://www.w3.org/TR/web-sustainability-guidelines/#inform-raise-awareness-and-train-for-sustainability) : former à leur arrivée, puis régulièrement, toutes les personnes liées au projet, décideurs compris, aux enjeux climatiques du numérique et aux règles internes de l'organisation.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

Le réseau des référents numérique éco-responsable ministériels, animé par MiNumEco depuis 2021, illustre à la fois l'intérêt et les limites du rôle de référent dans une grande organisation (source : [Acteurs Publics](https://acteurspublics.fr/articles/numerique-ecoresponsable-la-voie-reste-a-baliser-dans-les-ministeres/)) :

- Chaque ministère désigne un ou plusieurs agents référents, mais leur mise en œuvre reste **hétérogène** d'un ministère à l'autre — faute d'indicateurs harmonisés, « chacun faisait ce qu'il pouvait ».
- Le **ministère de la Culture** a obtenu le label « Numérique Responsable » (juillet 2024) et fait état d'un effet concret du rôle de référent : une politique de maîtrise des projets, qui questionne chaque porteur, a fait passer les demandes de projets numériques d'une quarantaine en 2021 à une quinzaine par an au plus.
- Le **ministère de l'Intérieur** a orienté l'action de ses référents vers le réemploi et la réparation du parc matériel.
- Le rôle de référent se heurte parfois à des **priorités contradictoires** : aux ministères de la Justice et de l'Europe et des Affaires étrangères, des contraintes de sécurité imposent le retrait de matériels encore fonctionnels, à rebours des objectifs de sobriété.

Ce retour d'expérience montre qu'un référent isolé a peu de prise sans **objectifs chiffrés, mandat clair et coordination inter-équipes**. Le critère 1.3 ne demande qu'un contact dans la déclaration d'écoconception : le mandat de l'étape 1 de la [« Mise en œuvre »](#complement-mise-en-oeuvre) comble cet écart.

À l'échelle d'une collectivité plutôt que d'un ministère, la [déclaration d'écoconception du Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) illustre une application simple et directe du critère : un référent nommé est explicitement identifié comme contact écoconception pour l'ensemble de Nantes Métropole, plutôt que projet par projet — le critère est marqué « Validé ».

La [déclaration d'écoconception d'Alt Impact](https://altimpact.fr/ecoconception-du-site/) (site porté par l'ADEME, développé par l'agence Whodunit) nomme un référent côté maîtrise d'œuvre plutôt que côté maîtrise d'ouvrage : le directeur technique et responsable qualité de Whodunit. Ce positionnement du référent chez le prestataire plutôt que chez le commanditaire est une variante intéressante du critère, pertinente lorsque l'expertise technique nécessaire réside surtout du côté de l'agence.

La [déclaration d'écoconception des e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) illustre un cas où le référent n'est pas qu'un contact administratif mais un contributeur reconnu de l'écosystème : son référent, développeur de l'association, a contribué à la nouvelle édition du référentiel [RWEB « Écoconception web : les 115 bonnes pratiques »](https://rweb.greenit.fr/) (Collectif GreenIT) ainsi qu'au [référentiel général pour l'IA frugale](https://www.boutique.afnor.org/fr-fr/norme/afnor-spec-2314/referentiel-general-pour-lia-frugale-mesurer-et-reduire-limpact-environneme/fa208976/421140) (AFNOR Spec 2314, avec le Commissariat général au développement durable) — deux référentiels déjà cités ailleurs sur ce site.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable RSE/Numérique soutenable`

- le [critère 1.4](../1-4_revue-ecoconception/) (revue d'écoconception) : le référent organise les revues et en garde la trace ;
- le [critère 1.5](../1-5_objectifs-environnementaux/) (objectifs environnementaux) : le référent suit l'atteinte des objectifs ;
- le [critère 2.6](../../specifications/2-6_revue-conception-code/) (revue de conception et de code) : le référent veille à ce que l'écoconception figure dans ces revues.

{{% /tab %}}
{{< /tabs >}}

