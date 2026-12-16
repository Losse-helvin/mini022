# Rapport d’enrichissement — lot 09 (lignes 42–46)

## Périmètre

Lot limité aux lignes 42 à 46 du classeur **Arborescence mini site assurance.xlsx** : retraite collective, univers « Votre métier », secteur BTP, plombier-chauffagiste et électricien. La ligne 47 (maçon) n’a pas été enrichie ni régénérée dans le lot.

## Pages enrichies

- **42 — Retraite collective** (`/assurances/epargne-retraite/retraite-collective`) : distinction entre PERECO/PERECOL, PERO et PERCO existant; repères sur populations, adhésion, versements, frais, risques, transferts et sorties. Références Service-Public ajoutées. L’adhésion automatique éventuelle au PER collectif est présentée avec ses conditions, pas comme une règle générale.
- **43 — Votre métier** (`/metiers`) : ajout d’un répertoire de secteurs directement accessibles depuis la page, dont BTP, commerce, artisanat, industrie, conseil, transport et autres catégories du classeur.
- **44 — BTP** (`/metiers/btp`) : critères de comparaison pour responsabilités, construction, locaux, matériel et véhicules; liens vers les métiers du bâtiment et les rubriques d’assurance; références officielles sur l’accès aux métiers et la garantie décennale, avec réserve sur l’application au cas précis.
- **45 — Plombier-chauffagiste** (`/metiers/btp/plombier`) : conservation du contenu et du visuel déjà approuvés; ajout d’une référence officielle aux règles de qualification et d’assurance qui varient selon l’activité, le rôle et les travaux.
- **46 — Électricien** (`/metiers/btp/electricien`) : critères plus détaillés pour installations, maintenance, travaux spécifiques et biens confiés; visuel éditorial dédié; références officielles sur les conditions d’exercice et la décennale.

Les assurances décennales, qualifications et garanties ne sont pas généralisées à chaque intervention : les textes, l’activité déclarée, le rôle sur l’ouvrage et les conditions contractuelles doivent être vérifiés.

## Parcours, partenaires et suivi

Les URL proposées sont inchangées. Le classeur ne désigne pas de LP SEA spécialisée pour la retraite collective ou les pages BTP de ce lot, et aucune destination de partenaire dédiée n’a été confirmée. Les CTA réutilisent les destinations internes existantes : `/metiers` conduit vers `/assurances`; les demandes d’information/devis conduisent au parcours générique `/contact/devis`. Pour ces pages, le bouton indique la consultation des parcours disponibles et ne prétend pas qu’un formulaire spécialisé ou un partenaire BTP/retraite est opérationnel. La page plombier conserve son libellé de préparation de demande, qui mène également à ce parcours général.

Aucun formulaire ou routage partenaire n’a été inventé et aucun paramètre SEA existant n’a été modifié. Les liens partenaires/paramètres existants dans la navigation générale sont inchangés. La présence d’une conversion dédiée doit être validée avant publication comme parcours fonctionnel.

## Contrôles effectués

- Compilation Python des modules de contenu et du générateur.
- Génération des 111 routes HTML.
- Contrôle des cinq pages : titre, description, URL canonique, un seul H1, liens et visuels locaux.
- Contrôle des références officielles insérées et de `git diff --check`.
- Le dossier non suivi `image-search/` est exclu.
