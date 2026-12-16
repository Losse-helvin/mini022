# Rapport — correctifs et contrôle du lot 11 (lignes 52–56)

## Périmètre

Cinq pages suivantes du classeur **Arborescence mini site assurance.xlsx** : commerce de gros, hôtellerie-restauration, restaurant, hôtel et artisanat. Le lot a été traité à la lumière du contrôle visuel complémentaire. Aucun contenu commercial non confirmé n’a été ajouté.

## Correctifs appliqués

- **52 — Commerce de gros** (`/metiers/commerce-de-gros`) : CTA principal et CTA d’en-tête clarifiés en « Consulter les parcours disponibles », qui décrit la destination `/contact/devis` sans laisser entendre qu’un formulaire ou un devis direct est présent.
- **53 — Hôtellerie et restauration** (`/metiers/hotellerie-restauration`) : mêmes libellés clarifiés. Le visuel de cuisine reste pertinent pour le volet restauration de cette page de secteur.
- **54 — Restaurant** (`/metiers/hotellerie-restauration/restaurant`) : mêmes libellés clarifiés. Le visuel de cuisine est conservé, car il correspond directement au métier.
- **55 — Hôtel** (`/metiers/hotellerie-restauration/hotel`) : remplacement du visuel de cuisine par un visuel éditorial représentant une responsable d’hôtel et une collègue préparant une chambre; texte alternatif mis à jour. Les deux CTA sont clarifiés comme pour les autres pages du lot.
- **56 — Artisanat** (`/metiers/artisanat`) : mêmes libellés clarifiés. Le visuel d’atelier reste représentatif de la fabrication artisanale, sans prétendre illustrer tous les métiers couverts par cette page généraliste.

Les contenus de fond ont été conservés : les cinq pages possèdent déjà des sections métier, des points à examiner, des FAQ et des liens de navigation. Le contrôle n’a pas justifié d’ajouter du texte général redondant; la suite éditoriale doit dépendre des informations commerciales à confirmer.

## Points commerciaux toujours en attente

Pour ces cinq routes, le classeur indique encore « LP à identifier ». Aucune offre, acceptation de risque, garantie, tarification, identité de partenaire ni destination de formulaire n’est affirmée dans ce lot. `/contact/devis` demeure une page d’orientation sans formulaire HTML; son fonctionnement comme parcours de conversion doit être défini séparément avant de promettre une transmission de demande.

## Contrôles techniques

- Régénération des pages depuis les sources éditoriales du projet.
- Vérification des titres, CTA de navigation et principaux, et ressources images locales sur les cinq routes.
- Le nouveau visuel hôtel est servi depuis `comparateurpro/img/metiers/hotel-accueil.jpg`.
- Les destinations CTA internes demeurent les pages déjà présentes; aucun paramètre SEA ni lien partenaire n’a été inventé.
