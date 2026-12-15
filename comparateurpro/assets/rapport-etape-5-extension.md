# Étapes 5–7 — couverture éditoriale des priorités et contrôle global

## Portée livrée dans ce lot

Le générateur s’appuie désormais sur les contenus éditoriaux par univers (`insurance_content.py`, `business_details.py`, `service_details.py`, `legal_details.py`, `p2_insurance_details.py`, `p2_trade_details.py`, `p2_remaining_details.py`) et sur les aperçus déjà approuvés. Les variantes sont rendues par intention de page, dans le système visuel commun de l’accueil, plutôt que par un gabarit unique. Les URL existantes sont conservées.

Mise à jour après l’étape 7 : les contenus éditoriaux enrichis couvrent maintenant les 110 routes hors accueil. Toutes les 55 routes P1 et les 55 routes P2 sont couvertes; l’accueil conserve son traitement spécifique. Chaque route non-accueil dispose désormais de sections enrichies et d’un visuel défini.

Les pages de service et d’information disposent de visuels adaptés dans `img/illustrations/`. Les autres routes utilisent la bibliothèque organisée par univers. Les visuels générés photoréalistes sont des illustrations de maquette et non des photographies documentaires authentifiées.

## Contrôles effectués

- Compilation Python des scripts et mappings : réussie.
- Génération : 111 routes HTML.
- Analyse jsdom : 111 pages, chacune avec une image principale, texte alternatif, canonical, H1 unique, titre, introduction et sections; fichiers d’assets et liens locaux contrôlés, aucun défaut signalé.
- CTA principal présent sur les 111 pages; contrôle complémentaire des 111 destinations locales et ancres : aucun lien CTA cassé. Plusieurs anciennes ancres vers des formulaires/sections inexistants ont été remplacées par des destinations déjà disponibles, sans créer de fonctionnalité fictive.
- 110 pages avec sections issues des contenus enrichis; moyenne de 3 711 caractères de contenu principal par page selon l’analyse jsdom.
- Vérifications de syntaxe JavaScript, parsing CSS et `git diff --check` : réussis.
- Le contrôle responsive reste statique : aucun navigateur visuel n’a pu être lancé dans cet environnement (dépendance système manquante lors du précédent essai Playwright). Une revue des aperçus mobile/desktop reste à faire.

## Réserves éditoriales et conformité

Les contenus légaux et réglementaires sont volontairement prudents et mentionnent les informations à confirmer plutôt que de fabriquer identité d’éditeur, coordonnées, partenaires, traitements de données, cookies, garanties, délais ou voies de recours. Ils ne constituent pas une validation juridique : le propriétaire du site doit fournir les faits manquants et faire vérifier ces pages avant publication. La référence fiscale de la page Madelin doit également être contrôlée à nouveau par le responsable compétent.

Aucune destination de LP SEA ni aucun paramètre publicitaire n’a été volontairement modifié. Les CTA pointent vers les parcours déjà présents dans le site; aucun devis instantané ou résultat garanti n’est promis.

## Suite recommandée

1. Prévisualiser et valider les pages représentatives sur mobile et desktop, notamment une page assurance, métier, entreprise, besoin, guide et information légale.
2. Faire vérifier les pages informations/légales par le propriétaire du service et compléter les éléments factuels manquants.
3. Faire relire la singularité des contenus et la pertinence des visuels route par route avec les responsables métier; les assertions métier, réglementaires et juridiques restent à valider avant publication.
4. Refaire les contrôles SEO, liens, accessibilité et responsive après chaque lot.

Le pilote de six pages de la PR #11 est déjà fusionné dans `main`; il n’est pas à refusionner.
