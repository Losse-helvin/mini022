"""Tailored P2 trade and profession pages, built from the first three workbook tabs."""


def _trade(title, description, focus, context, details, checks, faq, image, alt, layout="trade", extra_sections=None):
    return {
        "layout": layout, "image": image, "alt": alt, "title": title, "description": description,
        "sections": [
            {"type": "copy", "title": "Décrire l’activité telle qu’elle est exercée", "lead": focus, "paragraphs": context},
            *(extra_sections or []),
            {"type": "list", "title": "Les particularités à préciser", "items": details},
            {"type": "criteria", "title": "Points à faire confirmer", "items": checks,
             "note": "Les risques et garanties évoqués sont des sujets à examiner, pas la confirmation qu’une offre ou une couverture est disponible."},
            {"type": "faq", "title": "Questions fréquentes", "items": faq},
        ],
    }


P2_TRADE_DETAILS = {
    "/metiers/btp/plombier": _trade(
        "Assurance plombier-chauffagiste : interventions et responsabilités | Comparateur Pro",
        "Plombier ou chauffagiste : décrivez les travaux réalisés, les lieux d’intervention, les équipements et les responsabilités à examiner.",
        "Dépannage, installation, rénovation et entretien ne mobilisent pas toujours les mêmes procédés ni les mêmes responsabilités. Une recherche d’assurance commence par le détail des travaux réellement exécutés et des matériaux ou équipements concernés.",
        ["Précisez les interventions chez des particuliers ou des professionnels, les chantiers, les dépannages urgents et les éventuelles activités de chauffage ou de climatisation. Ne supposez pas qu’un intitulé métier couvre tous les procédés.", "Les obligations liées aux ouvrages et aux travaux doivent être vérifiées selon la mission, les textes et le contrat en vigueur."],
        ["Types de travaux, procédés employés et bâtiments concernés.", "Dépannage, installation, entretien ou rénovation, selon les prestations.", "Équipe, sous-traitance, véhicules, outillage et matériaux transportés.", "Rôle sur le chantier, réception des travaux et documents remis au client."],
        ["Activités déclarées et correspondance avec les travaux réellement réalisés.", "Responsabilités, périodes, ouvrages et conditions visées par le contrat.", "Franchises, exclusions et justificatifs demandés par l’assureur.", "Obligations professionnelles applicables au chantier, à vérifier séparément."],
        [("Les mêmes conditions couvrent-elles dépannage et installation ?", "Les activités doivent être décrites et confirmées par l’assureur; certaines opérations peuvent relever de conditions différentes."), ("Une assurance décennale est-elle nécessaire pour chaque intervention ?", "Cela dépend des travaux et des responsabilités applicables. Faites vérifier votre situation au regard des textes en vigueur."), ("Faut-il déclarer une nouvelle activité ?", "Vérifiez les règles du contrat et demandez confirmation avant d’ajouter des travaux ou procédés différents." )],
        "metiers/batiment-artisan.jpg", "Un professionnel du bâtiment prépare son matériel pour une intervention."),
    "/metiers/btp/electricien": _trade(
        "Assurance électricien : travaux, chantiers et activités déclarées | Comparateur Pro",
        "Électricien installateur ou dépanneur : repérez les éléments à déclarer et vérifiez les responsabilités et conditions des contrats.",
        "Les installations neuves, rénovations, dépannages et interventions sur des équipements spécifiques peuvent correspondre à des activités différentes. La précision des prestations aide à vérifier si une proposition correspond au travail réellement réalisé.",
        ["Décrivez les lieux d’intervention, les types d’installations, les travaux exécutés et les éventuelles opérations de maintenance. Les normes applicables au chantier et les responsabilités assumées doivent être vérifiées auprès des interlocuteurs compétents.", "La page aide à préparer une demande; elle ne confirme pas les obligations ni l’acceptation d’un dossier."],
        ["Nature des installations, travaux et dépannages pratiqués.", "Bâtiments, clients, chantiers et éventuelles interventions en sous-traitance.", "Outillage, équipements de mesure, véhicule et matériel confié.", "Évolutions vers des activités particulières ou technologies nouvelles."],
        ["Activités, procédés et limites inscrits aux documents d’assurance.", "Conditions applicables aux dommages pendant et après intervention.", "Exclusions, franchises, plafonds et période de garantie.", "Obligations professionnelles, qualifications ou normes, à vérifier selon les travaux."],
        [("L’installation et la maintenance sont-elles traitées pareil ?", "Le contrat et les activités déclarées déterminent le périmètre; demandez une confirmation pour chaque type de prestation."), ("Les travaux sur installations photovoltaïques sont-ils couverts ?", "Ne le présumez pas. Vérifiez que cette activité et les procédés sont explicitement pris en compte."), ("Le matériel des clients est-il concerné ?", "Les biens confiés peuvent être soumis à des conditions spécifiques. Lisez les exclusions et demandez une réponse écrite." )],
        "metiers/batiment-artisan.jpg", "Un électricien prépare une intervention dans un atelier professionnel."),
    "/metiers/btp/macon": _trade(
        "Assurance maçon : ouvrages, techniques et critères de contrat | Comparateur Pro",
        "Maçon ou entreprise de maçonnerie : préparez une description précise des ouvrages, procédés et responsabilités de chantier.",
        "Fondations, gros œuvre, rénovation et petits travaux décrivent des opérations diverses. Le rôle sur l’ouvrage, les techniques utilisées et la coordination avec les autres entreprises orientent les questions à poser à l’assureur.",
        ["Distinguez les travaux réalisés directement de ceux sous-traités, les méthodes employées et les types de bâtiments concernés. Les obligations relatives aux ouvrages doivent être vérifiées selon les textes applicables.", "Une proposition doit être lue avec ses activités déclarées, sa période de validité et les conditions qui s’appliquent au chantier concerné."],
        ["Travaux de gros œuvre, rénovation, fondations ou maçonnerie extérieure.", "Procédés, matériaux, bâtiments et rôle de l’entreprise sur l’opération.", "Sous-traitance, effectifs, engins, outillage et approvisionnement.", "Attestations demandées par les clients et correspondance avec les marchés."],
        ["Activités et procédés réellement déclarés.", "Ouvrages, responsabilités, dates et limites indiqués dans les documents.", "Exclusions, franchises et conditions de déclaration d’un chantier.", "Obligations attachées à l’ouvrage, à faire vérifier par un professionnel compétent."],
        [("Une assurance générale couvre-t-elle toutes les techniques ?", "Non, les activités et procédés concernés doivent correspondre aux déclarations et aux conditions du contrat."), ("Les travaux de rénovation ont-ils des règles particulières ?", "La réponse dépend de la nature des travaux et responsabilités. Vérifiez les obligations applicables au cas précis."), ("Que contrôler sur une attestation ?", "Vérifiez les activités, la période, l’identité et les informations demandées pour le chantier auprès de l’assureur." )],
        "metiers/batiment-artisan.jpg", "Des maçons consultent un plan avant une opération de construction."),
    "/metiers/btp/peintre": _trade(
        "Assurance peintre en bâtiment : activités et dommages à examiner | Comparateur Pro",
        "Peinture intérieure, extérieure ou finitions : précisez les chantiers, procédés et biens concernés pour étudier les conditions d’assurance.",
        "Les travaux de peinture peuvent varier par les supports, la hauteur, les produits utilisés et la coactivité sur le chantier. La recherche doit refléter les prestations réelles, plutôt qu’un intitulé générique.",
        ["Mentionnez les travaux préparatoires, finitions, revêtements ou interventions annexes effectivement proposés. Les chantiers chez des clients, l’usage d’échafaudages et la présence d’autres entreprises peuvent modifier les situations à examiner.", "Les obligations en construction et le périmètre des garanties dépendent des travaux concernés et doivent être confirmés."],
        ["Peinture intérieure ou extérieure, revêtements et préparation des supports.", "Types de bâtiments, hauteur, accès et organisation du chantier.", "Produits, outils, échafaudages, véhicules et matériaux transportés.", "Prestations annexes et recours éventuel à des sous-traitants."],
        ["Activités couvertes et procédés précisément déclarés.", "Dommages aux biens confiés ou aux supports, si prévus au contrat.", "Exclusions, franchises, plafonds et règles de sécurité.", "Obligations liées aux travaux concernés, à vérifier selon le chantier."],
        [("Les travaux de façade et d’intérieur sont-ils couverts ensemble ?", "Vérifiez que les deux types d’intervention sont déclarés et acceptés par l’assureur."), ("Les dommages causés par un produit sont-ils inclus ?", "Le contrat définit les événements, exclusions et limites applicables; lisez ses clauses avant de vous engager."), ("Une attestation suffit-elle pour répondre à un marché ?", "Les exigences du marché et les activités mentionnées sur l’attestation doivent correspondre; faites confirmer les points nécessaires." )],
        "metiers/artisan-atelier.jpg", "Une artisane prépare ses outils avant une intervention de finition."),
    "/metiers/commerces/boulangerie": _trade(
        "Assurance boulangerie-pâtisserie : fournil, boutique et équipements | Comparateur Pro",
        "Boulanger ou pâtissier : identifiez les espaces, équipements, produits et activités de vente à préciser dans une demande d’assurance.",
        "Une boulangerie peut réunir fournil, espace de vente, réserves, équipements thermiques et produits périssables. Les risques et biens à examiner dépendent des fabrications, horaires et services réellement proposés.",
        ["Décrivez les installations, les stocks, la vente sur place ou à emporter et les éventuelles livraisons. Le local, les machines et la responsabilité envers la clientèle doivent être étudiés selon le contrat proposé.", "Les obligations d’hygiène et de sécurité ne sont pas des garanties d’assurance; elles doivent être vérifiées auprès des autorités compétentes."],
        ["Fournil, boutique, réserve et équipements de cuisson ou de froid.", "Production, vente, consommation sur place et livraison éventuelle.", "Stocks de matières premières, produits finis et biens confiés.", "Horaires, effectif, entretien et mesures de prévention utilisées."],
        ["Locaux, aménagements, machines et marchandises effectivement déclarés.", "Conditions relatives à l’entretien, aux installations et à la prévention incendie.", "Responsabilités liées à l’accueil et aux produits, selon le contrat.", "Franchises, exclusions, plafonds et modalités d’indemnisation."],
        [("Les équipements de cuisson sont-ils automatiquement couverts ?", "Vérifiez leur déclaration, leur valeur et les événements couverts dans le contrat."), ("La livraison fait-elle partie de l’activité déclarée ?", "Décrivez cette activité et confirmez avec l’assureur les conditions applicables au transport."), ("Les pertes de produits après une panne sont-elles indemnisées ?", "Cela dépend des garanties, événements déclencheurs et exclusions; consultez les documents contractuels." )],
        "metiers/commerce-boulangerie.jpg", "Une équipe organise la préparation et la vente dans une boulangerie."),
    "/metiers/commerces/commerce-alimentaire": _trade(
        "Assurance commerce alimentaire : stocks, froid et accueil client | Comparateur Pro",
        "Commerce alimentaire : préparez l’étude des locaux, stocks, équipements de froid, vente et conditions d’accueil du public.",
        "Épicerie, commerce spécialisé ou magasin alimentaire : les denrées, équipements frigorifiques, réserves et modalités de vente structurent les questions d’assurance. La couverture des pertes dépend toujours des événements stipulés au contrat.",
        ["Décrivez les produits vendus, leur conservation, les volumes stockés et la présence de livraison ou de dégustation. Les risques liés à la chaîne du froid ou à la sécurité alimentaire doivent être analysés avec les parties compétentes.", "Ne déduisez pas une garantie d’un intitulé : demandez les conditions applicables aux biens et événements de votre activité."],
        ["Nature et volume des denrées, stockage et conservation.", "Vitrines réfrigérées, chambres froides, caisses et équipements.", "Vente au détail, livraison, dégustation ou consommation sur place.", "Accueil du public, horaires, approvisionnement et mesures de prévention."],
        ["Équipements et marchandises déclarés, avec valeurs et lieux concernés.", "Événements couverts en cas de panne ou de dommage aux stocks.", "Conditions de maintenance, surveillance et réaction à un incident.", "Responsabilités, exclusions, plafonds et franchises."],
        [("Une panne de froid est-elle toujours indemnisée ?", "Vérifiez l’événement déclencheur, les obligations de surveillance et les limites du contrat."), ("Les stocks sont-ils couverts pendant le transport ?", "Le transport peut relever de conditions ou d’une assurance distinctes; demandez une confirmation écrite."), ("Un espace de dégustation change-t-il l’étude ?", "Décrivez les usages et l’accueil du public afin que l’assureur étudie le périmètre réel." )],
        "metiers/commerce-boulangerie.jpg", "Une commerçante organise des produits et marchandises dans son espace de vente."),
    "/metiers/commerce-de-gros": _trade(
        "Assurance commerce de gros : stocks, entrepôts et transport | Comparateur Pro",
        "Grossiste, importateur ou distributeur : documentez marchandises, entrepôts, flux et responsabilités envers clients et fournisseurs.",
        "Le commerce de gros peut combiner stockage, préparation, livraison et relations avec plusieurs fournisseurs. Les biens peuvent appartenir à l’entreprise ou être confiés, et les risques évoluent entre entrepôt et transport.",
        ["Précisez les familles de marchandises, les volumes, l’origine des biens et le rôle de l’entreprise dans les opérations logistiques. Décrivez les flux et les lieux où les biens sont entreposés ou manipulés.", "Les responsabilités contractuelles et limites d’indemnisation en transport peuvent dépendre des textes et engagements applicables; faites vérifier les clauses concernées."],
        ["Activités d’achat, importation, stockage, préparation et livraison.", "Nature, valeur, propriété et saisonnalité des stocks.", "Entrepôts, sous-traitants, transporteurs et opérations de manutention.", "Conditions de vente, retours, biens confiés et réclamations après livraison."],
        ["Biens, valeurs et sites déclarés à l’assureur.", "Périmètre entre stockage, manutention et transport des marchandises.", "Responsabilités contractuelles, plafonds et exclusions.", "Mesures de sécurité, inventaires, franchises et procédure de déclaration."],
        [("L’assurance d’un entrepôt couvre-t-elle les marchandises des clients ?", "Pas automatiquement. Distinguez les biens propres et confiés et faites préciser les conditions."), ("Une multirisque couvre-t-elle les marchandises transportées ?", "Le transport peut nécessiter une garantie spécifique. Vérifiez les trajets, biens et limites écrits."), ("Les responsabilités après livraison sont-elles comprises ?", "Le périmètre dépend du contrat et des engagements de vente; vérifiez les exclusions et plafonds." )],
        "metiers/logistique-entrepot.jpg", "Des professionnels préparent des marchandises dans un entrepôt."),
    "/metiers/hotellerie-restauration/restaurant": _trade(
        "Assurance restaurant : cuisine, salle, équipe et services | Comparateur Pro",
        "Restaurant traditionnel, rapide ou avec livraison : décrivez les locaux, équipements, clientèle et services avant de comparer des contrats.",
        "Un restaurant rassemble cuisine, salle, réserves et équipements; l’activité peut aussi inclure terrasse, vente à emporter ou livraison. Les besoins dépendent des opérations réellement menées et des conditions des contrats.",
        ["Les installations, stocks alimentaires, horaires, accueil du public et effectifs doivent être décrits. Une interruption de service ou un dommage aux équipements relève de garanties précises et n’est pas automatiquement couvert.", "Les règles d’hygiène, de sécurité et de restauration sont à vérifier auprès des autorités compétentes; elles ne sont pas déterminées par l’assurance."],
        ["Cuisine, salle, terrasse, réserve et installations techniques.", "Repas sur place, vente à emporter, livraison ou activité événementielle.", "Équipements, stocks, effectif et périodes de fermeture.", "Organisation des clients, fournisseurs, prestataires et prévention."],
        ["Locaux et équipements déclarés, y compris les usages saisonniers.", "Conditions applicables aux marchandises et aux appareils de cuisson ou de froid.", "Responsabilités liées à l’accueil et aux prestations, selon le contrat.", "Franchises, exclusions, plafonds et déclenchement d’une éventuelle perte d’exploitation."],
        [("La livraison est-elle couverte avec le restaurant ?", "Vérifiez la déclaration des livraisons, les conducteurs, véhicules et responsabilités concernés."), ("La terrasse est-elle comprise dans le local assuré ?", "Demandez une confirmation sur les espaces extérieurs et biens qui y sont installés."), ("Une fermeture temporaire doit-elle être signalée ?", "Les obligations de prévention ou d’inoccupation peuvent varier. Consultez le contrat et informez l’assureur si nécessaire." )],
        "metiers/hotellerie-restauration.jpg", "Une équipe prépare le service dans la cuisine d’un restaurant."),
    "/metiers/hotellerie-restauration/hotel": _trade(
        "Assurance hôtel : hébergement, espaces communs et services | Comparateur Pro",
        "Hôtel ou hébergement professionnel : précisez les chambres, espaces communs, services et équipements à prendre en compte.",
        "Un établissement hôtelier associe hébergement, parties communes et parfois restauration, séminaires ou espaces de bien-être. L’usage des bâtiments, la saisonnalité et les services annexes doivent être décrits pour une étude cohérente.",
        ["Distinguez les biens appartenant à l’établissement de ceux confiés par les clients et identifiez les zones ouvertes au public. Les responsabilités et garanties dépendent de la configuration réelle et des stipulations contractuelles.", "Les obligations liées à la sécurité des établissements accueillant du public doivent être vérifiées auprès des autorités ou professionnels compétents."],
        ["Chambres, espaces communs, cuisines, salles ou dépendances présentes.", "Services proposés : petit-déjeuner, restauration, événementiel ou autres activités.", "Équipements, mobilier, linge et biens confiés par la clientèle.", "Occupation saisonnière, effectif, sous-traitants et entretien du site."],
        ["Bâtiments, dépendances et activités mentionnés aux documents.", "Responsabilités liées à l’accueil et aux biens confiés, selon les clauses.", "Exigences de sécurité, maintenance et prévention indiquées par l’assureur.", "Périodes de fermeture, exclusions, limites et modalités de déclaration."],
        [("Les biens des clients sont-ils couverts ?", "Le traitement des biens confiés dépend des clauses et limites du contrat. Faites préciser le périmètre."), ("Un espace de restauration doit-il être déclaré séparément ?", "Décrivez tous les services et zones exploités pour que l’assureur confirme les activités prises en compte."), ("Une fermeture saisonnière change-t-elle les conditions ?", "Les obligations peuvent varier pendant une inoccupation. Vérifiez les clauses et mesures à respecter." )],
        "metiers/hotel-accueil.jpg", "Une responsable d’hôtel et une collègue préparent une chambre pour les clients."),
    "/metiers/artisanat": _trade(
        "Assurance artisan : atelier, outils et interventions | Comparateur Pro",
        "Artisan ou artisan d’art : identifiez les activités, outils, matières, locaux et ventes concernés avant d’étudier des offres.",
        "Les métiers artisanaux vont de la fabrication en atelier aux interventions chez les clients, parfois avec vente ou livraison. Les responsabilités et biens à examiner dépendent du métier, des procédés et des modalités d’exercice.",
        ["Décrivez les étapes de fabrication, la nature des matières, les équipements utilisés et la destination des produits. Distinguez les pièces appartenant à l’entreprise des objets confiés pour réparation ou transformation.", "Les obligations peuvent varier selon le métier et les produits; vérifiez-les auprès des organismes professionnels et autorités compétents."],
        ["Fabrication, réparation, restauration, vente ou intervention sur site.", "Atelier, outils, machines, matières premières et produits finis.", "Biens confiés, expédition, démonstrations ou accueil de clientèle.", "Activités complémentaires, salariés et évolution de la production."],
        ["Activités et procédés déclarés, y compris les travaux annexes.", "Biens propres, biens confiés et limites applicables.", "Conditions de sécurité, entretien, franchises et exclusions.", "Responsabilités envers clients, fournisseurs et visiteurs."],
        [("Les objets confiés pour réparation sont-ils inclus ?", "Ils peuvent relever de conditions particulières. Décrivez les biens confiés et demandez confirmation à l’assureur."), ("Un atelier et une vente en boutique sont-ils évalués pareil ?", "Les usages et biens diffèrent; déclarez chaque activité effectivement exercée."), ("Que faire si l’activité change ?", "Vérifiez les obligations de mise à jour et informez l’assureur avant d’ajouter un procédé ou service." )],
        "metiers/artisan-atelier.jpg", "Une artisane travaille une pièce dans son atelier professionnel."),
    "/metiers/artisanat/coiffure-esthetique": _trade(
        "Assurance salon de coiffure et esthétique : local, matériel, clientèle | Comparateur Pro",
        "Salon de coiffure ou d’esthétique : examinez le local, les appareils, les prestations et l’accueil de la clientèle.",
        "Un salon peut proposer coiffure, soins esthétiques ou prestations annexes, avec des appareils et produits spécifiques. Le périmètre d’assurance doit correspondre aux services réellement proposés et aux conditions de leur réalisation.",
        ["Précisez les équipements, les produits utilisés, les espaces de réception et les éventuelles prestations à domicile. Les règles professionnelles et sanitaires liées à chaque pratique sont à vérifier auprès des autorités compétentes.", "La responsabilité envers la clientèle et la protection du matériel sont deux sujets distincts à vérifier dans les documents contractuels."],
        ["Prestations de coiffure, soins, vente de produits et services complémentaires.", "Appareils, mobilier, produits, réserves et aménagements du local.", "Accueil du public, rendez-vous à domicile ou interventions extérieures.", "Qualifications, équipe et pratiques nouvelles à signaler si requises."],
        ["Liste des prestations et appareils déclarés.", "Responsabilités et exclusions liées aux soins ou produits utilisés.", "Protection du local, du mobilier et du matériel.", "Conditions de déclaration et franchises propres à chaque garantie."],
        [("Les soins esthétiques sont-ils inclus avec la coiffure ?", "Seules les activités déclarées et acceptées sont couvertes. Faites confirmer chaque prestation et appareil utilisé."), ("Les rendez-vous à domicile sont-ils pris en compte ?", "Vérifiez les lieux et modalités d’intervention ainsi que le matériel transporté."), ("Le contrat couvre-t-il les produits vendus ?", "Les stocks et responsabilités liés à la vente doivent être vérifiés dans l’offre." )],
        "metiers/salon-coiffure-esthetique.jpg", "Une coiffeuse réalise une prestation dans un salon professionnel."),
    "/metiers/services-conseil/freelance-informatique": _trade(
        "Assurance freelance informatique : missions, données et livrables | Comparateur Pro",
        "Développeur, consultant ou technicien informatique indépendant : décrivez vos missions, systèmes et responsabilités contractuelles.",
        "Le freelance informatique peut développer des logiciels, conseiller, maintenir des systèmes ou intervenir sur site. Les responsabilités et risques varient selon l’accès aux données, les livrables et le rôle dans les projets clients.",
        ["Précisez le type de prestations, la sous-traitance, les environnements techniques et les niveaux d’accès accordés. La cyberprotection de l’entreprise et la responsabilité professionnelle sont des sujets différents; un contrat n’inclut pas nécessairement l’ensemble.", "Les clauses de responsabilité des contrats clients doivent être rapprochées des garanties et limites écrites de l’offre."],
        ["Développement, conseil, intégration, maintenance ou support réellement fourni.", "Données traitées, accès aux systèmes et hébergement éventuel.", "Livrables, engagements de service, secteurs clients et sous-traitants.", "Interventions sur site, équipements confiés et travail à distance."],
        ["Activités informatiques et obligations déclarées.", "Dommages et réclamations visés, exclusions et limites.", "Conditions liées aux incidents cyber ou aux données, si proposées.", "Territoire, sous-traitance, période de garantie et procédure de déclaration."],
        [("Une RC professionnelle couvre-t-elle un incident cyber ?", "Pas nécessairement. Vérifiez les garanties dédiées et les conditions relatives aux incidents numériques."), ("Les missions de développement et de conseil sont-elles identiques ?", "Les activités et responsabilités diffèrent. Décrivez précisément vos livrables et votre rôle."), ("Un client peut-il demander un niveau de garantie particulier ?", "Examinez ses exigences et comparez-les aux limites et conditions documentées par l’assureur." )],
        "metiers/freelance-informatique.jpg", "Un développeur indépendant travaille sur un ordinateur portable à son bureau."),
    "/metiers/services-conseil/agence-communication": _trade(
        "Assurance agence de communication : création, conseil et campagnes | Comparateur Pro",
        "Agence de communication : précisez stratégie, créations, campagnes, achats médias et prestations réellement réalisées.",
        "Une agence peut combiner conseil, création de contenus, production, événementiel ou gestion de campagnes. Les responsabilités dépendent des livrables, validations client, droits d’utilisation et sous-traitants impliqués.",
        ["Distinguez les prestations de conseil des activités de production ou d’achat d’espace. Les obligations relatives aux contenus, droits et contrats clients doivent être examinées par les professionnels concernés.", "Un intitulé « agence de communication » ne suffit pas à décrire le risque : fournissez un aperçu représentatif des missions et engagements."],
        ["Conseil stratégique, création, production, événementiel ou gestion de campagnes.", "Livrables, validation, calendrier et engagements envers les clients.", "Droits sur les images, contenus, marques et supports utilisés.", "Sous-traitants, achats médias, déplacements et organisation de l’équipe."],
        ["Prestations et activités déclarées au contrat.", "Réclamations, erreurs ou dommages visés et exclusions.", "Responsabilités contractuelles, plafonds et franchises.", "Conditions relatives aux droits, données et prestations sous-traitées."],
        [("Les prestations numériques et événementielles sont-elles couvertes ?", "Vérifiez que chaque activité est déclarée et que les conditions traitent les risques concernés."), ("Les litiges de droits d’auteur sont-ils pris en charge ?", "Ne le présumez pas. Consultez les exclusions et les clauses spécifiques de la proposition."), ("Faut-il déclarer les achats média réalisés pour les clients ?", "Décrivez les rôles et flux financiers impliqués et demandez à l’assureur de confirmer les activités couvertes." )],
        "metiers/agence-communication.jpg", "Deux professionnels de la communication examinent des maquettes et un projet visuel."),
    "/metiers/sante-professions-liberales/professionnels-sante": _trade(
        "Assurance des professionnels de santé | Comparateur Pro",
        "Professionnels de santé : repères pour décrire vos actes, lieux d’exercice, équipements et obligations à vérifier.",
        "Les métiers de santé recouvrent des actes et modes d’exercice très différents. Le statut, les lieux, les patients accueillis et les éventuelles activités complémentaires orientent les garanties et responsabilités à examiner.",
        ["Vérifiez les obligations applicables auprès des textes et organismes professionnels compétents. Une activité libérale, salariée ou mixte peut impliquer des cadres différents.", "Évitez de transmettre des données de santé inutiles dans une demande d’information. Les contrats et conditions doivent être examinés avec l’assureur et les conseils appropriés."],
        ["Profession, spécialité, statut et actes réalisés.", "Cabinet, établissement, interventions extérieures ou exercice mixte.", "Équipements, équipe, remplacements et activités annexes.", "Obligations professionnelles, contrats existants et exigences de l’employeur."],
        ["Activités et actes couverts, personnes et lieux visés.", "Exclusions, plafonds, franchises et territoire.", "Procédure en cas de réclamation et délais de déclaration.", "Obligations réglementaires à vérifier auprès de l’organisme compétent."],
        [("La même offre convient-elle à toutes les professions de santé ?", "Non. Les actes, statuts et obligations varient. Vérifiez les conditions propres à votre profession."), ("Une activité secondaire doit-elle être déclarée ?", "Décrivez-la à l’assureur et demandez confirmation écrite avant de l’exercer sous le contrat."), ("Que préparer avant de demander une étude ?", "Présentez votre profession, vos actes, vos lieux, vos équipements et votre statut, sans communiquer de données de santé identifiantes."), ("Comparateur Pro délivre-t-il une attestation professionnelle ?", "Non. Les contrats et attestations relèvent de l’assureur ou de l’organisme gestionnaire.")],
        "assurances/rc-medicale-cabinet.jpg", "Une professionnelle de santé consulte un dossier dans son cabinet.",
        extra_sections=[
            {"type": "visual", "title": "Documenter le cadre de soins", "image": "metiers/sante-professionnel-dossier.jpg", "alt": "Une médecin examine un dossier sans données lisibles dans son cabinet.", "caption": "Illustration éditoriale d’une pratique en cabinet, sans patient ni document identifiable."},
            {"type": "table", "title": "Quelles informations préciser ?", "headers": ["Repère", "À décrire ou vérifier"], "rows": [["Actes et spécialité", "Prestations réellement pratiquées, techniques et éventuelles activités annexes."], ["Lieux et statut", "Cabinet, établissement, déplacement ou exercice mixte; rôle de la structure."], ["Équipe et matériel", "Collaborateurs, remplaçants, équipements et responsabilités de chacun."], ["Obligations", "Exigences applicables à la profession, à confirmer auprès des organismes compétents."]], "compact": True},
            {"type": "steps", "title": "Préparer une présentation claire de l’activité", "steps": ["Nommer la profession, le statut et les spécialités réellement exercées.", "Lister les actes, les lieux et les activités complémentaires.", "Identifier les équipements, l’équipe et les responsabilités de la structure.", "Vérifier les obligations professionnelles et les délais de déclaration auprès des sources compétentes."]},
            {"type": "copy", "title": "Exemple : une réclamation après un rendez-vous", "lead": "Un patient conteste les suites d’un acte ou d’un conseil. Cet exemple ne préjuge ni d’une responsabilité ni d’une prise en charge.", "paragraphs": ["Pour examiner la situation, il est utile de repérer l’acte concerné, le rôle du professionnel, la date, le lieu et la procédure prévue par ses contrats. Les informations à communiquer doivent rester limitées au nécessaire et suivre les règles applicables à la confidentialité.", "Les délais et interlocuteurs dépendent du contrat et du cadre d’exercice; ils sont à confirmer auprès de l’assureur et des instances compétentes."]},
        ]),
    "/metiers/sante-professions-liberales/droit-chiffre": _trade(
        "Assurance professions du droit et du chiffre | Comparateur Pro",
        "Avocat, notaire, expert-comptable : repères pour décrire vos missions, dossiers, responsabilités et obligations à vérifier.",
        "Les professions du droit et du chiffre sont régies par des règles et responsabilités qui peuvent dépendre du titre, de l’inscription et des missions. La couverture doit être vérifiée au regard du cadre professionnel réel.",
        ["Distinguez les activités réglementées, les prestations de conseil et les missions annexes. Vérifiez auprès de l’ordre, de la caisse ou de l’organisme compétent les obligations applicables à votre situation.", "Les données de clients et les échéances de dossiers imposent aussi une attention à la confidentialité, à la conservation et aux procédures internes."],
        ["Profession, statut, inscription et structure d’exercice.", "Missions réalisées, spécialités, conseil et représentation éventuelle.", "Nombre d’associés, collaborateurs, établissements et sous-traitants.", "Données, dossiers et obligations de confidentialité propres à l’activité."],
        ["Activités et personnes explicitement assurées.", "Réclamations visées, exclusions, plafonds et franchises.", "Territoire, périodes et modalités de déclaration.", "Obligations professionnelles et éventuels contrats collectifs, à vérifier auprès des instances compétentes."],
        [("Une RC professionnelle est-elle obligatoire ?", "Les obligations dépendent du titre et de l’activité. Vérifiez auprès de l’ordre ou de l’organisme compétent."), ("Les activités de conseil sont-elles automatiquement incluses ?", "Vérifiez que les missions déclarées correspondent au périmètre écrit du contrat."), ("Une garantie cyber remplace-t-elle la responsabilité professionnelle ?", "Non, les objets peuvent être différents. Examinez séparément les garanties, exclusions et responsabilités."), ("Que faire évoluer si le cabinet ajoute une nouvelle mission ?", "Décrivez le changement et demandez à l’assureur si la déclaration ou les conditions du contrat doivent être adaptées.")],
        "assurances/protection-juridique-echange.jpg", "Deux professionnels examinent un dossier et échangent dans un bureau.",
        extra_sections=[
            {"type": "visual", "title": "Les dossiers mobilisent plusieurs responsabilités", "image": "metiers/droit-chiffre-travail.jpg", "alt": "Deux professionnels examinent un dossier sur écran et papier dans un bureau.", "caption": "Illustration éditoriale d’un travail de dossier; les missions et règles varient selon la profession."},
            {"type": "table", "title": "Distinguer les sujets à examiner", "headers": ["Sujet", "Point de vigilance"], "rows": [["Mission professionnelle", "Les conseils, calculs, actes et livrables sont-ils décrits précisément ?"], ["Réclamation ou litige", "Qui doit être informé, dans quel délai et selon quelle procédure contractuelle ?"], ["Données et systèmes", "Les responsabilités liées aux informations et outils sont-elles traitées séparément ?"], ["Fonds ou documents confiés", "Les biens confiés, flux et exclusions sont-ils clairement définis ?"]], "compact": True},
            {"type": "copy", "title": "Exemple : un client conteste une échéance de dossier", "lead": "Le scénario sert à repérer les éléments à examiner; il ne conclut pas à une faute ni à une garantie mobilisable.", "paragraphs": ["Le cabinet peut identifier la mission confiée, les échéances convenues, les échanges de validation, les personnes intervenues et les documents utiles. La suite dépend des engagements professionnels, des règles de la profession et de la procédure prévue au contrat.", "La responsabilité professionnelle, la protection juridique et les risques numériques correspondent à des sujets distincts : leur contenu et leur disponibilité doivent être vérifiés séparément."]},
        ]),
    "/metiers/immobilier": _trade(
        "Assurance des professionnels de l’immobilier | Comparateur Pro",
        "Transactions, location et administration de biens : repères pour décrire les mandats, les flux et responsabilités à examiner.",
        "Les professionnels de l’immobilier peuvent exercer transaction, gestion, syndic, location ou conseil. Les obligations, fonds détenus et responsabilités diffèrent selon l’activité et le statut.",
        ["Décrivez les mandats, services, biens et flux financiers concernés. Vérifiez les exigences réglementaires et professionnelles auprès des organismes compétents; la présente page ne les détermine pas.", "Les locaux, outils numériques, données de clients et dossiers de gestion peuvent aussi appeler des protections distinctes."],
        ["Transaction, location, gestion, syndic ou conseil effectivement exercés.", "Mandats, fonds détenus pour compte de tiers et procédures de gestion.", "Effectif, établissements, outils et données personnelles traitées.", "Sous-traitance, partenaires, déplacements et changements d’activité."],
        ["Activités immobilières et responsabilités mentionnées au contrat.", "Conditions relatives aux fonds, documents ou biens confiés.", "Exclusions, limites, franchises et période de garantie.", "Obligations professionnelles et réglementaires à faire vérifier séparément."],
        [("Une même assurance couvre-t-elle transaction et gestion locative ?", "Les activités doivent être déclarées et acceptées; vérifiez chacune dans les documents contractuels."), ("Les fonds de clients sont-ils couverts ?", "Ne le présumez pas. Vérifiez les garanties, exclusions et obligations relatives aux fonds détenus."), ("Que préparer pour comparer une situation immobilière ?", "Listez les activités, mandats, biens, flux financiers et lieux concernés; les obligations de la profession restent à vérifier auprès des sources compétentes."), ("Où vérifier les obligations de la profession ?", "Consultez les textes et organismes professionnels compétents pour votre activité et votre statut.")],
        "assurances/locaux-professionnels-visite.jpg", "Deux professionnels visitent un local et échangent sur son état.",
        extra_sections=[
            {"type": "visual", "title": "Une visite immobilière, un cadre à préciser", "image": "metiers/immobilier-estimation-visite.jpg", "alt": "Deux professionnels examinent le plan d’un appartement lors d’une visite.", "caption": "Illustration éditoriale d’une visite de bien; elle ne représente pas une situation de sinistre."},
            {"type": "table", "title": "Situer les activités exercées", "headers": ["Activité", "Informations à préciser"], "rows": [["Transaction", "Mandats, rôle dans les visites, négociation et documents remis."], ["Location", "Recherche de locataires, état des lieux, gestion des échanges et prestataires."], ["Administration de biens", "Périmètre des mandats, fonds, données, décisions et responsabilités déléguées."], ["Activités mixtes", "Services exercés par chaque établissement ou équipe et éventuelle sous-traitance."]], "compact": True},
            {"type": "steps", "title": "Préparer un inventaire d’activité", "steps": ["Lister les métiers et services réellement proposés.", "Rassembler les types de mandats et de biens suivis.", "Décrire les fonds, documents, clés et données confiés.", "Distinguer les risques de l’agence de ceux des locaux ou biens administrés."]},
            {"type": "copy", "title": "Exemple : un dommage est signalé après une visite", "lead": "Un visiteur signale un incident dans un logement visité. Cette situation n’indique pas, à elle seule, qui est responsable ni quel contrat répondrait.", "paragraphs": ["Pour organiser l’examen, il faut identifier le lieu, le rôle de l’agence, le mandat concerné, les personnes informées, les éléments disponibles et les délais contractuels ou réglementaires applicables.", "La protection de l’activité immobilière et celle du propriétaire ou de la copropriété sont distinctes à examiner; ne présumez pas qu’un contrat se substitue à l’autre."]},
        ]),
    "/metiers/immobilier/syndics-gestionnaires": _trade(
        "Assurance syndic et gestionnaire immobilier | Comparateur Pro",
        "Syndic ou gestionnaire immobilier : décrivez les missions, copropriétés, prestataires, fonds et responsabilités à vérifier.",
        "La gestion de copropriété et l’administration de biens impliquent des mandats, des décisions et des opérations pour le compte de tiers. Les responsabilités dépendent des missions convenues, de l’organisation et des règles applicables.",
        ["Précisez le nombre et le type de biens gérés, les missions, la gestion financière, les prestataires et la communication avec les copropriétaires. Vérifiez les obligations de la profession auprès des sources compétentes.", "La protection des locaux gérés, des biens confiés et de l’activité du gestionnaire ne se confond pas nécessairement."],
        ["Syndic, gestion locative, administration de biens ou prestations annexes.", "Mandats, nombre de lots, sites et volumes de dossiers gérés.", "Fonds, documents, clés et autres biens confiés à l’entreprise.", "Prestataires, procédures de validation et gestion des réclamations."],
        ["Activités et mandats mentionnés dans le contrat.", "Responsabilités concernant fonds, documents et biens confiés.", "Franchises, plafonds, exclusions et procédures de réclamation.", "Obligations professionnelles et garanties éventuellement requises, à vérifier."],
        [("La responsabilité du syndic et celle de l’immeuble sont-elles la même ?", "Elles concernent des intérêts distincts. Vérifiez les contrats de l’activité et ceux de la copropriété séparément."), ("Les fonds détenus pour des tiers sont-ils couverts ?", "Le traitement dépend des clauses et règles applicables; demandez une confirmation précise à l’assureur."), ("Les missions de gestion locative sont-elles incluses ?", "Déclarez chaque activité et vérifiez les limites et exclusions correspondantes."), ("Quels éléments préparer pour une demande ?", "Listez les mandats, types de biens, lots suivis, flux confiés, prestataires et procédures de déclaration.")],
        "assurances/bureaux-espace-travail.jpg", "Deux professionnels examinent des plans et des dossiers dans un bureau.",
        extra_sections=[
            {"type": "visual", "title": "Suivre un immeuble avec les bons interlocuteurs", "image": "metiers/syndic-immeuble-suivi.jpg", "alt": "Une gestionnaire et un technicien échangent dans les parties communes d’un immeuble.", "caption": "Illustration éditoriale d’un suivi d’intervention; les rôles dépendent du mandat et de l’organisation."},
            {"type": "table", "title": "Séparer les périmètres à vérifier", "headers": ["Périmètre", "Question à clarifier"], "rows": [["Activité du gestionnaire", "Quelles missions le mandat attribue-t-il à l’entreprise ?"], ["Immeuble ou copropriété", "Quels contrats et interlocuteurs concernent le bâtiment et ses parties communes ?"], ["Fonds et documents confiés", "Quelles sommes, clés, dossiers ou informations sont effectivement gérés ?"], ["Prestataires", "Qui choisit, autorise, suit et documente les interventions ?"]], "compact": True},
            {"type": "steps", "title": "Structurer la description du portefeuille", "steps": ["Distinguer syndic, gestion locative et services annexes réellement exercés.", "Indiquer les mandats, le nombre et le type de biens suivis.", "Décrire les fonds, documents, clés et prestataires impliqués.", "Vérifier séparément les risques de l’entreprise et ceux des biens administrés."]},
            {"type": "copy", "title": "Exemple : un dégât des eaux dans une partie commune", "lead": "Un signalement survient dans un immeuble administré. L’exemple ne permet pas de conclure à une faute ni d’identifier à lui seul le contrat mobilisable.", "paragraphs": ["Le gestionnaire peut commencer par repérer le lieu, le mandat concerné, les mesures et notifications effectuées, l’intervention d’un prestataire et les documents à conserver selon les procédures applicables.", "La responsabilité de l’entreprise, la protection de l’immeuble et les engagements du prestataire sont des sujets distincts à faire examiner par les interlocuteurs concernés."]},
        ]),
    "/metiers/transport-logistique": _trade(
        "Assurance transport et logistique : véhicules, marchandises et opérations | Comparateur Pro",
        "Transporteur, logisticien ou prestataire : distinguez transport, stockage et manutention pour évaluer les risques et responsabilités.",
        "Transport et logistique peuvent réunir livraison, entreposage, préparation de commandes et manutention. La responsabilité dépend du rôle de l’entreprise, des biens confiés et des contrats conclus.",
        ["Précisez les modes de transport, zones, marchandises, sous-traitants et périodes de stockage. Les responsabilités contractuelles et régimes applicables doivent être vérifiés avec un professionnel compétent.", "L’assurance des véhicules, des marchandises et de l’activité logistique peut relever de protections séparées; comparez leur articulation."],
        ["Transport pour compte propre ou pour des clients.", "Marchandises, valeur, modes et zones de transport.", "Entrepôts, manutention, préparation, sous-traitants et temps de garde.", "Flotte, conducteurs, procédures de sécurité et suivi des expéditions."],
        ["Activités, véhicules, sites et marchandises déclarés.", "Responsabilités, limites et exclusions par étape de la prestation.", "Franchises, sous-limites et exigences de sécurité.", "Articulation entre assurance automobile, biens et responsabilité du transporteur."],
        [("Une assurance véhicule couvre-t-elle les marchandises ?", "Pas automatiquement. Vérifiez les garanties portant sur les biens et trajets concernés."), ("Le stockage temporaire est-il inclus ?", "Les périodes et lieux de stockage doivent être définis dans les documents de l’assureur."), ("La sous-traitance doit-elle être déclarée ?", "Décrivez votre organisation et les responsabilités confiées; vérifiez les clauses de sous-traitance." )],
        "metiers/transport-logistique-expedition.jpg", "Deux opérateurs sécurisent des colis dans un véhicule de livraison.",
        extra_sections=[
            {"type": "visual", "title": "Relier chaque étape de la prestation", "image": "metiers/logistique-entrepot.jpg", "alt": "Des professionnels vérifient des informations dans un entrepôt.", "caption": "Transport, manutention et stockage peuvent mobiliser des responsabilités distinctes."},
            {"type": "table", "title": "Cartographier les opérations à examiner", "headers": ["Étape", "Informations à réunir"], "rows": [["Prise en charge", "Nature des biens, documents et réserves formulées."], ["Acheminement", "Véhicules, trajets, conducteurs et recours à des sous-traitants."], ["Stockage", "Lieux, durée, conditions de garde et accès."], ["Livraison", "Preuve de remise, incidents signalés et interlocuteurs concernés."]], "compact": True},
            {"type": "steps", "title": "Préparer une description utile", "steps": ["Lister les prestations réalisées en propre et celles confiées à des tiers.", "Décrire les marchandises, les lieux et les phases de garde.", "Rassembler les contrats de transport et procédures de suivi.", "Faire confirmer séparément les conditions de chaque activité déclarée."]},
        ]),
    "/metiers/transport-logistique/taxi-vtc": _trade(
        "Assurance taxi et VTC : véhicule, activité et passagers | Comparateur Pro",
        "Taxi ou VTC : vérifiez les usages professionnels, conducteurs, passagers et obligations réglementaires propres à votre situation.",
        "Le transport rémunéré de personnes implique des usages du véhicule et responsabilités spécifiques. Les conditions dépendent du statut, des trajets, de l’organisation et des exigences applicables au métier.",
        ["Décrivez les véhicules, conducteurs, zones desservies, modalités de réservation et périodes d’activité. Les obligations réglementaires doivent être vérifiées auprès des autorités et organismes compétents.", "Comparez les conditions relatives aux passagers et à l’usage professionnel; une assurance automobile personnelle n’est pas à présumer suffisante."],
        ["Taxi ou VTC, statut et documents professionnels en vigueur.", "Véhicule, conducteurs autorisés, remplacement ou location.", "Trajets, territoires, plateformes et modalités de prise en charge.", "Historique, équipements et usage réel du véhicule."],
        ["Usage professionnel et transport de passagers déclarés.", "Conducteurs, garanties, exclusions, franchises et assistance.", "Conditions applicables à un véhicule de remplacement ou loué.", "Obligations professionnelles et justificatifs à vérifier auprès des autorités."],
        [("Une assurance auto classique suffit-elle pour un VTC ?", "Ne le présumez pas. Vérifiez que le transport rémunéré de passagers est explicitement déclaré et accepté."), ("Un conducteur remplaçant peut-il utiliser le véhicule ?", "Les conducteurs autorisés et conditions de prêt doivent être confirmés par l’assureur."), ("Où vérifier les exigences du métier ?", "Consultez les textes et autorités compétentes pour le statut taxi ou VTC et la zone d’activité." )],
        "metiers/taxi-vtc-accueil-passager.jpg", "Un chauffeur accueille une passagère près de son véhicule en ville.",
        extra_sections=[
            {"type": "visual", "title": "Un usage professionnel à décrire avec précision", "image": "assurances/vehicule-utilitaire.jpg", "alt": "Un véhicule professionnel utilisé pour des déplacements d’activité.", "caption": "L’image illustre un déplacement professionnel; elle ne décrit pas une garantie d’assurance."},
            {"type": "table", "title": "Vérifier le véhicule et son usage", "headers": ["Sujet", "À faire préciser"], "rows": [["Conducteurs", "Personnes autorisées et éventuelles conditions de remplacement."], ["Activité", "Transport rémunéré, statut et modalités de prise en charge."], ["Véhicule", "Propriété, location, remplacement et équipements."], ["Déplacements", "Zones, trajets professionnels et assistance prévue."]], "compact": True},
            {"type": "steps", "title": "Avant de comparer une proposition", "steps": ["Décrire le statut et les services de transport réellement exercés.", "Recenser les véhicules, conducteurs et périodes d’utilisation.", "Vérifier les justificatifs professionnels auprès des autorités compétentes.", "Demander une confirmation écrite de l’usage déclaré et des conditions applicables."]},
        ]),
    "/metiers/associations": _trade(
        "Assurance association : activités, bénévoles et événements | Comparateur Pro",
        "Association : décrivez vos activités, lieux, bénévoles et événements pour examiner les responsabilités et biens à protéger.",
        "Les risques associatifs dépendent de l’objet, du public accueilli, des activités et des événements organisés. Une association employeuse, gestionnaire de locaux ou organisatrice de manifestations présente des besoins différents.",
        ["Distinguez les activités régulières des événements ponctuels, les locaux occupés et les biens appartenant à l’association. Vérifiez les obligations de sécurité ou d’encadrement liées à chaque activité auprès des organismes compétents.", "Les responsabilités des dirigeants, salariés, bénévoles et participants doivent être rapprochées des garanties exactes du contrat."],
        ["Objet et activités exercées, y compris les ateliers ou événements.", "Adhérents, bénévoles, salariés, visiteurs et publics accueillis.", "Locaux, équipements, véhicules et biens empruntés ou prêtés.", "Fréquence des manifestations, déplacements et partenaires impliqués."],
        ["Personnes, activités et événements explicitement déclarés.", "Responsabilités, limites et exclusions selon les situations.", "Biens associatifs et conditions de prêt ou d’utilisation.", "Obligations de sécurité, franchises et formalités à respecter."],
        [("Les bénévoles sont-ils couverts automatiquement ?", "Les personnes assurées et circonstances doivent être vérifiées dans le contrat."), ("Un événement ponctuel est-il inclus ?", "Décrivez les manifestations et demandez confirmation des conditions avant leur organisation."), ("L’association doit-elle assurer un local qu’elle occupe ?", "Cela dépend du bail, de l’usage et des obligations applicables. Relisez les documents et faites confirmer les exigences." )],
        "metiers/association-equipe-benevoles.jpg", "Des bénévoles organisent ensemble une activité associative.",
        extra_sections=[
            {"type": "visual", "title": "Les activités associatives prennent des formes variées", "image": "metiers/association-organisation-evenement.jpg", "alt": "Des membres préparent un événement associatif dans une salle.", "caption": "Les événements et activités ponctuelles sont à décrire selon leur nature et leur organisation."},
            {"type": "table", "title": "Préparer les informations de l’association", "headers": ["Domaine", "Éléments à préciser"], "rows": [["Activités", "Objet, ateliers réguliers et événements ponctuels."], ["Personnes", "Bénévoles, adhérents, salariés et publics accueillis."], ["Lieux et biens", "Locaux occupés, matériel, véhicules et objets prêtés."], ["Organisation", "Déplacements, encadrement et interlocuteurs partenaires."]], "compact": True},
            {"type": "steps", "title": "Construire un état des lieux", "steps": ["Décrire les activités réellement exercées et les publics concernés.", "Distinguer les biens propres, empruntés et mis à disposition.", "Lister les événements et lieux utilisés au cours de l’année.", "Faire confirmer les personnes, activités et circonstances prévues au contrat."]},
        ]),
    "/metiers/garages-automobile": _trade(
        "Assurance garage automobile : atelier, véhicules confiés et essais | Comparateur Pro",
        "Garage, réparateur ou carrossier : distinguez véhicules confiés, essais, atelier, équipements et activités de vente.",
        "Un garage peut réparer, entretenir, dépanner, garder ou vendre des véhicules. Les véhicules confiés, essais routiers, pièces et équipements de l’atelier soulèvent des questions différentes selon les contrats.",
        ["Décrivez les métiers exercés, les types de véhicules, les opérations de réparation et la garde éventuelle. Les essais, déplacements et véhicules de clients doivent faire l’objet d’une vérification expresse.", "Les obligations liées à la réparation ou à la vente automobile doivent être confirmées auprès des organismes compétents."],
        ["Réparation, carrosserie, entretien, dépannage, vente ou gardiennage.", "Véhicules confiés, pièces détachées, équipements et outillage.", "Essais routiers, déplacements, remorquage et conducteurs.", "Stockage, accueil de clientèle, sous-traitance et horaires d’ouverture."],
        ["Activités de l’atelier déclarées et acceptées.", "Véhicules confiés et responsabilités pendant les opérations.", "Essais, déplacements et conditions de garde.", "Franchises, exclusions, plafonds et mesures de sécurité des locaux."],
        [("Les véhicules des clients sont-ils couverts dans le garage ?", "Leur prise en compte dépend du contrat et des activités déclarées; faites préciser les phases couvertes."), ("Les essais après réparation sont-ils inclus ?", "Vérifiez les conducteurs, trajets et conditions applicables aux essais routiers."), ("La vente de véhicules doit-elle être déclarée ?", "Décrivez les activités de vente et de stockage et demandez confirmation de leur prise en compte." )],
        "metiers/garage-atelier-controle.jpg", "Un mécanicien inspecte un véhicule sur un pont élévateur dans un atelier.",
        extra_sections=[
            {"type": "visual", "title": "Distinguer les phases où le véhicule est confié", "image": "metiers/garage-vehicule-confie.jpg", "alt": "Un professionnel accueille un véhicule confié par un client.", "caption": "Le dépôt, les travaux, la garde et les essais peuvent soulever des questions différentes."},
            {"type": "table", "title": "Établir le périmètre des activités du garage", "headers": ["Activité ou bien", "Points à clarifier"], "rows": [["Atelier", "Réparation, entretien, carrosserie et procédés employés."], ["Véhicules confiés", "Périodes de dépôt, garde et responsabilités pendant les travaux."], ["Essais et déplacements", "Conducteurs, trajets, remorquage et véhicules de remplacement."], ["Stock et locaux", "Pièces, outillage, équipements et mesures de prévention."]], "compact": True},
            {"type": "steps", "title": "Faire le point avant une demande", "steps": ["Lister les activités exercées, y compris vente, dépannage ou gardiennage.", "Décrire les véhicules, les étapes de prise en charge et leur durée de garde.", "Recenser les conducteurs et usages lors des essais ou déplacements.", "Comparer les déclarations aux exclusions, franchises et conditions du contrat."]},
        ]),
    "/metiers/e-commerce": _trade(
        "Assurance e-commerce : stock, site web et expédition | Comparateur Pro",
        "Vente en ligne : examinez stocks, préparation, données, prestataires et expédition selon le modèle réel de votre activité.",
        "Une activité e-commerce peut gérer ses stocks ou s’appuyer sur des plateformes et prestataires logistiques. Les risques concernent les biens, les opérations numériques et les engagements liés à la vente, sans qu’un contrat unique soit présumé les couvrir.",
        ["Décrivez les produits, lieux de stockage, canaux de vente, paiements et organisation des livraisons. Les obligations de vente à distance, de données et de consommation doivent être vérifiées auprès des sources compétentes.", "Distinguez les pertes matérielles, les incidents numériques et les réclamations clients : leurs garanties éventuelles peuvent être différentes."],
        ["Produits vendus, stocks, entrepôts et biens confiés à un logisticien.", "Plateforme, systèmes, prestataires et données traitées.", "Préparation, expédition, retours et transporteurs.", "Marchés géographiques, volumes et évolutions de l’activité."],
        ["Biens, lieux de stockage et responsabilités déclarés.", "Conditions portant sur les données ou incidents numériques, si proposées.", "Transport, retours, sous-traitance et limites contractuelles.", "Exclusions, franchises, plafonds et règles de déclaration."],
        [("Une assurance cyber couvre-t-elle les pertes de stock ?", "Les dommages numériques et matériels peuvent relever de périmètres différents; vérifiez chaque garantie."), ("Un logisticien externalisé assure-t-il les produits ?", "Ne le présumez pas. Vérifiez les contrats de service, responsabilités et assurances de chaque partie."), ("Les ventes à l’étranger changent-elles les conditions ?", "Déclarez les territoires et activités concernés et faites confirmer les limites et obligations applicables." )],
        "metiers/logistique-entrepot.jpg", "Des commandes sont préparées pour une activité de vente en ligne."),
    "/metiers/franchises": _trade(
        "Assurance franchisé : contrats, local et responsabilités | Comparateur Pro",
        "Franchisé ou tête de réseau : distinguez obligations du contrat de franchise, activité locale et garanties d’assurance disponibles.",
        "Une franchise combine une entreprise indépendante et des exigences prévues par le contrat de réseau. Les assurances peuvent être demandées par le franchiseur, mais leur périmètre doit rester adapté à l’activité réellement exploitée.",
        ["Relisez les clauses d’assurance du contrat de franchise et comparez-les aux contrats, activités et biens de votre établissement. Une exigence du réseau n’est pas une preuve qu’une garantie particulière est incluse.", "Décrivez les services, locaux, équipe et éventuelles activités annexes, en tenant compte des évolutions décidées par le réseau."],
        ["Enseigne, activité réelle et services proposés dans l’établissement.", "Local, équipements, stocks, salariés et accueil de la clientèle.", "Exigences d’assurance prévues par le contrat de franchise.", "Répartition des responsabilités entre franchisé, franchiseur et bailleur."],
        ["Garanties demandées par le réseau et preuves à fournir.", "Activités, biens et responsabilités effectivement déclarés.", "Franchises, plafonds, exclusions et conditions du bail.", "Articulation des contrats du franchisé avec ceux du franchiseur."],
        [("Le franchiseur assure-t-il automatiquement le point de vente ?", "Ne le présumez pas. Vérifiez les contrats de chaque partie et les responsabilités prévues par le réseau."), ("Faut-il respecter les clauses d’assurance du contrat de franchise ?", "Faites-les vérifier et comparez-les aux conditions des offres avec vos conseils compétents."), ("Qui assure le local et les équipements ?", "Cela dépend de la propriété, du bail et des biens concernés. Clarifiez les obligations entre les parties." )],
        "metiers/commerce-boulangerie.jpg", "Une commerçante organise son activité dans un point de vente."),
    "/metiers/nettoyage": _trade(
        "Assurance entreprise de nettoyage : sites, équipes et matériel | Comparateur Pro",
        "Nettoyage de bureaux, locaux ou sites spécialisés : décrivez méthodes, produits, équipes et biens confiés.",
        "Les entreprises de nettoyage interviennent sur des sites variés, avec des horaires, équipements et produits différents. Les responsabilités dépendent des tâches, des lieux et des engagements contractuels conclus avec chaque client.",
        ["Précisez les prestations, les surfaces, le travail en hauteur éventuel, les produits employés et les biens auxquels les équipes ont accès. Les règles de santé et de sécurité doivent être vérifiées auprès des organismes compétents.", "Décrivez également les clés, alarmes ou matériels confiés ainsi que les sous-traitants et véhicules utilisés."],
        ["Nettoyage courant, industriel, vitrerie ou interventions spécialisées.", "Types de sites, horaires, accès et présence d’autres entreprises.", "Produits, machines, véhicules, clés et biens confiés.", "Salariés, sous-traitance, formations et mesures de sécurité."],
        ["Activités et méthodes déclarées.", "Dommages aux locaux ou biens confiés et limites correspondantes.", "Conditions pour le travail en hauteur, produits ou sites particuliers.", "Exclusions, franchises et responsabilités prévues par les contrats clients."],
        [("Les dommages causés par un produit de nettoyage sont-ils couverts ?", "Vérifiez les activités déclarées, exclusions et conditions applicables aux produits utilisés."), ("Le contrat couvre-t-il les biens confiés ou les clés ?", "Leur traitement doit être confirmé dans les clauses, sans présumer de leur inclusion."), ("Une intervention spécialisée doit-elle être déclarée ?", "Décrivez les méthodes et sites concernés et demandez à l’assureur une confirmation préalable." )],
        "metiers/batiment-artisan.jpg", "Un professionnel prépare son matériel avant une intervention sur site."),
    "/metiers/securite": _trade(
        "Assurance entreprise de sécurité : missions, agents et responsabilités | Comparateur Pro",
        "Surveillance, gardiennage ou sécurité événementielle : décrivez les missions et vérifiez les obligations professionnelles applicables.",
        "Les activités de sécurité peuvent inclure surveillance, gardiennage, contrôle d’accès ou interventions événementielles. Les obligations de qualification, d’autorisation et d’organisation doivent être vérifiées selon le cadre réglementaire en vigueur.",
        ["Précisez les lieux, horaires, consignes, équipements, effectifs et missions réellement confiées. Les responsabilités liées aux actes des agents et les limites d’intervention doivent être clairement décrites.", "La présente page ne vaut pas validation d’autorisation ou de conformité; consultez les autorités et organismes professionnels compétents."],
        ["Surveillance, gardiennage, contrôle d’accès ou événementiel.", "Sites, horaires, consignes et organisation des équipes.", "Agents, sous-traitance, équipements et moyens de communication.", "Autorisations, qualifications et règles professionnelles à vérifier."],
        ["Missions et limites de responsabilité déclarées.", "Exclusions relatives aux actes, lieux ou activités spécifiques.", "Effectifs, sous-traitants et conditions de déclaration d’un événement.", "Obligations réglementaires et autorisations applicables, à faire confirmer."],
        [("Une assurance permet-elle d’exercer sans autorisation ?", "Non. Les autorisations et obligations professionnelles sont distinctes de l’assurance et doivent être vérifiées auprès des autorités."), ("La sécurité événementielle est-elle incluse ?", "Décrivez les missions et lieux concernés et faites confirmer leur acceptation par écrit."), ("Les actes des sous-traitants sont-ils couverts ?", "Les responsabilités et conditions de sous-traitance doivent être vérifiées dans le contrat." )],
        "metiers/industrie-production.jpg", "Des professionnels vérifient des équipements sur un site de travail."),
    "/metiers/formation": _trade(
        "Assurance organisme de formation : sessions, locaux et participants | Comparateur Pro",
        "Organisme ou formateur indépendant : précisez modalités pédagogiques, locaux, participants et prestations associées.",
        "La formation professionnelle peut se dérouler en salle, à distance ou sur site client, avec du matériel, des intervenants et des participants différents. Le besoin dépend des activités et responsabilités effectivement assumées.",
        ["Décrivez les thèmes, exercices pratiques, déplacements, locaux et outils numériques utilisés. Les obligations de déclaration ou de qualité liées à la formation doivent être vérifiées auprès des organismes compétents.", "Les dommages aux participants, équipements ou locaux peuvent relever de garanties et exclusions distinctes; comparez les conditions écrites."],
        ["Formation en salle, à distance, pratique ou sur site client.", "Participants, intervenants, sous-traitants et lieux de session.", "Matériel pédagogique, outils numériques et données traitées.", "Déplacements, ateliers pratiques et activités annexes."],
        ["Activités et modalités de formation déclarées.", "Responsabilités envers participants, clients et propriétaires des locaux.", "Conditions applicables au matériel, aux ateliers et aux déplacements.", "Exclusions, limites, franchises et obligations de sécurité."],
        [("La formation à distance est-elle incluse ?", "Vérifiez que les modalités numériques et activités déclarées sont prises en compte."), ("Les ateliers pratiques ont-ils des conditions différentes ?", "Décrivez les exercices, équipements et risques associés pour obtenir une réponse précise de l’assureur."), ("Un organisme doit-il vérifier des obligations particulières ?", "Les règles dépendent de la nature de l’activité. Consultez les sources officielles et organismes compétents." )],
        "equipe/equipe-dirigeants.jpg", "Une équipe prépare une session et des supports de formation."),
}

# Lot 09: distinguish the electrician's activities and give a trade-specific visual/source.
_electricien = P2_TRADE_DETAILS["/metiers/btp/electricien"]
_electricien["image"] = "metiers/electricien-intervention.jpg"
_electricien["alt"] = "Un électricien vérifie un tableau électrique avec un appareil de mesure pendant une intervention professionnelle."
_electricien["h1"] = "Électricien : préparer vos assurances professionnelles"
_electricien["description"] = "Installations, rénovation, dépannage et maintenance : décrivez les travaux d’un électricien et vérifiez les activités déclarées et conditions d’assurance."
_electricien["sections"][0]["paragraphs"].append("Précisez également si vous intervenez sur des tableaux, des installations neuves ou anciennes, des équipements connectés ou photovoltaïques. Ces exemples servent à décrire votre activité et ne confirment pas leur inclusion dans une offre.")
_electricien["sections"][1]["items"].extend([
    "Installations de production ou d’équipements spécifiques, si ces prestations sont réellement exercées.",
    "Dommages possibles aux installations existantes, aux biens confiés ou aux personnes pendant l’intervention."
])
_electricien["sections"][2]["items"].extend([
    "Correspondance entre l’activité exacte, les procédés réalisés et les catégories déclarées à l’assureur.",
    "Conditions de responsabilité pour les dommages après intervention et les travaux soumis à des règles particulières."
])
_electricien["sections"][3]["items"].append(("Une assurance décennale s’applique-t-elle à tous les travaux d’électricité ?", "Cela dépend notamment de la nature des travaux et des responsabilités en cause. Vérifiez le champ prévu par les textes et faites confirmer votre situation par l’assureur."))
_electricien["sections"].append({
    "type": "copy", "title": "Qualifications et règles du métier", "paragraphs": ["Les conditions d’accès et d’exercice de la profession sont définies par les textes et peuvent dépendre de la situation. Consultez la fiche officielle et les organismes compétents pour vérifier les exigences applicables."],
    "source": ("Entreprendre.Service-Public — Électricien : conditions d’accès et d’exercice", "https://entreprendre.service-public.gouv.fr/vosdroits/F38552")
})
_electricien["sections"].append({
    "type": "copy", "title": "Assurance décennale et travaux concernés", "paragraphs": ["La garantie décennale concerne les opérations et responsabilités définies par la loi; l’activité et les travaux déclarés au contrat doivent être vérifiés avant l’intervention."],
    "source": ("Service-Public — Garantie décennale des constructeurs", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2034")
})

# Lot 10: trade-specific visuals, official references, and comparison details.
_LOT10_IMAGES = {
    "/metiers/btp/macon": ("metiers/macon-chantier.jpg", "Un maçon examine un ouvrage en cours sur un chantier de rénovation."),
    "/metiers/btp/peintre": ("metiers/peintre-finition.jpg", "Un peintre applique une finition sur un mur intérieur protégé pendant des travaux."),
    "/metiers/commerces/boulangerie": ("metiers/boulangerie-fourni.jpg", "Une boulangère vérifie des pains et des pâtisseries dans un fournil professionnel."),
    "/metiers/commerces/commerce-alimentaire": ("metiers/commerce-alimentaire-froid.jpg", "Un employé vérifie des produits dans une vitrine réfrigérée propre d’un commerce alimentaire.")
}
for _route, (_image, _alt) in _LOT10_IMAGES.items():
    P2_TRADE_DETAILS[_route]["image"] = _image
    P2_TRADE_DETAILS[_route]["alt"] = _alt

P2_TRADE_DETAILS["/metiers/btp/macon"]["h1"] = "Maçon : préparer vos assurances professionnelles"
P2_TRADE_DETAILS["/metiers/btp/macon"]["description"] = "Gros œuvre, rénovation et maçonnerie : décrivez procédés, chantiers et responsabilités pour étudier les conditions d’assurance d’un maçon."
P2_TRADE_DETAILS["/metiers/btp/macon"]["sections"].append({
    "type": "copy", "title": "Qualification et assurance des travaux", "paragraphs": ["Les conditions de qualification du métier et l’assurance de responsabilité décennale dépendent du cadre légal et de la nature des travaux. Vérifiez les exigences officielles et les activités inscrites sur l’attestation de l’entreprise avant le chantier."],
    "source": ("Entreprendre.Service-Public — Maçon : conditions d’accès et d’exercice", "https://entreprendre.service-public.gouv.fr/vosdroits/F39037")
})
P2_TRADE_DETAILS["/metiers/btp/macon"]["sections"].append({
    "type": "copy", "title": "Champ de la garantie décennale", "paragraphs": ["La décennale concerne les opérations et responsabilités prévues par les textes; elle ne se déduit pas du seul intitulé maçonnerie. Faites vérifier le rôle, l’ouvrage, les travaux et l’activité déclarée."],
    "source": ("Service-Public — Garantie décennale des constructeurs", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2034")
})
P2_TRADE_DETAILS["/metiers/btp/peintre"]["h1"] = "Peintre en bâtiment : préparer vos assurances professionnelles"
P2_TRADE_DETAILS["/metiers/btp/peintre"]["description"] = "Peinture intérieure ou extérieure, finitions et revêtements : précisez travaux, supports et procédés pour comparer les conditions d’assurance."
P2_TRADE_DETAILS["/metiers/btp/peintre"]["sections"].append({
    "type": "table", "title": "Distinguer les travaux à déclarer", "compact": True, "headers": ["Type de prestation", "Points à décrire"], "rows": [
        ["Peinture intérieure", "Préparation du support, finitions, pièces et interventions annexes."],
        ["Façade et extérieur", "Hauteur, accès, supports, produits et organisation du chantier."],
        ["Revêtements ou isolation", "Procédés réellement exécutés et articulation avec les autres corps de métier."],
        ["Biens et matériel", "Échafaudages, outillage, peintures, matériel transporté et biens confiés."]
    ]
})
P2_TRADE_DETAILS["/metiers/btp/peintre"]["sections"].append({
    "type": "copy", "title": "Qualification et décennale selon les travaux", "paragraphs": ["La fiche officielle du métier précise les conditions d’accès et distingue les travaux concernés par la responsabilité décennale. Vérifiez son champ et les conditions du contrat avec l’assureur; ne généralisez pas à toute peinture décorative ou à tous revêtements."],
    "source": ("Entreprendre.Service-Public — Peintre en bâtiment : conditions d’accès et d’exercice", "https://entreprendre.service-public.gouv.fr/vosdroits/F39038")
})
P2_TRADE_DETAILS["/metiers/btp/peintre"]["sections"].append({
    "type": "copy", "title": "Repères sur la responsabilité décennale", "paragraphs": ["Les obligations se vérifient à partir de la nature des travaux et des responsabilités en cause, ainsi que des activités indiquées sur l’attestation."],
    "source": ("Service-Public — Garantie décennale des constructeurs", "https://www.service-public.gouv.fr/particuliers/vosdroits/F2034")
})
P2_TRADE_DETAILS["/metiers/commerces/boulangerie"]["h1"] = "Boulangerie-pâtisserie : préparer vos assurances professionnelles"
P2_TRADE_DETAILS["/metiers/commerces/boulangerie"]["sections"].append({
    "type": "table", "title": "Préparer l’inventaire du fournil et du magasin", "compact": True, "headers": ["Zone", "À recenser"], "rows": [
        ["Fournil", "Fours, pétrins, chambres de pousse, installations et entretien."],
        ["Froid et réserves", "Chambres froides, matières premières, produits finis et valeurs de stock."],
        ["Boutique", "Vitrine, caisse, mobilier, accueil, vente à emporter ou consommation sur place."],
        ["Livraison", "Véhicule, produits transportés, tournées et conditions de conservation."]
    ]
})
P2_TRADE_DETAILS["/metiers/commerces/boulangerie"]["sections"].append({
    "type": "steps", "title": "Vérifier les protections sans supposer une garantie", "steps": [
        "Lister les locaux, équipements, stocks et activités effectivement exploités.",
        "Préciser production, vente, livraison, horaires et éventuelle consommation sur place.",
        "Vérifier les événements déclencheurs et conditions en cas d’incendie, de panne ou de perte de denrées.",
        "Comparer franchises, plafonds, exclusions, obligations de prévention et modalités de déclaration."
    ]
})
P2_TRADE_DETAILS["/metiers/commerces/boulangerie"]["sections"].append({
    "type": "copy", "title": "Conditions professionnelles et hygiène", "paragraphs": ["Les exigences d’accès à la profession et les règles d’hygiène sont distinctes des garanties d’assurance. Consultez la fiche officielle et les autorités compétentes pour confirmer leur application à l’activité exercée."],
    "source": ("Entreprendre.Service-Public — Boulanger-pâtissier : conditions d’accès et d’exercice", "https://entreprendre.service-public.gouv.fr/vosdroits/F38497")
})
P2_TRADE_DETAILS["/metiers/commerces/commerce-alimentaire"]["h1"] = "Commerce alimentaire : préparer vos assurances professionnelles"
P2_TRADE_DETAILS["/metiers/commerces/commerce-alimentaire"]["sections"].append({
    "type": "table", "title": "Décrire les denrées, les équipements et les flux", "compact": True, "headers": ["Sujet", "À préciser"], "rows": [
        ["Produits", "Familles de denrées, volumes, rotation et valeurs de stock."],
        ["Conservation", "Équipements frigorifiques, consignes, suivi de température et maintenance."],
        ["Activité", "Vente au détail, livraison, préparation, dégustation ou consommation sur place."],
        ["Incident", "Panne, coupure, perte de denrées, procédure d’alerte et preuves disponibles."]
    ]
})
P2_TRADE_DETAILS["/metiers/commerces/commerce-alimentaire"]["sections"].append({
    "type": "steps", "title": "Comparer les conditions liées aux stocks", "steps": [
        "Inventorier les stocks, équipements et lieux de stockage concernés.",
        "Demander quels événements et conditions sont prévus en cas de panne ou de rupture de froid.",
        "Vérifier les obligations de surveillance, d’entretien, de déclaration et les limites applicables.",
        "Faire préciser les règles propres aux transports, aux biens confiés et à l’accueil de clientèle."
    ]
})
P2_TRADE_DETAILS["/metiers/commerces/commerce-alimentaire"]["sections"].append({
    "type": "copy", "title": "Règles pour certaines denrées d’origine animale", "paragraphs": ["Selon les produits, la préparation et le circuit de vente, une déclaration ou un agrément sanitaire peut être requis pour certaines activités de manipulation de denrées d’origine animale. Ce point ne s’applique pas indistinctement à tous les commerces alimentaires : vérifiez le cas précis auprès de l’administration compétente."],
    "source": ("Entreprendre.Service-Public — Déclaration de manipulation de denrées alimentaires d’origine animale et agrément sanitaire", "https://entreprendre.service-public.gouv.fr/vosdroits/F33822")
})
