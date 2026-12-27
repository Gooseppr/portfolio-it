# Schémas et preuves visuelles / Visuals and evidence

Les schémas sont des SVG autonomes : ils expliquent un flux applicatif, sans se substituer à une capture ou à une recette. Les captures déjà présentes dans le portfolio restent distinctes.

## Un langage graphique réutilisable

Le principe reprend celui de l'atelier visuel de PPR-Solution (rayons cohérents, pictogrammes techniques, relations explicites, différenciation des états, lecture mobile). Les couleurs sont adaptées à la direction artistique du portfolio :
- Encre et crème pour les informations et la structure.
- Jade pour le flux normal et l'étape acceptée ; ambre pour une exception, une réserve ou un contrôle à reprendre.
- Les mots et les pictogrammes identifient les états : la couleur ne porte jamais seule le sens.
- Chaque flèche décrit une relation réelle et annoncée ; un trajet non documenté n'est jamais inventé.
- Chaque SVG contient un `title`, une `desc`, un `viewBox` et du texte lisible sans animation.

### Composer selon la question, pas selon un modèle unique

- **Flux linéaire** pour expliquer un passage d'un système à l'autre (formulaire, lecteur).
- **Embranchement** pour une décision : un tronc commun, deux flèches qui rejoignent chacune un groupe nommé. Un groupe en pointillés rassemble les étapes appartenant à la même issue ; il ne signifie pas une étape supplémentaire.
- **Résultat de test** : associer le résultat à son flux, puis montrer l'avant/après et le rejeu dans le même groupe. La branche exclue ne doit jamais sembler rejoindre l'import.
- **Relations** : regrouper les rôles d'un lieu sans flèches chronologiques si l'ordre n'est pas attesté.
- **Boucle** pour la révision, nommée selon le but du retour.

Pour chaque graphique, supprimer ce qui ne répond pas à la question du lecteur. Espacer les blocs pour laisser le temps de suivre le chemin (flèches qui atteignent clairement leur destination, aucun texte au-dessus d'un connecteur, aucune ambiguïté entre deux branches). Vérifier que le sens reste évident sans légende extérieure et sans dépendre de la couleur. À l'échelle d'un téléphone, prévoir une vue agrandie pour les détails.

Les vues FR et EN partagent la même composition. Les schémas et la preuve de démonstration sont générés par `python3 scripts/generate-diagrams.py`, à partir de primitives XML/SVG réutilisables. Ils ne nécessitent aucune bibliothèque côté navigateur. Le code est utilisable comme base de nouvelles illustrations pédagogiques, avec adaptation des couleurs et des pictogrammes au site cible.

## Intégration dans le portfolio

Les cartes de projet restent légères (titre, texte, statut et cinq technologies au maximum). Les SVG, preuves et captures ne sont insérés qu’à l’ouverture du détail. Les diagrammes supplémentaires montrent l’architecture ou le fonctionnement lorsque cela apporte une information utile : lecteur et moteur e-facturation distincts, déploiement GitHub/Vercel et données Supabase, site et messagerie MPA2S, laboratoire QuickData, AppOrgappr, chaîne S1000D et Devlauncher. Ils s’appuient sur les descriptions de projet existantes ou la documentation de leurs dépôts ; aucun secret, identifiant d’infrastructure ni détail de l’IA Orosound n’est publié. Les missions de formation et Orosound ne reçoivent pas de schéma générique.

## Résultat de démonstration

`assets/evidence/odoo-demo.json` contient uniquement la synthèse d'un test effectué le 9 décembre 2026 dans une base de test Odoo, à partir de lignes fictives : nombre de lignes exploitables/écartées, changement de prix, identité de l'enregistrement et rejeu. Ce n'est pas une capture de l'interface Odoo, ni un cas client. Les graphiques de résultat sont générés à partir de cette synthèse, pas de nombres décoratifs inventés.

## Vérification

Relire le sens des étapes, les statuts et les limites, vérifier la traduction, puis rendre chaque SVG à une largeur proche d'un téléphone pour contrôler les textes, les flèches et les contrastes. Prévoir le lien de téléchargement ou d'agrandissement et une alternative textuelle. Ne pas publier de documents client ni de captures de systèmes internes.

