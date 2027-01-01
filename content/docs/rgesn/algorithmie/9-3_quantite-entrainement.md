---
weight: 300
title: "9.3 - Limiter la quantité d'entraînement"
description: "Critère 9.3 du RGESN : réutiliser un modèle pré-entraîné, affiner seulement ce qui est nécessaire, mesurer l'énergie de chaque entraînement face à sa précision, et entraîner là où l'électricité est peu carbonée."
icon: "model_training"
date: "2026-10-30T00:00:00+01:00"
lastmod: "2026-12-06T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique a-t-il mis en place des mécanismes visant à limiter la quantité d'entraînement nécessaire à son fonctionnement ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Algorithmie |
| **Critère** | 9.3 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Fort |
| **Applicabilité** | N/A si le service numérique n'inclut pas de phase d'entraînement |
| **Métiers concernés** | Porteur de projet, Data Scientist, Architecte Logiciel, Responsable RSE/Numérique soutenable |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/9.3/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Limiter la phase d'entraînement utilisée par le service numérique en choisissant des modèles déjà existants et pré-entraînés. Éviter le surentraînement en maîtrisant la consommation énergétique du mécanisme choisi.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Utiliser un modèle déjà entraîné ou, à défaut, un fine-tuning d'un modèle pré-entraîné.

Mettre en œuvre les outils permettant la production de métriques de consommation de ressources (CPU / GPU / TPU / énergies, etc.) et les mettre en corrélation avec des métriques de qualité (précision, etc.) afin de limiter la consommation au juste nécessaire.

S'assurer de l'utilisation de CPU, de GPU ou de TPU efficaces, dont la localisation géographique est cohérente avec les activités concernées et qui minimise l'empreinte environnementale (en particulier, dans un pays à l'intensité carbone la plus faible possible).

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Avant la conception du service, faire un état de l'art des modèles existants pouvant s'apparenter à la fonctionnalité visée. Utiliser un modèle pré-entraîné, si nécessaire en ajoutant des composants complémentaires (fine-tuning). Si le service n'utilise pas un modèle préexistant (déjà entraîné ou pré-entraîné), justifier dans la déclaration d'écoconception en quoi le cas d'usage est différent de ce qui existe dans l'état de l'art.

Par ailleurs, pour valider le critère, le service devrait avoir mis en place le suivi d'indicateurs de consommation de ressources et de qualité des fonctions de la phase d'apprentissage pour assurer l'optimisation de la quantité d'entraînement sous-jacente au fonctionnement du service.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Data Scientist

**1. Estimer avant de lancer.** Le [document de cadrage d'EcoInfo](https://hal.science/hal-03853135) sur les projets d'IA (2022) en donne les éléments : ordre de grandeur du nombre de paramètres, nombre d'entraînements prévus sur toute la vie du service et nombre d'exécutions du modèle (une fourchette suffit), heures de calcul sur processeur et sur carte graphique, PUE et lieu du centre de données. Le calcul est simple : l'énergie est celle du processeur, de la carte graphique et de la mémoire, multipliée par le PUE ; les émissions sont cette énergie multipliée par le facteur d'émission de l'électricité, qui dépend du lieu et du moment. Le calculateur [Green Algorithms](https://calculator.green-algorithms.org/) fait ce calcul en ligne, et y ajoute une part de la fabrication du matériel, que CodeCarbon ne compte pas. Le document rappelle que la sobriété d'un service ne tient pas à l'efficacité d'un seul calcul, mais à cette efficacité multipliée par l'usage total : d'où l'intérêt de compter aussi les réentraînements ([critère 9.5](../9-5_frequence-reentrainement/)).

**2. Mesurer chaque entraînement** et le mettre en regard de sa qualité. Avec CodeCarbon :

```python
from codecarbon import OfflineEmissionsTracker

# output_methods=[] : pas de fichier CSV
suivi = OfflineEmissionsTracker(country_iso_code="FRA", output_methods=[])
suivi.start()
modele.fit(X_entrainement, y_entrainement)
emissions = suivi.stop()                              # kgCO2eq
energie = suivi.final_emissions_data.energy_consumed  # kWh
precision = modele.score(X_test, y_test)
```

Testé le 16 décembre 2026 avec CodeCarbon 3.3.3 (voir le [critère 9.2](../9-2_methode-apprentissage/)), qui remplace l'ancien paramètre `save_to_file` par `output_methods`. Sans accès en lecture aux compteurs RAPL du processeur (`/sys/class/powercap`), CodeCarbon se replie sur une estimation à partir de la charge du processeur, et l'indique dans son journal, avec la commande qui donne cet accès. Pour une mesure, il faut le lui donner.

**3. Arrêter l'entraînement quand la qualité ne progresse plus.** La plupart des bibliothèques le permettent : `early_stopping=True` dans scikit-learn, le rappel `EarlyStopping` dans Keras. L'entraînement s'interrompt dès que le score sur un jeu de validation cesse de progresser.

**4. Tracer la courbe précision–énergie** des essais successifs : au-delà d'un certain point, chaque point de précision coûte beaucoup plus d'énergie que le précédent. Le niveau de satisfaction du [critère 9.1](../9-1_necessite-entrainement/) indique où s'arrêter.

**5. Choisir où et quand entraîner** : dans un pays dont l'électricité est peu carbonée ([critère 8.6](../../hebergement/8-6_localisation/)), sur du matériel récent et bien occupé, et au moment où le réseau est le moins carboné pour les entraînements qui peuvent attendre ([critère 8.10](../../hebergement/8-10_decalage-asynchrone/)).

**6. Documenter** dans la déclaration d'écoconception : le modèle de départ, ce qui a été entraîné, l'énergie et la précision obtenues.

{{% /tab %}}

{{% tab tabName="Réutiliser plutôt qu'entraîner" %}}

Profil(s) métier concerné(s) : Data Scientist, Architecte Logiciel

Du moins coûteux au plus coûteux :

| Approche | Ce qui est entraîné |
|---|---|
| Modèle pré-entraîné utilisé tel quel | Rien |
| Affinage partiel (LoRA, dernières couches) | Une petite partie des paramètres |
| Affinage complet d'un modèle pré-entraîné | Tous les paramètres, à partir d'un point de départ |
| Entraînement depuis zéro | Tous les paramètres, depuis le hasard |

**L'état de l'art se consulte avant de concevoir**, comme le demande le moyen de test : catalogues de modèles par tâche (le Hub de Hugging Face, par exemple), articles et modèles publiés par la communauté. D'autres catalogues sont cités dans l'onglet [« RIA (GreenIT) »](#sources-ria-greenit).

**L'affinage partiel change l'ordre de grandeur.** Pour GPT-3, les auteurs de [LoRA](https://arxiv.org/abs/2106.09685) indiquent que la méthode « {{< lang en >}}can reduce the number of trainable parameters by 10,000 times and the GPU memory requirement by 3 times{{< /lang >}} », par rapport à un affinage complet.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="AFNOR SPEC 2314" %}}

Profil(s) métier concerné(s) : Data Scientist, Responsable RSE/Numérique soutenable

L'[AFNOR Spec 2314](https://www.boutique.afnor.org/fr-fr/norme/afnor-spec-2314/referentiel-general-pour-lia-frugale-mesurer-et-reduire-limpact-environneme/fa208976/421140) propose une méthode d'évaluation des impacts sur tout le cycle de vie du service d'IA, entraînement compris : c'est le cadre des indicateurs que le 9.3 demande de suivre.

Mistral AI l'a appliquée à son modèle Mistral Large 2, dans une [analyse du cycle de vie](https://mistral.ai/fr/news/our-contribution-to-a-global-environmental-standard-for-ai) publiée le 22 juillet 2025. L'étude a été menée avec Carbone 4 et le soutien de l'ADEME, et relue par les cabinets Resilio et Hubblo. Elle chiffre l'empreinte de Mistral Large 2 en janvier 2025, « après 18 mois d'utilisation » : 20,4 ktCO2eq, 281 000 m³ d'eau consommée et 660 kg d'équivalent antimoine. Ce total couvre tout le cycle de vie du modèle à cette date, fabrication du matériel comprise ; l'entraînement et l'inférence en font ensemble 85,5 % des émissions, sans que la part de chacun soit publiée. L'éditeur juge essentiels trois indicateurs : l'impact absolu de l'entraînement, l'impact marginal de chaque inférence ([critère 9.7](../9-7_strategie-inference/)), et la part de l'inférence dans l'impact de tout le cycle de vie, qui montre si l'entraînement est suffisamment amorti.

{{% /tab %}}

{{% tab tabName="RIA (GreenIT)" %}}

Profil(s) métier concerné(s) : Data Scientist, Architecte Logiciel

Le [RIA](https://ria.greenit.fr/) du Collectif GreenIT en fait sa fiche [0018 « Utiliser des modèles déjà entraînés »](https://ria.greenit.fr/fr/fiches/RIA_0018-utiliser-des-modeles-deja-entraines) : aucun modèle développé sans recherche préalable d'un modèle déjà entraîné qui réponde au besoin. Elle cite les catalogues de modèles de Kaggle, de Hugging Face et de TensorFlow.

Il rattache aussi au 9.3 sa fiche 0019, sur les critères qui justifient un réentraînement, qui relève plutôt du [critère 9.5](../9-5_frequence-reentrainement/).

{{% /tab %}}

{{% tab tabName="Ce que la loi impose" %}}

Profil(s) métier concerné(s) : Porteur de projet, Responsable RSE/Numérique soutenable

Le [règlement européen sur l'intelligence artificielle](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX:32024R1689) (règlement (UE) 2024/1689) impose, depuis le 2 août 2025, aux fournisseurs de modèles d'IA à usage général une documentation technique qui comprend « les ressources informatiques utilisées pour entraîner le modèle » et « la consommation d'énergie connue ou estimée du modèle » (article 53 et annexe XI). Si elle est inconnue, la consommation « peut être estimée en s'appuyant sur des informations concernant les ressources informatiques utilisées ».

Cette documentation est fournie, sur demande, au Bureau de l'IA et aux autorités nationales ; elle n'est pas publique. Les modèles publiés sous licence libre, poids compris, en sont dispensés, sauf s'ils présentent un risque systémique. Un service qui utilise ou affine un modèle existant n'est en général pas visé : d'après les [lignes directrices de la Commission européenne](https://digital-strategy.ec.europa.eu/en/faqs/guidelines-obligations-gpai-providers) (juillet 2025), celui qui affine un modèle n'en devient le fournisseur que si l'affinage mobilise plus du tiers du calcul de l'entraînement initial. Pour les autres, le suivi que demande le 9.3 reste une démarche volontaire.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Data Scientist, Responsable RSE/Numérique soutenable

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026), dans la fiche [**« {{< lang en >}}Establish responsible practices around AI and emerging or disruptive technologies{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#establish-responsible-practices-around-ai-and-emerging-or-disruptive-technologies), demandent d'« {{< lang en >}}Optimize models and deployment processes for efficiency{{< /lang >}} » et de mesurer les impacts « {{< lang en >}}throughout their lifecycle{{< /lang >}} », y compris ceux des tiers, avec « {{< lang en >}}credible estimates{{< /lang >}} » à défaut de données directes.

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

**compar:IA** illustre la première ligne du tableau de l'onglet [« Réutiliser plutôt qu'entraîner »](#complement-reutiliser-plutot-quentrainer) : il n'entraîne aucun modèle et fait appel à des modèles existants. Sa [déclaration d'écoconception](https://arene.comparia.beta.gouv.fr/eco-design) reconnaît une limite : l'impact de l'entraînement de ces modèles, réalisé par leurs éditeurs, ne peut pas être mesuré directement.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Data Scientist

- le [critère 9.2](../9-2_methode-apprentissage/) (méthode) : la méthode la plus simple d'abord ;
- le [critère 9.4](../9-4_donnees-apprentissage/) (données) : moins de données, c'est aussi moins d'entraînement ;
- le [critère 9.5](../9-5_frequence-reentrainement/) (réentraînement) : chaque nouvel entraînement repasse par la même mesure ;
- le [critère 8.10](../../hebergement/8-10_decalage-asynchrone/) (traitements décalés) : un entraînement est un calcul asynchrone.

{{% /tab %}}
{{< /tabs >}}
