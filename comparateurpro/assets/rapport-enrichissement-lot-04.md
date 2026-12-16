# Rapport d’enrichissement éditorial — lot 04

**Périmètre strict :** lignes 17 à 21 de la première feuille du classeur `Arborescence mini site assurance.xlsx`, dans l’ordre : PNO professionnel, assurance construction, assurance décennale, tous risques chantier, dommages-ouvrage. Aucune page des lignes 22 et suivantes n’a été modifiée.

## Synthèse du lot

Les sources existantes couvraient déjà les définitions et critères de base, mais la profondeur variait : la page PNO avait un socle court; la catégorie construction restait générale; les pages décennale, tous risques chantier et dommages-ouvrage présentaient des repères et FAQ encore peu différenciés. L’enrichissement explicite maintenant le rôle de chaque partie, le type de projet, les personnes/biens à déclarer et les points à faire confirmer, sans ajouter de promesse de couverture ni de conclusion juridique.

- **Génération :** uniquement les cinq routes du lot ont été régénérées.
- **Médias :** deux photos éditoriales par page (visuel d’en-tête et photo dans le contenu). Cinq nouvelles photographies locales ont été créées, nommées selon leur sujet et dimensionnées en 1376 × 768 px; leur poids varie d’environ 131 à 261 Kio.
- **SEO :** les titres mesurent 55–63 caractères et les descriptions 126–136 caractères; chaque page a un H1 unique et un canonique conforme à son URL.
- **Interaction :** révélation progressive des sections sur les cinq routes. Le contenu reste visible sans JavaScript / sans `IntersectionObserver` et en cas de `prefers-reduced-motion: reduce`.
- **CTA :** les destinations déjà présentes vers `/contact/devis/` sont conservées; aucun formulaire prérempli, partenaire ou routage n’a été inventé.

## Pages, intention et enrichissements

### 1. Assurance PNO professionnelle — ligne 17
- **URL / HTML :** [`/assurances/multirisque-pro/locaux-professionnels/pno-professionnel`](../assurances/multirisque-pro/locaux-professionnels/pno-professionnel/index.html)
- **Intention :** propriétaire bailleur non occupant cherchant à qualifier le local, l’occupation et ses propres biens/responsabilités.
- **Lacune observée :** le contenu source distinguait déjà bailleur et locataire, mais ne donnait pas de méthode visuelle ou de grille pour séparer bâtiment, aménagements, contenu du locataire et périodes de vacance.
- **Sections :** compréhension du rôle du propriétaire; éléments à décrire; critères; photo d’un local occupé; tableau des intérêts (bâtiment, aménagements, contenu, occupation); étapes de préparation; liens vers la catégorie locaux et le local commercial; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/pno-proprietaire-bailleur.jpg` (propriétaire et gestionnaire en visite); photo en contenu réutilisée `img/assurances/bureaux-cabinet.jpg`. Textes alternatifs descriptifs.
- **SEO :** « Assurance PNO professionnelle : local et bail | Comparateur Pro » (63 caractères); description 136 caractères; H1 unique et canonique vérifiés.
- **CTA / maillage :** CTA existant conservé; liens de contextualisation vers la catégorie des locaux et la page local commercial.
- **À confirmer :** statut du propriétaire, clauses du bail, période de vacance, biens et intérêts réellement pris en compte par une offre partenaire. La page ne se prononce pas sur l’obligation d’assurance.

### 2. Assurance construction — ligne 18
- **URL / HTML :** [`/assurances/construction`](../assurances/construction/index.html)
- **Intention :** orienter les entreprises et maîtres d’ouvrage vers une page précise selon leur rôle et la phase du projet.
- **Lacune observée :** la source décrivait le sujet globalement mais ne structurait pas assez la différence entre responsabilité de l’entreprise, chantier en cours et démarche du maître d’ouvrage.
- **Sections :** rôle et phase; distinctions entre trois besoins; cartes vers les sous-pages décennale, tous risques chantier et dommages-ouvrage; photo d’une coordination de chantier; tableau de point de départ; étapes; critères communs; FAQ (4 questions).
- **Visuels :** hero existant `img/assurances/construction-chantier.jpg`; nouvelle photo intégrée `img/assurances/construction-projet-coordination.jpg`, alt décrivant une réunion entre architecte, artisan et client.
- **SEO :** « Assurance construction : projets et risques | Comparateur Pro » (61 caractères); description 131 caractères; H1 unique et canonique vérifiés.
- **CTA / maillage :** CTA conservé; liens directs vers les trois pages produit du lot.
- **À confirmer :** rôle, travaux et obligations d’un projet réel auprès des sources officielles et professionnels concernés.

### 3. Assurance décennale — ligne 19
- **URL / HTML :** [`/assurances/construction/decennale`](../assurances/construction/decennale/index.html)
- **Intention :** professionnel du bâtiment qui doit comparer la correspondance entre ses activités, ses techniques, ses missions et les documents d’assurance.
- **Lacune observée :** le socle de départ évoquait déjà les activités déclarées et la prudence juridique; il lui manquait une grille de concordance pratique entre travail exécuté, ouvrage, mission et attestation.
- **Sections :** rôle des activités déclarées; inventaire des tâches et procédés; photo illustrant l’inspection d’une installation; tableau activité/mission/période/attestation; étapes de vérification; critères; liens vers les assurances construction et tous risques chantier; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/construction-artisan-verification.jpg`; photo contextuelle réutilisée `img/metiers/batiment-artisan.jpg`.
- **SEO :** « Assurance décennale : activités et travaux | Comparateur Pro » (60 caractères); description 126 caractères; H1 unique et canonique vérifiés.
- **CTA / maillage :** CTA existant conservé; liens dédiés vers la catégorie construction et la page tous risques chantier.
- **À confirmer :** adéquation entre activités/travaux réels et mentions des documents; aucune conclusion d’obligation ni d’éligibilité n’est donnée.

### 4. Tous risques chantier — ligne 20
- **URL / HTML :** [`/assurances/construction/tous-risques-chantier`](../assurances/construction/tous-risques-chantier/index.html)
- **Intention :** préparer la description d’un projet, des personnes concernées, des biens et des phases de chantier.
- **Lacune observée :** la source présentait déjà ces thèmes mais laissait peu de repères sur leur ordre, les mouvements de biens, la fin de période et la différence entre dommages matériels et conséquences d’un retard.
- **Sections :** cadrage des rôles et périodes; inventaire; critères; photo de suivi de chantier; tableau préparation/travaux/stockage/fin; étapes de fiche chantier; liens vers décennale, dommages-ouvrage et catégorie construction; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/construction-chantier-suivi.jpg`; photo en contenu réutilisée `img/assurances/construction-chantier.jpg`.
- **SEO :** « Tous risques chantier : garanties et phases | Comparateur Pro » (61 caractères); description 128 caractères; H1 unique et canonique vérifiés.
- **CTA / maillage :** CTA conservé; trois liens contextuels vers les autres pages construction du lot.
- **À confirmer :** assurés désignés, biens, périodes, conditions de prolongation et éventuelle prise en compte des conséquences financières d’un retard.

### 5. Dommages-ouvrage — ligne 21
- **URL / HTML :** [`/assurances/construction/dommages-ouvrage`](../assurances/construction/dommages-ouvrage/index.html)
- **Intention :** maître d’ouvrage cherchant à cadrer son opération, son calendrier et les pièces à présenter, distinctement des responsabilités de l’entreprise exécutante.
- **Lacune observée :** le socle mentionnait déjà le maître d’ouvrage et la différence avec la décennale, mais ne détaillait pas le dossier à assembler ni l’ordre des vérifications.
- **Sections :** rôle et opération; informations à réunir; critères; photo de préparation du projet; tableau pièces/opération/intervenants/assurances; étapes; liens vers la catégorie construction, décennale et tous risques chantier; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/dommages-ouvrage-projet.jpg`; photo contextuelle réutilisée `img/assurances/consultant-projet.jpg`.
- **SEO :** « Dommages-ouvrage : projet et critères | Comparateur Pro » (55 caractères); description 129 caractères; H1 unique et canonique vérifiés.
- **CTA / maillage :** CTA conservé; liens éditoriaux vers les autres pages du sujet construction.
- **À confirmer :** application des règles et échéances à l’opération réelle auprès de sources officielles et professionnels compétents.

## Références consultées pour le cadrage éditorial

Les références ont servi à observer les progressions par rôle/situation, les listes de vérification, les sommaires et les renvois entre contenus. Leurs garanties, obligations, prix et exclusions propres à leurs contrats n’ont pas été repris comme vérités générales dans Comparateur Pro.

- [Matmut Pro — Garantie décennale](https://www.matmut.fr/pro/assurance-activite/garantie-decennale)
- [Allianz — Construction et immobilier](https://www.allianz.fr/assurances-professionnels-entreprises/secteurs/construction-immobilier.html)
- [Indépendant.io — Garantie décennale](https://independant.io/garantie-decennale/)
- [Alan — Guide sur l’ouverture d’un cabinet d’architecte](https://alan.com/fr-fr/assurance-sante/conseils-mutuelle-tns-auto-entrepreneur/a/mutuelle-architecte-decouvrez-notre-guide-complet-pour-couvrir-vos-soins-sante) : référence de structure éditoriale seulement; aucune information de garantie ou de réglementation n’a été utilisée.

## Contrôles et limites

- `python -m py_compile` passe pour les modules éditoriaux et le générateur; `node --check comparateurpro/script.js` passe; `git diff --check` est sans erreur.
- Les cinq sorties présentent un H1, titre, description et canonique cohérents. Les titres sont à 55–63 caractères et les descriptions à 126–136 caractères.
- Les liens locaux, les CTA et les ressources images ont été vérifiés; aucun lien local manquant ni attribut `alt` vide détecté.
- Les cinq routes répondent HTTP 200 sur la prévisualisation locale. Les nouvelles images mesurent 1376 × 768 px et pèsent environ 131–261 Kio.
- Le site conserve ses points de rupture responsive. La révélation progressive respecte `prefers-reduced-motion`; aucune refonte graphique n’a été effectuée.
- **Limite de recette :** l’environnement ne dispose pas d’un navigateur automatisé; une inspection visuelle pixel par pixel et un test tactile desktop/mobile restent à faire.
- **À valider avant publication :** exigences réglementaires pour chaque activité/ouvrage, validité des attestations, calendrier des opérations, formulation du parcours de demande, routage partenaires et suivi SEA. Le formulaire et les campagnes n’ont pas été modifiés.

Le lot s’arrête strictement à la ligne 21; la ligne 22 et les suivantes sont hors périmètre.
