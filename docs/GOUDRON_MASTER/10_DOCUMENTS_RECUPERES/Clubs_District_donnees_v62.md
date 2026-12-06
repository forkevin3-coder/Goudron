# Clubs du District : données réellement présentes dans la v62

- **Date** : 17/10/2026.
- **Source** : `index.html` du commit `937103e` (v62), en lecture seule.
- **Rien n'a été modifié** : ni couleurs, ni noms, ni données.

---

## 1. Les 16 clubs (tableau `DISTRICTS`)

| Id | Nom | Abrév. | Ville | District | Profil | Couleur 1 | Couleur 2 | Motif | Privé |
|---|---|---|---|---|---|---|---|---|---|
| d_bas | Bas-Sassandra FC | BAS | San-Pédro | Bas-Sassandra | vitesse | #0f6fa8 | #f2c14e | cerceaux | — |
| d_com | Comoé Indénié FC | COM | Abengourou | Comoé | équilibre | #5b2a86 | #f4f1e8 | rayures | — |
| d_den | Denguélé Kabadougou FC | DEN | Odienné | Denguélé | physique | #a0522d | #f2c14e | écharpe | — |
| d_goh | Gôh-Djiboua FC | GOH | Gagnoa | Gôh-Djiboua | équilibre | #6b3f22 | #f4f1e8 | moitiés | — |
| d_lac | Lacs Nzi FC | LAC | Dimbokro | Lacs | technique | #20639b | #f4f1e8 | chevron | — |
| d_lag | Lagunes Dabou FC | LGN | Dabou | Lagunes | technique | #3caea3 | #14365c | uni | — |
| d_mon | Montagnes Tonkpi FC | MON | Man | Montagnes | physique | #3b4a5e | #f2c14e | rayures | — |
| d_sma | Haut-Sassandra Marahoué FC | SMA | Daloa | Sassandra-Marahoué | vitesse | #2f7a3a | #f4f1e8 | cerceaux | — |
| d_sav | Savanes Poro FC | SAV | Korhogo | Savanes | physique | #d8c23a | #1d1d1d | écharpe | — |
| d_val | Vallée du Bandama FC | VAL | Bouaké | Vallée du Bandama | équilibre | #f2a41c | #14365c | moitiés | — |
| d_wor | Woroba Worodougou FC | WOR | Séguéla | Woroba | vitesse | #d9d9d9 | #c9502b | chevron | — |
| d_zan | Zanzan Gontougo FC | ZAN | Bondoukou | Zanzan | physique | #8a1c3c | #f2c14e | uni | — |
| d_abv | Abidjan District FC | ABV | Abidjan | District autonome d'Abidjan | technique | #e2702f | #f4f1e8 | rayures | — |
| d_abp | Riviera Stars FC | RIV | Abidjan · Riviera | District autonome d'Abidjan (club privé) | technique | #14365c | #e2b15a | écharpe | oui |
| d_yav | Yamoussoukro District FC | YAV | Yamoussoukro | District autonome de Yamoussoukro | équilibre | #6b2d8f | #f4f1e8 | cerceaux | non |
| d_yap | Kossou Sporting | KOS | Yamoussoukro · Kossou | District autonome de Yamoussoukro (club privé) | équilibre | #127a7a | #f2c14e | moitiés | oui |

**Le marqueur « club privé » (`priv`)** est enregistré pour Riviera Stars et Kossou Sporting, mais **aucune règle du jeu ne l'utilise** aujourd'hui. Il n'a qu'un effet d'affichage, par le libellé du district.

---

## 2. Les 14 districts

Le jeu suit les **14 districts** de la Côte d'Ivoire : **12 districts** et **2 districts autonomes**.

| # | District | Type | Club(s) |
|---|---|---|---|
| 1 | Bas-Sassandra | District | Bas-Sassandra FC (San-Pédro) |
| 2 | Comoé | District | Comoé Indénié FC (Abengourou) |
| 3 | Denguélé | District | Denguélé Kabadougou FC (Odienné) |
| 4 | Gôh-Djiboua | District | Gôh-Djiboua FC (Gagnoa) |
| 5 | Lacs | District | Lacs Nzi FC (Dimbokro) |
| 6 | Lagunes | District | Lagunes Dabou FC (Dabou) |
| 7 | Montagnes | District | Montagnes Tonkpi FC (Man) |
| 8 | Sassandra-Marahoué | District | Haut-Sassandra Marahoué FC (Daloa) |
| 9 | Savanes | District | Savanes Poro FC (Korhogo) |
| 10 | Vallée du Bandama | District | Vallée du Bandama FC (Bouaké) |
| 11 | Woroba | District | Woroba Worodougou FC (Séguéla) |
| 12 | Zanzan | District | Zanzan Gontougo FC (Bondoukou) |
| 13 | Abidjan | District autonome | Abidjan District FC (la ville) et Riviera Stars FC (club privé) |
| 14 | Yamoussoukro | District autonome | Yamoussoukro District FC (la ville) et Kossou Sporting (club privé) |

Commentaire dans le code : « 16 équipes de district : 12 districts, et deux équipes pour chacun des deux districts autonomes (la ville, un club privé) ».

Le jeu ne stocke **pas de tracé géographique** des districts : seulement le nom du district et la ville de chaque club.

---

## 3. Données sportives et financières : ce qui est fixe, ce qui est tiré au hasard

**Constat principal** : en dehors du tableau ci-dessus, **la v62 n'enregistre aucune donnée sportive ou financière fixe pour un club du District**. Tout le reste est **tiré au hasard** au début de la partie ou de la saison, dans des fourchettes identiques pour les 16 clubs. Seul le **profil de jeu** différencie les clubs.

### A. Le club que dirige le joueur (carrière District)

| Donnée | Valeur dans la v62 | Fixe ou hasard ? |
|---|---|---|
| Niveau | 1 | Fixe, identique pour les 16 |
| Stade | « Stade de {ville} » (exemple : Stade de San-Pédro), 4 000 places | Fixe, construit à partir de la ville |
| Actionnaires (3) | Opérateur : 18–24 %, apport 14–22 M FCFA · Industriel : 10–15 %, 9–15 M · « Cotisation des supporters de {ville} » : 6–10 %, 4–7 M | **Hasard** |
| Noms des 2 premiers actionnaires | Secteur (Huilerie, Transports, Cacao, BTP, Scierie, Coopérative agricole, Quincaillerie générale, Hévéa, Anacarde, Riziculture), puis un nom de famille et la ville. Exemple : « BTP Nanan · Abidjan ». | **Hasard** |
| Caisse de départ | Somme des 3 apports : **entre 27 et 44 M FCFA** | **Hasard** |
| Installations | Entraînement 2, Académie 1, Projet 0 ; les 8 installations (terrain, médical, musculation, vidéo, dortoir, école, éclairage, bus) à 0 | Fixe, identique pour les 16 |
| Réputation continentale | 2 | Fixe |
| Effectif de départ | **16 joueurs** : 2 gardiens, 5 défenseurs, 5 milieux, 4 attaquants ; âge 15–20 ans ; note de 40 à 54 ; potentiel jusqu'à 82 | **Hasard** (noms tirés surtout de la région du club) |
| Effet du profil sur l'effectif | Physique : +3 en physique · Technique : +3 en technique · Vitesse : +4 en vitesse · Équilibre : rien | Fixe |
| Provenance affichée des joueurs | « Sélection régionale · {ville} » | Fixe |

### B. Les 15 autres clubs du District (adversaires)

| Donnée | Valeur dans la v62 | Fixe ou hasard ? |
|---|---|---|
| Force en qualification régionale | Entre 51 et 60 | **Hasard**, à chaque tirage |
| Force en Noushi League | Entre 46 et 62 (bornée de 44 à 64). Chaque saison : 40 % de la valeur précédente et 60 % d'un nouveau tirage. | **Hasard**, évolue un peu |
| Effectif, finances, actionnaires, stade | **N'existent pas**, sauf si le club monte en Ligue 2. Il reçoit alors un stade (« Stade de {ville} », 4 000 places), le niveau 1 et un effectif généré. | — |
| Palmarès, histoire | **Aucun** | — |

### C. Clubs de remplacement

Si un club du District monte ou quitte la compétition, le jeu crée un remplaçant de la même ville : « Racing Club », « Union Sportive », « Étoile », « Jeunesse Club », « Avenir » ou « Espoir » de {ville}, avec les **couleurs du club d'origine inversées**.

---

## 4. Les 16 clubs régionaux de la qualification (tableau `REG_OTHERS`)

Ils jouent la qualification régionale (32 équipes), avec une force tirée entre 43 et 52. **Je les avais oubliés dans ma liste du 17/10.**

| Club | Ville | Région |
|---|---|---|
| Toumodi Bélier FC | Toumodi | Bélier |
| Danané Cascade FC | Danané | Tonkpi |
| Tengréla Karité FC | Tengréla | Bagoué |
| Bouaflé Mangue FC | Bouaflé | Marahoué |
| Issia Forêt FC | Issia | Haut-Sassandra |
| Daoukro Igname FC | Daoukro | Iffou |
| Bongouanou Colline FC | Bongouanou | Moronou |
| Adzopé Hévéa FC | Adzopé | La Mé |
| Tabou Océan FC | Tabou | San-Pédro |
| Mankono Savane FC | Mankono | Béré |
| Touba Coton FC | Touba | Bafing |
| Guiglo Bois FC | Guiglo | Cavally |
| Lakota Palmier FC | Lakota | Lôh-Djiboua |
| Tanda Anacarde FC | Tanda | Gontougo |
| Bouna Parc FC | Bouna | Bounkani |
| Méagui Rivière FC | Méagui | Nawa |

---

## 5. Écarts entre la maquette v1, les planches et le jeu

| Élément | Maquette v1 ou planches | v62 |
|---|---|---|
| Gardiens au départ | 1 seul (« un seul gardien », vestiaire) | **2 gardiens** |
| Stade de Riviera Stars | « Terrain de la Riviera 3 » | « Stade de Abidjan », 4 000 places (le nom vient de la première partie de la ville) |
| Caisse de Riviera Stars | 41,5 M (fixe) | Hasard, entre 27 et 44 M |
| Caisse de Bas-Sassandra | 33 M (maquette) ; 22,0 M (planche) | Hasard, entre 27 et 44 M ; **22 M est impossible** dans la v62 |
| Actionnaires nommés (Adjoua Nanan…) | Personnages inventés | Seulement un nom d'entreprise tiré au hasard |
| Président | Lambert N'Dri | **Aucun président** dans les données |
| Différences entre clubs | Ambiance, défi, difficulté | **Seul le profil de jeu** diffère |

**Conséquence pour la conception** :
- les fiches de clubs voulues (histoire, président, ambitions, finances propres, comparaison) demandent de **créer des données par club** : ce sont des données nouvelles, pas une correction ;
- pour la maquette, il faut décider si chaque club a des **chiffres fixes** (caisse, histoire) ou s'il garde des **fourchettes tirées au hasard**, comme aujourd'hui.
