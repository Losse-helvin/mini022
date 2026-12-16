# Rapport d’enrichissement éditorial — lot 05

**Périmètre strict :** lignes 22 à 26 de la première feuille de `Arborescence mini site assurance.xlsx`, dans l’ordre : véhicules professionnels, auto/utilitaire, flotte automobile, marchandises transportées, cyberassurance. Les lignes 27 et suivantes ne sont pas concernées.

## Synthèse

Les sources existantes contenaient déjà une base pertinente : repères d’usage pour les véhicules, points de comparaison pour les sous-pages et cadrage du risque cyber. Les ajouts structurent mieux chaque intention, distinguent véhicule/conducteurs/chargement et rendent le contenu cyber plus actionnable autour des dépendances et de la reprise, sans recopier de caractéristiques contractuelles de tiers.

- **Génération :** seules les cinq sorties HTML du lot ont été régénérées.
- **Visuels :** deux photographies éditoriales par page (une photo d’en-tête et une illustration de contenu). Cinq nouvelles photos locales, nommées par sujet, mesurent 1376 × 768 px et pèsent environ 178–265 Kio.
- **SEO :** les titres mesurent 56–64 caractères, les descriptions 125–139 caractères; chaque route a un seul H1 et un canonique cohérent.
- **Interactions :** révélation progressive des sections sur les cinq pages. Les contenus restent visibles si JavaScript ou `IntersectionObserver` n’est pas disponible, et quand `prefers-reduced-motion: reduce` est activé.
- **CTA et parcours :** les CTA existants vers `/contact/devis/` sont conservés; aucun champ véhicule prérempli, routage partenaire ou promesse de comparaison n’a été inventé.

## Analyse et contenu par page

### 1. Assurance des véhicules professionnels — ligne 22
- **URL / HTML :** [`/assurances/vehicules-pro`](../assurances/vehicules-pro/index.html)
- **Intention :** orienter vers la bonne entrée entre un véhicule, un parc et des biens transportés.
- **Lacune observée :** le texte existant présentait déjà les usages et trois FAQ, mais sans progression de qualification ni renvoi direct vers les sous-pages du classeur.
- **Sections :** usage professionnel; trois entrées du besoin; illustration de matériel chargé; cartes vers auto/utilitaire, flotte et marchandises; tableau véhicule/conducteurs/contenu; étapes de comparaison; critères; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/vehicules-pro-mobilite.jpg` (collègues planifiant des déplacements à côté d’une voiture et d’un utilitaire); illustration réutilisée `img/assurances/vehicule-utilitaire.jpg`.
- **SEO :** « Assurance véhicules professionnels : repères | Comparateur Pro » (62 caractères); description 132 caractères; H1 et canonique vérifiés.
- **Maillage / CTA :** liens vers les trois pages produit; CTA existant conservé.
- **À confirmer :** terminologie et usages à demander aux partenaires dans le formulaire de qualification.

### 2. Auto et utilitaire professionnel — ligne 23
- **URL / HTML :** [`/assurances/vehicules-pro/auto-utilitaire`](../assurances/vehicules-pro/auto-utilitaire/index.html)
- **Intention :** préparer l’étude d’un véhicule en précisant ses usages, conducteurs, aménagements et contenu éventuel.
- **Lacune observée :** la source couvrait ces critères en général; elle détaillait moins les cas d’usage et les informations à comparer de façon opérationnelle.
- **Sections :** cadrage du véhicule; éléments à décrire; critères de l’offre; photo de préparation d’un utilitaire; tableau par type d’usage; étapes de comparaison; liens vers catégorie, flotte et transport de marchandises; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/auto-utilitaire-preparation.jpg` (deux collègues sécurisant du matériel dans un utilitaire); illustration `img/assurances/vehicule-utilitaire.jpg`.
- **SEO :** « Assurance auto et utilitaire pro : repères | Comparateur Pro » (60 caractères); description 138 caractères; H1 et canonique vérifiés.
- **Maillage / CTA :** CTA existant conservé; liens contextuels vers les autres besoins véhicule.
- **À confirmer :** usages déclarés, conducteurs autorisés, aménagements et traitement du contenu pour chaque offre réelle.

### 3. Flotte automobile — ligne 24
- **URL / HTML :** [`/assurances/vehicules-pro/flotte-automobile`](../assurances/vehicules-pro/flotte-automobile/index.html)
- **Intention :** entreprise gérant plusieurs véhicules, personnes autorisées, sites et mouvements de parc.
- **Lacune observée :** le socle parlait déjà d’inventaire et d’évolutions, mais ne proposait pas de méthode de gestion du parc ni de comparaison par registre.
- **Sections :** composition du parc; informations à décrire; critères; visuel de gestion d’un parc; tableau véhicules/conducteurs/usages/mouvements; étapes de suivi; liens vers auto, catégorie et marchandises; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/flotte-automobile-gestion.jpg` (collègues vérifiant un parc de véhicules); illustration `img/assurances/vehicule-utilitaire.jpg`.
- **SEO :** « Assurance flotte : parc et conducteurs | Comparateur Pro » (56 caractères); description 138 caractères; H1 et canonique vérifiés.
- **Maillage / CTA :** CTA existant conservé; liens vers auto/utilitaire et transport des biens.
- **À confirmer :** critères de flotte, seuil éventuel, gestion des entrées/sorties et conducteurs pour chaque assureur.

### 4. Marchandises transportées — ligne 25
- **URL / HTML :** [`/assurances/vehicules-pro/marchandises-transportees`](../assurances/vehicules-pro/marchandises-transportees/index.html)
- **Intention :** distinguer transport pour compte propre, pour un client ou par sous-traitant, ainsi que les étapes de prise en charge.
- **Lacune observée :** les risques et responsabilités figuraient déjà dans la source; la progression par étape et le statut des biens demandaient plus de précision.
- **Sections :** rôle transporteur/propriétaire; informations à décrire; critères contractuels; visuel de préparation de colis; tableau du trajet; étapes de dossier; liens vers véhicule et flotte; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/marchandises-transportees-expedition.jpg` (chauffeur et collègue arrimant des colis); illustration réutilisée `img/metiers/logistique-entrepot.jpg`.
- **SEO :** « Assurance marchandises transportées : critères | Comparateur Pro » (64 caractères); description 139 caractères; H1 et canonique vérifiés.
- **Maillage / CTA :** CTA existant conservé; liens de distinction vers auto/utilitaire, flotte et catégorie.
- **À confirmer :** propriété, garde, transporteurs, itinéraires, étapes de manutention, plafonds et règles de responsabilité applicables.

### 5. Cyberassurance — ligne 26
- **URL / HTML :** [`/assurances/cyber`](../assurances/cyber/index.html)
- **Intention :** entreprise dépendant de systèmes et données numériques qui cherche à comprendre les impacts possibles et les conditions d’une éventuelle offre cyber.
- **Lacune observée :** le texte existant identifiait les outils, données et critères, mais restait général sur la préparation avant incident et l’organisation de la reprise.
- **Sections :** dépendances numériques; liste des outils et opérations critiques; photo illustrative d’incident; tableau de scénarios opérationnels; étapes de préparation; critères contractuels; liens vers perte d’exploitation et assurances de l’activité; FAQ (4 questions).
- **Visuels :** nouveau hero `img/assurances/cyber-continuite-activite.jpg` (collègues examinant une reprise d’activité); illustration réutilisée `img/assurances/cyber-activite.jpg`.
- **SEO :** « Cyberassurance professionnelle : repères | Comparateur Pro » (58 caractères); description 125 caractères; H1 et canonique vérifiés.
- **Maillage / CTA :** liens vers perte d’exploitation et page d’orientation activité; CTA existant conservé.
- **À confirmer :** événements déclencheurs, assistance, frais, interruptions et exclusions dans les propositions réelles; une assurance éventuelle ne remplace pas les sauvegardes et mesures de sécurité.

## Références éditoriales consultées

Ces pages ont servi à étudier l’organisation par usages, profils et questions, mais leurs seuils, prix, garanties, chiffres, partenaires et conditions contractuelles n’ont pas été réutilisés dans le contenu du site :

- [Matmut Pro — Véhicules professionnels](https://www.matmut.fr/pro/vehicules/assurance-vehicules-professionnels) et [Flotte de véhicules](https://www.matmut.fr/pro/vehicules/assurance-flotte-vehicules) : comparaison des intentions et liens entre sujets.
- [Allianz — Assurance auto pour professionnel](https://www.allianz.fr/assurance-particulier/vehicules/assurance-auto/vehicule-professionnel.html) : repères de qualification par usage et conducteurs.
- [Indépendant.io — Assurance transport de marchandises](https://independant.io/assurance-transport-marchandises/) : distinction des scénarios de transport et facteurs de comparaison; aucun prix, règle de responsabilité ou garantie n’est repris.
- [Matmut — Cyber-risques](https://www.matmut.fr/pro/assurance-activite/cyber-risques) et [Indépendant.io — Assurance cyber risques](https://independant.io/assurance-cyber-risques/) : organisation par scénarios et phases de réponse; caractéristiques contractuelles et chiffres écartés.

## Contrôles réalisés et réserves

- `python -m py_compile` passe pour les sources éditoriales et le générateur; `node --check comparateurpro/script.js` passe; `git diff --check` est sans erreur.
- Les cinq pages ont un title, une meta description, un canonique cohérent et exactement un H1; les liens relatifs et ressources locales ont été validés. Aucun `alt` vide ni lien local cassé détecté.
- Les destinations CTA existantes sont conservées. Les cinq routes répondent HTTP 200 sur la prévisualisation locale.
- Les nouveaux visuels mesurent tous 1376 × 768 px et pèsent environ 178–265 Kio.
- Les règles responsive existantes restent en place; la révélation progressive suit `prefers-reduced-motion`. Aucun changement de logo, couleurs, polices, header, footer ou URL.
- **Limite de recette :** aucun navigateur automatisé n’est installé dans l’environnement; la vérification responsive est structurelle/code-level et ne remplace pas une revue visuelle sur ordinateur et téléphone.
- **À valider avant publication :** adéquation du formulaire et du tracking avec les besoins de qualification, critères et destinations des partenaires, ainsi que toutes les conditions contractuelles propres aux offres. Les formulaires et campagnes SEA n’ont pas été modifiés.

Le lot s’arrête strictement à la ligne 26. Les lignes suivantes ne sont pas engagées.
