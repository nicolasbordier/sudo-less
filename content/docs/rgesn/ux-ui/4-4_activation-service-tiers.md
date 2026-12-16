---
weight: 400
title: "4.4 - Décision de l'utilisateur sur l'activation d'un service tiers"
description: "Critère 4.4 du RGESN : pourquoi et comment laisser l'utilisateur décider de l'activation d'un service tiers, plutôt que de le charger systématiquement par défaut."
icon: "cookie"
date: "2026-07-16T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique permet-il à l'utilisateur de décider de l'activation d'un service tiers ?

{{< table "table-borderless" >}}
|  |
| ---: |
| Version 2. Dernière mise à jour le 24 septembre 2024 |
{{< /table >}}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type**  | `Expérience et Interface utilisateur (UX / UI)` |
| **Critère**  | `4.4` |
| **Phase** | `Conception` |
| **Priorité** | `Recommandé` |
| **Difficulté** | `Faible` |
| **Applicabilité** | `N/A si le service ne repose pas sur un service tiers` |
| **Métiers concernés** | `Développeur` `Responsable Qualité` `Responsable de la protection des données` |
| **Permalink** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.4/ |
{{< /table >}}

---

###
### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Limiter le chargement de services tiers non nécessaires au bon fonctionnement du service. Par exemple, sans activation des cookies, certains lecteurs vidéo sont désactivés et en attente de consentement pour le visionnage la vidéo.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

En l'absence de criticité vis-à-vis des fonctionnalités essentielles du service, charger uniquement à la demande explicite de l'utilisateur les services tiers sous-jacents au service numérique.

Si le service tiers nécessite de traiter des données personnelles, ce critère s'inscrit dans la continuité de l'une des obligations du RGPD sur la demande de consentement avant l'éventuel traitement de données personnelles, y compris dans le cadre de la fourniture d'un service tiers.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le critère est validé si l'activation des services tiers intégrés au service numérique est conditionnée au consentement clair et explicite de l'utilisateur, du point de vue de la protection des données lorsque applicable, avec également une information spécifique sur le possible coût environnemental.

{{% /tab %}}
{{< /tabs >}}

---

###
### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable de la protection des données`

**1. Inventorier les services tiers** chargés à l'ouverture de chaque modèle de page : dans l'onglet **Réseau** des outils de développement, cache désactivé, trier par la colonne **Domaine** et relever tout ce qui ne vient pas du service lui-même. Puis qualifier chaque service, par exemple pour un service fictif :

| Service tiers | Chargé | Indispensable ? | Données personnelles | Décision |
|---|---|---|---|---|
| Paiement en ligne | à l'étape de paiement | oui | oui | aucun changement |
| Vidéo YouTube | à l'ouverture de la page | non | oui | façade et consentement |
| Carte interactive | à l'ouverture de la page | non | adresse IP | façade |
| Mesure d'audience tierce | à l'ouverture de la page | non | oui | consentement |

Un service indispensable au fonctionnement peut se charger sans demander : la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du RGESN ne vise que les services non critiques.

**2. Attendre le consentement** pour les services qui traitent des données personnelles. Le gestionnaire de consentement open source [tarteaucitron.js](https://tarteaucitron.io/) bloque par défaut les services tiers qu'il connaît (YouTube, Google Analytics, Facebook Pixel…) tant que l'utilisateur ne les a pas acceptés. Les boutons « Tout accepter » et « Tout refuser » doivent avoir la même importance ([critère 4.14](../4-14_dark-patterns/)).

**3. Charger à la demande avec une façade** pour les services coûteux à charger, comme un lecteur vidéo ou une carte : une image cliquable remplace le service tiers, qui ne se charge qu'au clic. C'est l'exemple de l'[« Objectif »](#rgesn-objectif) du RGESN, et la technique que présente le [critère 2.10](../../specifications/2-10_services-tiers/) avec [lite-youtube-embed](https://github.com/paulirish/lite-youtube-embed).

**4. Informer du coût environnemental**, comme l'exige le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) en plus du consentement. Mesurer dans l'onglet **Réseau** ce que le service tiers transfère au clic, et l'indiquer sur la façade :

```html
<lite-youtube videoid="VIDEO_ID" playlabel="Lire la vidéo : Visite de l'exposition"></lite-youtube>
<p>
  La lecture charge le lecteur de YouTube depuis les serveurs de Google :
  environ N Mo avant la vidéo elle-même (relevé dans l'onglet Réseau).
</p>
```

Un bandeau de consentement ne remplit pas cette exigence : il informe sur les données personnelles, pas sur le poids ni sur les serveurs sollicités.

**5. Documenter dans la déclaration** chaque service tiers, son mode d'activation et l'information affichée. Par exemple : « Les vidéos YouTube et la carte ne se chargent qu'au clic, après une information sur leur poids. Le paiement, indispensable, se charge à la dernière étape de la commande. »

{{% /tab %}}
{{< /tabs >}}

---

###
### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable de la protection des données`

Le critère 4.4 rejoint la [recommandation n°6 de la famille UX/UI](https://gr491.isit-europe.org/?famille=uxui&num_reco=6) du [GR491](https://gr491.isit-europe.org/) (INR), « Permettre aux utilisateurs de réduire leurs impacts », par son critère [« L'utilisateur peut-il controler l'activation de solutions tierces ? »](https://gr491.isit-europe.org/crit.php?id=6-uxui-les-connexions-externes-au-service-peuvent-apporter-cc68d9), en priorité **High**. Son test reprend mot pour mot la question du RGESN : « Le service numérique permet-il à l'utilisateur de décider de l'activation d'un service tiers ? »

Ses précisions donnent une raison qui ne relève pas de l'environnement : un service tiers peut « lier l'utilisateur avec des pratiques auxquelles il n'adhère pas ». D'où la règle : « Le choix de l'utilisation des services tiers doit être transparent et dévolu à l'utilisateur. »

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable de la protection des données`

Le chapitre [« 7.5 Plugins et widgets (service tiers) »](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/7-realiser-et-developper/7-5-plugins-et-widgets) du guide des Designers Éthiques cite **explicitement le critère 4.4** : « Laisser l'utilisateur décider de l'activation d'un service tiers permet de valider le critère 4.4 » du RGESN. Le chapitre, que cite aussi le [critère 2.10](../../specifications/2-10_services-tiers/), pose deux questions à la suite : le service tiers est-il nécessaire ? Et s'il l'est, doit-il se charger pour tous les visiteurs, ou seulement pour ceux qui le demandent ?

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable Qualité`

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent ce critère dans la fiche [**« Address unsustainable practices in your supply chain as if they were your own »**](https://www.w3.org/TR/web-sustainability-guidelines/#address-unsustainable-practices-in-your-supply-chain-as-if-they-were-your-own), que cite aussi le [critère 2.10](../../specifications/2-10_services-tiers/). Au-delà du choix du service tiers, elle recommande de ne charger le contenu tiers **qu'au moment où l'utilisateur interagit avec lui**, et non au chargement de la page : c'est le mécanisme que demande le critère 4.4.

{{% /tab %}}
{{< /tabs >}}

---

###
### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expériences" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Non applicable »** : « Le service tiers Chorus est nécessaire au fonctionnement du produit à des fins de vérifications réglementaires. » Ce statut ne correspond pas à l'applicabilité du critère, « N/A si le service ne repose pas sur un service tiers » : FACE repose justement sur Chorus. Comme Chorus est indispensable, il peut se charger sans demander ; le critère pouvait donc être **« Validé »**, à condition qu'aucun autre service tiers ne se charge par défaut.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère **« Validé »** (évaluation du 21 septembre 2026). Leur outil de mesure d'audience, Wysistat, se charge pourtant par défaut : selon la justification, l'utilisateur ne peut l'empêcher qu'avec une « extension de blocage » ou un mode de navigation « qui refuse les scripts tiers ». Le critère demande l'inverse : une activation « conditionnée au consentement clair et explicite de l'utilisateur ». L'inscription à la lettre d'information, en revanche, n'appelle Mailchimp qu'à l'envoi du formulaire.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) le marque aussi **« Validé »**, avec la « possibilité de désactiver le transfert de données via Matomo ». Une désactivation après coup n'est pas une activation décidée par l'utilisateur, et la déclaration ne mentionne pas d'information sur le coût environnemental.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le marque **« En cours de validation »**. Son site utilise tarteaucitron.js, et les services tiers attendent le consentement, avec une exception que relève la déclaration elle-même : YouTube, « ce qui est plutôt étonnant ». Il y en a une seconde : la configuration du site charge l'outil de mesure d'audience Piano Analytics avant tout choix de l'utilisateur, dans un mode restreint dit « essentiel » (relevé du 13 décembre 2026). Ce mode vise l'exemption de consentement de la CNIL, mais le critère 4.4 demande que l'utilisateur décide de l'activation de tout service tiers non essentiel au fonctionnement.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : `Développeur`, `Responsable de la protection des données`

- le [critère 2.10](../../specifications/2-10_services-tiers/) (impacts environnementaux des services tiers) : le 2.10 porte sur le **choix** du service tiers, le 4.4 sur le **moment** de son activation. Un service tiers peut être le plus sobre de sa catégorie et se charger pourtant pour tous les visiteurs ;
- le [critère 4.1](../4-1_lecture-automatique/) (lecture automatique) : un lecteur vidéo tiers chargé au clic ne peut pas démarrer seul ;
- le [critère 4.3](../4-3_parcours-navigation/) (parcours de navigation) : l'outil d'analyse d'audience qu'il demande doit être respectueux de la vie privée ;
- le [critère 4.14](../4-14_dark-patterns/) (procédés manipulatoires) : un bandeau de consentement qui met en avant « Tout accepter » en est un.

{{% /tab %}}
{{< /tabs >}}
