---
weight: 900
title: "4.9 - Limitation des requêtes serveur lors de la saisie utilisateur"
description: "Critère 4.9 du RGESN : pourquoi et comment limiter les requêtes envoyées au serveur pendant la saisie, en encadrant l'autocomplétion (3 caractères, 500 ms, activation au choix de l'utilisateur)."
icon: "keyboard"
date: "2026-10-20T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique limite-t-il les requêtes serveur lors de la saisie utilisateur ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.9 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Faible |
| **Applicabilité** | N/A si le service numérique ne comporte pas d'IHM |
| **Métiers concernés** | Développeur, Architecte Logiciel |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.9/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Une partie de l'empreinte énergétique des services numériques est liée à la volumétrie des données échangées sur les réseaux. L'objectif est donc de réduire la volumétrie de données pour le service en évitant de réaliser des requêtes client/serveur inutiles (par exemple dans un contexte de formulaire, de suggestion de résultats, etc.). Dans la plupart des cas, cette réduction pourra se faire sans dégradation de l'expérience utilisateur.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Pour réduire les échanges entre serveurs et utilisateurs, il est important que les services numériques réduisent les appels à des API, scripts, librairies ou polices de caractères tiers.

Il est conseillé de limiter la complétion automatique en ligne. Ces mécanismes d'autocomplétion ou de suggestion qui visent à compléter automatiquement ou suggérer des options nécessitent beaucoup de requêtes vers le serveur. Si un tel mécanisme est mis en place car justifié du point de vue utilisateur, il est préconisé d'attendre par exemple d'avoir trois caractères et 500 ms après chaque saisie avant de lancer une requête réseau. Alternativement, il est possible de laisser le choix à l'utilisateur d'activer l'autocomplétion s'il le souhaite (opt in) via un élément de configuration.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Pour valider le critère, s'assurer que le service ne propose pas d'autocomplétion ; dans le cas contraire, vérifier que l'autocomplétion est justifiée du point de vue de l'utilisateur et contrôler périodiquement que l'autocomplétion attend un délai d'au moins 500 ms avant de s'activer et au moins 3 caractères saisis. L'interface utilisateur permet de désactiver l'autocomplétion.

Le nombre de requêtes HTTP entre client et serveur est à contrôler et à suivre dans le temps.

De même, examiner périodiquement l'absence de requêtes identiques et redondantes.

Vérifier que les requêtes externes effectuées en appelant le site (en vidant le cache ou en utilisant une extension appropriée) sont effectivement celles nécessaires à l'exécution du service.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

**1. Décider, champ par champ, s'il faut des suggestions.** Par exemple, pour un service fictif :

| Champ | Valeurs possibles | Choix |
|---|---|---|
| Pays | environ 200, stables | `<datalist>` livrée avec la page |
| Commune | environ 35 000 | autocomplétion serveur, désactivée par défaut |
| Recherche dans les articles | texte libre | aucune suggestion, recherche à la validation |

`<datalist>` ne fait aucune requête pendant la saisie (voir l'onglet [RWEB](#sources-rweb-greenit)). Firefox pour Android n'affiche pas ses suggestions, mais le champ reste utilisable en saisie libre.

**2. Si une autocomplétion serveur reste nécessaire, l'encadrer** comme le demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) :

```html
<label for="recherche">Rechercher une commune</label>
<input id="recherche" type="search">
<label>
  <input id="suggestions-actives" type="checkbox">
  Afficher des suggestions pendant la saisie
</label>
```

```js
const MIN_CARACTERES = 3;
const DELAI_MS = 500;

const champ = document.querySelector('#recherche');
const optIn = document.querySelector('#suggestions-actives');
const cache = new Map();
let minuterie;
let controleur;

champ.addEventListener('input', () => {
  clearTimeout(minuterie);
  controleur?.abort(); // une réponse à la saisie précédente ne doit plus s'afficher
  const saisie = champ.value.trim().toLowerCase();
  if (!optIn.checked || saisie.length < MIN_CARACTERES) return;

  minuterie = setTimeout(async () => {
    if (cache.has(saisie)) return afficher(cache.get(saisie));

    controleur = new AbortController();
    try {
      const reponse = await fetch(
        `/api/communes?q=${encodeURIComponent(saisie)}&limit=5`,
        { signal: controleur.signal }
      );
      const resultats = await reponse.json();
      cache.set(saisie, resultats);
      afficher(resultats); // affichage propre à votre interface
    } catch (erreur) {
      if (erreur.name !== 'AbortError') throw erreur;
    }
  }, DELAI_MS);
});
```

- **Case à cocher `#suggestions-actives`** : l'autocomplétion est désactivée par défaut et activée au choix de l'utilisateur, l'« {{< lang en >}}opt in{{< /lang >}} » de la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du RGESN. Elle répond aussi au moyen de test : « L'interface utilisateur permet de désactiver l'autocomplétion. »
- **`MIN_CARACTERES = 3`** : aucune requête tant que la saisie compte moins de trois caractères.
- **`clearTimeout` + `setTimeout(…, DELAI_MS)`** : la technique dite du *debounce*. Chaque frappe annule la minuterie précédente, donc la requête ne part que **500 ms après la dernière frappe**, le « 500 ms après chaque saisie » du RGESN. Un utilisateur qui tape « montpellier » d'un trait ne déclenche qu'une seule requête, au lieu de neuf avec le seul seuil de trois caractères (une par frappe à partir de la troisième).
- **`cache`** : une saisie déjà interrogée (par exemple après un retour arrière) est servie depuis la mémoire, ce qui répond au moyen de test « examiner périodiquement l'absence de requêtes identiques et redondantes ».
- **`AbortController`** : à chaque frappe, le navigateur abandonne la requête encore sans réponse : ses suggestions, dépassées, ne s'affichent pas. Le serveur a pu commencer à la traiter : c'est le *debounce* qui réduit la charge côté serveur.
- **`limit=5`** : la limitation du nombre de résultats recommandée par RWEB, et la consigne du [W3C](#sources-w3c-web-sustainability-guidelines) de ne transférer que les données nécessaires.

**3. Contrôler avec les outils de développement** :

- onglet **Réseau**, filtre **Fetch/XHR** : taper un mot et compter les requêtes. Il doit y en avoir une par pause de saisie, et aucune en dessous de trois caractères ;
- case **Désactiver le cache** cochée, puis rechargement : c'est la méthode « en vidant le cache » du RGESN pour lister les requêtes externes. Dans Chrome, le filtre `-domain:mon-service.fr` ne laisse apparaître que les requêtes vers des tiers.

**4. Documenter dans la déclaration** les champs à suggestions et leurs réglages. Par exemple : « Autocomplétion des communes désactivée par défaut, à partir de 3 caractères et 500 ms après la dernière frappe, 5 résultats au plus. Saisir "montpellier" d'un trait déclenche une requête. Liste des pays en `<datalist>`, sans requête. »

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="4" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur

Le critère 4.9 rejoint la [recommandation n°7 de la famille UX/UI](https://gr491.isit-europe.org/?famille=uxui&num_reco=7) du [GR491](https://gr491.isit-europe.org/) (INR), « "{{< lang en >}}Barebone Iteration{{< /lang >}}" : Itérer votre solution jusqu'au minimalisme "acceptable" par vos utilisateurs », via son [critère consacré aux moteurs de recherche internes](https://gr491.isit-europe.org/crit.php?id=7-uxui-lutilisation-des-moteurs-de-recherches-internes-au-cfd836) : « Est-ce que les recherches les plus fréquentes ont été étudiées et adressées pour qu'elles soient ou mises en cache ou affichées à l'utilisateur sans envoi de requête ou clics inutiles ? »

Le GR491 aborde le sujet sous un angle complémentaire au RGESN : plutôt que d'encadrer *le moment* où la requête part (seuil de caractères, délai), il propose d'**éviter la requête elle-même** en analysant au préalable les recherches les plus fréquentes, pour les servir depuis un cache. Ses tests demandent notamment si « une liste des requêtes les plus formulées est-elle constituée ? » et s'il existe « des solutions d'accompagnement de l'utilisateur dans la qualification de sa recherche afin de limiter le nombre de requêtes envoyées au serveur ». Les précisions du critère résument l'enjeu : un moteur de recherche interne est un atout de sobriété (il raccourcit la navigation), à condition de « réduire les échanges entre votre service et les serveurs distants pour ne pas annuler le bénéfice acquis ».

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) a une correspondance directe et explicitement étiquetée « RGESN 4.9 » : la fiche [**RWEB 0014 — « Préférer la saisie assistée à l'autocomplétion »**](https://rweb.greenit.fr/fr/fiches/RWEB_0014-preferer-la-saisie-assistee-a-l-autocompletion), notée **3/5** sur l'échelle d'impact environnemental. Elle part du même constat que le RGESN : « À chaque caractère saisi, une requête est envoyée au serveur pour récupérer les résultats appropriés. » Et propose une alternative : la **saisie assistée**, « qui consiste à guider l'utilisateur par un ensemble d'informations et d'indices gérés localement, ce qui réduit les échanges avec le serveur ».

Si l'autocomplétion reste nécessaire, la fiche liste les mêmes leviers que le RGESN (délai de quelques dixièmes de seconde, nombre minimum de caractères), en ajoute un troisième — la **limitation du nombre de résultats affichés** — et propose, pour les listes de petite taille, de supprimer complètement les allers-retours avec l'élément HTML natif `<datalist>` :

```html
<label for="ice-cream-choice">Choose a flavor:</label>
<input list="ice-cream-flavors" id="ice-cream-choice" name="ice-cream-choice" />

<datalist id="ice-cream-flavors">
  <option value="Chocolate"></option>
  <option value="Coconut"></option>
  <option value="Mint"></option>
  <option value="Strawberry"></option>
  <option value="Vanilla"></option>
</datalist>
```

Les suggestions sont livrées une seule fois avec la page, puis filtrées par le navigateur lui-même pendant la saisie — sans aucune requête. Principe de validation retenu par RWEB : le nombre de champs en autocomplétion doit rester inférieur ou égal à **20 %**.

La fiche [**RWEB 0047 — « Limiter le nombre de requêtes HTTP »**](https://rweb.greenit.fr/fr/fiches/RWEB_0047-limiter-le-nombre-de-requetes-http), étiquetée « RGESN 6.1 et 4.9 », couvre l'autre volet du moyen de test (suivre dans le temps le nombre de requêtes HTTP), avec un seuil chiffré que le RGESN ne donne pas : **40 requêtes HTTP maximum** par page.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Développeur

La ressource des Designers Éthiques [**« RGESN, ce que doivent faire les designers »**](https://designersethiques.org/fr/thematiques/ecoconception/rgesn-ce-que-doivent-faire-les-designers), que cite aussi le [critère 4.7](../4-7_choix-sobre-format/), consacre au critère 4.9 trois lignes de la rubrique **Formulaires**, dans la phase de **prototypage** :

- « Limiter les requêtes serveur lors de la saisie utilisateur : éviter l'auto-complétion, les résultats suggérés… »
- « Si sa mise en place est justifiée, attendre d'avoir 3 caractères et 500 ms après chaque saisie avant de lancer une requête réseau. »
- « Permettre d'activer et désactiver l'auto-complétion. »

Le RGESN cite comme métiers concernés le développeur et l'architecte logiciel ; les Designers Éthiques confient d'abord ce critère au **designer**, au moment du prototype. C'est là que se décide s'il y aura une autocomplétion, et si elle sera activée par défaut ou proposée en option ; le délai et le seuil ne sont ensuite que des paramètres.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) ne mentionnent pas l'autocomplétion en tant que telle, mais la fiche [**« {{< lang en >}}Use sustainable JavaScript and APIs{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-sustainable-javascript-and-apis) en pose le principe général, dans son critère de succès « {{< lang en >}}API requests{{< /lang >}} » :

- « {{< lang en >}}Only call client-side or server-side APIs when needed.{{< /lang >}} »
- « {{< lang en >}}Ensure only data required for the task is included in requests and responses.{{< /lang >}} »

La première phrase correspond au cœur du critère 4.9 (ne pas interroger le serveur à chaque frappe). La seconde ajoute une dimension que le RGESN ne détaille pas : réduire aussi le **contenu** de chaque réponse — pour une autocomplétion, ne renvoyer que les quelques champs affichés dans la liste de suggestions (un libellé, un identifiant) plutôt que l'objet complet de chaque résultat, et seulement les premiers résultats.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Validé »** : « Le service ne propose pas d'autocomplétion. » C'est le premier cas de validation prévu par le moyen de test : sans suggestion, il n'y a ni délai ni seuil à vérifier. [Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le valide de la même façon : « Le formulaire de recherche n'intègre pas d'autocomplétion. »

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) propose une autocomplétion et marque aussi le critère **« Validé »** : « Les requêtes sont limitées lors de la saisie notamment en initiant l'autocomplétion à 3 caractères, avec une exception à 2 caractères pour les routes nationales et départementales. » Un identifiant de route comme « N7 » ne compte que deux caractères : un seuil de trois empêcherait de le trouver. La [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du RGESN ne donne le seuil de trois qu'en exemple, mais le moyen de test demande « au moins 3 caractères saisis » : l'exception doit être justifiée, ce que fait DiaLog. La déclaration ne dit rien en revanche du délai ni de la désactivation de l'autocomplétion, que demande aussi le moyen de test.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère **« Non validé »** (évaluation du 28 mai 2024), et prévoient de « limiter le nombre d'appel sur la barre de recherche en attendant que les 3 premiers caractères soient saisie ». Le seuil seul ne suffit pas : sans délai, chaque frappe suivante déclencherait encore une requête.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

- le [critère 4.4](../4-4_activation-service-tiers/) (activation des services tiers) : la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du 4.9 demande aussi de réduire les appels à des scripts tiers, dont le 4.4 règle le moment du chargement ;
- le [critère 4.8](../4-8_polices-caracteres/) (polices de caractères) : il fixe des seuils pour les polices, l'un des appels tiers cités par le 4.9 ;
- le [critère 4.10](../4-10_format-saisie/) (format de saisie attendu) : le 4.9 traite les requêtes **pendant** la saisie, le 4.10 celles de la **soumission** ;
- le [critère 4.5](../4-5_composants-natifs/) (composants natifs) : `<datalist>` remplace une bibliothèque d'autocomplétion.

{{% /tab %}}
{{< /tabs >}}
