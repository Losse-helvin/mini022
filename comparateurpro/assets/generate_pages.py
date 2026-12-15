#!/usr/bin/env python3
"""Build static HTML route files from the approved URLs inventory.

Run from anywhere with: python comparateurpro/assets/generate_pages.py
The generated site is plain static HTML; Python is not needed to host it.
"""
from __future__ import annotations

import csv
import html
import posixpath
import shutil
from pathlib import Path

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
    "Envoyer ma demande": "#formulaire",
    "Être rappelé": "/contact/rappel",
    "Identifier mes besoins": "/contact/diagnostic-assurances",
    "Découvrir les offres": "/assurances",
    "Découvrir les offres adaptées": "/assurances",
    "Trouver des offres adaptées": "/assurances",
    "Trouver une assurance adaptée": "/assurances",
    "Lire les conseils": "/conseils",
    "Voir les assurances": "/assurances",
    "Comprendre le service": "/informations/fonctionnement",
    "Nous contacter": "/assistance/nous-contacter",
}
LP_BY_ROUTE = {
    "/assurances/sante-prevoyance": "https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/loi-madelin": "https://www.comparateurpro.fr/assurance-tns-pro-v2-adw?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
    "/assurances/sante-prevoyance/protection-sociale-collective": "https://www.comparateurpro.fr/protection-sociale-collective/?ltm_source=ADW&ltm_category=462&ltm_typ=typ-categories",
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

    fixed = {
        "/": "Responsabilité, locaux, matériel, protection sociale ou retraite : découvrez les assurances à examiner selon votre activité et votre situation.",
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
    }
    if route in fixed:
        return fixed[route]
    if kind == "Page métier":
        return f"En tant que {label.lower()}, découvrez les assurances à examiner selon votre activité et les risques associés à votre métier."
    if kind in {"Page offre / LP de lead", "Page offre / mise en relation"}:
        return f"Découvrez les critères de choix, les garanties et les exclusions à examiner pour {label.lower()}. Les protections proposées varient selon les contrats."
    if kind == "Page catégorie / LP de lead":
        return f"Explorez les protections liées à {label.lower()} et les points à examiner selon votre activité. Les garanties varient selon les contrats."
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


def render_header(tree: dict, current_route: str) -> str:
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
    return f'''<a class="skip-link" href="#contenu">Aller au contenu</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{esc(index_href('/', current_route))}" aria-label="Comparateur Pro — accueil"><img src="{{ASSET_PREFIX}}img/black_logo_comparateurpro-p-1080.png" alt="Comparateur Pro" width="240" height="52"></a>
    <nav class="main-navigation" aria-label="Navigation principale">
{chr(10).join(nav)}
      <a class="header-cta" href="{esc(index_href('/contact/devis', current_route))}">Demander des devis</a>
    </nav>
  </div>
  <div class="mega-menu" id="site-navigation-panel" role="region" aria-label="Navigation secondaire" hidden></div>
{chr(10).join(templates)}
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
    label = page.get("cta_principal", "")
    if label in CTA_ROUTES:
        target = CTA_ROUTES[label]
        if target == "#formulaire":
            if route in {"/contact/devis", "/contact/rappel", "/contact/diagnostic-assurances"}:
                return route + "#formulaire", False
            return "/contact/devis#formulaire", False
        if target == route and route in {"/contact/devis", "/contact/rappel", "/contact/diagnostic-assurances"}:
            return route + "#formulaire", False
        return target, False
    return "/contact/devis", False


def get_related(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]], pages: list[dict[str, str]]) -> list[dict[str, str]]:
    levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
    related: list[dict[str, str]] = []
    for n in range(len(levels) - 1, 0, -1):
        parent = by_levels.get(levels[:n])
        if parent and parent["url_proposee"] != page["url_proposee"]:
            related.append(parent)
            break
    for other in pages:
        other_levels = tuple(other.get(f"niveau_{n}", "") for n in range(1, 5) if other.get(f"niveau_{n}"))
        if len(other_levels) == len(levels) + 1 and other_levels[:len(levels)] == levels:
            related.append(other)
    return related


def render_breadcrumb(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]], current_route: str) -> str:
    if page["url_proposee"] == "/":
        return '<nav class="breadcrumbs" aria-label="Fil d’Ariane"><ol><li><span aria-current="page">Accueil</span></li></ol></nav>'
    levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
    crumbs = [route_anchor("/", "Accueil", current_route=current_route)]
    for n in range(1, len(levels) + 1):
        ancestor = by_levels.get(levels[:n])
        if not ancestor:
            continue
        label = page_label(ancestor)
        if ancestor["url_proposee"] == page["url_proposee"]:
            crumbs.append(f'<span aria-current="page">{esc(label)}</span>')
        else:
            crumbs.append(route_anchor(ancestor["url_proposee"], label, current_route=current_route))
    return '<nav class="breadcrumbs" aria-label="Fil d’Ariane"><ol>' + ''.join(f'<li>{x}</li>' for x in crumbs) + '</ol></nav>'


def render_form_slot(page: dict[str, str]) -> str:
    route = page["url_proposee"]
    if route == "/contact/diagnostic-assurances":
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading">
  <h2 id="form-heading">Faire le point sur mes besoins</h2>
  <p>Quelques étapes pour préciser votre demande :</p>
  <ol>
    <li>Votre activité</li><li>La taille et le statut de votre entreprise</li><li>Vos locaux et vos besoins</li><li>Vos coordonnées et les informations associées à votre demande</li><li>Confirmation</li>
  </ol>
</section>'''
    if route == "/contact/devis":
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading"><h2 id="form-heading">Demander des devis</h2><p>Cette zone accueillera le formulaire de demande. Les informations demandées et l’usage de vos coordonnées seront précisés ici.</p></section>'''
    if route == "/contact/rappel":
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading"><h2 id="form-heading">Être rappelé</h2><p>Cette zone accueillera les informations nécessaires à votre demande de rappel.</p></section>'''
    if page.get("type_page") in FORM_TYPES and route not in LP_BY_ROUTE:
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading"><h2 id="form-heading">Préparer votre demande</h2><p>Cette zone accueillera les questions utiles à votre recherche d’assurance.</p></section>'''
    return ""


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
      <ul>
{needs_html}
      </ul>
    </div>
  </div>
</section>'''

def page_html(page: dict[str, str], pages: list[dict[str, str]], tree: dict, by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    route = page["url_proposee"]
    label = page_label(page)
    objective = visitor_copy(page)
    cta_label = page.get("cta_principal", "Demander des devis")
    cta_url, external = cta_target(page)
    depth = len(route.strip("/").split("/")) if route != "/" else 0
    asset_prefix = "../" * depth
    title = "Assurance professionnelle, selon votre métier" if route == "/" else label
    description = objective
    if len(description) > 155:
        description = description[:152].rsplit(" ", 1)[0] + "…"
    cta = f'<a class="primary-cta" href="{esc(cta_url if external else index_href(cta_url, route))}"' + (' rel="noopener"' if external else '') + f'>{esc(cta_label)}</a>'
    related = get_related(page, by_levels, pages)
    related_section = ""
    if related:
        related_links = "\n".join(
            "      <li>" + route_anchor(item["url_proposee"], page_label(item), current_route=route) + "</li>"
            for item in related
        )
        related_section = f'''<section aria-labelledby="related-heading">
      <h2 id="related-heading">À découvrir aussi</h2>
      <ul>
{related_links}
      </ul>
    </section>'''
    slot = render_form_slot(page)
    if route == "/":
        image_slot = f'<figure class="home-hero-visual"><img src="{asset_prefix}img/reportage-dirigeants.jpg" alt="Deux professionnels échangent autour d’un plan dans leur atelier." width="1264" height="848"></figure>'
    elif page.get("type_page") in {"Page univers", "Page secteur", "Page métier", "Page profil"}:
        image_slot = '<figure class="media-placeholder"><figcaption>Emplacement du visuel de page — à définir.</figcaption></figure>'
    else:
        image_slot = ""
    home_modules = (render_home_discovery(pages, route) + "\n" + render_home_shortcuts(pages, route)) if route == "/" else ""
    legal_note = ''
    if page.get("type_page") == "Information":
        legal_note = '<p class="editorial-validation-note">Les informations détaillées de cette rubrique seront présentées ici.</p>'
    if external:
        cta_url_value = cta_url
        # Keep the provided LP URL, including all query parameters, exactly as supplied.
        assert cta_url_value == LP_BY_ROUTE[route]
    body_class = "home-page" if route == "/" else "content-page"
    intro_class = "home-masthead" if route == "/" else "page-intro"
    return f'''<!doctype html>
<html lang="fr" data-page-priority="{esc(page.get('priorite', ''))}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="stylesheet" href="{asset_prefix}style.css">
  <script src="{asset_prefix}script.js" defer></script>
</head>
<body class="{body_class}">
{render_header(tree, route).replace('{ASSET_PREFIX}', asset_prefix)}
<main id="contenu">
  {render_breadcrumb(page, by_levels, route)}
  <article data-source-row="{esc(page.get('source_row', ''))}" data-page-type="{esc(page.get('type_page', ''))}">
    <header class="{intro_class}">
      <p class="eyebrow">{esc(page_kicker(page))}</p>
      <h1>{esc(label if route != '/' else 'Votre métier change tout.')}</h1>
      <p class="intro-copy">{esc(objective)}</p>
      {cta}
      {image_slot}
    </header>
    {legal_note}
    {home_modules}
    {related_section}
    {slot}
  </article>
</main>
{render_footer(tree, route).replace('{ASSET_PREFIX}', asset_prefix)}
<!-- Source de cette page : onglet Arborescence, ligne Excel {esc(page.get('source_row', ''))}; URL proposée : {esc(route)}; priorité {esc(page.get('priorite', ''))}. -->
</body>
</html>
'''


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
