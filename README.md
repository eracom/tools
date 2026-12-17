# Eracom Tools

Une liste d'outils pour l'Eracom : les outils créés par les enseignant·es et les outils choisis par les élèves (projet Digital Tool, ID460).

Site : https://code.eracom-pedagogique.ch/tools/

## Construire en local

```sh
pip install pyyaml
python3 scripts/build.py          # construit dist/
python3 scripts/build.py --check  # vérifie seulement
open dist/index.html              # le site marche aussi ouvert comme fichier
```

Le site est publié automatiquement à chaque push sur `main`. Sur une pull request, les fiches sont seulement vérifiées.

## Contenu

| Dossier / fichier | Contenu |
|---|---|
| `outils/` | une fiche Markdown par outil (source à éditer) |
| `images/` | une image par outil, même nom que la fiche |
| `mots-cles.yml` | la liste des mots-clés (liste fermée) |
| `createurs.yml` | les enseignant·es et les groupes (Élèves, Autres) |
| `src/template.html` | le site (HTML, CSS et JavaScript dans un seul fichier) |
| `scripts/build.py` | vérifie les fiches et construit `dist/` |
| `fonts/` | Space Mono et Space Grotesk (licence OFL) |

## Ajouter un outil

1. **Fork** ce dépôt (ou crée une branche si tu as accès en écriture).
2. Crée `outils/<id>.md`. L'`id` est en minuscules avec des tirets, par exemple `figma` ou `planche-contact-video` :

   ```markdown
   ---
   id: figma
   titre: "Figma"
   url: https://www.figma.com/
   auteur: "Figma Inc."
   createurs: [eleves]
   choisi-par: "Prénom N., 1re IMD 2026"
   mots-cles: [visuel, web]
   statut: en-ligne
   date: 2026-12-13
   ---
   Une ou deux phrases qui disent ce que fait l'outil et à quoi il sert.
   ```

3. Ajoute l'image `images/<id>.webp` (ou `.jpg`, `.png`, `.gif`) : visuel libre, au moins 1200 px de large, moins de 500 Ko. Elle est affichée recadrée en 16:10.
4. Ouvre une **pull request**. La vérification automatique dit s'il y a une erreur ; un·e enseignant·e relit puis fusionne.

### Les champs

| Champ | Obligatoire | Contenu |
|---|---|---|
| `id` | oui | identique au nom du fichier ; ne plus le changer une fois publié |
| `titre` | oui | nom de l'outil |
| `url` | si `en-ligne` | adresse de l'outil en ligne |
| `github` | non | dépôt GitHub (`proprietaire/depot`, ex. `eracom/font-selector`, ou l'adresse complète) → ajoute un bouton « Télécharger (ZIP) » de la branche principale. Pour un outil qui n'existe qu'en téléchargement, `github` peut remplacer `url` : la carte mène alors au dépôt. |
| `createurs` | oui | une ou plusieurs clés de `createurs.yml` (`eleves` pour un outil choisi par les élèves) |
| `mots-cles` | oui | une ou plusieurs clés de `mots-cles.yml` |
| `statut` | oui | `en-ligne` ou `a-venir` (carte grisée « bientôt ») |
| `date` | oui | `AAAA-MM-JJ`, date de mise en ligne ou d'ajout ; sert au tri |
| `auteur` | non | qui a fait l'outil, si ce n'est pas un des `createurs` (ex. « Figma Inc. ») |
| `choisi-par` | non | nom ou classe de l'élève qui a choisi l'outil — **seulement si l'élève le veut** |
| `video` | non | lien vers une vidéo explicative |
| `note` | non | remarque interne, non affichée (affichée par `build.py`) |

Un mot-clé ou un créateur qui n'existe pas encore : l'ajouter dans `mots-cles.yml` ou `createurs.yml` dans la même pull request.

## Filtres et liens

On filtre par mot-clé et par créateur. Un clic choisit un filtre (et remplace le précédent du même groupe) ; recliquer le filtre actif l'annule. **Maj + clic** ajoute ou retire un filtre sans toucher aux autres : les filtres se combinent alors en **et** (Typo + Print = les outils qui ont les deux). La sélection est gardée dans l'adresse, par exemple `#mots-cles=typo,print&createurs=eleves`, pour envoyer un lien filtré à une classe.
