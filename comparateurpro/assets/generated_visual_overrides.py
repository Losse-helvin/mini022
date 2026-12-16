"""Route-specific generated photo assignments.

Keep generated assets unique to their target route/section; all paths are relative
under ``comparateurpro/img``. Alt text describes only visible subjects.
"""

HERO_VISUALS = {
    "/assurances/activite-professionnelle": (
        "generated/activite-professionnelle-hero.jpg",
        "Une électricienne vérifie un tableau de commande dans un local professionnel avec la responsable du site.",
    ),
    "/assurances/multirisque-pro/materiel-marchandises": (
        "generated/materiel-marchandises-hero.jpg",
        "Un gérant de location audiovisuelle vérifie du matériel de prise de vue et des coffrets de transport dans son atelier.",
    ),
    "/assurances/rc-pro": (
        "generated/rc-pro-client-mission.jpg",
        "Un consultant informatique et une cliente vérifient ensemble une installation réseau dans les locaux de l’entreprise.",
    ),
    "/assurances/rc-pro/rc-exploitation": (
        "generated/rc-exploitation-intervention.jpg",
        "Un technicien contrôle une vitrine réfrigérée dans une épicerie pendant que la commerçante observe.",
    ),
    "/assurances/rc-pro/rc-dirigeants": (
        "generated/rc-dirigeants-gouvernance.jpg",
        "Trois membres de la direction étudient ensemble un schéma de gouvernance pendant une réunion.",
    ),
    "/assurances/multirisque-pro": (
        "generated/multirisque-equipment-workshop.jpg",
        "Deux professionnels examinent un outil sur un établi dans un atelier de fabrication.",
    ),
    "/assurances/multirisque-pro/perte-exploitation": (
        "generated/perte-exploitation-continuite.jpg",
        "Une responsable d’atelier et un technicien vérifient les équipements et préparent la continuité de l’activité.",
    ),
    "/metiers/btp/plombier": (
        "generated/metier-plombier-installation.jpg",
        "Un plombier ajuste les raccords d’un évier en rénovation sous le regard de sa cliente.",
    ),
    "/assurances/multirisque-pro/locaux-professionnels/local-commercial": (
        "generated/local-commercial-boutique.jpg",
        "Une commerçante et un collègue parcourent une boutique de décoration et ses rayons.",
    ),
    "/metiers/sante-professions-liberales/professionnels-sante": (
        "generated/professionnel-sante-cabinet.jpg",
        "Une médecin prépare son cabinet de consultation et vérifie son stéthoscope et son tensiomètre.",
    ),
}

SECTION_VISUALS = {
    "/assurances/rc-pro": {
        "L’activité réelle compte plus que son intitulé": (
            "generated/rc-pro-activite-reelle.jpg",
            "Deux professionnels visitent et vérifient un local commercial en activité.",
        ),
    },
    "/assurances/rc-pro/rc-exploitation": {
        "Les situations à décrire ne se limitent pas au chantier": (
            "generated/rc-exploitation-client-premises.jpg",
            "Une employée de restauration sert un événement professionnel dans les locaux d’un client.",
        ),
    },
    "/": {
        "Que cherchez-vous à protéger ?": (
            "generated/home-business-needs.jpg",
            "Deux mécaniciens de vélo examinent un outil dans leur atelier de réparation.",
        ),
    },
    "/assurances": {
        "Choisir un sujet avant de choisir une formule": (
            "generated/assurances-workshop-risk-review.jpg",
            "Un garagiste et un technicien examinent les équipements et le véhicule dans un atelier automobile.",
        ),
    },
    "/assurances/activite-professionnelle": {
        "Partir des opérations réellement exercées": (
            "generated/activite-operations-intervention.jpg",
            "Un serrurier intervient sur une porte commerciale pendant que la responsable du magasin observe.",
        ),
        "Préparer une comparaison exploitable": (
            "generated/activite-comparison-stock.jpg",
            "Une épicière et un collègue vérifient les stocks et un réfrigérateur dans leur commerce.",
        ),
    },
    "/assurances/multirisque-pro": {
        "Construire l’inventaire des besoins": (
            "generated/multirisque-inventory-workshop.jpg",
            "Un menuisier recense les machines, outils et matériaux de son atelier.",
        ),
    },
    "/assurances/multirisque-pro/perte-exploitation": {
        "Les dépendances numériques peuvent aussi compter dans l’analyse": (
            "generated/perte-exploitation-digital-dependency.jpg",
            "Une gérante d’imprimerie et un technicien examinent un routeur de secours dans l’atelier.",
        ),
        "Les éléments à décrire": (
            "generated/perte-exploitation-inventory-checklist.jpg",
            "Une responsable de cuisine vérifie le matériel de froid et les éléments utiles à la continuité de son activité.",
        ),
    },
    "/assurances/multirisque-pro/materiel-marchandises": {
        "Les biens peuvent changer de lieu au fil d’une journée": (
            "generated/materiel-transport-client.jpg",
            "Un technicien sécurise des coffrets de matériel dans un utilitaire avant de rejoindre un client.",
        ),
    },
}
