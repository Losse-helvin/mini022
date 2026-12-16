# Rapport d’enrichissement — lot 10 (lignes 47–51)

## Périmètre

Lot limité aux lignes 47 à 51 du classeur **Arborescence mini site assurance.xlsx** : maçon, peintre, commerce de proximité, boulangerie-pâtisserie et commerce alimentaire. La ligne 52 (commerce de gros) reste hors périmètre et sa page n’a pas été modifiée.

## Pages enrichies

- **47 — Maçon** (`/metiers/btp/macon`) : approfondissement des travaux, procédés, matériaux, chantiers et responsabilités; références officielles sur les conditions d’exercice et la garantie décennale.
- **48 — Peintre** (`/metiers/btp/peintre`) : tableau pour distinguer intérieur, extérieur/façade, revêtements et matériel; référence officielle rappelant que qualification et décennale sont à examiner selon le métier et les travaux.
- **49 — Commerce de proximité** (`/metiers/commerces`) : visuel adapté au commerce généraliste, repères sur local, occupation, contenu, stocks et responsabilités; liens vers les sous-parcours existants.
- **50 — Boulangerie-pâtisserie** (`/metiers/commerces/boulangerie`) : nouveau visuel de fournil, inventaire des espaces, équipements, stocks et livraison; référence officielle sur les conditions professionnelles et d’hygiène, à vérifier selon l’activité.
- **51 — Commerce alimentaire** (`/metiers/commerces/commerce-alimentaire`) : nouvel visuel de rayon réfrigéré, repères sur froid, stocks, équipements et incidents; la référence officielle sur les denrées d’origine animale est explicitement limitée aux activités auxquelles elle s’applique.

Cinq visuels éditoriaux ont été ajoutés ou remplacés pour mieux distinguer les métiers. Les garanties, exclusions, obligations d’assurance et règles sanitaires ne sont pas présentées comme universelles : elles dépendent des opérations, des textes, des contrats et des circuits concernés.

## Parcours, partenaires et suivi

Les URL proposées et les destinations CTA internes existantes sont conservées. Aucune LP partenaire spécialisée n’est indiquée pour ces lignes; les boutons utilisent le parcours général `/contact/devis`, avec un libellé qui annonce seulement la consultation des parcours disponibles. Aucun formulaire spécialisé ni partenaire opérationnel n’est affirmé, et aucun nouveau paramètre SEA n’a été ajouté. Les paramètres déjà présents dans la navigation générale restent inchangés.

## Contrôles effectués

- Compilation Python des modules modifiés et génération des 111 routes HTML.
- Vérification, sur les cinq routes du lot, des liens et visuels locaux, du titre, de la description (moins de 155 caractères), du canonique et de la présence d’un H1 unique.
- Vérification des références Service-Public insérées et de `git diff --check`.
- Le dossier non suivi `image-search/` est exclu.
