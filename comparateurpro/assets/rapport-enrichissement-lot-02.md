# Rapport d’enrichissement éditorial — lot 02

**Périmètre strict :** cinq routes prévues aux lignes 7 à 11 du classeur. Aucun contenu de la ligne 12 `/assurances/multirisque-pro/locaux-professionnels` n’a été régénéré ni modifié.

## Résumé

Les sources existaient déjà pour ces pages et proposaient les repères de base, critères et FAQ. Le travail a approfondi chaque intention sans remplacer ces éléments par un texte générique : meilleure description du risque, inventaire préparatoire, critères contractuels à vérifier, FAQ plus concrètes et liens contextuels. Le contenu rappelle qu’une appellation commerciale ne garantit pas qu’une protection soit incluse.

Les références consultées ont servi uniquement à repérer des formats éditoriaux utiles (explication par cas d’usage, critères comparatifs, FAQ et étapes de préparation). Aucun tarif, plafond, garantie ni argument commercial trouvé dans ces pages n’a été repris comme caractéristique générale d’un contrat. Les résultats trouvés pour Alan n’étaient pas assez directement pertinents pour servir de base éditoriale.

- **Production :** génération ciblée des cinq pages seulement, en utilisant le générateur statique existant.
- **Médias :** 2 photographies éditoriales par page (visuel d’en-tête et visuel dans le contenu); 2 nouveaux JPEG locaux ont été créés pour la page RC médicale. Les autres photos locales déjà présentes ont été réutilisées.
- **SEO et structure :** titre, description, canonique, un seul H1 et fil d’Ariane présents sur les cinq HTML; URL conservées.
- **Interactions :** révélation progressive discrète des sections, avec contenu visible si JavaScript n’est pas disponible ou si `prefers-reduced-motion: reduce` est activé; transitions sobres sur les photos et cartes de liens.
- **Vérifications automatisées :** compilation Python, contrôle des métadonnées, des liens internes et des ressources image, et réponses HTTP 200 pour les cinq routes via le serveur local.
- **Rendu :** les points de rupture responsive existants (1080, 820, 680 et 380 px) et les styles mobile ont été vérifiés dans le CSS. Il n’y avait pas de navigateur automatisé disponible dans l’environnement : une inspection visuelle réelle sur écran de téléphone et grand écran reste à faire.

## Analyse et contenu par page

### 1. RC des dirigeants
- **URL :** [`/assurances/rc-pro/rc-dirigeants`](../assurances/rc-pro/rc-dirigeants/index.html)
- **Intention / public :** dirigeant ou mandataire qui veut distinguer le risque lié à ses fonctions de celui de l’entreprise, puis décrire sa gouvernance à l’assureur.
- **Constat et angle retenu :** la source contenait déjà des critères généraux. L’approfondissement sépare les fonctions de direction, la RC Pro de l’entreprise et l’assurance des biens; il attire l’attention sur les mandats, personnes visées, filiales, territoires et faits antérieurs à déclarer si le formulaire le demande.
- **Sections :** besoin et périmètre; éléments à décrire; points de contrôle contractuels; situation illustrée; tableau comparatif des questions de protection; liens vers RC Pro et assurances de l’activité; FAQ (4 questions).
- **Boîtes / interactions :** tableau de repérage et cartes de liens; révélation des sections au défilement.
- **Visuels :** 2 photos professionnelles (dirigeante consultant des documents en tête de page; équipe au travail dans une section). Réutilisation d’assets locaux existants.
- **SEO :** titre « RC des dirigeants : périmètre et critères | Comparateur Pro » (59 caractères); description (143 caractères); H1 unique et canonique de la route.
- **CTA / maillage :** CTA existant conservé vers le parcours `/contact/devis/`; 2 liens éditoriaux dédiés vers RC Pro et la page assurances de l’activité; liens de navigation existants conservés.
- **À confirmer :** personnes, fonctions, territoires, frais et réclamations effectivement considérés par chaque proposition d’assureur.

### 2. RC médicale
- **URL :** [`/assurances/rc-pro/rc-medicale`](../assurances/rc-pro/rc-medicale/index.html)
- **Intention / public :** professionnel de santé cherchant à décrire sa pratique, son statut et les actes concernés avant de comparer une RC médicale.
- **Constat et angle retenu :** la source couvrait déjà la comparaison générale. L’ajout distingue les situations de cabinet, établissement, remplacement, activité hors site et téléconsultation, sans tirer de conclusion juridique générale sur l’obligation d’assurance.
- **Sections :** besoin et cadre de pratique; informations à déclarer; critères contractuels; visuel de pratique; tableau par mode d’exercice; liens vers le secteur santé et la RC Pro; FAQ (4 questions).
- **Boîtes / interactions :** tableau pratique, cartes de navigation; révélation progressive des sections.
- **Visuels :** 2 photos dédiées; nouveaux assets locaux optimisés de 1264 × 848 px : `img/assurances/rc-medicale-cabinet.jpg` (135 Kio) et `img/assurances/rc-medicale-pratique.jpg` (129 Kio). Les deux ont un texte alternatif descriptif.
- **SEO :** titre « RC médicale : activité et critères à examiner | Comparateur Pro » (63 caractères); description (142 caractères); H1 unique et canonique de la route.
- **CTA / maillage :** CTA existant vers `/contact/devis/`; 2 liens éditoriaux dédiés; navigation existante conservée.
- **À confirmer :** réglementation applicable à la profession et au statut précis; actes, personnes, périodes et modalités effectivement déclarés et acceptés par l’assureur.

### 3. Multirisque professionnelle
- **URL :** [`/assurances/multirisque-pro`](../assurances/multirisque-pro/index.html)
- **Intention / public :** entreprise voulant comprendre ce qui peut être regroupé et préparer un périmètre cohérent de biens, activité et continuité.
- **Constat et angle retenu :** l’appellation « multirisque » peut recouvrir des compositions différentes. Le contenu construit un inventaire multi-catégories au lieu de présenter une couverture universelle.
- **Sections :** composition variable; inventaire des besoins; situation illustrée; accès aux pages de composantes; tableau des sujets à comparer; points de vigilance; FAQ (4 questions).
- **Boîtes / interactions :** listes, cartes de liens et tableau comparatif; révélation au défilement.
- **Visuels :** 2 photos locales réutilisées (équipe en espace professionnel en tête; professionnels sur un chantier en illustration).
- **SEO :** titre « Multirisque professionnelle : quoi comparer ? | Comparateur Pro » (63 caractères); description (133 caractères); H1 unique et canonique de la route.
- **CTA / maillage :** CTA existant conservé; 4 liens dédiés vers locaux professionnels, matériel et marchandises, perte d’exploitation et RC Pro. La page des locaux est uniquement une destination de lien — elle reste hors périmètre et non modifiée.
- **À confirmer :** composition, catégories de biens, événements, limites, franchises, obligations et éventuelle garantie de perte d’exploitation dans chaque offre réelle.

### 4. Perte d’exploitation
- **URL :** [`/assurances/multirisque-pro/perte-exploitation`](../assurances/multirisque-pro/perte-exploitation/index.html)
- **Intention / public :** entreprise qui veut préparer les questions à poser sur un arrêt, ses dépendances, sa période de reprise et l’évaluation éventuelle de ses conséquences.
- **Constat et angle retenu :** l’interruption ne suffit pas en elle-même à établir un droit à indemnisation. La page s’articule autour des événements déclencheurs, de la durée, de la méthode de calcul et de la préparation de la continuité.
- **Sections :** cartographie des dépendances; données à réunir; critères contractuels; illustration d’une dépendance numérique; tableau de questions; étapes de préparation de continuité; FAQ (4 questions).
- **Boîtes / interactions :** tableau question/réponse, liste ordonnée en 4 étapes; révélation progressive.
- **Visuels :** 2 photos locales réutilisées (activité industrielle en tête; dépendance informatique illustrée dans le contenu).
- **SEO :** titre « Perte d’exploitation : déclenchement et critères | Comparateur Pro » (66 caractères); description (152 caractères); H1 unique et canonique de la route.
- **CTA / maillage :** CTA existant conservé vers `/contact/devis/`; liens de navigation et de pages complémentaires générés par l’architecture conservés.
- **À confirmer :** dommage ou événement déclencheur, franchises/délais, durée, méthode de calcul, justificatifs et éventuelle prise en compte des interruptions numériques ou fournisseurs.

### 5. Matériel et marchandises
- **URL :** [`/assurances/multirisque-pro/materiel-marchandises`](../assurances/multirisque-pro/materiel-marchandises/index.html)
- **Intention / public :** commerçant, artisan ou entreprise qui doit différencier équipements, stocks, biens loués/confiés et biens déplacés.
- **Constat et angle retenu :** la source présentait les catégories et points de contrôle de base. La version enrichie insiste sur le propriétaire, le lieu, l’usage, l’évaluation et les étapes de transport, sans supposer que les biens hors site soient assurés.
- **Sections :** inventaire par catégorie; critères du contrat; cas illustré du déplacement de matériel; tableau de l’inventaire; FAQ (4 questions).
- **Boîtes / interactions :** tableau de catégories et critères; révélation progressive.
- **Visuels :** 2 photos locales réutilisées (entrepôt en tête; utilitaire professionnel dans le contenu).
- **SEO :** titre « Matériel et marchandises : points à comparer | Comparateur Pro » (62 caractères); description (132 caractères); H1 unique et canonique de la route.
- **CTA / maillage :** CTA existant conservé; navigation et liens de pages complémentaires préexistants conservés.
- **À confirmer :** méthode de valeur, sous-limites, lieux et circonstances prises en compte, biens confiés, trajets et étapes de transport dans chaque contrat.

## Validation technique et limites

- Les cinq routes ciblées figurent dans l’inventaire; seule leur sortie HTML a été régénérée. Chaque fichier répond en **HTTP 200** sur le serveur de prévisualisation.
- Les cinq pages ont une balise title, une meta description, un canonique cohérent et exactement un H1. Longueurs des descriptions : 143, 142, 133, 152 et 132 caractères respectivement.
- Les liens relatifs présents dans les pages ciblées et les images du document ont été parcourus : aucune cible locale manquante, aucun `alt` vide détecté.
- Les actions CTA existantes mènent toutes au parcours interne de demande de devis; elles n’ont pas été redirigées ou remplacées.
- La révélation est progressive, sans état caché par défaut, et respecte le réglage de mouvement réduit. Le contenu reste consultable sans l’API `IntersectionObserver`.
- `python -m py_compile` passe pour les deux modules éditoriaux. `git diff --check` ne signale pas d’erreur d’espacement.
- **Limite de test :** l’environnement ne disposait pas de navigateur automatisé; le contrôle de rendu est donc structurel/code-level, pas une capture et inspection pixel par pixel sur des viewports réels. La prévisualisation est disponible via le serveur live de l’espace de travail; vérifier visuellement ordinateur et téléphone avant validation finale.

## Éléments restant à valider

1. Faire une revue visuelle sur grand écran et téléphone (notamment largeur des tableaux et ordre des images), puis confirmer les interactions clavier/tactile.
2. Confirmer toutes les caractéristiques contractuelles avec les assureurs pour les offres réelles; le contenu actuel reste volontairement général et ne constitue pas une promesse de couverture.
3. Après votre approbation explicite seulement, passer au lot suivant. Aucun travail sur une autre page n’est engagé dans ce lot.
