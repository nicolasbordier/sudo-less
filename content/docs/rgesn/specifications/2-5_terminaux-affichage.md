---
weight: 500
title: "2.5 - Terminaux d'affichage"
description: "Critère 2.5 du RGESN : pourquoi et comment adapter un service numérique à différents types de terminaux d'affichage (responsive design), pour limiter le renouvellement de matériel."
icon: "responsive_layout"
date: "2026-07-05T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique s'adapte-t-il à différents types de terminaux d'affichage ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Spécifications |
| **Critère** | 2.5 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service numérique ne propose pas d'interface utilisateur sur écran |
| **Métiers concernés** | Développeur, Responsable IT, Designer |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.5/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Le service numérique devrait participer à **limiter l'achat de nouveaux terminaux** en fonctionnant sur des équipements aux **dimensions d'écran variées**, dont les plus petites (smartphones anciens par exemple). La possibilité d'un service numérique de s'adapter aux écrans avec une faible définition peut contribuer à lutter contre l'**obsolescence des équipements induite par le logiciel**.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Uniquement lorsque cela est applicable, rendre l'interface du service numérique **adaptable à la taille de l'écran sans perte d'utilisabilité** (« {{< lang en >}}responsive design{{< /lang >}} »).

Dans l'objectif d'éviter la multiplication des terminaux pour accéder à différents services, il est recommandé que les services numériques soient **adaptatifs** et capables de s'afficher parfaitement sur le petit écran d'un mobile comme sur le grand écran d'un PC. Il vaut mieux éviter de **dupliquer le service numérique** avec une version spécifique pour chaque terminal. Il est également préférable que les menus soient **utilisables en mode tactile tout autant que via un clavier**.

Lorsque c'est pertinent, le développement du design de la version mobile en premier (**mobile first**) peut permettre l'adoption d'interface plus sobre.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Tester les fonctionnalités critiques du service numérique sur différentes tailles d'affichage (ordinateur de bureau, tablette et mobile) :

- Le service doit adapter son mode d'affichage de manière dynamique selon la taille de l'écran (« {{< lang en >}}responsive web design{{< /lang >}} »).
- Vérifier que les différents composants de type menus soient accessibles via tout type d'interface, y compris tactile ou non, avec ou sans souris.
- S'assurer de l'affichage complet du service dans une zone de visualisation de **1 200 pixels de large** (ce qui correspond à la définition des écrans d'ordinateurs standard de 17 pouces au format 5/4 avec 80 pixels utilisés par une barre de lancement).
- Pour les interfaces qui ne permettent pas de faire défiler de haut en bas l'affichage, vérifier l'affichage complet du service dans une zone de visualisation de **720 pixels de hauteur** (ce qui correspond à la définition des écrans d'ordinateur de 800 pixels de haut, avec 80 pixels utilisés par une barre de lancement).

Le critère est **validé** si les conditions susmentionnées sont remplies. Les tests effectués sont à documenter dans la **déclaration d'écoconception**.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="4" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Designer

**1. Lister les tailles à tester**, d'après le moyen de test et les terminaux du [critère 2.1](../2-1_profils-materiels/#complement-mise-en-oeuvre) :

| Largeur × hauteur | Ce qu'elle représente | Ce qu'on vérifie |
|---|---|---|
| 320 × 568 px | petit smartphone, largeur du [critère RGAA 10.11](https://accessibilite.numerique.gouv.fr/methode/criteres-et-tests/#10.11) | pas de défilement horizontal, menus utilisables au toucher |
| 768 × 1 024 px | tablette en portrait | mise en page intermédiaire |
| 1 200 × 720 px | seuil du moyen de test (écran de 17 pouces, barre de lancement déduite) | affichage complet, sans défilement vertical pour une interface qui n'en prévoit pas |

**2. Automatiser le contrôle du débordement** avec Playwright, cité dans l'onglet [« Outils de test »](#complement-outils-de-test). Ce test, avec `baseURL` défini dans la configuration, échoue si la page défile horizontalement à l'une des tailles :

```js
// tests/affichage.spec.js
const { test, expect } = require('@playwright/test');

for (const [largeur, hauteur] of [[320, 568], [768, 1024], [1200, 720]]) {
  test(`affichage à ${largeur} px`, async ({ page }) => {
    await page.setViewportSize({ width: largeur, height: hauteur });
    await page.goto('/');
    const deborde = await page.evaluate(() =>
      document.documentElement.scrollWidth > document.documentElement.clientWidth);
    expect(deborde).toBe(false);
  });
}
```

La condition a été vérifiée le 12 décembre 2026 dans Chromium 158 sur trois pages publiques (DiaLog, code.gouv.fr et service-public.gouv.fr) : aucune ne déborde à 320 ni à 1 200 px. Un `overflow-x: hidden` posé sur `body` masque le débordement sans le corriger : le test passe alors que du contenu est coupé. Une capture d'écran à chaque taille reste donc utile.

**3. Vérifier les menus au clavier et au toucher**, comme le demande aussi le moyen de test. Au clavier : atteindre chaque entrée avec `Tab`, ouvrir avec `Entrée`, refermer avec `Échap`. Au toucher : Playwright simule un écran tactile avec `test.use({ hasTouch: true })` et `locator.tap()`. Un sous-menu qui ne s'ouvre qu'au survol ne fonctionne ni au doigt ni au clavier.

**4. Pour une interface sans défilement** (tableau de bord, application plein écran), vérifier à 1 200 × 720 px que les commandes essentielles restent visibles, par exemple avec `await expect(page.getByRole('button', { name: 'Valider' })).toBeInViewport()`.

**5. Documenter** dans la déclaration d'écoconception les tailles testées, les navigateurs et terminaux réels utilisés, et le résultat de chaque test, comme l'exige le moyen de test.

{{% /tab %}}

{{% tab tabName="Patterns UX" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Des patterns de navigation éprouvés permettent de concevoir « {{< lang en >}}mobile first{{< /lang >}} » sans dupliquer l'interface par terminal :

- **[Priority+](https://bradfrost.com/blog/post/revisiting-the-priority-pattern/)** (Brad Frost) : n'afficher que les liens de navigation prioritaires, et regrouper le reste derrière un bouton « Plus » — le nombre de liens visibles augmente automatiquement avec l'espace disponible, sans jamais dupliquer le menu par taille d'écran. Exemple réel : la navigation par rubriques du site du Guardian.
- **Tab bar / navigation hub** plutôt que **menu hamburger** dès que possible : selon une [étude du Nielsen Norman Group](https://www.nngroup.com/articles/hamburger-menus/) (2016), masquer la navigation derrière une icône réduit sa découvrabilité de plus de 20 % par rapport à une navigation visible ou partiellement visible — un coût à mettre en balance avec le gain d'espace à l'écran, en particulier sur les petits terminaux visés par ce critère.
- **Cibles tactiles dimensionnées** : sur le web, au moins 24 × 24 px CSS pour tout élément cliquable, selon le [critère 2.5.8 des WCAG 2.2](https://www.w3.org/TR/WCAG22/#target-size-minimum) (niveau AA) ; dans les applications natives, 44 × 44 points sur iOS ([Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines)) et 48 × 48 dp sur Android ([recommandations d'accessibilité d'Android](https://developer.android.com/guide/topics/ui/accessibility/apps#large-controls)). C'est un prérequis direct à l'exigence du critère que « les menus soient utilisables en mode tactile tout autant que via un clavier ».

{{% /tab %}}

{{% tab tabName="Techniques Front" %}}

Profil(s) métier concerné(s) : Développeur

Côté implémentation, quatre techniques permettent de construire un site réellement adaptatif plutôt que d'empiler des correctifs par terminal :

- **Media queries en mobile first** (`min-width`) : écrire d'abord le CSS de base pour le petit écran, puis surcharger progressivement pour les écrans plus grands, plutôt que l'inverse (`max-width` en partant du desktop). Le petit écran n'applique alors que les règles de base, sans règles pensées pour le bureau à annuler. La feuille est en revanche téléchargée en entier, quelle que soit la taille de l'écran : les media queries n'allègent pas le transfert.
- **Unités relatives et layouts flexibles** (`%`, `rem`, `clamp()`, Flexbox, CSS Grid) plutôt que des dimensions fixes en pixels : le contenu se réorganise nativement selon l'espace disponible, sans dupliquer les règles à chaque nouveau palier de largeur.
- **[Images responsives](https://developer.mozilla.org/en-US/docs/Web/HTML/Guides/Responsive_images)** (`srcset`, `sizes`, `<picture>`) : servir une image dimensionnée pour l'écran réel de l'utilisateur plutôt qu'une seule image lourde pour tous les terminaux — un gain de bande passante qui rejoint directement la sobriété visée au [critère 2.3](../2-3_connexion-bas-debit/).
- La balise **[`meta viewport`](https://developer.mozilla.org/fr/docs/Web/HTML/Viewport_meta_tag)** (`<meta name="viewport" content="width=device-width, initial-scale=1">`) reste un prérequis technique : sans elle, un navigateur mobile affiche par défaut une page pensée pour desktop réduite à l'échelle, rendant les media queries inopérantes.

Les **[container queries](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Containment/Container_queries)** adaptent un composant à la taille de son conteneur plutôt qu'à celle de l'écran, ce qui sert pour un composant réutilisé dans des contextes différents (barre latérale, pleine largeur). Tous les navigateurs principaux les gèrent depuis février 2023 (Firefox 110), donc toutes les versions qu'exige le [critère 2.4](../2-4_anciennes-versions-os/).

{{% /tab %}}

{{% tab tabName="Outils de test" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Pour vérifier concrètement les seuils chiffrés du critère (1 200 px de large, 720 px de haut) :

- Le **mode responsive des DevTools** (Chrome, Firefox, Edge — gratuit) permet de simuler n'importe quelle taille d'écran en local, y compris les seuils exacts du critère.
- Pour **automatiser ce test en CI/CD**, le test [Playwright](https://playwright.dev/) de l'étape 2 de la [« Mise en œuvre »](#complement-mise-en-oeuvre) s'exécute à chaque pull request.
- [BrowserStack](https://www.browserstack.com/) (payant) complète ces tests automatisés par une vérification manuelle sur de vrais terminaux (tactile, résolutions réelles de smartphones anciens).

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Le chapitre [« Concevoir en mobile first »](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/5-concevoir-en-mobile-first) du guide des Designers Éthiques cite explicitement ce critère : « Concevoir un service **responsive**, autrement dit s'adaptant à différents types de terminaux d'affichage, permet de valider le critère 2.5 ».

Concevoir d'abord pour mobile plutôt que pour desktop contraint l'équipe à se concentrer sur l'essentiel dès la conception, ce qui réduit à la fois les fonctionnalités superflues et l'empreinte environnementale — plutôt que d'ajouter après coup une adaptation mobile à une interface pensée pour desktop.

{{% /tab %}}

{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Designer, Responsable IT

Le critère 2.5 recoupe partiellement la [recommandation n°3 de la famille UX-UI](https://gr491.isit-europe.org/?famille=uxui&num_reco=3) du [GR491](https://gr491.isit-europe.org/) (INR), « Rendre disponible et accessible le service numérique au plus grand nombre d'utilisateurs » : une stratégie de compatibilité avec les terminaux est-elle définie ? Les versions cibles (appareils, OS, navigateurs) sont-elles précisées dans les personas ?

Cette recommandation élargit la question au-delà du seul responsive design, en la reliant à l'inclusivité générale d'accès au service.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Designer, Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent ce critère dans [**« {{< lang en >}}Ensure layouts work for different devices and requirements{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#ensure-layouts-work-for-different-devices-and-requirements). Le critère de succès « Device-adaptable » demande un affichage qui fonctionne « {{< lang en >}}across devices and screen sizes such as phones, tablets, laptops, desktops, TVs, and emerging platforms{{< /lang >}} ». « {{< lang en >}}Progressive enhancement{{< /lang >}} » demande de partir d'une base en HTML, sans dépendre du style ni de l'interaction pour les fonctions essentielles, ce qui rejoint le [critère 2.4](../2-4_anciennes-versions-os/).

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) illustre un cas de **non-conformité documentée**, plutôt qu'une réussite : « Le service numérique web propose un affichage qui adapte les dimensions des composants sans être réellement responsive [...] Sur une configuration de 1200 x 800, le composant "Notes" en jaune déborde hors de la fenêtre horizontalement [...] Le composant "Notes" s'affiche correctement qu'à partir d'environ 1760 pixels, donc sur une configuration de type 1080p ou supérieur. »

FACE marque elle-même ce critère « Non validé », précisément sur le seuil de 1 200 pixels du moyen de test. Adapter les dimensions des composants ne suffit pas si un composant isolé reste conçu pour une largeur bien supérieure.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) marquent ce critère « Validé », avec une capture d'écran pour chacun des quatre écrans testés dans Firefox : écran TV LG M2362DP 23 pouces, iPhone SE (320×568), iPad sous iOS 14.7 (1080×810) et MacBook Pro M1 13 pouces. Aucun ne correspond toutefois à la zone de 1 200 px de large que vérifie le moyen de test. En « Évolutions potentielles », la déclaration note aussi « des problèmes d'accessibilité avec les boutons du menu » sur les tablettes en format portrait. Ce défaut touche justement ce que vérifie le moyen de test, des menus utilisables avec tout type d'interface : tant qu'il n'est pas corrigé, il empêche le statut « Validé ».

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Designer

- le [critère 2.2](../2-2_anciens-terminaux/) (anciens terminaux) : les petits écrans sont souvent ceux des terminaux anciens ;
- le [critère 6.4](../../frontend/6-4_dimensions-images/) (dimensions des images) : des images à la taille de chaque écran ;
- le [critère 5.2](../../contenus/5-2_compression-images/) (compression des images) : le poids de ces images ;
- le [critère 5.3](../../contenus/5-3_definition-videos/) (définition des vidéos) : une définition adaptée à la taille de l'écran.

{{% /tab %}}
{{< /tabs >}}
