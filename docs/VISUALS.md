# Schémas et preuves visuelles / Visuals and evidence

Les schémas sont des SVG autonomes : ils expliquent un flux applicatif, sans se substituer à une capture ou à une recette. Les captures déjà présentes dans le portfolio restent distinctes.

## Un langage graphique réutilisable

Le principe reprend celui de l'atelier visuel de PPR-Solution (rayons cohérents, pictogrammes techniques, relations explicites, différenciation des états, lecture mobile). Les couleurs sont adaptées à la direction artistique du portfolio :
- Encre et crème pour les informations et la structure.
- Jade pour le flux normal et l'étape acceptée ; ambre pour une exception, une réserve ou un contrôle à reprendre.
- Les mots et les pictogrammes identifient les états : la couleur ne porte jamais seule le sens.
- Chaque flèche décrit une relation réelle et annoncée ; un trajet non documenté n'est jamais inventé.
- Chaque SVG contient un `title`, une `desc`, un `viewBox` et du texte lisible sans animation.

Les vues FR et EN partagent la même composition. Les cinq schémas sont générés par `python3 scripts/generate-diagrams.py`, à partir de primitives XML/SVG réutilisables. Ils ne nécessitent aucune bibliothèque côté navigateur. Le code est utilisable comme base de nouvelles illustrations pédagogiques, avec adaptation des couleurs et des pictogrammes au site cible.

## Résultat de démonstration

`assets/evidence/odoo-demo.json` contient uniquement la synthèse d'un test effectué le 9 décembre 2026 dans une base de test Odoo, à partir de lignes fictives : nombre de lignes exploitables/écartées, changement de prix, identité de l'enregistrement et rejeu. Ce n'est pas une capture de l'interface Odoo, ni un cas client. Les graphiques de résultat sont générés à partir de cette synthèse, pas de nombres décoratifs inventés.

## Vérification

Relire le sens des étapes, les statuts et les limites, vérifier la traduction, puis rendre chaque SVG à une largeur proche d'un téléphone pour contrôler les textes, les flèches et les contrastes. Prévoir le lien de téléchargement ou d'agrandissement et une alternative textuelle. Ne pas publier de documents client ni de captures de systèmes internes.

