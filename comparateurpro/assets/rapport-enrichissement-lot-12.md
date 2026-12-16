# Rapport — audit visuel et correctifs du lot 12 (ligne 57)

## Périmètre

- **57 — Coiffure et esthétique** (`/metiers/artisanat/coiffure-esthetique`), priorité P2, page métier.
- Contrôle complémentaire de la page existante à partir de son HTML généré, de ses sources éditoriales et d’un rendu navigateur desktop/mobile.

## Constat vérifiable et correctifs

- Le visuel héros utilisé précédemment montrait une artisane au tour de potier; il n’illustrait pas un salon de coiffure ou d’esthétique. Il a été remplacé par un visuel éditorial représentant une coiffeuse réalisant une prestation en salon, avec un texte alternatif correspondant.
- Le CTA d’en-tête et le CTA principal affichaient « Demander des devis », alors que leur destination `/contact/devis` est une page d’orientation sans formulaire HTML. Les deux libellés sont maintenant « Consulter les parcours disponibles ».
- Les contenus métier, critères, FAQ et renvois internes ont été conservés. Aucun partenaire, couverture, tarif, disponibilité d’offre ni prestation additionnelle n’a été ajouté.

## Points à valider

Le classeur indique « LP à identifier » pour cette route. Le parcours de conversion, les partenaires/offres réellement disponibles et toute éventuelle transmission de demande restent à confirmer avant d’en faire une promesse.

## Contrôles techniques

- Génération statique depuis les sources du projet.
- Contrôle navigateur à 1440 px et 390 px : image héros chargée, largeur de document sans débordement horizontal, aucune erreur JavaScript, aucun formulaire dans le contenu principal.
- Les deux CTA restent dirigés vers la page interne existante `/contact/devis`; cette vérification de destination ne valide pas un parcours de devis direct.
