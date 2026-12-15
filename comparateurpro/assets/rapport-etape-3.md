# Étape 3 — rapport UI, navigation et typographie

## Direction retenue

Le logo Comparateur Pro présente un tracé sans contraste marqué, des contreformes circulaires, des terminaisons douces et un espacement généreux. Après comparaison de trois pistes sur des titres réels en maquettes desktop et mobile, la piste retenue est **Jost pour les titres + Instrument Sans pour les textes**.

- Jost apporte une géométrie ronde proche du logo sans en reprendre les lettres.
- Instrument Sans garde un rythme plus neutre et lisible pour les paragraphes, libellés et éléments d’interface.
- Les deux sont des fontes variables WOFF2 locales, sous licence SIL Open Font License 1.1, avec les licences conservées dans `assets/fonts/`.
- Poids des deux fichiers : environ **56,7 Ko** au total. `font-display: swap` permet l’affichage immédiat du texte; aucun service de polices tiers n’est chargé.

Les deux autres pistes présentées étaient Syne + Instrument Sans et Bricolage Grotesque + Instrument Sans. La composition reportage de l’accueil et sa palette n’ont pas été refaites. Les hiérarchies, graisses et espacements typographiques sont harmonisés sur les pages existantes, avec des règles de titre adaptées aux pages intérieures.

## Navigation

- État des cinq menus centralisé dans `script.js`, avec un seul gestionnaire délégué pour les clics.
- Un second clic referme le menu actif; l’ouverture d’un autre ferme le précédent.
- Clic extérieur, sélection d’un lien, déplacement du focus hors du panneau et touche Échap ferment le menu. Échap rend le focus à son déclencheur.
- Attributs `aria-expanded` et `aria-controls` synchronisés; chaque panneau est relié à son déclencheur par `aria-labelledby`.
- Le panneau est positionné sous son déclencheur, sa largeur est plafonnée aux marges de la fenêtre et sa position est recalculée au redimensionnement et au défilement.
- Les listes conservent leur imbrication; le CSS mobile les dispose sur une seule colonne et conserve une zone tactile minimale de 44 px.

## Vérifications exécutées

- Génération et contrôle de **111 pages** : un H1 par page, cinq déclencheurs de menu, références ARIA valides et identifiants uniques.
- Tests automatisés du comportement pour les cinq menus : ouverture individuelle, deuxième clic, passages successifs, clic extérieur, lien sélectionné, Échap et retour du focus, activation clavier, sortie du focus et synchronisation de l’état natif `<details>`.
- Simulation d’une fenêtre de **390 px** : panneau aligné sous le déclencheur et contenu maintenu à l’intérieur des marges, y compris après redimensionnement.
- Analyse des titres intérieurs avec les métriques de Jost : aucun mot non sécable ne dépasse la colonne mobile; le titre le plus long s’étale sur quatre lignes.
- Vérification de **115 destinations locales HTTP**, des liens `file://`, des fichiers CSS/JS et des fontes locales.
- Analyse syntaxique CSS, compilation Python du générateur, vérification JavaScript et `git diff --check` réussies.

## Limite du contrôle visuel

Le conteneur ne dispose pas des bibliothèques système nécessaires au lancement de Chromium. Les interactions ont donc été vérifiées dans un DOM de test, et le positionnement mobile par simulation à 390 px; une capture réelle multi-navigateur n’a pas été réalisée dans le conteneur. L’accueil et une page intérieure sont prêts à être inspectés dans l’aperçu du site.
