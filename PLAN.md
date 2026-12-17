# Eracom Tools — plan de production

> Site one-page (HTML/CSS/JS) qui recense les outils créés ou choisis à l'Eracom.
> Repo : https://github.com/eracom/tools — en ligne : https://code.eracom-pedagogique.ch/tools/
> Architecture calquée sur eracom/glossaire-imd (fiches Markdown → build.py → GitHub Pages).

---

## 0. Décisions

### Tranchées
- **Pas de catégories séparées** : tout est mot-clé (Production, Typo, Utilitaires, Vidéo, Print, Pédagogie…).
- **Deux groupes de filtres combinables** : *mots-clés* × *créateur* (ex. « Visuel » par « Élèves », « Pédagogie » par « MS »).
- **Filtre gardé dans l'URL** (lien partageable à une classe).
- **Une fiche .md par outil**, images dans un dossier `images/`.
- **Outils ID460** = outils existants choisis par les élèves.
- **Publication** : GitHub Pages à chaque push sur `main` (domaine code.eracom-pedagogique.ch déjà réglé).
- **Logique des filtres** (17.12.2026) : clic = un seul choix par groupe ; **Maj + clic** = combiner plusieurs choix ; logique **ET** partout — `Typo ET Print ET Élèves`. Sélection gardée dans l'URL.
- **Clic sur une carte** = ouvre l'outil directement (nouvel onglet). La vidéo est un petit lien à part sur la carte.
- **Français seulement.**
- **Enseignant·es affiché·es en nom complet** dans le filtre et sur les cartes.
- **Tri par défaut : plus récents d'abord** → champ `date` obligatoire dans chaque fiche.
- **Images libres** : chaque auteur fournit le visuel qu'il veut → la carte impose le cadre (ratio fixe, `object-fit: cover`), pas l'image.
- **Code : même architecture que le glossaire IMD** (fiches .md, build.py, gabarit unique, chemins relatifs).
- **Visuel : inspiré de la planche Space Mono** https://specimens.eracom.ch/s3/space-mono/ (voir §3).
- **Contributions** : collègues **et élèves** via pull request GitHub (les élèves ont un compte). La relecture se fait dans la PR ; `build.py --check` tourne automatiquement sur chaque PR.
- **Outils « à venir »** : carte grisée « bientôt », sans lien.
- **Outils ID460** : la description est rédigée par l'élève, relue par l'enseignant·e dans la PR. Le nom de l'élève ou de la classe est affiché **seulement si l'élève le souhaite** (champ `choisi-par` facultatif).
- **Fichier d'instructions IA : `AGENTS.md`** (lu par Claude Code, Codex, Cursor… ; pas de CLAUDE.md à côté, sinon Claude Code ignore AGENTS.md).

### Encore ouvertes
Aucune pour l'instant.

---

## 1. Structure du dépôt

```
tools/
├── outils/                ← une fiche .md par outil (source à éditer)
│   ├── class-icons-generator.md
│   └── …
├── images/                ← une image par outil, même nom que la fiche
│   └── class-icons-generator.webp
├── mots-cles.yml          ← liste fermée des mots-clés (clé → libellé)
├── createurs.yml          ← enseignants, groupes (clé → nom, type)
├── src/template.html      ← le site (HTML + CSS + JS dans un seul fichier)
├── fonts/                 ← Space Mono + grotesque, auto-hébergées
├── scripts/build.py       ← vérifie les fiches et construit dist/
├── .github/workflows/pages.yml
├── README.md              ← comment ajouter un outil
└── AGENTS.md              ← notes pour les agents IA (Claude Code, Codex, Cursor…)
```

`dist/` (non versionné) contient `index.html` (données intégrées, marche aussi en `file://`), `images/` copié, et `outils.json`.

## 2. Format d'une fiche

`outils/class-icons-generator.md`

```markdown
---
id: class-icons-generator
titre: "Générateur d'icônes"
url: https://code.eracom-pedagogique.ch/class-icons-generator/
createurs: [ac]
mots-cles: [production, print, visuel]
statut: en-ligne
date: 2025-09-01
video: https://vimeo.com/…        # facultatif
---
Génère des jeux d'icônes cohérents pour les classes à partir de formes simples.
```

Outil choisi par les élèves :

```markdown
---
id: figma
titre: "Figma"
url: https://www.figma.com/
auteur: "Figma Inc."              # le vrai créateur, affiché sur la carte
createurs: [eleves]               # pour le filtre
choisi-par: "Classe 1re IMD 2026" # facultatif, au choix de l'élève (nom, classe, ou rien)
mots-cles: [visuel, web]
statut: en-ligne
date: 2026-06-15
---
Outil de design d'interface collaboratif…
```

Règles :
- `id` = nom du fichier = nom de l'image ; minuscules, tirets ; jamais renommé après publication.
- Image : `images/<id>.webp|.jpg|.png|.gif`, visuel libre. Recommandé : ≥ 1200 px de large, < 500 Ko. La carte l'affiche dans un cadre 16:10 (`object-fit: cover`). Absente → placeholder + avertissement au build ; trop lourde → avertissement.
- Description = le texte après l'en-tête : **1 à 2 phrases, ~160 caractères max**.
- `statut` : `en-ligne` | `a-venir`.
- `date` : `AAAA-MM-JJ`, date de mise en ligne (ou d'ajout pour un outil externe) → tri « plus récents d'abord ».
- `auteur` (facultatif) : texte libre affiché ; s'il manque, on affiche le nom des `createurs`.

### `mots-cles.yml`
```yaml
production: Production
typo: Typographie
utilitaires: Utilitaires
video: Vidéo
print: Print
pedagogie: Pédagogie
visuel: Visuel
web: Web
```
Liste fermée : un mot-clé inconnu dans une fiche = **erreur au build** (évite « typo » / « typographie » / « Typo »).

### `createurs.yml`
```yaml
ms:            { nom: "MS",            type: staff }
ac:  { nom: "AC",  type: staff }
eleves:        { nom: "Élèves",        type: students }
autres:        { nom: "Autres",        type: other }
```
Le filtre « Créateur » affiche : chaque enseignant·e (type `staff`), puis « Élèves », puis « Autres ». Un bouton « Enseignant·es » peut regrouper tous les `staff`.

## 3. Filtres et URL

- Deux rangées de boutons : **Mots-clés** et **Créateur**, plus « Tout » / « Réinitialiser ».
- Logique : clic = un seul choix par groupe ; Maj + clic = plusieurs ; ET partout.
- Tri : plus récents d'abord (`date`).
- Carte entière cliquable → outil dans un nouvel onglet ; lien vidéo séparé (n'ouvre pas l'outil).
- Compteur : « 7 outils ». État vide : « Aucun outil pour cette combinaison » + bouton réinitialiser.
- Les mots-clés sans résultat dans la sélection courante sont grisés (pas cachés).
- URL en hash, comme le glossaire :
  `#mots-cles=pedagogie&createurs=ms`
  `#mots-cles=video&createurs=eleves`
  Lu au chargement, mis à jour à chaque clic (`history.replaceState`), réagit à `hashchange`.
- Clic sur un mot-clé ou un nom **sur une carte** = active ce filtre.
- Boutons accessibles : `aria-pressed`, focus visible ; transitions avec View Transitions si disponible (comme usecue, en fallback simple).

## 4. Inventaire initial (v1)

État au 15.12.2026 : 10 fiches, 10 images, 0 erreur au build.

| id | Titre | Mots-clés | Créateurs | Statut | Image | Texte |
|----|-------|-----------|-----------|--------|-------|-------|
| class-icons-generator | Générateur d'icônes de classe | production, visuel | ac | en-ligne | ☑ | ☑ |
| planche-contact-video | Planche-contact vidéo | production, video, print | ms | en-ligne | ☑ | ☑ |
| font-selector | Font-selector (ex-Type-selector) | typo | ms | en-ligne | ☑ | ☑ |
| fontes | Typothèque — navigateur de fontes | typo | eleves | en-ligne | ☑ | ☑ |
| typo | Typo Eracom — infos | typo, pedagogie | ms | en-ligne | ☑ | ☑ |
| typo-specimens | Galerie de spécimens | typo, print, visuel | eleves | en-ligne | ☑ | ☑ |
| framer-copypasta | Copy-paste for Framer | utilitaires, web | ms | en-ligne | ☑ | ☑ |
| glossaire-imd | Glossaire IMD | pedagogie | ms | en-ligne | ☑ | ☑ |
| eval-tool | eval-tool | pedagogie | ms | a-venir | ☑ | ☐ à compléter |
| project-status | project-status | pedagogie | ms | a-venir | ☑ | ☐ à compléter |
| (ID460 ×n) | à récolter | … | eleves | en-ligne | ☐ | ☐ |

À récolter : créateurs manquants, liste des outils ID460.

## 5. Étapes

### Étape 1 · Squelette technique — fait (13.12.2026)
- [x] `mots-cles.yml`, `createurs.yml`, 9 fiches (les 6 outils en ligne + 3 « à venir »), sans images pour l'instant
- [x] `scripts/build.py` : vérifications (id = fichier, champs, mots-clés et créateurs connus, statut, date, URL, image présente / < 500 Ko, longueur de description), `--check`, écriture de `dist/`
- [x] `src/template.html` : premier gabarit dans le style de la planche (filtres 2 groupes, hash URL, compteurs, fil d'Ariane, cartes, « bientôt »)
- [x] Polices Space Mono + Space Grotesk auto-hébergées (`fonts/`, OFL)
- [x] `README.md` (ajouter un outil), `AGENTS.md`, `.gitignore` (`dist/`)
- [x] `.github/workflows/pages.yml` et `.github/pull_request_template.md` : à placer à la main
- [x] Vérifier dans *Settings → Pages* que la source est **GitHub Actions**
- [x] Compléter les `# À VÉRIFIER` des fiches (créateurs, dates) et le nom complet de `ms` dans `createurs.yml`

### Étape 2 · Contenu
- [x] Toutes les fiches de l'inventaire (+ Glossaire IMD, Font-selector publié)
- [x] Images de tous les outils, en WebP (visuels libres)
- [ ] Récolte des outils ID460 (+ textes des élèves)

### Étape 3 · Design
Référence : https://specimens.eracom.ch/s3/space-mono/ (planche spécimen Space Mono, eracom Typothèque).

**Ce qu'on reprend de l'image**
- **Trois couleurs** : blanc, noir, **un jaune pur** (≈ `#FFED00`) comme seul accent. Pas d'autre couleur, pas de dégradé.
- **Typo** : **Space Mono** (titres, filtres, dates, métadonnées) + une **grotesque** pour les descriptions (Space Grotesk, ou la grotesque de la planche). Polices **auto-hébergées** dans `fonts/` (pas de Google Fonts à l'exécution).
- **Frises de chevrons** (`VVVV` / `ΛΛΛΛ`) pleine largeur comme séparateurs : header, au-dessus des filtres, pied de page. En CSS (motif SVG en `background-repeat`) ou en texte Space Mono gras.
- **Filets noirs épais** horizontaux entre les rangées.
- **Faisceaux jaunes en diagonale** (triangles qui traversent la page derrière le contenu) : 1–2 dans la page, en SVG fixe ou `clip-path`, jamais derrière un texte long.
- **Carte = vignette du bas de la planche** : image, puis **titre à gauche / date à droite** sur une ligne en grotesque, puis description et auteur en mono petit corps.
- **Flèches** (↑ ↓ → ↗) de Space Mono comme signes d'interface (lien externe ↗, tri ↓).
- **Fil d'Ariane avec dossiers jaunes** (`Tools → Typo → Élèves`) : affiche l'état des filtres actifs. Reprend directement le bas de la planche.
- Gros titre « Eracom Tools » en Space Mono très grand, comme « Space Mono » en haut de la planche.

**Comportements**
- Filtre actif = fond jaune, texte noir. Survol d'une carte = image qui passe en jaune (fond jaune + `mix-blend-mode: multiply`, effet présent sur la planche) ou cadre jaune.
- Carte « bientôt » : image en niveaux de gris, étiquette « bientôt » en Space Mono, non cliquable.
- Mode sombre : fond noir, texte blanc, jaune inchangé (à valider sur maquette ; sinon clair seulement).
- Contraste : jaune utilisé en fond derrière du noir, jamais en texte sur blanc (illisible).

**À faire**
- [ ] Maquette (Figma) desktop + mobile : header, frises, filtres, fil d'Ariane, grille, carte, carte « bientôt », état vide
- [ ] Tester la grille avec des visuels très différents (captures, illustrations, GIF) — à refaire avec les vraies images
- [x] Choisir la grotesque des descriptions et vérifier sa licence pour l'auto-hébergement → Space Grotesk (OFL)

### Étape 4 · Intégration (1 jour)
- [x] `src/template.html` : grille responsive, cartes générées depuis les données injectées
- [x] Filtres 2 groupes + hash URL + compteur + état vide
- [x] Images `loading="lazy"` ; vidéo : lien séparé sur la carte
- [ ] Images : `width`/`height` (le cadre 16:10 évite déjà les sauts de mise en page) ; vidéo en `<dialog>` si besoin (v2)
- [x] Chemins relatifs uniquement (site dans le sous-dossier `/tools/`)
- [x] Meta : title, description, og:title, favicon
- [ ] Image Open Graph (`og:image`)

### Étape 5 · Mise en ligne et doc (2 h)
- [x] Push sur `main` → vérifier https://code.eracom-pedagogique.ch/tools/ (en ligne depuis le 13.12.2026 ; actions passées en Node 24)
- [ ] Tests Safari / Chrome / Firefox / mobile, Lighthouse
- [x] `README.md` : « Ajouter un outil » en 4 étapes (fiche, image, build --check, push)
- [x] `AGENTS.md` : architecture + conventions (pas de CLAUDE.md : Claude Code lit AGENTS.md s'il est seul)
- [x] `README.md` section « Contribuer » : pull request pour les collègues
- [ ] Guide élève « Ajouter ton outil » (fork → fiche + image → PR), en pas-à-pas avec captures
- [x] Modèle de PR (`.github/pull_request_template.md`) : case « je veux / ne veux pas que mon nom apparaisse », image fournie, description relue
- [x] Lien « Proposer un outil » dans le pied de page → README#ajouter-un-outil

**Conseil** : commencer par l'étape 1 avec 3–4 vraies fiches. Le build qui vérifie les mots-clés évitera le désordre quand les collègues ajouteront des outils.
