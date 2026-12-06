# Suivi des tenues du District : fragments récupérés

Le fichier complet est perdu. Ci-dessous : relevés partiels et ajouts retrouvés dans l'historique, dans l'ordre.

<!-- 2026-10-19 relevé partiel du fichier (grep) -->
3:**Principe** : les tenues doivent être distinguables **pendant un match**, pas seulement sur une planche. La priorité va au **contraste global** maillot + short + chaussettes. Un motif différent ne suffit pas si les silhouettes ont presque la même couleur.
25:| P1 | Palette : **Woroba = noir dominant**, rouge en accent. Directive : « noir **contre rouge** ». | Le maillot domicile de Woroba est-il **rouge dominant** (le noir reste dans son identité, en short ou en détails) ? Sinon Savanes et Woroba sont deux silhouettes noires. |
31:- couleur du maillot, du short et des chaussettes (codes) ;
36:1. **Silhouettes de match** : pour chaque paire de clubs, les deux équipes dessinées côte à côte (maillot, short, chaussettes), en vue de terrain et en vue réduite (32 px).
43:Aujourd'hui, le jeu ne connaît **qu'un maillot par club** (deux couleurs et un motif). Il n'a **ni short, ni chaussettes, ni tenue extérieure, ni tenue de gardien**, ni règle de choix de tenue en match. L'intégration demandera donc :
52:| Montagnes Tonkpi (d_mon) | ardoise #3b4a5e, maillot + short + chaussettes, motif montagnes jaune | jaune #f2c14e, finitions ardoise | **3e maillot bordeaux/violet + crème, non décrit** | Transparence OK (3 fichiers, 1024 px) | Bien : couleurs conformes, motif montagnes distinctif, extérieur très contrasté. À préciser : (1) rôle du 3e maillot (3e tenue ? gardien ?) ; ses couleurs ne so
55:**Règles de production (DA, 18/10)** : par club, 2 images (domicile, extérieur) + codes couleur du short et des chaussettes. Aucun logo d'équipementier.
60:- Chaque gardien a son maillot, son short et ses chaussettes, avec un motif et des finitions propres.
71:| Comoé Indénié (d_com) | violet #5b2a86, finitions crème ; tête d'éléphant en filigrane | crème #f4f1e8, écharpe violette ; éléphant | gardien cyan fluo #00e5ff, finitions noir | Transparence OK ; fiche JSON fournie (codes maillot, short, chaussettes) | **À corriger** : l'écusson sur les 3 maillots est l'**ancien écusson refusé** (hexagone, cascade, violet sombre, « Comoé Ind�
75:| Gôh-Djiboua : validation DA 18/10 | validé sous réserve | validé sous réserve | **violet fluo #a90bfa** (maillot, short, chaussettes), chevron et finitions noir #1d1d1d, liseré crème #f4f1e8 | — | Réserve : test sur pelouse contre Comoé domicile ; si confusion, tenue de gardien de remplacement pour ce match seulement. |
80:| Vallée du Bandama (d_val) | ambre mesuré #f0a830 (identité #f2a41c), rivière sinueuse bleu marine et crème | bleu marine mesuré #284868 (identité #14365c), rivière ambre | **vert fluo printemps mesuré #10f888**, chevron « montagnes » bleu marine et crème | Transparence OK (1024 px), écusson validé, pas de logo | Codes short et chaussettes **non fournis**. Conflits mesurés : dom
81:| Vallée du Bandama : validation DA 18/10 | maillot, short, chaussettes ambre #f2a41c ; finitions marine #14365c | maillot, short, chaussettes marine #14365c ; finitions ambre #f2a41c | **vert menthe fluo #00ff85** (maillot, short, chaussettes) ; finitions marine #14365c ; chevron conservé | — | Validé sous réserve des tests. Codes officiels = ceux du tableau DA (les mesures sur image en 
82:| Zanzan Gontougo (d_zan) | or mesuré #e0b868 (identité #e2b15a), crêtes rocheuses et soleil en filigrane, finitions bordeaux | bordeaux mesuré #983850 (identité #8a1c3c), même motif, finitions or | **bleu électrique mesuré #1870f8**, crêtes bleu clair et marine | Transparence OK (1024 px), écusson validé, pas de logo | Codes short et chaussettes **non fournis**. Domicile or = Vallé
83:| Zanzan Gontougo : validation DA 18/10 (option A) | maillot, short, chaussettes or #e2b15a ; finitions bordeaux #8a1c3c | maillot, short, chaussettes bordeaux #8a1c3c ; finitions or #e2b15a | **bleu électrique #0060ff** (maillot, short, chaussettes) ; finitions marine #0d2a6b | — | Gardien bleu conservé : il fait partie de l'identité. **Tenue de gardien de remplacement obligatoire** contr
85:| Abidjan District (d_abv) | orange mesuré #d86828 (identité #e2702f), silhouette de ville en filigrane, finitions crème | crème mesuré #e8e8e0 (identité #f4f1e8), bande verticale orange, « AD » et immeubles en filigrane | **rouge corail mesuré #f83050**, double chevron noir | Transparence OK (1024 px), écusson validé, pas de logo | Codes short et chaussettes **non fournis**. **Point
86:| Abidjan District : décision DA 19/10 (option A) | maillot, short, chaussettes orange #e2702f ; finitions crème #f4f1e8 — conservé | maillot, short, chaussettes crème #f4f1e8 ; finitions orange #e2702f — conservé | **à reprendre** : maillot noir #1d1d1d dominant (larges épaules et panneaux latéraux) avec corail #ff3157 au centre, double chevron conservé ; short et chaussettes noir
87:| Abidjan District : précision DA 19/10 | — | — | **Cahier du gardien corrigé** : noir #1d1d1d sur épaules, manches, panneaux latéraux, short et chaussettes ; corail #ff3157 en **grand panneau central** sur le torse (large surface, pas de simples traits) + double chevron conservé ; crème #f4f1e8 seulement en liserés fins ; écusson officiel inchangé, sans équipementier | — | Conf
88:| Abidjan District : gardien v2 reçu 19/10 | — | — | noir 55 % / corail 41 % du maillot (mesuré), épaules, manches et côtés noirs, grand panneau corail + double chevron, liserés crème | Transparence OK, écusson officiel, pas de logo | Planche terrain 3 tailles : tests_match/abidjan_gardien_v2_terrain.png. Silhouette complète (maillot + short + chaussettes noirs) contre ses joueurs 
89:| Riviera Stars (d_abp) | marine mesuré #081838 (identité #14365c, plus sombre : 1,43), écharpe or, short et chaussettes marine | maillot crème, écharpe marine, **short marine**, chaussettes crème | **rose fluo mesuré ~#f02068**, côtés marine, liserés or, manches longues ; short et chaussettes marine | Transparence OK mais **format différent** (588×732, 581×729, 755×733 ; tenue co
91:| Riviera Stars v3 (19/10) | marine **#14365c exact**, empiècement col et épaules or #e2b15a, vagues bleues | crème

<!-- 2026-10-18 relevé partiel du fichier (grep) -->
1

<!-- 2026-10-18 relevé partiel du fichier (grep) -->
1

<!-- 2026-10-18 relevé partiel du fichier (grep) -->
<stdin>:6: DeprecationWarning: Image.Image.getdata is deprecated and will be removed in Pillow 14 (2027-10-15). Use get_flattened_data instead.
dom RGBA (1024, 1024)
 transparent 56% corner (0, 0, 0, 0)
  #f0a830 84863 hue 37
  #e8a020 60592 hue 38
  #e8a028 41377 hue 37
  #f0a838 26416 hue 36
ext RGBA (1024, 1024)
 transparent 56% corner (0, 0, 0, 0)
  #284868 78532 hue 210
  #183858 50972 hue 210
  #204060 47470 hue 210
  #304870 27237 hue 217
gk RGBA (1024, 1024)
 transparent 56% corner (0, 0, 0, 0)
  #18f890 77304 hue 152
  #08f080 72661 hue 151
  #10f888 48053 hue 151
  #00f080 32361 hue 152
19:| Bas-Sassandra / Lacs Nzi | Deux bleus : tenue extérieure contrastée |
30:Pour **domicile**, **extérieur** et **gardien** :
39:4. Le **gardien** doit contraster avec les deux équipes.
43:Aujourd'hui, le jeu ne connaît **qu'un maillot par club** (deux couleurs et un motif). Il n'a **ni short, ni chaussettes, ni tenue extérieure, ni tenue de gardien**, ni règle de choix de tenue en match. L'intégration demandera donc :
52:| Montagnes Tonkpi (d_mon) | ardoise #3b4a5e, maillot + short + chaussettes, motif montagnes jaune | jaune #f2c14e, finitions ardoise | **3e maillot bordeaux/violet + crème, non décrit** | Transparence OK (3 fichiers, 1024 px) | Bien : couleurs conformes, motif montagnes distinctif, extérieur très contrasté. À préciser : (1) rôle du 3e maillot (3e tenue ? gardien ?) ; ses couleurs ne sont pas dans l'identité et il est proche du bordeaux de Gôh-Djiboua ; (2) le logo « Z » sur la poitrine : équipementier fictif ? à valider (aucune marque réelle) ; (3) shorts et chaussettes non dessinés : codes reçus, ça suffit ; (4) tenue unie ardoise de la tête aux pieds : sombre sur pelouse, à vérifier au test de match. |
53:| Montagnes Tonkpi : décisions DA 18/10 | validé sous réserve du test | validé sous réserve du test | **Gardien : vert fluo #a6ff00, détails et numéros noir #1d1d1d** (bordeaux abandonné) ; visuel à corriger | — | « Z » supprimé : aucun logo de marque par défaut, seulement l'écusson et les motifs. Domicile ardoise conservé ; correction seulement si conflit au test. |
57:## Règle des gardiens (DA, 18/10)
60:- Chaque gardien a son maillot, son short et ses chaussettes, avec un motif et des finitions propres.
61:- Les tenues de gardien restent distinctes de celles des joueurs de champ (des deux équipes).
64:| Club | Gardien (proposition) |
69:Point technique : l'œil ne distingue sûrement qu'environ 8 à 10 teintes fluo différentes. Au-delà, ce sont les couleurs secondaires et les motifs qui feront la différence (règle déjà prévue). Pour chaque gardien, le test vérifie : contraste avec les 2 tenues de son club ET avec les tenues des 15 adversaires.
70:| Bas-Sassandra (d_bas) | bleu océan #0f6fa8, finitions jaune ; palmier + vagues | jaune #f2c14e, finitions bleu océan | gardien rose fluo #ff2d95, finitions noir | Transparence OK, pas de logo | Conforme. Premier constat de contraste : domicile Bas contre domicile Montagnes = 1,7 (bleus proches) → l'un joue en jaune (5,4 contre ardoise) ; à confirmer au test complet. Palmier du maillot domicile en kaki semi-transparent, peu lisible : sans gravité. |
71:| Comoé Indénié (d_com) | violet #5b2a86, finitions crème ; tête d'éléphant en filigrane | crème #f4f1e8, écharpe violette ; éléphant | gardien cyan fluo #00e5ff, finitions noir | Transparence OK ; fiche JSON fournie (codes maillot, short, chaussettes) | **À corriger** : l'écusson sur les 3 maillots est l'**ancien écusson refusé** (hexagone, cascade, violet sombre, « Comoé Indénié » sans le losange) ; il faut l'écusson validé (losange, d_com.png). **À surveiller** : gardien cyan contre domicile turquoise de Lagunes Dabou (#3caea3), teintes très proches (contraste 1,8) ; à trancher au test complet. Domicile violet contre ardoise Montagnes = 1,1 en clarté (deux tenues sombres, teintes différentes) : à vérifier sur pelouse. |
72:| Comoé Indénié (d_com), v2 | conforme | conforme | conforme | Transparence OK (1254 px) | **Écusson losange validé** sur les 3 maillots. Remarques mineures : sur le maillot gardien, l'écusson n'a pas le texte (version sans nom), acceptable ; grosse tête d'éléphant beige sur l'extérieur crème, peu contrastée mais décorative. Reste à surveiller au test : gardien cyan contre domicile turquoise de Lagunes. **3/16 conformes.** |
73:| Gôh-Djiboua (d_goh) | bordeaux #6e1423, cabosse en filigrane, finitions crème | crème #f4f1e8, écharpe bordeaux | gardien orange fluo #ff7a00, chevron brun et sable | Transparence OK, couleurs mesurées conformes | **Conflit mesuré** : gardien orange contre Abidjan District domicile (contraste 1,2, écart de teinte 7°), Vallée du Bandama domicile (1,3, 9°) et Zanzan domicile or (1,3, 10°) = 3 adversaires sur 15. Le chevron brun ne suffit pas (silhouette quasi identique). Solution : changer la teinte fluo du gardien, ou prévoir une variante gardien pour ces 3 matchs. **4/16 reçus.** |
74:| Gôh-Djiboua gardien v2 | — | — | **violet fluo (mesuré #a90bfa)**, chevron noir et crème | Transparence OK | Décision DA : orange abandonné. Les 3 conflits orange disparaissent (Abidjan, Vallée, Zanzan : écart de teinte ≥ 100°). **Reste 1 point** : Comoé domicile violet (écart de teinte 8°, contraste 1,9) ; le fluo est bien plus vif que le violet sombre de Comoé, à juger au test de match. Code à confirmer par la DA (#a90bfa mesuré). **4/16 conformes.** |
75:| Gôh-Djiboua : validation DA 18/10 | validé sous réserve | validé sous réserve | **violet fluo #a90bfa** (maillot, short, chaussettes), chevron et finitions noir #1d1d1d, liseré crème #f4f1e8 | — | Réserve : test sur pelouse contre Comoé domicile ; si confusion, tenue de gardien de remplacement pour ce match seulement. |
77:**Gardiens attribués** : Montagnes vert #a6ff00 · Bas-Sassandra rose #ff2d95 · Comoé cyan #00e5ff · Gôh-Djiboua violet #a90bfa.
78:| Lacs Nzi (d_lac) | bleu roi #1e3fa0 exact, vagues bleu clair | blanc #ffffff, écharpe bleu roi | **magenta fluo #ff00e6** (mesuré), chevron bleu 

<!-- 2026-10-18 ligne insérée -->
| Vallée du Bandama : validation DA 18/10 | maillot, short, chaussettes ambre #f2a41c ; finitions marine #14365c | maillot, short, chaussettes marine #14365c ; finitions ambre #f2a41c | **vert menthe fluo #00ff85** (maillot, short, chaussettes) ; finitions marine #14365c ; chevron conservé | — | Validé sous réserve des tests. Codes officiels = ceux du tableau DA (les mesures sur image en diffèrent un peu, à cause des ombres). **6/16 validés sous réserve.** |

<!-- 2026-10-18 ligne insérée -->
| Zanzan Gontougo (d_zan) | or mesuré #e0b868 (identité #e2b15a), crêtes rocheuses et soleil en filigrane, finitions bordeaux | bordeaux mesuré #983850 (identité #8a1c3c), même motif, finitions or | **bleu électrique mesuré #1870f8**, crêtes bleu clair et marine | Transparence OK (1024 px), écusson validé, pas de logo | Codes short et chaussettes **non fournis**. Domicile or = Vallée domicile (1,11, 2°) → l'un joue en extérieur (bordeaux contre ambre 3,35 ; marine contre or 6,56). Extérieur bordeaux proche de Gôh-Djiboua domicile (1,69, 5°) → Zanzan joue en or (6,28). **Gardien bleu : pas de conflit avec les autres gardiens, mais proche de nombreux maillots de champ bleus** : Bas-Sassandra domicile (1,22, 14°), Montagnes (2,02, 2°), Lacs (2,07, 8°), Riviera (2,75, 5°), Vallée extérieur (2,75, 5°) → tenue de gardien de remplacement nécessaire dans 4 à 5 confrontations. Motif « crêtes » proche du motif montagnes de Montagnes Tonkpi. **7/16 reçus.** |

<!-- 2026-10-18 ligne insérée -->
| Zanzan Gontougo : validation DA 18/10 (option A) | maillot, short, chaussettes or #e2b15a ; finitions bordeaux #8a1c3c | maillot, short, chaussettes bordeaux #8a1c3c ; finitions or #e2b15a | **bleu électrique #0060ff** (maillot, short, chaussettes) ; finitions marine #0d2a6b | — | Gardien bleu conservé : il fait partie de l'identité. **Tenue de gardien de remplacement obligatoire** contre les maillots bleus adverses (Bas-Sassandra, Montagnes, Lacs Nzi, Riviera domicile ; Vallée extérieur). Couleurs de cette tenue de remplacement : à définir. **7/16 validés sous réserve.** |

<!-- 2026-10-18 ligne insérée -->
- Zanzan : domicile or contre Vallée domicile ambre et Abidjan domicile orange ; extérieur bordeaux contre Gôh-Djiboua domicile ; gardien bleu contre Bas-Sassandra, Montagnes, Lacs Nzi, Riviera domicile et Vallée extérieur (tenue de remplacement à vérifier).

<!-- 2026-10-18 ligne insérée -->
| Zanzan Gontougo : décision finale DA 18/10 | validé | validé | principal bleu électrique #0060ff (code nominal ; #1870f8 = variation visuelle du fichier) ; **remplacement proposé : argent clair #e8edf2 avec larges éléments noirs #1d1d1d** (proposition chromatique, pas encore de fichier) | — | Crêtes rocheuses et soleil conservés sur les 3 tenues, aucune retouche. Contraste de la variante argent : Bas 4,6 · Montagnes 7,7 · Lacs 7,8 · Riviera / Vallée extérieur 10,4 (bon). Point à tester : argent contre ses propres coéquipiers en or domicile (1,67 en clarté, teintes différentes ; les éléments noirs doivent faire la différence). Argent faible contre les maillots blancs ou crème (Lacs extérieur 1,18, Comoé et Gôh extérieur 1,04), sans effet dans les 5 matchs visés. **Tenues principales validées artistiquement ; variante à tester avant production.** |

<!-- 2026-10-19 ligne insérée -->
| Abidjan District (d_abv) | orange mesuré #d86828 (identité #e2702f), silhouette de ville en filigrane, finitions crème | crème mesuré #e8e8e0 (identité #f4f1e8), bande verticale orange, « AD » et immeubles en filigrane | **rouge corail mesuré #f83050**, double chevron noir | Transparence OK (1024 px), écusson validé, pas de logo | Codes short et chaussettes **non fournis**. **Point bloquant : gardien presque de la même clarté que ses propres joueurs en orange (1,07, 31°)** ; seul le chevron noir les sépare. Gardien aussi proche de deux autres gardiens : rose Bas-Sassandra (1,10, 20°) et magenta Lacs Nzi (1,16, 45°) ; et de Woroba domicile rouge (1,48, 10°). Joueurs de champ : domicile et extérieur tous deux faibles contre Vallée (1,70 / 1,69) et Zanzan domicile (1,80 / 1,60) → c'est l'adversaire qui doit changer (Vallée marine, Zanzan bordeaux). Domicile contre Denguélé domicile (1,92, 0°) et Woroba (1,59, 22°) à vérifier. **8/16 reçus.** |

<!-- 2026-10-19 ligne insérée -->
| Abidjan District : décision DA 19/10 (option A) | maillot, short, chaussettes orange #e2702f ; finitions crème #f4f1e8 — conservé | maillot, short, chaussettes crème #f4f1e8 ; finitions orange #e2702f — conservé | **à reprendre** : maillot noir #1d1d1d dominant (larges épaules et panneaux latéraux) avec corail #ff3157 au centre, double chevron conservé ; short et chaussettes noirs #1d1d1d, petites finitions corail ; finitions corail et crème | — | Correction de la tenue principale (pas une variante). Code nominal corail #ff3157 (#f83050 = rendu). Calcul préalable sur le noir dominant : contre ses joueurs orange 5,29 et crème 14,9 (défaut corrigé sur le papier) ; **nouveau conflit : Savanes domicile noir (1,0)** ; noir faible aussi contre les tenues foncées : Riviera / Vallée extérieur 1,37, Gôh 1,43, Comoé 1,70, Lacs 1,83, Zanzan extérieur 1,86, Montagnes 1,87 ; Woroba 3,0. Le centre corail aide, à juger sur le nouveau fichier. **Statut : 8/16 en cours de validation, non conforme avant contrôle.** |

<!-- 2026-10-19 ligne insérée -->
- Abidjan : nouveau gardien noir et corail contre ses joueurs orange, puis contre Savanes (noir), Woroba et les tenues foncées (Riviera, Vallée extérieur, Gôh, Comoé, Lacs, Zanzan extérieur, Montagnes). Joueurs de champ contre Vallée, Zanzan, Denguélé et Woroba domicile.

<!-- 2026-10-19 ligne insérée -->
| Abidjan District : précision DA 19/10 | — | — | **Cahier du gardien corrigé** : noir #1d1d1d sur épaules, manches, panneaux latéraux, short et chaussettes ; corail #ff3157 en **grand panneau central** sur le torse (large surface, pas de simples traits) + double chevron conservé ; crème #f4f1e8 seulement en liserés fins ; écusson officiel inchangé, sans équipementier | — | Conflit Savanes domicile noir jugé sérieux : variante probable, mais **aucune variante créée avant le test visuel** du nouveau maillot. Ordre : livrer le gardien corrigé → contrôle Claude → club 9/16 Riviera Stars. **Statut : en cours de validation.** |

<!-- 2026-10-19 ligne insérée -->
| Abidjan District : gardien v2 reçu 19/10 | — | — | noir 55 % / corail 41 % du maillot (mesuré), épaules, manches et côtés noirs, grand panneau corail + double chevron, liserés crème | Transparence OK, écusson officiel, pas de logo | Planche terrain 3 tailles : tests_match/abidjan_gardien_v2_terrain.png. Silhouette complète (maillot + short + chaussettes noirs) contre ses joueurs orange : 3,95 → **défaut corrigé**. Contre les tenues sombres, la moyenne de couleur est proche (Riviera / Vallée extérieur 1,1 ; Gôh 1,16 ; Comoé 1,39 ; Lacs, Montagnes 1,5 ; Zanzan extérieur 1,48), mais le panneau corail reste visible et lisible aux 3 tailles. **Savanes (1,24)** : seul le torse corail distingue, bas du corps identique ; Savanes non livré, testé avec un noir uni approximatif → à trancher à la livraison de Savanes. Woroba 2,22. Avis Claude : conforme sous réserve du test complet. |

<!-- 2026-10-19 ligne insérée -->
| Riviera Stars (d_abp) | marine mesuré #081838 (identité #14365c, plus sombre : 1,43), écharpe or, short et chaussettes marine | maillot crème, écharpe marine, **short marine**, chaussettes crème | **rose fluo mesuré ~#f02068**, côtés marine, liserés or, manches longues ; short et chaussettes marine | Transparence OK mais **format différent** (588×732, 581×729, 755×733 ; tenue complète en rendu photo 3D, numéros 7 et 1) | **Style** : rendu photo réaliste, différent des 8 clubs précédents (dessin plat, maillot seul, 1024 px carré) → décision DA. **Écusson** : bon dessin (RS, étoile, vagues) mais texte déformé sur l'extérieur et le gardien. **Gardien rose = couleur du gardien de Bas-Sassandra** (10°, 1,57) et proche du corail Abidjan (9°), de Woroba domicile (1,04, 20°) et de Zanzan extérieur (1,67, 3°). **Domicile** très sombre : contre Savanes noir 1,04, Lagunes accent 1,21, Vallée extérieur 1,43, Lacs 1,90, Montagnes 1,94 → l'extérieur crème servira. Extérieur crème : contre Vallée domicile 1,58 et Zanzan domicile 1,50 → Riviera en marine dans ces matchs. **9/16 reçus.** |

<!-- 2026-10-19 ligne insérée -->
| Riviera Stars v2 (planche 19/10) | marine mesuré #001030 (encore plus sombre que #14365c : 1,53), vagues et filets or, grande étoile en filigrane | crème mesuré #e8e0d0, filets marine et or | **3e maillot bleu-gris clair mesuré #90a0b8, rôle non précisé** (gardien ? 3e tenue ?) | **Non conforme au format** : une seule image 2172×724 sur **fond noir opaque** (pas de transparence), rendu photo, maillots seuls | Écusson propre cette fois (texte lisible). Si le 3e maillot est le gardien : pas fluo, dans la palette du club (ressemble à une tenue de champ), terne sur pelouse ; proche de Lagunes domicile turquoise (1,02, 42°), gardien argent Zanzan (2,25, 6°), Bas domicile (2,05, 14°). Rôle et codes à confirmer par la DA. |

<!-- 2026-10-19 ligne insérée -->
| Riviera Stars v3 (19/10) | marine **#14365c exact**, empiècement col et épaules or #e2b15a, vagues bleues | crème **#f4f1e8 exact**, col et manches marine, vagues sable | **turquoise fluo mesuré #00f0c8**, grands panneaux latéraux et col marine #14365c, deux bandes turquoise sombre | **Conforme au format** : 3 PNG 1024 px transparents, dessin plat comme les autres clubs, écusson propre, pas de logo | Champ : domicile = Vallée extérieur (1,00) → l'un joue en clair ; domicile contre Lacs (1,33), Montagnes (1,36), Savanes (1,37) → Riviera en crème. **Gardien : zone turquoise saturée** — gardien cyan Comoé (1,05, 16°), gardien menthe Vallée (1,09, 19°), Lagunes domicile turquoise (1,84, 4°, paire sensible). Les panneaux marine le distinguent par le dessin. Codes short et chaussettes non fournis. **9/16 reçus.** |

<!-- 2026-10-19 ligne insérée -->
- Riviera : gardien turquoise contre gardiens Comoé (cyan) et Vallée (menthe), et contre Lagunes domicile turquoise ; domicile marine contre Vallée extérieur, Lacs, Montagnes, Savanes.

<!-- 2026-10-19 ligne insérée -->
| Riviera Stars : décision 19/10 (option A) | validé sous réserve | validé sous réserve | **turquoise fluo conservé** (mesuré #00f0c8, code nominal à confirmer), panneaux marine #14365c | — | Tenue de gardien de remplacement contre Lagunes domicile (couleurs à définir) ; duels de gardiens à contrôler contre Comoé (cyan) et Vallée (menthe). Codes short et chaussettes à fournir. **9/16 validés sous réserve.** |

<!-- 2026-10-19 ligne insérée -->
| Riviera Stars : fiche définitive DA 19/10 | maillot marine #14365c ; short marine #14365c ; chaussettes marine #14365c ; finitions or #e2b15a | maillot crème #f4f1e8 ; **short marine #14365c** ; chaussettes crème #f4f1e8 ; finitions marine et or | maillot turquoise fluo #00f0c8 (code nominal) ; **short marine #14365c** ; chaussettes turquoise fluo #00f0c8 ; finitions marine #14365c | — | Ligne « short » déduite (intitulé absent du tableau reçu). **9/16 validés sous réserve.** |

<!-- 2026-10-19 ajout -->

## Lot clubs 10 à 16 (reçu le 19/10, zip GOUDRON_21_maillots_District_10-16)

- **Format** : 21 PNG 1024 px RGBA transparents, dessin plat, codes officiels dans `00_Couleurs_officielles.csv` ; les couleurs mesurées sont exactement les codes nominaux.
- **Défaut bloquant corrigé par Claude (copie, originaux intacts)** : les écussons ont été collés avec un **carré blanc**, venu des PNG sur fond blanc fournis pour le brief. Une copie a été faite dans `maillots_recus/lot_10-16_ecusson_corrige/` : la zone de 106 px a été remplie avec la couleur du maillot, puis l'écusson validé transparent (`ecussons_District_v1`) a été recollé. Cette copie est à valider par la DA.
- **Gardiens contre leurs propres joueurs** (vérifié à l'œil sur la planche `tests_match/lot_10-16_gardiens_vs_equipe.png`) : tous bien distincts. En clarté, ils sont proches de l'extérieur crème : Kossou 1,19, Haut-Sassandra 1,36, Denguélé 1,10, Woroba 1,12. Mais la teinte fluo et les panneaux les séparent nettement, même en petite taille.
- **Structure identique** : les 7 gardiens, comme celui de Riviera, ont le même gabarit (deux panneaux latéraux verticaux). Le brief demandait un dessin différent quand la famille de couleur est partagée. Décision DA.
- **Pelouse du jeu** (`--grass1` #2f6a3a, `--grass2` #275c32) : **Yamoussoukro domicile #1f6b3a = couleur de la pelouse (1,01, 10°)**. Haut-Sassandra domicile limite (1,51, 15°).
- **Conflits de champ** : Kossou contre Bas domicile (1,06, 22°) ; Haut-Sassandra contre Yamoussoukro (1,52, 25°) ; Denguélé contre Woroba (1,21, 22°). L'extérieur crème règle chaque cas (contraste ≥ 3,8).
- **Gardiens contre joueurs adverses** : Savanes orange contre Vallée, Zanzan et Abidjan domicile, et les extérieurs jaunes de Montagnes et Bas (remplacement prévu). Woroba jaune contre les extérieurs jaunes de Montagnes et Bas, et Zanzan domicile. Gardien Abidjan corail contre Woroba domicile (1,56, 11°).
- **Duels de gardiens de même couleur** (gardien contre gardien, aux deux bouts du terrain, moins grave) : Montagnes/Denguélé (lime), Bas/Yamoussoukro (rose), Comoé/Haut-Sassandra (cyan), Gôh/Lagunes (violet), Vallée/Kossou (menthe).
- **Statut** : 7 clubs reçus, **16/16 reçus**. En attente de validation DA (écussons corrigés, Yamoussoukro et pelouse, gabarit des gardiens).