#!/usr/bin/env python3
"""Build static HTML route files from the approved URLs inventory.

Run from anywhere with: python comparateurpro/assets/generate_pages.py
The generated site is plain static HTML; Python is not needed to host it.
"""
from __future__ import annotations

import csv
import html
import json
import posixpath
import shutil
from pathlib import Path

from business_content import PROFESSION_COPY, PROFESSION_POINTS, SECTOR_POINTS
from preview_content import PREVIEW_PAGES
from insurance_content import INSURANCE_DETAILS
from business_details import BUSINESS_DETAILS
from service_details import SERVICE_DETAILS
from legal_details import LEGAL_DETAILS
from p2_insurance_details import P2_INSURANCE_DETAILS
from p2_trade_details import P2_TRADE_DETAILS
from p2_remaining_details import P2_REMAINING_DETAILS
from editorial_data import (
    DEFAULT_EDITORIAL_IMAGE,
    FAQ_ITEMS,
    GLOSSARY_ITEMS,
    GUIDE_CONTENT,
    IMAGE_BY_ROUTE_PREFIX,
    INFO_COPY,
    LEGAL_VALIDATION_ROUTES,
    METIER_PRODUCT_LINKS,
    PROFILE_POINTS,
    QUALIFICATION_POINTS,
    SERVICE_COPY,
)
from generated_visual_overrides import HERO_VISUALS, SECTION_VISUALS

RICH_DETAILS = {**BUSINESS_DETAILS, **INSURANCE_DETAILS, **SERVICE_DETAILS, **LEGAL_DETAILS, **P2_INSURANCE_DETAILS, **P2_TRADE_DETAILS, **P2_REMAINING_DETAILS, **PREVIEW_PAGES}
NON_DIRECT_LEAD_ROUTES = {
    "/metiers/commerce-de-gros",
    "/metiers/hotellerie-restauration",
    "/metiers/hotellerie-restauration/restaurant",
    "/metiers/hotellerie-restauration/hotel",
    "/metiers/artisanat",
    "/metiers/artisanat/coiffure-esthetique",
    "/metiers/industrie",
    "/metiers/services-conseil",
    "/metiers/services-conseil/consultant",
    "/metiers/services-conseil/freelance-informatique",
    "/metiers/services-conseil/agence-communication",
    "/metiers/sante-professions-liberales",
    "/metiers/sante-professions-liberales/professionnels-sante",
    "/metiers/sante-professions-liberales/droit-chiffre",
    "/metiers/immobilier",
    "/metiers/immobilier/syndics-gestionnaires",
    "/metiers/transport-logistique",
    "/metiers/transport-logistique/taxi-vtc",
    "/metiers/associations",
    "/metiers/agriculture",
    "/metiers/garages-automobile",
    "/metiers/e-commerce",
    "/metiers/franchises",
    "/metiers/nettoyage",
    "/metiers/securite",
    "/metiers/formation",
    "/entreprises",
    "/entreprises/micro-entrepreneurs",
    "/entreprises/creation-entreprise",
    "/entreprises/tpe-pme",
    "/entreprises/eti-grandes-entreprises",
    "/besoins",
    "/besoins/changer-assurance-professionnelle",
    "/besoins/renouvellement-assurance-professionnelle",
    "/besoins/assurance-apres-resiliation",
    "/besoins/assurance-multi-etablissements",
    "/conseils",
    "/conseils/assurances-obligatoires",
    "/conseils/prix-assurance-pro",
    "/conseils/rc-pro-ou-multirisque",
    "/conseils/prevention-risques",
}
EDITORIAL_MOTION_ROUTES = {
    "/assurances/rc-pro/rc-dirigeants",
    "/assurances/rc-pro/rc-medicale",
    "/assurances/multirisque-pro",
    "/assurances/multirisque-pro/perte-exploitation",
    "/assurances/multirisque-pro/materiel-marchandises",
    "/assurances/multirisque-pro/locaux-professionnels",
    "/assurances/multirisque-pro/locaux-professionnels/local-commercial",
    "/assurances/multirisque-pro/locaux-professionnels/entrepot",
    "/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels",
    "/assurances/multirisque-pro/locaux-professionnels/bureaux",
    "/assurances/multirisque-pro/locaux-professionnels/pno-professionnel",
    "/assurances/construction",
    "/assurances/construction/decennale",
    "/assurances/construction/tous-risques-chantier",
    "/assurances/construction/dommages-ouvrage",
    "/assurances/vehicules-pro",
    "/assurances/vehicules-pro/auto-utilitaire",
    "/assurances/vehicules-pro/flotte-automobile",
    "/assurances/vehicules-pro/marchandises-transportees",
    "/assurances/cyber",
    "/assurances/protection-juridique",
    "/assurances/protection-sociale",
    "/assurances/sante-prevoyance",
    "/assurances/sante-prevoyance/loi-madelin",
    "/assurances/sante-prevoyance/sante-independants",
    "/assurances/sante-prevoyance/prevoyance-independants",
    "/assurances/sante-prevoyance/prevoyance-dirigeant",
    "/assurances/sante-prevoyance/protection-sociale-collective",
    "/assurances/sante-prevoyance/mutuelle-collective",
    "/assurances/sante-prevoyance/prevoyance-collective",
    "/assurances/epargne-retraite",
    "/assurances/epargne-retraite/retraite-dirigeant",
    "/assurances/epargne-retraite/per-individuel",
    "/assurances/epargne-retraite/gestion-patrimoine-dirigeants",
    "/assurances/epargne-retraite/epargne-salariale",
    "/assurances/epargne-retraite/retraite-collective",
    "/metiers",
    "/metiers/btp",
    "/metiers/btp/electricien",
    "/metiers/btp/macon",
    "/metiers/btp/peintre",
    "/metiers/commerces",
    "/metiers/commerces/boulangerie",
    "/metiers/commerces/commerce-alimentaire",
    "/metiers/sante-professions-liberales",
    "/metiers/sante-professions-liberales/professionnels-sante",
    "/metiers/sante-professions-liberales/droit-chiffre",
    "/metiers/immobilier",
    "/metiers/immobilier/syndics-gestionnaires",
    "/metiers/transport-logistique",
    "/metiers/transport-logistique/taxi-vtc",
    "/metiers/associations",
    "/metiers/agriculture",
    "/metiers/garages-automobile",
    "/metiers/e-commerce",
    "/metiers/franchises",
    "/metiers/nettoyage",
    "/metiers/securite",
    "/metiers/formation",
    "/entreprises",
    "/entreprises/micro-entrepreneurs",
    "/entreprises/creation-entreprise",
    "/entreprises/tpe-pme",
    "/entreprises/eti-grandes-entreprises",
    "/besoins",
    "/besoins/changer-assurance-professionnelle",
    "/besoins/renouvellement-assurance-professionnelle",
    "/besoins/assurance-apres-resiliation",
    "/besoins/assurance-multi-etablissements",
    "/conseils",
    "/conseils/assurances-obligatoires",
    "/conseils/prix-assurance-pro",
    "/conseils/rc-pro-ou-multirisque",
    "/conseils/prevention-risques",
}

REPO = Path(__file__).resolve().parents[2]
SITE = Path(__file__).resolve().parents[1]
INVENTORY = REPO / "urls.csv"
LOGO_SOURCE = REPO / "black_logo_comparateurpro-p-1080.png"
LOGO_TARGET = SITE / "img" / "black_logo_comparateurpro-p-1080.png"

NAV_ORDER = [
    "Assurances à comparer",
    "Votre métier",
    "Votre entreprise",
    "Votre besoin",
    "Conseils et ressources",
]
NAV_LABELS = {
    "Assurances à comparer": "Assurances professionnelles",
    "Votre métier": "Votre métier",
    "Votre entreprise": "Votre entreprise",
    "Votre besoin": "Votre besoin",
    "Conseils et ressources": "Conseils",
}
CTA_ROUTES = {
    "Demander des devis": "/contact/devis",
    "Envoyer ma demande": "#parcours-demande",
    "Être rappelé": "/contact/rappel",
    "Identifier mes besoins": "/contact/diagnostic-assurances",
    "Identifier mon besoin": "/contact/diagnostic-assurances",
    "Découvrir les offres TNS": "/assurances/sante-prevoyance",
    "Découvrir les solutions": "/assurances/epargne-retraite/per-individuel",
    "Découvrir le PER individuel": "/assurances/epargne-retraite/per-individuel",
    "Demander un rendez-vous": "/contact/rappel",
    "Être mis en relation": "/contact/devis",
    "Contacter mon assureur": "#contact-assureur",
    "Contacter Comparateur Pro": "/assistance/nous-contacter",
    "Découvrir les offres": "/assurances/activite-professionnelle",
    "Découvrir les offres adaptées": "/assurances",
    "Trouver des offres adaptées": "/assurances",
    "Trouver une assurance adaptée": "/assurances",
    "Lire les conseils": "/conseils/faq",
    "Voir les assurances": "/assurances",
    "Comprendre le service": "/informations/fonctionnement",
    "Nous contacter": "/assistance/nous-contacter",
}
CTA_ROUTE_OVERRIDES = {
    "/assurances/activite-professionnelle": "/contact/diagnostic-assurances",
    "/contact/devis": "/assurances",
    "/contact/rappel": "/assistance/nous-contacter",
    "/contact/diagnostic-assurances": "/contact/devis",
    "/assistance/qui-contacter-sinistre": "/informations/reclamations",
    "/assistance/attestations-contrats": "/informations/reclamations",
}
LP_BY_ROUTE = {
    "/assurances/sante-prevoyance": "https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/prevoyance-independants": "https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/prevoyance-dirigeant": "https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/sante-independants": "https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/loi-madelin": "https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/protection-sociale-collective": "https://www.comparateurpro.fr/protection-sociale-collective/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/mutuelle-collective": "https://www.comparateurpro.fr/protection-sociale-collective/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/prevoyance-collective": "https://www.comparateurpro.fr/protection-sociale-collective/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/metiers/services-conseil/consultant": "https://www.comparateurpro.fr/assurance-consultant-societe-conseil-v2/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/metiers/agriculture": "https://www.comparateurpro.fr/assurance/agriculteur?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
}
FORM_TYPES = {
    "Page catégorie / LP de lead",
    "Page offre / LP de lead",
    "Page offre / mise en relation",
    "Page intention / LP de lead",
    "Conversion",
}
PAGE_LAYOUTS = {
    "Page rubrique": "universe",
    "Page univers": "universe",
    "Page catégorie / LP de lead": "product",
    "Page offre / LP de lead": "product",
    "Page offre / mise en relation": "product",
    "Page secteur": "trade",
    "Page métier": "trade",
    "Page profil": "profile",
    "Page intention / LP de lead": "journey",
    "Guide": "guide",
    "Conversion": "journey",
    "Service": "guide",
    "Information": "guide",
}


def esc(value: str) -> str:
    return html.escape(value or "", quote=True)


def load_pages() -> list[dict[str, str]]:
    with INVENTORY.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def page_label(page: dict[str, str]) -> str:
    display_labels = {
        "/assurances": "Assurances professionnelles",
        "/contact": "Devis et contact",
        "/informations/fonctionnement": "Comment fonctionne le service ?",
    }
    if page.get("url_proposee") in display_labels:
        return display_labels[page["url_proposee"]]
    return next((page[key] for key in ("niveau_4", "niveau_3", "niveau_2", "niveau_1") if page.get(key)), "")


def visitor_copy(page: dict[str, str]) -> str:
    route = page["url_proposee"]
    kind = page.get("type_page", "")
    label = page_label(page)
    source = page.get("objectif_contenu", "")

    if route in PROFESSION_COPY:
        return PROFESSION_COPY[route]
    if route in GUIDE_CONTENT:
        return GUIDE_CONTENT[route]["intro"]
    if route in SERVICE_COPY:
        return SERVICE_COPY[route]["intro"]
    if route in INFO_COPY:
        return INFO_COPY[route]["intro"]

    fixed = {
        "/": "Comparez les assurances professionnelles à étudier selon votre activité, vos responsabilités, vos locaux et les personnes à protéger.",
        "/assurances": "Explorez les assurances professionnelles liées à votre activité, vos locaux, vos véhicules, vos responsabilités et votre protection sociale. Découvrez aussi les pistes autour de l’épargne et de la retraite.",
        "/assurances/activite-professionnelle": "Responsabilité civile, locaux, chantiers, véhicules, cyberrisques ou protection juridique : parcourez les protections à étudier selon votre activité.",
        "/assurances/protection-sociale": "Indépendant ou employeur : explorez les solutions de protection sociale individuelle et collective selon votre situation.",
        "/assurances/epargne-retraite": "Découvrez les sujets liés à la retraite du dirigeant, au PER individuel, à l’épargne salariale et à la gestion de patrimoine.",
        "/assurances/rc-pro": "Explorez les protections liées aux dommages causés à des tiers et aux risques de votre activité professionnelle.",
        "/assurances/multirisque-pro": "Une multirisque professionnelle peut réunir plusieurs protections pour votre activité, vos biens ou vos équipements. Les garanties varient selon les contrats.",
        "/assurances/multirisque-pro/locaux-professionnels": "Propriétaire ou locataire, trouvez des repères pour assurer un local commercial, un entrepôt, une usine ou des bureaux.",
        "/assurances/multirisque-pro/locaux-professionnels/local-commercial": "Boutique ou point de vente : examinez les protections liées au bâtiment, à la vitrine, aux marchandises, à l’incendie et au vol. Les garanties dépendent du contrat.",
        "/assurances/multirisque-pro/locaux-professionnels/entrepot": "Entrepôt ou plateforme logistique : faites le point sur le bâtiment, les stocks et les risques liés à l’incendie, selon les garanties du contrat.",
        "/assurances/multirisque-pro/locaux-professionnels/usine-locaux-industriels": "Site de production ou bâtiment industriel : examinez les équipements, les machines, l’incendie et les pertes d’exploitation, selon les garanties du contrat.",
        "/assurances/multirisque-pro/locaux-professionnels/bureaux": "Cabinet, agence ou bureau : pensez aux locaux, au mobilier, au matériel informatique et aux dégâts des eaux prévus par les garanties du contrat.",
        "/assurances/multirisque-pro/locaux-professionnels/pno-professionnel": "Propriétaire bailleur non occupant ? Le type de local et son usage aident à préciser les protections à examiner. Les solutions disponibles dépendent des assureurs.",
        "/assurances/multirisque-pro/perte-exploitation": "Explorez les protections qui peuvent concerner les conséquences d’une interruption d’activité. Les garanties et conditions varient selon les contrats.",
        "/assurances/multirisque-pro/materiel-marchandises": "Faites le point sur la protection de votre matériel professionnel et de vos marchandises, selon votre activité et les contrats.",
        "/assurances/construction": "Découvrez les assurances à examiner pour les chantiers, les ouvrages et les activités du bâtiment.",
        "/assurances/vehicules-pro": "Explorez les protections liées aux véhicules professionnels, aux flottes et aux marchandises transportées.",
        "/assurances/cyber": "Découvrez les risques numériques liés à votre activité et les protections à examiner selon votre situation.",
        "/assurances/protection-juridique": "Repérez les protections juridiques à envisager pour votre activité professionnelle.",
        "/assurances/sante-prevoyance": "Indépendant : explorez les sujets de santé et de prévoyance, ainsi que les repères sur la loi Madelin.",
        "/assurances/sante-prevoyance/protection-sociale-collective": "Employeur, faites le point sur les besoins de santé et de prévoyance de vos salariés, selon l’effectif et l’échéance de votre entreprise.",
        "/assurances/epargne-retraite/per-individuel": "Préparez votre recherche autour de la retraite individuelle et découvrez les repères sur le PER individuel.",
        "/assurances/epargne-retraite/gestion-patrimoine-dirigeants": "Dirigeant, explorez les questions liées à votre patrimoine et aux solutions qui peuvent correspondre à votre situation.",
        "/assurances/epargne-retraite/epargne-salariale": "Découvrez les pistes d’épargne salariale à étudier pour votre entreprise et vos collaborateurs.",
        "/assurances/epargne-retraite/retraite-collective": "Explorez les solutions de retraite collective et les conditions à examiner pour votre entreprise.",
        "/metiers": "Parcourez les secteurs d’activité et les métiers, puis découvrez les assurances à examiner selon votre activité.",
        "/metiers/btp": "Artisans, constructeurs et entreprises du BTP : explorez les protections à étudier selon votre activité et les risques rencontrés.",
        "/metiers/commerces": "Commerces, boutiques et points de vente : repérez les assurances liées à votre activité et à vos locaux.",
        "/metiers/commerce-de-gros": "Grossistes, distributeurs, importateurs et négociants : examinez les besoins liés aux entrepôts, aux stocks, aux marchandises transportées et à la responsabilité après livraison.",
        "/metiers/hotellerie-restauration": "Cafés, hôtels, restaurants et traiteurs : explorez les protections à examiner pour votre établissement et votre activité.",
        "/metiers/artisanat": "Ateliers et métiers artisanaux : découvrez les besoins liés à votre activité, à vos équipements et à vos locaux.",
        "/metiers/industrie": "Entreprises industrielles et manufacturières : examinez les besoins liés aux sites de production, aux machines, aux stocks, aux pertes d’exploitation, à la responsabilité et aux risques cyber.",
        "/metiers/services-conseil": "Prestations intellectuelles et activités numériques : explorez les besoins d’assurance liés à vos services, à vos locaux et à votre activité.",
        "/metiers/sante-professions-liberales": "Professions libérales : découvrez les questions d’assurance propres à votre métier et les protections à examiner.",
        "/metiers/immobilier": "Agents immobiliers et administrateurs de biens : explorez les besoins liés à votre responsabilité professionnelle et à votre activité.",
        "/metiers/transport-logistique": "Transporteurs, coursiers, taxis et VTC : repérez les besoins d’assurance liés à vos activités et à vos véhicules.",
        "/metiers/associations": "Découvrez les questions d’assurance liées aux activités et aux responsabilités de votre association.",
        "/metiers/agriculture": "Agriculteurs et exploitations agricoles : explorez les assurances professionnelles à examiner selon votre activité.",
        "/metiers/garages-automobile": "Garages et professionnels de l’automobile : explorez les besoins liés à la responsabilité, aux locaux et à votre activité.",
        "/metiers/e-commerce": "E-commerçants : examinez les besoins liés à la responsabilité, aux risques numériques, aux stocks et aux marchandises.",
        "/metiers/franchises": "Franchisé : explorez les besoins liés à votre activité, à vos responsabilités et à la protection sociale.",
        "/metiers/nettoyage": "Entreprises de nettoyage : découvrez les besoins liés à la responsabilité professionnelle et aux véhicules utilisés.",
        "/metiers/securite": "Entreprises de sécurité : repérez les questions de responsabilité et les risques propres à votre activité.",
        "/metiers/formation": "Organismes de formation : explorez les besoins liés à la responsabilité professionnelle et à vos locaux.",
        "/entreprises": "Création, activité indépendante, TPE, PME ou grande entreprise : découvrez des repères selon votre statut et la taille de votre organisation.",
        "/entreprises/micro-entrepreneurs": "Indépendant ou micro-entrepreneur, explorez les besoins liés à la protection de votre activité, à votre protection sociale et à votre retraite.",
        "/entreprises/creation-entreprise": "Vous créez votre entreprise ? Faites le point sur votre statut, votre activité, vos locaux et les assurances à examiner au démarrage.",
        "/entreprises/tpe-pme": "TPE ou PME, explorez les besoins liés à la protection de votre activité, de vos salariés et aux projets de retraite ou de patrimoine du dirigeant.",
        "/entreprises/eti-grandes-entreprises": "Repérez les sujets d’assurance à examiner selon les risques, l’activité et la taille de votre entreprise.",
        "/besoins": "Changement d’assurance, renouvellement, résiliation ou plusieurs établissements : choisissez la situation qui ressemble à la vôtre pour avancer dans votre recherche.",
        "/besoins/changer-assurance-professionnelle": "Vous envisagez de changer d’assurance professionnelle ? Faites le point sur votre contrat, votre activité, votre échéance et les raisons de votre recherche.",
        "/besoins/renouvellement-assurance-professionnelle": "Préparez le renouvellement de votre assurance en réunissant la date d’échéance, le type de contrat et les besoins à couvrir.",
        "/besoins/assurance-apres-resiliation": "Après une résiliation, les possibilités dépendent de votre situation et des conditions des assureurs. Présentez le contexte de votre contrat pour explorer les pistes disponibles, sans garantie d’acceptation.",
        "/besoins/assurance-multi-etablissements": "Pour plusieurs établissements, faites le point sur le nombre et le type de sites, les activités, les locaux et les besoins à couvrir.",
        "/contact": "Demande de devis, rappel ou diagnostic : choisissez la démarche qui correspond à votre recherche d’assurance professionnelle.",
        "/contact/devis": "Décrivez votre activité et votre besoin pour préparer une demande de devis. Les informations relatives à l’utilisation de vos coordonnées seront présentées avant l’envoi.",
        "/contact/rappel": "Vous souhaitez être rappelé au sujet de votre recherche d’assurance ? Décrivez votre demande dans l’espace prévu à cet effet.",
        "/contact/diagnostic-assurances": "Quelques étapes pour faire le point sur votre activité, votre entreprise, vos locaux et vos besoins en assurance.",
        "/assistance": "Consultez les rubriques d’aide pour trouver les informations utiles sur vos demandes et le fonctionnement du service.",
        "/assistance/suivi-demande": "Retrouvez les informations utiles pour faire le point sur une demande effectuée auprès du service.",
        "/assistance/qui-contacter-sinistre": "Pour une déclaration de sinistre, consultez les coordonnées et les démarches indiquées par l’assureur qui gère votre contrat.",
        "/assistance/attestations-contrats": "Retrouvez les repères pour savoir auprès de qui demander une attestation ou une copie de votre contrat.",
        "/assistance/nous-contacter": "Une question sur le service ou votre demande ? Retrouvez ici les moyens de nous contacter.",
        "/informations": "Retrouvez les informations utiles sur le fonctionnement du service, son rôle et les démarches liées à vos demandes.",
        "/informations/qui-sommes-nous": "Découvrez le rôle du service dans votre recherche d’assurance professionnelle et les étapes qui peuvent suivre une demande.",
        "/informations/fonctionnement": "Nous vous aidons à préciser votre recherche. Selon votre demande, les informations nécessaires peuvent être transmises à un assureur afin qu’il étudie votre besoin. Les offres, leurs conditions et les contrats relèvent des assureurs.",
        "/informations/partenaires-transparence": "Cette page présente les assureurs susceptibles d’étudier votre demande ainsi que la façon dont le service est référencé et rémunéré.",
        "/informations/mentions-legales": "Retrouvez les informations relatives à l’éditeur du site et à son statut juridique.",
        "/informations/confidentialite": "Consultez les informations relatives à la collecte et à l’utilisation de vos données, à leurs destinataires et à vos droits.",
        "/informations/cookies": "Choisissez et gérez vos préférences en matière de cookies.",
        "/informations/reclamations": "Pour une question concernant le service, consultez la procédure de réclamation. Pour une réclamation relative à votre contrat, adressez-vous à l’assureur qui le gère.",
        "/informations/accessibilite": "Retrouvez les informations relatives à l’accessibilité du site.",
        "/conseils/assurances-obligatoires": "Les assurances à prévoir varient selon votre activité. Consultez les repères par métier et vérifiez les règles applicables à votre situation.",
        "/conseils/prix-assurance-pro": "Le prix d’une assurance professionnelle dépend de votre activité, de vos besoins et des garanties choisies. Les tarifs varient selon les contrats : demandez des devis pour les étudier.",
        "/conseils/rc-pro-ou-multirisque": "Responsabilité civile professionnelle et multirisque répondent à des besoins différents. Faites le point sur votre activité, vos biens et les garanties à examiner.",
        "/conseils/faq": "Des réponses générales aux questions sur les assurances professionnelles et le fonctionnement du service.",
        "/conseils/glossaire": "Des définitions simples pour mieux lire les principaux termes d’un contrat d’assurance professionnelle."
    }
    if route in fixed:
        return fixed[route]
    if kind == "Page métier":
        return "Selon votre activité, examinez les responsabilités liées à vos missions, les lieux et le matériel utilisés, puis vérifiez les conditions de chaque contrat."
    if kind == "Page offre / mise en relation":
        return f"Pour « {label} », précisez votre situation et les questions que vous souhaitez étudier. Une mise en relation dépend des partenaires disponibles et de leurs critères."
    if kind == "Page offre / LP de lead":
        return f"Pour « {label} », examinez le besoin concerné puis comparez les conditions indiquées par chaque assureur. Les garanties et exclusions dépendent du contrat et de votre situation."
    if kind == "Page catégorie / LP de lead":
        return f"Cette rubrique rassemble les sujets liés à {label.lower()}. Les garanties, les exclusions et l’éligibilité varient selon les contrats et les situations."
    if kind == "Page intention / LP de lead":
        return f"Faites le point sur votre situation et les besoins d’assurance liés à votre activité."
    if kind == "Guide" and not any(term in source.lower() for term in ("lp ", "sea", "seo", "partenaire", "mise en relation", "lead", "formulaire")):
        return source
    if kind == "Information":
        return f"Retrouvez les informations utiles concernant {label.lower()}."
    if kind == "Page rubrique":
        return f"Explorez les rubriques consacrées à {label.lower()} et découvrez les sujets à examiner selon votre situation."
    if kind == "Page univers":
        return f"Découvrez les solutions et repères liés à {label.lower()}, selon votre activité et vos besoins."
    if kind == "Conversion":
        return f"Faites le point sur votre demande concernant {label.lower()}."
    if kind == "Service":
        return f"Retrouvez les informations utiles concernant {label.lower()}."
    return source


def page_kicker(page: dict[str, str]) -> str:
    return {
        "Accueil": "Assurance professionnelle",
        "Page rubrique": "Explorer",
        "Page univers": "Nos solutions",
        "Page catégorie / LP de lead": "Assurance professionnelle",
        "Page offre / LP de lead": "Votre activité",
        "Page offre / mise en relation": "Votre patrimoine",
        "Page secteur": "Par secteur d’activité",
        "Page métier": "Par métier",
        "Page profil": "Selon votre entreprise",
        "Page intention / LP de lead": "Selon votre besoin",
        "Guide": "Conseils pratiques",
        "Conversion": "Faire le point",
        "Service": "Aide et contact",
        "Information": "Informations utiles",
    }.get(page.get("type_page", ""), "Assurance professionnelle")


def route_file(route: str) -> Path:
    if route == "/":
        return SITE / "index.html"
    return SITE.joinpath(*route.strip("/").split("/"), "index.html")


def make_tree(pages: list[dict[str, str]]) -> dict:
    root = {"label": "", "route": "", "children": {}}
    for page in pages:
        node = root
        levels = [page.get(f"niveau_{n}", "") for n in range(1, 5)]
        for level in (item for item in levels if item):
            node = node["children"].setdefault(level, {"label": level, "route": "", "children": {}})
        node["route"] = page["url_proposee"]
        node["page"] = page
    return root


def index_href(route: str, current_route: str = "/") -> str:
    """Point to a real static index.html using a path that works on file:// and HTTP."""
    if not route or route.startswith("#") or "://" in route:
        return route
    split_at = min((route.find(mark) for mark in ("?", "#") if mark in route), default=len(route))
    path, suffix = route[:split_at], route[split_at:]
    target = path.lstrip("/")
    if not target:
        target = "index.html"
    elif not target.endswith(".html"):
        target = target.rstrip("/") + "/index.html"
    source_directory = current_route.strip("/")
    relative = posixpath.relpath(target, start=source_directory or ".")
    return relative + suffix


def route_anchor(route: str, label: str, cls: str = "", current_route: str = "/") -> str:
    class_attr = f' class="{esc(cls)}"' if cls else ""
    return f'<a{class_attr} href="{esc(index_href(route, current_route))}">{esc(label)}</a>'


def menu_categories(family: str, item: dict) -> tuple[list[dict], str]:
    """Choose readable editorial groups without dropping any sitemap destination."""
    if family == "Assurances à comparer":
        activity = item["children"].get("Assurances de l’activité professionnelle")
        categories = list(activity["children"].values()) if activity else []
        categories.extend(
            child for label, child in item["children"].items()
            if label != "Assurances de l’activité professionnelle"
        )
        feature_route = activity["route"] if activity else ""
        return categories, feature_route
    return list(item["children"].values()), ""


def render_descendant_links(node: dict, current_route: str, list_id: str, seen_lp: set[str]) -> str:
    """Render every descendant once in a compact, flat list while keeping its sitemap label."""
    descendants = []

    def collect(parent: dict) -> None:
        for child in parent["children"].values():
            if not child["route"]:
                continue
            descendants.append(child)
            collect(child)

    collect(node)
    if not descendants:
        return ""
    items = []
    for child in descendants:
        links = [route_anchor(child["route"], child["label"], "menu-leaf-link", current_route)]
        lp = LP_BY_ROUTE.get(child["route"])
        if lp and lp not in seen_lp:
            links.append(route_anchor(lp, "Demander des devis", "menu-lead-link", current_route))
            seen_lp.add(lp)
        items.append("      <li>" + " ".join(links) + "</li>")
    return f'<ul id="{esc(list_id)}" class="menu-links">\n' + "\n".join(items) + "\n    </ul>"


def render_menu_groups(family: str, item: dict, menu_index: int, current_route: str) -> str:
    categories, _ = menu_categories(family, item)
    column_count = 2 if family in {"Votre entreprise", "Votre besoin", "Conseils et ressources"} else 3
    columns: list[list[dict]] = [[] for _ in range(column_count)]
    loads = [0] * column_count

    def weight(node: dict) -> int:
        return 1 + sum(weight(child) for child in node["children"].values() if child["route"])

    for child in categories:
        column = min(range(column_count), key=lambda index: loads[index])
        columns[column].append(child)
        loads[column] += weight(child)

    seen_lp: set[str] = set()
    rendered_columns = []
    group_index = 0
    for column in columns:
        groups = []
        for child in column:
            if not child["route"]:
                continue
            group_index += 1
            label = child["label"]
            group_id = f"menu-links-{menu_index}-{group_index}"
            children = render_descendant_links(child, current_route, group_id, seen_lp)
            lp = LP_BY_ROUTE.get(child["route"])
            lead_link = ""
            if lp and lp not in seen_lp:
                lead_link = route_anchor(lp, "Demander des devis", "menu-lead-link", current_route)
                seen_lp.add(lp)
            toggle = ""
            if children:
                toggle = f'''<button class="menu-group-toggle" type="button" aria-controls="{group_id}" aria-expanded="false" aria-label="Afficher les sous-rubriques de {esc(label)}" hidden><span class="menu-toggle-label" aria-hidden="true">Ouvrir</span></button>'''
            markup = f'''<li class="menu-group">
  <div class="menu-group-heading">
    {route_anchor(child["route"], label, "menu-group-title", current_route)}{toggle}
  </div>
{("  " + lead_link) if lead_link else ""}
{("  " + children.replace(chr(10), chr(10) + "  ")) if children else ""}
</li>'''
            groups.append("\n".join(line.rstrip() for line in markup.splitlines() if line.strip()))
        rendered_columns.append('<ul class="menu-column">\n' + "\n".join(groups) + "\n</ul>")
    return "\n".join(rendered_columns)


def render_menu_template(family: str, item: dict, menu_index: int, current_route: str) -> str:
    panel_title = NAV_LABELS[family]
    page = item["page"]
    slug = {
        "Assurances à comparer": "assurances",
        "Votre métier": "metiers",
        "Votre entreprise": "entreprises",
        "Votre besoin": "besoins",
        "Conseils et ressources": "conseils",
    }[family]
    heading_id = f"site-menu-heading-{menu_index}"
    directory_titles = {
        "Assurances à comparer": "Par grande famille",
        "Votre métier": "Professions et secteurs",
        "Votre entreprise": "Selon la taille de l’entreprise",
        "Votre besoin": "Choisir une démarche",
        "Conseils et ressources": "À lire et à comprendre",
    }
    _, feature_route = menu_categories(family, item)
    feature = route_anchor(feature_route, "Assurances de l’activité professionnelle", "menu-feature-link", current_route) if feature_route else ""
    actions = route_anchor(item["route"], "Voir toute la rubrique", "menu-overview", current_route)
    if feature:
        actions += "\n        " + feature
    return f'''<template id="site-navigation-template-{menu_index}">
  <div class="mega-panel mega-panel--{slug}">
    <div class="mega-panel-head">
      <div class="mega-panel-intro">
        <p class="mega-panel-kicker">{esc(page_kicker(page))}</p>
        <h2 id="{heading_id}">{esc(panel_title)}</h2>
        <p>{esc(visitor_copy(page))}</p>
      </div>
      <div class="mega-panel-actions">
        {actions}
      </div>
    </div>
    <nav class="mega-panel-directory" aria-label="Rubriques : {esc(panel_title)}">
      <h3 class="menu-directory-title">{esc(directory_titles[family])}</h3>
      <div class="menu-columns">
{render_menu_groups(family, item, menu_index, current_route)}
      </div>
    </nav>
  </div>
</template>'''


def render_search_index(pages: list[dict[str, str]], current_route: str) -> str:
    entries = []
    for page in pages:
        route = page["url_proposee"]
        label = page_label(page) or route
        levels = [page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}")]
        context = levels[-2] if len(levels) > 1 else ""
        search_terms = " ".join([label, *levels, route])
        entries.append(
            f'    <a href="{esc(index_href(route, current_route))}" '
            f'data-search-text="{esc(search_terms)}" '
            f'data-search-context="{esc(context)}">{esc(label)}</a>'
        )
    return '<template id="site-search-index">\n' + "\n".join(entries) + "\n</template>"


def render_header(tree: dict, current_route: str, pages: list[dict[str, str]]) -> str:
    nav = []
    templates = []
    for menu_index, family in enumerate(NAV_ORDER, start=1):
        item = tree["children"].get(family)
        if not item or not item["route"]:
            continue
        trigger_id = f"nav-trigger-{menu_index}"
        template_id = f"site-navigation-template-{menu_index}"
        menu_key = {
            "Assurances à comparer": "assurances",
            "Votre métier": "metiers",
            "Votre entreprise": "entreprises",
            "Votre besoin": "besoins",
            "Conseils et ressources": "conseils",
        }[family]
        nav.append(f'''      <button class="nav-trigger" type="button" id="{trigger_id}" aria-controls="site-navigation-panel" aria-expanded="false" data-menu-template="{template_id}" data-menu-key="{menu_key}">{esc(NAV_LABELS[family])}</button>''')
        templates.append(render_menu_template(family, item, menu_index, current_route))
    header_cta_label = "Consulter les parcours disponibles" if current_route in NON_DIRECT_LEAD_ROUTES else "Demander des devis"
    return f'''<a class="skip-link" href="#contenu">Aller au contenu</a>
<header class="site-header">
  <div class="header-inner">
    <div class="header-brand-search">
      <a class="brand" href="{esc(index_href('/', current_route))}" aria-label="Comparateur Pro — accueil"><img src="{{ASSET_PREFIX}}img/black_logo_comparateurpro-p-1080.png" alt="Comparateur Pro" width="240" height="52"></a>
      <form class="insurance-search" role="search" aria-label="Rechercher dans les pages du site">
        <label class="visually-hidden" for="insurance-search-input">Rechercher parmi les pages du site</label>
        <div class="insurance-search-field">
          <input id="insurance-search-input" type="search" role="combobox" placeholder="Rechercher sur le site" autocomplete="off" aria-autocomplete="list" aria-controls="insurance-search-results" aria-expanded="false" aria-describedby="insurance-search-status">
          <button class="insurance-search-submit" type="submit" aria-label="Ouvrir le premier résultat">
            <svg aria-hidden="true" viewBox="0 0 24 24" focusable="false"><circle cx="10.8" cy="10.8" r="6.3"></circle><path d="m15.5 15.5 4.2 4.2"></path></svg>
          </button>
        </div>
        <ul class="insurance-search-results" id="insurance-search-results" role="listbox" aria-label="Pages suggérées" hidden></ul>
        <p class="visually-hidden insurance-search-status" id="insurance-search-status" role="status" aria-live="polite"></p>
      </form>
    </div>
    <nav class="main-navigation" aria-label="Navigation principale">
{chr(10).join(nav)}
      <a class="header-cta" href="{esc(index_href('/contact/devis', current_route))}">{esc(header_cta_label)}</a>
    </nav>
  </div>
  <div class="mega-menu" id="site-navigation-panel" role="region" aria-label="Navigation secondaire" hidden></div>
{chr(10).join(templates)}
{render_search_index(pages, current_route)}
</header>'''

def render_footer(tree: dict, current_route: str) -> str:
    sections = []
    for family in NAV_ORDER:
        item = tree["children"].get(family)
        if item and item["route"]:
            sections.append("    <li>" + route_anchor(item["route"], NAV_LABELS[family], current_route=current_route) + "</li>")
    links = sections + [
        "    <li>" + route_anchor("/contact", "Devis et contact", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/assistance", "Aide et contact", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/qui-sommes-nous", "Qui sommes-nous ?", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/fonctionnement", "Fonctionnement du service", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/partenaires-transparence", "Partenaires et transparence", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/mentions-legales", "Mentions légales", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/confidentialite", "Confidentialité", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/cookies", "Gestion des cookies", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/reclamations", "Réclamations et médiation", current_route=current_route) + "</li>",
        "    <li>" + route_anchor("/informations/accessibilite", "Accessibilité", current_route=current_route) + "</li>",
    ]
    return f'''<footer class="site-footer">
  <div class="footer-brand">
    <a href="{esc(index_href('/', current_route))}" aria-label="Comparateur Pro — accueil"><img src="{{ASSET_PREFIX}}img/black_logo_comparateurpro-p-1080.png" alt="Comparateur Pro" width="200" height="43"></a>
    <p>Explorez les assurances professionnelles selon votre activité et vos besoins. Les offres, leurs conditions et les contrats relèvent des assureurs. Nous ne sommes pas un assureur.</p>
  </div>
  <nav aria-label="Liens de pied de page">
    <ul>
{chr(10).join(links)}
    </ul>
  </nav>
</footer>'''

def cta_target(page: dict[str, str]) -> tuple[str, bool]:
    route = page["url_proposee"]
    if route in LP_BY_ROUTE:
        return LP_BY_ROUTE[route], True
    if route in CTA_ROUTE_OVERRIDES:
        return CTA_ROUTE_OVERRIDES[route], False
    label = page.get("cta_principal", "")
    if route in {"/assistance/nous-contacter", "/assistance/suivi-demande"} and label == "Contacter Comparateur Pro":
        return "/informations/fonctionnement", False
    if label in CTA_ROUTES:
        target = CTA_ROUTES[label]
        if target == route and page.get("type_page") in {"Page rubrique", "Page univers"}:
            return route + "#explorer-les-rubriques", False
        if target.startswith("#"):
            if route in {"/assistance/qui-contacter-sinistre", "/assistance/attestations-contrats"}:
                return route + target, False
            if route in {"/contact/devis", "/contact/rappel", "/contact/diagnostic-assurances"}:
                return route + target, False
            return "/contact/devis" + target, False
        if target == route and route in {"/contact/devis", "/contact/rappel", "/contact/diagnostic-assurances"}:
            return route + "#parcours-demande", False
        if target == route == "/assistance/nous-contacter":
            return route + "#service-role", False
        return target, False
    return "/contact/devis", False


def get_related(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]], pages: list[dict[str, str]]) -> list[dict[str, str]]:
    levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
    related: list[dict[str, str]] = []
    for depth in range(len(levels) - 1, 0, -1):
        parent = by_levels.get(levels[:depth])
        if parent and parent["url_proposee"] != page["url_proposee"]:
            related.append(parent)
            break
    for other in pages:
        if other["url_proposee"] == page["url_proposee"]:
            continue
        other_levels = tuple(other.get(f"niveau_{n}", "") for n in range(1, 5) if other.get(f"niveau_{n}"))
        is_sibling = len(other_levels) == len(levels) and other_levels[:-1] == levels[:-1]
        is_child = len(other_levels) == len(levels) + 1 and other_levels[:len(levels)] == levels
        if (is_sibling or is_child) and other not in related:
            related.append(other)
    return related


BREADCRUMB_LABELS = {
    "/assurances/activite-professionnelle": "Activité professionnelle",
    "/assurances/rc-pro": "Responsabilité civile",
    "/assurances/rc-pro/rc-medicale": "RC médicale",
    "/assurances/sante-prevoyance": "Protection sociale TNS",
    "/assurances/sante-prevoyance/prevoyance-dirigeant": "Prévoyance du dirigeant",
    "/assurances/epargne-retraite": "Épargne et retraite",
    "/assurances/multirisque-pro/locaux-professionnels": "Locaux professionnels",
}


def breadcrumb_label(page: dict[str, str]) -> str:
    return BREADCRUMB_LABELS.get(page["url_proposee"], page_label(page))


def breadcrumb_items(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]]) -> list[dict[str, str | bool]]:
    current_route = page["url_proposee"]
    if current_route == "/":
        return []

    items: list[dict[str, str | bool]] = [{"route": "/", "label": "Accueil", "current": False}]
    seen = {"/"}
    levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
    for depth in range(1, len(levels) + 1):
        ancestor = by_levels.get(levels[:depth])
        if not ancestor:
            continue
        route = ancestor["url_proposee"]
        if route in seen:
            continue
        items.append({
            "route": route,
            "label": breadcrumb_label(ancestor),
            "current": route == current_route,
        })
        seen.add(route)

    if current_route not in seen:
        items.append({"route": current_route, "label": breadcrumb_label(page), "current": True})
    else:
        items[-1]["current"] = True
    return items


def render_breadcrumb(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]], current_route: str) -> str:
    items = breadcrumb_items(page, by_levels)
    if not items:
        return ""
    crumbs = []
    for item in items:
        label = esc(str(item["label"]))
        if item["current"]:
            crumbs.append(f'<li><span aria-current="page">{label}</span></li>')
        else:
            crumbs.append(f'<li>{route_anchor(str(item["route"]), label, current_route=current_route)}</li>')
    return "<nav class=\"breadcrumbs\" aria-label=\"Fil d'Ariane\"><ol class=\"breadcrumb-list\">" + "".join(crumbs) + "</ol></nav>"


def breadcrumb_json_ld(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    items = breadcrumb_items(page, by_levels)
    if not items:
        return ""
    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": position,
                "name": item["label"],
                "item": f"https://www.comparateurpro.fr{item['route']}",
            }
            for position, item in enumerate(items, start=1)
        ],
    }
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    return f'<script type="application/ld+json">{payload}</script>'


def direct_children(page: dict[str, str], pages: list[dict[str, str]]) -> list[dict[str, str]]:
    levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
    return [
        other for other in pages
        if other["url_proposee"] != page["url_proposee"]
        and len(tuple(other.get(f"niveau_{n}", "") for n in range(1, 5) if other.get(f"niveau_{n}"))) == len(levels) + 1
        and tuple(other.get(f"niveau_{n}", "") for n in range(1, 5) if other.get(f"niveau_{n}"))[:len(levels)] == levels
    ]


def render_points_section(title: str, intro: str, points: list[str], section_id: str = "") -> str:
    id_attr = f' id="{esc(section_id)}"' if section_id else ""
    items = "\n".join(f"      <li>{esc(point)}</li>" for point in points)
    intro_html = f'  <p class="editorial-lead">{esc(intro)}</p>\n' if intro else ""
    return f'''<section class="editorial-section"{id_attr}>
  <h2>{esc(title)}</h2>
{intro_html}  <ul class="editorial-points">
{items}
  </ul>
</section>'''


def render_link_section(title: str, items: list[dict[str, str]], current_route: str, intro: str = "") -> str:
    unique = []
    seen = set()
    for item in items:
        route = item.get("url_proposee", "")
        if not route or route == current_route or route in seen:
            continue
        seen.add(route)
        unique.append(item)
    if not unique:
        return ""
    entries = []
    for item in unique:
        entries.append(f'''    <li>
      <h3>{route_anchor(item["url_proposee"], page_label(item), current_route=current_route)}</h3>
      <p>{esc(visitor_copy(item))}</p>
    </li>''')
    intro_html = f'<p class="editorial-lead">{esc(intro)}</p>' if intro else ""
    section_id = ' id="explorer-les-rubriques"' if title == "Explorer les rubriques" else ""
    return f'''<section class="editorial-section editorial-directory"{section_id} aria-label="{esc(title)}">
  <h2>{esc(title)}</h2>
  {intro_html}
  <ul class="editorial-link-list">
{chr(10).join(entries)}
  </ul>
</section>'''


def get_metier_sector(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
    for depth in range(len(levels), 0, -1):
        ancestor = by_levels.get(levels[:depth])
        if ancestor and ancestor.get("type_page") == "Page secteur" and ancestor["url_proposee"].startswith("/metiers/"):
            return ancestor["url_proposee"]
    return ""


def get_context_links(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]], pages: list[dict[str, str]]) -> list[dict[str, str]]:
    routes = []
    route = page["url_proposee"]
    sector_route = get_metier_sector(page, by_levels)
    if sector_route:
        routes.extend(METIER_PRODUCT_LINKS.get(sector_route, []))
    profile_links = {
        "/entreprises/micro-entrepreneurs": ["/assurances/rc-pro", "/assurances/sante-prevoyance", "/assurances/epargne-retraite/per-individuel"],
        "/entreprises/creation-entreprise": ["/assurances/activite-professionnelle", "/assurances/multirisque-pro/locaux-professionnels", "/contact/diagnostic-assurances"],
        "/entreprises/tpe-pme": ["/assurances/rc-pro", "/assurances/sante-prevoyance/protection-sociale-collective", "/assurances/multirisque-pro"],
        "/entreprises/eti-grandes-entreprises": ["/assurances/multirisque-pro", "/assurances/cyber", "/assurances/sante-prevoyance/protection-sociale-collective"],
    }
    routes.extend(profile_links.get(route, []))
    guide_links = {
        "/assurances/sante-prevoyance/loi-madelin": ["/assurances/sante-prevoyance", "/assurances/epargne-retraite/per-individuel"],
        "/assurances/epargne-retraite/retraite-dirigeant": ["/assurances/epargne-retraite/per-individuel", "/assurances/epargne-retraite/retraite-collective"],
        "/conseils/assurances-obligatoires": ["/metiers", "/assurances/activite-professionnelle"],
        "/conseils/prix-assurance-pro": ["/assurances", "/contact/devis"],
        "/conseils/rc-pro-ou-multirisque": ["/assurances/rc-pro", "/assurances/multirisque-pro"],
        "/conseils/prevention-risques": ["/assurances/multirisque-pro", "/assurances/cyber", "/assurances/vehicules-pro"],
        "/conseils/faq": ["/informations/fonctionnement", "/assistance"],
        "/conseils/glossaire": ["/assurances", "/informations/fonctionnement"],
    }
    routes.extend(guide_links.get(route, []))
    known = {item["url_proposee"]: item for item in pages}
    return [known[target] for target in routes if target in known and target != route]


def contract_points(page: dict[str, str]) -> list[str]:
    route = page["url_proposee"]
    if "/rc-pro" in route:
        return [
            "Les activités, missions et prestations effectivement déclarées.",
            "Les dommages concernés et les limites prévues au contrat.",
            "Les exclusions, franchises et conditions de mise en jeu de la responsabilité.",
        ]
    if "locaux-professionnels" in route or "multirisque-pro" in route:
        return [
            "L’usage du local, votre situation de propriétaire ou de locataire et les biens concernés.",
            "Les équipements, stocks ou marchandises que vous souhaitez faire examiner.",
            "Les conditions, limites, franchises et exclusions applicables à chaque garantie.",
        ]
    if "construction" in route:
        return [
            "La nature des travaux, votre rôle et les activités déclarées.",
            "Les phases du projet et les périodes prévues par le contrat.",
            "Les conditions d’intervention, limites et exclusions propres à l’offre.",
        ]
    if "vehicules-pro" in route:
        return [
            "Le type de véhicules, leur usage professionnel et les personnes qui les conduisent.",
            "Les déplacements, les marchandises transportées et les sites concernés.",
            "Les garanties, exclusions et franchises prévues pour chaque véhicule ou flotte.",
        ]
    if "cyber" in route:
        return [
            "Les outils numériques, données et activités essentielles à votre entreprise.",
            "Les situations visées et les démarches prévues en cas d’incident.",
            "Les conditions de déclaration, limites et exclusions décrites au contrat.",
        ]
    if "sante-prevoyance" in route or "protection-sociale" in route:
        return [
            "Votre statut et les personnes concernées par la demande.",
            "Les besoins de santé ou de prévoyance à examiner, en individuel ou en collectif.",
            "Les conditions d’adhésion, délais, limites et exclusions indiqués par l’assureur.",
        ]
    if "epargne-retraite" in route or "per-individuel" in route:
        return [
            "Votre statut, vos objectifs et les contrats déjà détenus.",
            "Les frais, règles de versement et modalités de sortie indiqués dans les documents.",
            "Les conséquences fiscales, à vérifier au regard des règles en vigueur et de votre situation.",
        ]
    if "protection-juridique" in route:
        return [
            "Les domaines d’intervention et les démarches prévues par le contrat.",
            "Les plafonds éventuels, frais, délais et choix du conseil.",
            "Les litiges exclus et les conditions applicables à un dossier déjà engagé.",
        ]
    return [
        "Votre activité, les situations et les personnes concernées.",
        "Le périmètre prévu, les limites et les franchises éventuelles.",
        "Les exclusions et conditions indiquées dans les documents contractuels.",
    ]


def render_guide(page: dict[str, str], current_route: str) -> str:
    route = page["url_proposee"]
    if route == "/conseils/faq":
        entries = "\n".join(f"    <dt>{esc(question)}</dt><dd>{esc(answer)}</dd>" for question, answer in FAQ_ITEMS)
        return f'''<section class="editorial-section editorial-faq">
  <h2>Questions fréquentes</h2>
  <dl class="editorial-definitions">{entries}
  </dl>
</section>'''
    if route == "/conseils/glossaire":
        entries = "\n".join(f"    <dt>{esc(term)}</dt><dd>{esc(definition)}</dd>" for term, definition in GLOSSARY_ITEMS)
        return f'''<section class="editorial-section editorial-faq">
  <h2>Quelques termes à connaître</h2>
  <p class="editorial-lead">Ces définitions sont générales. Le sens précis d’un terme dépend des documents contractuels.</p>
  <dl class="editorial-definitions">{entries}
  </dl>
</section>'''
    guide = GUIDE_CONTENT.get(route)
    if not guide:
        return render_points_section("Repères pour avancer", visitor_copy(page), [
            "Définir votre activité et le besoin concerné.",
            "Vérifier les conditions indiquées par l’assureur avant de comparer des propositions.",
            "Consulter les informations officielles lorsque votre démarche dépend d’une règle juridique ou fiscale.",
        ])
    points = render_points_section(guide["heading"], "", guide["points"])
    note = f'<aside class="editorial-note">{esc(guide["note"])}</aside>' if guide.get("note") else ""
    source = guide.get("source")
    if source:
        source_link = f'<p class="editorial-source">Source officielle : <a href="{esc(source[1])}" target="_blank" rel="noopener noreferrer">{esc(source[0])}</a>. Vérifiez le texte en vigueur.</p>'
    else:
        source_link = ""
    return points + note + source_link


def render_conversion_content(page: dict[str, str], pages: list[dict[str, str]]) -> str:
    route = page["url_proposee"]
    if route == "/contact/devis":
        routes = [
            "/assurances/sante-prevoyance",
            "/assurances/sante-prevoyance/protection-sociale-collective",
            "/metiers/services-conseil/consultant",
            "/metiers/agriculture",
        ]
        known = {item["url_proposee"]: item for item in pages}
        choices = [known[path] for path in routes if path in known]
        links = render_link_section("Parcours disponibles sur le site", choices, route, "Les parcours suivants sont rattachés à des destinations existantes. Ils ne représentent pas toutes les assurances du marché.")
        note = '<aside class="editorial-note">Aucun devis instantané ni souscription directe n’est proposé par Comparateur Pro. Les conditions éventuelles sont précisées par l’assureur.</aside>'
        return f'''<section id="parcours-demande" class="editorial-section">
  <h2>Choisir un parcours de demande</h2>
  <p class="editorial-lead">La destination dépend de l’assurance recherchée. Sélectionnez une page correspondant à votre situation pour consulter les informations disponibles.</p>
</section>{links}{note}'''
    if route == "/contact/rappel":
        points = QUALIFICATION_POINTS[route]
        intro = "Les modalités d’un éventuel rappel dépendent du parcours suivi. Vérifiez les informations affichées avant toute transmission de coordonnées."
        return render_points_section("Avant de demander un rappel", intro, points, "parcours-demande")
    if route == "/contact/diagnostic-assurances":
        steps = [
            "Décrire l’activité exercée.",
            "Préciser la taille et le statut de l’entreprise.",
            "Indiquer les locaux, les risques et les besoins à examiner.",
            "Lire l’information relative aux destinataires avant de transmettre des coordonnées.",
            "Choisir séparément tout besoin complémentaire pertinent.",
        ]
        return render_points_section("Les étapes pour préparer votre recherche", "Ce parcours est un guide de préparation; il ne présélectionne pas de garanties et ne remplace pas l’étude d’un assureur.", steps, "parcours-demande")
    return ""


def render_service_content(page: dict[str, str]) -> str:
    content = SERVICE_COPY.get(page["url_proposee"])
    if not content:
        return render_points_section("À qui s’adresser ?", visitor_copy(page), [
            "Pour le fonctionnement de la mise en relation, consultez les informations du service.",
            "Pour les garanties, documents ou sinistres, contactez l’assureur qui gère le contrat.",
        ])
    section = render_points_section(content["heading"], "", content["points"], "service-role" if page["url_proposee"] == "/assistance/nous-contacter" else "contact-assureur" if page["url_proposee"] in {"/assistance/qui-contacter-sinistre", "/assistance/attestations-contrats"} else "")
    return section


def render_information_content(page: dict[str, str]) -> str:
    content = INFO_COPY.get(page["url_proposee"])
    if not content:
        return render_points_section("À propos de cette rubrique", visitor_copy(page), ["Consultez les informations de fonctionnement et les pages d’aide du service."])
    section = render_points_section(content["heading"], "", content["points"] )
    if page["url_proposee"] in LEGAL_VALIDATION_ROUTES:
        section += '<aside class="editorial-validation-note"><strong>Information à valider avant publication.</strong> Les éléments juridiques, de confidentialité, de consentement ou de contact doivent correspondre aux pratiques et mentions effectivement approuvées.</aside>'
    return section


def render_business_content(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    route = page["url_proposee"]
    if page.get("type_page") == "Page profil":
        points = PROFILE_POINTS.get(route, [
            "Votre statut et les activités exercées.",
            "Les personnes, biens ou lieux concernés.",
            "Les conditions à vérifier selon les offres réellement accessibles.",
        ])
        return render_points_section("Les éléments à prendre en compte", "Le statut et l’organisation de l’entreprise influencent les questions à poser; ils ne déterminent pas à eux seuls une offre ou une garantie.", points)
    if page.get("type_page") == "Page intention / LP de lead":
        points = QUALIFICATION_POINTS.get(route, [
            "Votre activité et le besoin concerné.",
            "La situation ou l’échéance à prendre en compte.",
            "Les conditions et destinataires présentés avant toute transmission.",
        ])
        return render_points_section("Les éléments utiles à préparer", "Rassembler ces informations aide à décrire votre recherche sans présélectionner de couverture.", points)
    if page.get("type_page") == "Page métier" and route in PROFESSION_POINTS:
        return render_points_section("Repères pour votre métier", "Ces points aident à décrire l’activité et les situations à examiner; ils ne présument pas des garanties disponibles.", PROFESSION_POINTS[route])
    if page.get("type_page") == "Page secteur" and route in SECTOR_POINTS:
        return render_points_section("Les enjeux à examiner dans ce secteur", "Le périmètre dépend de l’activité réellement exercée et des contrats accessibles auprès des assureurs.", SECTOR_POINTS[route])
    sector_route = get_metier_sector(page, by_levels)
    if sector_route:
        points = [
            "Décrire les activités et missions exercées, ainsi que les éventuelles évolutions récentes.",
            "Repérer les locaux, véhicules, équipements, marchandises ou personnes liés à l’activité.",
            "Comparer uniquement les garanties, exclusions et conditions réellement indiquées par chaque assureur.",
        ]
        return render_points_section("Faire le point sur votre activité", "Ces repères servent à préparer une recherche; ils ne signifient pas que chaque protection existe ou convient à tous les métiers.", points)
    return render_points_section("Préparer votre recherche", "Le point de départ est votre activité réelle et les conséquences possibles pour les personnes, les biens et les engagements de l’entreprise.", [
        "Délimiter les missions et les activités exercées.",
        "Repérer les locaux, équipements, déplacements et équipes concernés.",
        "Comparer les conditions et limites des contrats proposés pour votre situation.",
    ])


def render_service_note(page: dict[str, str]) -> str:
    kind = page.get("type_page", "")
    if page["url_proposee"] == "/":
        return ""
    if page["url_proposee"].startswith("/informations/"):
        return ""
    if kind in {"Accueil", "Information"}:
        return ""
    return '''<aside class="service-note" aria-label="Le rôle de Comparateur Pro">
  <strong>Le rôle du service</strong>
  <p>Comparateur Pro n’est pas un assureur. Selon le parcours et les informations communiquées, une demande peut être transmise à un assureur partenaire. Les offres, conditions, garanties et contrats relèvent des assureurs.</p>
</aside>'''


def render_rich_content(page: dict[str, str], content: dict) -> str:
    if "sections" not in content:
        content = {"sections": [
            {"type": "copy", "title": content["focus_heading"], "lead": content["focus"], "paragraphs": content["paragraphs"]},
            {"type": "criteria", "title": content["checks_heading"], "items": content["checks"]},
            {"type": "faq", "title": "Questions fréquentes", "items": content["faq"]},
        ]}
    rendered = []
    for index, section in enumerate(content["sections"], 1):
        kind = section["type"]
        heading = f'<h2>{esc(section["title"])}</h2>'
        lead = f'<p class="rich-lead">{esc(section["lead"])}</p>' if section.get("lead") else ""
        body = ""
        route = page["url_proposee"]
        section_override = SECTION_VISUALS.get(route, {}).get(section["title"])
        if kind == "copy":
            body = "".join(f'<p>{esc(paragraph)}</p>' for paragraph in section.get("paragraphs", []))
        elif kind in {"list", "criteria"}:
            list_items = "".join(f'<li>{esc(item)}</li>' for item in section["items"])
            body = f'<ul class="rich-list">{list_items}</ul>'
        elif kind == "steps":
            list_items = "".join(f'<li><span class="step-number">{index:02d}</span><span>{esc(step)}</span></li>' for index, step in enumerate(section["steps"], 1))
            body = f'<ol class="rich-steps">{list_items}</ol>'
        elif kind == "table":
            headers = "".join(f'<th scope="col">{esc(value)}</th>' for value in section["headers"])
            rows = "".join('<tr>' + "".join(f'<td>{esc(value)}</td>' for value in row) + '</tr>' for row in section["rows"])
            compact_class = " rich-table-wrap--compact" if section.get("compact") else ""
            body = f'<div class="rich-table-wrap{compact_class}"><table><thead><tr>{headers}</tr></thead><tbody>{rows}</tbody></table></div>'
        elif kind == "links":
            cards = []
            for item in section["items"]:
                cards.append(f'<li><a class="rich-link-card" href="{esc(index_href(item["route"], page["url_proposee"]))}"><span>{esc(item["label"])}</span><p>{esc(item["description"])}</p></a></li>')
            body = f'<ul class="rich-link-cards">{"".join(cards)}</ul>'
        elif kind == "visual":
            depth = len(route.strip("/").split("/")) if route != "/" else 0
            image, alt = section_override if section_override else (section["image"], section["alt"])
            image_src = "../" * depth + "img/" + image
            caption = f'<figcaption>{esc(section["caption"])}</figcaption>' if section.get("caption") else ""
            body = f'<figure class="rich-visual"><img src="{esc(image_src)}" alt="{esc(alt)}" width="1264" height="848" loading="lazy" decoding="async">{caption}</figure>'
        elif kind == "faq":
            entries = "".join(f'<details><summary>{esc(question)}</summary><p>{esc(answer)}</p></details>' for question, answer in section["items"])
            body = f'<div class="rich-faq">{entries}</div>'
        if kind != "visual" and section_override:
            depth = len(route.strip("/").split("/")) if route != "/" else 0
            image, alt = section_override
            image_src = "../" * depth + "img/" + image
            visual = f'<figure class="rich-visual"><img src="{esc(image_src)}" alt="{esc(alt)}" width="1264" height="848" loading="lazy" decoding="async"></figure>'
            body = visual + body
        note = f'<aside class="rich-note">{esc(section["note"])}</aside>' if section.get("note") else ""
        source = section.get("source")
        source_html = f'<p class="rich-source">Source officielle : <a href="{esc(source[1])}" target="_blank" rel="noopener noreferrer">{esc(source[0])}</a>.</p>' if source else ""
        reveal_attr = ' data-reveal="true"' if page["url_proposee"] in EDITORIAL_MOTION_ROUTES else ""
        rendered.append(f'<section class="rich-section rich-section--{esc(kind)} rich-section--{index}"{reveal_attr}>{heading}{lead}{body}{source_html}{note}</section>')
    return "\n".join(rendered)


def render_content_sections(page: dict[str, str], pages: list[dict[str, str]], by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    route = page["url_proposee"]
    kind = page.get("type_page", "")
    sections = []
    children = direct_children(page, pages)
    if route in RICH_DETAILS:
        sections.append(render_rich_content(page, RICH_DETAILS[route]))
    elif kind in {"Page rubrique", "Page univers"} and children:
        sections.append(render_link_section("Explorer les rubriques", children, route, "Choisissez un sujet pour consulter les repères et pages associés à votre recherche."))
    elif kind in {"Page catégorie / LP de lead", "Page offre / LP de lead", "Page offre / mise en relation"}:
        sections.append(render_points_section("Les points à examiner", "Ces repères ne décrivent pas une garantie disponible : vérifiez toujours le périmètre et les conditions du contrat proposé.", contract_points(page)))
    elif kind in {"Page secteur", "Page métier", "Page profil", "Page intention / LP de lead"}:
        sections.append(render_business_content(page, by_levels))
    elif route in SERVICE_COPY:
        sections.append(render_service_content(page))
    elif kind == "Guide" or route in GUIDE_CONTENT:
        sections.append(render_guide(page, route))
    elif kind == "Conversion":
        sections.append(render_conversion_content(page, pages))
    elif kind == "Service":
        sections.append(render_service_content(page))
    elif kind == "Information":
        sections.append(render_information_content(page))
    elif route == "/":
        sections.append(f'''<section class="home-orientation" aria-labelledby="home-orientation-heading">
  <p class="section-note">Préparer votre recherche</p>
  <h2 id="home-orientation-heading">Une demande utile commence par votre activité réelle</h2>
  <p>Avant de comparer, notez les prestations réalisées, les lieux d’intervention, les personnes impliquées et les biens utilisés. Ces repères vous aident à décrire votre besoin sans présumer qu’une même formule conviendra à toutes les entreprises.</p>
  <ol class="rich-steps">
    <li><span class="step-number">01</span><span>Décrivez votre activité principale, vos prestations et les changements récents.</span></li>
    <li><span class="step-number">02</span><span>Repérez séparément les responsabilités, les locaux, les équipements, les véhicules et les besoins des personnes.</span></li>
    <li><span class="step-number">03</span><span>Parcourez {route_anchor("/assurances/activite-professionnelle", "les assurances de l’activité professionnelle", current_route=route)} ou les entrées par métier et besoin, puis comparez les conditions écrites avec l’assureur.</span></li>
  </ol>
</section>
<section class="home-service-note editorial-section">
  <h2>Un service de mise en relation, pas un assureur</h2>
  <p>Vous explorez votre besoin et pouvez, selon le parcours, transmettre une demande à un assureur partenaire. Celui-ci étudie votre situation et reste responsable de ses offres, conditions et contrats.</p>
  <p>Les assurances, garanties et tarifs dépendent de votre situation et des contrats proposés. Aucun devis instantané ni comparaison exhaustive n’est promis.</p>
</section>''')
    else:
        sections.append(render_points_section("Repères pour avancer", visitor_copy(page), [
            "Définir l’activité et la situation concernées.",
            "Comparer le périmètre et les conditions des offres réellement proposées.",
            "Vérifier les informations avec l’assureur avant de prendre une décision.",
        ]))

    if kind not in {"Page rubrique", "Page univers"} and route != "/":
        related = get_related(page, by_levels, pages)
        related.extend(get_context_links(page, by_levels, pages))
        linked_section = render_link_section("Pages complémentaires", related, route, "Poursuivez votre recherche avec les pages de l’arborescence associées à ce sujet.")
        if linked_section:
            sections.append(linked_section)
    note = render_service_note(page)
    if note:
        sections.append(note)
    return "\n".join(section for section in sections if section)


def page_image(page: dict[str, str], asset_prefix: str) -> str:
    route = page["url_proposee"]
    detail = RICH_DETAILS.get(route)
    if route in HERO_VISUALS:
        filename, alt = HERO_VISUALS[route]
    elif detail:
        filename, alt = detail["image"], detail["alt"]
    else:
        filename, alt = DEFAULT_EDITORIAL_IMAGE
    for prefixes, candidate, candidate_alt in IMAGE_BY_ROUTE_PREFIX:
        if detail or route in HERO_VISUALS:
            break
        if any(route.startswith(prefix) for prefix in prefixes):
            filename, alt = candidate, candidate_alt
            break
    return f'''<figure class="page-visual">
  <img src="{asset_prefix}img/{esc(filename)}" alt="{esc(alt)}" width="1264" height="848" decoding="async">
</figure>'''


def render_home_discovery(pages: list[dict[str, str]], current_route: str = "/") -> str:
    routes = [
        ("/assurances/activite-professionnelle", "Assurances de l’activité professionnelle"),
        ("/assurances/protection-sociale", "Protection sociale"),
        ("/assurances/epargne-retraite", "Épargne, retraite et patrimoine"),
    ]
    by_route = {page["url_proposee"]: page for page in pages}
    entries = []
    for route, label in routes:
        page = by_route[route]
        entries.append(f'''    <li>
      <h3>{route_anchor(route, label, current_route=current_route)}</h3>
      <p>{esc(visitor_copy(page))}</p>
    </li>''')
    return f'''<section class="home-univers" id="univers" aria-labelledby="univers-heading">
  <div class="home-univers-intro">
    <p class="section-note">Les grands sujets</p>
    <h2 id="univers-heading">Vos responsabilités. Vos locaux. Vos équipes.</h2>
    <p>Explorez les assurances professionnelles selon les besoins de votre activité et les projets de votre entreprise.</p>
  </div>
  <nav class="home-univers-nav" aria-label="Explorer les assurances professionnelles">
    <ul>
{chr(10).join(entries)}
    </ul>
  </nav>
</section>'''


def render_home_shortcuts(pages: list[dict[str, str]], current_route: str = "/") -> str:
    origins = [
        ("/metiers", "Par métier"),
        ("/entreprises", "Par entreprise"),
        ("/besoins", "Par besoin"),
    ]
    wanted = [
        ("/assurances/multirisque-pro/locaux-professionnels", "Assurer mes locaux"),
        ("/assurances/rc-pro", "Couvrir ma responsabilité"),
        ("/assurances/sante-prevoyance/protection-sociale-collective", "Protéger mes salariés"),
        ("/assurances/sante-prevoyance", "Me protéger comme dirigeant"),
        ("/assurances/epargne-retraite/per-individuel", "Préparer ma retraite"),
        ("/besoins/changer-assurance-professionnelle", "Changer d’assurance"),
        ("/besoins/renouvellement-assurance-professionnelle", "Renouveler mon assurance"),
        ("/entreprises/creation-entreprise", "Créer mon entreprise"),
        ("/conseils/prix-assurance-pro", "Comprendre les prix"),
        ("/contact/diagnostic-assurances", "Faire le point sur mes besoins"),
    ]
    origins_html = "\n".join(
        "      <li>" + route_anchor(route, label, current_route=current_route) + "</li>"
        for route, label in origins
    )
    needs_html = "\n".join(
        "      <li>" + route_anchor(route, label, current_route=current_route) + "</li>"
        for route, label in wanted
    )
    home_visual = SECTION_VISUALS.get("/", {}).get("Que cherchez-vous à protéger\u00a0?")
    if home_visual:
        image, alt = home_visual
        home_visual_html = f'<figure class="rich-visual home-needs-visual"><img src="img/{esc(image)}" alt="{esc(alt)}" width="1264" height="848" loading="lazy" decoding="async"></figure>'
    else:
        home_visual_html = ""
    return f'''<section class="home-needs" aria-labelledby="needs-heading">
  <div class="home-needs-inner">
    <div class="home-needs-intro">
      <p class="section-note">Un point de départ concret</p>
      <h2 id="needs-heading">Que cherchez-vous à protéger&nbsp;?</h2>
      <p>Choisissez votre métier, votre entreprise ou le besoin qui vous amène.</p>
      <nav aria-label="Choisir un point de départ">
        <ul class="origin-links">
{origins_html}
        </ul>
      </nav>
    </div>
    <div class="home-needs-list">
      <p class="needs-label">Quelques recherches fréquentes</p>
{home_visual_html}
      <ul>
{needs_html}
      </ul>
    </div>
  </div>
</section>'''

def page_html(page: dict[str, str], pages: list[dict[str, str]], tree: dict, by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    route = page["url_proposee"]
    label = page_label(page)
    preview = PREVIEW_PAGES.get(route)
    custom_content = RICH_DETAILS.get(route)
    objective = custom_content["description"] if custom_content else visitor_copy(page)
    cta_label = preview.get("cta", page.get("cta_principal", "Demander des devis")) if preview else page.get("cta_principal", "Demander des devis")
    if route in NON_DIRECT_LEAD_ROUTES and cta_label == "Demander des devis":
        cta_label = "Consulter les parcours disponibles"
    cta_overrides = {
        "/assurances/activite-professionnelle": "Faire le point sur mes besoins",
        "/assurances/rc-pro/rc-exploitation": "Préparer ma demande RC exploitation",
        "/contact/devis": "Voir les parcours existants",
        "/contact/rappel": "Consulter les options de contact",
        "/contact/diagnostic-assurances": "Voir les étapes du parcours",
        "/assurances/epargne-retraite/per-individuel": "Consulter les options de contact",
        "/assurances/epargne-retraite/gestion-patrimoine-dirigeants": "Consulter les options de contact",
        "/assurances/epargne-retraite/epargne-salariale": "Consulter les options de contact",
        "/assurances/epargne-retraite/retraite-collective": "Consulter les parcours disponibles",
        "/metiers/btp": "Consulter les parcours disponibles",
        "/metiers/btp/electricien": "Consulter les parcours disponibles",
        "/metiers/btp/macon": "Consulter les parcours disponibles",
        "/metiers/btp/peintre": "Consulter les parcours disponibles",
        "/metiers/commerces": "Consulter les parcours disponibles",
        "/metiers/commerces/boulangerie": "Consulter les parcours disponibles",
        "/metiers/commerces/commerce-alimentaire": "Consulter les parcours disponibles",
        "/metiers/commerce-de-gros": "Consulter les parcours disponibles",
        "/metiers/hotellerie-restauration": "Consulter les parcours disponibles",
        "/metiers/hotellerie-restauration/restaurant": "Consulter les parcours disponibles",
        "/metiers/hotellerie-restauration/hotel": "Consulter les parcours disponibles",
        "/metiers/artisanat": "Consulter les parcours disponibles",
        "/metiers/artisanat/coiffure-esthetique": "Consulter les parcours disponibles",
        "/metiers/industrie": "Consulter les parcours disponibles",
        "/metiers/services-conseil": "Consulter les parcours disponibles",
        "/metiers/services-conseil/consultant": "Consulter le parcours indiqué",
        "/metiers/services-conseil/freelance-informatique": "Consulter les parcours disponibles",
        "/metiers/services-conseil/agence-communication": "Consulter les parcours disponibles",
        "/metiers/sante-professions-liberales": "Consulter les parcours disponibles",
        "/metiers/sante-professions-liberales/professionnels-sante": "Consulter les parcours disponibles",
        "/metiers/sante-professions-liberales/droit-chiffre": "Consulter les parcours disponibles",
        "/metiers/immobilier": "Consulter les parcours disponibles",
        "/metiers/immobilier/syndics-gestionnaires": "Consulter les parcours disponibles",
        "/assistance/nous-contacter": "Comprendre le fonctionnement du service",
        "/assistance/suivi-demande": "Comprendre le fonctionnement du service",
    }
    cta_label = cta_overrides.get(route, cta_label)
    cta_url, external = (preview["cta_route"], False) if preview else cta_target(page)
    depth = len(route.strip("/").split("/")) if route != "/" else 0
    asset_prefix = "../" * depth
    title = custom_content["title"] if custom_content else ("Assurance professionnelle selon votre activité | Comparateur Pro" if route == "/" else f"{label} | Comparateur Pro")
    description = custom_content["description"] if custom_content else objective
    if preview:
        h1 = preview["h1"]
    elif custom_content and custom_content.get("h1"):
        h1 = custom_content["h1"]
    else:
        h1 = label if route != "/" else "Votre métier change tout."
    if len(description) > 155:
        description = description[:152].rsplit(" ", 1)[0] + "…"
    cta = f'<a class="primary-cta" href="{esc(cta_url if external else index_href(cta_url, route))}"' + (' rel="noopener noreferrer"' if external else '') + f'>{esc(cta_label)}</a>'
    content_sections = render_content_sections(page, pages, by_levels)
    if route == "/":
        image_slot = f'<figure class="home-hero-visual"><img src="{asset_prefix}img/accueil/dirigeants-atelier.jpg" alt="Deux professionnels échangent autour d’un plan dans leur atelier." width="1264" height="848" fetchpriority="high" decoding="async"></figure>'
    else:
        image_slot = page_image(page, asset_prefix)
    home_modules = (render_home_discovery(pages, route) + "\n" + render_home_shortcuts(pages, route)) if route == "/" else ""
    if external:
        # Keep each existing LP destination and its tracking parameters exactly as supplied.
        assert cta_url == LP_BY_ROUTE[route]
    body_class = "home-page" if route == "/" else "content-page"
    layout = custom_content["layout"] if custom_content else PAGE_LAYOUTS.get(page.get("type_page", ""), "product")
    if route != "/":
        body_class += f' content-system content-system--{esc(layout)}'
    intro_class = "home-masthead" if route == "/" else ("page-intro page-intro--with-image" if image_slot else "page-intro")
    canonical = f'<link rel="canonical" href="https://www.comparateurpro.fr{route if route != "/" else "/"}">'
    markup = f'''<!doctype html>
<html lang="fr" data-page-priority="{esc(page.get('priorite', ''))}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
{canonical}
  {breadcrumb_json_ld(page, by_levels)}
  <link rel="stylesheet" href="{asset_prefix}style.css">
  <script src="{asset_prefix}script.js" defer></script>
</head>
<body class="{body_class}">
{render_header(tree, route, pages).replace('{ASSET_PREFIX}', asset_prefix)}
<main id="contenu">
  {render_breadcrumb(page, by_levels, route)}
  <article data-source-row="{esc(page.get('source_row', ''))}" data-page-type="{esc(page.get('type_page', ''))}">
    <header class="{intro_class}">
      <p class="eyebrow">{esc(page_kicker(page))}</p>
      <h1>{esc(h1)}</h1>
      <p class="intro-copy">{esc(objective)}</p>
      {cta}
      {image_slot}
    </header>
    {home_modules}
    {content_sections}
  </article>
</main>
{render_footer(tree, route).replace('{ASSET_PREFIX}', asset_prefix)}
<!-- Source de cette page : onglet Arborescence, ligne Excel {esc(page.get('source_row', ''))}; URL proposée : {esc(route)}; priorité {esc(page.get('priorite', ''))}. -->
</body>
</html>
'''
    return "\n".join(line.rstrip() for line in markup.splitlines()) + "\n"


def main() -> None:
    pages = load_pages()
    tree = make_tree(pages)
    by_levels: dict[tuple[str, ...], dict[str, str]] = {}
    for page in pages:
        levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
        by_levels[levels] = page
    for page in pages:
        output = route_file(page["url_proposee"])
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(page_html(page, pages, tree, by_levels), encoding="utf-8")
    LOGO_TARGET.parent.mkdir(parents=True, exist_ok=True)
    if LOGO_SOURCE.exists():
        shutil.copy2(LOGO_SOURCE, LOGO_TARGET)
    css_file = SITE / "style.css"
    js_file = SITE / "script.js"
    if not css_file.exists():
        css_file.write_text("/* Système CSS du site. */\n", encoding="utf-8")
    if not js_file.exists():
        js_file.write_text("// Le menu natif <details> fonctionne sans script.\n", encoding="utf-8")
    print(f"Généré : {len(pages)} routes HTML sous {SITE}")


if __name__ == "__main__":
    main()
