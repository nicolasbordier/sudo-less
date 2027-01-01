---
weight: 500
title: "4.5 - Composants fonctionnels natifs"
description: "Critère 4.5 du RGESN : pourquoi et comment privilégier les composants fonctionnels natifs du système d'exploitation, du navigateur ou du langage, plutôt que des composants développés en surcouche."
icon: "layers_clear"
date: "2026-07-16T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique utilise-t-il majoritairement des composants fonctionnels natifs du système d'exploitation, du navigateur ou du langage utilisé ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.5 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Moyen |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Développeur, Architecte Logiciel |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.5/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Les composants fonctionnels sont par exemple des composants d'interface (menu, bouton, formulaire…). Généralement, les composants natifs d'un système n'ont besoin que de peu de ressources pour fonctionner, contrairement à des composants développés en surcouche. Dans cette perspective, il peut donc être préférable d'encourager l'utilisation de composants natifs d'un système plutôt que le recours à des composants développés en surcouche.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Privilégier l'utilisation des composants fonctionnels natifs du système d'exploitation, du navigateur ou du langage utilisé pour répondre au besoin.

En complément, il est préférable de ne charger les ressources et les composants que lorsqu'ils sont effectivement utilisés.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le critère est validé si le service favorise le recours à des composants fonctionnels natifs lorsque cela est possible.

De plus, dans l'éventualité du recours à des composants non natifs, il convient d'évaluer la nécessité d'utiliser ces composants (contraintes techniques par exemple) et, le cas échéant, de documenter dans la déclaration d'écoconception les raisons de les utiliser. Leur recours devra être régulièrement suivi en vérifiant le contenu des ressources chargées et leur utilisation effective.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

**1. Inventorier les composants non natifs** : les dépendances d'interface du projet (`package.json`), puis, page par page, le code réellement exécuté. Le panneau **Coverage** de Chrome (menu ⋮ > {{< lang en >}}More tools > Coverage{{< /lang >}}) indique, pour chaque fichier JavaScript et CSS, la part chargée mais inutilisée. C'est le suivi de l'« utilisation effective » que demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle).

**2. Remplacer ce qui a un équivalent natif.** La colonne Baseline indique si l'élément fonctionne dans tous les navigateurs courants (« largement disponible ») ou seulement dans les plus récents (« nouvellement disponible ») :

| Besoin | Composant non natif courant | Équivalent natif | Baseline |
|---|---|---|---|
| Fenêtre modale | bibliothèque de modales | [`<dialog>`](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/dialog) | largement disponible |
| Accordéon | composant accordéon JS | [`<details>`](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/details) / `<summary>` | largement disponible |
| Menu déroulant, info-bulle | bibliothèque de popups | attribut [`popover`](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Global_attributes/popover) | nouvellement disponible (janvier 2025) |
| Barre de progression | composant JS animé | [`<progress>`](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/progress) | largement disponible |
| Sélecteur de date | datepicker JS | `<input type="date">` | largement disponible |
| Validation de formulaire | bibliothèque de validation | `required`, `pattern`, `min`, `max` | largement disponible |
| Suggestions de saisie | bibliothèque d'autocomplétion | [`<datalist>`](https://developer.mozilla.org/fr/docs/Web/HTML/Reference/Elements/datalist) | limitée : pas de Firefox sur Android |

Pour `<datalist>`, vérifier que les suggestions ne sont qu'une aide : un utilisateur de Firefox sur Android doit pouvoir saisir sans elles.

**3. Préférer les Web Components à un framework** quand un composant réutilisable est nécessaire et qu'aucun élément natif ne convient. Les [Web Components](https://developer.mozilla.org/fr/docs/Web/API/Web_components) (éléments personnalisés, Shadow DOM, `<template>`) sont largement disponibles, comme le Shadow DOM déclaratif depuis août 2026, qui permet un premier rendu sans JavaScript.

**4. Charger les composants restants à la demande**, comme le demande la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du RGESN. Par exemple, un éditeur de texte riche ne se charge qu'au premier clic :

```js
bouton.addEventListener('click', async () => {
  const { ouvrirEditeur } = await import('./editeur-riche.js');
  ouvrirEditeur();
}, { once: true });
```

**5. Documenter dans la déclaration** chaque composant non natif et sa raison, comme l'exige le moyen de test. Par exemple, pour un service fictif : « Éditeur de texte riche : aucun équivalent natif pour la mise en forme ; chargé à l'ouverture de l'éditeur. Suggestions d'adresse : `<datalist>` n'étant pas pris en charge par Firefox sur Android, un script de 3 Ko les remplace. Panneau Coverage vérifié à chaque version majeure. »

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Le critère 4.5 rejoint la [recommandation n°3 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=3) du [GR491](https://gr491.isit-europe.org/) (INR), « Utiliser les environnements et outils qui permettent de limiter les impacts », que cite aussi le [critère 2.9](../../specifications/2-9_composants-interface/). Sa question résume le critère : « Est-ce que la fonctionnalité attendue ne pourrait pas être mise en place avec les capacités natives du navigateur ? »

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Profil(s) métier concerné(s) : Développeur

Le sujet est traité de façon plus nuancée que le RGESN dans le [guide d'écoconception rédigé par Gauthier Roussilhe et son équipe](https://gauthierroussilhe.com/book/ademe/JS.html) pour le compte de l'[ADEME](https://www.ademe.fr/), dans le cadre de l'accompagnement de la startup d'État « Territoires en Transitions » (2020-2022). Sur le choix d'une librairie JavaScript, le guide relativise l'opposition tranchée entre natif et framework : « La manipulation du DOM est une opération coûteuse, que ce soit en Vanilla JavaScript (sans framework) ou à l'aide d'un framework » — le vanilla JS reste généralement plus performant, mais le choix d'un framework ne devrait pas se réduire à ce seul critère de performance brute.

Sa recommandation pratique rejoint le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) : quand une bibliothèque est utilisée, n'en importer que les modules nécessaires, si elle le permet.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent ce critère à travers deux recommandations complémentaires :

- [**« {{< lang en >}}Use the most efficient solution for your service{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-the-most-efficient-solution-for-your-service) : « {{< lang en >}}Favor native components and file systems over WYSIWYG editors, visual page builders, or heavy frameworks. Be mindful of the performance, maintenance, security, and environmental impact of third-party solutions.{{< /lang >}} » La même fiche recommande de livrer du contenu statique plutôt que dynamique quand c'est possible.
- [**« {{< lang en >}}Use dependencies sparingly and maintain them{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-dependencies-sparingly-and-maintain-them) : « {{< lang en >}}Limit the use of external libraries and frameworks to what is necessary, as this reduces the amount of code that must be downloaded and parsed by the browser. […] Prioritize plain code where possible.{{< /lang >}} »

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Validé »** : « Aucun recours à des composants non natifs n'ont été détectés pour ce service numérique web. » La justification ne dit pas comment la détection a été faite, ni à quelle fréquence elle sera refaite, alors que le moyen de test demande un suivi régulier.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) le marque **« Validé »** : l'interface s'appuie sur le système de design de l'État (DSFR), et « l'utilisation des composants non natifs est justifiée lorsque le DSFR ne fournit pas le composant nécessaire ». Le principe est posé, mais la liste de ces composants et leurs raisons, que le moyen de test demande de documenter, ne figure pas dans la déclaration.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) le valident en invoquant « les standards du web » (évaluation du 28 mai 2024). Le site est construit avec Next.js, un framework React : un inventaire de ses composants non natifs manque. La justification ajoute l'absence de « polices de caractères personnalisées », que le site contredit (voir le [critère 4.8](../4-8_polices-caracteres/#plus-loin-retours-dexperience)).

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le valide, ses composants étant « majoritairement ceux du socle WordPress ». Sa page d'accueil charge pourtant les bibliothèques Swiper (carrousels) et GSAP (animations) (relevé du 13 décembre 2026), deux composants non natifs dont la déclaration ne donne pas les raisons.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur

- le [critère 2.9](../../specifications/2-9_composants-interface/) (composants d'interface prêts à l'emploi) : le 2.9 compare les composants non natifs entre eux, le 4.5 demande d'abord si un composant natif suffit. Un design system peut être le plus sobre de sa catégorie et remplacer pourtant des éléments que le HTML natif couvre ;
- le [critère 6.5](../../frontend/6-5_chargement-ressources/) (chargement des seules ressources utiles) : charger un composant non natif seulement quand il sert ;
- le [critère 4.9](../4-9_requetes-saisie-utilisateur/) (requêtes lors de la saisie) : `<datalist>` propose des suggestions sans requête serveur.

{{% /tab %}}
{{< /tabs >}}
