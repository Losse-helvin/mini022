# Étape 3 — navigation éditoriale sans défilement interne

## Principes retenus

- Le panneau partagé garde un seul état ouvert; sélectionner une rubrique remplace son contenu. Clic extérieur, second clic, Échap et sélection d’un lien ferment le panneau.
- Le panneau desktop est une composition horizontale : titre et introduction courts en tête, liens d’accès en regard, puis colonnes éditoriales équilibrées. Il n’a ni hauteur maximale, ni `overflow:auto`/`scroll`; son contenu reste dans le flux du panneau et les liens ne sont pas coupés par un conteneur défilant.
- Assurances : regroupement par familles de solutions, y compris les sous-familles de l’activité professionnelle.
- Métiers : index typographique des professions et secteurs.
- Entreprises : accès distincts selon le profil et la taille de l’entreprise.
- Besoins : accès directs organisés par démarche.
- Conseils : index simple de ressources.
- Les groupes, intitulés, liens et routes proviennent de l’arborescence générée depuis `urls.csv`. L’ensemble des pages de chaque univers reste accessible. Les paramètres des liens LP existants sont préservés.
- Sur mobile, les catégories avec des pages enfants se déplient tactilement; un seul groupe reste ouvert. Le panneau suit la hauteur de la page, sans scroll interne ni défilement horizontal.
- Pour la comparaison dans l’aperçu, `?menu=assurances`, `?menu=metiers`, `?menu=entreprises` et `?menu=besoins` ouvrent chacun un seul panneau.

## Contrôles réalisés

- Regénération des 111 routes HTML avec le header partagé.
- Couverture des destinations locales contrôlée dans chaque panneau : Assurances 40, Métiers 35, Entreprises 5, Besoins 5, Conseils 7; aucun lien local de sitemap manquant ni doublon.
- Tests DOM aux dimensions simulées 1920×1080, 1440×900, 1366×768, 1024×768 et 390×844 : cinq panneaux, remplacement direct, état ARIA et interactions; tous les sous-menus testés en mode mobile.
- CSS analysé; aucun scroll/hauteur maximale déclaré sur le panneau partagé; JavaScript et générateur valides; `git diff --check` réussi.

## Limite du contrôle visuel

Le navigateur Chromium fourni temporairement pour le test n’a pas pu démarrer : la bibliothèque système `libnspr4.so` manque dans le conteneur. Les dimensions ont donc été utilisées pour les tests DOM/états responsive, mais cela ne remplace pas une mesure de rendu et une inspection visuelle réelle dans un navigateur. Le site est disponible dans l’aperçu pour comparer les panneaux individuellement avant validation.
