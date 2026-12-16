# Étape 4 — fil d’Ariane commun et harmonisation du haut de page

## Changement réalisé

- Un seul rendu de breadcrumb est produit par `render_breadcrumb()`; la liste de niveaux est calculée dans `breadcrumb_items()` à partir des seuls préfixes présents dans les niveaux de `urls.csv`. Aucune route intermédiaire n’est fabriquée.
- Navigation sémantique `nav` avec `aria-label="Fil d'Ariane"`, liste ordonnée stylée horizontalement sans marqueur numéroté, séparateur typographique `›`, liens réels pour les ancêtres et dernier niveau non cliquable avec `aria-current="page"`.
- JSON-LD `BreadcrumbList` généré depuis la même source de données pour les sous-pages; pas de breadcrumb affiché sur l’accueil.
- Breadcrumb indépendant du Hero, immédiatement sous le header et au-dessus de l’article; il utilise la largeur du conteneur (max. 100rem) pour préserver l’espace disponible aux chemins longs.
- Les libellés peuvent être raccourcis à l’affichage pour garder la hiérarchie lisible, sans modifier les routes ni supprimer des niveaux. Ancêtres cliquables, page courante non cliquable et indiquée par `aria-current="page"`.
- Hero desktop à deux colonnes : image spécifique à gauche; catégorie, H1, introduction et CTA propres à la page à droite. Couleurs et contenus existants restent adaptés au type de page.
- Sur mobile, le breadcrumb se replie naturellement sans scroll interne; le Hero s’empile, avec le texte avant l’image.

## Contrôles

- 111 routes régénérées; breadcrumb sur les 110 sous-pages, sans breadcrumb visible sur l’accueil.
- Audit exhaustif des niveaux, labels, destinations réelles, état du dernier élément, position indépendante et données JSON-LD `BreadcrumbList` : 0 écart sur 110 sous-pages.
- Vérification du lien CSS et du H1 sur 111 pages : 0 erreur; parsing CSS, compilation Python, syntaxe JavaScript et `git diff --check` réussis.
- Prototype visuel présenté puis validé par l’utilisateur sur six pages : `/assurances`, `/assurances/sante-prevoyance/prevoyance-dirigeant`, `/assurances/rc-pro/rc-medicale`, `/assurances/sante-prevoyance/protection-sociale-collective`, `/metiers/btp/plombier`, `/entreprises/tpe-pme`.
- La validation du prototype a précédé la régénération générale des sous-pages.

## Liste des pages utilisant le composant

Le composant s’applique à chaque sous-page de l’inventaire. L’accueil `/` est volontairement exclu du fil visible. La liste ci-dessous conserve les intitulés hiérarchiques source; quelques libellés affichés sont raccourcis selon `BREADCRUMB_LABELS` pour alléger les chemins longs.

### Assurances à comparer (40)

- `/assurances` — Assurances à comparer
- `/assurances/activite-professionnelle` — Assurances à comparer > Assurances de l’activité professionnelle
- `/assurances/rc-pro` — Assurances à comparer > Assurances de l’activité professionnelle > Responsabilité civile professionnelle
- `/assurances/rc-pro/rc-exploitation` — Assurances à comparer > Assurances de l’activité professionnelle > Responsabilité civile professionnelle > RC exploitation
- `/assurances/rc-pro/rc-dirigeants` — Assurances à comparer > Assurances de l’activité professionnelle > Responsabilité civile professionnelle > RC des dirigeants
- `/assurances/rc-pro/rc-medicale` — Assurances à comparer > Assurances de l’activité professionnelle > Responsabilité civile professionnelle > Responsabilité civile médicale
- `/assurances/multirisque-pro` — Assurances à comparer > Assurances de l’activité professionnelle > Multirisque professionnelle
- `/assurances/multirisque-pro/perte-exploitation` — Assurances à comparer > Assurances de l’activité professionnelle > Multirisque professionnelle > Perte d’exploitation
- `/assurances/multirisque-pro/materiel-marchandises` — Assurances à comparer > Assurances de l’activité professionnelle > Multirisque professionnelle > Matériel et marchandises
- `/assurances/multirisque-pro/locaux-professionnels` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance des locaux professionnels
- `/assurances/multirisque-pro/locaux-professionnels/local-commercial` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance des locaux professionnels > Assurance local commercial
- `/assurances/multirisque-pro/locaux-professionnels/entrepot` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance des locaux professionnels > Assurance entrepôt
- `/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance des locaux professionnels > Assurance usine et locaux industriels
- `/assurances/multirisque-pro/locaux-professionnels/bureaux` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance des locaux professionnels > Assurance bureaux
- `/assurances/multirisque-pro/locaux-professionnels/pno-professionnel` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance des locaux professionnels > Assurance propriétaire non occupant (PNO professionnel)
- `/assurances/construction` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance construction
- `/assurances/construction/decennale` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance construction > Assurance décennale
- `/assurances/construction/tous-risques-chantier` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance construction > Tous risques chantier
- `/assurances/construction/dommages-ouvrage` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance construction > Dommages-ouvrage
- `/assurances/vehicules-pro` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance véhicules professionnels
- `/assurances/vehicules-pro/auto-utilitaire` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance véhicules professionnels > Auto et utilitaire professionnel
- `/assurances/vehicules-pro/flotte-automobile` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance véhicules professionnels > Flotte automobile
- `/assurances/vehicules-pro/marchandises-transportees` — Assurances à comparer > Assurances de l’activité professionnelle > Assurance véhicules professionnels > Marchandises transportées
- `/assurances/cyber` — Assurances à comparer > Assurances de l’activité professionnelle > Cyberassurance
- `/assurances/protection-juridique` — Assurances à comparer > Assurances de l’activité professionnelle > Protection juridique professionnelle
- `/assurances/protection-sociale` — Assurances à comparer > Protection sociale
- `/assurances/sante-prevoyance` — Assurances à comparer > Protection sociale > Protection sociale individuelle (TNS)
- `/assurances/sante-prevoyance/loi-madelin` — Assurances à comparer > Protection sociale > Protection sociale individuelle (TNS) > Loi Madelin – protection sociale des TNS
- `/assurances/sante-prevoyance/sante-independants` — Assurances à comparer > Protection sociale > Protection sociale individuelle (TNS) > Santé des indépendants
- `/assurances/sante-prevoyance/prevoyance-independants` — Assurances à comparer > Protection sociale > Protection sociale individuelle (TNS) > Prévoyance des indépendants
- `/assurances/sante-prevoyance/prevoyance-dirigeant` — Assurances à comparer > Protection sociale > Protection sociale individuelle (TNS) > Prévoyance du dirigeant
- `/assurances/sante-prevoyance/protection-sociale-collective` — Assurances à comparer > Protection sociale > Protection sociale collective
- `/assurances/sante-prevoyance/mutuelle-collective` — Assurances à comparer > Protection sociale > Protection sociale collective > Mutuelle collective
- `/assurances/sante-prevoyance/prevoyance-collective` — Assurances à comparer > Protection sociale > Protection sociale collective > Prévoyance collective
- `/assurances/epargne-retraite` — Assurances à comparer > Épargne, retraite et patrimoine
- `/assurances/epargne-retraite/retraite-dirigeant` — Assurances à comparer > Épargne, retraite et patrimoine > Retraite du dirigeant
- `/assurances/epargne-retraite/per-individuel` — Assurances à comparer > Épargne, retraite et patrimoine > Retraite individuelle (PERin)
- `/assurances/epargne-retraite/gestion-patrimoine-dirigeants` — Assurances à comparer > Épargne, retraite et patrimoine > Gestion de patrimoine des dirigeants
- `/assurances/epargne-retraite/epargne-salariale` — Assurances à comparer > Épargne, retraite et patrimoine > Épargne salariale
- `/assurances/epargne-retraite/retraite-collective` — Assurances à comparer > Épargne, retraite et patrimoine > Retraite collective

### Votre métier (35)

- `/metiers` — Votre métier
- `/metiers/btp` — Votre métier > Bâtiment et travaux publics
- `/metiers/btp/plombier` — Votre métier > Bâtiment et travaux publics > Plombier-chauffagiste
- `/metiers/btp/electricien` — Votre métier > Bâtiment et travaux publics > Électricien
- `/metiers/btp/macon` — Votre métier > Bâtiment et travaux publics > Maçon
- `/metiers/btp/peintre` — Votre métier > Bâtiment et travaux publics > Peintre
- `/metiers/commerces` — Votre métier > Commerce de proximité
- `/metiers/commerces/boulangerie` — Votre métier > Commerce de proximité > Boulangerie-pâtisserie
- `/metiers/commerces/commerce-alimentaire` — Votre métier > Commerce de proximité > Commerce alimentaire
- `/metiers/commerce-de-gros` — Votre métier > Commerce de gros et distribution B2B
- `/metiers/hotellerie-restauration` — Votre métier > Hôtellerie et restauration
- `/metiers/hotellerie-restauration/restaurant` — Votre métier > Hôtellerie et restauration > Restaurant
- `/metiers/hotellerie-restauration/hotel` — Votre métier > Hôtellerie et restauration > Hôtel
- `/metiers/artisanat` — Votre métier > Artisanat
- `/metiers/artisanat/coiffure-esthetique` — Votre métier > Artisanat > Coiffure et esthétique
- `/metiers/industrie` — Votre métier > Industrie
- `/metiers/services-conseil` — Votre métier > Services, conseil et numérique
- `/metiers/services-conseil/consultant` — Votre métier > Services, conseil et numérique > Consultant
- `/metiers/services-conseil/freelance-informatique` — Votre métier > Services, conseil et numérique > Freelance informatique
- `/metiers/services-conseil/agence-communication` — Votre métier > Services, conseil et numérique > Agence de communication
- `/metiers/sante-professions-liberales` — Votre métier > Santé et professions libérales
- `/metiers/sante-professions-liberales/professionnels-sante` — Votre métier > Santé et professions libérales > Professionnels de santé
- `/metiers/sante-professions-liberales/droit-chiffre` — Votre métier > Santé et professions libérales > Professions du droit et du chiffre
- `/metiers/immobilier` — Votre métier > Immobilier
- `/metiers/immobilier/syndics-gestionnaires` — Votre métier > Immobilier > Syndics et gestionnaires immobiliers
- `/metiers/transport-logistique` — Votre métier > Transport et logistique
- `/metiers/transport-logistique/taxi-vtc` — Votre métier > Transport et logistique > Taxi et VTC
- `/metiers/associations` — Votre métier > Associations
- `/metiers/agriculture` — Votre métier > Agriculture
- `/metiers/garages-automobile` — Votre métier > Garages et professionnels de l’automobile
- `/metiers/e-commerce` — Votre métier > E-commerce
- `/metiers/franchises` — Votre métier > Franchisés
- `/metiers/nettoyage` — Votre métier > Entreprises de nettoyage
- `/metiers/securite` — Votre métier > Entreprises de sécurité
- `/metiers/formation` — Votre métier > Organismes de formation

### Votre entreprise (5)

- `/entreprises` — Votre entreprise
- `/entreprises/micro-entrepreneurs` — Votre entreprise > Micro-entrepreneurs et freelances
- `/entreprises/creation-entreprise` — Votre entreprise > Créateurs d’entreprise
- `/entreprises/tpe-pme` — Votre entreprise > TPE et PME
- `/entreprises/eti-grandes-entreprises` — Votre entreprise > ETI et grandes entreprises

### Votre besoin (5)

- `/besoins` — Votre besoin
- `/besoins/changer-assurance-professionnelle` — Votre besoin > Changer d’assurance professionnelle
- `/besoins/renouvellement-assurance-professionnelle` — Votre besoin > Renouveler mon assurance professionnelle
- `/besoins/assurance-apres-resiliation` — Votre besoin > Assurance professionnelle après résiliation
- `/besoins/assurance-multi-etablissements` — Votre besoin > Assurer plusieurs établissements

### Conseils et ressources (7)

- `/conseils` — Conseils et ressources
- `/conseils/assurances-obligatoires` — Conseils et ressources > Assurances obligatoires
- `/conseils/prix-assurance-pro` — Conseils et ressources > Combien coûte une assurance pro ?
- `/conseils/rc-pro-ou-multirisque` — Conseils et ressources > RC pro ou multirisque ?
- `/conseils/prevention-risques` — Conseils et ressources > Prévention des risques
- `/conseils/faq` — Conseils et ressources > FAQ assurance professionnelle
- `/conseils/glossaire` — Conseils et ressources > Glossaire

### Devis et mise en relation (4)

- `/contact` — Devis et mise en relation
- `/contact/devis` — Devis et mise en relation > Demander des devis
- `/contact/rappel` — Devis et mise en relation > Être rappelé
- `/contact/diagnostic-assurances` — Devis et mise en relation > Diagnostic des besoins en assurance

### Aide et contact (5)

- `/assistance` — Aide et contact
- `/assistance/suivi-demande` — Aide et contact > Suivre ma demande
- `/assistance/qui-contacter-sinistre` — Aide et contact > À qui déclarer un sinistre ?
- `/assistance/attestations-contrats` — Aide et contact > Où obtenir mes attestations et contrats ?
- `/assistance/nous-contacter` — Aide et contact > Nous contacter

### À propos et informations légales (9)

- `/informations` — À propos et informations légales
- `/informations/qui-sommes-nous` — À propos et informations légales > Qui sommes-nous ?
- `/informations/fonctionnement` — À propos et informations légales > Comment fonctionne Comparateur Pro ?
- `/informations/partenaires-transparence` — À propos et informations légales > Partenaires et transparence
- `/informations/mentions-legales` — À propos et informations légales > Mentions légales
- `/informations/confidentialite` — À propos et informations légales > Politique de confidentialité
- `/informations/cookies` — À propos et informations légales > Gestion des cookies
- `/informations/reclamations` — À propos et informations légales > Réclamations et médiation
- `/informations/accessibilite` — À propos et informations légales > Accessibilité
