#!/usr/bin/env python3
"""
FestiTrail — générateur de déclinaison d'édition
==================================================

Ce script lit les fichiers MASTER (branding/master/festitrail-master.svg et
festitrail-mark-master.svg) — la géométrie vectorielle authentique du logo,
inchangée depuis les fichiers sources 2026 — et génère automatiquement le
pack complet d'une nouvelle édition (SVG) dans branding/<année>/svg/.

C'est LE script à utiliser chaque année pour créer une nouvelle édition
sans reconstruire le logo. Voir branding/guidelines/FESTITRAIL-BRAND-GUIDELINES.md
§ "Procédure pour créer une nouvelle édition".

Usage :
    python3 build_edition.py \
        --year 2027 \
        --ordinal "3E" \
        --date "25 AVRIL 2027" \
        --edition-color "#C8102E" \
        --url "FESTITRAIL.COM" \
        [--brand-color "#0B2345"]

Ne modifie jamais les fichiers dans master/ ni les archives historiques.
"""
import argparse
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # branding/
MASTER_DIR = os.path.join(BASE, "master")

DEFAULT_BRAND_COLOR = "#0B2345"  # bleu marine permanent FESTITRAIL (voir guidelines)

FONT_STACK = "'Arial Black', 'Helvetica Neue', Arial, sans-serif"
# NB : police de substitution pour les mentions d'édition (date / URL) uniquement.
# Le symbole et le mot FESTITRAIL restent des tracés vectoriels authentiques,
# jamais du texte live. Voir guidelines § "Typographie".


def read_master(name):
    with open(os.path.join(MASTER_DIR, name), encoding="utf-8") as f:
        return f.read()


def extract_viewbox(svg_text):
    m = re.search(r'viewBox="([\d.\- ]+)"', svg_text)
    x, y, w, h = [float(v) for v in m.group(1).split()]
    return x, y, w, h


def extract_group(svg_text):
    """Renvoie le contenu du <g>...</g> (la géométrie brute, non modifiée)."""
    m = re.search(r"<g>(.*)</g>", svg_text, re.S)
    return m.group(1)


def recolor(group_svg, word_color, mark_color):
    out = group_svg
    return out


def wrap_svg(viewbox, style_rules, body, title):
    x, y, w, h = viewbox
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" role="img" aria-label="{title}">
  <title>{title}</title>
  <style>
{style_rules}
  </style>
  <g>
{body}
  </g>
</svg>
'''


def shrink_padding(viewbox, old_pad, new_pad):
    """Recalcule un viewBox avec une marge de sécurité différente, en gardant
    exactement le même centrage de contenu (aucune géométrie modifiée)."""
    x, y, w, h = viewbox
    delta = old_pad - new_pad
    return (x + delta, y + delta, w - 2 * delta, h - 2 * delta)


def build(year, ordinal, date, edition_color, url, brand_color, out_dir):
    os.makedirs(out_dir, exist_ok=True)

    master = read_master("festitrail-master.svg")
    mark_master = read_master("festitrail-mark-master.svg")

    full_vb = extract_viewbox(master)      # padding = 24 (voir build initial)
    mark_vb = extract_viewbox(mark_master)  # padding = 20

    full_body = extract_group(master)
    mark_body = extract_group(mark_master)

    def style(word_color, mark_color):
        return (f"    .festitrail-word {{ fill: {word_color}; }}\n"
                f"    .festitrail-mark {{ fill: {mark_color}; }}")

    def mark_style(mark_color):
        return f"    .festitrail-mark {{ fill: {mark_color}; }}"

    files = {}

    # 1) Logo principal (fond clair) — texte bleu marine, symbole couleur d'édition
    files[f"festitrail-logo-{year}.svg"] = wrap_svg(
        full_vb, style(brand_color, edition_color), full_body,
        f"FestiTrail {year}")

    # 2) Logo fond sombre — texte blanc pour rester lisible, symbole inchangé
    files[f"festitrail-logo-{year}-dark.svg"] = wrap_svg(
        full_vb, style("#FFFFFF", edition_color), full_body,
        f"FestiTrail {year} (fond sombre)")

    # 3) Monochrome blanc
    files[f"festitrail-logo-{year}-white.svg"] = wrap_svg(
        full_vb, style("#FFFFFF", "#FFFFFF"), full_body,
        f"FestiTrail {year} (monochrome blanc)")

    # 4) Monochrome noir
    files[f"festitrail-logo-{year}-black.svg"] = wrap_svg(
        full_vb, style("#000000", "#000000"), full_body,
        f"FestiTrail {year} (monochrome noir)")

    # 5) Version compacte — même géométrie, marge de sécurité réduite (10 au lieu de 24)
    compact_vb = shrink_padding(full_vb, old_pad=24, new_pad=10)
    files[f"festitrail-compact-{year}.svg"] = wrap_svg(
        compact_vb, style(brand_color, edition_color), full_body,
        f"FestiTrail {year} (compact)")

    # 6) Symbole seul, couleur d'édition
    files[f"festitrail-mark-{year}.svg"] = wrap_svg(
        mark_vb, mark_style(edition_color), mark_body,
        f"FestiTrail {year} — symbole")

    # 7) Signature événement : logo + pastille "{ordinal} ÉDITION — {date}"
    x, y, w, h = full_vb
    content_maxy = y + h - 24  # bas du contenu logo (avant marge basse du master)
    badge_gap = 30
    badge_h = 70
    badge_w = 600
    cx = x + w / 2
    badge_y = content_maxy + badge_gap
    badge_x = cx - badge_w / 2
    new_bottom_pad = 30
    event_h = (badge_y + badge_h + new_bottom_pad) - y
    event_vb = (x, y, w, event_h)

    badge_svg = f'''<rect x="{badge_x:.1f}" y="{badge_y:.1f}" width="{badge_w}" height="{badge_h}" rx="{badge_h/2:.0f}" fill="{edition_color}"/>
    <text x="{cx:.1f}" y="{badge_y + badge_h/2 + 12:.1f}" text-anchor="middle" font-family="{FONT_STACK}" font-weight="900" font-size="32" letter-spacing="1" fill="#FFFFFF">{ordinal} ÉDITION — {date}</text>'''

    files[f"festitrail-event-{year}.svg"] = wrap_svg(
        event_vb, style(brand_color, edition_color), full_body + "\n    " + badge_svg,
        f"FestiTrail — {ordinal} édition — {date}")

    # 8) Version avec URL : logo + ligne "— FESTITRAIL.COM —"
    url_gap = 34
    url_h = 44
    url_y_baseline = content_maxy + url_gap + url_h * 0.72
    url_bottom_pad = 22
    url_vb_h = (content_maxy + url_gap + url_h + url_bottom_pad) - y
    url_vb = (x, y, w, url_vb_h)

    url_svg = (
        f'<text x="{cx:.1f}" y="{url_y_baseline:.1f}" text-anchor="middle" '
        f'font-family="{FONT_STACK}" font-weight="700" font-size="30" letter-spacing="2">'
        f'<tspan fill="{edition_color}">— </tspan>'
        f'<tspan fill="{brand_color}">{url.upper()}</tspan>'
        f'<tspan fill="{edition_color}"> —</tspan>'
        f'</text>'
    )

    files[f"festitrail-event-{year}-url.svg"] = wrap_svg(
        url_vb, style(brand_color, edition_color), full_body + "\n    " + url_svg,
        f"FestiTrail — {url}")

    for fname, content in files.items():
        path = os.path.join(out_dir, fname)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print("écrit :", path)

    return files


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--year", required=True)
    p.add_argument("--ordinal", required=True, help='ex: "3E"')
    p.add_argument("--date", required=True, help='ex: "25 AVRIL 2027"')
    p.add_argument("--edition-color", required=True, help='ex: "#C8102E"')
    p.add_argument("--url", default="FESTITRAIL.COM")
    p.add_argument("--brand-color", default=DEFAULT_BRAND_COLOR)
    p.add_argument("--out", default=None)
    args = p.parse_args()

    out_dir = args.out or os.path.join(BASE, args.year, "svg")
    build(args.year, args.ordinal, args.date, args.edition_color, args.url,
          args.brand_color, out_dir)
