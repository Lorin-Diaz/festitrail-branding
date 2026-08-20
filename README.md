# FestiTrail — Pack d'identité visuelle

Ce dossier contient le master permanent du logo FestiTrail et le pack
d'identité complet de l'édition 2027 (bleu marine + rouge), générés à partir
des fichiers sources historiques (2025 jaune, 2026 vert) sans en modifier la
géométrie.

Voir **[guidelines/FESTITRAIL-BRAND-GUIDELINES.md](guidelines/FESTITRAIL-BRAND-GUIDELINES.md)**
pour la charte complète (couleurs, règles d'usage, procédure de nouvelle
édition).

```
branding/
├── master/                      logo maître, indépendant de toute édition
│   ├── festitrail-master.svg        symbole + mot FESTITRAIL (couleurs en variables)
│   ├── festitrail-mark-master.svg   symbole seul (couleur en variable)
│   └── tokens.json                  couleurs officielles documentées
│
├── 2027/                        déclinaison officielle 3e édition (25 avril 2027)
│   ├── svg/     8 fichiers vectoriels (principal, fond sombre, mono, compact,
│   │            symbole, signature date, signature URL)
│   ├── png/     exports transparents 512/1024/2048 px + variantes
│   ├── print/   PDF vectoriels + PNG 3000 px (300 dpi équivalent)
│   ├── social/  photo de profil 1080×1080, bannière 1500×500
│   │   └── facebook/   couverture Facebook événementielle (Piste A validée)
│   │       ├── source/   SVG source propre et éditable
│   │       ├── exports/  PNG HD + JPG optimisé (1640×624)
│   │       └── guides/   version de travail avec zones sûres visibles
│   └── icons/   favicon.ico, favicon PNG, apple-touch-icon, android-chrome
│
├── guidelines/
│   └── FESTITRAIL-BRAND-GUIDELINES.md
│
├── scripts/
│   ├── build_edition.py         régénère le pack logo complet pour une nouvelle année
│   └── build_facebook_cover.py  régénère la couverture Facebook pour une nouvelle année
│
└── archive/
    └── README.md                 pointeurs vers les sources 2025/2026 (non dupliquées)
```

**Sources historiques** : inchangées, toujours à leur emplacement d'origine
(`FESTI'TRAIL25/`, `LOGO FESTITRAIL 26/`, `LOGO FESTITRAIL/`).

**Pour 2028 et après** : voir la procédure au §10 de la charte —
une seule commande régénère tout le pack SVG.
