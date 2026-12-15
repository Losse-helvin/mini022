# Architecture fonctionnelle — Comparateur Pro

## 1. Résultat attendu de cette étape

Poser une architecture de navigation et de conversion fondée sur les trois premiers onglets du classeur, sans commencer l’intégration HTML/CSS/JS. La référence est l’onglet « Arborescence » pour l’inventaire et les URL, « Benchmark et recommandations » pour les règles d’intégration, et « Parcours par besoin » pour les entrées et formulaires. L’onglet 4 n’a pas été consulté.

## 2. Inventaire et typologies

L’arborescence recense **111 pages proposées** : **56 P1** et **55 P2**, conformément au total indicatif du benchmark. Les URL internes sont proposées, non définitives. Le niveau complet, la priorité et le type de chaque page figurent dans `urls.csv` et `sitemap.md`.

Les familles et catégories sont :

1. **Accueil** — `/` (orientation, P1).
2. **Assurances à comparer** — `/assurances` (rubrique), déclinée en trois univers :
   - **Assurances de l’activité professionnelle** — `/assurances/activite-professionnelle` : RC pro, multirisque et locaux professionnels, construction, véhicules professionnels, cyberassurance et protection juridique.
   - **Protection sociale** — `/assurances/protection-sociale` : individuelle TNS et collective.
   - **Épargne, retraite et patrimoine** — `/assurances/epargne-retraite` : retraite du dirigeant, PER individuel, patrimoine, épargne salariale et retraite collective.
3. **Votre métier** — `/metiers` : secteurs et pages métier ; inventaire complet dans le sitemap.
4. **Votre entreprise** — `/entreprises` : micro-entrepreneurs/freelances, création, TPE/PME, ETI/grandes entreprises.
5. **Votre besoin** — `/besoins` : changement, renouvellement, après résiliation, multi-établissements.
6. **Conseils et ressources** — `/conseils` : assurances obligatoires, prix, RC pro ou multirisque, prévention, FAQ, glossaire.
7. **Devis et mise en relation** — `/contact` : demander des devis, être rappelé, diagnostic.
8. **Aide et contact** — `/assistance` : suivi de demande, interlocuteur sinistre, attestations/contrats, contact.
9. **À propos et informations légales** — `/informations` : présentation, fonctionnement, transparence partenaires, mentions légales, confidentialité, cookies, réclamations/médiation, accessibilité.

### Rôles de pages

- **Navigation/orientation** : accueil, pages rubriques, univers, secteurs/profils et `/besoins`. Leur rôle est d’orienter et de mailler vers les pages produit ou parcours pertinents, sans ajouter d’étapes inutiles.
- **Contenu et information** : guides, pages conseils, FAQ/glossaire et informations de service/juridiques. Les pages légales demeurent à compléter/valider par les personnes responsables ; aucun contenu juridique n’est présumé validé.
- **Conversion/mise en relation** : pages « Page catégorie / LP de lead », « Page offre / LP de lead », pages d’intention et les routes `/contact/devis`, `/contact/rappel`, `/contact/diagnostic-assurances`. La conversion signifie collecte et transmission d’une demande qualifiée à des assureurs partenaires, pas vente ni souscription par Comparateur Pro.
- **Services après-demande** : pages sous `/assistance`, à distinguer de la génération de lead ; capacité réelle et accès à valider.

## 3. Priorisation

- **P1 — lancement (56 pages selon l’onglet Benchmark)** : pages socle d’orientation, principales familles produit, intentions prioritaires, principales entrées métier/entreprise, parcours de devis et informations essentielles. La priorité P1 de chaque entrée est détaillée dans `urls.csv`.
- **P2 — enrichissement (55 pages selon l’onglet Benchmark)** : extensions d’offres, métiers, besoins, ressources et services à prioriser selon demande SEA, acceptation partenaire et rentabilité des leads.
- Ces priorités sont indicatives : le benchmark précise qu’elles sont à confirmer selon offres partenaires et performances.

## 4. Destinations LP SEA / stratégie de redirection

Les quatre destinations explicites de la colonne « URL LP SEA existante » sont :

| Page/entrée interne proposée | Destination SEA telle que fournie | Règle d’intégration issue du classeur |
|---|---|---|
| Protection sociale individuelle TNS / guide Loi Madelin | `https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | Réutiliser la LP existante pour la demande qualifiée ; conserver URL et paramètres. La page produit/guide et l’adéquation de la LP restent à valider. |
| Protection sociale collective | `https://www.comparateurpro.fr/protection-sociale-collective/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | Réutiliser la LP pour la demande qualifiée ; conserver URL et paramètres. Contenu/parcours à valider. |
| Consultant (Services, conseil et numérique) | `https://www.comparateurpro.fr/assurance-consultant-societe-conseil-v2/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | Réutiliser la LP SEA associée à la page consultant ; conserver URL et paramètres. |
| Agriculture | `https://www.comparateurpro.fr/assurance/agriculteur?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories` | Réutiliser la LP SEA associée à Agriculture ; conserver URL et paramètres. |

**Aucune redirection HTTP n’est confirmée.** Le fichier recommande de réutiliser les LP et de les relier aux univers/offres ; il ne fournit ni ancienne URL à retirer ni mapping de redirection technique. À ce stade, traiter ces associations comme des destinations de CTA/liens vers les LP, et non comme des redirections automatiques. Ne pas changer les URL LP SEA, leurs paramètres, leurs formulaires ou leur mesure de conversion.

**Point de cohérence à valider :** l’onglet Benchmark parle de quatre LP fournies et cite « IARD conseil », tandis que les quatre URL effectives de la colonne J sont associées dans l’arborescence à TNS, collective, consultant et agriculture. Ne pas renommer ou réaffecter la LP Consultant à « IARD conseil » sans arbitrage métier/SEA.

Pour les autres pages dont le statut est « LP à identifier » ou « LP associée – à valider », le benchmark recommande une LP seulement si elle correspond à l’intention ; sinon, créer une page d’orientation vers une LP pertinente. Ne pas inventer de cible, d’offre ou de destination. Les recommandations de pages « locaux » et d’autres parcours mutualisés restent conditionnées à la disponibilité réelle des offres/LP et aux critères partenaires.

## 5. Parcours utilisateurs et formulaires

### Entrées par besoin (onglet 3)

| Intention/raccourci | Destination de l’arborescence | Qualification indiquée |
|---|---|---|
| Assurer mon entreprise | `/assurances/activite-professionnelle` | Risque et métier ; demander des devis. |
| Assurer mes locaux | `/assurances/multirisque-pro/locaux-professionnels` | Type de local, propriétaire/locataire, activité ; préremplir le type si la page ciblée le permet. |
| Couvrir ma responsabilité | `/assurances/rc-pro` | Activité, nature du risque, garanties recherchées. |
| Protéger mes salariés | `/assurances/sante-prevoyance/protection-sociale-collective` puis LP SEA collective | Effectif, besoins santé/prévoyance, échéance. |
| Me protéger en tant que dirigeant | `/assurances/sante-prevoyance` puis LP SEA TNS | Statut, santé/prévoyance ; distinguer le PER. |
| Préparer ma retraite | `/assurances/epargne-retraite/per-individuel` | Orienter vers LP PER si disponible ; rendez-vous demandé. |
| Changer / renouveler / après résiliation | Pages correspondantes sous `/besoins/` | Contrat, motif, échéance et besoin ; après résiliation P2 et appétence partenaire à vérifier. |
| Créer mon entreprise | `/entreprises/creation-entreprise` | Statut, activité, date de création, locaux et besoins. |
| Comparer les tarifs | `/conseils/prix-assurance-pro` | Orientation vers demandes de devis ; aucune promesse de prix instantané. |
| Plusieurs établissements | `/besoins/assurance-multi-etablissements` | Nombre/type de sites et risques. |

Les raccourcis sont des liens vers les pages existantes, pas des pages supplémentaires : une URL canonique par produit et maillage depuis les pages métier/profil.

### Parcours de diagnostic (P1, mutualisé)

Route proposée : `/contact/diagnostic-assurances`. Le classeur définit les étapes suivantes :

1. Activité.
2. Taille de l’entreprise et statut.
3. Locaux et besoins.
4. Coordonnées et information sur la transmission.
5. Confirmation.

Préremplir uniquement les informations explicitement apportées par le parcours/page source ; ne pas présélectionner les besoins complémentaires. Les demandes complémentaires doivent rester distinctes, pertinentes, présentées avec l’information correspondante et recueillies selon l’accord requis. Le formulaire devra qualifier puis router selon les critères d’acceptation des partenaires.

### Autres conversions

- `/contact/devis` : CTA « Demander des devis » ; formulaire et routage à identifier.
- `/contact/rappel` : CTA « Être rappelé » ; parcours/formulaire ou LP existante à identifier.
- Pages produit/LP : conserver le formulaire et le suivi de conversion existants lorsqu’une LP SEA est réutilisée.
- Pages de locaux : parcours mutualisable avec type de local prérempli uniquement si la LP et le routage partenaire le permettent ; types cités : local commercial, entrepôt, usine/locaux industriels, bureaux. PNO professionnel est une autre intention listée, mais à confirmer auprès des partenaires.

Aucun formulaire ne doit prétendre donner une offre immédiatement ni assurer une souscription directe. Le rôle du site est d’orienter, qualifier une demande et la transmettre à des assureurs partenaires.

## 6. Maillage et règles de canonicalisation

- Un menu principal : **Assurances à comparer**, **Votre métier**, **Votre entreprise**, **Votre besoin**, **Conseils** (recommandation du benchmark). CTA principal : **Demander des devis**.
- Les rubriques conduisent aux univers/secteurs/besoins ; les pages de détails conduisent à la page offre canonique et/ou à une LP existante pertinente. Accès direct aux LP depuis le méga-menu et les raccourcis lorsque l’intention correspond.
- Les pages « À propos », assistance, contact et informations légales sont accessibles depuis le pied de page et les liens de réassurance/formulaires selon leur rôle.
- Pas de doublon par intention ou par raccourci. Prévoir une URL canonique par produit, éviter le contenu dupliqué, décider au cas par cas de l’indexabilité d’une LP.
- Si un changement d’URL est décidé ultérieurement : établir le mapping ancien/nouveau, préserver les paramètres de campagne et valider campagnes, redirections, formulaires et conversions avant publication. Aucun changement n’est acté ici.
- Ne jamais injecter des valeurs par défaut dans LTM/UTM. Les paramètres éventuellement utilisés viennent seulement de l’URL réellement reçue. Les URL LP fournies sont reproduites à l’identique.

## 7. Points restant à valider avant développement

1. Valider toutes les URL internes proposées et leur statut SEO/SEA ; vérifier qu’elles ne remplacent aucune destination de campagne existante.
2. Confirmer les quatre LP, leur nommage, leur disponibilité, l’intention couverte, leur formulaire, leurs critères partenaires et leur indexabilité. Résoudre le décalage « IARD conseil » / Consultant.
3. Identifier les LP cibles des pages « LP à identifier » et confirmer quelle page d’orientation est nécessaire.
4. Valider les offres partenaires disponibles, les critères de routage et d’acceptation, particulièrement pour les locaux (dont PNO), ainsi que les secteurs P2.
5. Définir les parcours opérationnels `/contact/devis` et `/contact/rappel`, la transmission, les confirmations et la mesure des leads acceptés/facturables.
6. Valider juridiquement les contenus transparence/partenaires, rôle exact de Comparateur Pro, mentions, confidentialité, consentement/cookies, réclamations/médiation, et textes fiscaux/juridiques.
7. Confirmer les capacités réelles des services d’assistance (suivi, sinistre, attestations/contrats) avant de les présenter comme fonctions disponibles.

## 8. Contrôle réalisé

- Lecture limitée aux onglets 1 à 3 : Arborescence, Benchmark et recommandations, Parcours par besoin.
- Inventaire complet et exact des URL proposées, types, priorités, CTAs, statuts d’association LP et contrôles SEA/SEO exporté dans `urls.csv`.
- Aucune page créée en doublon et aucune URL LP SEA retouchée. Aucun développement HTML/CSS/JS entrepris à cette étape.
