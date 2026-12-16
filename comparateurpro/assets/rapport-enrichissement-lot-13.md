# Rapport — audit et enrichissement du lot 13 (lignes 58–62)

## Périmètre

Cinq pages métier de l’onglet Arborescence :
- **58 — Industrie** (`/metiers/industrie`), priorité P1.
- **59 — Services, conseil et numérique** (`/metiers/services-conseil`), priorité P1.
- **60 — Consultant** (`/metiers/services-conseil/consultant`), priorité P1.
- **61 — Freelance informatique** (`/metiers/services-conseil/freelance-informatique`), priorité P2.
- **62 — Agence de communication** (`/metiers/services-conseil/agence-communication`), priorité P2.

## Correctifs éditoriaux et visuels

- Les CTA des cinq pages ont été rendus plus précis au regard de leurs destinations. Les quatre pages dont le CTA principal mène vers `/contact/devis`, une page d’orientation sans formulaire, indiquent maintenant « Consulter les parcours disponibles ». Pour la page Consultant, le libellé principal est « Consulter le parcours indiqué »; l’URL SEA fournie dans le classeur et ses paramètres de suivi sont conservés tels quels.
- Le visuel de la page Freelance informatique est désormais spécifique au travail indépendant sur ordinateur; son alt décrit les éléments visibles.
- Le visuel de l’Agence de communication représente une équipe examinant des maquettes; son alt a été actualisé.
- Les images de production industrielle et de conseil général restent cohérentes avec les pages correspondantes. Aucun visuel partagé n’a été supprimé.
- Les sections métier, critères de vérification, FAQ et liens internes déjà présents sont conservés : le contrôle n’a pas montré de manque justifiant du texte générique supplémentaire.

## Éléments à confirmer

- Le classeur indique « LP à identifier » pour Industrie, Services/conseil, Freelance informatique et Agence de communication. Les offres, partenaires et parcours de conversion ne sont donc pas affirmés.
- Pour Consultant, la destination SEA fournie est « à valider » dans le classeur, qui demande notamment de vérifier formulaire, information sur les destinataires, transmission des données, tracking et routage des leads. Ce contrôle local ne valide pas la destination externe; aucun de ces éléments n’est présenté comme confirmé.

## Contrôles techniques

- Génération statique des pages depuis les sources du projet.
- Contrôle navigateur desktop (1440 px) et mobile (390 px) sur les cinq routes : images héros chargées, absence de débordement horizontal et d’erreur JavaScript.
- Vérification des liens internes locaux et des CTA. Les pages locales du lot ne contiennent pas de formulaire HTML dans leur contenu principal; l’URL externe de Consultant est conservée sans altération de ses paramètres.
