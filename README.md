# portfolio-it

Portfolio personnel de **Grégoire Elmacin** — support cloud et applicatif, intégration des systèmes métier et documentation XML.

Mon parcours relie le diagnostic d’incidents, les infrastructures cloud, les ERP et les flux de données à la formation technique. Les langages et l’automatisation sont des outils au service de ces objectifs.

## Sommaire

- **Parcours** — expérience professionnelle, formations et missions.
- **Réalisations** — projets phares, missions freelance et expérimentations ; statuts et preuves distincts.
- **Compétences** — cartographie par famille et contexte : entreprise, freelance, projets, formation ou apprentissage.
- **Contact** — email, LinkedIn et GitHub.

Site statique en un fichier ([index.html](index.html)), sans build. Les données de parcours, projets et compétences sont centralisées dans les tableaux JavaScript du fichier.

## Développement

Ouvrir directement `index.html` dans un navigateur. Vérifier la navigation, les cartes, les filtres et les modales sur ordinateur et mobile.

Contrôle de la structure et des rendus JavaScript (Node.js, sans dépendance) :

```sh
node --test tests/portfolio.test.cjs
```

Ces tests ne remplacent pas la recette visuelle sur navigateur réel.

## Déploiement

GitHub Pages : branche `main`, dossier racine. [Portfolio](https://gooseppr.github.io/portfolio-it/).

🥭 Fait avec attention.
