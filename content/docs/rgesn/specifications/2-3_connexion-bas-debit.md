---
weight: 300
title: "2.3 - Connexion bas débit ou hors connexion"
description: "Critère 2.3 du RGESN : pourquoi et comment garantir l'utilisabilité d'un service numérique via une connexion bas débit (3G, 512 Kbit/s) ou hors connexion."
icon: "wifi_off"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique est-il utilisable via une connexion bas débit ou hors connexion ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Spécifications |
| **Critère** | 2.3 |
| **Phase** | Conception |
| **Priorité** | Recommandé |
| **Difficulté** | Moyen |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Responsable IT, Responsable RSE/Numérique soutenable, Développeur |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.3/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Si le service numérique s'adresse à un large public, le **niveau de connectivité n'est pas maîtrisé**. Il est nécessaire de veiller à **ne pas exclure certains publics** qui n'ont pas accès à de hauts débits : en plus de permettre de réduire la fracture numérique, il s'agit d'une bonne pratique pour l'environnement.

En effet, les utilisateurs n'ont pas toujours conscience de ce qui ralentit un service numérique : la connexion réseau, le service numérique ou le terminal utilisé ? Un service numérique **plus léger** a beaucoup moins besoin de ressources réseaux pour fonctionner.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

**Tester l'utilisabilité du service avec des connexions bas débit**, mesurer et améliorer le temps de réponse. Les contenus peuvent être servis en **qualité dégradée** lorsque cela s'avère nécessaire.

Il est recommandé aux **applications natives** de prévoir un **mode hors ligne** sur les fonctionnalités qu'il est techniquement possible de fournir hors ligne.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

L'utilisabilité du service devra être testée avec des connexions bas débit (**3G en mobilité** et **512 Kbit/s en fixe**) ou hors connexion.

Le critère est **validé** si le service numérique est utilisable **sans connexion au réseau** ou avec une **connexion bas débit**. Le débit minimum sera présenté dans la **déclaration d'écoconception**.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="3" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

**1. Fixer les deux profils de test** du moyen de test, 3G en mobilité et 512 kbit/s en fixe, en précisant le débit montant et la latence, que le critère ne donne pas. Par exemple :

| Profil | Descendant | Montant | Latence |
|---|---|---|---|
| 3G, profil « Regular 3G » des outils de développement de Firefox | 750 kbit/s | 250 kbit/s | 100 ms |
| Fixe bas débit | 512 kbit/s | 256 kbit/s | 100 ms |

**2. Calculer le temps minimal** avant de tester : le poids transféré fixe un plancher. À 512 kbit/s, chaque Mo transféré demande près de 16 secondes (8 000 kbit ÷ 512), latence non comprise : un parcours qui transfère 3 Mo ne descend pas sous 47 secondes. C'est le budget du [critère 6.1](../../frontend/6-1_poids-requetes-ecran/) qui rend un service utilisable à bas débit.

**3. Tester les parcours critiques sous chaque profil**, au navigateur avec un profil personnalisé des outils de développement (voir [« Outils de test »](#complement-outils-de-test)), ou automatiquement. Avec sitespeed.io, d'après sa documentation, le profil fixe s'écrit ainsi (sous Linux, la limitation demande d'abord `sudo modprobe ifb numifbs=1` sur la machine hôte) :

```sh
docker run --cap-add=NET_ADMIN --rm sitespeedio/sitespeed.io \
  -c custom --downstreamKbps 512 --upstreamKbps 256 --latency 100 \
  --connectivity.engine throttle https://exemple.fr/
```

**4. Vérifier que rien n'expire avant la fin.** À bas débit, ce sont souvent les délais d'attente qui cassent le service, plus que la lenteur : une requête abandonnée par le client au bout de 10 secondes, un envoi de fichier coupé par le serveur. Calculer la durée de chaque envoi au débit montant : 5 Mo à 256 kbit/s demandent plus de 2 min 30 (40 000 kbit ÷ 256 = 156 s).

**5. Prévoir une version dégradée** des contenus lourds, comme le permet la mise en œuvre : images plus petites, vidéo en définition réduite ([critère 5.3](../../contenus/5-3_definition-videos/)), chargement à la demande. Le plus sûr est de laisser le choix à l'utilisateur, par exemple avec un lien vers une version allégée. L'API Network Information (`navigator.connection`), qui estime le débit, n'existe que dans les navigateurs basés sur Chromium : elle peut suggérer ce choix, pas le remplacer.

**6. Pour une application native, tester le mode hors ligne** (onglet [« Mode hors ligne »](#complement-mode-hors-ligne)) en mode avion, sur chaque fonctionnalité qui peut s'en passer.

**7. Documenter** dans la déclaration d'écoconception : les profils testés (débits et latence), la date, le résultat et la durée de chaque parcours critique, et ce qui fonctionne sans connexion.

{{% /tab %}}

{{% tab tabName="Mode hors ligne" %}}

Profil(s) métier concerné(s) : Développeur

Pour les **applications natives**, le mode hors ligne recommandé par le critère repose concrètement sur une architecture dite **offline-first**, articulée autour de trois briques :

- **Stockage local persistant** : conserver en local (base [Room](https://developer.android.com/training/data-storage/room) sur Android, [Core Data](https://developer.apple.com/documentation/coredata) sur iOS, ou une solution multiplateforme fondée sur SQLite comme [SQLDelight](https://sqldelight.github.io/sqldelight/) ou [WatermelonDB](https://watermelondb.dev/)) les données déjà consultées, pour que l'application les affiche même sans réseau plutôt que d'échouer sur un écran vide.
- **File d'attente des actions écrites hors ligne** (« outbox ») : toute action de l'utilisateur nécessitant le réseau (envoi d'un formulaire, like, modification) est enregistrée localement puis rejouée automatiquement dès la reconnexion, via une tâche différée — [WorkManager](https://developer.android.com/topic/libraries/architecture/workmanager) sur Android, [Background Tasks](https://developer.apple.com/documentation/backgroundtasks) sur iOS — plutôt que d'échouer silencieusement ou de bloquer l'utilisateur.
- **Indication claire de l'état de synchronisation** : signaler à l'utilisateur qu'il consulte des données en cache ou que des actions sont en attente d'envoi, pour éviter toute confusion sur ce qui a réellement été pris en compte côté serveur.

La **gestion des conflits** (une même donnée modifiée hors ligne puis à nouveau côté serveur entre-temps) doit être anticipée dès la conception : stratégie « la dernière écriture gagne », fusion, ou résolution manuelle par l'utilisateur selon la criticité de la donnée.

{{% /tab %}}

{{% tab tabName="Outils de test" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Pour tester ce critère, trois approches complémentaires :

- Les **outils de développement des navigateurs** (gratuits) simulent un débit réduit en local. Dans Firefox, ouvrir les outils (`F12`), aller dans l'onglet **Réseau** et choisir un profil dans le menu de limitation du débit, par exemple **Regular 3G** (750 kbit/s), le profil 3G de l'étape 1 de la [« Mise en œuvre »](#complement-mise-en-oeuvre). Chrome et Edge permettent en plus d'y créer un profil personnalisé, par exemple le profil fixe à 512 kbit/s.
- [WebPageTest](https://www.webpagetest.org/) (offre gratuite) exécute le test sur des machines réparties dans le monde, dont il bride la connexion selon des profils prédéfinis (dont 3G) : la mesure ne dépend ni du poste ni du réseau de la personne qui teste.
- Pour **automatiser ce test en CI/CD** : [sitespeed.io](https://www.sitespeed.io/documentation/sitespeed.io/connectivity/), avec la commande de l'étape 3 de la [« Mise en œuvre »](#complement-mise-en-oeuvre), ou [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci), qui accepte un débit personnalisé via `settings.throttling` (voir la page [Implémentation](../../../outils/par-phase-projet/implementation/)). Par défaut, Lighthouse charge la page sans bridage puis calcule le temps qu'elle aurait pris à ce débit ; `throttlingMethod: 'devtools'` bride réellement la connexion.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Responsable RSE/Numérique soutenable

Le critère 2.3 rejoint la [recommandation n°6 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=6) du [GR491](https://gr491.isit-europe.org/) (INR), « S'assurer que l'utilisation du service permet le contrôle des impacts », qui porte directement sur les flux échangés — le levier concret pour rendre un service utilisable à bas débit : les flux échangés sont-ils limités ? Le nombre de requêtes fait-il l'objet d'un suivi ? Les volumétries d'échange sont-elles évaluées et réduites (compression, minification) ? Y a-t-il des fichiers en double ? Combien de domaines différents sont sollicités ?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Le chapitre [« Tester, évaluer et maintenir »](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/8-tester-evaluer-et-maintenir) du guide des Designers Éthiques cite explicitement ce critère 2.3, avec une recommandation directement actionnable : « vérifier que le service fonctionne bien sur des connexions dégradées, par exemple 3G ». L'objectif rappelé est le même que celui du RGESN : éviter que les utilisateurs se sentent contraints de renouveler leur matériel ou leur abonnement pour accéder au service.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent les deux volets du critère :

- [**« {{< lang en >}}Provide cross-platform compatibility support{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support) demande de tester avec des connexions lentes, limitées ou instables (« {{< lang en >}}slow, restricted or unstable connections{{< /lang >}} ») ;
- [**« {{< lang en >}}Optimize caching and support offline access{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#optimize-caching-and-support-offline-access) demande de garder les contenus et fonctions essentiels disponibles pendant une coupure du réseau (« {{< lang en >}}Keep essential content and functionality available during network interruptions{{< /lang >}} »), par exemple avec une Progressive Web App et un Service Worker. Elle étend ainsi au web le mode hors ligne que le RGESN recommande aux applications natives.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) chiffre son test : « La page d'accueil non authentifiée, d'un poids total d'environ 1,35 Mo de données transférées (compressées), met environ 15 secondes pour être chargée complètement, et être utilisable, sur un profil de connexion **Regular 3G** (750 kbps). » Ce temps correspond au plancher que donne l'étape 2 de la [« Mise en œuvre »](#complement-mise-en-oeuvre) : 1,35 Mo à 750 kbit/s demandent au moins 14,4 secondes. La page authentifiée donne le même résultat, et les pages suivantes sont plus rapides, le service étant une application monopage (SPA). La déclaration ne teste pas en revanche le profil fixe à 512 kbit/s que demande aussi le moyen de test.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) documentent un test allant plus loin que la seule simulation en DevTools : testé sous Firefox avec le profil « Regular 2G » (250 kbit/s) après vidage du cache, un débit inférieur aux deux seuils du moyen de test, puis validé en conditions réelles **en train, y compris dans des tunnels et lors de coupures réseau** (vidéo à l'appui). Grâce à Next.js et une architecture PWA, le texte se charge en priorité, les images suivent en lazy loading, et un système de cache permet une consultation hors connexion des contenus déjà chargés — « ce qui est pratique dans le train par exemple. »

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Responsable IT, Développeur

- le [critère 2.1](../2-1_profils-materiels/) (profils de matériels) : le profil de connexion à retenir ;
- le [critère 6.1](../../frontend/6-1_poids-requetes-ecran/) (poids et requêtes par écran) : le poids fixe le temps de chargement en bas débit ;
- le [critère 6.2](../../frontend/6-2_cache-navigateur/) (cache navigateur) : une ressource en cache ne repasse pas par le réseau ;
- le [critère 6.3](../../frontend/6-3_compression-ressources/) (compression des ressources) : moins de données à transférer ;
- le [critère 6.5](../../frontend/6-5_chargement-ressources/) (chargement des seules ressources utiles) : ne transférer que ce qui sert.

{{% /tab %}}
{{< /tabs >}}
