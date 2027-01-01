---
weight: 200
title: "4.2 - Absence de défilement infini"
description: "Critère 4.2 du RGESN : pourquoi et comment éviter le défilement infini et les murs de contenu, au profit d'une pagination ou d'un chargement à la demande."
icon: "format_list_numbered"
date: "2026-07-16T00:00:00+01:00"
lastmod: "2026-12-19T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique affiche-t-il uniquement des contenus sans défilement infini ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.2 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service numérique ne comporte pas d'interaction homme-machine (IHM) |
| **Métiers concernés** | Développeur, Designer, Concepteur UX / UI |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.2/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Les « murs de contenu » font partie des stratégies de captation de l'attention de certaines plateformes numériques qui contribuent à l'augmentation de l'empreinte environnementale des services numériques. L'objectif est donc de réduire la conception de services numériques reposant sur un design de « mur de contenus », de liste ou d'enchaînement infini de contenus, ce qui augmente le temps passé sur la page, et donc le poids de cette dernière ainsi que les ressources nécessaires.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Éviter le « mur de contenus », la proposition infinie ou l'enchaînement infini de contenus pour amoindrir le poids de la page utilisée et optimiser l'expérience utilisateur.

Mettre en place une navigation facile d'utilisation et proportionnée au contexte d'utilisation dont le chargement du contenu est à la demande de l'utilisateur (avec par exemple, un bouton « Voir plus » qui permet de poursuivre la navigation ou une pagination).

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le critère est validé si le design du service numérique repose sur un chargement à la demande du contenu proportionné au contexte d'utilisation (notamment la mise en place d'un bouton « Voir plus » pour continuer la navigation ou une pagination), ou peut s'afficher en entier sur un écran.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

**1. Repérer les listes chargées au défilement.** Ouvrir l'onglet **Réseau** des outils de développement, faire défiler chaque liste du service (articles, produits, résultats, fil d'actualité) sans rien cliquer : toute requête qui apparaît signale un défilement infini. Dans le code, les mots-clés `IntersectionObserver` ou `scroll` associés à un appel `fetch` mènent au même résultat. Par exemple, pour un service fictif :

| Liste | Mécanisme actuel | Choix |
|---|---|---|
| Articles du blog | défilement infini | pagination, 10 par page |
| Fil d'actualité | défilement infini | bouton « Voir plus » |
| Résultats de recherche | 10 résultats, puis pages | aucun changement |
| Menu des catégories | 8 entrées, tient sur un écran | aucun changement |

**2. Choisir entre pagination et « Voir plus ».** La **pagination**, avec une URL par page (`?page=2`), convient aux listes que l'on consulte par morceaux : chaque page est un lien réel, accessible au clavier, que l'on retrouve dans l'historique. Le **bouton « Voir plus »** convient quand la continuité de lecture compte, comme dans un fil d'actualité. Dans les deux cas, c'est un lien ou un bouton qui déclenche le chargement, et non la position de défilement.

**3. Mettre en œuvre le « Voir plus » à partir de la pagination.** Le lien fonctionne sans JavaScript ; le script le transforme en chargement sur place :

```html
<ul id="articles"><!-- 10 articles --></ul>
<a id="voir-plus" href="/articles?page=2">Voir plus d'articles</a>
```

```js
const lien = document.querySelector('#voir-plus');
lien.addEventListener('click', async (evenement) => {
  evenement.preventDefault();
  const html = await (await fetch(lien.href)).text();
  const page = new DOMParser().parseFromString(html, 'text/html');
  const nouveaux = [...page.querySelectorAll('#articles > li')];
  document.querySelector('#articles').append(...nouveaux);
  nouveaux[0]?.querySelector('a')?.focus(); // pour la navigation au clavier
  const suivant = page.querySelector('#voir-plus');
  if (suivant) lien.href = suivant.getAttribute('href'); else lien.remove();
});
```

**4. Fixer le nombre d'éléments par page** : 10 par défaut, avec le choix d'en afficher 25 ou 50, comme le propose la fiche [RWEB 0013](#sources-rweb-greenit).

**5. Documenter dans la déclaration** chaque liste et son mécanisme. Par exemple : « Les listes d'articles et de résultats sont paginées (10 éléments par page). Le fil d'actualité se charge par un bouton "Voir plus". Aucun contenu n'est chargé au défilement. »

{{% /tab %}}
{{% tab tabName="Accessibilité : au-delà de l'écoconception" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

Le défilement infini pose aussi un problème d'accessibilité. Le contenu ajouté en continu empêche d'atteindre le pied de page (`Ctrl+Fin` ne fonctionne plus comme attendu). Si seul le défilement à la souris déclenche le chargement suivant, un utilisateur qui navigue au clavier ne peut plus avancer, ce qui peut constituer un manquement au [critère WCAG 2.1.1 « Clavier »](https://www.w3.org/WAI/WCAG22/Understanding/keyboard.html). Aucun critère WCAG ne vise le défilement infini en tant que tel, et les audits d'accessibilité le négligent souvent.

La pagination et le bouton « Voir plus » reposent sur des liens et des boutons, accessibles nativement au clavier et aux lecteurs d'écran.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Designer, Concepteur UX / UI, Développeur

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) couvre ce critère avec la fiche [**RWEB 0013 — « Préférer la pagination au défilement infini »**](https://rweb.greenit.fr/fr/fiches/RWEB_0013-preferer-la-pagination-au-defilement-infini) : plutôt que de charger indéfiniment une liste de produits ou d'articles au fil du défilement, mettre en place une pagination classique associée à un système de filtres efficace — ce qui améliore à la fois la performance, le référencement (SEO) et la conformité en accessibilité web. La fiche propose un exemple concret : afficher 10 éléments par défaut, tout en laissant l'utilisateur choisir d'en afficher 25, 50 ou 100 selon son besoin. Principe de validation retenu par RWEB : le nombre de listes sans pagination classique doit rester inférieur ou égal à 10 % de l'ensemble des listes du service.

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Designer

Le [Guide d'écoconception de services numériques](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/) des Designers Éthiques cite **explicitement** le critère 4.2 dans sa section [**7.8 Interactions**](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/7-realiser-et-developper/7-8-interactions) : « Bannir le défilement infini permet de valider le critère 4.2 du référentiel général de l'écoconception ». Le guide en détaille le mécanisme psychologique : « Scroller est tellement simple qu'il est difficile de se rendre compte ou de s'arrêter soi-même ». Le défilement infini supprime le clic vers la page suivante, qui offrait un point de décision. La solution recommandée rejoint celle du RGESN : « Remplacer autant que possible le scroll infini par une action, comme une pagination, ou un bouton "Voir plus" ».

Le guide cite aussi le défilement infini comme un exemple de *dark pattern*, au même titre que l'enchaînement automatique de vidéos ou les « séries » de jours consécutifs (Duolingo, Snapchat) : un procédé conçu pour prolonger l'usage plutôt que pour répondre à un besoin.

Leur [matrice de captologie](https://docs.google.com/spreadsheets/d/1dj_KIKzyPlSND1-fSYNb0BgupCmh2XoYTPkFTKPiaq0/edit?gid=1991215211#gid=1991215211) (document de travail, version 0.1) en fait une question : 30 points si le service utilise le défilement infini, plus 30 pour un fil chronologique et 60 pour un fil trié par un algorithme, rien de plus pour des résultats de recherche. Le total est converti en score de A à G.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) recoupent ce critère dans la fiche [**« {{< lang en >}}Design to assist and not to distract{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#design-to-assist-and-not-to-distract) : « {{< lang en >}}Avoid design patterns that engage users longer than necessary, such as infinite scroll or disabling standard browser controls and navigation features.{{< /lang >}} » La même fiche recommande de ne montrer que l'information utile à la tâche en cours.

{{% /tab %}}

{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Validé »** : « Les contenus audités de ce service numérique sont paginés et aucun défilement infini n'a été détecté. » La justification dit ce qui a été vérifié et le résultat, ce que demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère **« Validé »** (évaluation du 28 mai 2024) : « Aucune page ne propose de défilement infini, lorsque cela s'y prête, nous avons un système de pagination. » La formule « lorsque cela s'y prête » laisse ouvert le cas des listes non paginées : le moyen de test ne les accepte que si elles tiennent sur un écran.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le valide aussi : « Une pagination est proposée pour les listes de contenus. » Comme pour les e-novateurs, la liste des pages vérifiées n'est pas donnée.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

- le [critère 4.3](../4-3_parcours-navigation/) (parcours de navigation) : un parcours court rend le défilement sans fin inutile ;
- le [critère 6.5](../../frontend/6-5_chargement-ressources/) (chargement des seules ressources utiles) : le chargement à la demande, sans défilement infini ;
- le [critère 6.1](../../frontend/6-1_poids-requetes-ecran/) (poids et requêtes par écran) : une page qui grossit sans fin n'a plus de budget ;
- le [critère 4.14](../4-14_dark-patterns/) (procédés manipulatoires) : le défilement infini sert souvent à capter l'attention.

{{% /tab %}}
{{< /tabs >}}
