# Rapport d’enrichissement éditorial — lot 03

**Périmètre strict :** lignes 12 à 16 de la première feuille de `Arborescence mini site assurance.xlsx`, dans leur ordre : locaux professionnels, local commercial, entrepôt, usine/locaux industriels, bureaux. Les lignes 17 et suivantes ne sont pas concernées.

## Synthèse

Les contenus de départ étaient de profondeur inégale : la page générale et les pages entrepôt/bureaux comportaient surtout un texte de cadrage, des critères et une FAQ courte; le local commercial disposait déjà d’un contenu prototype plus développé; l’usine avait un socle générique d’offre. Ils ont été enrichis sans changer les URL, l’architecture, le style du site ou les destinations de CTA.

L’angle commun du lot est de **décrire le local et son usage sans confondre bâtiment, aménagements, contenu et activité**. Chaque page descend ensuite dans des détails propres à son environnement (vente, stockage, production ou bureau). Les propositions d’assurance varient selon les assureurs; les pages invitent à vérifier leur périmètre écrit, sans garantir qu’un bien ou événement est inclus.

- **Pages générées :** les cinq sorties HTML du lot uniquement.
- **Visuels :** deux photographies par page dans le contenu (photo de tête existante + nouvelle photo locale en illustration). Cinq nouvelles images, 1376 × 768 px et environ 180–223 Kio chacune, ont été créées et portent des noms descriptifs.
- **SEO :** titre de 54 à 61 caractères, description de 144 à 151 caractères, un H1 et une URL canonique cohérente sur chaque route.
- **Interactions :** révélation progressive des sections sur les cinq routes, via l’`IntersectionObserver` déjà ajouté au site; aucun contenu n’est masqué par défaut. Le réglage `prefers-reduced-motion` et l’absence de l’API laissent le contenu visible. Les transitions existantes restent sobres.
- **CTA :** les cinq pages conservent le CTA et la destination déjà générés vers le parcours `/contact/devis/`. Pas de champ prérempli ni de routage partenaire inventé.

## Analyse, ajouts et validation par page

### 1. Assurance des locaux professionnels — ligne 12
- **URL / HTML local :** [`/assurances/multirisque-pro/locaux-professionnels`](../assurances/multirisque-pro/locaux-professionnels/index.html)
- **Intention :** orienter propriétaire occupant, locataire ou bailleur vers la page correspondant au type d’espace, tout en préparant la mise en relation.
- **Lacune observée :** la source distinguait déjà l’usage et l’occupation, mais donnait peu de méthode pour séparer bâtiment, aménagements, contenu, activité et obligations documentées.
- **Angle et sections ajoutées :** cadrage des intérêts en présence; liste des composantes; photo de visite de local; cartes vers les quatre types de locaux (commerce, entrepôt, usine, bureaux); tableau par situation d’occupation; étapes de préparation d’une demande; critères documentaires; lien réciproque vers la multirisque; FAQ (4 questions).
- **Visuels :** photo d’en-tête existante `assurances/bureaux-cabinet.jpg`; nouvelle photo `assurances/locaux-professionnels-visite.jpg`, alt décrivant une visite entre une propriétaire d’activité et un gestionnaire.
- **SEO :** « Assurance locaux professionnels : critères | Comparateur Pro » (60 caractères); description (145 caractères); H1 unique et canonique vérifiés.
- **Maillage / CTA :** liens éditoriaux vers les quatre sous-pages prévues et retour vers la multirisque; CTA existant conservé.
- **À confirmer :** lecture des baux et répartition des responsabilités pour chaque situation réelle; aucun avis juridique n’est donné.

### 2. Assurance local commercial — ligne 13
- **URL / HTML local :** [`/assurances/multirisque-pro/locaux-professionnels/local-commercial`](../assurances/multirisque-pro/locaux-professionnels/local-commercial/index.html)
- **Intention :** boutique ou point de vente; distinguer la situation d’occupation, la vitrine, les aménagements, l’équipement et les marchandises.
- **Lacune observée :** la page prototype contenait déjà un bon socle éditorial et des étapes. Elle ne montrait pas visuellement l’inventaire du point de vente et n’avait pas de grille pratique par type de bien.
- **Angle et sections ajoutées :** contenu existant conservé; photo dédiée à l’inventaire de boutique; tableau séparant local/vitrine, agencement/matériel, marchandises/réserve et activité; question FAQ sur la prise en compte de la vitrine ou de l’enseigne.
- **Visuels :** tête de page existante `metiers/commerce-boulangerie.jpg`; nouvelle illustration `assurances/local-commercial-inventaire.jpg`, alt décrivant deux collègues vérifiant le rangement et le stock.
- **SEO :** « Assurance local commercial : repères | Comparateur Pro » (54 caractères); description (149 caractères); H1 unique et canonique vérifiés.
- **Maillage / CTA :** liens de navigation vers la catégorie et les pages complémentaires existants; CTA de prototype vers `/contact/devis` conservé.
- **À confirmer :** prise en compte de la vitrine, des aménagements, des stocks et des activités particulières dans les offres réelles.

### 3. Assurance entrepôt — ligne 14
- **URL / HTML local :** [`/assurances/multirisque-pro/locaux-professionnels/entrepot`](../assurances/multirisque-pro/locaux-professionnels/entrepot/index.html)
- **Intention :** décrire un entrepôt ou une plateforme par ses stocks, ses flux, ses opérations et ses équipements.
- **Lacune observée :** le socle couvrait bâtiment, stocks et sécurité, mais séparait peu les biens de l’entreprise des biens confiés et ne détaillait pas la circulation sur site.
- **Angle et sections ajoutées :** cartographie des zones et flux; liste des activités; visuel de contrôle de stock; tableau selon le statut des biens; fiche de site en quatre étapes; critères à confirmer; FAQ (4 questions).
- **Visuels :** tête de page existante `metiers/logistique-entrepot.jpg`; nouvelle photo `assurances/entrepot-controle-stock.jpg`, alt décrivant une responsable et un collègue contrôlant des stocks.
- **SEO :** « Assurance entrepôt : stocks et locaux | Comparateur Pro » (55 caractères); description (144 caractères); H1 unique et canonique vérifiés.
- **Maillage / CTA :** liens de catégorie et de pages complémentaires générés par l’architecture; CTA existant conservé.
- **À confirmer :** biens confiés, valeur des stocks, stockage temporaire, inoccupation, mesures requises et articulation avec le transport.

### 4. Assurance usine et locaux industriels — ligne 15
- **URL / HTML local :** [`/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels`](../assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels/index.html)
- **Intention :** préparer la description d’un site de production au-delà du bâtiment, en tenant compte des procédés, machines, stocks et dépendances.
- **Lacune observée :** la source avait un cadrage, une liste et des critères, mais traitait peu des relations entre installations, étapes de production et ressources nécessaires à l’activité.
- **Angle et sections ajoutées :** approfondissement du socle existant; liste d’inventaire par actifs et dépendances; photo de maintenance; tableau de description du site; étapes pour relever les dépendances; FAQ (4 questions).
- **Visuels :** tête de page existante `metiers/industrie-production.jpg`; nouvelle photo `assurances/usine-maintenance-equipe.jpg`, alt décrivant deux collègues près d’une machine.
- **SEO :** « Assurance usine : locaux et équipements | Comparateur Pro » (57 caractères); description (137 caractères); H1 unique et canonique vérifiés.
- **Maillage / CTA :** navigation de l’arborescence conservée; CTA existant conservé.
- **À confirmer :** activités, procédés et installations qui peuvent être déclarés; modalités de prise en compte des machines et d’une éventuelle interruption selon chaque offre.

### 5. Assurance bureaux — ligne 16
- **URL / HTML local :** [`/assurances/multirisque-pro/locaux-professionnels/bureaux`](../assurances/multirisque-pro/locaux-professionnels/bureaux/index.html)
- **Intention :** cabinet, agence ou bureau souhaitant distinguer le local, le contenu, l’informatique, les archives et les usages hors site.
- **Lacune observée :** les éléments principaux étaient présents, mais la source restait courte sur le télétravail, les espaces partagés et le lieu d’utilisation du matériel.
- **Angle et sections ajoutées :** inventaire d’espaces et d’équipements; photo d’équipe; tableau distinguant local et contenu; critères à vérifier; étapes de préparation; FAQ (4 questions).
- **Visuels :** tête de page existante `assurances/bureaux-cabinet.jpg`; nouvelle photo `assurances/bureaux-espace-travail.jpg`, alt décrivant deux collègues examinant un plan et du matériel dans leurs bureaux.
- **SEO :** « Assurance bureaux professionnels : critères | Comparateur Pro » (61 caractères); description (151 caractères); H1 unique et canonique vérifiés.
- **Maillage / CTA :** liens de navigation vers la catégorie et les pages associées conservés; CTA existant conservé.
- **À confirmer :** prise en compte du matériel mobile, du télétravail et des archives dans une offre donnée; les données numériques et leurs conséquences peuvent relever d’autres protections.

## Références éditoriales consultées

Les pages ci-dessous ont servi à étudier des modes d’organisation de l’information (sommaires, progression par sujets, comparaisons et renvois contextuels), pas à déterminer les garanties de Comparateur Pro. Les conditions commerciales et prix propres aux éditeurs ont été exclus du contenu :

- [Matmut Pro — Assurance Multirisques Professionnelle](https://www.matmut.fr/pro/assurance-activite/multirisques-professionnelle) : navigation par familles de protection et liens vers des sujets dédiés.
- [Allianz — Assurance multirisque professionnelle](https://www.allianz.fr/assurances-professionnels-entreprises/mon-activite/assurer-mon-entreprise.html) : sommaire, progression thématique et FAQ; aucune assertion de couverture propre à Allianz n’a été reprise.
- [Indépendant.io — Assurance local commercial](https://independant.io/tarif-assurance-local-professionnel/) : facteurs contextuels et lecture orientée questions; prix, obligations générales et recommandations de fournisseurs non repris.
- [Alan — Guide d’ouverture d’un cabinet comptable](https://alan.com/fr-fr/ressources/guides-pratiques/a/ouvrir-un-cabinet-comptable-guide) : structure en étapes et repères pratiques; le contenu de santé/produit d’Alan n’est pas une source sur l’assurance de locaux et n’a pas été repris.

## Contrôles réalisés et points en attente

- `python -m py_compile` passe pour les sources éditoriales et le générateur; `node --check comparateurpro/script.js` passe; `git diff --check` est sans erreur.
- Les cinq sorties ont une meta description, un canonique cohérent et un seul H1. Titres : 60, 54, 55, 57 et 61 caractères; descriptions : 145, 149, 144, 137 et 151 caractères.
- Les liens relatifs locaux et les images des cinq pages ont été contrôlés; aucune cible locale manquante ni texte `alt` vide détecté. Les CTA existants aboutissent au parcours interne `/contact/devis/`.
- Les cinq routes répondent HTTP 200 sur la prévisualisation locale. Les nouvelles images sont 1376 × 768 px et pèsent entre environ 180 et 223 Kio.
- Les points de rupture responsive existants du site sont conservés; la révélation respecte `prefers-reduced-motion`. Pas de refonte du header, du footer, des couleurs, des polices ou de l’architecture.
- **Limite :** aucun navigateur automatisé n’est installé dans l’environnement. Le rendu a été contrôlé structurellement et dans le CSS, pas par capture réelle sur plusieurs viewports. Une revue visuelle et tactile desktop/mobile reste à effectuer.
- **À confirmer avant publication :** règles applicables aux locaux selon le bail et la situation, critères des assureurs, intérêt d’un préremplissage du type de local et routage partenaire. Le formulaire et le suivi SEA n’ont pas été modifiés.

Le lot s’arrête à ces cinq pages; aucun travail n’a été engagé sur la ligne 17 ni sur les suivantes.
