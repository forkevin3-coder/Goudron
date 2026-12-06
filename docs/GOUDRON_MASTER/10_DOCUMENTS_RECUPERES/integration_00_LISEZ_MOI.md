# GOUDRON : tenues du District, dossier d'intégration final

**Direction artistique close le 21/10/2026.** Aucun fichier du jeu n'a été modifié. L'intégration technique demande un accord séparé.

## Contenu

- `maillots/` : **62 PNG actifs**, tous en 1024 × 1024, RGBA, fond transparent.
  - 48 tenues principales (16 clubs × domicile, extérieur, gardien) ;
  - 13 variantes de gardien ;
  - 1 troisième tenue (Haut-Sassandra).
  - Nom des fichiers : `NN_Club_tenue.png`.
- `archive_inactif/` : les anciens gardiens v2 de Savanes et de Lagunes. **Ils ne doivent pas être utilisés.**
- `Couleurs_officielles_tenues_District.csv` : la fiche consolidée (62 lignes). Pour chaque tenue : maillot, short, chaussettes, finitions, usage, fichier et statut.
- `Regles_selection_tenues_District.json` : les seuils, les règles, les exceptions de tenue, les 8 exceptions de gardien acceptées et les matchs de chaque variante.
- `Selection_tenues_240_matchs.csv` : la tenue de chaque équipe et de chaque gardien pour les 240 matchs, avec tous les écarts.
- `planches_controle/` :
  - `00` : les 62 maillots ;
  - `01` : les clubs verts sur les 4 pelouses ;
  - `02` : la sélection des 240 matchs ;
  - `03` : les écussons avant et après correction ;
  - `04` : les 8 exceptions.

## Règles

1. L'équipe qui reçoit porte son domicile.
2. L'équipe en déplacement garde son domicile si l'écart est d'au moins 22. Sinon, elle porte son extérieur.
3. **Exceptions de tenue** :
   - quand Zanzan reçoit Abidjan, Zanzan joue en bordeaux ;
   - Haut-Sassandra contre Yamoussoukro, aller et retour : Haut-Sassandra porte sa troisième tenue brune. **Cette tenue n'est autorisée que dans ce match.**
4. **Gardiens, seuil de confort de 22** : on retient la combinaison gardien principal ou variante qui atteint 22 contre les joueurs adverses, les coéquipiers et l'autre gardien, avec le moins de variantes possible.
5. **8 exceptions de gardien acceptées par la DA** (tous les écarts sont d'au moins 15). Elles n'abaissent pas le seuil.

| Match | Écart minimal | Statut |
|---|---|---|
| Zanzan – Woroba (aller et retour) | 19,9 | surveillance prioritaire |
| Riviera – Lagunes (aller et retour) | 21,0 | surveillance prioritaire |
| Montagnes – Abidjan (aller et retour) | 21,5 | accepté |
| Vallée – Woroba (aller et retour) | 21,8 | accepté |

## Résultat final

- **240 matchs sur 240** à 22 ou plus entre joueurs de champ.
- **Gardiens** : 232 matchs à 22 ou plus ; 8 exceptions acceptées ; 0 conflit (rien sous 15).
- Variantes de gardien portées dans **68 matchs**.
- **Lisibilité sur la pelouse à 30 px** (4 verts) :
  - Haut-Sassandra domicile : de 75 à 98 % ;
  - Yamoussoukro domicile : de 67 à 68 % ;
  - troisième tenue : 100 %.

## Décisions artistiques nouvelles, à garder en tête

- **Short et chaussettes de Montagnes, Bas-Sassandra, Gôh-Djiboua et Lacs Nzi** : couleur dominante du maillot. C'est une décision du 19/10, provisoire, et non une donnée historique retrouvée.
- **Produits par Claude et validés par la DA** : le gardien lime de Montagnes, les 13 variantes, les gardiens v3 de Savanes et de Lagunes, Haut-Sassandra domicile v2, Yamoussoukro domicile v3 et la troisième tenue.
- **Logo « Z » de Montagnes** : supprimé.