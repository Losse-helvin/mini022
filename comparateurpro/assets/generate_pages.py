#!/usr/bin/env python3
"""Build static HTML route files from the approved URLs inventory.

Run from anywhere with: python comparateurpro/assets/generate_pages.py
The generated site is plain static HTML; Python is not needed to host it.
"""
from __future__ import annotations

import csv
import html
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
    "Assurances à comparer": "Assurances à comparer",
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
    return next((page[key] for key in ("niveau_4", "niveau_3", "niveau_2", "niveau_1") if page.get(key)), "Comparateur Pro")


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


def route_anchor(route: str, label: str, cls: str = "") -> str:
    class_attr = f' class="{esc(cls)}"' if cls else ""
    return f'<a{class_attr} href="{esc(route)}">{esc(label)}</a>'


def render_tree_list(node: dict, depth: int = 0) -> str:
    if not node["children"]:
        return ""
    indent = "  " * depth
    items = []
    for child in node["children"].values():
        if not child["route"]:
            continue
        nested = render_tree_list(child, depth + 1)
        links = [route_anchor(child["route"], child["label"])]
        lp = LP_BY_ROUTE.get(child["route"])
        if lp:
            links.append(route_anchor(lp, "Accéder à la LP SEA existante — association à valider"))
        inner = "\n".join("  " * (depth + 2) + link for link in links)
        if nested:
            inner += "\n" + nested
        items.append("  " * (depth + 1) + "<li>\n" + inner + "\n" + "  " * (depth + 1) + "</li>")
    return indent + "<ul>\n" + "\n".join(items) + "\n" + indent + "</ul>"


def render_header(tree: dict) -> str:
    nav = []
    for family in NAV_ORDER:
        item = tree["children"].get(family)
        if not item or not item["route"]:
            continue
        nav.append(f'''      <details class="nav-menu">
        <summary>{esc(NAV_LABELS[family])}</summary>
        <div class="mega-menu">
          {route_anchor(item["route"], "Voir toute la rubrique", "menu-overview")}
{render_tree_list(item, depth=5)}
        </div>
      </details>''')
    nav_markup = "\n".join(nav)
    return f'''<a class="skip-link" href="#contenu">Aller au contenu</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="/" aria-label="Comparateur Pro — accueil"><img src="{{ASSET_PREFIX}}img/black_logo_comparateurpro-p-1080.png" alt="Comparateur Pro" width="240" height="52"></a>
    <nav class="main-navigation" aria-label="Navigation principale">
{nav_markup}
      <a class="header-cta" href="/contact/devis">Demander des devis</a>
    </nav>
  </div>
</header>'''


def render_footer(tree: dict) -> str:
    sections = []
    for family in NAV_ORDER:
        item = tree["children"].get(family)
        if item and item["route"]:
            sections.append("    <li>" + route_anchor(item["route"], NAV_LABELS[family]) + "</li>")
    links = sections + [
        "    <li>" + route_anchor("/contact", "Devis et mise en relation") + "</li>",
        "    <li>" + route_anchor("/assistance", "Aide et contact") + "</li>",
        "    <li>" + route_anchor("/informations/qui-sommes-nous", "Qui sommes-nous ?") + "</li>",
        "    <li>" + route_anchor("/informations/fonctionnement", "Comment fonctionne Comparateur Pro ?") + "</li>",
        "    <li>" + route_anchor("/informations/partenaires-transparence", "Partenaires et transparence") + "</li>",
        "    <li>" + route_anchor("/informations/mentions-legales", "Mentions légales") + "</li>",
        "    <li>" + route_anchor("/informations/confidentialite", "Confidentialité") + "</li>",
        "    <li>" + route_anchor("/informations/cookies", "Gestion des cookies") + "</li>",
        "    <li>" + route_anchor("/informations/reclamations", "Réclamations et médiation") + "</li>",
        "    <li>" + route_anchor("/informations/accessibilite", "Accessibilité") + "</li>",
    ]
    return f'''<footer class="site-footer">
  <div class="footer-brand">
    <a href="/" aria-label="Comparateur Pro — accueil"><img src="{{ASSET_PREFIX}}img/black_logo_comparateurpro-p-1080.png" alt="Comparateur Pro" width="200" height="43"></a>
    <p>Comparateur Pro est une plateforme de génération de demandes qualifiées et de mise en relation avec des assureurs partenaires. Comparateur Pro n’est pas un assureur.</p>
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
        if target == "#formulaire" and route != "/contact/devis":
            return "/contact/devis#formulaire", False
        if target == route and route in {"/contact/devis", "/contact/rappel", "/contact/diagnostic-assurances"}:
            return "#formulaire", False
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


def render_breadcrumb(page: dict[str, str], by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    if page["url_proposee"] == "/":
        return '<nav class="breadcrumbs" aria-label="Fil d’Ariane"><ol><li><span aria-current="page">Accueil</span></li></ol></nav>'
    levels = tuple(page.get(f"niveau_{n}", "") for n in range(1, 5) if page.get(f"niveau_{n}"))
    crumbs = [route_anchor("/", "Accueil")]
    for n in range(1, len(levels) + 1):
        ancestor = by_levels.get(levels[:n])
        if not ancestor:
            continue
        label = page_label(ancestor)
        if ancestor["url_proposee"] == page["url_proposee"]:
            crumbs.append(f'<span aria-current="page">{esc(label)}</span>')
        else:
            crumbs.append(route_anchor(ancestor["url_proposee"], label))
    return '<nav class="breadcrumbs" aria-label="Fil d’Ariane"><ol>' + ''.join(f'<li>{x}</li>' for x in crumbs) + '</ol></nav>'


def render_form_slot(page: dict[str, str]) -> str:
    route = page["url_proposee"]
    if route == "/contact/diagnostic-assurances":
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading">
  <h2 id="form-heading">Diagnostic des besoins en assurance</h2>
  <p>Emplacement du formulaire progressif — parcours à développer et transmission à valider.</p>
  <ol>
    <li>Activité</li><li>Taille de l’entreprise et statut</li><li>Locaux et besoins</li><li>Coordonnées et transmission de la demande</li><li>Confirmation</li>
  </ol>
</section>'''
    if route == "/contact/devis":
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading"><h2 id="form-heading">Demander des devis</h2><p>Emplacement du formulaire de demande de devis — champs, routage et confirmation à définir. La demande sera orientée vers des assureurs partenaires selon le parcours validé.</p></section>'''
    if route == "/contact/rappel":
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading"><h2 id="form-heading">Être rappelé</h2><p>Emplacement du parcours de rappel — formulaire ou parcours existant à identifier.</p></section>'''
    if page.get("type_page") in FORM_TYPES and route not in LP_BY_ROUTE:
        return '''<section class="form-placeholder" id="formulaire" aria-labelledby="form-heading"><h2 id="form-heading">Demande de mise en relation</h2><p>Emplacement du formulaire associé — disponibilité de l’offre, critères partenaires, qualification et routage à valider.</p></section>'''
    return ""


def render_home_shortcuts(pages: list[dict[str, str]]) -> str:
    wanted = [
        "/assurances/activite-professionnelle",
        "/assurances/multirisque-pro/locaux-professionnels",
        "/assurances/rc-pro",
        "/assurances/sante-prevoyance/protection-sociale-collective",
        "/assurances/sante-prevoyance",
        "/assurances/epargne-retraite/per-individuel",
        "/besoins/changer-assurance-professionnelle",
        "/besoins/renouvellement-assurance-professionnelle",
        "/entreprises/creation-entreprise",
        "/conseils/prix-assurance-pro",
        "/contact/diagnostic-assurances",
    ]
    by_route = {p["url_proposee"]: p for p in pages}
    labels = {
        "/assurances/activite-professionnelle": "Assurer mon entreprise",
        "/assurances/multirisque-pro/locaux-professionnels": "Assurer mes locaux",
        "/assurances/rc-pro": "Couvrir ma responsabilité",
        "/assurances/sante-prevoyance/protection-sociale-collective": "Protéger mes salariés",
        "/assurances/sante-prevoyance": "Me protéger en tant que dirigeant",
        "/assurances/epargne-retraite/per-individuel": "Préparer ma retraite",
        "/besoins/changer-assurance-professionnelle": "Changer d’assurance",
        "/besoins/renouvellement-assurance-professionnelle": "Renouveler mon assurance",
        "/entreprises/creation-entreprise": "Créer mon entreprise",
        "/conseils/prix-assurance-pro": "Comparer les tarifs",
        "/contact/diagnostic-assurances": "Diagnostic des besoins",
    }
    items = [by_route[r] for r in wanted if r in by_route]
    links = "\n".join(
        "      <li>" + route_anchor(item["url_proposee"], labels[item["url_proposee"]]) + "</li>"
        for item in items
    )
    return f'''<section aria-labelledby="shortcuts-heading">
  <h2 id="shortcuts-heading">Entrer par mon besoin</h2>
  <ul>
{links}
  </ul>
</section>'''


def page_html(page: dict[str, str], pages: list[dict[str, str]], tree: dict, by_levels: dict[tuple[str, ...], dict[str, str]]) -> str:
    route = page["url_proposee"]
    label = page_label(page)
    objective = page.get("objectif_contenu", "")
    cta_label = page.get("cta_principal", "Demander des devis")
    cta_url, external = cta_target(page)
    depth = len(route.strip("/").split("/")) if route != "/" else 0
    asset_prefix = "../" * depth
    title = "Comparateur Pro" if route == "/" else f"{label} | Comparateur Pro"
    description = objective
    if len(description) > 155:
        description = description[:152].rsplit(" ", 1)[0] + "…"
    cta = f'<a class="primary-cta" href="{esc(cta_url)}"' + (' rel="noopener"' if external else '') + f'>{esc(cta_label)}</a>'
    related = get_related(page, by_levels, pages)
    related_section = ""
    if related:
        related_links = "\n".join(
            "      <li>" + route_anchor(item["url_proposee"], page_label(item)) + "</li>"
            for item in related
        )
        related_section = f'''<section aria-labelledby="related-heading">
      <h2 id="related-heading">Pages liées</h2>
      <ul>
{related_links}
      </ul>
    </section>'''
    slot = render_form_slot(page)
    image_slot = '<figure class="media-placeholder"><figcaption>Emplacement du visuel de page — à définir.</figcaption></figure>' if page.get("type_page") in {"Accueil", "Page univers", "Page secteur", "Page métier", "Page profil"} else ''
    home_modules = render_home_shortcuts(pages) if route == "/" else ""
    legal_note = ''
    if page.get("type_page") == "Information":
        legal_note = '<p class="editorial-validation-note">Texte de cette page à compléter et à valider avant publication.</p>'
    lead_note = ''
    if route in LP_BY_ROUTE:
        lead_note = '<p class="destination-note">Destination de mise en relation associée dans le classeur — mapping et contenu de la LP à valider.</p>'
    if external:
        cta_url_value = cta_url
        # Keep the provided LP URL, including all query parameters, exactly as supplied.
        assert cta_url_value == LP_BY_ROUTE[route]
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
<body>
{render_header(tree).replace('{ASSET_PREFIX}', asset_prefix)}
<main id="contenu">
  {render_breadcrumb(page, by_levels)}
  <article data-source-row="{esc(page.get('source_row', ''))}" data-page-type="{esc(page.get('type_page', ''))}">
    <header class="page-intro">
      <p class="eyebrow">{esc(page.get('type_page', ''))}</p>
      <h1>{esc(label if route != '/' else 'Comparateur Pro')}</h1>
      <p class="intro-copy">{esc(objective)}</p>
      {cta}
      {image_slot}
      {lead_note}
    </header>
    {legal_note}
    {home_modules}
    {related_section}
    {slot}
  </article>
</main>
{render_footer(tree).replace('{ASSET_PREFIX}', asset_prefix)}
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
    (SITE / "style.css").write_text("/* Étape 2 : emplacement du système CSS à réaliser à l’étape 3. */\n", encoding="utf-8")
    (SITE / "script.js").write_text("// Étape 2 : emplacement du JavaScript ; le menu natif <details> fonctionne sans script.\n", encoding="utf-8")
    print(f"Généré : {len(pages)} routes HTML sous {SITE}")


if __name__ == "__main__":
    main()
