#!/usr/bin/env python3
"""
FestiTrail — générateur de couverture Facebook événementielle
================================================================

Construit la couverture Facebook officielle d'une édition à partir du
MASTER (branding/master/) — même principe que build_edition.py : la
géométrie du logo n'est jamais redessinée, seules les couleurs et les
mentions d'édition (date, lieu, URL) changent d'une année à l'autre.

Direction retenue (validée le 19/08/2026) : PISTE A — IDENTITÉ / PREMIUM.
Fond bleu marine plein, symbole en hero qui déborde du cadre à droite,
lignes topographiques discrètes, texte calé dans la zone sûre Facebook.

Usage :
    python3 build_facebook_cover.py \
        --year 2027 \
        --ordinal "3E" \
        --date "25 AVRIL 2027" \
        --location "CANNES-ET-CLAIRAN — GARD" \
        --edition-color "#C8102E" \
        --url "FESTITRAIL.COM"

Produit, dans branding/<année>/social/facebook/ :
  source/<slug>-source.svg      version propre, éditable
  guides/<slug>-safezone.svg    version de travail avec zones sûres visibles
  (les exports PNG/JPG sont générés séparément par le pipeline de rendu —
   voir la note en bas de ce fichier)
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_edition import read_master, extract_viewbox, DEFAULT_BRAND_COLOR  # noqa: E402


def extract_class_elements(svg_text, cls):
    """Renvoie uniquement les éléments <path/polygon/rect class="cls" .../>
    du master — jamais l'ensemble du groupe, pour ne pas faire fuiter
    l'autre élément (symbole ou mot) avec une couleur non maîtrisée."""
    pattern = re.compile(rf'<(polygon|path|rect)\s+class="{cls}"([^>]*?)/>')
    return "\n".join(f'<{tag} class="{cls}"{attrs}/>' for tag, attrs in pattern.findall(svg_text))

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # branding/

W, H = 1640, 624  # canvas Facebook recommandé (résolution 2x)

# Zone sûre réelle (recadrage mobile Facebook, bande centrale ~1110px sur 1640,
# avec marge de confort) et zone masquée par la photo de profil (desktop).
SAFE_LEFT, SAFE_RIGHT = 400, 1320
SAFE_TOP, SAFE_BOTTOM = 60, 560
PROFILE_ZONE = (0, H - 260, 380, 260)

FONT_STACK = "'Arial Narrow', 'Arial Black', 'Helvetica Neue', Arial, sans-serif"
BODY_STACK = "'Helvetica Neue', Arial, sans-serif"


def place(bbox, tx, ty, tw):
    bx, by, bw, bh = bbox
    scale = tw / bw
    th = bh * scale
    return f"translate({tx - bx*scale:.2f},{ty - by*scale:.2f}) scale({scale:.5f})", th


def build(year, ordinal, date, location, url, edition_color, brand_color, out_dir, slug):
    master = read_master("festitrail-master.svg")

    # bbox du symbole et du mot, mesurées une fois sur le master (voir guidelines §9)
    MARK_BBOX = (120.51, 372.8, 441.87, 254.41)
    WORD_BBOX = (310.43, 541.98, 569.11, 68.75)

    mark_body = extract_class_elements(master, "festitrail-mark")
    word_body = extract_class_elements(master, "festitrail-word")

    def mark(tx, ty, tw, color):
        t, th = place(MARK_BBOX, tx, ty, tw)
        return f'<g transform="{t}"><style>.festitrail-mark{{fill:{color};}}</style>{mark_body}</g>', th

    def wordmark(tx, ty, tw, color):
        t, th = place(WORD_BBOX, tx, ty, tw)
        return f'<g transform="{t}"><style>.festitrail-word{{fill:{color};}}</style>{word_body}</g>', th

    parts = [f'<rect width="{W}" height="{H}" fill="{brand_color}"/>']

    for i, r in enumerate([260, 340, 420, 500]):
        parts.append(f'<circle cx="1180" cy="60" r="{r}" fill="none" stroke="#FFFFFF" '
                     f'stroke-width="1.4" opacity="{0.05 + i*0.012}"/>')

    m, _ = mark(1010, 40, 900, edition_color)
    parts.append(m)

    parts.append(f'''<defs><linearGradient id="scrimFB" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{brand_color}" stop-opacity="1"/>
      <stop offset="0.7" stop-color="{brand_color}" stop-opacity="0.94"/>
      <stop offset="1" stop-color="{brand_color}" stop-opacity="0"/>
    </linearGradient></defs>''')
    parts.append(f'<rect width="1160" height="{H}" fill="url(#scrimFB)"/>')

    x0 = SAFE_LEFT
    w, wh = wordmark(x0, 186, 490, "#FFFFFF")
    parts.append(w)
    parts.append(f'<text x="{x0}" y="290" font-family="{BODY_STACK}" font-weight="700" '
                 f'font-size="24" letter-spacing="4" fill="{edition_color}">{ordinal} ÉDITION</text>')
    parts.append(f'<text x="{x0-4}" y="378" font-family="{FONT_STACK}" font-weight="700" '
                 f'font-size="82" letter-spacing="0.5" fill="#FFFFFF">{date}</text>')
    parts.append(f'<text x="{x0}" y="424" font-family="{BODY_STACK}" font-weight="600" '
                 f'font-size="26" letter-spacing="1" fill="#FFFFFF" opacity="0.88">{location}</text>')
    parts.append(f'<line x1="{x0}" y1="452" x2="{x0+220}" y2="452" stroke="{edition_color}" stroke-width="3"/>')
    parts.append(f'<text x="{x0}" y="490" font-family="{BODY_STACK}" font-weight="600" '
                 f'font-size="18" letter-spacing="3" fill="#FFFFFF" opacity="0.6">{url.upper()}</text>')

    body = "\n  ".join(parts)
    clean_svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
                 f'width="{W}" height="{H}">\n'
                 f'  <title>FestiTrail — {ordinal} édition — {date}</title>\n'
                 f'  {body}\n</svg>\n')

    sx, sy = SAFE_LEFT, SAFE_TOP
    sw, sh = SAFE_RIGHT - SAFE_LEFT, SAFE_BOTTOM - SAFE_TOP
    px, py, pw, ph = PROFILE_ZONE
    guide = f'''
  <rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="none" stroke="#00E5FF" stroke-width="4" stroke-dasharray="14 10"/>
  <text x="{sx+16}" y="{sy+34}" font-family="{BODY_STACK}" font-size="20" font-weight="700" fill="#00E5FF">ZONE SÛRE MOBILE + DESKTOP — {sw}×{sh}</text>
  <rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="#00E5FF" opacity="0.18"/>
  <text x="{px+16}" y="{py+34}" font-family="{BODY_STACK}" font-size="18" font-weight="700" fill="#BFF6FF">ZONE MASQUÉE — PHOTO DE PROFIL</text>
  <rect x="0" y="0" width="{W}" height="{H}" fill="none" stroke="#00E5FF" stroke-width="2" opacity="0.4"/>
  <text x="{W-16}" y="30" text-anchor="end" font-family="{BODY_STACK}" font-size="18" fill="#00E5FF">CANVAS {W}×{H} (upload 2×) — recadrage mobile ≈1110px de large, centré</text>
'''
    safezone_svg = clean_svg.replace("</svg>", guide + "</svg>")

    src_dir = os.path.join(out_dir, "source")
    guide_dir = os.path.join(out_dir, "guides")
    os.makedirs(src_dir, exist_ok=True)
    os.makedirs(guide_dir, exist_ok=True)

    src_path = os.path.join(src_dir, f"{slug}-source.svg")
    guide_path = os.path.join(guide_dir, f"{slug}-safezone.svg")
    with open(src_path, "w", encoding="utf-8") as f:
        f.write(clean_svg)
    with open(guide_path, "w", encoding="utf-8") as f:
        f.write(safezone_svg)

    print("écrit :", src_path)
    print("écrit :", guide_path)
    return src_path, guide_path


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--year", required=True)
    p.add_argument("--ordinal", required=True, help='ex: "3E"')
    p.add_argument("--date", required=True, help='ex: "25 AVRIL 2027"')
    p.add_argument("--location", required=True, help='ex: "CANNES-ET-CLAIRAN — GARD"')
    p.add_argument("--url", default="festitrail.com")
    p.add_argument("--edition-color", required=True)
    p.add_argument("--brand-color", default=DEFAULT_BRAND_COLOR)
    p.add_argument("--out", default=None)
    args = p.parse_args()

    out_dir = args.out or os.path.join(BASE, args.year, "social", "facebook")
    slug = f"festitrail-{args.year}-facebook-cover"
    build(args.year, args.ordinal, args.date, args.location, args.url,
          args.edition_color, args.brand_color, out_dir, slug)

# NOTE — export PNG/JPG :
# Ce script produit le SVG source (vectoriel, la vraie source de vérité).
# Les exports raster (PNG haute définition + JPG optimisé Facebook) sont
# générés à partir de ce SVG via un rendu navigateur (canvas), car les
# polices système utilisées (Arial Black/Helvetica Neue) ne sont pas
# rasterisables fiablement par les bibliothèques Python pures. Voir
# branding/2027/social/facebook/exports/ pour les fichiers déjà produits ;
# pour une nouvelle édition, ouvrir le SVG source dans un navigateur ou
# Illustrator et exporter en PNG (1640×624) puis JPG qualité ~85.
