# FestiTrail — Mini charte graphique

Version 1.0 — 19 août 2026
Référence technique du pack `branding/`.

---

## 1. Composition du logo

Le logo FestiTrail est composé de deux éléments distincts, toujours associés
dans les mêmes proportions et le même agencement (symbole à gauche, mot à
droite — jamais empilé, jamais réorganisé) :

1. **Le symbole** — un rayonnement de type "soleil" (7 rayons de longueurs
   inégales) associé à un profil de montagne à deux sommets, dessiné en un
   seul style de trait continu. C'est l'**élément variable** : sa couleur
   change à chaque édition.
2. **Le mot FESTITRAIL** — logotype vectorisé (tracés, pas de police live),
   toujours en majuscules, graisse extra-bold. C'est l'**élément permanent** :
   sa couleur reste stable d'une édition à l'autre.

Ces deux éléments constituent le **MASTER** (`master/festitrail-master.svg`) :
aucune date, aucune mention d'édition, aucune URL n'y figurent jamais.

## 2. Couleurs officielles

### Couleur de marque (permanente)

| | |
|---|---|
| Rôle | Couleur du mot FESTITRAIL, stable chaque année |
| HEX | `#0B2345` |
| RGB | 11, 35, 69 |
| CMYK (approx.) | 84, 49, 0, 73 |
| Nom interne | `festitrail-navy` |

✅ **Validé par le client (19 août 2026)**. Le fichier source 2025 utilisait
un bleu marine légèrement différent (`#0A225B`, mesuré par échantillonnage
pixel) ; le bleu 2026 (`#0B2345`, valeur exacte extraite du SVG vectoriel) a
été confirmé comme référence officielle.

### Nom de marque

✅ **Validé par le client (19 août 2026)** : le nom s'écrit **FESTITRAIL**
— un seul mot, tout en majuscules, sans apostrophe, comme en 2026. La
graphie 2025 (« FESTI'TRAIL », avec apostrophe) est définitivement
abandonnée.

### Couleurs d'édition (variables)

| Édition | Couleur | HEX | Source |
|---|---|---|---|
| 2025 | Jaune | `#F6D245` | échantillonnage exact, FESTITRAIL-01.png |
| 2026 | Vert | `#51DC82` | valeur exacte, Logo1.svg / Logo2.svg |
| **2027** | **Rouge** | **`#C8102E`** | **proposée, aucune source — validée par le client** |

**Rôle de la couleur d'édition** : appliquée uniquement au symbole
soleil/montagne, et aux éléments graphiques secondaires propres à l'édition
(pastille de date, tirets encadrant l'URL). Le mot FESTITRAIL n'adopte
**jamais** la couleur d'édition sur fond clair.

### Règle de changement de couleur d'une édition à l'autre

1. Le bleu marine (`#0B2345`) ne change pas.
2. Seule la couleur du symbole change.
3. La nouvelle couleur doit rester dans une gamme de saturation/luminosité
   comparable aux précédentes (couleurs franches, "drapeau", pas de pastel)
   pour garder une cohérence de famille visuelle d'édition en édition.
4. Toujours vérifier le contraste symbole/fond (WCAG AA minimum recommandé
   pour les usages numériques).

## 3. Fonds autorisés

| Fond | Fichier à utiliser |
|---|---|
| Fond clair / blanc | `festitrail-logo-{année}.svg` (mot bleu marine, symbole couleur d'édition) |
| Fond sombre (bleu marine, noir, photo sombre) | `festitrail-logo-{année}-dark.svg` (mot blanc, symbole couleur d'édition) |
| Fond photo / texturé, usage 1 couleur imposé | `festitrail-logo-{année}-white.svg` ou `-black.svg` (monochrome) |

Ne jamais poser le fichier "fond clair" (texte bleu marine) sur un fond
sombre : le mot devient illisible. C'est l'erreur d'usage la plus fréquente.

## 4. Marges de sécurité

Le master est livré avec une marge de sécurité déjà intégrée dans le
`viewBox` (24 unités autour du contenu réel, soit ~8 % de la hauteur du
logo). Ne pas recadrer plus serré que la version "compacte" fournie
(marge réduite à 10 unités) : en dessous, les rayons du soleil touchent
le bord visuel et le logo perd en respiration.

Règle simple : laisser toujours, autour du logo, un espace libre au moins
égal à la hauteur d'une lettre du mot FESTITRAIL.

## 5. Taille minimale

- **Logo complet (symbole + mot)** : 120 px de large minimum à l'écran /
  30 mm minimum en impression, en dessous le mot devient difficile à lire.
- **Symbole seul** : lisible dès 32 px. En dessous de 24 px, les rayons fins
  du soleil se confondent — voir § Favicon.

## 6. Versions monochromes

Deux versions sont fournies pour les usages une couleur (tampon, gravure,
impression textile un ton, fax, filigrane) :

- `festitrail-logo-{année}-white.svg` — 100 % blanc, pour poser sur fond
  foncé ou photo.
- `festitrail-logo-{année}-black.svg` — 100 % noir, pour poser sur fond
  clair, documents niveaux de gris, presse.

## 7. Mauvaises utilisations à éviter

- Ne pas recolorer le mot FESTITRAIL avec la couleur d'édition (perte de la
  permanence de marque).
- Ne pas séparer le symbole et le mot dans une même communication sans raison
  (le symbole seul est un usage secondaire, pas un remplacement du logo).
- Ne pas étirer, incliner ou déformer le logo (respecter le ratio du
  `viewBox`, ne jamais fixer `width`/`height` séparément sans conserver le
  ratio).
- Ne pas ajouter d'ombre portée, de contour, de dégradé ou d'effet 3D non
  présent dans les fichiers sources.
- Ne pas recréer le mot FESTITRAIL en tapant du texte dans une police
  quelconque : c'est un tracé vectorisé, jamais une police live.
- Ne pas utiliser une couleur d'édition en dehors de la gamme "couleur
  franche" définie au §2 (pas de pastel, pas de couleur de marque tierce).

## 8. Typographie

Le mot FESTITRAIL et le symbole sont des **tracés vectoriels** (paths/
polygones), pas du texte — aucune police n'est requise pour les afficher,
aucune dépendance de police pour le web ou l'impression.

Les mentions secondaires ajoutées pour une édition (date, URL) sont, elles,
du **texte SVG live** (`<text>`), car la police exacte utilisée dans le
fichier source pour la ligne "CANNES ET CLAIRAN" (2026) n'est pas identifiée
ni fournie avec les sources. Une pile de police système sans risque de
licence a été utilisée :

```
font-family: 'Arial Black', 'Helvetica Neue', Arial, sans-serif;
```

**Point à valider** : si vous connaissez le nom de la police d'origine
(probable famille géométrique gras type Montserrat/Poppins/Sofia Pro Black),
elle peut être substituée dans `build_edition.py` (constante `FONT_STACK`)
et web-embarquée pour un rendu plus proche de l'identité complète.

## 9. Nomenclature des fichiers

```
festitrail-logo-{année}.svg          logo principal, fond clair
festitrail-logo-{année}-dark.svg     logo principal, fond sombre
festitrail-logo-{année}-white.svg    monochrome blanc
festitrail-logo-{année}-black.svg    monochrome noir
festitrail-compact-{année}.svg       version compacte (marge réduite)
festitrail-mark-{année}.svg          symbole seul
festitrail-event-{année}.svg         logo + signature "3E ÉDITION — date"
festitrail-event-{année}-url.svg     logo + festitrail.com
```

Suffixes réservés : `-dark`, `-white`, `-black`, `-print`, `-social`,
`-transparent`, suivis au besoin d'une taille en pixels (`-1024`, `-512`…).
Aucun `final.svg`, `test.svg`, `logo-new.svg` : chaque fichier généré par le
script porte un nom explicite et daté par édition.

## 10. Procédure pour créer une nouvelle édition (ex. 2028)

1. Choisir la couleur d'édition (HEX) — voir règles au §2.
2. Depuis `branding/scripts/`, lancer :

   ```bash
   python3 build_edition.py \
     --year 2028 \
     --ordinal "4E" \
     --date "JOUR MOIS 2028" \
     --edition-color "#XXXXXX" \
     --url "FESTITRAIL.COM"
   ```

3. Le script régénère automatiquement les 8 fichiers SVG dans
   `branding/2028/svg/`, à partir du MASTER — sans toucher à la géométrie du
   logo ni aux éditions précédentes.
4. Ouvrir les SVG dans un navigateur ou Illustrator pour validation visuelle.
5. Exporter les PNG/PDF/favicons/social avec les mêmes réglages que 2027
   (voir `branding/2027/` comme référence de structure — tailles, marges,
   noms de fichiers identiques, seule l'année change).
6. Ajouter l'entrée de couleur correspondante dans `master/tokens.json`.
7. Ne jamais écraser `master/festitrail-master.svg` ni les dossiers
   d'éditions passées.

C'est la seule procédure nécessaire : dire *"crée la déclinaison FestiTrail
2028 avec telle couleur"* suffit ensuite pour relancer ce processus.

## 11. Couverture Facebook événementielle

Gabarit réutilisable, construit sur le master (même logique que le §10).
Direction retenue : **Piste A — Identité/Premium** (fond marine plein,
symbole en hero qui déborde à droite, texte calé dans la zone sûre).
Deux autres pistes explorées (Trail/Mouvement, Territoire) n'ont pas été
retenues — voir le journal ci-dessous.

- Canvas : 1640×624 px (résolution 2× recommandée par Facebook).
- Zone sûre (visible desktop + mobile, avec marge) : rectangle centré
  920×500, de x=400 à x=1320 et y=60 à y=560. Le mobile ne montre qu'une
  bande centrale d'environ 1110 px de large — toute information essentielle
  (logo, date, lieu) doit rester dans cette zone.
- Zone à ne jamais utiliser pour du texte : bas-gauche, 380×260 px,
  masquée par la photo de profil sur desktop.

Régénérer pour une nouvelle édition :

```bash
python3 branding/scripts/build_facebook_cover.py \
  --year 2028 --ordinal "4E" --date "JOUR MOIS 2028" \
  --location "CANNES-ET-CLAIRAN — GARD" \
  --edition-color "#XXXXXX" --url "festitrail.com"
```

Produit `source/<slug>-source.svg` (propre) et `guides/<slug>-safezone.svg`
(zones sûres visibles) dans `branding/<année>/social/facebook/`. Les exports
PNG/JPG s'obtiennent ensuite en ouvrant ce SVG dans un navigateur (ou
Illustrator) et en exportant en 1640×624 — voir la note en bas du script.

## 12. Journal des décisions

| Date | Décision | Statut |
|---|---|---|
| 19/08/2026 | Nom de marque : FESTITRAIL, sans apostrophe | ✅ Validé |
| 19/08/2026 | Bleu marine permanent : `#0B2345` | ✅ Validé |
| 19/08/2026 | Rouge d'édition 2027 : `#C8102E` | ✅ Validé |
| 19/08/2026 | Police de secours (date/URL) : Arial Black / Helvetica Neue | ✅ Validé |
| 19/08/2026 | Photo de profil réseaux sociaux (fond marine + symbole rouge seul) | ❌ Refusée — à retravailler |
| 19/08/2026 | Photo de profil retravaillée (logo complet recadré, fond blanc) | ✅ Validé |
| 19/08/2026 | Couverture Facebook 2027 — direction « Piste A, Identité/Premium » (parmi 3 propositions) | ✅ Livré (`festitrail-2027-facebook-cover.*`) |
| 20/08/2026 | Couverture Facebook 2027 — variante photo (départ arche 2026, spectateurs du mur recadrés hors champ) | ✅ **Validée et retenue comme version définitive** |
| 20/08/2026 | Confettis ajoutés sur la variante photo | ❌ Retirés à la demande du client |
| 20/08/2026 | URL affichée : `FESTITRAIL.COM` → `WWW.FESTITRAIL.COM` (les deux versions) | ✅ Validé |

---

*Document généré dans le cadre de l'audit et de la normalisation de
l'identité FestiTrail (août 2026), mis à jour au fil des validations
client.*
