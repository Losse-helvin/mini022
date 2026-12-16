# Étape 4 — rapport de validation du lot 14 (lignes 63–67)

## Périmètre et méthode

Lot suivant dans l’ordre du premier onglet du classeur, après les lignes 58–62 : cinq routes, lignes **63 à 67**. Les objectifs d’architecture et de conversion des onglets **Benchmark et recommandations** et **Parcours par besoin** ont aussi été respectés : garder les URL, conserver une destination d’orientation quand aucune LP n’est identifiée, ne pas annoncer une collecte de lead ou une offre non validée.

Le design, le header, le footer, les polices, les couleurs, les URLs et les composants existants sont conservés. Les nouveautés utilisent les composants éditoriaux déjà présents (sections, tables, étapes, figures, notes et FAQ natives). Aucun CSS ni JavaScript global n’a été modifié.

### Inspirations éditoriales consultées

Consultation des pages publiques suivantes, sans reprendre leur rédaction, leurs chiffres, leurs témoignages, leurs offres ou leur identité graphique :

- [Alan — assurance santé des indépendants](https://alan.com/fr-fr/assurance-sante/tns) et [Alan — assurance santé des PME](https://alan.com/fr-fr/assurance-sante/business/pme)
- [Matmut — assurance profession libérale](https://www.matmut.fr/pro/metiers/profession-liberale) et [Matmut — assurance des professionnels de santé](https://www.matmut.fr/pro/assurance-activite/conseils/assurance-professionnel-sante)
- [Indépendant.io — assurance freelance](https://independant.io/assurance-freelance/)
- [Allianz — assurance professionnelle](https://www.allianz.fr/assurances-professionnels-entreprises.html)

Les repères retenus portent sur la progression explicative, la distinction des familles de sujets, les exemples de situations, les questions pratiques et les liens vers des contenus connexes. Aucun chiffre, garantie, avis client ou détail de produit provenant de ces références n’a été repris.

## Résultats par page

### 63 — Santé et professions libérales
- **URL :** `/metiers/sante-professions-liberales/` — fichier local `comparateurpro/metiers/sante-professions-liberales/index.html`.
- **Contenus et sections :** distinction des responsabilités liées aux actes, des locaux/équipements, de la continuité et des données; exemple hypothétique de réclamation après un rendez-vous; rappel de ne pas transmettre de données de santé identifiantes; liste de repères métier conservée.
- **Blocs et interactions :** tableau de repérage; quatre FAQ dépliables au clavier/tactile.
- **Images :** héros remplacé par un visuel existant de cabinet de soins; une nouvelle image d’équipe en appui éditoriale (deux images visibles sur la page).
- **Animation :** apparition progressive des sections via le mécanisme existant; respect de `prefers-reduced-motion` vérifié.
- **SEO :** title et description dédiés, canonical et H1 présents, description sous 155 caractères; URL inchangée.

### 64 — Professionnels de santé
- **URL :** `/metiers/sante-professions-liberales/professionnels-sante/` — fichier local `comparateurpro/metiers/sante-professions-liberales/professionnels-sante/index.html`.
- **Contenus et sections :** clarification des informations liées aux actes, au statut, aux lieux, à l’équipe et au matériel; exemple hypothétique de réclamation après un rendez-vous; parcours en quatre étapes pour préparer une description utile.
- **Blocs et interactions :** tableau de préparation; quatre FAQ dépliables.
- **Images :** héros existant de cabinet de santé et une nouvelle image d’appui éditoriale avec dossier non identifiable.
- **Animation :** apparition progressive existante; `prefers-reduced-motion` vérifié.
- **SEO :** title et description dédiés, canonical et H1 présents; URL inchangée.

### 65 — Professions du droit et du chiffre
- **URL :** `/metiers/sante-professions-liberales/droit-chiffre/` — fichier local `comparateurpro/metiers/sante-professions-liberales/droit-chiffre/index.html`.
- **Contenus et sections :** distinction entre mission professionnelle, litige, données/systèmes et fonds ou documents confiés; exemple hypothétique de contestation d’une échéance; texte existant sur les missions et obligations conservé.
- **Blocs et interactions :** tableau de points de vigilance; quatre FAQ dépliables.
- **Images :** héros existant mieux adapté aux dossiers professionnels et une nouvelle image d’appui d’analyse de dossier.
- **Animation :** apparition progressive existante; `prefers-reduced-motion` vérifié.
- **SEO :** title et description dédiés, canonical et H1 présents; URL inchangée.

### 66 — Immobilier
- **URL :** `/metiers/immobilier/` — fichier local `comparateurpro/metiers/immobilier/index.html`.
- **Contenus et sections :** distinction transaction, location, administration de biens et activités mixtes; étapes d’inventaire des mandats, biens, fonds et données; exemple hypothétique de signalement après une visite, sans conclure sur la responsabilité.
- **Blocs et interactions :** tableau de comparaison des activités; étapes numérotées; quatre FAQ dépliables.
- **Images :** héros existant de visite d’un local et une nouvelle image d’appui sur la visite d’un bien.
- **Animation :** apparition progressive existante; `prefers-reduced-motion` vérifié.
- **SEO :** title et description dédiés, canonical et H1 présents; URL inchangée.

### 67 — Syndics et gestionnaires immobiliers
- **URL :** `/metiers/immobilier/syndics-gestionnaires/` — fichier local `comparateurpro/metiers/immobilier/syndics-gestionnaires/index.html`.
- **Contenus et sections :** séparation du périmètre du gestionnaire, de l’immeuble, des fonds/documents confiés et des prestataires; étapes pour décrire un portefeuille; exemple hypothétique de dégât des eaux en partie commune, sans attribution de responsabilité ni promesse de couverture.
- **Blocs et interactions :** tableau de clarification; étapes numérotées; quatre FAQ dépliables.
- **Images :** héros existant de travail sur plans et une nouvelle image d’appui montrant un suivi d’intervention en immeuble.
- **Animation :** apparition progressive existante; `prefers-reduced-motion` vérifié.
- **SEO :** title et description dédiés, canonical et H1 présents; URL inchangée.

## CTA, images et éléments communs

- Les CTA de navigation et principaux des cinq pages sont « **Consulter les parcours disponibles** ». Les liens restent sur la destination interne existante `/contact/devis`, qui est une page d’orientation sans formulaire HTML; le libellé ne promet donc pas de devis direct.
- Chaque page présente maintenant deux images pertinentes (héros + image éditoriale dans le contenu); **cinq nouveaux fichiers d’image d’appui** ont été ajoutés au dossier `img/metiers/`. Les héros réutilisent des fichiers déjà présents; aucune image partagée n’a été supprimée.
- Les images d’appui sont chargées en différé, ont un texte alternatif et pèsent environ 117–211 KiB chacune; dimensions vérifiées : 1264 × 848.
- Les FAQ utilisent les éléments HTML natifs `<details>`/`<summary>`; leur ouverture/fermeture a été testée. Les animations s’appuient sur le mécanisme existant, sans ajouter de bibliothèque ni de JavaScript global; la réduction de mouvement est respectée.
- Aucun chiffre, tarif, témoignage, garantie, partenaire ou obligation réglementaire non confirmé n’a été ajouté. Les cas présentés sont explicitement hypothétiques.

## Contrôles réalisés

- Génération statique des **111 routes**; syntaxe Python des sources et `git diff --check` validés.
- Navigateur desktop à 1440 px et mobile à 390 px et 320 px : pas de débordement horizontal; deux images chargées par page; aucun message d’erreur JavaScript; un H1 par page.
- Vérification de 647 liens internes locaux : aucun lien cassé. Les CTA aboutissent à la page d’orientation existante.
- FAQ native testée; apparition des sections vérifiée en mouvement normal et en préférence de réduction de mouvement.
- Captures desktop plein écran disponibles dans `audit-captures/etape4-lot14/`.

## Éléments à compléter avant toute promesse commerciale

Pour les cinq routes, le classeur indique **« LP à identifier »**. La disponibilité de produits et partenaires, le détail des garanties, les exigences professionnelles propres à chaque activité et le parcours de conversion restent à valider par les responsables concernés. Aucun formulaire ni transmission de coordonnées n’a été ajouté.

La page d’accueil et les pages hors lignes 63–67 ne font pas partie de ce lot. Elles restent à traiter selon l’ordre et la validation des lots, sans commencer le groupe suivant ici.
