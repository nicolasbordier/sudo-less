---
weight: 200
title: "2.2 - Anciens modèles de terminaux"
description: "Critère 2.2 du RGESN : pourquoi et comment garantir l'utilisabilité d'un service numérique sur des équipements anciens (7 à 10 ans), pour limiter leur renouvellement prématuré."
icon: "history"
date: "2026-07-04T00:00:00+01:00"
lastmod: "2026-12-26T00:00:00+01:00"
draft: false
toc: true
---

---

## Le service numérique est-il utilisable sur d'anciens modèles de terminaux ?

Texte officiel : RGESN version 2024 (v2), mis à jour le 24 septembre 2024
{.text-end .small}

---

{{< table "table-responsive table-xs table-borderless"  >}}
|        |       |
|---------|--------|
| **Type** | Spécifications |
| **Critère** | 2.2 |
| **Phase** | Conception |
| **Priorité** | Prioritaire |
| **Difficulté** | Moyen |
| **Applicabilité** | Applicable à tous les services |
| **Métiers concernés** | Responsable IT, Responsable RSE/Numérique soutenable, Développeur |
| **Lien permanent** | https://ecoresponsable.numerique.gouv.fr/publications/referentiel-general-ecoconception/critere/2.2/ |
{{< /table >}}

---

### Fiche RGESN

{{< tabs tabTotal="3" id="rgesn" >}}
{{% tab tabName="Objectif" %}}

Selon l'[étude ADEME-Arcep](https://www.arcep.fr/la-regulation/grands-dossiers-thematiques-transverses/lempreinte-environnementale-du-numerique/etude-ademe-arcep-empreinte-environnemental-numerique-2020-2030-2050.html), les terminaux représentent **65 à 92 % de l'empreinte environnementale du numérique** selon l'indicateur considéré, en particulier leur fabrication. L'**allongement de la durée de vie** de ces derniers est donc un levier essentiel de réduction des impacts environnementaux du numérique.

Le service numérique doit **limiter sa contribution à leur obsolescence** en fonctionnant sur des équipements **aussi anciens que possible**.

{{% /tab %}}
{{% tab tabName="Mise en œuvre" %}}

Pour chaque fonctionnalité, s'assurer que le service numérique est **compatible avec des équipements anciens**. Par exemple, ce critère peut être ajouté dans les tests ou QA (Quality Assurance).

Quelques précisions concernant le critère :

- Il s'agit de la compatibilité avec un **matériel** et non avec un système d'exploitation ou tout autre logiciel faisant fonctionner le service numérique (par exemple un navigateur). Il ne s'agit donc pas ici de rendre compatible le service numérique avec des logiciels ou des systèmes d'exploitation dont les **mises à jour de sécurité** n'ont pas été faites.
- Définition de « **utilisable** » ici : mode dégradé accepté mais **sans perte de fonctionnalité incontournable ou critique** ni de contenu pour le service.
- Si le service numérique est une **application native** : le service numérique doit être utilisable sur les équipements mis sur le marché il y a **sept ans ou plus**, dans la dernière version du système d'exploitation proposée par cet équipement.
- Si le service numérique fonctionne sur un **navigateur web** : le service numérique doit être utilisable sur les équipements dotés d'un microprocesseur mis sur le marché il y a **dix ans ou plus**.
- Pour les **autres services numériques**, leur utilisation doit être garantie sur des équipements ou périphériques mis sur le marché il y a **sept ans ou plus**.
- Une durée de compatibilité **plus longue est recommandée**. Dans ce cas l'objectif est à préciser, par exemple dans la déclaration d'écoconception.
- Ce critère n'exclut pas l'usage de fonctionnalités récentes permettant la réduction des impacts environnementaux à l'usage tant que le service reste disponible sur les anciennes versions (principe d'**amélioration progressive**).

{{% /tab %}}
{{% tab tabName="Moyen de test ou de contrôle" %}}

Contrôler la mise en œuvre selon la nature du service en vérifiant les points suivants :

- Si le service numérique est une **application native** : il convient de tester les fonctionnalités critiques du service numérique sur un équipement ancien (par exemple un smartphone, une tablette ou TV connectée), c'est-à-dire mis sur le marché il y a **sept ans ou plus**, dans la dernière version du système d'exploitation proposé par cet équipement.
- Si le service numérique fonctionne sur un **navigateur web** : les fonctionnalités critiques doivent fonctionner sur un PC portable – ou un autre terminal, tant que cela est cohérent avec les terminaux qui sont majoritairement utilisés par les cibles utilisatrices du service définies en suivant le critère 1.2 – équipé d'un microprocesseur mis sur le marché il y a **dix ans ou plus**.
- Pour les **autres services numériques** : tester les fonctionnalités critiques du service sur un terminal (exemple : équipements connectés) mis sur le marché il y a **sept ans ou plus**.

Sont à indiquer dans la **déclaration d'écoconception** du service les **caractéristiques matérielles et logicielles** de l'équipement ancien qui permet de faire fonctionner le service.

Tenir compte du moment où l'évaluation est réalisée et non de la date de mise en ligne du service.

Le critère est **validé** si le service est utilisable dans les conditions susmentionnées.

{{% /tab %}}
{{< /tabs >}}

---

### Complément pour appliquer concrètement cette recommandation

{{< tabs tabTotal="2" id="complement" >}}
{{% tab tabName="Mise en œuvre" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

**1. Calculer le seuil à la date du test**, et non à la date de mise en ligne. Le moyen de test demande un équipement mis sur le marché il y a au moins 10 ans pour un service web, 7 ans pour une application native ou un autre service. Pour un test en décembre 2026, il faut donc un processeur sorti en décembre 2016 ou avant, ou un smartphone sorti en décembre 2019 ou avant, dans la dernière version d'OS qu'il reçoit. Un équipement qui atteint le seuil une année l'atteint aussi les suivantes : il suffit de se le procurer une fois (voir [« Outils de test »](#complement-outils-de-test)).

**2. Identifier le processeur** d'un poste candidat :

```sh
# Linux
grep -m1 'model name' /proc/cpuinfo
# Windows (PowerShell)
Get-CimInstance Win32_Processor | Select-Object Name
```

La date de sortie figure sur la fiche du fabricant. Les processeurs Intel Core de 6e génération (« Skylake ») sont par exemple sortis en 2015 : un portable qui en est équipé convient à tout test réalisé à partir de 2026.

**3. Écrire le scénario des fonctionnalités critiques**, avec le résultat attendu de chacune. « Utilisable » admet un mode dégradé, mais sans perte de fonctionnalité critique ni de contenu : noter pour chaque étape si elle aboutit, et en combien de temps. Pour un service web, ces deux lignes, collées dans la console après le chargement d'une page, en donnent la durée :

```js
const n = performance.getEntriesByType('navigation')[0];
console.log(`page interactive : ${Math.round(n.domInteractive)} ms, chargement complet : ${Math.round(n.loadEventEnd)} ms`);
```

Lancer le même scénario sur un poste récent donne l'écart à commenter dans la déclaration. Si une étape échoue, l'onglet **Performance** des outils de développement montre les scripts qui occupent le processeur : les alléger profite à tous les terminaux.

**4. Garder un garde-fou entre deux tests.** Le ralentissement du processeur que simulent les outils de développement ne remplace pas le matériel réel, mais il signale une régression : Lighthouse simule par défaut un processeur 4 fois plus lent pour ses mesures mobiles, et son intégration continue fait échouer une version qui dépasse le budget du [critère 6.1](../../frontend/6-1_poids-requetes-ecran/).

**5. Documenter** dans la déclaration d'écoconception, comme le demande le moyen de test : le modèle de l'équipement, le processeur et son année de sortie, la mémoire, le système et le navigateur avec leurs versions, la date du test et le résultat de chaque fonctionnalité critique. Par exemple, pour un service fictif : « Testé le 12 décembre 2026 sur un portable de 2016 : Intel Core i5-6200U (2015), 8 Go de RAM, Ubuntu 24.04 et Firefox 158. Les cinq parcours critiques aboutissent ; la carte s'affiche en 6 s, contre 2 s sur un poste récent. »

{{% /tab %}}

{{% tab tabName="Outils de test" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Pour tester réellement sur un équipement ancien plutôt que de se fier à une émulation :

- Le réseau [Ordi3.0](https://www.ordi3-0.fr/) (302 structures labellisées de réemploi informatique en 2025) est une source concrète pour se procurer un poste ancien à moindre coût, dans l'esprit de la fiche [Fin de vie](../../../outils/par-phase-projet/fin-de-vie/).
- [BrowserStack](https://www.browserstack.com/) (payant) donne un accès distant à un catalogue de terminaux et versions d'OS réels, utile lorsqu'aucun appareil ancien n'est disponible en interne, plutôt qu'un émulateur, qui ne reproduit pas fidèlement les limites réelles d'un microprocesseur ancien.

**Point de méthode**, d'après la fiche [RWEB 0058](https://rweb.greenit.fr/fr/fiches/RWEB_0058-assurer-la-compatibilite-avec-les-plus-anciens-appareils-et-logiciels-du-parc) : les statistiques de trafic ne suffisent pas à justifier l'abandon d'un ancien appareil ou navigateur, à cause du **biais du survivant** — les utilisateurs qui n'arrivent déjà plus à accéder au service à cause de leur configuration n'apparaissent, par définition, pas dans ces statistiques. Une recherche terrain reste nécessaire pour connaître les équipements réellement utilisés par les cibles du service.

{{% /tab %}}
{{< /tabs >}}

---

### Ce qu'en disent d'autres sources

{{< tabs tabTotal="3" id="sources" >}}
{{% tab tabName="INR - GR491" %}}

Profil(s) métier concerné(s) : Responsable IT, Développeur

Le critère 2.2 rejoint directement la [recommandation n°4 de la famille Frontend](https://gr491.isit-europe.org/?famille=frontend&num_reco=4) du [GR491](https://gr491.isit-europe.org/) (INR), « Réduire les effets d'obsolescence », que cite aussi le [critère 1.9](../../strategie/1-9_technologies-standard/) : la plage de rétro-compatibilité visée est-elle définie ? Une version plus légère du service est-elle disponible pour les équipements anciens ou les connexions limitées ? Les équipements plus anciens resteront-ils compatibles, et dans quelles limites ?

{{% /tab %}}

{{% tab tabName="Designers Éthiques" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Le chapitre [« Tester, évaluer et maintenir »](https://designersethiques.org/fr/thematiques/ecoconception/guide-d-ecoconception/8-tester-evaluer-et-maintenir) du guide des Designers Éthiques cite explicitement ce critère : tester le service sur d'anciens terminaux permet de valider le critère 2.2, tester sur d'anciennes versions de navigateurs et d'OS valide le [critère 2.4](../2-4_anciennes-versions-os/).

Le guide cite un chiffre de 2021 : **37 % des Français** ont changé de smartphone parce que l'ancien ne fonctionnait plus correctement ou que son système d'exploitation n'était plus à jour.

{{% /tab %}}

{{% tab tabName="W3C - Web Sustainability Guidelines" %}}

Profil(s) métier concerné(s) : Développeur, Responsable IT

Les [Web Sustainability Guidelines](https://www.w3.org/TR/web-sustainability-guidelines/) du W3C (version du 14 décembre 2026) traitent ce critère dans [**« {{< lang en >}}Provide cross-platform compatibility support{{< /lang >}} »**](https://www.w3.org/TR/web-sustainability-guidelines/#provide-cross-platform-compatibility-support). Elles demandent d'éviter l'obsolescence programmée (« {{< lang en >}}Avoid planned obsolescence{{< /lang >}} ») et de tester dans des conditions variées, dont les terminaux anciens ou peu puissants (« {{< lang en >}}older or low-performance devices{{< /lang >}} »).

{{% /tab %}}
{{< /tabs >}}

---

### Pour aller plus loin

{{< tabs tabTotal="2" id="plus-loin" >}}
{{% tab tabName="Retours d'expérience" %}}

[FACE](https://declarations-f52e8c.gitlab-pages.din.developpement-durable.gouv.fr/uploads/73f86f8cf0659b4e84d9c83adc0f0a97/face_rgesn_2024_outil_declaration_ecoconception.pdf) (Ministères Territoires Écologie Logement, déclaration du 3 avril 2025) écrit : « Le service numérique est un produit web. Il a été testé avec succès sur un **ordinateur portable de 10 ans** sur un système **Linux Debian**. » Le test atteint le seuil de 10 ans du critère, mais la déclaration ne donne ni le processeur, ni la mémoire, ni la version du navigateur, que le moyen de test demande. Ces caractéristiques figurent seulement dans sa ligne 2.1, sous forme de profil minimum (voir les [« Retours d'expérience »](../2-1_profils-materiels/#plus-loin-retours-dexperience) du critère 2.1).

La [déclaration d'écoconception d'Alt Impact](https://altimpact.fr/ecoconception-du-site/) (site porté par l'ADEME, audit Conserto, RGESN v1) vise « tout équipement mobile datant de 2014 (année N-10) ou plus ». L'audit vérifie cette compatibilité sur des configurations réelles via BrowserStack, dont une Galaxy Tab S7 et un Galaxy A11 sortis en 2020, puis sur un terminal peu puissant : un **Raspberry Pi 3 (2016) sous RPiOS et Chromium 90** (écran 1024×768). Le site reste utilisable, y compris son calculateur d'empreinte CO2, avec seulement un ralentissement au chargement. Aucun des terminaux testés ne date pourtant de 2014 : l'objectif affiché n'est pas vérifié. Ses tests de navigateurs anciens figurent au [critère 2.4](../2-4_anciennes-versions-os/#plus-loin-retours-dexperience).

[Les e-novateurs](https://les-enovateurs.com/eco-conception) (média associatif sur le numérique responsable) publient des vidéos de leurs tests : un **Samsung J3 de 2017 sous Android 7**, un **Samsung Galaxy S5 sous Android 6.0.1**, et Windows XP, 7 et 10. Le test sous Windows XP tourne dans un émulateur UTM sur un Mac M1, limité à **512 Mo de RAM et un CPU à 1 GHz** : comme le rappelle l'onglet [« Outils de test »](#complement-outils-de-test), un émulateur ne reproduit pas les limites réelles d'un processeur ancien. La déclaration ne conclut pas à une réussite totale et décrit la dégradation constatée : « le service est opérationnel sur d'anciens terminaux, mais le confort d'utilisation est dégradé : les emojis ne sont pas interprétés et l'accessibilité est dégradée car le texte ne s'adapte pas parfaitement sur d'anciens navigateurs. »

L'[analyse de cycle de vie de la messagerie Treebal](https://gauthierroussilhe.com/book/treebal/) (Eric Fourboul et Gauthier Roussilhe pour Treebal, étude menée de novembre 2021 à mars 2022) chiffre ce levier sur un service réel. Les smartphones représentent 83 % de l'empreinte carbone d'un message envoyé, surtout à cause de leur fabrication. Garder son téléphone 4 ans au lieu de 3 réduit cette empreinte d'environ 20 %, et 6 ans au lieu de 3, d'environ 40 %. Pour les ressources minérales et métalliques, le gain à 6 ans est de 31 %. Ces résultats reposent sur une hypothèse : l'étude attribue au service une part de la fabrication du téléphone proportionnelle au temps passé dessus (3 heures par jour). Pour que le service reste utilisable sur d'anciens appareils, Treebal embarque notamment ses propres certificats racines (voir le [critère 2.4](../2-4_anciennes-versions-os/)).

{{% /tab %}}

{{% tab tabName="Critère associé" %}}

Profil(s) métier concerné(s) : Responsable IT, Développeur

- le [critère 2.1](../2-1_profils-materiels/) (profils de matériels) : les terminaux anciens à retenir ;
- le [critère 2.4](../2-4_anciennes-versions-os/) (anciennes versions d'OS et de navigateurs) : un terminal ancien a souvent un système ancien ;
- le [critère 6.1](../../frontend/6-1_poids-requetes-ecran/) (poids et requêtes par écran) : un écran léger reste utilisable sur un terminal modeste ;
- le [critère 6.5](../../frontend/6-5_chargement-ressources/) (chargement des seules ressources utiles) : moins de code à exécuter sur un processeur lent ;
- le [critère 3.4](../../architecture/3-4_mises-a-jour-correctives/) (mises à jour correctives des équipements) : les mises à jour qui prolongent la vie du terminal.

{{% /tab %}}
{{< /tabs >}}
