---
weight: 800
title: "4.8 - Limitation des polices de caractères téléchargées"
description: "Critère 4.8 du RGESN : pourquoi et comment limiter le nombre et le poids des polices de caractères téléchargées, en privilégiant les polices nativement disponibles."
icon: "font_download"
date: "2026-07-16T00:00:00+01:00"
lastmod: "2026-12-13T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique limite-t-il le nombre des polices de caractères téléchargées ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.8 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Faible |
| **Applicabilité** | N/A si le service numérique ne comporte pas de texte |
| **Métiers concernés** | Développeur, Architecte Logiciel |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.8/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Le téléchargement de polices de caractères peut alourdir un service numérique et les ressources informatiques nécessaires à son fonctionnement. Minimiser le nombre de polices téléchargées permet d'accélérer le chargement du service numérique, de potentiellement diminuer les transferts de données à des tiers et de réduire l'empreinte environnementale du service.

L'objectif est donc de limiter le nombre de polices de caractères utilisées pour privilégier, lorsque cela est possible, des polices nativement disponibles, afin de ne pas avoir besoin d'un téléchargement spécifique de la police utilisée. Il s'agit également de réduire la taille des polices téléchargées.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Se fixer comme objectif de n'utiliser au maximum que deux polices différentes et au maximum quatre variantes au total par page ou « unité d'affichage » si la pagination n'est pas utilisée (ou si un seuil par taille de fichier est plus adapté, viser une taille maximale de 400 Ko pour les polices téléchargées). Vérifier la compression des polices ou l'usage des glyphes nécessaires. Dans un contexte de site web, prêter aussi attention sur le mode de chargement : bloquant, non bloquant…

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le nombre et le poids des polices de caractères utilisées sont à évaluer. Le critère est validé si les polices téléchargées pour le service respectent au moins l'une de ces conditions :

- Le nombre de polices téléchargées est limité à deux (avec au maximum quatre variantes au total) par page ou « unité d'affichage » (si la pagination n'est pas utilisée pour le service) ;
- La taille des polices téléchargées ne dépasse pas 400 Ko par page ou « unité d'affichage ».

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

**1. Relever les polices téléchargées** sur chaque modèle de page : onglet **Réseau** des outils de développement, cache désactivé, filtre **Font**. Compter les familles, les variantes (graisse, italique) et le poids total, et les comparer aux seuils du [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) : deux polices, quatre variantes, ou 400 Ko. Par exemple, pour un service fictif :

| Page | Polices | Variantes | Poids | Conforme ? |
|---|---:|---:|---:|---|
| Accueil | 2 | 6 | 310 Ko | non : 6 variantes |
| Article | 2 | 4 | 220 Ko | oui |
| Après correction | 1 | 3 | 95 Ko | oui |

Une police d'icônes et les polices d'un lecteur intégré (vidéo, carte) comptent aussi.

**2. Utiliser les polices du système** quand l'identité visuelle le permet, comme le recommandent [RWEB](#sources-rweb-greenit) et [Gauthier Roussilhe](#sources-gauthier-roussilhe) : aucun téléchargement. Le mot-clé `system-ui`, disponible dans tous les navigateurs courants depuis 2021, désigne la police d'interface du système :

```css
body { font-family: system-ui, sans-serif; }
```

**3. Sinon, réduire la police au nécessaire** : le format WOFF2, une police variable si plusieurs graisses sont utilisées, et un sous-ensemble limité aux caractères de la langue du contenu. Avec [pyftsubset](https://fonttools.readthedocs.io/en/latest/subset/) (`pip install fonttools brotli`), pour du français :

```bash
pyftsubset police-complete.ttf \
  --unicodes="U+0020-007E,U+00A0-00FF,U+0152-0153,U+2013-2014,U+2019,U+201C-201D,U+2026,U+202F,U+20AC" \
  --flavor=woff2 --output-file="mapolice-fr.woff2"
```

Ces plages couvrent l'ASCII, les lettres accentuées et les guillemets français (`U+00A0-00FF`), « œ » et « Œ », les tirets moyen et long, l'apostrophe typographique, les guillemets anglais, les points de suspension, l'espace fine insécable et l'euro. [glyphhanger](https://github.com/zachleat/glyphhanger) peut aussi analyser les pages du service pour trouver les caractères réellement affichés.

**4. Déclarer la police** avec un `unicode-range` identique au sous-ensemble, et un chargement non bloquant, comme le demande la [« Mise en œuvre »](#rgesn-mise-en-oeuvre) du RGESN :

```css
@font-face {
  font-family: "MaPolice";
  src: url("mapolice-fr.woff2") format("woff2");
  font-display: swap;
  unicode-range: U+0020-007E, U+00A0-00FF, U+0152-0153, U+2013-2014,
                 U+2019, U+201C-201D, U+2026, U+202F, U+20AC;
}
```

`font-display: swap` affiche le texte avec la police de repli pendant le téléchargement. Le `unicode-range` doit reprendre les plages du sous-ensemble : un caractère hors de ces plages, absent du fichier, s'affiche dans la police de repli.

**5. Documenter dans la déclaration** les polices, variantes et poids relevés. Par exemple : « Une police (MaPolice) en 3 variantes, 95 Ko sur la page la plus lourde. Le reste de l'interface utilise la police du système. »

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Le critère 4.8 rejoint la même [recommandation n°8 de la famille UX/UI](https://gr491.isit-europe.org/?famille=uxui&num_reco=8) du [GR491](https://gr491.isit-europe.org/) (INR), « Ingénierie média », que cite aussi le [critère 4.6](../4-6_contenu-porteur-information/), par l'un de ses critères : « Le nombre de polices de caractères (fonts) et les variantes de polices appelées (graisse, caractères utilisés dans le projet) sont-ils limités ? »

{{% /tab %}}

{{% tab tabName="RWEB (GreenIT)" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Le référentiel [RWEB du Collectif GreenIT](https://rweb.greenit.fr/) a une correspondance directe : la fiche [**RWEB 0032 — « Favoriser les polices standards »**](https://rweb.greenit.fr/fr/fiches/RWEB_0032-favoriser-les-polices-standards) recommande de préférer les polices déjà présentes sur le terminal de l'utilisateur (listées sur [systemfontstack.com](https://www.systemfontstack.com/)) pour éviter tout téléchargement. Si une police personnalisée reste nécessaire, la fiche recommande de l'auto-héberger, de privilégier les polices variables, et propose un exemple concret de chargement conditionnel via une media query CSS :

```css
@media (prefers-reduced-data: no-preference) {
  @font-face {
    font-family: "Montserrat";
    src: url("montserrat.woff2") format("woff2");
  }
}
```

**Correction** : aucun navigateur ne prend en charge `prefers-reduced-data` (voir le [critère 4.15](../4-15_controle-usages/#sources-w3c-web-sustainability-guidelines)). Une media query inconnue est évaluée comme fausse : avec ce code, la police n'est jamais téléchargée, quelle que soit la préférence de l'utilisateur. Principe de validation retenu par RWEB : le nombre de polices téléchargées doit être inférieur ou égal à deux — exactement le seuil du critère RGESN.

Sous WordPress, la déclinaison [RWP](https://rwp.greenit.fr/) traite le cas des Google Fonts chargées depuis les serveurs de Google. La fiche [**RWP 3.14 — « Préférer les polices auto-hébergées aux polices CDN »**](https://rwp.greenit.fr/fr/fiches/RWP_3.14-preferer-l-utilisation-de-polices-auto-hebergees-aux-polices-cdn) conseille de les héberger sur le site, avec l'extension OMGF, et de ne garder que les variantes utilisées : le cache du navigateur étant cloisonné par site, le CDN n'apporte plus rien. Depuis WordPress 6.5, la bibliothèque de polices de l'éditeur le fait sans extension : une Google Font installée est téléchargée sur le serveur ([annonce](https://make.wordpress.org/core/2024/03/14/new-feature-font-library/)).

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Développeur

Le [Guide d'écoconception de services numériques](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/) des Designers Éthiques cite **explicitement** le critère 4.8 dans sa section [**7.4 Polices**](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/7-realiser-et-developper/7-4-polices), avec deux des seuils du RGESN : « Limiter le nombre de polices téléchargées à 2 et à 400 Ko maximum permet de valider le critère 4.8 du référentiel général de l'écoconception des services numériques. » Il ne reprend pas le maximum de quatre variantes.

Le guide recommande de se limiter à 1 ou 2 polices (par exemple une pour les titres, une pour le corps de texte), et cite un chiffre qui situe l'enjeu : **en 2022, le poids moyen d'une police web était de 138 Ko**, plus du double de celui de 2010. Il recommande le format **WOFF2** (le plus compressé disponible) et les polices sans-serif pour l'accessibilité, tout en rappelant que les polices système les plus courantes (Arial, Georgia, Times New Roman) sont préinstallées depuis Windows 7 (2009) et Mac OS X 10.7 (2011).

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Profil(s) métier concerné(s) : Développeur

Le [guide d'écoconception rédigé par Gauthier Roussilhe et son équipe pour l'ADEME](https://gauthierroussilhe.com/book/ademe/FONT.html) (accompagnement de la startup d'État « Territoires en Transitions », 2020-2022) recommande, dans sa fiche dédiée aux polices, un trio suffisant dans la plupart des cas : « un trio regular + italique + gras, combiné à une gamme restreinte de corps typographiques et de couleurs, suffisent amplement ».

Le guide met en avant la stratégie du **System Font Stack** (utiliser en priorité les polices déjà installées par le système d'exploitation) comme valeur par défaut de `font-family`, recommande le format **WOFF2**, et rappelle le principe du sous-ensemble de glyphes : « Plus le nombre de glyphes sera faible, plus le fichier de police sera léger ». Il cite une étude de cas de Shopify : en 2017, la seule mise en place du préchargement (`preload`) des polices a amélioré de **50 %** la vitesse de chargement des pages.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) ont une fiche dédiée, [**« {{< lang en >}}Use optimized web typography{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#use-optimized-web-typography), que cite aussi le [critère 2.9](../../specifications/2-9_composants-interface/) : « {{< lang en >}}Limit the number and complexity of downloaded fonts. When using variable fonts, restrict supported axes and ranges to only those required by the project to reduce file size.{{< /lang >}} »

Elle détaille aussi le sous-ensemble de caractères, que le RGESN évoque seulement (« l'usage des glyphes nécessaires ») : « {{< lang en >}}Remove unused font styles, weights, and character sets. Subset fonts based on explicitly supported languages, scripts, and Unicode ranges required by the project.{{< /lang >}} »

Quand les caractères ne sont pas connus à l'avance (contenu saisi par les utilisateurs, chinois, japonais ou coréen et leurs milliers de glyphes), le W3C mentionne l'**Incremental Font Transfer** ([IFT](https://www.w3.org/TR/IFT/)). Le navigateur télécharge une police initiale, puis des correctifs qui ajoutent les glyphes nécessaires au texte affiché. La spécification est un brouillon de recommandation candidate (version du 13 octobre 2026), sans rapport d'implémentation à cette date : c'est une technologie à surveiller, pas encore à déployer.

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) marque ce critère **« Validé »** : « L'analyse montre que seules deux polices sont téléchargées et concerne uniquement des icônes : Fontawesome, Prime Icons (Angular). » Une police d'icônes livrée en webfont télécharge tout le jeu d'icônes pour n'en afficher que quelques-unes ; des icônes en SVG, importées une à une, ne chargent que celles qui servent.

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) le marque **« Validé »** avec les trois mesures du moyen de test : « 1 police (Marianne) », « 3 » variantes, et un poids maximum de « 125 Ko ».

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le marque **« Non validé »**. Sans compter YouTube, le site charge 2 polices, l'une en 1 variante et l'autre en 4, pour moins de 100 Ko ; la déclaration attribue l'échec aux polices des vidéos YouTube intégrées. Les 5 variantes dépassent pourtant déjà le maximum de 4 ; seul le seuil alternatif de 400 Ko est respecté.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) le valident : « Nous utilisons uniquement des polices standard, nous n'en avons pas de personnalisé » (évaluation du 28 mai 2024). Le 13 décembre 2026, leur page d'accueil précharge pourtant 8 fichiers WOFF2 : Luciole et Segoe, en 4 variantes chacune, pour 140 Ko. Le poids reste sous les 400 Ko, mais 8 variantes dépassent le maximum de 4, et la justification ne correspond plus au site.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

- le [critère 2.9](../../specifications/2-9_composants-interface/) (composants d'interface) : les polices qu'apporte un système de design ;
- le [critère 6.7](../../frontend/6-7_domaine-unique/) (domaine unique) : des polices hébergées sur le domaine du service ;
- le [critère 6.3](../../frontend/6-3_compression-ressources/) (compression des ressources) : le format WOFF2 est déjà compressé ;
- le [critère 6.5](../../frontend/6-5_chargement-ressources/) (chargement des seules ressources utiles) : ne charger que les variantes et les caractères utilisés.

{{% /tab %}}
{{< /tabs >}}
