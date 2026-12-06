# Test des 120 confrontations du District (19/10)

- **Statut** : copie de travail. **Aucun fichier du jeu n'a été modifié.**
- **Tenues testées** :
  - clubs 1 à 9 : versions validées ;
  - clubs 10 à 16 : écussons corrigés ;
  - **propositions Claude** : Yamoussoukro domicile v2 et les 7 gardiens v2 (à valider par la DA).
- **Pelouse** : couleurs réelles du jeu, `--grass1` #2f6a3a et `--grass2` #275c32 (lecture seule).

## Méthode

- Chaque tenue est décrite par ses couleurs principales :
  - maillot (mesuré sur l'image, couleurs couvrant au moins 8 % de la surface), 60 % de la silhouette ;
  - short, 25 % (code nominal) ;
  - chaussettes, 15 % (code nominal).
- **Hypothèse** : pour Montagnes, Bas-Sassandra, Gôh-Djiboua et Lacs Nzi, les codes du short et des chaussettes ne sont pas fournis. On a pris la couleur du maillot.
- **Écart** entre deux tenues : écart de couleur perçu (ΔE 2000), pondéré par la surface, dans les deux sens.
  - moins de 15 : **conflit** ;
  - de 15 à 22 : **à surveiller** ;
  - 22 ou plus : **lisible**.
- **Règle de choix d'une tenue** :
  1. l'équipe qui reçoit porte son domicile ;
  2. l'équipe en déplacement garde son domicile si l'écart est d'au moins 22, sinon elle met son extérieur ;
  3. en dernier recours, l'équipe qui reçoit change aussi.
- **Gardien** : on compare son **maillot** à celui des joueurs adverses, à celui de ses coéquipiers et à celui de l'autre gardien. En cas de conflit, il met sa tenue de remplacement. Pour un duel entre les deux gardiens, c'est le gardien de l'équipe en déplacement qui change.
- **Pelouse** : part de la silhouette dont l'écart avec la pelouse est d'au moins 15.

## Résultats

- 240 matchs (120 confrontations, aller et retour). **Aucun conflit rouge entre joueurs de champ.** Le domicile n'a jamais besoin de changer.
- L'équipe en déplacement met son extérieur dans 46 matchs sur 240.
- **2 matchs à surveiller (joueurs de champ)** :
  - Zanzan (domicile) contre Abidjan District (extérieur) : écart 19.2
  - Yamoussoukro (domicile) contre Haut-Sassandra (extérieur) : écart 17.1

## Gardiens : tenue de remplacement nécessaire

| Gardien | Matchs concernés | Raison | Remplacement proposé (calculé) |
|---|---|---|---|
| Zanzan (bleu électrique) | contre Bas-Sassandra, Lacs Nzi et Riviera Stars (aller et retour) ; contre Vallée du Bandama quand Zanzan reçoit | se confond avec les maillots bleus adverses | argent / noir (décision DA) |
| Abidjan District (noir et corail) | contre Savanes Poro (aller et retour) | se confond avec le domicile noir de Savanes | violet / blanc |
| Savanes Poro (orange) | contre Abidjan District (aller et retour) | se confond avec le domicile orange d'Abidjan | bleu ciel / noir (écart 19,4 : à surveiller) |
| Denguélé ou Montagnes (lime) | Denguélé contre Montagnes | duel de gardiens de même couleur | Denguélé : orange fluo / noir · Montagnes : violet / blanc |
| Yamoussoukro ou Bas-Sassandra (rose) | Yamoussoukro contre Bas-Sassandra | duel de gardiens de même couleur | Yamoussoukro : orange fluo / noir · Bas-Sassandra : lime / noir |
| Haut-Sassandra ou Comoé (cyan) | Haut-Sassandra contre Comoé | duel de gardiens de même couleur | orange fluo / noir pour les deux clubs |
| Lagunes Dabou ou Gôh-Djiboua (violet) | Lagunes contre Gôh-Djiboua | duel de gardiens de même couleur | orange fluo / noir pour les deux clubs |
| Kossou Sporting ou Vallée du Bandama (menthe) | Kossou contre Vallée | duel de gardiens de même couleur | Kossou : rose / noir · Vallée : violet / blanc |

Dans un duel de gardiens, seul le gardien de l'équipe en déplacement change. C'est pourquoi les deux clubs de chaque paire ont une tenue de remplacement prévue.

Les couleurs de remplacement ont été choisies par calcul, dans une liste de 13 combinaisons. Pour chaque club, c'est celle qui reste la plus éloignée de ses propres tenues, des adversaires concernés et de l'autre gardien. Ce sont des propositions, à valider par la DA.

## Lisibilité sur la pelouse

| Tenue | Part visible | Avis |
|---|---|---|
| Haut-Sassandra domicile #3f8a3a | 0 % | **le maillot vert se fond dans la pelouse** |
| Yamoussoukro domicile v1 | 0 % | même problème |
| Yamoussoukro domicile v2 (épaules, manches, bande crème) | 18 % | mieux, mais **le short et les chaussettes verts disparaissent** |
| Gardien Yamoussoukro v2 | 51 % | correct |
| Gardien Haut-Sassandra v2 | 60 % | correct |
| Toutes les autres tenues | 100 % | lisibles |

## Planches

- `test120/matrice_120.png` : choix des tenues pour les 240 matchs.
- `test120/cas_critiques.png` : les 10 cas critiques, sur la pelouse du jeu.
- `tests_match/gardiens_v2_planche.png` : les 7 gardiens v2.
- `tests_match/ecussons_avant_apres.png` : les écussons avant et après correction.



---

## Contrôle ciblé du 19/10, après les décisions de la DA

### 1. Clubs verts : part de la silhouette distincte de la pelouse

Objectif DA : au moins 60 %. Mesure en grande taille et à la taille d'un joueur (30 px). Pelouses testées :
- les deux verts demandés (CSS du jeu) : #2f6a3a et #275c32 ;
- les deux verts du terrain de match du jeu : #2c6642 et #306e47.

| Tenue | #2f6a3a | #275c32 | #2c6642 | #306e47 |
|---|---|---|---|---|
| Haut-Sassandra v1 (DA) | 7 % / 8 % | 100 % / 100 % | 96 % / 80 % | 7 % / 8 % |
| **Haut-Sassandra v2** (épaules et manches crème, lignes brunes larges, bande crème basse, short et chaussettes crème) | **69 % / 75 %** | 99 % / 98 % | 98 % / 89 % | **69 % / 76 %** |
| Yamoussoukro v1 (DA) | 9 % / 8 % | 9 % / 10 % | 9 % / 8 % | 8 % / 7 % |
| Yamoussoukro v2 | 23 % / 21 % | 24 % / 24 % | 23 % / 22 % | 22 % / 21 % |
| **Yamoussoukro v3** (épaules, manches, bandes de poitrine et du bas crème, short et chaussettes crème) | **64 % / 67 %** | 65 % / 68 % | 64 % / 67 % | 63 % / 67 % |

→ **Objectif atteint** sur les 4 pelouses et aux 2 tailles. La marge de Yamoussoukro est faible (63 à 68 %).

Les gardiens de ces deux clubs ont un short et des chaussettes verts : 51 % (Yamoussoukro) et 60 % (Haut-Sassandra). Proposition : short et chaussettes de la couleur fluo du gardien.

### 2. Effet de bord : Haut-Sassandra contre Yamoussoukro

- Avec le crème ajouté sur les deux domiciles, **aucune combinaison des tenues actuelles n'est lisible** :
  - domicile contre domicile : 6,7 ;
  - domicile contre extérieur : 9,8 et 13,2 ;
  - les deux extérieurs sont **identiques** (crème avec short noir) : 0,0.
- Seule solution trouvée au-dessus de 22 : une **3e tenue brune pour Haut-Sassandra** (#9a6a3a, maillot, short et chaussettes), réservée à ce match. Écart 22,5.
- Cette tenue serait trop proche de Zanzan, Abidjan et Denguélé : elle ne doit servir que contre Yamoussoukro.
- Décision DA attendue.

### 3. Zanzan contre Abidjan

| Combinaison | Écart |
|---|---|
| Zanzan domicile / Abidjan domicile | 18,3 |
| Zanzan domicile / Abidjan extérieur | 19,2 |
| **Zanzan extérieur (bordeaux) / Abidjan domicile** | **31,2** |
| Zanzan extérieur / Abidjan extérieur | 42,5 |

→ Proposition : **exception pour ce match uniquement**. Quand Zanzan reçoit Abidjan, Zanzan joue en bordeaux. Quand Abidjan reçoit Zanzan, la règle normale suffit (Zanzan en bordeaux, 31,2).

### 4. Variantes de gardien (objectif : au moins 22)

- La variante doit être distincte de ses joueurs, des joueurs adverses, de l'autre gardien (dans sa tenue du match) et des deux tenues de son club.
- Deuxième couleur neutre : noir, blanc, argent, marine ou anthracite.

| Gardien | Variante proposée | Écart minimal | Matchs |
|---|---|---|---|
| Zanzan | argent / noir (décision DA) | 24,1 | Bas-Sassandra, Lacs Nzi, Riviera (aller et retour) ; Vallée quand Zanzan reçoit |
| Abidjan District | bleu ciel / marine | 31,3 | Savanes (aller et retour) |
| Savanes Poro | menthe / marine | **31,0** (avant : 19,4) | Abidjan (aller et retour) |
| Denguélé | orange fluo / noir | 27,6 | à Montagnes |
| Montagnes | magenta / argent | 39,9 | à Denguélé |
| Yamoussoukro | lime / marine | 34,0 | à Bas-Sassandra |
| Bas-Sassandra | menthe / marine | 32,5 | à Yamoussoukro |
| Haut-Sassandra | jaune fluo / marine (moitié-moitié) | 35,7 | à Comoé |
| Comoé | jaune fluo / marine (moitié-moitié) | 35,7 | à Haut-Sassandra |
| Lagunes Dabou | rouge fluo / marine (moitié-moitié) | 30,8 | à Gôh-Djiboua |
| Gôh-Djiboua | orange fluo / marine | 33,7 | à Lagunes |
| Kossou Sporting | corail / noir | 41,7 | à Vallée |
| Vallée du Bandama | magenta / blanc | 42,3 | à Kossou |

Les 13 variantes atteignent toutes au moins 22.

### 5. Contrôle final des PNG et des écussons

Dossier `GOUDRON_maillots_District_10-16_copie_finale/` : 21 PNG. Il contient Haut-Sassandra domicile v2, Yamoussoukro domicile v3 et les 7 gardiens v2.

Résultat : **21 sur 21 conformes**.
- Format : 1024 × 1024, RGBA, fond transparent.
- Écussons : 0 pixel différent de l'écusson officiel. Aucun blanc hors de l'écusson (les quelques pixels blancs relevés appartiennent au dessin officiel).
- Marge libre : 100 % autour de l'écusson, aucun motif ne le touche.
- Hauteur de l'écusson : 100 px, soit environ 11 % de la largeur du maillot.

### Planches du contrôle ciblé

- `test120/verts_4_pelouses.png`
- `test120/matchs_sensibles_variantes.png`


---

## Seuil de 22 appliqué aux gardiens principaux (décision DA du 19/10)

**Méthode** : pour chaque match, on teste les 4 combinaisons possibles (gardien principal ou variante, pour chaque équipe). On garde celle qui atteint 22 avec le moins de variantes. Si aucune n'atteint 22, on garde la meilleure, à condition qu'elle améliore la situation.

| | Avant | Après |
|---|---|---|
| Matchs avec un gardien sous 22 (joueurs et autre gardien) | 103 | **15** |
| Matchs où une variante est portée | 19 | **110** |

**Origine des écarts sous 22** avec les gardiens principaux (nombre de comparaisons) :
- contre l'autre gardien : 92 ;
- contre ses propres joueurs : 59 ;
- contre les joueurs adverses : 40.

**Concentration** : Savanes porterait sa variante dans 27 matchs sur 30, et Lagunes dans 25 sur 30. Leur gardien principal est **sous 22 face à ses propres joueurs** :
- Savanes : maillot orange avec un fromager noir, face à des joueurs en noir ;
- Lagunes : maillot violet avec des pirogues turquoise, face à des joueurs en turquoise.

Pour ces deux clubs, la variante deviendrait la tenue habituelle.

**Scénario B** : on applique 22 contre les joueurs, et on garde la règle à 15 entre les deux gardiens. Résultat : 80 matchs en variante et 13 matchs restant sous 22. Savanes (27) et Lagunes (25) ne changent pas.

### Les 15 matchs encore sous 22 (écart minimal exact)

| Match (tenues) | Gardiens | Écart | Comparaison la plus faible |
|---|---|---|---|
| Savanes (dom) – Riviera (ext) | principal / principal | 18,6 | gardien Savanes / ses joueurs |
| Savanes (dom) – Denguélé (dom) | variante / principal | 18,9 | gardien / gardien |
| Denguélé (dom) – Savanes (dom) | principal / variante | 18,9 | gardien / gardien |
| Abidjan (dom) – Lagunes (dom) | principal / principal | 19,5 | gardien Lagunes / ses joueurs |
| Lagunes (dom) – Abidjan (dom) | principal / principal | 19,5 | gardien Lagunes / ses joueurs |
| Lagunes (dom) – Woroba (dom) | principal / principal | 19,5 | gardien Lagunes / ses joueurs |
| Woroba (dom) – Lagunes (dom) | principal / principal | 19,5 | gardien Lagunes / ses joueurs |
| Zanzan (dom) – Woroba (dom) | principal / principal | 19,9 | gardien Woroba / joueurs de Zanzan |
| Woroba (dom) – Zanzan (dom) | principal / principal | 19,9 | gardien Woroba / joueurs de Zanzan |
| Riviera (dom) – Lagunes (dom) | principal / variante | 21,0 | gardien Riviera / joueurs de Lagunes |
| Lagunes (dom) – Riviera (dom) | variante / principal | 21,0 | gardien Riviera / joueurs de Lagunes |
| Montagnes (dom) – Abidjan (dom) | principal / principal | 21,5 | gardien Abidjan / joueurs de Montagnes |
| Abidjan (dom) – Montagnes (dom) | principal / principal | 21,5 | gardien Abidjan / joueurs de Montagnes |
| Vallée (dom) – Woroba (dom) | principal / principal | 21,8 | gardien Woroba / joueurs de Vallée |
| Woroba (dom) – Vallée (dom) | principal / principal | 21,8 | gardien Woroba / joueurs de Vallée |

Dans ces 15 matchs, aucune combinaison avec les variantes existantes n'atteint 22 sans créer un autre écart plus faible. Aucun n'est un conflit (tous sont au moins à 18,6).

Fichier de la sélection : `test120/final_rows_22.json`.


---

## Retouche des gardiens de Savanes et de Lagunes (décision DA du 19/10, copie de travail)

**Savanes v3** :
- orange #ff7a00 dominant ;
- fromager en traits noirs fins (tronc 32 px au lieu de 84 ; branches de 22 px et moins) ;
- short et chaussettes orange.

**Lagunes v3** :
- violet #a90bfa dominant, plus d'aplats ;
- trois courbes de pirogue en traits marine #0d2a4a fins (de 12 à 18 px) ;
- finitions turquoise passées en marine ;
- short et chaussettes violets.

**Écart entre le maillot du gardien et ses propres joueurs** (mesuré sur les fichiers) :

| Gardien | Face au domicile du club | Face à l'extérieur du club |
|---|---|---|
| Savanes v3 | 46,1 | 31,4 |
| Lagunes v3 | 45,2 | 54,0 |

**Les 15 matchs recalculés**

| Match | Avant | Après |
|---|---|---|
| Savanes – Riviera | 18,6 | **31,6** |
| Savanes – Denguélé (aller et retour) | 18,9 | **26,4** |
| Lagunes – Abidjan (aller et retour) | 19,5 | **28,9** |
| Lagunes – Woroba (aller et retour) | 19,5 | **39,9** |
| Zanzan – Woroba (aller et retour) | 19,9 | 19,9 (gardien Woroba / joueurs de Zanzan) |
| Riviera – Lagunes (aller et retour) | 21,0 | 21,0 (gardien Riviera / joueurs de Lagunes) |
| Montagnes – Abidjan (aller et retour) | 21,5 | 21,5 (gardien Abidjan / joueurs de Montagnes) |
| Vallée – Woroba (aller et retour) | 21,8 | 21,8 (gardien Woroba / joueurs de Vallée) |

**Bilan sur les 240 matchs** :
- matchs sous 22 : **8** (4 confrontations aller et retour), contre 15 avant ;
- matchs où une variante est portée : **78**, contre 110 avant. Savanes passe de 27 à 8, Lagunes de 25 à 6.
- Les 4 confrontations restantes ne concernent pas Savanes et ne concernent pas le gardien de Lagunes.


---

## Contrôle visuel final des 8 matchs (20/10)

- **Correction de mesure** : les gardiens de Gôh-Djiboua, Vallée et Zanzan sont maintenant mesurés sur leurs vrais fichiers, et non plus sur leurs codes couleur.
  - Résultat : les 8 matchs restants et leurs valeurs ne changent pas ;
  - les variantes sont portées dans **68** matchs (et non plus 78).
- **Planche** : `tests_match/planche_8_matchs_finale.png`. Les 8 matchs à 30 px sur les 4 verts de pelouse, avec toutes les valeurs, plus les gardiens v3 de Savanes et de Lagunes en grand.

| Match | Écart minimal | Comparaison | Lecture à 30 px |
|---|---|---|---|
| Zanzan – Woroba (aller et retour) | 19,9 | gardien Woroba (jaune) / joueurs Zanzan (or) | distinct grâce au short et aux crochets noirs du gardien ; cas le plus serré |
| Riviera – Lagunes (aller et retour) | 21,0 | gardien Riviera (turquoise) / joueurs Lagunes (turquoise) | distinct grâce au short et aux panneaux marine du gardien ; teintes proches sur le maillot |
| Montagnes – Abidjan (aller et retour) | 21,5 | gardien Abidjan (noir et corail) / joueurs Montagnes (ardoise) | distinct : le panneau corail ressort |
| Vallée – Woroba (aller et retour) | 21,8 | gardien Woroba (jaune) / joueurs Vallée (ambre) | distinct grâce au short noir et aux crochets |

Aucun écart n'est sous 15. Toutes les autres comparaisons de ces matchs sont à 26,8 ou plus.
