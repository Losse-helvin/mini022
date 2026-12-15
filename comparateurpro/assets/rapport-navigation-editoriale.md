# Navigation éditoriale — audit et validation

## Audit de départ

Le header utilisait cinq éléments `<details>` indépendants; chacun embarquait son propre méga-menu dans le DOM. Le JavaScript synchronisait leur ouverture, mais les panneaux restaient dupliqués et la navigation mobile exposait toute la liste imbriquée sans sous-rubriques dépliables dédiées.

## Système livré pour validation

- Un seul conteneur visible `#site-navigation-panel` sous le header. Les cinq contenus sont des `<template>` inertes; la sélection d’un univers remplace le contenu du panneau unique.
- Composition asymétrique : titre, introduction issue du contenu de l’univers, lien d’aperçu, puis index typographique des rubriques. Les catégories, intitulés et routes proviennent exclusivement de l’arborescence validée (`urls.csv`) et des textes déjà associés aux pages.
- Déclinaisons propres aux assurances, métiers, entreprises, besoins et conseils. Les liens de mise en relation existants sont conservés avec leurs paramètres de suivi; les destinations répétées sont dédupliquées dans un panneau.
- Sur mobile, seules les branches ayant de véritables pages enfants proposent un contrôle tactile. Un seul groupe de sous-rubriques est déplié à la fois; les familles plates restent de simples index de liens.
- Gestion centralisée des clics, de l’état ARIA, du focus, d’Échap et des fermetures; aucune ouverture au survol. Le panneau est superposé au contenu, sans déplacer la page.
- Transition brève à l’ouverture et au remplacement; fermeture immédiate; prise en compte de `prefers-reduced-motion`.

## Contrôles réalisés

- Génération des 111 pages statiques : chaque header contient exactement un panneau, cinq déclencheurs et cinq templates.
- Vérification, par univers, de toutes les routes présentes sous les cinq branches de l’arborescence; les quatre destinations LP avec paramètres sont conservées sans doublon dans les panneaux.
- Tests DOM en séquences répétées et aléatoires : remplacement de contenu, second clic, clic extérieur, Échap et retour du focus, sélection de liens, synchronisation ARIA.
- Simulation mobile à 390 px : ouverture et fermeture des groupes, un seul groupe actif, changement d’univers et état des familles sans sous-pages.
- Liens et ressources locales contrôlés via `file://` et HTTP; 115 destinations locales vérifiées. CSS et JavaScript analysés; `git diff --check` réussi.

## Limite du contrôle visuel

Le conteneur ne possède pas les bibliothèques système nécessaires au lancement de Chromium. Les comportements ont donc été testés dans un DOM de test avec des largeurs desktop/mobile simulées; aucune capture visuelle multi-navigateur réelle n’a été effectuée ici. La prévisualisation du site est disponible pour validation à l’écran.
