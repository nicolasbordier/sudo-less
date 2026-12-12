---
weight: 800
title: "2.8 - Fournisseurs et impacts environnementaux"
description: "Critère 2.8 du RGESN : pourquoi et comment imposer à ses fournisseurs une démarche de réduction de leurs impacts environnementaux."
icon: "handshake"
date: "2026-07-14T00:00:00+01:00"
lastmod: "2026-12-12T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique impose-t-il à ses fournisseurs de garantir une démarche de réduction de leurs impacts environnementaux ?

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
| **Critère**  | `2.8` |
| **Phase** | `Conception` |
| **Priorité** | `Prioritaire` |
| **Difficulté** | `Fort` |
| **Applicabilité** | `N/A si le service numérique ne repose pas sur l'appel à des fournisseurs extérieurs` |
| **Métiers concernés** | `Responsable Partenariats` `Responsable RSE/Numérique soutenable` `Porteur de projet` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.8/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Un projet est rarement réalisé avec un périmètre couvert totalement au sein de l'organisation. De nombreuses ressources externes sont mobilisées au cours du projet et se doivent d'être alignées avec la démarche. L'écoconception d'un service numérique devrait s'appuyer sur une responsabilisation environnementale de toute la chaîne de valeur, y compris des fournisseurs externes. Il est essentiel de veiller à ce que les fournisseurs adoptent une approche de réduction de leurs impacts environnementaux.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Identifier les ressources nécessaires et leur associer des exigences environnementales. Le périmètre de la démarche porte sur la conception du service numérique (non sur le fournisseur lui-même).

Se référer aux documents suivants :

- Guide pratique pour des achats numériques responsables (PDF – 2 Mo) ;
- ISO 20400, Achats responsables – Lignes directrices, norme internationale publiée en avril 2017 par l'ISO, qui donne des recommandations pour atteindre des objectifs de responsabilité sociétale tout le long de la chaîne d'approvisionnement.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le critère est validé si les caractéristiques environnementales des fournisseurs pour la conception du service numérique sont prises en compte dans la politique d'achat ou de partenariat du service, en vue des impacts environnementaux associés et documentés dans la déclaration d'écoconception.

Les recommandations du Guide pratique pour des achats numériques responsables et/ou la norme ISO 20400 pourront en particulier être considérées.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation ?

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Responsable Partenariats`, `Porteur de projet`

**1. Lister les fournisseurs qui interviennent sur la conception du service**, puisque le critère porte sur la conception et non sur le fournisseur dans son ensemble : prestataires de développement et de design, tierce maintenance, hébergeur ([critère 8.1](../../hebergement/8-1_demarche-hebergeur/)), services tiers intégrés ([critère 2.10](../2-10_services-tiers/)), fournisseurs de matériel.

**2. Traduire les exigences en clauses vérifiables**, rattachées aux critères du RGESN plutôt qu'à des engagements généraux. Par exemple :

| Fournisseur | Exigence | Preuve attendue | Contrôle |
|---|---|---|---|
| Développement | appliquer le RGESN aux livrables | auto-évaluation à jour à chaque version majeure | recette |
| Développement | budget de poids et de requêtes par écran ([critère 6.1](../../frontend/6-1_poids-requetes-ecran/)) | contrôle bloquant en intégration continue | chaque livraison |
| Tierce maintenance | compatibilité avec les anciens terminaux et navigateurs ([critères 2.2](../2-2_anciens-terminaux/) et [2.4](../2-4_anciennes-versions-os/)) | rapport de test | revue annuelle |
| Hébergeur | indicateurs publiés : PUE, WUE, origine de l'électricité ([critères 8.3](../../hebergement/8-3_pue/) à [8.5](../../hebergement/8-5_electricite-renouvelable/)) | valeurs annuelles par site | renouvellement du contrat |
| Matériel | écolabel ([« Outils d'évaluation fournisseurs »](#complement-outils-devaluation-fournisseurs)) | certificat | réception |

**3. Dans un marché public, en faire un critère d'attribution**, désormais obligatoire (voir [« Guide pratique / ISO 20400 »](#sources-guide-pratique-iso-20400)). Noter la méthode que propose le candidat pour cette prestation (comment il appliquera le RGESN, avec quels outils de mesure) plutôt qu'une note qui porte sur l'entreprise entière.

**4. Suivre l'exécution** : la preuve attendue fait partie des livrables, au même titre que le code, et une exigence non tenue se traite comme une anomalie de recette.

**5. Documenter** dans la déclaration d'écoconception les fournisseurs concernés, les exigences imposées à chacun et leur état, comme le demande le moyen de test.

{{% /tab %}}

{{% tab tabName="Outils d'évaluation fournisseurs" %}}

Profil(s) métier concerné(s) : `Responsable Partenariats`, `Responsable RSE/Numérique soutenable`

Pour objectiver la démarche environnementale d'un fournisseur plutôt que de se fier à une déclaration d'intention :

- [EcoVadis](https://ecovadis.com/) est la plateforme de notation RSE de la chaîne d'approvisionnement la plus utilisée (plus de 130 000 entreprises évaluées dans 180 pays) : un score sur 21 critères répartis en 4 thèmes (environnement, social, éthique, achats responsables), avec médailles, permet de comparer objectivement plusieurs prestataires candidats sur un appel d'offres. Dans un marché public, cette note ne peut pas servir à elle seule de critère d'attribution : elle porte sur l'entreprise entière, pas sur l'offre (voir l'onglet [« Guide pratique / ISO 20400 »](#sources-guide-pratique-iso-20400)).
- Pour le matériel spécifiquement, les écolabels [TCO Certified](https://tcocertified.com/) et [EPEAT](https://www.epeat.net/) évaluent le cycle de vie complet des équipements (efficacité énergétique, substances dangereuses, durabilité) et donnent un critère de sélection vérifiable par un tiers plutôt qu'une simple déclaration du fournisseur.

Ces outils s'articulent avec le [critère 1.10](../../strategie/1-10_api-materiel/) : un fournisseur de matériel labellisé EPEAT ou TCO Certified est aussi, par construction, plus regardant sur la durée de vie et la réparabilité de ses produits.

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Guide pratique / ISO 20400" %}}

Profil(s) métier concerné(s) : `Responsable Partenariats`, `Porteur de projet`

Le texte du critère renvoie explicitement à deux ressources :

- le [Guide pratique pour des achats numériques responsables](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/) (Direction des Achats de l'État, INR, ministère de la Transition écologique, DINUM), qui propose des fiches pratiques par segment d'achat — matériels bureautiques, solutions d'impression, réseaux et télécoms, infrastructures et cloud, prestations intellectuelles, logiciels — directement transposables en clauses d'appel d'offres ;
- la norme [ISO 20400 « Achats responsables — Lignes directrices »](https://www.iso.org/standard/63026.html) (2017), norme de référence non certifiable qui structure une politique d'achats intégrant les enjeux environnementaux, sociaux et économiques tout au long de la chaîne d'approvisionnement.

Le critère est clair sur le périmètre : il s'agit d'exiger des garanties de la part des fournisseurs, pas d'auditer leur fonctionnement interne dans son ensemble.

**Pour un acheteur public, ce n'est plus facultatif.** L'article 35 de la loi Climat et résilience est entré en vigueur au plus tard le 22 août 2026. Il impose au moins un critère d'attribution qui tienne compte des caractéristiques environnementales de l'offre (article L2152-7 du code de la commande publique). Seuls les marchés de défense ou de sécurité y échappent. La [fiche de la direction des affaires juridiques de Bercy](https://www.economie.gouv.fr/files/files/directions_services/daj/media-document/Fiches_oui_non_article_35_loi_climat_resilience.pdf) demande de « rattacher les exigences aux prestations ou à leurs conditions d'exécution, et non à la politique générale de l'entreprise ». Le tribunal administratif de Caen l'a rappelé pour un critère environnemental (3 août 2026, n° 2602552). C'est le périmètre même du 2.8 : la conception du service commandé, pas le fournisseur dans son ensemble. Les questions de la fiche P2i ci-dessous s'y prêtent ; une note RSE globale, comme celle d'EcoVadis, beaucoup moins.

Pour un service numérique, la fiche [« Prestations Intellectuelles (P2i) »](https://ecoresponsable.numerique.gouv.fr/publications/guide-pratique-achats-numeriques-responsables/fiches-pratiques/prestations-intellectuelles/) est la plus directement actionnable : elle couvre les prestations de développement et de TMA (Tierce Maintenance Applicative) — exactement le type de prestataire visé dans le [retour d'expérience FACE](#plus-loin-retours-dexperiences). Elle propose une méthode en quatre temps (réglementation existante, sourcing préalable auprès des opérateurs économiques, exemples de clauses à adapter, exemple de questionnaire) et fournit des questions types directement réutilisables en appel d'offres, par exemple : « Les salariés affectés à la réalisation des prestations sont-ils formés aux bonnes pratiques de conception responsable des services numériques ? » ou « Mettez-vous en œuvre des bonnes pratiques permettant d'assurer une conception responsable des services numériques objet du projet d'achat ? ».

Pour les segments « Matériels bureautiques » et « Solutions d'impression », le guide propose un levier plus direct qu'un questionnaire : exiger un **écolabel reconnu** dans le cahier des charges plutôt que d'évaluer chaque fournisseur au cas par cas. Sur le matériel informatique, [EPEAT](https://www.epeat.net/) et [TCO Certified](https://tcocertified.com/) (déjà cités dans le tab « Outils d'évaluation fournisseurs ») peuvent être complétés par [Blue Angel](https://www.blauer-engel.de/en) (Ange Bleu), l'écolabel allemand qui couvre aussi les équipements informatiques et de bureau. Sur l'impression et le papier, [Imprim'Vert](https://www.imprimvert.fr/) (déchets dangereux, stockage sécurisé, suppression des produits CMR) et [FSC](https://fr.fsc.org/) (gestion durable des forêts dont provient le papier) sont les deux labels de référence. Exiger l'un de ces labels dans une clause d'appel d'offres reste plus simple à vérifier objectivement qu'une déclaration d'intention du fournisseur.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Porteur de projet`, `Responsable Partenariats`

Le critère 2.8 rejoint la [recommandation n°5 de la famille Spécifications](https://gr491.isit-europe.org/?famille=specifications&num_reco=5) du [GR491](https://gr491.isit-europe.org/) (INR), « Préparer le suivi du cycle de vie du projet et des indicateurs de performance / bénéfice NR », qui pose la question presque à l'identique : « Dans le processus d'achat (appel d'offre), des exigences d'engagement NR sont-elles demandées aux prestataires externes ? » — un critère classé « Incontournable » par le GR491.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Responsable Partenariats`, `Responsable RSE/Numérique soutenable`, `Porteur de projet`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (passées sous gouvernance du W3C en 2024) consacrent une recommandation dédiée, [**« Provide a supplier standards of practice document »**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-a-supplier-standards-of-practice-document) : appliquer des principes de durabilité dans la sélection et la gouvernance des fournisseurs, avec des politiques claires de vérification et d'évaluation des partenaires potentiels, et rendre publics ces partenariats ainsi que leur impact collectif.

Une autre recommandation du même référentiel, **« Use sustainable hosting »**, complète le critère côté matériel : « new hardware should be sourced from suppliers that commit to device longevity, patching, and repair options » — un fournisseur de matériel n'est un bon choix que s'il s'engage sur la durée de vie et la réparabilité de ses produits, ce qui rejoint directement le [critère 1.10](../../strategie/1-10_api-materiel/).

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin :

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 17 janvier 2025) marque ce critère **« Non validé »**, avec une justification qui nomme précisément le prestataire concerné : « Aucune disposition en cohérence avec le guide pratique pour des achats numériques responsables n'a été identifiée à ce jour avec le prestataire de service CGI qui assure la TMA (Tierce Maintenance Applicative) du produit FACE. »

Ce cas illustre une situation fréquente : le service a un prestataire de Tierce Maintenance Applicative clairement identifié, ce qui rend le critère directement actionnable (une clause environnementale à ajouter au prochain renouvellement de contrat), contrairement à des services où les fournisseurs sont plus diffus ou mal recensés.

Le [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) pointe une limite organisationnelle différente, également « En cours de validation » : « ce processus devrait être défini au niveau de Nantes Métropole et décliné sur l'ensemble des projets » — un constat qui rejoint le [critère 2.10](../2-10_services-tiers/) sur ce même service (justifié de façon identique). Contrairement au cas FACE où le fournisseur est identifié mais la clause absente, ici c'est la **gouvernance elle-même** qui manque : sans politique d'achat définie au niveau de la collectivité, chaque projet se retrouve à devoir la réinventer individuellement.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Responsable Partenariats`, `Responsable RSE/Numérique soutenable`

- le [critère 2.10](../2-10_services-tiers/) (services tiers) : la même démarche pour les services intégrés au produit ;
- le [critère 8.1](../../hebergement/8-1_demarche-hebergeur/) (démarche de l'hébergeur) : l'hébergeur est souvent le premier fournisseur à évaluer ;
- le [critère 8.2](../../hebergement/8-2_gestion-equipements/) (équipements de l'hébergeur) : la gestion du matériel, une question à poser à chaque fournisseur d'infrastructure ;
- le [critère 1.5](../../strategie/1-5_objectifs-environnementaux/) (objectifs environnementaux) : les objectifs du service s'étendent aux fournisseurs.

{{% /tab %}}
{{< /tabs >}}
