"""Route-specific generated photo assignments.

Keep generated assets unique to their target route/section; all paths are relative
under ``comparateurpro/img``. Alt text describes only visible subjects.
"""

HERO_VISUALS = {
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
}
