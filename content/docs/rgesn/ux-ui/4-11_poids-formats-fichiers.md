---
weight: 1100
title: "4.11 - Information sur les poids et formats de fichier attendus"
description: "Critère 4.11 du RGESN : pourquoi et comment afficher le poids et le format des fichiers à télécharger, et limiter de façon proportionnée les fichiers téléversés, avant tout transfert."
icon: "upload_file"
date: "2026-10-20T00:00:00+01:00"
lastmod: "2026-12-31T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique informe-t-il l'utilisateur, avant le transfert, des poids et formats de fichier attendus ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Expérience et Interface utilisateur (UX / UI) |
| **Critère** | 4.11 |
| **Phase** | Conception |
| **Priorité** | Modéré |
| **Difficulté** | Moyen |
| **Applicabilité** | N/A si le service numérique ne repose pas sur un transfert de fichier client/serveur dans le cadre d'un formulaire |
| **Métiers concernés** | Concepteur UX / UI, Développeur, Architecte Logiciel |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/4.11/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Limiter les échanges client/serveur de fichiers volumineux en informant l'utilisateur des prérequis attendus.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

- **Fichiers téléchargés** : Indiquer clairement à l'utilisateur, au minimum pour les fichiers de plus de 10 Mo et avant le transfert, des poids et des formats de fichier attendus : un type de fichier, une taille maximale d'image, etc.
- **Fichiers téléversés (ou upload)** : la soumission du formulaire n'est pas possible si les prérequis indiqués de poids et de format de fichier ne sont pas respectés. La limite mise en place doit toutefois prendre en compte tous les usages, y compris ceux nécessitant un envoi des fichiers volumineux, car bloquer la démarche numérique de l'utilisateur serait contreproductif. Il est important également de prendre en charge les nouveaux formats de fichiers (exemple : images WebP et AVIF en plus des images JPEG et PNG) afin d'éviter d'imposer à l'utilisateur de passer par une étape de conversion contreproductive.

À noter : les limitations devront être définies de façon proportionnée afin de ne pas engendrer d'effet de bord négatif sur l'accessibilité du service, en tenant compte des cibles utilisatrices.

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Le critère est validé si :

- **Fichiers téléchargés** : les informations sur les poids et formats de fichier attendus pour le service sont correctement affichées à l'utilisateur avant le transfert, au minimum pour les fichiers de plus de 10 Mo. Un moyen de test peut consister à vérifier cet affichage préalable au transfert de fichier avec différents types et tailles de fichiers.
- **Fichiers téléversés ou upload** : des limitations de poids et de formats de fichiers sont mises en œuvre et sont affichées clairement pour l'utilisateur du service numérique (hors situation spécifique où de telles limitations nuiraient à l'utilisation du service).

Contrôler la mise en œuvre en vérifiant que les limites de poids et de formats de fichiers sont spécifiées puis correctement appliquées lors de la soumission du formulaire.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="1" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

**1. Inventorier les fichiers échangés**, dans les deux sens. Par exemple, pour un service fictif :

| Fichier | Sens | Poids | Information affichée avant le transfert |
|---|---|---|---|
| Rapport annuel | téléchargement | 4,2 Mo | « PDF – 4,2 Mo » dans le lien |
| Export de données | téléchargement | jusqu'à 85 Mo | poids estimé ([critère 4.12](../4-12_impacts-fonctionnalites/)) |
| Justificatif de domicile | téléversement | 5 Mo au plus | formats acceptés et poids maximum sous le champ |

**2. Téléchargement : écrire le poids et le format dans le lien**, sans requête supplémentaire (voir l'onglet [DSFR](#sources-systeme-de-design-de-letat-dsfr)) :

```html
<a href="/docs/rapport-annuel-2025.pdf" download>
  Télécharger le rapport annuel 2025
  <span>PDF – 4,2 Mo</span>
</a>
```

**3. Téléversement : annoncer les limites, puis vérifier le fichier dès qu'il est choisi**, avant tout envoi :

```html
<label for="justificatif">Justificatif de domicile</label>
<p id="justificatif-aide">
  Formats acceptés : PDF, JPEG, PNG, WebP ou AVIF. Poids maximum : 5 Mo.
</p>
<input id="justificatif" name="justificatif" type="file" required
       accept=".pdf,.jpg,.jpeg,.png,.webp,.avif"
       aria-describedby="justificatif-aide justificatif-erreur">
<p id="justificatif-erreur"></p>
```

```js
const POIDS_MAX = 5 * 1024 * 1024; // 5 Mo
const EXTENSIONS = ['pdf', 'jpg', 'jpeg', 'png', 'webp', 'avif'];

const champ = document.querySelector('#justificatif');
const erreur = document.querySelector('#justificatif-erreur');

champ.addEventListener('change', () => {
  const fichier = champ.files[0];
  let message = '';

  if (fichier) {
    const extension = fichier.name.split('.').pop().toLowerCase();
    if (!EXTENSIONS.includes(extension)) {
      message = 'Ce format n\'est pas accepté. Formats acceptés : PDF, JPEG, PNG, WebP ou AVIF.';
    } else if (fichier.size > POIDS_MAX) {
      const poids = (fichier.size / 1024 / 1024).toFixed(1).replace('.', ',');
      message = `Ce fichier pèse ${poids} Mo. Le poids maximum est de 5 Mo.`;
    }
  }

  champ.setCustomValidity(message);
  champ.setAttribute('aria-invalid', String(message !== ''));
  erreur.textContent = message;
});
```

- Le texte d'aide est visible avant le choix du fichier, comme le demande le [« Moyen de test »](#rgesn-moyen-de-test-ou-de-controle) (« affichées clairement pour l'utilisateur »), et relié au champ par `aria-describedby`, comme au [critère 4.10](../4-10_format-saisie/).
- `accept` ne fait que filtrer le sélecteur de fichiers : l'utilisateur peut choisir « Tous les fichiers ». La vérification JavaScript reste nécessaire.
- `fichier.size` est connu dès la sélection : un fichier trop lourd est signalé **avant** d'être envoyé.
- `setCustomValidity()` rend le champ invalide, donc le navigateur bloque la soumission : « la soumission du formulaire n'est pas possible si les prérequis [...] ne sont pas respectés ». Avec `novalidate`, comme dans la fiche [4.10](../4-10_format-saisie/#complement-mise-en-oeuvre), il ne bloque plus rien : ajouter le script de cette fiche, qui vérifie chaque champ à l'envoi et affiche ce message.
- WebP et AVIF figurent dans la liste : c'est la prise en charge des « nouveaux formats » demandée par le RGESN.

**4. Choisir une limite proportionnée, et l'appliquer aussi sur le serveur.** Une photo prise au smartphone pèse souvent plusieurs mégaoctets : une limite à 1 Mo obligerait beaucoup d'utilisateurs à réduire leur photo, l'étape « contreproductive » que le RGESN demande d'éviter. Si l'image est ensuite affichée en petit, mieux vaut la réduire automatiquement que la refuser. Le serveur applique la même limite, car la vérification du navigateur peut être contournée, par exemple avec Nginx :

```nginx
client_max_body_size 5m;
```

Il vérifie aussi le **type réel** du fichier, à partir de son contenu, plutôt que son extension.

**5. Documenter dans la déclaration** les fichiers concernés et l'information affichée. Par exemple : « Les documents téléchargeables indiquent leur format et leur poids dans le lien. Le dépôt de justificatif annonce les formats acceptés et la limite de 5 Mo, vérifiée avant l'envoi. »

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="5" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Le critère 4.11 a une correspondance directe dans la [recommandation n°7 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=7) du [GR491](https://gr491.isit-europe.org/) (INR), dont trois critères de la catégorie « Transferts » couvrent le volet téléversement :

- [« Informez-vous les utilisateurs des contraintes de volume et format de fichiers acceptés ? »](https://gr491.isit-europe.org/crit.php?id=7-frontend-les-operations-sur-le-front-end-peuvent-fb5846), en priorité **High**, avec pour tests : « Les volumes et formats des fichiers sont-ils limités et exposés aux utilisateurs ? » et « Quelle est la taille maximum autorisée ? » ;
- [« Est-ce que les uploads permettent uniquement la liste des types de fichiers autorisés ? »](https://gr491.isit-europe.org/crit.php?id=7-frontend-les-fichiers-transferes-par-lutilisateur-generent-des-852309) ;
- [« Les images à uploader sont-elles bien redimensionnées et converties dans un format léger côté client avant transfert ? »](https://gr491.isit-europe.org/crit.php?id=7-frontend-les-transferts-dimages-introduisent-des-particularites-liees-04ccb4)

Exposer les types et volumes acceptés permet d'« éviter des charges de transfert, des stockages et des traitements qui seraient voués à l'échec ». Et le coût d'un fichier téléversé ne s'arrête pas à son transfert : il « génère des traitements, des flux d'échange, des espaces de stockage, une redondance pour sécuriser les données, des sauvegardes ».

Le troisième critère va plus loin que le RGESN : plutôt que de refuser une image trop lourde, la **redimensionner et la convertir dans le navigateur** avant l'envoi. Le GR491 en signale lui-même la limite : ces traitements « nécessitent des ressources de traitements, des espaces de stockage intermédiaires et créent de nouveaux fichiers ».

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Concepteur UX / UI, Développeur

Le [Guide d'écoconception de services numériques](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/) des Designers Éthiques cite **explicitement** le critère 4.11 dans sa section [**7.9 Documents**](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/7-realiser-et-developper/7-9-documents-a-telecharger), et en traite les deux sens :

- **Téléchargement** : « Avant tout téléchargement par l'utilisateur, indiquer le poids et le format du document. » Pour un document généré, dont le poids n'est pas connu avant l'export, le guide propose d'« indiquer un poids approximatif (moyenne des exports par exemple) », un cas que le RGESN ne traite pas.
- **Téléversement** : « bien indiquer les formats acceptés et le poids maximum autorisé » et « ne pas permettre de soumettre le formulaire si les fichiers ne correspondent pas aux prérequis ».

Le guide propose aussi, si WebP n'est pas pris en charge, d'« informer à l'avance l'utilisateur que seuls les jpeg et png sont acceptés ». Le RGESN va plus loin : il demande de **prendre en charge** WebP et AVIF, pour éviter à l'utilisateur une conversion.

La ressource [**« RGESN, ce que doivent faire les designers »**](https://designersethiques.org/fr/thematiques/ecoconception/rgesn-ce-que-doivent-faire-les-designers), que citent aussi les critères [4.9](../4-9_requetes-saisie-utilisateur/) et [4.10](../4-10_format-saisie/), donne un ordre de grandeur concret dans sa rubrique **Documents** : « Limiter le poids des fichiers uploadés : par exemple à 300 Ko une photo mise en ligne. »

{{% /tab %}}

{{% tab tabName="Système de design de l'État (DSFR)" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

Pour les services publics français, le [Système de design de l'État](https://www.systeme-de-design.gouv.fr/) (DSFR) rend l'affichage du poids et du format obligatoire. Sa [variante « lien de téléchargement »](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/link/_part/doc/design/index.md) demande de « Préciser le format et le poids du fichier de façon systématique », en plus de « Précéder le nom du document de la mention "Télécharger" » et d'« Indiquer la langue du document si elle est différente de la langue de la page courante ».

Le DSFR va donc plus loin que le RGESN : il ne fixe aucun seuil, là où le RGESN ne l'exige qu'« au minimum pour les fichiers de plus de 10 Mo ». Son code se présente ainsi :

```html
<a download="true" href="image.jpg" class="fr-link fr-link--download">
  Télécharger le document lorem ipsum
  <span class="fr-link__detail">JPG – 61,88 ko</span>
</a>
```

Le DSFR propose aussi de remplir ce détail automatiquement avec l'attribut `data-fr-assess-file`. **Point de vigilance** : d'après [son code source](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/core/script/assess/assess-file.js), le script envoie une requête `HEAD` vers chaque fichier à chaque affichage de la page, pour une information qui ne change pas. Mieux vaut écrire le poids dans la page lors de la publication. L'ancien composant « Téléchargement de fichier » du DSFR est par ailleurs [déprécié](https://github.com/GouvernementFR/dsfr/blob/main/src/dsfr/component/download/_part/doc/index.md) au profit de cette variante du composant Lien.

{{% /tab %}}

{{% tab tabName="Gauthier Roussilhe" %}}

Profil(s) métier concerné(s) : Développeur, Architecte Logiciel

Le [guide d'écoconception rédigé par Gauthier Roussilhe et son équipe pour l'ADEME](https://gauthierroussilhe.com/book/ademe/DOCS.html), que cite aussi le [critère 4.8](../4-8_polices-caracteres/), consacre une fiche entière à la **gestion des documents téléversés**, à partir du cas de « Territoires en Transitions ». Les conseillers y déposent des « documents preuves », PDF à 90 %. La fiche part d'un constat : « Le stockage des documents preuves peut représenter à terme le plus gros poids du service ».

Elle pose une règle : « Tous les fichiers mis en ligne (uploadé) doivent être compressés (sans prendre en lisibilité) ». L'équipe a mesuré l'effet sur l'ensemble des documents déposés par une collectivité en 4 ans (66 documents) :

| | Avant compression | Après compression | Gain |
|---|---:|---:|---:|
| PDF (44 documents) | 132 101 Ko | 58 764 Ko | 56 % |
| Ensemble (66 documents) | 143 490 Ko | 70 153 Ko | 51 % |

Seuls les PDF ont été compressés : les autres formats (XLSX, DOCX, PPTX, JPEG) sont restés identiques, et la totalité du gain vient donc des PDF. Si la compression reste à la charge des utilisateurs, la fiche recommande d'expliquer la démarche « dans l'espace de dépôt du service ». C'est l'endroit même où le critère 4.11 demande d'afficher les limites de poids et de format.

**Point de vigilance** : les outils cités par la fiche (I Love PDF, AvePDF, SmallPDF) sont des services en ligne. Y envoyer des documents administratifs pose une question de protection des données. Une compression locale (Ghostscript, `qpdf`) ou côté serveur évite de confier ces documents à un tiers.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) couvrent le volet téléchargement dans la fiche [**« {{< lang en >}}Reduce the impact of downloadable and physical documents{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-the-impact-of-downloadable-and-physical-documents), critère de succès « {{< lang en >}}Labels and choice{{< /lang >}} » :

- « {{< lang en >}}Show users the document name, format, size, and a short summary before download.{{< /lang >}} »
- « {{< lang en >}}Let users choose the most suitable format and language.{{< /lang >}} »

Le W3C ajoute le **nom** du document et un **court résumé**, qui permet souvent de savoir si l'on a besoin du document avant de le télécharger. Il recommande aussi de proposer plusieurs formats, par exemple une version HTML à côté du PDF.

Pour le téléversement, la fiche [**« {{< lang en >}}Reduce data transfer with compression{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#reduce-data-transfer-with-compression) demande de « {{< lang en >}}Compress media files such as images, video, and audio before uploading anywhere{{< /lang >}} », dans le même sens que le troisième critère cité dans l'onglet [GR491](#sources-inr-gr491).

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[DiaLog](https://dialog.beta.gouv.fr/files/2025-04-23%20-%20Declaration.ecoconception.DiaLog-2_compressed.pdf) (beta.gouv.fr, déclaration du 23 avril 2025) marque ce critère **« Validé »** pour le volet téléchargement : « L'utilisateur peut télécharger le fichier Word correspondant à l'arrêté. Le poids maximum et le format sont indiqués. » L'arrêté est généré à la demande, et son poids exact n'est pas connu à l'avance : indiquer un poids **maximum** répond au cas des documents générés, pour lequel les Designers Éthiques proposent un poids approximatif.

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) le marque aussi **« Validé »**, en reconnaissant une limite : « Le service numérique limite les formats pour le téléversement de pièces jointes, côté client. Mais l'information à l'utilisateur n'est pas directe sur le formulaire. » Le poids est limité à 3 Mo, et l'utilisateur est prévenu si son fichier est trop lourd. Il ne découvre donc les limites qu'après avoir choisi son fichier, alors que le moyen de test demande qu'elles soient « affichées clairement » avant le transfert. Une ligne de texte d'aide sous le champ suffirait à corriger ce point.

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) le valident : « Nous avons pris l'habitude d'indiquer le poids et le format de l'ensemble des fichiers qui pourrait être téléchargé par l'utilisateur » (évaluation du 28 mai 2024). La justification ne porte que sur le volet téléchargement, sans exemple vérifiable.

[Musée d'arts de Nantes](https://museedartsdenantes.nantesmetropole.fr/declaration-d-ecoconception/) (Nantes Métropole) le marque **« En cours de validation »**, avec pour seule justification : « A tester sur des pages proposant à l'utilisateur de transférer ou de télécharger des fichiers. » L'évaluation n'a donc pas encore été faite.

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Développeur, Concepteur UX / UI

- le [critère 4.10](../4-10_format-saisie/) (format de saisie attendu) : la même logique, appliquée aux fichiers. Un texte refusé coûte quelques kilo-octets, un fichier refusé après envoi plusieurs mégaoctets ;
- le [critère 4.7](../4-7_choix-sobre-format/) (format le plus sobre) : le 4.7 choisit le format, le 4.11 en annonce le poids ;
- le [critère 4.12](../4-12_impacts-fonctionnalites/) (fonctionnalités à fort impact) : la même information, pour un export ou une vidéo en haute qualité ;
- le [critère 5.7](../../contenus/5-7_format-documents/) (format des documents) : la compression des documents eux-mêmes, avec la fiche [RWEB 0109 — « Optimiser les PDF »](https://rweb.greenit.fr/fr/fiches/RWEB_0109-optimiser-les-pdf).

{{% /tab %}}
{{< /tabs >}}
