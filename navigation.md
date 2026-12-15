# Navigation — Comparateur Pro

## Menu principal (desktop : méga-menus ; mobile : navigation repliable)

Le benchmark demande un menu composé de cinq entrées, avec accès direct aux LP pertinentes et un CTA « Demander des devis ». Les chemins associés sont des propositions du classeur.

1. **Assurances à comparer** → `/assurances`
   - **Activité professionnelle** → `/assurances/activite-professionnelle`
     - Responsabilité civile professionnelle → `/assurances/rc-pro` (P1)
       - RC exploitation → `/assurances/rc-pro/rc-exploitation` (P2)
       - RC des dirigeants → `/assurances/rc-pro/rc-dirigeants` (P2)
       - RC médicale → `/assurances/rc-pro/rc-medicale` (P2)
     - Multirisque professionnelle → `/assurances/multirisque-pro` (P1)
       - Perte d’exploitation; matériel et marchandises (P2)
       - Locaux professionnels → `/assurances/multirisque-pro/locaux-professionnels` (P1) : local commercial (P1), entrepôt (P1), usine/locaux industriels (P2), bureaux (P1), PNO professionnel (P2).
     - Construction → `/assurances/construction` (P1) : décennale (P1), tous risques chantier (P2), dommages-ouvrage (P2).
     - Véhicules professionnels → `/assurances/vehicules-pro` (P1) : auto/utilitaire, flotte, marchandises transportées (P2).
     - Cyberassurance et protection juridique professionnelle (P1).
   - **Protection sociale** → `/assurances/protection-sociale`
     - Individuelle TNS → `/assurances/sante-prevoyance` (P1) ; santé/prévoyance des indépendants et prévoyance dirigeant (P2).
     - Collective → `/assurances/sante-prevoyance/protection-sociale-collective` (P1) ; mutuelle collective (P1), prévoyance collective (P2).
     - Liens directs vers les LP SEA TNS et collective selon adéquation confirmée.
   - **Épargne, retraite et patrimoine** → `/assurances/epargne-retraite` : PER individuel et gestion de patrimoine des dirigeants (P1), retraite dirigeant, épargne salariale, retraite collective (P2).
2. **Votre métier** → `/metiers` : secteurs et métiers détaillés dans le sitemap. P1 d’abord ; accéder directement à la LP SEA Consultant et Agriculture seulement après validation du mapping.
3. **Votre entreprise** → `/entreprises` : micro-entrepreneurs/freelances, création, TPE/PME (P1) ; ETI/grandes entreprises (P2).
4. **Votre besoin** → `/besoins` : changer ou renouveler (P1), après résiliation ou plusieurs établissements (P2). Inclure les raccourcis sans fabriquer de pages supplémentaires.
5. **Conseils** → `/conseils` : assurances obligatoires, prix, RC pro ou multirisque, FAQ (P1) ; prévention et glossaire (P2).

### CTA de tête

- **Demander des devis** → `/contact/devis` (route proposée, formulaire/routage à identifier) ou vers une LP SEA pertinente lorsque l’intention et le mapping sont validés.
- Ne pas nommer Comparateur Pro comme assureur et ne pas promettre devis instantanés, souscription directe ni exhaustivité. Formuler la conversion comme une demande de mise en relation avec des assureurs partenaires.

## Navigation secondaire et pied de page

- **Devis et mise en relation** → `/contact` : Demander des devis (`/contact/devis`), Être rappelé (`/contact/rappel`), Diagnostic (`/contact/diagnostic-assurances`).
- **Aide et contact** → `/assistance` : Suivre ma demande, À qui déclarer un sinistre ?, attestations et contrats, Nous contacter. Ne rendre fonctionnels que les services confirmés.
- **À propos et informations** → `/informations` : Qui sommes-nous ?, Fonctionnement, Partenaires et transparence, Mentions légales, Confidentialité, Cookies, Réclamations et médiation, Accessibilité. Les informations réglementaires non confirmées restent à valider.
- Afficher les liens d’information/transparence utiles depuis les formulaires, comme indiqué par le classeur.

## Règles de liaison entre pages

- Accueil : cinq entrées métier du menu, accès aux principaux univers d’assurance, raccourcis du parcours par besoin, diagnostic et CTA devis.
- Page rubrique → univers/secteur/profil/besoin enfant, avec liens vers offres canoniques et ressources pertinentes.
- Page secteur/métier/profil → assurances pertinentes existantes et CTA qualifiant ; ne pas créer une page produit supplémentaire par métier.
- Page offre → LP existante associée si la correspondance est validée ; sinon CTA vers le parcours mutualisé ou demande à définir.
- Pages assurance des locaux ↔ multirisque professionnelle : maillage réciproque recommandé dans le classeur. Raccourcis depuis l’accueil/« Votre besoin » ouvrent ces pages mêmes, pas des doublons.
- Ressources → produits ou demandes en relation avec l’intention de l’article ; éviter les liens automatiques non pertinents.
- Toutes pages de collecte → transparence partenaires/fonctionnement et informations de confidentialité/cookies pertinentes.

## Destinations SEA connues — liens, pas redirections HTTP confirmées

Les liens suivants sont copiés à l’identique, paramètres compris :

- TNS : `https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories`
- Collectif : `https://www.comparateurpro.fr/protection-sociale-collective/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories`
- Consultant : `https://www.comparateurpro.fr/assurance-consultant-societe-conseil-v2/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories`
- Agriculture : `https://www.comparateurpro.fr/assurance/agriculteur?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories`

Aucune redirection technique n’est donnée par le classeur. Les pages du nouveau site peuvent proposer ces destinations comme CTA après validation. Ne pas remplacer, raccourcir ou enrichir ces URLs. Toute valeur LTM/UTM supplémentaire doit provenir des paramètres réellement présents dans l’URL d’entrée ; aucune valeur par défaut. Voir `architecture.md` pour la réserve de cohérence concernant « IARD conseil ».

## Comportement mobile

Garder les cinq entrées du menu dans un menu dépliable accessible ; exposer le CTA de devis de façon claire ; présenter le méga-menu comme des listes hiérarchisées et non comme un inventaire surchargé. Les liens LP SEA pertinents doivent rester atteignables sans étapes superflues. Le diagnostic est un parcours progressif; ne pas le dupliquer dans les pages métier.
