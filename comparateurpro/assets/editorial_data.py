"""Approved editorial content and route associations for the static site generator.

Route lists are limited to URLs in the first worksheet's approved inventory.
Journey details below are taken from the first three workbook sheets only.
"""

METIER_PRODUCT_LINKS = {
    "/metiers/btp": ["/assurances/rc-pro", "/assurances/construction", "/assurances/multirisque-pro"],
    "/metiers/commerces": ["/assurances/multirisque-pro/locaux-professionnels/local-commercial", "/assurances/rc-pro", "/assurances/multirisque-pro"],
    "/metiers/commerce-de-gros": ["/assurances/multirisque-pro/locaux-professionnels/entrepot", "/assurances/vehicules-pro/marchandises-transportees", "/assurances/rc-pro"],
    "/metiers/hotellerie-restauration": ["/assurances/multirisque-pro/locaux-professionnels/local-commercial", "/assurances/rc-pro", "/assurances/multirisque-pro"],
    "/metiers/artisanat": ["/assurances/rc-pro", "/assurances/multirisque-pro", "/assurances/vehicules-pro"],
    "/metiers/industrie": ["/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels", "/assurances/cyber", "/assurances/rc-pro"],
    "/metiers/services-conseil": ["/assurances/rc-pro", "/assurances/multirisque-pro/locaux-professionnels/bureaux", "/assurances/cyber"],
    "/metiers/sante-professions-liberales": ["/assurances/rc-pro", "/assurances/sante-prevoyance"],
    "/metiers/immobilier": ["/assurances/rc-pro", "/assurances/protection-juridique"],
    "/metiers/transport-logistique": ["/assurances/vehicules-pro", "/assurances/vehicules-pro/marchandises-transportees", "/assurances/rc-pro"],
    "/metiers/associations": ["/assurances/rc-pro", "/assurances/multirisque-pro"],
    "/metiers/agriculture": ["/assurances/rc-pro", "/assurances/multirisque-pro"],
    "/metiers/garages-automobile": ["/assurances/vehicules-pro", "/assurances/rc-pro", "/assurances/multirisque-pro/locaux-professionnels"],
    "/metiers/e-commerce": ["/assurances/cyber", "/assurances/multirisque-pro/materiel-marchandises", "/assurances/rc-pro"],
    "/metiers/franchises": ["/assurances/multirisque-pro", "/assurances/rc-pro", "/assurances/sante-prevoyance"],
    "/metiers/nettoyage": ["/assurances/rc-pro", "/assurances/vehicules-pro"],
    "/metiers/securite": ["/assurances/rc-pro", "/assurances/protection-juridique"],
    "/metiers/formation": ["/assurances/rc-pro", "/assurances/multirisque-pro/locaux-professionnels/bureaux"],
}

PROFILE_POINTS = {
    "/entreprises/micro-entrepreneurs": [
        "Votre statut et la nature de votre activité.",
        "Les responsabilités, locaux ou équipements liés à votre travail.",
        "Votre protection sociale et vos questions de retraite, à examiner séparément.",
    ],
    "/entreprises/creation-entreprise": [
        "La forme et la date de création de l’entreprise.",
        "L’activité exercée, les locaux et les équipements prévus.",
        "Les responsabilités et besoins de protection à examiner au démarrage.",
    ],
    "/entreprises/tpe-pme": [
        "Les activités, les sites et les biens de l’entreprise.",
        "Les besoins liés aux salariés et aux responsabilités de l’employeur.",
        "La situation du dirigeant, distincte des besoins collectifs de l’entreprise.",
    ],
    "/entreprises/eti-grandes-entreprises": [
        "Les différentes activités, implantations et organisations concernées.",
        "Les risques à examiner par site, équipe et opération.",
        "Les critères d’éligibilité et les périmètres réellement proposés par les assureurs.",
    ],
}

QUALIFICATION_POINTS = {
    "/contact/diagnostic-assurances": [
        "Votre activité.",
        "La taille et le statut de l’entreprise.",
        "Les locaux, les risques et les besoins que vous souhaitez examiner.",
        "Les coordonnées nécessaires et l’information relative à la transmission de la demande.",
    ],
    "/contact/devis": [
        "L’activité et le besoin concernés.",
        "Les éléments utiles pour comprendre votre situation.",
        "Les modalités de transmission qui doivent vous être présentées avant l’envoi.",
    ],
    "/contact/rappel": [
        "Le sujet de votre recherche et la page ou le parcours concerné.",
        "Les modalités de rappel affichées dans le parcours utilisé.",
        "Les informations relatives au destinataire de votre demande avant sa transmission.",
    ],
    "/assurances/multirisque-pro/locaux-professionnels": [
        "Le type de local : commerce, entrepôt, usine ou bureaux.",
        "Votre situation : propriétaire ou locataire.",
        "L’activité exercée dans les locaux.",
    ],
    "/assurances/sante-prevoyance/protection-sociale-collective": [
        "L’effectif de l’entreprise.",
        "Les besoins de santé et de prévoyance à étudier.",
        "L’échéance ou la date à laquelle vous souhaitez mettre en place la couverture.",
    ],
    "/assurances/sante-prevoyance": [
        "Votre statut de dirigeant ou d’indépendant.",
        "Les besoins de santé et de prévoyance que vous souhaitez examiner.",
        "La distinction entre protection sociale et préparation de la retraite.",
    ],
    "/besoins/changer-assurance-professionnelle": [
        "Le type de contrat actuel et votre activité.",
        "La raison de votre recherche et la date d’échéance.",
        "Les besoins que vous souhaitez réexaminer.",
    ],
    "/besoins/renouvellement-assurance-professionnelle": [
        "La date d’échéance et le type d’assurance concerné.",
        "Les changements intervenus dans votre activité ou votre entreprise.",
        "Les besoins que vous souhaitez renouveler ou réexaminer.",
    ],
    "/besoins/assurance-apres-resiliation": [
        "La situation et les éléments communiqués par l’assureur.",
        "La date de fin du contrat et le besoin à couvrir.",
        "Les critères d’acceptation des assureurs susceptibles d’étudier la demande.",
    ],
    "/besoins/assurance-multi-etablissements": [
        "Le nombre et le type de sites concernés.",
        "Les activités et risques présents sur chaque site.",
        "Les besoins liés aux locaux et aux équipements.",
    ],
    "/entreprises/creation-entreprise": PROFILE_POINTS["/entreprises/creation-entreprise"],
    "/conseils/prix-assurance-pro": [
        "L’activité, les risques déclarés et la taille de l’entreprise.",
        "Les locaux, les équipements et les biens à prendre en compte.",
        "Le périmètre, les limites et les franchises prévus par chaque contrat.",
    ],
}

GUIDE_CONTENT = {
    "/assurances/sante-prevoyance/loi-madelin": {
        "heading": "Comprendre le cadre avant de comparer",
        "intro": "Le dispositif Madelin concerne certains contrats de protection sociale des travailleurs non salariés. Les conditions et le traitement fiscal dépendent du contrat et de la situation de la personne.",
        "points": [
            "Distinguer santé, prévoyance et retraite : ces besoins ne répondent pas aux mêmes objectifs.",
            "Vérifier les conditions d’éligibilité et les plafonds applicables dans les textes officiels à jour.",
            "Ne pas confondre un contrat retraite Madelin existant et un plan d’épargne retraite individuel.",
        ],
        "note": "Les règles fiscales évoluent et nécessitent une validation au regard de votre situation. Ces repères ne constituent pas un conseil fiscal.",
        "source": ("Article 154 bis du Code général des impôts (Legifrance)", "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006307458"),
    },
    "/assurances/epargne-retraite/retraite-dirigeant": {
        "heading": "Situer les options de retraite",
        "intro": "La préparation de la retraite dépend notamment du statut du dirigeant, de ses contrats en cours et de son horizon. Le PER individuel est un sujet distinct des dispositifs collectifs de l’entreprise.",
        "points": [
            "Faire l’inventaire des dispositifs déjà détenus et de leurs conditions.",
            "Examiner les frais, les modalités de versement et les conditions de sortie de chaque contrat.",
            "Vérifier les conséquences fiscales avec un professionnel compétent avant toute décision.",
        ],
        "note": "Les anciens contrats et leurs éventuelles options ne sont pas interchangeables avec un nouveau contrat. Vérifiez les règles qui s’appliquent à votre situation.",
        "source": ("Repères fiscaux sur les contrats Madelin (impots.gouv.fr)", "https://www.impots.gouv.fr/particulier/questions/je-cotise-un-contrat-madelin-quel-est-mon-avantage-fiscal"),
    },
    "/conseils/assurances-obligatoires": {
        "heading": "Vérifier les règles liées à votre métier",
        "intro": "Les obligations d’assurance ne sont pas identiques d’une profession à l’autre. Leur applicabilité dépend de l’activité réellement exercée et des textes en vigueur.",
        "points": [
            "Identifier les activités et missions effectivement réalisées.",
            "Consulter les textes officiels et, si nécessaire, l’ordre ou l’organisation professionnelle concernée.",
            "Vérifier les exigences contractuelles de vos clients ou donneurs d’ordre séparément des obligations légales.",
        ],
        "note": "Cette page donne des repères généraux; elle ne remplace pas la vérification des règles applicables à votre activité.",
    },
    "/conseils/prix-assurance-pro": {
        "heading": "Ce qui peut faire varier une cotisation",
        "intro": "Il n’existe pas de tarif unique pour une assurance professionnelle. Les propositions dépendent des informations déclarées, du besoin étudié et des conditions de chaque assureur.",
        "points": [
            "La nature de l’activité et les risques déclarés.",
            "La taille de l’entreprise, les locaux, les biens ou les véhicules concernés.",
            "Le périmètre choisi, les plafonds, les franchises et les exclusions du contrat.",
        ],
        "note": "Comparateur Pro ne garantit ni tarif instantané ni comparaison exhaustive. Seul l’assureur précise ses conditions et son prix.",
    },
    "/conseils/rc-pro-ou-multirisque": {
        "heading": "Deux besoins à distinguer",
        "intro": "La responsabilité civile professionnelle porte sur les conséquences de dommages causés à des tiers dans le cadre défini au contrat. Une multirisque peut réunir plusieurs protections autour de l’activité ou des biens, selon les garanties retenues.",
        "points": [
            "Décrire les situations dans lesquelles votre activité peut causer un dommage à un tiers.",
            "Faire l’inventaire des locaux, matériels et marchandises à prendre en compte.",
            "Lire les exclusions, franchises et limites propres à chaque contrat : les deux protections ne se substituent pas automatiquement l’une à l’autre.",
        ],
        "note": "Les garanties varient selon les contrats et les assureurs. Vérifiez le périmètre exact des propositions reçues.",
    },
    "/conseils/prevention-risques": {
        "heading": "Trois angles pour faire le point",
        "intro": "La prévention commence par l’identification des situations de travail, des lieux et des équipements propres à l’activité.",
        "points": [
            "Locaux : accès, rangement, entretien et consignes adaptées à l’usage des espaces.",
            "Numérique : repérer les outils et données essentiels et prévoir les bons réflexes en cas d’incident.",
            "Mobilité : clarifier les déplacements professionnels, les véhicules utilisés et les règles d’usage.",
        ],
        "note": "Ces repères généraux ne remplacent pas une évaluation des risques adaptée à votre activité.",
    },
}

FAQ_ITEMS = [
    ("Les contrats couvrent-ils tous les mêmes situations ?", "Non. Le périmètre, les limites, exclusions et franchises sont définis dans chaque contrat et peuvent différer selon l’assureur."),
    ("Comparateur Pro est-il un assureur ?", "Non. Comparateur Pro facilite l’orientation d’une demande vers des assureurs partenaires; l’assureur présente les conditions et gère le contrat."),
    ("Puis-je obtenir un tarif instantanément ?", "Aucun tarif instantané n’est garanti. Un assureur doit étudier les informations de la demande et préciser ses conditions."),
    ("Qui gère un contrat ou un sinistre ?", "L’assureur qui porte le contrat, ou le gestionnaire qu’il désigne, répond aux questions liées au contrat et au sinistre."),
]

GLOSSARY_ITEMS = [
    ("Franchise", "Part ou montant qui peut rester à la charge de l’assuré lors d’un sinistre, selon les conditions du contrat."),
    ("Plafond", "Limite maximale de prise en charge prévue pour une garantie et une période données, selon le contrat."),
    ("Exclusion", "Situation, dommage ou activité que le contrat ne prend pas en charge dans les conditions indiquées."),
    ("Responsabilité civile", "Mécanisme qui peut intervenir lorsque la responsabilité de l’assuré est engagée pour un dommage causé à un tiers, dans les limites du contrat."),
]

SERVICE_COPY = {
    "/assistance/suivi-demande": {
        "heading": "Retrouver les repères de votre demande",
        "intro": "Comparateur Pro n’assure pas la gestion des contrats. Pour une demande déjà transmise, référez-vous aux informations reçues lors de votre démarche et aux coordonnées de l’assureur qui vous a contacté, le cas échéant.",
        "points": [
            "Conservez les éléments de confirmation ou les références qui vous ont été communiqués.",
            "Vérifiez si votre question porte sur la mise en relation ou sur un contrat déjà géré par un assureur.",
            "Pour les garanties, échéances et documents contractuels, contactez l’assureur responsable du contrat.",
        ],
    },
    "/assistance/qui-contacter-sinistre": {
        "heading": "Pour une déclaration ou un dossier de sinistre",
        "intro": "La déclaration, l’instruction du dossier et l’indemnisation relèvent de l’assureur qui gère votre contrat ou de son gestionnaire désigné.",
        "points": [
            "Consultez les coordonnées et délais indiqués dans votre contrat ou vos documents d’assurance.",
            "Préparez les références du contrat et les éléments utiles sur l’événement, conformément aux instructions de l’assureur.",
            "Comparateur Pro ne décide pas de l’indemnisation et ne gère pas le sinistre.",
        ],
    },
    "/assistance/attestations-contrats": {
        "heading": "À qui demander vos documents ?",
        "intro": "Les attestations et les exemplaires de contrat sont délivrés par l’assureur ou l’intermédiaire qui gère le contrat, et non par Comparateur Pro.",
        "points": [
            "Repérez le nom de l’assureur et les coordonnées figurant sur vos documents.",
            "Précisez le contrat ou l’activité concernée lorsque vous faites votre demande.",
            "Si vous n’avez pas encore de contrat, consultez les informations sur le fonctionnement de la mise en relation.",
        ],
    },
    "/assistance/nous-contacter": {
        "heading": "Choisir le bon interlocuteur",
        "intro": "Comparateur Pro répond aux questions portant sur son service et les demandes de mise en relation. Les questions relatives à un contrat ou à un sinistre relèvent de l’assureur qui le gère.",
        "points": [
            "Pour une demande déjà transmise, utilisez les références et les coordonnées communiquées dans les échanges reçus.",
            "Pour un contrat, une attestation ou un sinistre, adressez-vous à l’assureur concerné.",
            "Pour comprendre les étapes d’une demande, consultez la page de fonctionnement du service.",
        ],
    },
}

INFO_COPY = {
    "/informations/qui-sommes-nous": {
        "heading": "Un service d’orientation et de mise en relation",
        "intro": "Comparateur Pro aide les professionnels à préciser leur recherche et peut transmettre certaines demandes à des assureurs partenaires. Comparateur Pro n’est pas un assureur et ne conclut pas de contrat.",
        "points": ["Le service oriente une demande selon les informations communiquées.", "L’assureur décide s’il peut étudier le besoin et présente ses conditions.", "Les garanties et contrats relèvent de l’assureur."],
    },
    "/informations/fonctionnement": {
        "heading": "Les étapes d’une demande",
        "intro": "Le parcours aide à préciser une recherche d’assurance. Selon le parcours et les informations présentées, une demande peut être transmise à un assureur partenaire pour étude.",
        "points": ["Vous décrivez votre activité et le besoin concerné.", "Les informations et les destinataires doivent être précisés avant l’envoi.", "Un assureur partenaire peut ensuite étudier la demande et présenter ses conditions; la souscription et le contrat relèvent de lui."],
    },
    "/informations/partenaires-transparence": {
        "heading": "Savoir à qui une demande peut être transmise",
        "intro": "Une demande peut être étudiée par un ou plusieurs assureurs partenaires selon son objet et les informations communiquées. La transmission ne signifie pas que tous les assureurs du marché sont sollicités.",
        "points": ["Le périmètre des partenaires concernés doit être présenté de façon vérifiable.", "Les modalités de mise en relation et de rémunération doivent être décrites selon le fonctionnement réel du service.", "Les assureurs restent responsables de leurs offres, conditions et contrats."],
    },
    "/informations/mentions-legales": {
        "heading": "Éditeur et statut du service",
        "intro": "Comparateur Pro n’est pas un assureur. Les informations d’identification de l’éditeur et les mentions relatives à son statut doivent être complétées à partir de données vérifiées.",
        "points": ["Ne pas confondre le service de mise en relation avec l’assureur qui propose et gère un contrat.", "Les coordonnées de l’éditeur, de l’hébergeur et les mentions requises doivent être contrôlées avant publication."],
    },
    "/informations/confidentialite": {
        "heading": "Comprendre l’usage des informations communiquées",
        "intro": "Avant de transmettre une demande, la personne doit pouvoir comprendre quelles données sont recueillies, pourquoi elles sont utilisées et à qui elles peuvent être transmises.",
        "points": ["Les catégories de données, finalités, destinataires et durées de conservation doivent correspondre aux traitements réels.", "Les informations sur les droits et leur exercice doivent être confirmées par le responsable compétent.", "Ne communiquez que les informations demandées et utiles au parcours choisi."],
    },
    "/informations/cookies": {
        "heading": "Choix relatifs aux cookies",
        "intro": "Les informations et contrôles présentés ici doivent correspondre aux traceurs réellement utilisés sur le site et au dispositif de consentement en place.",
        "points": ["Identifier les traceurs et leurs finalités.", "Préciser les durées et les destinataires concernés.", "Permettre le choix et le retrait du consentement conformément au dispositif validé."],
    },
    "/informations/reclamations": {
        "heading": "Distinguer une réclamation sur le service et sur un contrat",
        "intro": "Une question sur la mise en relation concerne Comparateur Pro. Une réclamation portant sur les garanties, la gestion d’un contrat ou un sinistre doit être adressée à l’assureur concerné.",
        "points": ["Décrivez le service ou la demande concernée et conservez les références utiles.", "Pour une réclamation contractuelle, suivez la procédure indiquée par l’assureur.", "Les coordonnées, délais et voies de recours doivent être vérifiés avant publication."],
    },
    "/informations/accessibilite": {
        "heading": "Accéder aux contenus et services du site",
        "intro": "Les informations d’accessibilité doivent décrire les résultats d’une évaluation du site et les moyens de signaler une difficulté.",
        "points": ["Les constats doivent s’appuyer sur un audit représentatif des pages et parcours.", "Les améliorations et limites doivent être décrites sans déclarer une conformité non vérifiée.", "Un moyen de contact accessible doit être confirmé avant publication."],
    },
}

IMAGE_BY_ROUTE_PREFIX = [
    (("/informations/fonctionnement", "/informations/qui-sommes-nous", "/informations/partenaires-transparence", "/contact", "/assistance/nous-contacter", "/assistance/suivi-demande"), "illustrations/role-du-service.svg", "Schéma du rôle de la personne, de Comparateur Pro et de l’assureur dans une demande."),
    (("/informations/confidentialite", "/informations/cookies"), "illustrations/points-donnees.svg", "Schéma des questions à vérifier au sujet des données et de leur usage."),
    (("/informations/reclamations", "/assistance/qui-contacter-sinistre"), "illustrations/qui-contacter.svg", "Schéma d’orientation vers l’assureur pour un contrat ou un sinistre, et vers le service pour une question de fonctionnement."),
    (("/assistance/attestations-contrats",), "illustrations/qui-contacter.svg", "Schéma des interlocuteurs à contacter pour les contrats et attestations."),
    (("/informations/mentions-legales",), "illustrations/mentions-a-verifier.svg", "Liste des informations juridiques à vérifier avant publication."),
    (("/informations/accessibilite",), "illustrations/accessibilite-reperes.svg", "Repères de conception à contrôler lors d’un audit d’accessibilité."),
    (("/informations",), "illustrations/mentions-a-verifier.svg", "Liste des informations publiques à vérifier avant publication."),
    (("/assistance",), "illustrations/qui-contacter.svg", "Schéma des interlocuteurs à contacter selon la nature de la demande."),
    (("/assurances/rc-pro",), "assurances/consultant-projet.jpg", "Un consultant et une dirigeante examinent ensemble un dossier de projet dans un bureau professionnel."),
    (("/assurances/multirisque-pro/locaux-professionnels/local-commercial",), "metiers/commerce-boulangerie.jpg", "Deux professionnelles organisent la préparation du travail dans une boulangerie de quartier."),
    (("/assurances/multirisque-pro/locaux-professionnels/bureaux",), "assurances/bureaux-cabinet.jpg", "Des professionnels étudient le matériel et l’espace de leur cabinet."),
    (("/assurances/multirisque-pro/locaux-professionnels/entrepot",), "metiers/logistique-entrepot.jpg", "Deux salariés vérifient des informations dans un entrepôt de stockage."),
    (("/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels",), "metiers/industrie-production.jpg", "Des salariés contrôlent un équipement dans un atelier de production."),
    (("/assurances/multirisque-pro/locaux-professionnels/pno-professionnel",), "assurances/bureaux-cabinet.jpg", "Un local professionnel aménagé et prêt à accueillir une activité."),
    (("/assurances/multirisque-pro/locaux-professionnels",), "assurances/bureaux-cabinet.jpg", "Un espace de travail professionnel avec mobilier et équipements."),
    (("/assurances/multirisque-pro",), "assurances/bureaux-cabinet.jpg", "Deux professionnels examinent leur espace de travail et leurs équipements."),
    (("/assurances/construction",), "assurances/construction-chantier.jpg", "Des professionnels examinent un plan sur un chantier de rénovation."),
    (("/assurances/vehicules-pro",), "assurances/vehicule-utilitaire.jpg", "Un artisan range son matériel dans un véhicule utilitaire avant une intervention."),
    (("/assurances/cyber",), "assurances/cyber-activite.jpg", "Une cheffe d’entreprise vérifie un incident informatique avec un collègue."),
    (("/assurances/sante-prevoyance/protection-sociale-collective",), "assurances/equipe-salaries.jpg", "Des salariés échangent au début de leur journée dans un atelier professionnel."),
    (("/assurances/sante-prevoyance",), "assurances/dirigeante-retraite.jpg", "Une dirigeante indépendante réfléchit à ses besoins dans son bureau."),
    (("/assurances/protection-sociale",), "assurances/equipe-salaries.jpg", "Une équipe échange sur l’organisation du travail dans son atelier."),
    (("/assurances/epargne-retraite",), "assurances/dirigeante-retraite.jpg", "Une dirigeante examine ses projets à long terme dans son espace de travail."),
    (("/assurances/protection-juridique",), "assurances/bureaux-cabinet.jpg", "Des professionnels étudient des documents de travail dans un bureau indépendant."),
    (("/assurances/activite-professionnelle",), "assurances/equipe-salaries.jpg", "Des collaborateurs organisent leur journée dans un atelier professionnel."),
    (("/metiers/btp",), "metiers/batiment-artisan.jpg", "Deux professionnels du bâtiment consultent un plan dans un atelier."),
    (("/metiers/commerces",), "metiers/commerce-boulangerie.jpg", "Deux professionnelles préparent le travail dans une boulangerie."),
    (("/metiers/hotellerie-restauration",), "metiers/hotellerie-restauration.jpg", "Deux salariés coordonnent la préparation du service dans une cuisine de restaurant."),
    (("/metiers/artisanat",), "metiers/artisan-atelier.jpg", "Une artisane façonne une pièce dans son atelier de travail."),
    (("/metiers/commerce-de-gros",), "metiers/logistique-entrepot.jpg", "Des professionnels vérifient des informations dans un entrepôt."),
    (("/metiers/industrie",), "metiers/industrie-production.jpg", "Des salariés contrôlent un équipement dans un atelier de production."),
    (("/metiers/services-conseil",), "assurances/consultant-projet.jpg", "Un consultant et une dirigeante examinent un dossier de projet."),
    (("/metiers/sante-professions-liberales",), "assurances/bureaux-cabinet.jpg", "Des professionnels échangent autour de documents dans leur cabinet."),
    (("/metiers/immobilier",), "assurances/bureaux-cabinet.jpg", "Des professionnels étudient des documents dans leur espace de travail."),
    (("/metiers/transport-logistique",), "metiers/logistique-entrepot.jpg", "Deux salariés vérifient des informations dans un entrepôt."),
    (("/metiers/agriculture",), "metiers/exploitation-agricole.jpg", "Une agricultrice vérifie un équipement dans sa cour d’exploitation."),
    (("/assurances",), "equipe/equipe-dirigeants.jpg", "Une petite équipe échange autour d’un plan dans son espace de travail."),
    (("/metiers/associations",), "equipe/equipe-dirigeants.jpg", "Des membres d’une petite équipe échangent autour d’un projet collectif."),
    (("/metiers/garages-automobile",), "assurances/vehicule-utilitaire.jpg", "Un professionnel charge du matériel dans son véhicule utilitaire."),
    (("/metiers/e-commerce",), "metiers/logistique-entrepot.jpg", "Des salariés contrôlent la préparation de marchandises dans un entrepôt."),
    (("/metiers/franchises",), "metiers/commerce-boulangerie.jpg", "Une commerçante organise son activité dans son point de vente."),
    (("/metiers/nettoyage",), "metiers/batiment-artisan.jpg", "Un professionnel prépare son matériel avant une intervention sur site."),
    (("/metiers/securite",), "metiers/industrie-production.jpg", "Des professionnels vérifient un équipement sur leur lieu de travail."),
    (("/metiers/formation",), "assurances/bureaux-cabinet.jpg", "Des professionnels préparent une session de travail dans leurs locaux."),
    (("/entreprises/creation-entreprise",), "entreprises/creation-entreprise-ouverture-local.jpg", "Une créatrice visite un local encore vide avant d’y installer son activité."),
    (("/entreprises/micro-entrepreneurs",), "entreprises/micro-entrepreneur-atelier-creation.jpg", "Une indépendante fabrique des pièces dans son petit atelier de création."),
    (("/entreprises/tpe-pme",), "entreprises/tpe-pme-equipe-atelier.jpg", "La dirigeante d’une petite entreprise examine une pièce avec son équipe d’atelier."),
    (("/entreprises/eti-grandes-entreprises",), "entreprises/eti-groupe-cartographie-risques.jpg", "Des responsables d’une grande entreprise examinent une cartographie abstraite des risques."),
    (("/besoins/changer-assurance-professionnelle",), "besoins/changement-assurance-comparaison.jpg", "Une dirigeante compare les documents de son contrat actuel avec une autre proposition à étudier."),
    (("/besoins/renouvellement-assurance-professionnelle",), "besoins/renouvellement-echeance-calendrier.jpg", "Une dirigeante note une échéance sur son calendrier à côté des documents du contrat."),
    (("/besoins/assurance-apres-resiliation",), "besoins/resiliation-courrier-preparer-suite.jpg", "Un chef d’entreprise examine un courrier reçu et prépare les prochaines questions à poser."),
    (("/besoins/assurance-multi-etablissements",), "besoins/assurance-multi-sites-cartographie.jpg", "Une responsable d’exploitation examine une carte de plusieurs sites d’entreprise."),
    (("/besoins",), "besoins/choisir-parcours-besoin.jpg", "Une cheffe d’entreprise trie des dossiers pour identifier le parcours adapté à sa situation."),
    (("/conseils/assurances-obligatoires",), "conseils/verification-obligations-activite.jpg", "Une entrepreneuse vérifie des informations professionnelles sur son ordinateur et dans un dossier."),
    (("/conseils/prix-assurance-pro",), "conseils/cotisation-comparer-facteurs.jpg", "Un artisan examine des propositions d’assurance à côté de son outillage, sans montant affiché."),
    (("/conseils/rc-pro-ou-multirisque",), "conseils/rc-pro-biens-distinguer.jpg", "Une consultante explique la différence entre risques d’activité et biens d’entreprise."),
    (("/conseils/prevention-risques",), "conseils/prevention-visite-atelier.jpg", "Un responsable inspecte visuellement les zones de travail et les accès d’un atelier."),
    (("/conseils/faq", "/conseils/glossaire"), "assurances/bureaux-cabinet.jpg", "Des professionnels consultent des documents de travail."),
    (("/metiers",), "metiers/artisan-atelier.jpg", "Une artisane travaille dans son atelier."),
    (("/entreprises",), "entreprises/parcours-profil-entreprise.jpg", "Deux entrepreneurs organisent ensemble les étapes de leur projet d’entreprise."),
    (("/contact",), "illustrations/role-du-service.svg", "Schéma du rôle de Comparateur Pro dans une demande de mise en relation."),
    (("/conseils",), "conseils/guide-pratique-entreprise.jpg", "Une professionnelle consulte un guide pour préparer ses questions sur l’assurance de son entreprise."),
]
DEFAULT_EDITORIAL_IMAGE = ("equipe/equipe-dirigeants.jpg", "Une petite équipe échange autour d’un plan dans son espace de travail.")

LEGAL_VALIDATION_ROUTES = {
    "/informations/mentions-legales",
    "/informations/confidentialite",
    "/informations/cookies",
    "/informations/reclamations",
    "/informations/accessibilite",
    "/informations/partenaires-transparence",
}
