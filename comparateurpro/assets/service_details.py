"""Copy for priority orientation, contact and legal-information routes.

Unknown legal/company data is explicitly left for owner validation rather than invented.
"""

SERVICE_DETAILS = {
    "/assurances": {
        "layout": "universe", "image": "assurances/equipe-salaries.jpg", "alt": "Une équipe prépare le travail dans un atelier professionnel.",
        "title": "Assurances professionnelles par besoin | Comparateur Pro",
        "description": "Explorez les assurances professionnelles par besoin : responsabilités, locaux, véhicules, équipes et retraite. Identifiez les points à vérifier.",
        "sections": [
            {"type": "copy", "title": "Choisir un sujet avant de choisir une formule", "lead": "Une recherche d’assurance professionnelle peut concerner une responsabilité, un local, du matériel, un véhicule, une équipe ou la protection du dirigeant. Ces besoins sont distincts : commencez par préciser ce que vous cherchez à protéger ou à comprendre, puis vérifiez si une proposition les regroupe réellement.", "paragraphs": ["Une entreprise de services, un commerce et un atelier n’ont ni les mêmes activités ni les mêmes biens. Décrivez les missions réellement exercées, les lieux d’intervention, les personnes concernées et les équipements utilisés; ces éléments donnent un point de départ plus utile que le seul nom d’un produit.", "Les rubriques ci-dessous orientent vers les informations et parcours existants. Elles ne constituent pas un inventaire exhaustif du marché et ne garantissent ni la disponibilité d’une offre ni l’inclusion d’une garantie pour votre situation."]},
            {"type": "list", "title": "Distinguer les besoins à examiner", "items": ["Responsabilité liée aux prestations ou aux dommages causés à des tiers : précisez l’activité et le contexte de la réclamation éventuelle.", "Locaux, aménagements, matériel et marchandises : séparez le bâtiment du contenu et des biens confiés.", "Véhicules, déplacements et transport : indiquez les usages réels et les biens transportés.", "Protection sociale et retraite : distinguez les besoins personnels du dirigeant des sujets collectifs concernant les salariés."]},
            {"type": "links", "title": "Accéder aux rubriques utiles", "lead": "Si vous connaissez déjà votre sujet, poursuivez directement vers la page correspondante.", "items": [
                {"route": "/assurances/activite-professionnelle", "label": "Assurances de l’activité professionnelle", "description": "Repérez les familles de risques liés aux responsabilités, aux biens et aux opérations de l’entreprise."},
                {"route": "/assurances/rc-pro", "label": "Responsabilité civile professionnelle", "description": "Examinez les activités déclarées et les critères à comparer pour les responsabilités liées aux prestations."},
                {"route": "/assurances/multirisque-pro", "label": "Multirisque professionnelle", "description": "Faites le point sur les locaux, équipements et biens concernés, selon les contrats proposés."},
                {"route": "/assurances/sante-prevoyance/protection-sociale-collective", "label": "Protection sociale collective", "description": "Accédez au parcours consacré aux besoins de santé et de prévoyance des salariés."},
                {"route": "/assurances/epargne-retraite", "label": "Épargne, retraite et patrimoine", "description": "Explorez les sujets liés à la préparation de la retraite et au patrimoine du dirigeant."}
            ]},
            {"type": "criteria", "title": "Lire une proposition avec méthode", "items": ["Vérifier que l’activité, les personnes, les lieux et les biens décrits correspondent à la réalité.", "Comparer le périmètre écrit, les limites, franchises, exclusions et conditions plutôt que le seul nom de la formule.", "Relire les dates d’effet, les pièces demandées et les obligations de prévention mentionnées.", "Demander à l’assureur de clarifier toute différence avant de prendre une décision."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Une seule assurance peut-elle répondre à tous les besoins ?", "Ne le présumez pas. Les contrats peuvent traiter des responsabilités, des biens ou des personnes différents. Vérifiez le périmètre exact et les exclusions de chaque proposition."), ("Cette rubrique compare-t-elle toutes les offres du marché ?", "Non. Les pages présentent des repères et certains parcours de mise en relation avec des assureurs partenaires; elles ne promettent pas une comparaison exhaustive."), ("Que faut-il préparer avant une demande ?", "Décrivez votre activité, les lieux, les personnes et les biens concernés, puis consultez les informations sur le parcours et ses destinataires avant de transmettre une demande.")]},
        ],
    },
    "/metiers": {
        "layout": "universe", "image": "metiers/artisan-atelier.jpg", "alt": "Une artisane façonne une pièce dans son atelier de travail.",
        "title": "Assurance professionnelle par métier et secteur | Comparateur Pro",
        "description": "BTP, commerce, conseil, santé, industrie et autres activités : trouvez des repères d’assurance selon votre métier.",
        "sections": [
            {"type": "copy", "title": "Les risques se décrivent dans le travail quotidien", "lead": "Le secteur d’activité donne un contexte, mais les tâches réellement effectuées comptent davantage pour préparer une recherche d’assurance. Deux entreprises d’un même métier peuvent utiliser des locaux, outils ou modes d’intervention différents.", "paragraphs": ["Les pages métiers aident à recenser les responsabilités, les équipements, les déplacements et les personnes concernés. Elles orientent ensuite vers les assurances à examiner selon le besoin.", "Elles ne déterminent ni les obligations légales ni les garanties disponibles. Celles-ci doivent être vérifiées selon l’activité et les contrats proposés."]},
            {"type": "steps", "title": "Comment choisir votre parcours", "steps": ["Sélectionnez le secteur qui ressemble le plus à votre activité principale.", "Ouvrez la page du métier ou des prestations réellement exercées.", "Repérez les biens, responsabilités et situations utiles à décrire.", "Consultez les pages d’assurance liées et comparez leurs conditions avec l’assureur."]},
            {"type": "links", "title": "Parcourir les secteurs d’activité", "lead": "Ces pages donnent des repères de départ. Les offres et conditions dépendent des activités exercées et des partenaires disponibles.", "items": [
                {"route": "/metiers/btp", "label": "Bâtiment et travaux publics", "description": "Travaux, chantiers, équipements et responsabilités à décrire."},
                {"route": "/metiers/commerces", "label": "Commerce de proximité", "description": "Point de vente, accueil, stocks et équipements à examiner."},
                {"route": "/metiers/commerce-de-gros", "label": "Commerce de gros et distribution", "description": "Stocks, flux, entrepôts et marchandises à préciser."},
                {"route": "/metiers/hotellerie-restauration", "label": "Hôtellerie et restauration", "description": "Établissement, équipes, équipements et services proposés."},
                {"route": "/metiers/artisanat", "label": "Artisanat", "description": "Atelier, matériel, produits et interventions selon le métier."},
                {"route": "/metiers/industrie", "label": "Industrie", "description": "Sites, procédés, équipements et continuité d’activité."},
                {"route": "/metiers/services-conseil", "label": "Services, conseil et numérique", "description": "Missions, livrables, systèmes et responsabilités professionnelles."},
                {"route": "/metiers/sante-professions-liberales", "label": "Santé et professions libérales", "description": "Activités réglementées et besoins à vérifier selon la profession."},
                {"route": "/metiers/immobilier", "label": "Immobilier", "description": "Missions de transaction, gestion ou conseil à distinguer."},
                {"route": "/metiers/transport-logistique", "label": "Transport et logistique", "description": "Véhicules, marchandises, conducteurs et opérations."},
                {"route": "/metiers/associations", "label": "Associations", "description": "Activités, locaux, bénévoles et responsabilités à examiner."},
                {"route": "/metiers/agriculture", "label": "Agriculture", "description": "Exploitation, bâtiments, matériels et productions selon le cas."},
                {"route": "/metiers/garages-automobile", "label": "Garages et automobile", "description": "Atelier, véhicules confiés, essais et équipements."},
                {"route": "/metiers/e-commerce", "label": "E-commerce", "description": "Vente en ligne, stocks, expéditions et risques numériques."},
                {"route": "/metiers/franchises", "label": "Franchisés", "description": "Activité, local et articulation avec le réseau à clarifier."},
                {"route": "/metiers/nettoyage", "label": "Entreprises de nettoyage", "description": "Sites d’intervention, équipes, produits et matériel."},
                {"route": "/metiers/securite", "label": "Entreprises de sécurité", "description": "Missions, personnels et responsabilités à faire préciser."},
                {"route": "/metiers/formation", "label": "Organismes de formation", "description": "Sessions, locaux, intervenants et prestations proposées."}
            ]},
        ],
    },
    "/entreprises": {
        "layout": "universe", "image": "entreprises/parcours-profil-entreprise.jpg", "alt": "Deux entrepreneurs organisent ensemble les étapes de leur projet d’entreprise.",
        "title": "Assurance professionnelle selon le profil de l’entreprise | Comparateur Pro",
        "description": "Création, activité indépendante, TPE, PME ou grande entreprise : repérez les questions d’assurance selon votre organisation.",
        "sections": [
            {"type": "copy", "title": "Le statut est un repère, pas une réponse automatique", "lead": "Le profil de l’entreprise aide à organiser la recherche, mais les assurances dépendent d’abord de l’activité, des biens, des personnes et des engagements concernés.", "paragraphs": ["Un créateur, un indépendant et une entreprise avec plusieurs équipes ne rencontrent pas les mêmes questions. La taille, le statut, les sites et les contrats existants permettent d’orienter les sujets à examiner.", "La situation du dirigeant doit être distinguée des protections collectives et des biens de l’entreprise."]},
            {"type": "list", "title": "Choisir une entrée", "items": ["Création : activité prévue, statut, date de lancement et locaux.", "Indépendant : missions, équipements, déplacements et protection personnelle.", "TPE et PME : sites, responsabilités, salariés et biens professionnels.", "Entreprise de taille plus importante : organisation, implantations et risques par activité."]},
            {"type": "steps", "title": "Orienter votre recherche en quatre repères", "steps": ["Situer votre projet : création, activité déjà lancée ou évolution de l’organisation.", "Décrire les activités réelles, les personnes concernées et les biens professionnels.", "Choisir le profil correspondant à votre taille et à votre mode d’exercice.", "Consulter les parcours associés et vérifier les destinataires avant toute demande."]},
            {"type": "table", "title": "Quel point d’entrée correspond à votre situation ?", "headers": ["Profil", "Repères utiles"], "rows": [["Création", "Activité envisagée, date de démarrage, statut et local éventuel."], ["Indépendant", "Missions, matériel, déplacements et besoins personnels distincts."], ["TPE ou PME", "Activités, établissements, salariés, équipements et échéances."], ["ETI ou grand groupe", "Entités, sites, responsabilités et gouvernance des risques."]], "compact": True},
            {"type": "links", "title": "Accéder aux pages par profil", "lead": "Ces pages aident à structurer la recherche; elles ne confirment ni l’existence d’une offre ni l’acceptation d’un dossier.", "items": [
                {"route": "/entreprises/creation-entreprise", "label": "Création d’entreprise", "description": "Préparer le lancement et les sujets à étudier."},
                {"route": "/entreprises/micro-entrepreneurs", "label": "Micro-entrepreneurs et freelances", "description": "Distinguer besoins professionnels et personnels."},
                {"route": "/entreprises/tpe-pme", "label": "TPE et PME", "description": "Cartographier activité, équipe et biens."},
                {"route": "/entreprises/eti-grandes-entreprises", "label": "ETI et grandes entreprises", "description": "Organiser le périmètre de groupes et de sites."}
            ]},
            {"type": "criteria", "title": "Avant de transmettre une demande", "items": ["La page correspond bien au profil et au besoin recherchés.", "Les informations décrivent l’activité et les biens concernés sans donnée confidentielle inutile.", "Les destinataires et modalités du parcours sont indiqués et compris.", "Les garanties et conditions éventuelles seront à vérifier dans les documents de l’assureur."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Le statut suffit-il à déterminer les assurances nécessaires ?", "Non. Les activités, les lieux, les personnes et les biens sont également à examiner."), ("Les profils indiquent-ils les offres disponibles ?", "Non. Ils orientent vers des pages et parcours existants; l’étude et les conditions dépendent des partenaires concernés.")]},
        ],
    },
    "/besoins": {
        "layout": "journey", "image": "besoins/choisir-parcours-besoin.jpg", "alt": "Une cheffe d’entreprise trie des dossiers pour identifier le parcours adapté à sa situation.",
        "title": "Assurance professionnelle : trouver un parcours par besoin | Comparateur Pro",
        "description": "Changer ou renouveler une assurance, assurer des locaux ou plusieurs sites : choisissez un parcours correspondant à votre demande.",
        "sections": [
            {"type": "copy", "title": "Partir de la question qui vous amène", "lead": "Une recherche peut commencer par un contrat à renouveler, une évolution de l’entreprise ou un bien à assurer. Les pages par besoin aident à rassembler les éléments pertinents avant de comparer.", "paragraphs": ["La date d’échéance, les biens concernés, l’activité et les changements récents orientent la démarche. Les règles de résiliation et les garanties éventuelles dépendent toutefois du contrat et de la situation.", "Choisissez la page correspondant au problème rencontré, puis vérifiez les modalités propres à votre contrat auprès de l’assureur concerné."]},
            {"type": "steps", "title": "Un cheminement utile", "steps": ["Identifiez le contrat ou le bien concerné.", "Rassemblez les dates, documents et changements d’activité.", "Consultez les points de vigilance liés à ce besoin.", "Faites confirmer les modalités et conditions par l’assureur avant d’agir."]},
            {"type": "table", "title": "Choisir le parcours selon la situation", "headers": ["Situation", "Point de départ"], "rows": [["Changer", "Contrat actuel, échéance, raison de la recherche et continuité souhaitée."], ["Renouveler", "Date d’échéance, garanties en place et changements de l’activité."], ["Après résiliation", "Courrier reçu, date de fin et éléments exacts du dossier."], ["Plusieurs sites", "Établissements, activités, biens et entités qui les exploitent."]], "compact": True},
            {"type": "links", "title": "Accéder aux parcours par situation", "lead": "Chaque page donne des repères pour préparer la démarche; elle ne confirme pas qu’un partenaire accepte le dossier.", "items": [
                {"route": "/besoins/changer-assurance-professionnelle", "label": "Changer d’assurance professionnelle", "description": "Comparer le contrat actuel et préparer une éventuelle transition."},
                {"route": "/besoins/renouvellement-assurance-professionnelle", "label": "Renouveler mon assurance professionnelle", "description": "Préparer l’échéance et vérifier les déclarations."},
                {"route": "/besoins/assurance-apres-resiliation", "label": "Après résiliation", "description": "Présenter la situation avec exactitude, sans garantie d’acceptation."},
                {"route": "/besoins/assurance-multi-etablissements", "label": "Assurer plusieurs établissements", "description": "Cartographier les sites et le périmètre à examiner."}
            ]},
            {"type": "list", "title": "Documents à avoir sous la main", "items": ["Contrat et avenants concernés, sans transmettre de pièce non demandée.", "Échéances, dates d’effet et courriers reçus.", "Description des activités, lieux et biens concernés.", "Questions à clarifier sur les garanties, exclusions et destinataires du parcours."]},
            {"type": "criteria", "title": "Avant de transmettre une demande", "items": ["Vérifier que le parcours correspond bien à l’intention recherchée.", "Lire les modalités, destinataires et informations demandées.", "Ne pas supposer qu’une transmission entraîne une étude ou une proposition.", "Confirmer les règles du contrat actuel auprès de son assureur avant toute modification."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Un parcours garantit-il une nouvelle assurance ?", "Non. Une éventuelle proposition dépend de l’étude et des critères de l’assureur concerné."), ("Puis-je résilier depuis cette rubrique ?", "Non. Les démarches de résiliation doivent être vérifiées et réalisées auprès de l’assureur actuel selon le contrat et les règles applicables.")]},
        ],
    },
    "/conseils": {
        "layout": "guide", "image": "conseils/guide-pratique-entreprise.jpg", "alt": "Une professionnelle consulte un guide pour préparer ses questions sur l’assurance de son entreprise.",
        "title": "Conseils en assurance professionnelle : comprendre et comparer | Comparateur Pro",
        "description": "Prix, obligations, prévention et choix d’un contrat : consultez des repères pour préparer votre recherche d’assurance professionnelle.",
        "sections": [
            {"type": "copy", "title": "Des repères pour poser les bonnes questions", "lead": "Les guides présentent des notions générales pour mieux comprendre les contrats et préparer une demande. Ils ne remplacent pas une lecture des conditions d’assurance ni un conseil adapté à votre situation.", "paragraphs": ["Les obligations et garanties varient selon l’activité, les textes en vigueur et les propositions de chaque assureur. Pour toute question juridique ou fiscale, consultez une source officielle ou un professionnel compétent.", "Utilisez les guides pour repérer les termes à vérifier, puis confirmez les réponses dans les documents contractuels."]},
            {"type": "list", "title": "Parcourir les sujets", "items": ["Comprendre les facteurs qui font varier une cotisation, sans tarif inventé.", "Distinguer responsabilité professionnelle et protection des biens.", "Vérifier les obligations selon les métiers et les textes applicables.", "Préparer des mesures de prévention adaptées au risque réel de l’entreprise."]},
            {"type": "table", "title": "Choisir un guide selon la question", "headers": ["Question de départ", "Repère utile"], "rows": [["Quelles assurances peuvent être obligatoires ?", "Partir du métier et vérifier les textes applicables auprès de sources officielles."], ["Pourquoi les prix diffèrent-ils ?", "Comparer les facteurs déclarés, les garanties et les conditions sans présumer d’un montant."], ["RC Pro ou multirisque ?", "Distinguer les responsabilités professionnelles des biens et événements couverts."], ["Comment prévenir les risques ?", "Repérer les situations de travail, lieux, outils et mesures adaptées à l’activité."]], "compact": True},
            {"type": "steps", "title": "Utiliser un guide efficacement", "steps": ["Choisir le sujet qui correspond à la question rencontrée.", "Relever les éléments généraux à vérifier dans sa propre situation.", "Consulter les sources officielles ou professionnelles lorsque le sujet est réglementaire.", "Confirmer garanties et modalités dans les documents de l’assureur."]},
            {"type": "links", "title": "Accéder aux guides", "items": [
                {"route": "/conseils/assurances-obligatoires", "label": "Assurances obligatoires", "description": "Méthode pour vérifier les règles propres à son activité."},
                {"route": "/conseils/prix-assurance-pro", "label": "Prix d’une assurance professionnelle", "description": "Facteurs qui peuvent influencer une proposition, sans tarif inventé."},
                {"route": "/conseils/rc-pro-ou-multirisque", "label": "RC Pro ou multirisque ?", "description": "Repères pour distinguer responsabilités et protection des biens."},
                {"route": "/conseils/prevention-risques", "label": "Prévention des risques", "description": "Pistes générales à adapter aux situations de travail."}
            ]},
            {"type": "criteria", "title": "À garder en tête", "items": ["Les guides donnent des repères généraux, pas une décision juridique ou assurantielle.", "Les textes et leurs effets doivent être vérifiés à la date et selon l’activité concernée.", "Les définitions, limites et exclusions du contrat écrit prévalent sur les intitulés généraux.", "Aucun prix, niveau de garantie ou résultat de demande n’est garanti par cette rubrique."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Les guides remplacent-ils l’avis d’un professionnel ?", "Non. Ils aident à préparer les questions; la situation doit être vérifiée auprès des sources compétentes et de l’assureur concerné."), ("Les pages indiquent-elles toutes les offres disponibles ?", "Non. Elles présentent des repères et des parcours existants, sans comparaison exhaustive du marché.")]},
        ],
    },
    "/contact": {
        "layout": "journey", "image": "contact/orienter-une-demande.jpg", "alt": "Une professionnelle consulte les informations du service et organise les prochaines étapes de sa demande.",
        "title": "Devis et contact : choisir le bon parcours | Comparateur Pro",
        "description": "Accédez aux parcours de demande, de rappel ou de diagnostic selon l’assurance professionnelle que vous souhaitez étudier.",
        "sections": [
            {"type": "copy", "title": "Choisir la démarche correspondant à votre besoin", "lead": "Les parcours du site ont des destinations différentes. Sélectionnez une page correspondant au sujet recherché et lisez les informations affichées avant de transmettre des coordonnées.", "paragraphs": ["Selon le parcours, une demande peut être mise en relation avec un assureur partenaire. Les conditions, propositions et décisions relèvent de l’assureur qui étudie le dossier.", "Aucun devis instantané ni souscription directe n’est proposé par Comparateur Pro. Les pages disponibles ne représentent pas toutes les assurances du marché."]},
            {"type": "list", "title": "Avant d’envoyer une demande", "items": ["Décrivez votre activité et le besoin à examiner.", "Vérifiez les informations et coordonnées requises dans le parcours.", "Lisez les destinataires et modalités de transmission affichés avant l’envoi.", "Pour une question sur un contrat existant ou un sinistre, contactez l’assureur qui le gère."]},
            {"type": "links", "title": "Choisir un parcours", "items": [
                {"route": "/contact/devis", "label": "Préparer une demande de devis", "description": "Repérer les informations utiles et les modalités du parcours."},
                {"route": "/contact/rappel", "label": "Consulter le parcours de rappel", "description": "Vérifier les disponibilités et le destinataire affichés avant l’envoi."},
                {"route": "/contact/diagnostic-assurances", "label": "Structurer un diagnostic de besoins", "description": "Rassembler les éléments utiles sans présumer d’une recommandation ou d’une offre."}
            ]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("La demande engage-t-elle une souscription ?", "Non. Une demande de mise en relation ne constitue pas une souscription; les contrats relèvent des assureurs."), ("Comparateur Pro présente-t-il toutes les offres du marché ?", "Non. Les parcours couvrent uniquement les possibilités indiquées et ne constituent pas une comparaison exhaustive."), ("Qui répond sur un contrat déjà souscrit ?", "L’assureur ou l’intermédiaire qui gère le contrat est l’interlocuteur pour ses garanties, documents et sinistres.")]},
        ],
    },
    "/informations": {
        "layout": "guide", "image": "informations/centre-informations.jpg", "alt": "Un bureau organisé rassemble des dossiers sur le fonctionnement du service, les partenaires et les règles d’information.",
        "title": "Informations sur Comparateur Pro et son fonctionnement | Comparateur Pro",
        "description": "Comprenez le rôle du service et consultez les informations publiques à vérifier sur son éditeur, ses partenaires et ses modalités.",
        "sections": [
            {"type": "copy", "title": "Comprendre le service et ses limites", "lead": "Comparateur Pro est un service de mise en relation pour certaines demandes d’assurance professionnelle. Il n’est pas un assureur et ne fixe pas les conditions des contrats.", "paragraphs": ["Les assureurs partenaires étudient les demandes et déterminent leurs propres offres, garanties et conditions. Les parcours, destinataires et informations à communiquer doivent être précisés sur chaque page concernée.", "Les informations juridiques, de confidentialité et de transparence nécessitent une validation par le responsable compétent avant publication."]},
            {"type": "list", "title": "Les informations à consulter", "items": ["Fonctionnement du service et étapes de la mise en relation.", "Rôle des assureurs et éléments de transparence sur les partenaires.", "Informations relatives aux données, cookies et réclamations.", "Identité de l’éditeur et coordonnées, à confirmer dans les mentions validées."]},
            {"type": "links", "title": "Explorer les rubriques d’information", "items": [
                {"route": "/informations/qui-sommes-nous", "label": "Qui sommes-nous ?", "description": "Comprendre le rôle du service et les informations à valider sur son éditeur."},
                {"route": "/informations/fonctionnement", "label": "Comment fonctionne le service ?", "description": "Parcourir les étapes possibles d’une demande et les rôles concernés."},
                {"route": "/informations/partenaires-transparence", "label": "Partenaires et transparence", "description": "Repérer les informations à fournir sur les partenaires et les mises en relation."},
                {"route": "/informations/confidentialite", "label": "Confidentialité", "description": "Consulter les éléments à vérifier avant toute transmission de données."},
                {"route": "/informations/cookies", "label": "Cookies", "description": "Retrouver les informations qui doivent correspondre aux traceurs réellement utilisés."},
                {"route": "/informations/mentions-legales", "label": "Mentions légales", "description": "Voir les éléments d’identification à compléter et valider avant publication."}
            ]},
        ],
    },
    "/contact/devis": {
        "layout": "journey", "image": "contact/preparer-demande-assurance.jpg", "alt": "Une professionnelle prépare une demande en consultant son ordinateur et en prenant des notes.",
        "title": "Demander des devis d’assurance professionnelle | Comparateur Pro",
        "description": "Choisissez un parcours existant et préparez les informations sur votre activité avant une éventuelle transmission à un assureur partenaire.",
        "sections": [
            {"type": "copy", "title": "Un devis dépend de l’assurance recherchée", "lead": "La destination d’une demande dépend du produit et du parcours disponible. Sélectionnez une page correspondant à votre besoin afin de consulter les étapes et informations qui s’y appliquent.", "paragraphs": ["Les éléments demandés peuvent varier selon l’activité et l’assureur susceptible d’étudier la situation. Avant tout envoi, prenez connaissance des destinataires et de l’usage de vos coordonnées.", "Comparateur Pro ne fournit ni devis instantané, ni souscription directe, ni comparaison exhaustive de l’ensemble du marché."]},
            {"type": "steps", "title": "Avant de poursuivre", "steps": ["Choisissez une catégorie d’assurance ou une page liée à votre métier.", "Décrivez précisément l’activité, les biens et le besoin concernés.", "Consultez les informations de transmission et de confidentialité du parcours.", "L’assureur destinataire, s’il étudie la demande, précise ses propres conditions."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Une demande de devis garantit-elle une proposition ?", "Non. La transmission n’assure ni étude ni réponse; cela dépend du parcours et de l’assureur concerné."), ("La demande vaut-elle souscription ?", "Non. Une souscription implique des étapes et documents distincts auprès de l’assureur."), ("Quels documents transmettre ?", "Consultez la liste affichée dans le parcours et ne transmettez que les éléments demandés et utiles.")]},
        ],
    },
    "/contact/rappel": {
        "layout": "journey", "image": "contact/preparer-echange-telephone.jpg", "alt": "Une professionnelle note ses questions avant un éventuel échange au sujet de son besoin.",
        "title": "Demande de rappel pour une assurance professionnelle | Comparateur Pro",
        "description": "Consultez les modalités du parcours de rappel et vérifiez qui recevra votre demande avant de communiquer vos coordonnées.",
        "sections": [
            {"type": "copy", "title": "Vérifier les modalités du parcours", "lead": "Les modalités de rappel dépendent de la page ou du partenaire concerné. Consultez les informations présentées dans le parcours avant de transmettre vos coordonnées.", "paragraphs": ["Précisez le sujet de votre recherche, votre activité et toute échéance utile lorsque le parcours le demande. Ne transmettez que les informations nécessaires à la démarche choisie.", "La disponibilité d’un rappel, son délai et l’identité de son interlocuteur ne sont pas garantis par cette page; ils doivent être indiqués dans le parcours concerné."]},
            {"type": "list", "title": "À vérifier avant l’envoi", "items": ["Quel sujet ou besoin concerne votre demande ?", "À quelle organisation vos coordonnées seront-elles transmises ?", "Quelles sont les modalités et disponibilités affichées ?", "Où trouver l’information relative à l’usage des données ?"]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Quand serai-je rappelé ?", "Aucun délai n’est garanti ici. Fiez-vous uniquement aux disponibilités annoncées dans le parcours utilisé."), ("Qui peut me contacter ?", "L’identité du destinataire doit être indiquée dans le parcours avant l’envoi; vérifiez cette information avant de communiquer vos coordonnées."), ("Puis-je demander un rappel pour un sinistre ?", "Pour un sinistre ou un contrat en cours, contactez l’assureur ou le gestionnaire indiqué dans vos documents." )]},
        ],
    },
    "/contact/diagnostic-assurances": {
        "layout": "journey", "image": "contact/faire-le-point-sur-ses-assurances.jpg", "alt": "Une dirigeante examine des dossiers et organise les besoins d’assurance de son entreprise.",
        "title": "Diagnostic des besoins en assurance professionnelle | Comparateur Pro",
        "description": "Préparez votre recherche en décrivant activité, statut, locaux et besoins, puis vérifiez les informations avant toute transmission.",
        "sections": [
            {"type": "copy", "title": "Un diagnostic pour structurer la réflexion", "lead": "Un parcours de diagnostic aide à rassembler les informations utiles pour décrire une entreprise et les besoins qu’elle souhaite examiner. Il ne détermine pas les garanties ni ne remplace l’étude d’un assureur.", "paragraphs": ["Les réponses peuvent porter sur l’activité, la taille ou le statut, les locaux et les risques identifiés. Les besoins complémentaires doivent rester facultatifs et correspondre à la situation réelle.", "Avant de communiquer vos coordonnées, lisez les informations sur la transmission et les destinataires du parcours."]},
            {"type": "steps", "title": "Les étapes de préparation", "steps": ["Décrire l’activité exercée.", "Préciser la taille et le statut de l’entreprise.", "Repérer les locaux, les biens et les besoins à examiner.", "Séparer les besoins du dirigeant de ceux des salariés.", "Vérifier les destinataires et informations de confidentialité avant transmission."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Le diagnostic choisit-il automatiquement une garantie ?", "Non. Il sert à préparer une demande; les besoins et garanties doivent être étudiés au regard de votre situation et des offres proposées."), ("La demande implique-t-elle une souscription ?", "Non. Une mise en relation éventuelle n’est pas une souscription. Les contrats sont proposés et gérés par les assureurs.")]},
        ],
    },
    "/assistance/nous-contacter": {
        "layout": "journey", "image": "assistance/nous-contacter.jpg", "alt": "Une professionnelle trie ses questions entre celles qui concernent le service et celles qui relèvent de son contrat.",
        "title": "Contacter Comparateur Pro : fonctionnement du service | Comparateur Pro",
        "description": "Pour une question sur le service de mise en relation, retrouvez les repères de contact; pour un contrat ou un sinistre, écrivez à l’assureur.",
        "sections": [
            {"type": "copy", "title": "Contacter le bon interlocuteur", "lead": "Comparateur Pro peut répondre aux questions portant sur le fonctionnement du service et des parcours. Les garanties, documents contractuels et sinistres relèvent de l’assureur qui gère le contrat.", "paragraphs": ["Les coordonnées et modalités de contact doivent être celles qui ont été validées pour le service. Cette page ne publie pas de numéro, d’adresse ou d’horaires non confirmés.", "Si vous avez déjà un contrat, consultez vos documents pour retrouver les coordonnées de l’assureur ou de l’intermédiaire qui le gère."]},
            {"type": "list", "title": "Choisir le sujet de votre demande", "items": ["Question sur une demande ou sur la mise en relation : utilisez les coordonnées du service validées et affichées ici.", "Question sur une garantie, une attestation ou un sinistre : contactez l’assureur gestionnaire.", "Question sur les données transmises : consultez les mentions de confidentialité et les voies de contact indiquées."]},
            {"type": "steps", "title": "Préparer votre prise de contact", "steps": ["Identifier si la question concerne le service, un parcours ou un contrat assuré.", "Rassembler uniquement les références utiles déjà communiquées.", "Vérifier le destinataire et le canal de contact confirmé par le service ou l’assureur.", "Éviter d’envoyer des données sensibles avant d’avoir vérifié le destinataire et l’usage prévu."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Puis-je contacter Comparateur Pro pour un sinistre ?", "Non. Déclarez et suivez le sinistre auprès de l’assureur ou du gestionnaire indiqué dans le contrat."), ("Où trouver les coordonnées du service ?", "Utilisez uniquement les coordonnées effectivement publiées et validées sur le site ou communiquées dans votre parcours."), ("Que faire si ma demande concerne mes données ?", "Consultez la page de confidentialité validée et les voies de contact qui y sont indiquées.")]},
        ],
    },
}
