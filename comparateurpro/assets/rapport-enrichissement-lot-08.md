# Rapport d’enrichissement — lot 08 (lignes 37–41)

## Périmètre

Lot limité aux lignes 37 à 41 du classeur **Arborescence mini site assurance.xlsx**. La ligne 42, « Retraite collective », n’a pas été enrichie ni régénérée dans le cadre du lot.

## Pages enrichies

- **37 — Épargne, retraite et patrimoine** (`/assurances/epargne-retraite`) : page univers repensée comme point d’orientation, comparaison des objectifs individuels et d’entreprise, repères de prudence et accès vers les quatre pages du lot.
- **38 — Retraite du dirigeant** (`/assurances/epargne-retraite/retraite-dirigeant`) : vérification du relevé de carrière, distinction entre droits obligatoires et épargne, critères et précautions; référence à Info Retraite.
- **39 — PER individuel** (`/assurances/epargne-retraite/per-individuel`) : critères de frais, supports, risques, transferts, fiscalité et sortie; références Service-Public et AMF. Le texte ne promet ni rendement ni déduction fiscale universelle.
- **40 — Gestion de patrimoine des dirigeants** (`/assurances/epargne-retraite/gestion-patrimoine-dirigeants`) : cadrage des objectifs, minimisation des informations partagées et vérifications préalables à une éventuelle mise en relation. Aucune disponibilité ni recommandation de partenaire n’est promise.
- **41 — Épargne salariale** (`/assurances/epargne-retraite/epargne-salariale`) : comparaison des sujets PEE et plans d’épargne retraite d’entreprise, règles d’entreprise, catégories, frais, risques et disponibilité; références Service-Public.

Cinq visuels éditoriaux ont été ajoutés pour ces parcours. Les mentions de fiscalité, d’obligations et de conditions restent expressément dépendantes du statut, des textes, accords et contrats applicables.

## Parcours, partenaires et suivi

Les cinq URL proposées ont été conservées. Le classeur indique « LP à identifier » pour les lignes 39–41; aucune destination de partenaire/formulaire spécialisée n’a été confirmée pour ces sujets. Les CTA utilisent donc les destinations internes déjà présentes dans le site :

- ligne 37 → PER individuel;
- ligne 38 → PER individuel;
- ligne 39 → options de contact existantes;
- lignes 40–41 → parcours générique de demande existant.

Ces destinations ne sont pas présentées comme des formulaires spécialisés opérationnels ni comme une garantie de mise en relation. Aucune LP ni aucun paramètre SEA n’a été inventé ou modifié. Les destinations partenaires/paramètres déjà configurés pour d’autres routes demeurent inchangés. Avant toute mise en production d’une conversion, il reste nécessaire de valider le partenaire, le formulaire et le routage ainsi que le suivi de conversion correspondant.

## Contrôles effectués

- Compilation Python des modules de contenu et du générateur.
- Génération des 111 routes HTML existantes; les cinq routes du lot comportent un titre, une description, un H1, un canonique et un CTA.
- Vérification des chemins de liens internes et des visuels sur les cinq pages enrichies.
- Vérification des changements limités aux modules de contenu/génération et aux cinq pages du lot; le répertoire non suivi `image-search/` est exclu.
