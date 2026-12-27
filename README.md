# portfolio-it

Portfolio personnel de **Grégoire Elmacin** — support cloud et applicatif, intégration des systèmes métier et documentation XML.

Mon parcours relie le diagnostic d’incidents, les infrastructures cloud, les ERP et les flux de données à la formation technique. Les langages et l’automatisation sont des outils au service de ces objectifs.

## Sommaire

- **Parcours** — expérience professionnelle, formations et missions.
- **Réalisations** — projets phares, missions freelance et expérimentations ; statuts et preuves distincts.
- **Compétences** — six domaines de pratique en synthèse : expériences réelles, missions indépendantes et sujets en progression.
- **Contact** — email, LinkedIn et GitHub.

Site statique en un fichier ([index.html](index.html)), sans build. Les données de parcours, projets et compétences sont centralisées dans les tableaux JavaScript du fichier.

## Développement

Ouvrir directement `index.html` dans un navigateur. Vérifier la navigation, les cartes, les domaines de pratique et les modales sur ordinateur et mobile.

Contrôle de la structure et des rendus JavaScript (Node.js, sans dépendance) :

```sh
node --test tests/portfolio.test.cjs
```

Ces tests ne remplacent pas la recette visuelle sur navigateur réel.

## Déploiement

GitHub Pages : branche `main`, dossier racine. [Portfolio](https://gooseppr.github.io/portfolio-it/).

🥭 Fait avec attention.

## Français et anglais

`index.html` est la page française de référence. `index.en.html` est sa version anglaise statique, avec traduction des données de parcours, projets, compétences et détails située dans `content/en.json`. Les visiteurs passent d'une version à l'autre via FR/EN, sans dépendance de traduction en ligne.

Après modification du contenu ou des composants, mettre la traduction à jour puis lancer :

```sh
node scripts/build-en.cjs
node scripts/build-en.cjs --check
node --test tests/portfolio.test.cjs
```

Schémas SVG bilingues : `python3 scripts/generate-diagrams.py`. Voir [conventions visuelles et preuve de démonstration](docs/VISUALS.md).
