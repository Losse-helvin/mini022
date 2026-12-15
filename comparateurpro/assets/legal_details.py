"""Expanded, deliberately validation-aware copy for regulatory and FAQ pages."""

LEGAL_DETAILS = {
    "/assurances/sante-prevoyance/loi-madelin": {
        "layout": "guide", "image": "assurances/dirigeante-retraite.jpg", "alt": "Une dirigeante indépendante examine ses contrats et ses projets à long terme.",
        "title": "Loi Madelin : contrats, conditions et repères fiscaux | Comparateur Pro",
        "description": "Contrats Madelin, conditions fiscales et PER individuel : distinguez les sujets et vérifiez les règles applicables à votre situation.",
        "sections": [
            {"type": "copy", "title": "Comprendre le cadre sans confondre les contrats", "lead": "Le dispositif dit « Madelin » concerne certains contrats de protection sociale des travailleurs non salariés. L’éligibilité, les plafonds et le traitement fiscal dépendent des textes en vigueur, du contrat et de la situation de la personne.", "paragraphs": ["Santé, prévoyance et retraite répondent à des objectifs différents. Les anciens contrats retraite Madelin en cours doivent être distingués d’un plan d’épargne retraite individuel; les règles et options ne sont pas interchangeables.", "Avant toute démarche, vérifiez le contrat détenu, les versements déjà réalisés et les conditions fiscales avec une source officielle ou un professionnel compétent. Cette page ne constitue pas un conseil fiscal personnalisé."]},
            {"type": "list", "title": "Points à vérifier", "items": ["Votre statut et les critères d’éligibilité applicables.", "La nature du contrat : santé, prévoyance ou retraite.", "Les plafonds, justificatifs et conditions en vigueur.", "Les options de transfert ou de sortie, si un ancien contrat est concerné."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("Un contrat Madelin est-il la même chose qu’un PER individuel ?", "Non. Distinguez les dispositifs et examinez les règles propres au contrat existant et au produit envisagé."), ("Les cotisations sont-elles toujours déductibles ?", "Le traitement fiscal dépend des textes, du statut, du contrat et des plafonds applicables. Vérifiez votre situation avec une source officielle."), ("Puis-je transférer un ancien contrat ?", "Les possibilités et conséquences dépendent du contrat et des règles en vigueur. Obtenez une confirmation écrite avant toute décision.")]},
            {"type": "copy", "title": "Source officielle", "lead": "Consultez le texte en vigueur et faites valider son application à votre situation.", "paragraphs": [], "source": ("Article 154 bis du Code général des impôts — Légifrance", "https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000006307458"), "note": "Les informations fiscales et juridiques doivent être revues avant publication. Elles ne remplacent pas un conseil professionnel."},
        ],
    },
    "/conseils/faq": {
        "layout": "guide", "image": "assurances/bureaux-cabinet.jpg", "alt": "Des professionnels consultent des documents de travail dans leur bureau.",
        "title": "FAQ assurance professionnelle : contrats, devis et garanties | Comparateur Pro",
        "description": "Réponses générales aux questions sur les assurances professionnelles, la comparaison des contrats et le fonctionnement de Comparateur Pro.",
        "sections": [
            {"type": "copy", "title": "Des réponses générales, à rapprocher de votre contrat", "lead": "Les termes et garanties varient selon les contrats. Ces réponses aident à préparer une recherche; elles ne remplacent pas les documents de l’assureur ni un avis adapté à votre activité.", "paragraphs": ["Pour une situation précise, consultez la proposition, les conditions générales et particulières et demandez à l’assureur de confirmer les points importants." ]},
            {"type": "faq", "title": "Questions sur les contrats et les garanties", "items": [("Une assurance professionnelle couvre-t-elle tout risque ?", "Non. Chaque contrat définit les événements, activités, limites, franchises et exclusions applicables."), ("Les garanties sont-elles identiques d’un assureur à l’autre ?", "Non. Comparez les termes écrits et les conditions plutôt que les intitulés commerciaux."), ("Comment savoir si une assurance est obligatoire ?", "Les obligations dépendent de l’activité, des textes et parfois du rôle de l’entreprise. Vérifiez les sources officielles et professionnelles."), ("Le prix suffit-il à choisir ?", "Non. Mettez en regard garanties, limites, franchises, exclusions, obligations et coût."), ("Comparateur Pro est-il un assureur ?", "Non. Le service peut mettre certaines demandes en relation avec des assureurs partenaires; les contrats et conditions relèvent des assureurs."), ("Un devis est-il instantané ?", "Aucun devis instantané n’est promis. La réponse éventuelle dépend du parcours et de l’assureur qui étudie la demande.")]},
        ],
    },
    "/informations/qui-sommes-nous": {
        "layout": "guide", "image": "illustrations/role-du-service.svg", "alt": "Schéma du rôle de Comparateur Pro entre la personne et l’assureur.",
        "title": "Qui est Comparateur Pro ? Rôle et fonctionnement du service",
        "description": "Comparateur Pro facilite certaines mises en relation entre demandes d’assurance professionnelle et assureurs partenaires; il n’est pas assureur.",
        "sections": [
            {"type": "copy", "title": "Un service d’orientation et de mise en relation", "lead": "Comparateur Pro aide les professionnels à préciser une demande d’assurance et peut la transmettre à des assureurs partenaires selon le parcours suivi.", "paragraphs": ["Le service ne fixe pas les garanties, les tarifs ni les conditions d’acceptation. Les assureurs étudient les demandes, présentent leurs offres éventuelles et gèrent les contrats.", "L’identité juridique, les coordonnées de l’éditeur et les informations de publication doivent être confirmées par le responsable du site avant mise en ligne."]},
            {"type": "list", "title": "Ce que le service fait et ne fait pas", "items": ["Oriente vers des pages selon le métier, l’entreprise ou le besoin.", "Peut faciliter la transmission d’une demande aux partenaires concernés.", "N’est pas un assureur et ne souscrit pas de contrat pour le visiteur.", "Ne promet ni devis instantané, ni comparaison exhaustive, ni acceptation d’un dossier." ]},
            {"type": "criteria", "title": "Informations à compléter avant publication", "items": ["Dénomination et statut de l’éditeur.", "Coordonnées de contact et responsable de publication.", "Rôle juridique exact du service et nature des mises en relation.", "Informations vérifiées sur les partenaires et éventuels liens commerciaux."], "note": "Ces éléments ne sont pas inventés ici : ils doivent être fournis et validés par le propriétaire du service."},
        ],
    },
    "/informations/fonctionnement": {
        "layout": "guide", "image": "illustrations/role-du-service.svg", "alt": "Schéma des étapes entre une demande, le service de mise en relation et un assureur.",
        "title": "Comment fonctionne Comparateur Pro ? | Mise en relation assurance",
        "description": "Comprenez les étapes d’une demande et le rôle respectif de Comparateur Pro et des assureurs partenaires.",
        "sections": [
            {"type": "steps", "title": "Les grandes étapes d’une demande", "steps": ["Vous choisissez un sujet et décrivez votre activité et votre besoin.", "Le parcours affiche les informations nécessaires et les destinataires concernés avant l’envoi.", "Selon le parcours et les critères des partenaires, une demande qualifiée peut leur être transmise.", "L’assureur décide s’il étudie la demande et précise ses propres offres et conditions."]},
            {"type": "copy", "title": "Le rôle de chaque intervenant", "lead": "Comparateur Pro facilite l’orientation et la mise en relation; il n’est pas un assureur. Les assureurs partenaires restent responsables de l’étude, des offres et des contrats.", "paragraphs": ["La transmission d’une demande ne vaut ni devis, ni acceptation, ni souscription. Les modalités, destinataires et informations de confidentialité doivent être consultés dans le parcours utilisé.", "Le fonctionnement détaillé et les coordonnées de l’éditeur doivent être confirmés dans les mentions approuvées avant publication."]},
            {"type": "faq", "title": "Questions fréquentes", "items": [("La demande garantit-elle une réponse d’un assureur ?", "Non. L’étude dépend des critères et disponibilités des partenaires; aucune réponse ou délai n’est garanti."), ("Comparateur Pro gère-t-il mon contrat ?", "Non. Les contrats et leur gestion relèvent de l’assureur auprès duquel ils sont souscrits."), ("Le site compare-t-il tout le marché ?", "Aucune comparaison exhaustive n’est promise. Le périmètre dépend des partenaires accessibles par le parcours.")]},
        ],
    },
    "/informations/partenaires-transparence": {
        "layout": "guide", "image": "illustrations/role-du-service.svg", "alt": "Schéma séparant le service d’orientation des assureurs qui établissent leurs offres.",
        "title": "Partenaires et transparence : rôle des assureurs | Comparateur Pro",
        "description": "Comprenez le rôle des assureurs partenaires et les informations de transparence à vérifier dans le parcours de mise en relation.",
        "sections": [
            {"type": "copy", "title": "Les offres et contrats relèvent des assureurs", "lead": "Comparateur Pro peut transmettre certaines demandes à des assureurs partenaires. Chaque assureur demeure responsable de l’étude du dossier, de ses offres, de ses conditions et de ses contrats.", "paragraphs": ["Le nombre de partenaires, les catégories proposées, les critères d’étude et les liens commerciaux doivent être présentés selon des informations effectivement vérifiées. Aucun classement ni comparatif exhaustif n’est revendiqué ici.", "Avant l’envoi d’une demande, consultez les informations précisant les destinataires du parcours et l’utilisation des coordonnées."]},
            {"type": "list", "title": "Transparence à assurer sur le site", "items": ["Identifier les partenaires réellement actifs pour chaque parcours.", "Expliquer les critères de référencement ou de transmission lorsque validés.", "Préciser les liens commerciaux, rémunérations ou classements s’ils existent.", "Distinguer clairement le service du rôle de l’assureur." ]},
            {"type": "copy", "title": "À valider avant publication", "lead": "Aucune liste de partenaires ni modalité de rémunération n’est ajoutée sans confirmation de l’entreprise.", "paragraphs": [], "note": "Faire approuver les noms, descriptions, liens et informations de transparence par le responsable compétent."},
        ],
    },
    "/informations/mentions-legales": {
        "layout": "guide", "image": "illustrations/mentions-a-verifier.svg", "alt": "Liste des informations juridiques qui nécessitent une vérification avant publication.",
        "title": "Mentions légales Comparateur Pro : informations à valider",
        "description": "Consultez les rubriques nécessaires aux mentions légales et faites confirmer l’identité de l’éditeur et les coordonnées avant publication.",
        "sections": [
            {"type": "copy", "title": "Les mentions doivent refléter l’éditeur réel", "lead": "Les mentions légales doivent identifier l’éditeur et les responsabilités de publication à partir d’informations exactes et validées. Elles ne peuvent pas être complétées par des données supposées.", "paragraphs": ["Le nom de la personne morale, son adresse, ses coordonnées, le responsable de publication et les informations relatives à l’hébergement doivent être fournis par l’entreprise et contrôlés avant mise en ligne.", "Le rôle de Comparateur Pro et la nature des services proposés doivent être décrits conformément au fonctionnement réellement autorisé." ]},
            {"type": "list", "title": "Éléments à rassembler", "items": ["Identité et adresse de l’éditeur.", "Responsable de la publication et moyens de contact.", "Coordonnées de l’hébergeur, après confirmation.", "Droits de propriété intellectuelle et informations sur les services, si applicables." ]},
            {"type": "copy", "title": "Validation requise", "lead": "Les informations juridiques de cette page restent à compléter par le responsable du site.", "paragraphs": [], "note": "Ne pas publier cette page comme définitive avant validation juridique et vérification des coordonnées."},
        ],
    },
    "/informations/confidentialite": {
        "layout": "guide", "image": "illustrations/points-donnees.svg", "alt": "Schéma des questions à comprendre sur les données, leur usage et leurs destinataires.",
        "title": "Politique de confidentialité Comparateur Pro | Données à valider",
        "description": "Comprenez les informations à vérifier sur les données collectées, leurs finalités, destinataires et durées de conservation.",
        "sections": [
            {"type": "copy", "title": "Décrire les traitements réellement effectués", "lead": "Une politique de confidentialité doit correspondre aux données recueillies et aux parcours effectivement utilisés. Les formulaires, destinataires, finalités et durées de conservation ne doivent pas être supposés.", "paragraphs": ["Avant publication, établissez l’inventaire des données demandées, l’objectif de chaque traitement, les personnes qui y accèdent, les transferts aux assureurs et les mesures de sécurité réellement déployées.", "Les droits, leur exercice, la base juridique et la durée de conservation doivent être confirmés par le responsable du traitement et un conseil compétent." ]},
            {"type": "list", "title": "Informations à documenter", "items": ["Catégories de données demandées dans chaque parcours.", "Finalités, base juridique et caractère obligatoire ou facultatif des champs.", "Destinataires, partenaires et éventuels transferts de données.", "Durées de conservation, droits des personnes et contact pour les exercer." ]},
            {"type": "copy", "title": "Information à valider avant publication", "lead": "Le texte définitif doit être aligné sur les traitements et consentements réellement mis en œuvre.", "paragraphs": [], "note": "Ne pas présenter ce contenu comme une politique de confidentialité complète avant validation juridique."},
        ],
    },
    "/informations/cookies": {
        "layout": "guide", "image": "illustrations/points-donnees.svg", "alt": "Repères à vérifier pour expliquer l’usage des cookies et autres traceurs.",
        "title": "Cookies Comparateur Pro : usage des traceurs à vérifier",
        "description": "Vérifiez l’inventaire des cookies, leurs finalités, durées et mécanismes de choix avant de publier une information sur les traceurs.",
        "sections": [
            {"type": "copy", "title": "Une page cookies doit refléter les outils réellement installés", "lead": "Les traceurs et mécanismes de consentement dépendent des scripts, services tiers et réglages du site. Aucun inventaire ne peut être inventé à partir du seul nom d’un outil.", "paragraphs": ["Avant publication, inspectez les technologies chargées sur chaque page, leurs finalités, leurs éditeurs, leurs durées et les éventuels transferts de données.", "Le mécanisme permettant d’accepter, refuser ou modifier un choix doit correspondre au comportement réellement disponible sur le site." ]},
            {"type": "list", "title": "Points à confirmer", "items": ["Liste des cookies et autres traceurs actifs.", "Finalités et fournisseurs concernés.", "Durées de conservation et éventuels transferts.", "Fonctionnement réel du bandeau et de la gestion des préférences." ]},
            {"type": "copy", "title": "Validation requise", "lead": "Cette page reste un cadre de vérification, pas une déclaration sur les traceurs actuels du site.", "paragraphs": [], "note": "Faire contrôler l’inventaire et les mécanismes de consentement par le responsable compétent avant mise en ligne."},
        ],
    },
    "/informations/reclamations": {
        "layout": "guide", "image": "illustrations/qui-contacter.svg", "alt": "Schéma distinguant les questions de service des réclamations qui relèvent de l’assureur.",
        "title": "Réclamation assurance professionnelle : interlocuteur et procédure | Comparateur Pro",
        "description": "Pour une réclamation sur un contrat ou un sinistre, identifiez l’assureur gestionnaire et vérifiez la procédure applicable.",
        "sections": [
            {"type": "copy", "title": "La réclamation dépend du sujet concerné", "lead": "Pour une garantie, une indemnisation ou la gestion d’un sinistre, l’interlocuteur est généralement l’organisme qui gère le contrat. Une question sur le parcours ou le fonctionnement du service de mise en relation relève d’un autre sujet.", "paragraphs": ["Consultez les conditions du contrat et les coordonnées de réclamation fournies par l’assureur. Les étapes, délais et possibilités de recours dépendent de l’organisme et de la situation.", "Les voies de recours et coordonnées de médiation ne sont pas renseignées ici sans validation des documents contractuels et de l’entité concernée." ]},
            {"type": "steps", "title": "Repères généraux", "steps": ["Identifiez si votre demande porte sur le service ou sur un contrat d’assurance.", "Rassemblez les références du contrat et les échanges précédents, s’ils existent.", "Adressez votre demande selon la procédure officielle de l’organisme concerné.", "Vérifiez les coordonnées, délais et voies de recours dans les documents applicables." ]},
            {"type": "copy", "title": "À valider avant publication", "lead": "Les contacts de réclamation, délais et voies de recours doivent être confirmés par l’entité compétente.", "paragraphs": [], "note": "Aucune durée de traitement ni médiation spécifique n’est promise dans cette page."},
        ],
    },
}
