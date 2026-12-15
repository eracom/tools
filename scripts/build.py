#!/usr/bin/env python3
"""Construit le site Eracom Tools.

Lit outils/*.md (une fiche par outil : en-tête YAML + courte description),
mots-cles.yml et createurs.yml, vérifie les données, puis écrit dans dist/ :
  - index.html   le site complet (données intégrées, fonctionne aussi en file://)
  - outils.json  toutes les fiches
  - images/      les visuels des outils
  - fonts/       les polices

Usage : python3 scripts/build.py          construit
        python3 scripts/build.py --check  vérifie seulement (échoue en cas d'erreur)
"""
import datetime, json, pathlib, re, shutil, sys
import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / 'dist'
STATUTS = {'en-ligne', 'a-venir'}
TYPES = {'staff', 'students', 'other'}
REQUIRED = ['id', 'titre', 'createurs', 'mots-cles', 'statut', 'date']
OPTIONAL = ['url', 'github', 'auteur', 'choisi-par', 'video', 'note']
IMG_EXT = ['.webp', '.jpg', '.jpeg', '.png', '.gif', '.avif']
IMG_MAX_KO = 500
DESC_MAX = 200
ID_RE = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
URL_RE = re.compile(r'^https?://\S+$')
# github : « proprietaire/depot » ou l'adresse complète du dépôt
GITHUB_RE = re.compile(r'^(?:https?://github\.com/)?([A-Za-z0-9-]+)/([A-Za-z0-9._-]+?)(?:\.git)?/?$')

errors, warnings, notes = [], [], []


def load_yaml(name):
    path = ROOT / name
    try:
        data = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    except FileNotFoundError:
        errors.append(f'{name} : fichier manquant'); return {}
    except yaml.YAMLError as e:
        errors.append(f'{name} : YAML invalide ({e})'); return {}
    if not isinstance(data, dict):
        errors.append(f'{name} : doit être une liste « clé: valeur »'); return {}
    return data


def load_mots_cles():
    data = load_yaml('mots-cles.yml')
    for k, v in data.items():
        if not ID_RE.match(str(k)): errors.append(f'mots-cles.yml : clé « {k} » invalide (minuscules, chiffres, tirets)')
        if not isinstance(v, str) or not v.strip(): errors.append(f'mots-cles.yml : « {k} » sans libellé')
    return {str(k): str(v) for k, v in data.items()}


def load_createurs():
    data = load_yaml('createurs.yml')
    out = {}
    for k, v in data.items():
        if not ID_RE.match(str(k)): errors.append(f'createurs.yml : clé « {k} » invalide (minuscules, chiffres, tirets)')
        if not isinstance(v, dict) or not v.get('nom'):
            errors.append(f'createurs.yml : « {k} » sans nom'); continue
        if v.get('type') not in TYPES:
            errors.append(f'createurs.yml : « {k} », type « {v.get("type")} » inconnu (attendu : {", ".join(sorted(TYPES))})'); continue
        out[str(k)] = dict(nom=str(v['nom']), type=v['type'])
    return out


def front_matter(path):
    txt = path.read_text(encoding='utf-8')
    m = re.match(r'^---\n(.*?)\n---\n?(.*)$', txt, re.S)
    if not m:
        errors.append(f'{path.name} : en-tête --- manquant'); return None, ''
    try:
        fm = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError as e:
        errors.append(f'{path.name} : en-tête YAML invalide ({e})'); return None, ''
    return fm, m.group(2).strip()


def as_list(v):
    if v is None: return []
    return v if isinstance(v, list) else [v]


def find_image(tid):
    for ext in IMG_EXT:
        p = ROOT / 'images' / f'{tid}{ext}'
        if p.exists(): return p
    return None


def load_outils(mots, createurs):
    outils = []
    for f in sorted((ROOT / 'outils').glob('*.md')):
        fm, body = front_matter(f)
        if fm is None: continue
        n = f.name
        for k in REQUIRED:
            if fm.get(k) in (None, '', []): errors.append(f'{n} : champ « {k} » manquant')
        for k in set(fm) - set(REQUIRED) - set(OPTIONAL):
            errors.append(f'{n} : champ « {k} » inconnu (attendu : {", ".join(REQUIRED + OPTIONAL)})')

        tid = str(fm.get('id', ''))
        if tid != f.stem: errors.append(f'{n} : id « {tid} » différent du nom du fichier « {f.stem} » (mettre id: {f.stem}, ou renommer le fichier)')
        if not ID_RE.match(f.stem): errors.append(f'{n} : nom de fichier invalide (minuscules, chiffres, tirets)')

        statut = fm.get('statut')
        if statut not in STATUTS: errors.append(f'{n} : statut « {statut} » inconnu (attendu : {", ".join(sorted(STATUTS))})')

        url = fm.get('url')
        depot = zip_url = None
        if fm.get('github'):
            gm = GITHUB_RE.match(str(fm['github']).strip())
            if gm:
                depot = f'https://github.com/{gm.group(1)}/{gm.group(2)}'
                zip_url = f'{depot}/archive/HEAD.zip'   # ZIP de la branche par défaut
            else:
                errors.append(f'{n} : github « {fm["github"]} » invalide (attendu : proprietaire/depot, ex. eracom/tools)')
        if statut == 'en-ligne' and not url and not depot:
            errors.append(f'{n} : « url » ou « github » obligatoire quand statut: en-ligne')
        for k in ('url', 'video'):
            if fm.get(k) and not URL_RE.match(str(fm[k])): errors.append(f'{n} : {k} « {fm[k]} » invalide (doit commencer par http:// ou https://)')

        d = fm.get('date')
        if isinstance(d, datetime.datetime): d = d.date()
        if not isinstance(d, datetime.date):
            if d is not None: errors.append(f'{n} : date « {d} » invalide (format AAAA-MM-JJ)')
            d = None

        kw = [str(k) for k in as_list(fm.get('mots-cles'))]
        for k in kw:
            if k not in mots: errors.append(f'{n} : mot-clé « {k} » absent de mots-cles.yml (clés possibles : {", ".join(mots)})')
        cr = [str(c) for c in as_list(fm.get('createurs'))]
        for c in cr:
            if c not in createurs: errors.append(f'{n} : créateur « {c} » absent de createurs.yml (clés possibles : {", ".join(createurs)} ; pour un nom libre, utiliser le champ auteur)')

        if not body: errors.append(f'{n} : description manquante (texte sous l\'en-tête)')
        elif len(body) > DESC_MAX: warnings.append(f'{n} : description longue ({len(body)} caractères, viser {DESC_MAX} max)')

        img = find_image(tid)
        if img is None:
            warnings.append(f'{n} : pas d\'image (images/{tid}.webp, .jpg, .png…) → visuel de remplacement')
        elif img.stat().st_size > IMG_MAX_KO * 1024:
            warnings.append(f'{img.relative_to(ROOT)} : {img.stat().st_size // 1024} Ko (viser moins de {IMG_MAX_KO} Ko)')

        if fm.get('note'): notes.append(f'{n} : {fm["note"]}')

        outils.append(dict(
            id=tid, titre=str(fm.get('titre', '')), url=url, statut=statut,
            date=d.isoformat() if d else '', createurs=cr, motsCles=kw,
            auteur=fm.get('auteur'), choisiPar=fm.get('choisi-par'), video=fm.get('video'),
            depot=depot, zip=zip_url,
            image=f'images/{img.name}' if img else None, description=body,
        ))

    # images orphelines
    ids = {o['id'] for o in outils}
    for p in sorted((ROOT / 'images').glob('*')):
        if p.suffix.lower() in IMG_EXT and p.stem not in ids:
            warnings.append(f'images/{p.name} : aucun outil avec l\'id « {p.stem} » (l\'image doit porter le même nom que l\'id de la fiche)')

    # plus récents d'abord ; les outils « à venir » à la fin
    outils.sort(key=lambda o: (o['date'], o['titre'].lower()), reverse=True)
    outils.sort(key=lambda o: o['statut'] == 'a-venir')
    return outils


def main():
    check = '--check' in sys.argv
    mots = load_mots_cles()
    createurs = load_createurs()
    outils = load_outils(mots, createurs)

    for w in warnings: print(f'attention : {w}')
    for nt in notes: print(f'note : {nt}')
    for e in errors: print(f'ERREUR : {e}')
    print(f'{len(outils)} outil(s), {len(errors)} erreur(s), {len(warnings)} avertissement(s)')
    if errors: sys.exit(1)
    if check: return

    data = dict(outils=outils, motsCles=mots, createurs=createurs)
    js = json.dumps(data, ensure_ascii=False).replace('</', '<\\/')
    tpl = (ROOT / 'src' / 'template.html').read_text(encoding='utf-8')
    if '__DATA__' not in tpl:
        print('ERREUR : src/template.html ne contient pas __DATA__'); sys.exit(1)

    if DIST.exists(): shutil.rmtree(DIST)
    DIST.mkdir()
    (DIST / 'index.html').write_text(tpl.replace('__DATA__', js), encoding='utf-8')
    (DIST / 'outils.json').write_text(json.dumps(outils, ensure_ascii=False, indent=2), encoding='utf-8')
    for d in ('images', 'fonts'):
        if (ROOT / d).exists(): shutil.copytree(ROOT / d, DIST / d)
    print(f'construit : {DIST.relative_to(ROOT)}/index.html')


if __name__ == '__main__':
    main()
