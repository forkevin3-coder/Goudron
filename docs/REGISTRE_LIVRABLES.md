# GOUDRON : registre permanent des livrables

- **Créé le 06/12/2026**, après l'audit de conservation demandé par l'utilisateur.
- **Version CSV** : `docs/REGISTRE_LIVRABLES.csv`.
- **Bilan** : 68 éléments récupérés, 5 incomplets, 19 manquants.

## Règles de conservation (décision du 06/12/2026)

1. Chaque livrable validé est **sauvegardé sur GitHub dans la même séance**. Le registre est mis à jour dans le même commit, ou dans le suivant.
2. Pour les livraisons importantes, une **copie locale téléchargeable** est aussi envoyée à l'utilisateur.
3. **Sauvegarder n'est pas intégrer ni publier.** Le jeu public (`main`) ne change qu'avec une autorisation explicite.
4. **Aucun visuel manquant n'est recréé** sans autorisation.
5. **Où se trouve chaque chose** :
   - le jeu : branche `main` (racine) ;
   - les documents et les visuels : branche `docs/goudron-master` (`docs/GOUDRON_MASTER/`) ;
   - les anciennes versions du jeu : `docs/ARCHIVES_JEU/` ;
   - les correctifs en attente : leur propre branche (exemple : `fix/identite-clubs`).

## Où retrouver les éléments manquants

- **Dossier d'intégration des tenues** (62 maillots haute résolution, fiche CSV des couleurs, règles de sélection, tableau des 240 matchs) : il a été envoyé en pièce jointe dans la conversation Claude le **21/10/2026** (`GOUDRON_tenues_District_integration.zip`). Il est peut-être encore téléchargeable en remontant la conversation dans l'application.
- **Écussons des 16 clubs (fichiers seuls) et originaux des tenues** : chez la direction artistique (autre conversation).
- **Maquette des 10 minutes** : publiée sur `claude.ai/artifact/BoESqio8eSfTKKmButLTCN`. Elle est à vérifier depuis le compte de l'utilisateur.
- **Documents du 16 au 18/10** : la décision résumée de chacun figure dans le journal des décisions. Le texte complet est perdu.

## 1. Versions du jeu

| Élément | Version | Validation | Emplacement (branche › chemin) | Commit | État | Remarque |
|---|---|---|---|---|---|---|
| Version 63 : identité permanente des clubs | Version 63  | publiée, en ligne | `main` › `index.html` | `33eb6c9` | ✅ récupéré | 2026-12-05 |
| Version 62 : sauvegarde sûre (lot L1) | Version 62  | publiée | `main` › `index.html` | `937103e` | ✅ récupéré | 2026-10-16 |
| Version 61 : registre vraiment permanent pour les joueurs passés par ton club | Version 61  | publiée | `main` › `index.html` | `79d9f21` | ✅ récupéré | 2026-10-14 |
| Version 60 : préparer la Noushi League (lot B2) | Version 60  | publiée | `main` › `index.html` | `285467e` | ✅ récupéré | 2026-10-13 |
| Version 59 : District structuré en onglets, sans bandeau (lot B1) | Version 59  | publiée | `main` › `index.html` | `2f7d71f` | ✅ récupéré | 2026-10-13 |
| Version 58 : corrections de l'audit (lot A) | Version 58  | publiée | `main` › `index.html` | `bf41ec3` | ✅ récupéré | 2026-10-13 |
| Version 57 : réputation du coach sur toute la carrière | Version 57  | publiée | `main` › `index.html` | `30f9bec` | ✅ récupéré | 2026-10-13 |
| Version 56 : texte de la composante recrutement aligné sur ce qui est mesuré | Version 56  | publiée | `main` › `index.html` | `879e818` | ✅ récupéré | 2026-10-13 |
| Version 56 : perdre son poste sans perdre sa carrière | Version 56  | publiée | `main` › `index.html` | `ea1c21c` | ✅ récupéré | 2026-10-13 |
| Version 55 : après un échec en Noushi League, de vrais postes et une réputation de coach | Version 55  | publiée | `main` › `index.html` | `276729c` | ✅ récupéré | 2026-10-13 |
| Version 54 : limogeage après un échec régional, prêts, échanges en district | Version 54  | publiée | `main` › `index.html` | `e0e6489` | ✅ récupéré | 2026-10-13 |
| Version 53 : transferts dans les deux sens | Version 53  | publiée | `main` › `index.html` | `fab8bcd` | ✅ récupéré | 2026-10-13 |
| Version 52 : après un échec en Noushi League, ta performance décide | Version 52  | publiée | `main` › `index.html` | `cbcd953` | ✅ récupéré | 2026-10-13 |
| Version 51 : le statut du joueur évolue avec sa carrière | Version 51  | publiée | `main` › `index.html` | `54a699a` | ✅ récupéré | 2026-10-13 |
| Version 50 : rien ne se perd — historique, provenance, registre des joueurs | Version 50  | publiée | `main` › `index.html` | `9bf3f8f` | ✅ récupéré | 2026-10-13 |
| Version 49 : moteur honnête, coût humain du système, trois niveaux de difficulté | Version 49  | publiée | `main` › `index.html` | `f7cd13e` | ✅ récupéré | 2026-10-13 |
| Version 48 : le groupe District suit le club, identité permanente des joueurs | Version 48  | publiée | `main` › `index.html` | `33e4816` | ✅ récupéré | 2026-10-13 |
| Version 47 : écran Équipe › Analyse | Version 47  | publiée | `main` › `index.html` | `ad5de9d` | ✅ récupéré | 2026-10-13 |
| Version 46 : barre du coach en match, décisions qui comptent, Noushi League en direct | Version 46  | publiée | `main` › `index.html` | `7ff4aa9` | ✅ récupéré | 2026-10-13 |
| Version 45 : tournoi régional de qualification à 32 clubs et histoire du club District | Version 45  | publiée | `main` › `index.html` | `275d3d2` | ✅ récupéré | 2026-10-13 |
| Version 44 : noms par région avec probabilité de provenance, fiches clubs, tout est cliqua | Version 44  | publiée | `main` › `index.html` | `5750767` | ✅ récupéré | 2026-10-13 |
| Version 43 : entraîneurs (profils déterministes, compétences, contrats, adjoint engageable | Version 43  | publiée | `main` › `index.html` | `ee11f92` | ✅ récupéré | 2026-10-12 |
| Version 42 : maillots numérotés à la place des silhouettes, carte d'accréditation de l'ent | Version 42  | publiée | `main` › `index.html` | `f29c821` | ✅ récupéré | 2026-10-12 |
| Version 41 : calendrier daté jour par jour, présentation du club, date limite du 30 juin,  | Version 41  | publiée | `main` › `index.html` | `28b5b99` | ✅ récupéré | 2026-10-12 |
| Version 40 : révélation des pépites, embauche des recruteurs, maillot du club, rendez-vous | Version 40  | publiée | `main` › `index.html` | `f43ddaf` | ✅ récupéré | 2026-10-12 |
| Version 39 : bilan de l'équipe et rapport de recrutement en cartes avec fourchettes | Version 39  | publiée | `main` › `index.html` | `5dcaeee` | ✅ récupéré | 2026-10-12 |
| Version 38 : historique des transferts animé, mercato des autres clubs, valse des entraîne | Version 38  | publiée | `main` › `index.html` | `68da9fe` | ✅ récupéré | 2026-10-12 |
| Version 37 : plan de jeu (3 systèmes, styles, rôles, points forts et faiblesses, profils r | Version 37  | publiée | `main` › `index.html` | `257ddd9` | ✅ récupéré | 2026-10-12 |
| Version 36 : équipe de quartier de départ en District, gestion d'équipe avec fiche rapide, | Version 36  | publiée | `main` › `index.html` | `a447783` | ✅ récupéré | 2026-10-12 |
| Version 35 : profil de l'entraîneur (nom, nationalité, avatar, tenue, caractère) | Version 35  | publiée | `main` › `index.html` | `fd80670` | ✅ récupéré | 2026-10-12 |
| Version 34 : écran de départ en cartes de carrière (District, Ligue des Pros) | Version 34  | publiée | `main` › `index.html` | `6cf9ea7` | ✅ récupéré | 2026-10-12 |
| Version 33 : visages des joueurs, carte du Grand Abidjan, cinématique d'ouverture, zone mi | Version 33  | publiée | `main` › `index.html` | `cdde56d` | ✅ récupéré | 2026-10-12 |
| Version 32 : détection dans le Grand Abidjan (recruteurs, rapports, essais, négociation av | Version 32  | publiée | `main` › `index.html` | `9c5567b` | ✅ récupéré | 2026-10-12 |
| Version 31 : terrain en cartes, entente, fiches joueurs avec radar, fiche adverse | Version 31  | publiée | `main` › `index.html` | `159da88` | ✅ récupéré | 2026-10-12 |
| Mise en ligne de GOUDRON (version 29) | Version 29 | publiée | `main` › `index.html` | `c2551bd` | ✅ récupéré | 2026-10-11 |
| Version candidate v63 (correctif identité) et ses tests | v63 candidate | validée, puis publiée le 05/12 | `fix/identite-clubs` › `tests/identite_clubs` | `33eb6c9` | ✅ récupéré |  |
| Anciennes versions v3 à v46 (43 fichiers, dont v30pre, v31a, v41a, v18b, v20b) | v3–v46 | historique | `docs/goudron-master` › `docs/ARCHIVES_JEU/anciennes_versions` | `3ab0f22` | ✅ récupéré | depuis le dossier MASTER fourni |
| GOUDRON.html du dossier MASTER | v47 | historique | `docs/goudron-master` › `docs/ARCHIVES_JEU/GOUDRON_v47_dossier_MASTER.html` | `3ab0f22` | ✅ récupéré |  |
| GOUDRON.html fourni par l'utilisateur | v42 | historique | `docs/goudron-master` › `docs/ARCHIVES_JEU/GOUDRON_v42_fourni.html` | `3ab0f22` | ✅ récupéré |  |
| Application PWA du 11/10 (zip) | v29 | historique | `docs/goudron-master` › `docs/ARCHIVES_JEU/GOUDRON-app_v29_11-10.zip` | `3ab0f22` | ✅ récupéré |  |

## 2. Documents de conception

| Élément | Version | Validation | Emplacement (branche › chemin) | Commit | État | Remarque |
|---|---|---|---|---|---|---|
| Journal des décisions (canon) | reconstruit 12/11, à jour 05/12 | référence | `docs/goudron-master` › `docs/GOUDRON_MASTER/07_DECISIONS_CANON/GOUDRON_Decisions_Validation.txt` | `9efc6f3` | ⚠️ incomplet | manquent le texte des décisions v48–v62 et une partie du 15 au 18/10 (lignes tronquées) |
| Journal des décisions, version d'origine fournie | 13/10 | historique | `docs/goudron-master` › `docs/GOUDRON_MASTER/11_SOURCES_UTILISATEUR/GOUDRON_Decisions_Validation_version_13-10_fournie.txt` | `3ab0f22` | ✅ récupéré |  |
| Bible gameplay, règles des compétitions, calendrier | 13/10 | historique | `docs/goudron-master` › `docs/GOUDRON_MASTER/02_BIBLE_GAMEPLAY` | `3ab0f22` | ✅ récupéré | dossier MASTER fourni |
| Cahier « GOUDRON Career Manager » | 15/10, proposition v1 | proposition | `docs/goudron-master` › `docs/GOUDRON_MASTER/02_BIBLE_GAMEPLAY/GOUDRON_Career_Manager_15-10.md` | `f1833b4` | ✅ récupéré |  |
| Brief de conception consolidé (Noushi League et carrière) | 13/11 | référence validée | `docs/goudron-master` › `docs/GOUDRON_MASTER/02_BIBLE_GAMEPLAY/briefs_13-11/GOUDRON_Brief_Conception_Consolide_13-11-2026.pdf` | `f1833b4` | ✅ récupéré |  |
| Brief qualifications territoriales | 13/11 | validé | `docs/goudron-master` › `docs/GOUDRON_MASTER/02_BIBLE_GAMEPLAY/briefs_13-11/GOUDRON_Brief_Qualifications_Territoriales_13-11-2026.pdf` | `3ab0f22` | ✅ récupéré |  |
| Brief logo | — | référence | `docs/goudron-master` › `docs/GOUDRON_MASTER/11_SOURCES_UTILISATEUR/GOUDRON_Brief_logo.pdf` | `3ab0f22` | ✅ récupéré |  |
| Retour sur le correctif v62 | 13/11 | décision | `docs/goudron-master` › `docs/GOUDRON_MASTER/11_SOURCES_UTILISATEUR/Reponse_a_Claude_Audit_Correctif_GOUDRON_v62_13-11.pdf` | `3ab0f22` | ✅ récupéré |  |
| Joueurs : noms, visages, modèle joueur | 13/10 | historique | `docs/goudron-master` › `docs/GOUDRON_MASTER/03_JOUEURS` | `f1833b4` | ✅ récupéré |  |
| Clubs, districts, académies (JSON) | 13/10 | historique | `docs/goudron-master` › `docs/GOUDRON_MASTER/04_CLUBS_COMPETITIONS` | `f1833b4` | ✅ récupéré |  |
| Tactique et moteur de match | 13/10 | historique | `docs/goudron-master` › `docs/GOUDRON_MASTER/05_TACTIQUE_MATCH` | `f1833b4` | ✅ récupéré |  |
| Économie et carrière | 13/10 | historique | `docs/goudron-master` › `docs/GOUDRON_MASTER/06_ECONOMIE_CARRIERE` | `f1833b4` | ✅ récupéré |  |
| Audit v47 « trois chantiers » | 13/10 | historique | `docs/goudron-master` › `docs/GOUDRON_MASTER/08_AUDIT/Audit_v47_trois_chantiers.md` | `f1833b4` | ✅ récupéré |  |
| Audit v62 : identité des clubs | 13/11 | validé | `docs/goudron-master` › `docs/GOUDRON_MASTER/08_AUDIT/Audit_v62_identite_clubs_13-11.md` | `ee1545a` | ✅ récupéré |  |
| Clubs du District : données réelles de la v62 | 17/10 | référence | `docs/goudron-master` › `docs/GOUDRON_MASTER/10_DOCUMENTS_RECUPERES/Clubs_District_donnees_v62.md` | `3ab0f22` | ✅ récupéré | texte complet retrouvé |
| Test des 120 confrontations du District | 19–20/10 | validé | `docs/goudron-master` › `docs/GOUDRON_MASTER/10_DOCUMENTS_RECUPERES/Test_120_confrontations_District.md` | `3ab0f22` | ✅ récupéré | reconstitué fidèlement (lecture + modifications + ajouts) |
| Prompt DA : maillots des clubs 10 à 16 | 19/10 | envoyé à la DA | `docs/goudron-master` › `docs/GOUDRON_MASTER/10_DOCUMENTS_RECUPERES/Prompt_DA_maillots_7_derniers_clubs.md` | `3ab0f22` | ✅ récupéré |  |
| Suivi des tenues et confrontations du District | 17–20/10 | référence de travail | `docs/goudron-master` › `docs/GOUDRON_MASTER/10_DOCUMENTS_RECUPERES/Tenues_confrontations_District_FRAGMENTS.md` | `3ab0f22` | ⚠️ incomplet | seulement des fragments (ajouts du 18 au 20/10) |
| LISEZ-MOI du dossier d'intégration des tenues | 21/10 | validé | `docs/goudron-master` › `docs/GOUDRON_MASTER/10_DOCUMENTS_RECUPERES/integration_00_LISEZ_MOI.md` | `3ab0f22` | ✅ récupéré |  |
| Scripts de contrôle et de production des tenues | 19–20/10 | outil | `docs/goudron-master` › `docs/GOUDRON_MASTER/10_DOCUMENTS_RECUPERES/outils_tenues` | `3ab0f22` | ⚠️ incomplet | versions de création ; certaines retouches ultérieures manquent |
| Rapport de tests du correctif d'identité | 13/11, v3 | validé | `main` › `tests/identite_clubs/README.md` | `1f6e04e` | ✅ récupéré | sur la branche fix/identite-clubs et main |
| Cahier de la maquette des 10 minutes District (sections 0–18) | 17/10 | validé par sections | — | — | ❌ manquant | perdu ; seule la décision résumée est dans le journal |
| Visuels M1 : liste et règles (sections 1–14) | 17/10 | validé | — | — | ❌ manquant | perdu |
| Critiques des écussons du District | 17/10 | travail | — | — | ❌ manquant | perdu |
| Critiques des maillots du District | 17/10 | travail | — | — | ❌ manquant | perdu |
| Identités chromatiques du District (16 identités) et palette PNG | 17–18/10 | validé | — | — | ❌ manquant | perdu ; les codes figurent dans le journal (18–21/10) et la fiche CSV des tenues |
| Livraison des 32 écussons (spécification et suivi) | 17–18/10 | validé | — | — | ❌ manquant | perdu |
| Proposition Ligue des Pros (16 clubs) | 18/10 | proposition | — | — | ❌ manquant | perdu |
| Résultats du lot L1 « sauvegarde sûre » et risques R1–R10 | 16–17/10 | validé | — | — | ❌ manquant | perdu ; la v62 elle-même est sur main |
| Propositions dividendes et charges du District | 16/10 | proposition | — | — | ❌ manquant | perdu ; décision résumée dans le journal |
| Outil de contrôle des écussons (controle_ecussons.py) | 17/10 | outil | — | — | ❌ manquant | perdu |

## 3. Ressources graphiques

| Élément | Version | Validation | Emplacement (branche › chemin) | Commit | État | Remarque |
|---|---|---|---|---|---|---|
| Écussons et symboles des clubs 10 à 16 (14 fichiers, 1024 px) | v1, 18/10 | validés | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/ecussons` | `08ebc66` | ✅ récupéré | Lagunes, Kossou, Savanes, Haut-Sassandra, Denguélé, Yamoussoukro, Woroba |
| Tenues Vallée du Bandama (domicile, extérieur, gardien) | 18/10 | validées sous réserve, puis finales | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/vallee_domicile.png` | `08ebc66` | ✅ récupéré | 3 fichiers vallee_* |
| Tenues Zanzan Gontougo (3) | 18/10 | validées | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/zanzan_domicile.png` | `08ebc66` | ✅ récupéré | 3 fichiers zanzan_* |
| Tenues Abidjan District (3) et gardien corrigé v2 | 19/10 | validées | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/abidjan_gardien_v2.png` | `08ebc66` | ✅ récupéré | 4 fichiers abidjan_* |
| Tenues Riviera Stars v3 (3) | 19/10 | validées | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/riviera_domicile_v3.png` | `08ebc66` | ✅ récupéré | 3 fichiers riviera_*_v3 |
| Riviera Stars v1 et v2 (refusées) | 19/10 | refusées | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/riviera_versions_refusees` | `3ab0f22` | ✅ récupéré | archive |
| Tenues Comoé Indénié (3, zip DA) | 18/10 | validées (v2 écusson losange) | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/comoe_indenie_3_tenues.zip` | `08ebc66` | ⚠️ incomplet | zip v1 reçu ; la v2 avec le bon écusson manque |
| Haut-Sassandra 3e tenue brune | 19/10 | validée (contre Yamoussoukro) | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/haut-sassandra_troisieme_brune.png` | `08ebc66` | ✅ récupéré |  |
| Yamoussoukro domicile v3 | 19/10 | validé | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/yamoussoukro_domicile_v3.png` | `08ebc66` | ✅ récupéré | + étapes v1, v2 |
| Gardien Lagunes v2 (remplacé par v3) | 19/10 | archivé | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/maillots/lagunes_gardien_v2.png` | `08ebc66` | ✅ récupéré |  |
| Planche des 62 maillots finaux (basse résolution) | 21/10 | validée | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/planches_controle/064_planche_62_maillots_finale.jpg` | `3ab0f22` | ⚠️ incomplet | seule trace des 62 tenues finales ; basse résolution |
| Planches de contrôle (tests des 120 confrontations, gardiens, écussons, pelouses) | 19–21/10 | validées | `docs/goudron-master` › `docs/GOUDRON_MASTER/09_VISUELS_RECUPERES/planches_controle` | `3ab0f22` | ✅ récupéré | 30 planches |
| Écussons des clubs 1 à 9, fichiers seuls (18 fichiers) | v1, 18/10 | validés | — | — | ❌ manquant | perdus ; visibles intégrés aux maillots récupérés ; originaux chez la DA |
| Écussons originaux reçus (avant recadrage) | 17–18/10 | — | — | — | ❌ manquant | perdus ; chez la DA |
| Tenues Montagnes, Bas-Sassandra, Gôh-Djiboua, Lacs Nzi (fichiers) | 18/10 | validées | — | — | ❌ manquant | perdues en haute résolution ; visibles sur la planche des 62 maillots |
| Tenues finales des clubs 10 à 16 en haute résolution (21 fichiers, écussons corrigés) | 19/10 | validées | — | — | ❌ manquant | perdues ; zip GOUDRON_tenues_District_integration envoyé dans la conversation le 21/10 |
| 13 variantes de gardien (haute résolution) | 19–21/10 | couleurs et dessins validés | — | — | ❌ manquant | perdues ; planche basse résolution seulement |
| Gardiens v2 des 7 clubs 10–16 et v3 Savanes, Lagunes (haute résolution) | 19–20/10 | validés | — | — | ❌ manquant | perdus ; planches basse résolution seulement |
| Dossier d'intégration des tenues (62 PNG, CSV couleurs, règles JSON, sélection 240 matchs) | 21/10 | validé, référence | — | — | ❌ manquant | perdu ; envoyé dans la conversation le 21/10 (pièce jointe) |
| Maquette « 10 minutes District » (page HTML) | v1, 17/10 | évaluée (72/28/65/25) | — | — | ❌ manquant | fichier perdu ; publiée sur claude.ai/artifact/BoESqio8eSfTKKmButLTCN, à vérifier |
| Palette des identités chromatiques (PNG) | 17/10 | validée | — | — | ❌ manquant | perdue |
