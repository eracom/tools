# Eracom Tools — notes pour les agents IA

Site one-page de l'Eracom qui liste des outils : ceux créés par les enseignant·es et ceux choisis par les élèves (p.ex. projet Digital Tool, ID460). Public : enseignant·es et élèves. Tout est en français.

Site publié : https://code.eracom-pedagogique.ch/tools/ (dépôt : eracom/tools). Plan de production : `PLAN.md`.

## Architecture
- Même principe que eracom/glossaire-imd : site statique sans framework. `src/template.html` contient tout le HTML, le CSS et le JavaScript ; `scripts/build.py` y injecte les données (`__DATA__`) et écrit `dist/index.html`, `dist/outils.json`, et copie `images/` et `fonts/`.
- Sources : `outils/*.md` (en-tête YAML + description courte), `mots-cles.yml` (liste fermée), `createurs.yml` (clé → `nom`, `type` : staff | students | other). Les champs d'une fiche sont décrits dans `README.md`.
- Publication : GitHub Actions (`.github/workflows/pages.yml`) → GitHub Pages à chaque push sur `main`. Les pull requests ne font que `build.py --check`.
- Le site est servi dans un sous-dossier (`/tools/`) : uniquement des chemins relatifs, jamais de lien commençant par `/`.
- Filtres : deux groupes (mots-clés, créateurs). Clic simple = un seul choix dans le groupe (remplace le précédent ; sur le seul choix actif, l'annule). Maj + clic = ajoute/retire un choix. Logique ET partout (dans un groupe et entre les groupes). État dans le hash : `#mots-cles=a,b&createurs=c`. Tri : plus récents d'abord (`date`), outils `a-venir` à la fin.
- Clic sur une carte = ouvre l'outil (`url`, sinon le dépôt GitHub) dans un nouvel onglet. Champ facultatif `github: proprietaire/depot` → `build.py` en tire `depot` et `zip` (`<depot>/archive/HEAD.zip`), affichés comme bouton « Télécharger (ZIP) » + lien GitHub. Les boutons mots-clés / créateurs d'une carte activent le filtre.

## Direction visuelle
Référence : planche Space Mono de la typothèque, https://specimens.eracom.ch/s3/space-mono/
- Trois couleurs seulement : blanc, noir, jaune `#ffed00`. Le jaune sert de fond (derrière du noir), jamais de couleur de texte sur blanc.
- Space Mono pour les titres, l'interface, les dates et les métadonnées ; Space Grotesk pour les textes. Polices auto-hébergées dans `fonts/` (pas de Google Fonts).
- Frises de chevrons, filets noirs épais, faisceaux jaunes en diagonale, flèches ↗ → ; fil d'Ariane avec dossiers jaunes pour la sélection en cours.
- Pour l'instant : mode clair seulement.

## Commandes
- `pip install pyyaml` (seule dépendance).
- `python3 scripts/build.py` construit ; `--check` vérifie seulement. Toujours lancer après une modification de fiche ou du gabarit, et corriger toute « ERREUR » avant de committer (elle ferait échouer la publication).
- Vérifier l'affichage : ouvrir `dist/index.html` (fonctionne en `file://`).

## Conventions
- Un outil = un fichier `outils/<id>.md` + une image `images/<id>.<ext>`. `id` = nom du fichier, jamais renommé après publication (liens partagés).
- Descriptions : 1 à 2 phrases (~200 caractères max), rédigées pour des élèves ; pas de copier-coller depuis le site de l'outil.
- `choisi-par` : uniquement si l'élève a accepté que son nom apparaisse. Ne jamais l'ajouter de soi-même.
- Ne pas inventer d'auteur, de date ou d'URL : laisser un commentaire YAML `# À VÉRIFIER` ou un champ `note`.
- Garder le site sans dépendance externe à l'exécution, lisible au clavier (`aria-pressed`, focus visible).
- Messages de commit en français. Ne pas ajouter de ligne Co-Authored-By aux commits.
- Pas de fichier `CLAUDE.md` : Claude Code lit `AGENTS.md` quand il est seul.
