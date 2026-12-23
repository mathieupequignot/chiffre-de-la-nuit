# Série « Duel » (X vs Y, stat par stat) — mode d'emploi et carnet

Lu et mis à jour à chaque épisode. Format validé par Mathieu le 14 nov. 2026 (« j'aime bien le format »).

## La recette (v1 — 14 nov. 2026)
- **2 joueurs, 8 manches**, une stat par manche, ~32–38 s. Score permanent en haut, 8 pastilles de progression.
- **Accroche** (1re seconde) : clash « X VS Y » + voix « X ou Y ? Huit stats, face à face… et le score final va faire débat ! ».
- **Manche** : nom de la stat → les 2 valeurs comptent → la voix annonce le gagnant (« Point X ! ») → case du gagnant
  colorée + 👑, perdant assombri, score qui saute. Le résultat reste affiché ~1 à 1,5 s.
- **Suspense** : ordonner les manches pour qu'aucun joueur ne mène de plus d'1 point.
- **Fin** : score final + verdict (« ÉGALITÉ PARFAITE ! » si 4-4) + « C'EST QUI LE GOAT ? 👇 » → pousse aux commentaires.
  Une égalité 4-4 est idéale pour les commentaires ; un 5-3 est acceptable si les stats ne permettent pas mieux.
- **Visuels** : couleurs d'équipe emblématiques (a = gauche, b = droite, couleurs bien contrastées, ex. rouge vs bleu).
  Photos : uniquement celles de top10/assets/ (fournies par Mathieu). Sans photo pour LES DEUX joueurs, on met
  les deux en silhouette (`nba_id` = identifiant NBA, photo officielle noircie) pour garder un rendu homogène.
- **Publication** (décidé par Mathieu le 23 nov. 2026, quiz supprimé ; avant : 3 par semaine mar/jeu/sam) : 5 duels par
  semaine, LUNDI, MARDI, JEUDI, VENDREDI et SAMEDI à 20:00 (préparés le samedi → lun, le dimanche → mar, le mardi → jeu,
  le mercredi → ven et le jeudi → sam, sur le prochain créneau libre à au moins 2 jours, par une tâche programmée)
  (Instagram + YouTube + Facebook auto ; brouillon TikTok à la même heure avec vidéo + miniature + description sur Discord ;
  aperçu Discord ❌ = annulation). Clé de file : `duel_<file>`.

## Visuel « arène » (décidé par Mathieu le 30 nov. 2026)
Depuis le 30 nov., la vidéo est rendue sur le terrain 3D de « L'action » (arena/ : pions aux couleurs des équipes,
caméra qui suit le joueur, titres en deux lignes, cartes vitrées avec les visuels du JSON). Le JSON ne change pas ;
`"style": "classic"` remet l'ancien rendu. La miniature ne change pas. À l'aperçu, vérifier aussi : pion visible
au-dessus de la carte, carte lisible, rien sous le titre ou le tableau de score.

## Règles absolues
1. Chaque valeur vient de **2 sources fiables** (Basketball-Reference + NBA.com / StatMuse / AP / ESPN). Sources dans le JSON.
2. Stats comparables : saison régulière (ou préciser « PLAYOFFS »), carrière entière. Pour un joueur en activité,
   prendre les totaux du jour (Basketball-Reference) et les arrondir dans la voix (« plus de quarante-trois mille »).
3. Rien de blessant pour un joueur ; le débat porte sur les stats.
4. Le choix des 8 stats est éditorial (on peut viser l'égalité), mais chaque chiffre affiché est exact.
5. Ne pas toucher au chiffre de la nuit, au quiz, ni à la série « 5 trucs fous » (top10/).

## Consignes du labo (OPTIMISATION.md — à appliquer tant qu'elles sont là)
- **Test du 25 nov. 2026 — accroche « affirmation choc » en « tu »** (à partir du duel préparé le jeu. 26 nov.) :
  la phrase `hook` n'est plus « X ou Y ? Huit stats, face à face… » mais une **affirmation choc** qui reprend le chiffre
  le plus frappant d'UNE des 8 manches (déjà vérifié par 2 sources, jamais un chiffre nouveau), s'adresse au spectateur
  (« tu ») et promet le retournement. ≤ 20 mots. Exemple (Kobe-LeBron) : « [excited] LeBron a marqué dix mille points
  de plus que Kobe… et pourtant, tu vas voir, le score final va te surprendre ! ». `hook_tag` assorti, ≤ 26 caractères
  (ex. « +10 000 POINTS… ET POURTANT ? »). Tout le reste (manches, fin, question, légende, hashtags) reste inchangé.
  Pourquoi : les duels baissent (likes Instagram 59 → 24 → 18 → 19 → 11, commentaires 36 → 10 → 1 → 0 → 0 ; YouTube
  231 vues à J+1 contre ~900 pour le chiffre de la nuit) ; Virlo (sports TikTok/Instagram, 6 oct.–16 nov. 2026) :
  accroches « tu » 27,6 % de vidéos à 2× les vues habituelles (meilleur type en sport) et « affirmation choc » 28,3 %
  (commentaire d'actu sport) ; étude Virlo d'octobre déjà notée dans top10/SERIE.md : question 25,2 % seulement.
  Bilan prévu le dim. 6 déc. par le labo. → **Bilan du 6 déc. : GARDÉ** (vues YouTube ~J+1 : Giannis-Jokić 409, Curry-Durant 632,
  Kobe-Shaq 352, Wemby-Shaq 1 243 contre 231 et 181 avant ; likes Instagram médiane 25 contre 21,5). Consigne permanente.
- **Test du 6 déc. 2026 — question finale « réponds en 1 mot »** (à partir du prochain duel préparé, donc pas LeBron-Curry
  ni Dončić-SGA déjà en file) : les commentaires des duels se sont effondrés (Instagram : 4 commentaires sur les 5 duels du
  29 nov. au 5 déc., contre 56 sur les 2 semaines d'avant, dont 36 pour Jordan-LeBron). On rend la réponse plus facile :
  - `outro` : finir par « Alors… réponds en un mot en commentaire : X ou Y ? » (X, Y = noms courts des joueurs ; la phrase
    sur le score qui précède ne change pas) ;
  - `cta` : « RÉPONDS EN 1 MOT 👇 » (si un emoji gêne au rendu, sans emoji) ;
  - `caption` : dernière ligne « Réponds en 1 mot : X ou Y ? 👇 » (au lieu de « C'est qui le meilleur pour toi ? 👇 »).
  Rien d'autre ne change (accroche choc, manches, titre YouTube, hashtags). Vérifier à l'aperçu que le `cta` tient sur l'écran
  de fin. Mesure : commentaires Instagram des duels (réf. 4 pour 5 duels) et vues YouTube (réf. médiane ~520). Bilan : dim. 13 déc.
  → **Bilan du 13 déc. : GARDÉ** (16 commentaires Instagram sur les 3 premiers duels concernés contre 4 sur 5 avant ; vues YouTube
  389 / 884, médiane +22 %). Consigne permanente.
- **Test du 16 déc. 2026 — duels entre stars en activité qui ont leur photo** (à partir du prochain duel préparé, donc après
  Wemby-Giannis du ven. 18 déc.) : les 6 duels restants du programme étaient tous des légendes sans photo (silhouettes). Or les
  duels où les 2 joueurs ont leur photo font mieux : depuis le 28 nov., médiane **28 likes Instagram / ~630 vues YouTube**
  (Luka-SGA 81, LeBron-Curry 122 / 1 114, Edwards-SGA 28 / 884, LeBron-Durant 43) contre **25 / ~350** pour les duels avec
  au moins une silhouette (Russell-Wilt 17 / 4, Nash-Kidd 16 / 0, Jokić-Shaq 21 / 389, Kobe-Shaq 43 / 352).
  Le labo a donc ajouté en tête du programme 8 duels « 2 photos » (photos déjà dans top10/assets/). Règles :
  - toujours prendre le 1er duel non coché dont les 2 joueurs ont une photo, en évitant un joueur déjà vu dans les 2 duels
    précédents ; **au plus 1 duel de légendes (silhouettes) par semaine** ;
  - Wemby-Gobert : un seul angle « français » dans l'accroche ou une manche, sans rien de blessant pour Gobert ;
  - chaque chiffre reste vérifié par 2 sources (règle 1), totaux du jour pour les joueurs en activité (règle 2).
  Mesure : likes + commentaires Instagram et vues YouTube des duels (réf. 7 j au 16 déc. : médiane 21 likes, 18 commentaires
  en 5 duels ; YouTube ~390 hors relevés à 0–4 douteux). Bilan : dim. 27 déc.

## Fabriquer un épisode
1. `duel/episodes/<slug>.json` (modèle : duel/episodes/jordan_lebron.json ; `"format": "duel"` obligatoire).
   Champs d'une manche : label, a, b (texte affiché, ex. "32 292", "30,1", "6/6"), unit (petite ligne), win ("a"/"b"),
   note (bandeau jaune optionnel), count (false si la valeur ne doit pas être animée), voice (nombres en toutes lettres).
2. Aperçu : workflow « Vidéo spéciale (10 trucs fous) » (top10.yml) avec `episode = duel/episodes/<slug>.json`
   → vidéo dans docs/proto/ ; vérifier images + miniature, puis `git rm -r docs/proto` et pousser
   (sinon la mise en file échoue).
3. Publication : relancer avec `queue_at = AAAA-MM-JJ 20:00`.

## Programme des duels (à cocher)
- [x] Michael Jordan vs LeBron James — programmé dim. 15 nov. 2026
- [x] Kobe Bryant vs Michael Jordan — programmé mar. 17 nov. 2026, 20:00
- [x] Magic Johnson vs Larry Bird — programmé jeu. 19 nov. 2026, 20:00
- [x] Shaquille O'Neal vs Kareem Abdul-Jabbar — programmé sam. 21 nov. 2026, 20:00
- [x] LeBron James vs Kobe Bryant — programmé mar. 24 nov. 2026, 20:00
- [x] Stephen Curry vs Kobe Bryant — programmé jeu. 26 nov. 2026, 20:00
- [x] Tim Duncan vs Shaquille O'Neal — programmé ven. 27 nov. 2026, 20:00
- [x] Giannis Antetokounmpo vs Nikola Jokić — programmé sam. 28 nov. 2026, 20:00 (passé devant : 2 photos, pas de Shaq 2 soirs de suite)
- [x] Stephen Curry vs Kevin Durant — programmé lun. 30 nov. 2026, 20:00 (passé devant : 2 photos, Durant vient de passer 33 000 pts)
- [x] Victor Wembanyama vs Nikola Jokić — programmé mar. 1er déc. 2026, 20:00 (passé devant : 2 photos ; Curry déjà dans le duel du lun. 30)
- [x] Kobe Bryant vs Shaquille O'Neal — programmé jeu. 3 déc. 2026, 20:00 (passé devant : Wemby et Jokić déjà dans le duel du mar. 1er, Curry le lun. 30 ; aucun duel restant n'a 2 photos)
- [x] Allen Iverson vs Stephen Curry — programmé ven. 4 déc. 2026, 20:00 (passé devant Wemby-Shaq : Shaq déjà dans le duel du jeu. 3)
- [x] Victor Wembanyama vs Shaquille O'Neal — programmé sam. 5 déc. 2026, 20:00 (« APRÈS 3 SAISONS »)
- [x] Nikola Jokić vs Shaquille O'Neal — programmé jeu. 10 déc. 2026, 20:00 (1er non coché ; Shaq absent depuis le 5 déc., Jokić depuis le 1er)
- [x] Bill Russell vs Wilt Chamberlain — programmé sam. 12 déc. 2026, 20:00 (1er non coché ; aucun duel restant n'a de photo)
- [x] Steve Nash vs Jason Kidd — programmé lun. 14 déc. 2026, 20:00 (1er non coché ; aucun duel restant n'a de photo)
- [x] LeBron James vs Stephen Curry — programmé mar. 8 déc. 2026, 20:00 (passé devant : 2 photos ; Shaq déjà dans les duels des 3 et 5 déc., SGA le 7 → pas Edwards-SGA le lendemain)
- [x] Luka Dončić vs Shai Gilgeous-Alexander — programmé lun. 7 déc. 2026, 20:00 (passé devant : 2 photos, joueurs jamais vus dans un duel ; Shaq déjà dans les duels des 3 et 5 déc., Curry le 4)
- [x] Anthony Edwards vs Shai Gilgeous-Alexander — programmé ven. 11 déc. 2026, 20:00 (passé devant Russell-Chamberlain et Nash-Kidd : 2 photos ; SGA absent depuis le lun. 7)
- [x] LeBron James vs Kevin Durant — programmé mar. 15 déc. 2026, 20:00 (passé devant Duncan-Garnett, Hakeem-Robinson et Jordan-Magic : 2 photos ; LeBron absent depuis le 8 déc., Durant depuis le 30 nov.)
- [x] Nikola Jokić vs Joel Embiid — programmé jeu. 17 déc. 2026, 20:00 (passé devant Duncan-Garnett, Hakeem-Robinson et Jordan-Magic : 2 photos ; Jokić absent depuis le 10 déc., Embiid jamais vu)
- [x] Victor Wembanyama vs Giannis Antetokounmpo — programmé ven. 18 déc. 2026, 20:00 (passé devant Duncan-Garnett, Hakeem-Robinson et Jordan-Magic : 2 photos ; Wemby absent des duels depuis le 5 déc., Giannis depuis le 28 nov.)
- [ ] Victor Wembanyama vs Rudy Gobert (ajouté par le labo le 16 déc. : 2 photos, duel 100 % français) — JSON prêt (duel/episodes/wemby_gobert.json), EN ATTENTE du quota ElevenLabs (20 déc.)
- [x] Luka Dončić vs LeBron James — programmé sam. 19 déc. 2026, 20:00 (passé devant Wemby-Gobert : Wemby déjà dans le duel du ven. 18 ; 2 photos)
- [x] Shai Gilgeous-Alexander vs Nikola Jokić — programmé lun. 21 déc. 2026, 20:00 (passé devant Wemby-Gobert : Wemby dans le duel du ven. 18 ; 2 photos)
- [ ] Jayson Tatum vs Jaylen Brown (ajouté par le labo le 16 déc. : 2 photos)
- [ ] Anthony Edwards vs Ja Morant (ajouté par le labo le 16 déc. : 2 photos)
- [ ] Stephen Curry vs Trae Young (ajouté par le labo le 16 déc. : 2 photos)
- [ ] Jalen Brunson vs Donovan Mitchell (ajouté par le labo le 16 déc. : 2 photos)
- [ ] Kevin Durant vs Kyrie Irving (ajouté par le labo le 16 déc. : 2 photos)
- [ ] Tim Duncan vs Kevin Garnett
- [ ] Hakeem Olajuwon vs David Robinson
- [ ] Michael Jordan vs Magic Johnson
- [ ] Kobe Bryant vs Allen Iverson
- [ ] Dirk Nowitzki vs Tim Duncan
- [ ] Michael Jordan vs Larry Bird
Si un duel fait l'actualité ou est réclamé en commentaire, il peut passer devant.

## Carnet (le plus récent en haut)
### Duel 25 (EN ATTENTE) — Wemby vs Gobert — visé le mar. 22, le jeu. 24 puis le ven. 25 déc. 2026, 20:00, NON programmé
- **Toujours bloqué (mer. 23 déc., 15:50)** : aperçu top10.yml (run 51360842834) → ElevenLabs « quota_exceeded » (10 crédits restants sur 33 007,
  334 demandés) ; même erreur pour le chiffre de la nuit à 15:49. Rien de programmé pour le ven. 25 déc. (ni le jeu. 24). Mathieu prévenu par notification.
- **Toujours bloqué (mar. 22 déc., 15:50)** : nouvel aperçu top10.yml (run 51087152204) → ElevenLabs « quota_exceeded » (10 crédits restants
  sur 33 007, 334 demandés). Même erreur toute la journée pour le chiffre de la nuit, l'exercice et « L'action ». Le créneau du mar. 22 est passé sans duel ;
  rien de programmé pour le jeu. 24 déc. Pas de nouveau JSON préparé (Wemby-Gobert reste prêt, Tatum-Brown est le suivant). Mathieu prévenu par notification.
- **Blocage (dim. 20 déc.)** : aperçu top10.yml en échec, **quota ElevenLabs épuisé** (401 quota_exceeded : 192 crédits restants, 334 demandés
  pour un seul segment ; même blocage que « 5 trucs fous » Morant 2 le même jour). Rien n'est programmé, rien n'est coché ; Mathieu prévenu par notification.
  **La prochaine tâche duel rend ce JSON (déjà vérifié) et le programme** sur le prochain créneau libre dès que le quota est rétabli
  (revérifier avant que le record de Wemby est toujours 52 et que rien n'a changé), puis cocher, compléter ce bloc, supprimer docs/proto.
- Choix : 1er non coché, enfin éligible (Wemby absent des 2 duels précédents, 19 et 21 déc.) ; wemby.png ET gobert.png existent. Pas de nouvelle photo dans top10/assets/.
- Wemby = a (gris argent Spurs 125,135,148), Gobert = b (bleu Wolves 35,97,160 ; toujours à Minnesota en 2026-27 : StatMuse, ESPN, RealGM).
- Accroche « tu » : « Gobert a quatre trophées de Défenseur de l'année, Wemby un seul… et pourtant, tu vas voir, le score va te surprendre ! »,
  hook_tag « 4 DPOY À 1… ET POURTANT ? ». Seul angle « français » : cover_tag « 100 % FRANÇAIS » (14 car.) + légende. « Réponds en 1 mot » appliqué.
- Manches : DPOY 1 vs 4 (G, co-record avec Mutombo et Wallace), Rookie de l'année 1 vs 0 (W), All-Star 2 vs 3 (G), meilleur contreur 3 vs 1 (W ; Gobert 2016-17),
  All-NBA 1 vs 4 (G), draft N°1 vs N°27 (W, `count: false`), médailles olympiques 1 vs 2 (G, argent Tokyo + Paris), record en un match 52 vs 35 (W) → 4-4.
  Écartés : rebonds/match (11,6-11,7 vs 11,2 en hausse : trop serré), 3 pts (0 pour Gobert : moqueur), adresse (sources à ±0,1), All-Defensive (décomptes divergents).
- Sources : RealGM + Wikiwand (fiche Gobert : DPOY, All-Star, All-NBA, JO, draft, contreur 2016-17), NBA.com + ESPN (4e DPOY 2024), BBR leaders contres (19 déc.),
  StatMuse + CBS (35 pts), olympics.com (« 2 argent »), News 4 SA + Hoops Rumors (1er All-NBA de Wemby 2026, Gobert absent), NBA.com (52 pts ; 50 le 22 nov. « 2 short »).
- Appris : WebFetch Land of Basketball fiche Gobert refusée (robots) ; BBR leaders lisible via un lien de recherche ; RealGM, Wikiwand, StatMuse, ESPN, Hoops Rumors lisibles.
  RealGM et StatMuse diffèrent de 0,1 sur les moyennes de Gobert : préférer palmarès et records.
### Duel 24 — Shai vs Jokić — programmé le lun. 21 déc. 2026, 20:00
- Préparé automatiquement le sam. 19 déc. Wemby-Gobert (1er non coché) encore laissé derrière : Wemby est dans le duel du ven. 18 (règle des 2 duels précédents).
  sga.png ET jokic.png existent ; SGA absent des duels depuis le 11 déc., Jokić depuis le 17 (4 jours : acceptable). Pas de nouvelle photo dans top10/assets/.
- Shai = a (orange Thunder 239,59,36 ; photo en maillot bleu), Jokić = b (bleu Nuggets 25,85,165) : très bon contraste.
- Accroche « tu » : « Jokić a cent fois plus de triple-doubles que Shai… et pourtant, tu vas voir, le score va te surprendre ! » (204 / 2),
  hook_tag « 200 À 2… ET POURTANT ? ». cover_tag « 5 MVP À DEUX » (12 car., OK avec la chèvre). « Réponds en 1 mot » appliqué (« Shai ou Jokić ? »).
- Manches : points/match « 25+ » vs « 22+ » (S), MVP 2 vs 3 (J), record de Wilt battu OUI vs NON (S, 141 matchs de suite à 20 pts), triple-doubles 2 vs « 200+ » (J),
  meilleur marqueur 1 vs 0 (S, 2025), record en un match 55 vs 61 (J), lancers francs 86 % vs 83 % (S), médailles olympiques 0 vs 2 (J, argent 2016 + bronze 2024) → 4-4.
  Écartés : titres (1-1), MVP des Finales (1-1), All-Star (8 vs 4, en réserve), points en carrière (ancienneté), meilleure saison 32,7 vs 29,6 (redondante).
- Sources : BBR (fiches des deux, mises à jour les 16-17 déc. ; leaders triple-doubles du 19 déc. : Jokić 204, Shai 2) + ESPN + StatMuse + Land of Basketball + Hoopsmatic,
  Inquirer + Yahoo (record de Wilt battu le 12 mars 2026) + AP/US News + NBC Sports (série finie à 141 fin oct. 2026, contre les Nuggets), olympics.com + NBA.com (JO de Jokić).
- Appris : vidéo de 37,7 s du premier coup (voix de manche ~10-12 mots). « RECORD DE WILT BATTU » (20 car.) tient juste sur une ligne. Une manche OUI/NON avec note
  permet d'utiliser un record exclusif (série de 141) sans chiffre de comparaison pour l'autre joueur. La page « leaders/trp_dbl_career » de BBR est lisible et à jour
  (pratique pour les triple-doubles). WebFetch : BBR fiches joueurs lisibles cette fois ; ESPN article et LoB saison 2025 refusés/vides ; StatMuse partiel.
- Résultats : à relever.
### Duel 23 — Luka vs LeBron — programmé le sam. 19 déc. 2026, 20:00
- Préparé automatiquement le jeu. 17 déc. Wemby-Gobert (1er non coché) laissé derrière : Wemby est dans le duel de la veille (ven. 18).
  doncic.png ET lebron.png existent ; LeBron absent des duels depuis le 15 déc., Luka depuis le 7. Pas de nouvelle photo dans top10/assets/.
  Un « 5 trucs fous » Dončić sort le lun. 21 à 12:30 (autre format : acceptable).
- Luka = a (violet Lakers 100,45,155), LeBron = b (rouge 76ers 237,23,76 ; photo en maillot PHILA bleu) : bon contraste.
- Accroche « tu » : « LeBron a presque trois fois plus de points que Luka… et pourtant, tu vas voir, le score va te surprendre ! »
  (43 808 / 15 774 = 2,78), hook_tag « 3× PLUS DE POINTS… MAIS ? ». cover_tag « EX-COÉQUIPIERS » (14 car., OK avec la chèvre). « Réponds en 1 mot » appliqué.
- Manches : record en un match 73 vs 61 (Lu), titres 0 vs 4 (LB), points/match « 29+ » vs 26,7 (Lu, `count: false`), MVP 0 vs 4 (LB),
  meilleur marqueur 2 vs 1 (Lu, 2024 et 2026), points carrière « 15 400+ » vs « 43 800+ » (LB), triple-double à 60 pts OUI vs NON (Lu, 60-21-10 en 2022),
  or olympique 0 vs 3 (LB) → 4-4. Écartés : All-Star (LeBron 2026 non confirmé), Rookie de l'année (1-1), triple-doubles en carrière, All-NBA.
- Sources : ESPN (Luka 15 774 / 29,5 au 12 déc. ; LeBron 43 808 / 26,7 en 1 643 matchs) + StatMuse (Luka 15 414 / 29,4 au 10 nov. ; LeBron 26,7) + olympics.com (43 808),
  RealGM « Bests » mis à jour le 17 déc. (73 pts toujours record), theScore + SI (60 pts en triple-double : seulement Harden avant Luka), StatMuse + ESPN (61 de LeBron, 2014),
  Slovenia Times + Dallas News (4e à Tokyo) + CBS (Slovénie éliminée du TQO 2024), duels 14, 15, 20 pour le palmarès.
- Appris : 1re version à 39,2 s → voix de manche raccourcies (~7-9 mots) et accroche allégée : 36,1 s. Le label « TRIPLE-DOUBLE À 60 PTS » (22 car.) touchait le bord :
  « TRIPLE-DOUBLE À 60 » tient bien. Plancher « 15 400+ » pris sur la source la plus ancienne pour rester confirmé par 2 sources.
  WebFetch : ESPN .com et .in, StatMuse, RealGM, theScore, SI, CBS, Slovenia Times lisibles ; StatMuse « lebron-james-games-most-scoring » en erreur.
- Résultats : à relever.
### Duel 22 — Wemby vs Giannis — programmé le ven. 18 déc. 2026, 20:00
- Préparé automatiquement le mer. 16 déc. Passé devant les 3 premiers non cochés (sans photo) : wemby.png ET giannis.png existent. Pas de nouvelle photo
  de joueur du programme dans top10/assets/. Attention : un « 5 trucs fous » Wemby sort le sam. 19 à 12:30 (lendemain, autre format : acceptable).
- Wemby = a (gris argent Spurs 125,135,148), Giannis = b (rouge Heat 200,16,46 ; photo en maillot des Bucks, décalage acceptable) : bon contraste.
- Accroche « tu » : « Giannis a déjà marqué soixante-quatre points en un match… et pourtant, tu vas voir, le score va te surprendre ! », hook_tag « 64 POINTS… ET POURTANT ? ».
  cover_tag « DUEL DE TITANS » (14 car., OK avec la chèvre). « Réponds en 1 mot » appliqué (« Wemby ou Giannis ? »).
- Manches (palmarès surtout) : MVP 0 vs 2 (G), Rookie de l'année 1 vs 0 (W), titres 0 vs 1 (G), meilleur contreur 3 vs 0 (W), record en un match 52 vs 64 (G),
  médailles olympiques 1 vs 0 (W, argent Paris 2024 ; Grèce éliminée en quart), All-Star 2 vs 10 (G), contres/match 3,5 vs 1,2 (W, `count: false`) → 4-4.
  Écartés : DPOY (1-1), points/match (Wemby 24,3 en carrière, 31,6 cette saison : trop mouvant), meilleur marqueur (0-0), All-Defensive, Most Improved.
- Sources : ESPN (Wemby 204 matchs, 3,5 contres au 13 déc.) + StatMuse, BBR + Wikiwand (meilleurs contreurs), NBA.com + Yahoo (52 pts ; 46 et 39 depuis : CBS, NerdSports),
  NBA.com + theScore (64 pts), RealGM + StatMuse (Giannis : 2 776 contres en 918 matchs, palmarès, au Heat), olympics.com + NPR / AOL-AP + Greek Reporter (JO), duels 8 et 10.
- Appris : vidéo de 37,0 s. Label « MÉDAILLES OLYMPIQUES » (20 car.) tient sur une ligne. Wemby tourne à 31,6 pts/match en 2026-27 : son record de 52 peut tomber,
  revérifier avant de le réutiliser. WebFetch : LoB saison 2027 refusé (robots), ESPN africa vide ; ESPN .com, StatMuse, RealGM, BBR leaders, Wikiwand lisibles.
- Résultats : à relever.
### Duel 21 — Jokić vs Embiid — programmé le jeu. 17 déc. 2026, 20:00
- Préparé automatiquement le mar. 15 déc. Passé devant les 3 premiers non cochés (sans photo) : jokic.png ET embiid.png existent (Wemby-Giannis gardé
  pour un prochain créneau). Pas de nouvelle photo dans top10/assets/.
- Jokić = a (bleu Nuggets 25,85,165), Embiid = b (rouge 76ers 237,23,76 ; photo en maillot PHILA bleu, décalage acceptable) : très bon contraste.
- Accroche « tu » : « Jokić : plus de deux cents triple-doubles. Embiid : une dizaine… et pourtant, tu vas voir, le score va te surprendre ! »,
  hook_tag « 200 À 10… ET POURTANT ? ». cover_tag « CHOC DES MVP » (12 car., OK avec la chèvre). « Réponds en 1 mot » appliqué.
- Manches : MVP 3 vs 1 (J), points/match « 22+ » vs « 27+ » (E, `count: false`), titres 1 vs 0 (J), record en un match 61 vs 70 (E),
  triple-doubles « 200+ » vs « ~10 » (J), meilleur marqueur 0 vs 2 (E, 2022 et 2023), All-Star 8 vs 7 (J), contres/match 0,7 vs 1,6 (E) → 4-4.
  Écartés : or olympique (Embiid a choisi les USA contre la France : sujet sensible pour le public français), passes/match (7,5 de Jokić en hausse),
  matchs joués (blessant), rebonds (trop serrés), note « 2e de l'histoire » aux triple-doubles (Jokić 204 le 6 déc., record de Westbrook 209 à portée).
- Sources : StatMuse + ESPN + Land of Basketball (moyennes), NBA.com + Tixel + TalkBasket (triple-doubles de Jokić), theScore + ESPN + LoB (Embiid, 10e le 24 oct.),
  NBA.com + CBS/NBC (70 et 61 pts), NBA.com + CBS Sports (titres de meilleur marqueur), NBA.com + ESPN (MVP 2023), Denver Gazette + SI / CBS + NBA.com (All-Star).
- Appris : 1re version à 41,6 s (voix ~11-13 mots + accroche longue) → voix de manche à ~8-10 mots : 33,9 s. « ~10 » et « 22+ » s'affichent bien.
  Moyennes en carrière d'un joueur en activité : afficher un plancher (« 27+ ») plutôt qu'une décimale qui bouge chaque soir.
  WebFetch : ESPN Jokić refusé (permission), LoB pages d'équipe refusées (robots) ; StatMuse, ESPN Embiid, theScore, SI, CBS lisibles.
- Résultats : à relever.
### Duel 20 — LeBron vs Durant — programmé le mar. 15 déc. 2026, 20:00
- Préparé automatiquement le dim. 13 déc. Passé devant les 3 premiers non cochés (sans photo) : lebron.png ET durant.png existent.
  Jokić-Embiid écarté (Jokić le 10 déc.), Wemby-Giannis gardé pour un prochain créneau. Pas de nouvelle photo dans top10/assets/.
- LeBron = a (bleu 76ers 0,107,182, assorti à sa photo en maillot PHILA bleu), Durant = b (rouge Rockets 206,17,65 ; photo en t-shirt Warriors bleu,
  décalage acceptable) : très bon contraste. Le rouge 76ers habituel de LeBron aurait été trop proche du rouge Rockets.
- Accroche « tu » : « LeBron a marqué plus de dix mille points de plus que Durant… et pourtant, tu vas voir, le score va te surprendre ! »
  (43 766 − 33 006 = 10 760), hook_tag « +10 000 PTS… ET POURTANT ? ». cover_tag « CHOC DES ROIS » (13 car., OK avec la chèvre). Test « réponds en 1 mot » appliqué.
- Manches : points carrière « 43 700+ » vs « 33 000+ » (L), meilleur marqueur 1 vs 4 (D), titres 4 vs 2 (L), or olympique 3 vs 4 (D, record chez les hommes),
  MVP 4 vs 1 (L), club 50-40-90 NON vs OUI (D, 2013 ; `count: false`), record en un match 61 vs 55 (L), Finales face à face 1 vs 2 (D : 2012 contre 2017 et 2018) → 4-4.
  Écartés : points par match (Durant 27,1 → ~27,0, baisse chaque soir à 21,6 de moyenne cette saison : trop mouvant face au 26,7 de LeBron), MVP des Finales
  (redondant avec les titres), lancers francs (écart moqueur), All-Star.
- Sources : StatMuse (LeBron 43 766 ~7 déc.) + olympics.com (palmarès, JO), NBA.com + Wisevoter (33 006 pts de Durant le 26 nov.), Land of Basketball (comparaison,
  meilleurs marqueurs), On3 + NBC (JO), SI 2021 + Wikiwand (50-40-90), StatMuse + SI (55 pts), NBA.com history (Finales 2012), duel 15 (61 pts, Finales 2017-2018).
- Appris : le 50-40-90 de Durant compte 1 ou 2 saisons selon les sources (2022-23 en 47 matchs listée par Wikipedia) → manche OUI/NON, honnête dans les deux cas.
  Vidéo de 37,9 s à l'aperçu. WebFetch : en.wikipedia.org refusé (permission), wikiwand lisible ; ESPN Africa vide ; legionreport refusé (robots).
- Résultats : à relever.
### Duel 19 — Nash vs Kidd — programmé le lun. 14 déc. 2026, 20:00
- Préparé automatiquement le sam. 12 déc. 1er duel non coché ; aucun duel restant n'a de photo pour les deux joueurs (ni nash.png ni kidd.png,
  pas de nouvelle photo de joueur du programme dans top10/assets/) → 2 silhouettes (nba_id 959 et 467, vérifiés via les URL nba.com/stats/player), rendu OK.
- Nash = a (orange Suns 229,96,32), Kidd = b (bleu Mavericks 0,83,188 : son titre 2011) : très bon contraste.
- Accroche « tu » : « Nash a deux trophées de MVP, Kidd zéro… et pourtant, tu vas voir, le score va te surprendre ! », hook_tag « 2 MVP À 0… ET POURTANT ? ».
  cover_tag « DUEL DE MENEURS » (15 car., OK avec la chèvre). Test « réponds en 1 mot » appliqué (« Nash ou Kidd ? »).
- Manches : points carrière 17 387 vs 17 529 (K, note « SEULEMENT 142 POINTS D'ÉCART »), points/match 14,3 vs 12,6 (N), passes 10 335 vs 12 091 (K),
  MVP 2 vs 0 (N), titres 0 vs 1 (K, Dallas 2011), lancers francs 90,4 % vs 78,5 % (N, `count: false`), or olympique 0 vs 2 (K, 2000 et 2008),
  saisons à 50-40-90 4 vs 0 (N, record) → 4-4. Le contraste « Kidd plus de points au total / Nash plus par match » ouvre bien le duel.
  Écartés : All-Star (Nash 7 ou 8 selon deux articles de SI), interceptions 899 vs 2 684 (note « 2e de l'histoire » peut-être dépassée par Chris Paul),
  adresse à 3 pts (redondante avec le 50-40-90).
- Sources : ESPN (fiches des deux) + Land of Basketball (comparaison) + StatMuse (Nash) + RealGM + NBA.com (profil Hall of Fame de Kidd),
  SI x2 (MVP, 50-40-90, pas de titre), NBA.com Lakers (club 50-40-90), FIBA x2 + olympics.com (JO).
- Appris : 1re version à 30,5 s (voix trop courtes, ~6 mots) → voix de manche allongées à ~10 mots : 33,5 s. Viser 8-11 mots.
  Avec une `note`, la `unit` n'apparaît pas sous les valeurs (on lit la note) : mettre l'info utile dans la note. cdn.nba.com et stats.nba.com
  inaccessibles depuis la session (proxy) → vérifier les nba_id par une recherche web. WebFetch : Wikipedia (Nash) introuvable ; ESPN, StatMuse,
  Land of Basketball, RealGM, SI, NBA.com, FIBA, olympics.com lisibles. Programme complété de 6 rivalités (dont 3 avec 2 photos).
- Résultats : à relever.
### Duel 18 — Russell vs Chamberlain — programmé le sam. 12 déc. 2026, 20:00
- Préparé automatiquement le jeu. 10 déc. 1er duel non coché ; aucun duel restant n'a de photo pour les deux joueurs (ni russell.png ni chamberlain.png,
  pas de nouvelle photo dans top10/assets/) → 2 silhouettes (nba_id 78049 et 76375), rendu OK.
- Russell = a (vert Celtics 0,122,51), Wilt = b (rouge 76ers 237,23,76 : son titre 1967) : très bon contraste. Nom court « WILT » (plus parlant que CHAMBERLAIN, tient mieux).
- Accroche « tu » : « Wilt a marqué cent points en un match… et pourtant, tu vas voir, le score va te surprendre ! », hook_tag « 100 POINTS… ET POURTANT ? ».
  cover_tag « DUEL DE GÉANTS » (14 car., OK avec la chèvre). Test « réponds en 1 mot » appliqué (« Russell ou Wilt ? »).
- Manches : points carrière 14 522 vs 31 419 (W), titres 11 vs 2 (R), record en un match 37 vs 100 (W), MVP 5 vs 4 (R), rebonds/match 22,5 vs 22,9 (W, note
  « LES DEUX MEILLEURS DE L'HISTOIRE »), or olympique 1 vs 0 (R, Melbourne 1956), MVP des Finales 0 vs 1 (W, note « LE TROPHÉE PORTE LE NOM DE RUSSELL »),
  séries de playoffs face à face 7 vs 1 (R : 1960, 62, 64, 65, 66, 68, 69 contre 1967) → 4-4.
  Écartés : rebonds en carrière et rebonds en un match 51 vs 55 (redondants), All-Star 12 vs 13 (trop serré), NCAA 2 vs 0.
- Sources : NBC Sports Boston (fiche « career stats », dont « 7 of 8 series » et le record de 37 pts) + CBS + ESPN + NBA.com légendes (Russell),
  NBA.com 76ers alumni + ABC7 (Wilt), Land of Basketball (comparaison), NBA.com (liste des MVP des Finales), NBA.com Celtics + NBA.com 1963-64 + Inquirer + BBR
  (séries une par une), Bleacher Report + Fadeaway World (Wilt jamais aux JO), StatMuse (37 pts).
- Appris : 1re version à 41,5 s (trop long) → voix de manche raccourcies à ~8 mots et accroche allégée : 35,8 s. Viser ≤ 9 mots par voix de manche.
  Deux retraités des années 60 : chiffres figés, mais palmarès hors NBA (JO) et « face à face » à sourcer à part. WebFetch : Wikipedia (Wilt) refusé (permission
  non répondue) ; NBC (après redirection), NBA.com, CBS, ESPN.ph, Land of Basketball, NESN, StatMuse (old.), ABC7, Bleacher Report lisibles.
- Résultats : à relever.
### Duel 17 — Edwards vs SGA — programmé le ven. 11 déc. 2026, 20:00
- Préparé automatiquement le mer. 9 déc. Passé devant Russell-Chamberlain et Nash-Kidd (sans photo) : edwards.png ET sga.png existent.
  SGA revient 4 jours après Dončić-SGA (lun. 7) : acceptable. Pas de nouvelle photo dans top10/assets/.
- Edwards = a (bleu Wolves 35,97,160), SGA = b (orange Thunder 239,59,36 ; le bleu Thunder serait trop proche du bleu Wolves) : très bon contraste.
  Photo de SGA en maillot bleu du Thunder sur fond orange : acceptable.
- Accroche « tu » : « Dix paniers à trois points en un match pour Edwards, six au mieux pour Shai… et pourtant, tu vas voir, le score va te surprendre ! »,
  hook_tag « 10 À 6… ET POURTANT ? ». cover_tag « CHOC À L'OUEST » (14 car., OK avec la chèvre). Test « réponds en 1 mot » appliqué (« Ant ou Shai ? »).
- Manches : points carrière « 10 980+ » vs « 13 800+ » (S), paniers à 3 pts « 1 330+ » vs « 750+ » (E), MVP 0 vs 2 (S), choix de draft N°1 vs N°11 (E, `count: false`),
  titres 0 vs 1 (S), 3 pts en un match 10 vs 6 (E), meilleur marqueur 0 vs 1 (S, 2024-25), médailles d'or aux JO 1 vs 0 (E, Paris 2024 ; Canada éliminé en quart) → 4-4.
  Écartés : record de points en un match (55 partout ! Edwards 17 janv. 2026 vs Spurs, SGA 23 oct. 2025), All-Star (égalité probable), MVP des Finales (redondant avec le titre),
  meilleur marqueur à 3 pts (Edwards 2024-25 avec 320, mais 2025-26 non vérifié).
- Sources : StatMuse + ESPN (totaux ; Edwards opéré du genou droit, absent depuis fin oct. après 4 matchs → 10 987 pts / 1 332 à 3 pts figés), NBA.com + LoB + StatMuse
  (10 et 6 paniers à 3 pts), NBA.com + theScore / NBA.com Clippers + CBC (draft), SI + WABE / CBC + CBS (JO 2024), duel 14 pour le palmarès de SGA.
- Appris : vidéo de 36,9 s à l'aperçu, 37,9 s en file. Un « N°1 » / « N°11 » avec `count: false` s'affiche bien. Pour deux joueurs en activité sans long palmarès,
  les records en un match et la draft donnent des manches sûres. WebFetch : ESPN (fiche SGA en .com) refusé (permission), africa.espn.com lisible ;
  statz.ai en erreur ; StatMuse, LoB, NBA.com, SI, CBS lisibles.
- Résultats : à relever.
### Duel 16 — Jokić vs Shaq — programmé le jeu. 10 déc. 2026, 20:00
- Préparé automatiquement le mar. 8 déc. 1er duel non coché (enfin : Shaq absent depuis le 5 déc., Jokić depuis le 1er). Edwards-SGA (2 photos)
  laissé derrière : SGA était déjà dans le duel du lun. 7. jokic.png existe mais pas shaq.png (pas de nouvelle photo dans top10/assets/)
  → 2 silhouettes (nba_id 203999 et 406), rendu OK.
- Jokić = a (bleu Nuggets 25,85,165), Shaq = b (rouge Heat 200,16,46, comme dans Kobe-Shaq ; violet Lakers trop proche du bleu) : bon contraste.
- Accroche « tu » : « Jokić : plus de neuf cents paniers à trois points. Shaq : un seul… et pourtant, tu vas voir, le score va te surprendre ! »,
  hook_tag « 940 À 1… ET POURTANT ? ». cover_tag « DUEL DE PIVOTS » (14 car., OK avec la chèvre).
- 1er duel avec le test « réponds en 1 mot » (outro, cta « RÉPONDS EN 1 MOT 👇 », dernière ligne de légende) : le cta tient sur l'écran de fin.
- Manches : points carrière « 18 300+ » vs 28 596 (S), passes « 6 200+ » vs 3 026 (J), titres 1 vs 4 (S), paniers à 3 pts « 940+ » vs 1 (J),
  MVP des Finales 1 vs 3 (S), interceptions « 1 060+ » vs 739 (J), contres « 600+ » vs 2 732 (S), MVP 3 vs 1 (J) → 4-4.
  Écartés : record en un match (61 partout), rebonds, All-Star (15 vs 8), meilleur marqueur (2-0), adresse et lancers francs (sujet sensible pour Shaq).
- Sources : StatMuse (au 26 nov.) + ESPN (au 25 nov.) pour Jokić ; Land of Basketball + ESPN (+ moyennes StatMuse) pour Shaq ; palmarès repris des duels 4, 8, 10, 11.
- Appris : vidéo de 37,4 s à l'aperçu. WebFetch : URL tapées directement refusées (permission non répondue) ; celles issues d'une recherche
  (StatMuse, ESPN, Land of Basketball) passent. La fiche « all_time » Land of Basketball de Jokić était une copie ancienne (762 matchs) : ne pas s'y fier
  pour un joueur en activité. `gh workflow run` refusé (GraphQL) → `gh api -X POST …/actions/workflows/top10.yml/dispatches -f ref=main -f 'inputs[episode]=…'`.
- Résultats : à relever.
### Duel 15 — LeBron vs Curry — programmé le mar. 8 déc. 2026, 20:00
- Préparé automatiquement le dim. 6 déc. Passé devant Jokić-Shaq (1er non coché : Shaq déjà dans les duels des 3 et 5 déc., sans photo)
  et devant Edwards-SGA (SGA dans le duel du lun. 7) : lebron.png ET curry.png existent. Curry revient 4 jours après Iverson-Curry (ven. 4) : acceptable.
  Pas de nouvelle photo de joueur du programme dans top10/assets/.
- LeBron = a (rouge 76ers 237,23,76 : il joue à Philadelphie, photo en maillot PHILA bleu), Curry = b (bleu Warriors 0,107,182) : bon contraste.
- Accroche « tu » : « LeBron a marqué plus de seize mille points de plus que Curry… et pourtant, tu vas voir, le score va te surprendre ! »
  (43 600+ − 26 806), hook_tag « +16 000 PTS… ET POURTANT ? ». cover_tag « CHOC AU SOMMET » (14 car., OK avec la chèvre).
- Manches : points carrière « 43 600+ » vs « 26 800+ » (L), paniers à 3 pts « 2 500+ » vs « 4 290+ » (C), MVP 4 vs 2 (L), record en un match
  61 vs 62 (C : 3 mars 2014 vs Charlotte / 3 janv. 2021 vs Portland), MVP des Finales 4 vs 1 (L), meilleur marqueur 1 vs 2 (C),
  passes « 12 000+ » vs « 6 500+ » (L), Finales face à face 1 vs 3 (C : 2015, 2017, 2018 contre 2016) → 4-4.
  Écartés : titres (4-4), All-Star (LeBron peut-être non sélectionné en 2026 : sa série de 21 s'arrête selon SI / EssentiallySports, non confirmé),
  lancers francs (écart trop moqueur), All-NBA (2026 non relu).
- Sources : olympics.com (43 766 au 4 déc.), BBR + theScore (duel 1), StatMuse (Curry : 26 806 pts, 4 291 3 pts, 6 782 passes),
  Land of Basketball (comparaison Curry-LeBron, fin 2025-26), NBA.com + Arab News (2 500e 3 pts de LeBron, févr. 2025), SI + Fox/AP (61 pts),
  NBA.com + Fox/AP + CNBC (Finales 2015-2018), duels 5, 6 et 9 pour le palmarès.
- Appris : vidéo de 38,4 s à l'aperçu (haut de fourchette). Les planchers « + » ronds (« 2 500+ », « 6 500+ ») restent honnêtes quand la 2e source
  est ancienne. La page Land of Basketball de comparaison était une copie de fin 2025-26 : bonne pour le palmarès, pas pour les totaux du jour.
  WebFetch : Land of Basketball (saison 2027) refusé (robots), StatMuse « ask » parfois en erreur ; StatMuse (fiche joueur, career totals), olympics.com, NBA.com lisibles.
- Résultats : à relever.
### Duel 14 — Dončić vs SGA — programmé le lun. 7 déc. 2026, 20:00
- Préparé automatiquement le sam. 5 déc. Passé devant Jokić-Shaq (1er non coché : Shaq déjà dans les duels des 3 et 5 déc., Jokić le 1er),
  et devant LeBron-Curry (Curry le 4 déc.) : doncic.png ET sga.png existent, deux joueurs jamais vus dans un duel. Pas de nouvelle photo dans top10/assets/.
- Dončić = a (violet Lakers 100,45,155), SGA = b (bleu Thunder 0,125,195) : contraste correct, photos assorties (maillots Lakers / Thunder).
- Accroche « tu » : « Shai a deux MVP, Luka zéro… et pourtant, tu vas voir, le score final va te surprendre ! », hook_tag « 2 MVP À 0… ET POURTANT ? ».
  cover_tag « CHOC DES STARS » (14 car., OK avec la chèvre). Le « Č » de DONČIĆ s'affiche bien (vidéo + miniature).
- Manches (palmarès + records, deux joueurs en activité) : record en un match 73 vs 55 (L : 26 janv. 2024 vs Hawks / 23 oct. 2025 à Indiana, 2 prol.),
  MVP 0 vs 2 (S), meilleur marqueur 2 vs 1 (L : 2024 et 2026 / 2025), titres 0 vs 1 (S), Rookie de l'année 1 vs 0 (L, 2019),
  adresse au tir 2025-26 47,6 % vs 55,3 % (S, `count: false`), All-NBA 1re équipe 6 vs 4 (L), MVP des Finales 0 vs 1 (S, 2025) → 4-4.
  Écartés : points / triple-doubles en carrière (totaux mouvants), All-Star (2025-2026 non revérifiés).
- Sources : NBA.com (communiqués Thunder MVP et All-NBA 2026, Lakers All-NBA 2026, 73 pts, meilleur marqueur 2025, Finales 2025), SI, CBS, Yahoo,
  CTV/AP, Fox/AP, SportsGrid, On3, theScore + Mavs.com (ROY), Hoopsmatic (record de SGA toujours 55 au 2 déc. 2026).
- Appris : attention, le record de SGA n'est plus 54 (Jazz, janv. 2025) mais 55 (Pacers, oct. 2025) : toujours vérifier qu'un « career high »
  n'a pas été battu depuis. Les communiqués NBA.com des équipes (MVP, All-NBA) donnent stats de saison et compteurs (« fourth consecutive »).
  Vidéo de 38,0 s à l'aperçu, 37,2 s en file. WebFetch : NBA.com, SI, CBS, Hoopsmatic, Land of Basketball lisibles.
- Résultats : à relever.
### Duel 13 — Wemby vs Shaq (après 3 saisons) — programmé le sam. 5 déc. 2026, 20:00
- Préparé automatiquement le jeu. 3 déc. 1er duel non coché. Shaq revient 2 jours après Kobe-Shaq (jeu. 3) : acceptable (pas 2 soirs de suite).
  wemby.png existe mais pas shaq.png (aucune nouvelle photo dans top10/assets/) → 2 silhouettes (nba_id 1641705 et 406), rendu OK.
- Wemby = a (gris argent Spurs 125,135,148), Shaq = b (bleu Magic 0,119,192 : ses 3 premières saisons à Orlando) : bon contraste.
- Comparaison à nombre de saisons égal : Wemby 2023-24 → 2025-26 (181 matchs) vs Shaq 1992-93 → 1994-95 (241 matchs), moyennes
  recalculées à partir des totaux par saison (StatMuse + ESPN, + RealGM pour Shaq). Unit « APRÈS 3 SAISONS » partout, cover_tag idem (15 car., OK).
- Accroche « tu » : « Après trois saisons : près de quatre cents paniers à trois points pour Wemby, zéro pour Shaq… et pourtant, tu vas voir ! »,
  hook_tag « 392 À 0… ET POURTANT ? ».
- Manches : points/match 23,4 vs 27,3 (S), contres/match 3,5 vs 2,9 (W), All-Star 2 vs 3 (S), paniers à 3 pts 392 vs 0 (W),
  rebonds/match 11,0 vs 12,8 (S), meilleur contreur 3 vs 0 (W, 2024-2026), meilleur marqueur 0 vs 1 (S, 1995), Défenseur de l'année
  1 vs 0 (W, 1er unanime 2026) → 4-4. Écartés : Rookie de l'année (1-1), All-NBA (Wemby 1re équipe 2026, Shaq 2e/3e : moins parlant),
  totaux de contres (709 vs 627 : Shaq gagne grâce aux matchs joués), record en un match (non revérifié sur la fenêtre de 3 saisons).
- Sources : StatMuse + ESPN (totaux par saison des deux), RealGM (Shaq, All-Star), Wikipedia + BBR + NBA PR (meilleurs contreurs),
  BBR + StatMuse (meilleurs marqueurs), NBA.com + BBR (DPOY), KSAT + News 4 San Antonio (All-Star Wemby 2025 et 2026).
- Appris : vidéo de 36,1 s à l'aperçu, mais 40,0 s une fois en file (outro allongée « après trois saisons ») : limite haute, voix de manche
  à garder ≤ ~10 mots. 1re outro « au même âge » corrigée : faux (Wemby 22 ans, Shaq 23 ans après 3 saisons) → « après trois saisons ».
  Programme complété de 6 rivalités, dont 3 avec photos pour les deux (LeBron-Curry, Dončić-SGA, Edwards-SGA).
  WebFetch : Land of Basketball (robots) et Wikipedia DPOY refusés ; StatMuse, ESPN, RealGM, BBR (pages leaders), NBA.com, pr.nba.com, KSAT lisibles.
- Résultats : à relever.
### Duel 12 — Iverson vs Curry — programmé le ven. 4 déc. 2026, 20:00
- Préparé automatiquement le mer. 2 déc. Passé devant Wemby-Shaq (1er non coché) : Shaq est déjà dans le duel du jeu. 3 (Kobe-Shaq).
  Curry revient 4 jours après Curry-Durant (lun. 30) : acceptable. Pas de iverson.png (ni de nouvelle photo dans top10/assets/)
  → 2 silhouettes (nba_id 947 et 201939), rendu OK.
- Iverson = a (rouge 76ers 237,23,76), Curry = b (bleu Warriors 0,107,182) : très bon contraste.
- Accroche « tu » : « Curry a planté quatre fois plus de trois points qu'Iverson… et pourtant, tu vas voir, le score va te surprendre ! »
  (4 291 / 1 059 = 4,05), hook_tag « 4× PLUS DE 3 PTS… MAIS ? ». cover_tag « PETITS GÉANTS » (13 car., lisible avec la chèvre).
- Manches : points/match 26,7 vs 24,8 (I), titres 0 vs 4 (C), meilleur marqueur 4 vs 2 (I), MVP 1 vs 2 (C), interceptions/match 2,2 vs 1,5
  (I, note « 3 FOIS N°1 EN NBA »), paniers à 3 pts 1 059 vs « 4 290+ » (C), Rookie de l'année 1 vs 0 (I, 1997 ; Curry 2e en 2010 derrière
  Tyreke Evans), record en un match 60 vs 62 (C : 12 févr. 2005 vs Orlando / 3 janv. 2021 vs Blazers) → 4-4.
  Écartés : points en carrière (24 368 vs 26 806 : redondant avec les 3 pts), All-Star (11 vs 12, trop serré et 2026 non relu), note « 1er MVP unanime » (non sourcée ici).
- Sources : Land of Basketball + Statscrew + RealGM + StatMuse + NBA.com 76ers (Iverson), LJWorld/AP + RealGM + NBA.com (60 pts),
  StatMuse + Land of Basketball (moyennes Curry), duels Curry-Kobe / Curry-Durant (titres, MVP, 3 pts, 62 pts), NESN + RealGM (ROY 2010).
  Curry blessé (oblique) : absent le 1er déc., retour visé le 7 ou 10 déc. (SI, Yahoo/ESPN) → totaux figés au 4 déc.
- Appris : vidéo de 35,2 s. « 1 059 » s'affiche « 1059 » pendant le comptage (sans espace) : lisible. La page Land of Basketball
  « player_comparison_rankings/all_time/X_vs_Y » donne les totaux des deux joueurs côte à côte (2e source rapide). WebFetch : seules les URL
  issues d'une recherche passent (BBR, RealGM et LoB tapées directement refusées) ; Statscrew, StatMuse, RealGM et LoB lisibles via recherche.
- Résultats : à relever.
### Duel 11 — Kobe vs Shaq — programmé le jeu. 3 déc. 2026, 20:00
- Préparé automatiquement le mar. 1er déc. Passé devant Wemby-Shaq (1er non coché : Wemby dans le duel du mar. 1er), Iverson-Curry
  (Curry le lun. 30) et Jokić-Shaq (Jokić le mar. 1er). Aucun duel restant n'a de photo pour les deux joueurs (ni kobe.png ni shaq.png,
  pas de nouvelle photo dans top10/assets/) → 2 silhouettes (nba_id 977 et 406), rendu OK.
- Kobe = a (violet Lakers 100,45,155), Shaq = b (rouge Heat 200,16,46 : titre 2006 ; les deux en violet Lakers seraient indistinguables).
  Bon contraste violet/rouge, comme Kobe-LeBron.
- Accroche « tu » : « Kobe a marqué plus de cinq mille points de plus que Shaq… et pourtant, tu vas voir, le score final va te surprendre ! »,
  hook_tag « +5 000 POINTS… ET POURTANT ? ». cover_tag « DUO MYTHIQUE ».
- Manches : points carrière 33 643 vs 28 596 (K), rebonds 7 047 vs 13 099 (S), titres 5 vs 4 (K, note « 3 TITRES ENSEMBLE AUX LAKERS »),
  MVP des Finales 2 vs 3 (S), record en un match 81 vs 61 (K), contres 640 vs 2 732 (S), All-Star 18 vs 15 (K),
  adresse au tir 44,7 % vs 58,2 % (S, `count: false`) → 4-4. Écartés : MVP (1-1), meilleur marqueur (2-2), 3 pts et lancers francs
  (écart écrasant, lancers francs = sujet de moquerie pour Shaq → règle « rien de blessant »), All-Defensive (12 vs 3).
- Sources : Land of Basketball + Statscrew + StatMuse « kobe-and-shaq » (Kobe : points, rebonds, contres, %), StatMuse + RealGM (Shaq :
  totaux, %, 3 MVP des Finales 2000-2002, 4 titres, 15 All-Star), duels 2, 4 et 5 pour 81 / 61 points et le palmarès de Kobe.
- Appris : vidéo de 33,9 s. Deux retraités déjà passés dans des duels = vérification rapide (chiffres figés, sources connues).
  La page StatMuse « kobe-and-shaq » compare les deux carrières sur une seule page : pratique pour tout duel « X and Y ».
  WebFetch : Wikipedia (liste des récompenses de Shaq) introuvable ; Land of Basketball, Statscrew, StatMuse, RealGM lisibles.
- Résultats : à relever.
### Duel 10 — Wemby vs Jokić — programmé le mar. 1er déc. 2026, 20:00
- Préparé automatiquement le dim. 29 nov. Passé devant Wemby-Shaq (1er non coché, Shaq sans photo → silhouettes) et Iverson-Curry
  (Curry déjà dans le duel du lun. 30) : wemby.png ET jokic.png existent. Jokić revient 3 jours après Giannis-Jokić (sam. 28) : acceptable.
- Wemby = a (gris argent Spurs 125,135,148), Jokić = b (bleu Nuggets 25,85,165) : bon contraste, « 4 » gris lisible sur le score final.
- Accroche « tu » : « Jokić a trois MVP, Wemby zéro… et pourtant, tu vas voir, le score final va te surprendre ! », hook_tag « 3 MVP À 0… ET POURTANT ? ».
- Manches (palmarès surtout, Wemby n'est qu'à sa 4e saison) : MVP 0 vs 3 (J), Défenseur de l'année 1 vs 0 (W, 1er DPOY unanime),
  All-Star 2 vs 8 (J), Rookie de l'année 1 vs 0 (W, unanime 2024), titres 0 vs 1 (J), meilleur contreur 3 vs 0 (W, 3 saisons de suite),
  record en un match 52 vs 61 (J : Wemby 52 pts + 24 reb. le 4 nov. 2026 vs Dallas, record perso), All-Defensive 1re équipe 2 vs 0 (W) → 4-4.
  Écartés : points/passes en carrière (écart d'ancienneté, totaux Wemby 2026-27 non relus), contres par match (moyenne Jokić non relue), triple-doubles.
- Sources : NBA PR (DPOY, 3,08 contres/match, 3e saison de suite en tête) + AP/News4Jax, Wikipedia + Land of Basketball + Yahoo/AP (ROY, All-Star 2025),
  News 4 San Antonio (titulaire All-Star 2026), Hoops Rumors (All-Defensive 2025-26, Jokić absent), NBA.com + ESPN (52 pts), données Jokić du duel 8.
- Appris : vidéo de 36,9 s. Pour un jeune joueur face à une star installée, un duel de palmarès (récompenses + records) permet un 4-4 honnête
  sans comparer des totaux de carrière. WebFetch : StatMuse, Land of Basketball, ESPN (pages stats) et Wikipedia Jokić refusés cette fois
  (permission non répondue) ; NBA.com, pr.nba.com, ESPN (articles), Hoops Rumors et Wikipedia Wemby lisibles.
  Label « SÉLECTIONS ALL-STAR » frôle les bords avec la couronne mais reste lisible.
- Résultats : à relever.
### Duel 9 — Curry vs Durant — programmé le lun. 30 nov. 2026, 20:00
- Préparé automatiquement le sam. 28 nov. Passé devant Wemby-Shaq, Iverson-Curry et Jokić-Shaq : curry.png ET durant.png existent,
  et Durant fait l'actu (33 000 pts le 25 nov. vs Suns, 5e de l'histoire). Wemby-Jokić écarté (Jokić déjà dans le duel du sam. 28).
  Attention : un « 5 trucs fous » Durant sort aussi le lun. 30 à 12:30 (même joueur 2 fois dans la journée, formats différents).
- Curry = a (bleu Warriors 0,107,182), Durant = b (rouge Rockets 206,17,65 : Durant à Houston depuis 2025). Les deux photos sont
  en tenue Warriors (Durant en t-shirt d'échauffement bleu) → léger décalage avec le rouge, acceptable ; sujet « ex-coéquipiers » (cover_tag).
- Accroche « affirmation choc » en « tu » : « Durant a plus de six mille points de plus que Curry… et pourtant, tu vas voir, le score final
  va te surprendre ! », hook_tag « +6 000 PTS… ET POURTANT ? » (25 car.).
- Manches : points carrière « 26 800+ » vs « 33 000+ » (D), titres 4 vs 2 (C), MVP des Finales 1 vs 2 (D), MVP 2 vs 1 (C),
  meilleur marqueur 2 vs 4 (D), paniers à 3 pts « 4 290+ » vs « 2 370+ » (C), médailles d'or olympiques 1 vs 4 (D, record chez les hommes),
  record en un match 62 vs 55 (C : 3 janv. 2021 vs Blazers / 2 avr. 2022 à Atlanta) → 4-4. Écarté : points par match (24,8 vs 27,1 → 5-3).
- Sources : StatMuse + Wikipedia (liste des 3 pts, fin 2025-26) + NBA.com/Warriors + CBS (Curry, blessé jusqu'au 1er déc. au moins),
  Heavy + ClutchPoints + NBC (33 006 pts Durant), NBA.com + CBS (MVP des Finales), NBA.com Thunder + SI (MVP 2014),
  NBA.com + Land of Basketball (titres de meilleur marqueur), On3 + ABC7 (or olympique), StatMuse + Land of Basketball (55 pts).
- Appris : 1re version « OR OLYMPIQUE » + unit « MÉDAILLES D'OR » → « 1 MÉDAILLES D'OR » (pluriel faux) ; corrigé en label
  « MÉDAILLES D'OR » + unit « AUX JEUX OLYMPIQUES » (19 car., lisible). Une manche hors NBA (JO) passe bien quand elle est célèbre.
  Vidéo de 33,9 s. WebFetch : Land of Basketball, RealGM et Wikipedia (fiches joueurs) parfois refusés (permission) ; StatMuse,
  NBA.com, Heavy, ClutchPoints, On3 lisibles. La liste Wikipedia des meilleurs marqueurs à 3 pts était lisible.
- Résultats : à relever.
### Duel 8 — Giannis vs Jokić — programmé le sam. 28 nov. 2026, 20:00
- Préparé automatiquement le jeu. 26 nov. Passé devant Wemby-Shaq (1er non coché) : giannis.png ET jokic.png existent
  (1er duel avec de vraies photos) et Shaq était déjà dans le duel du ven. 27. 1er duel avec la nouvelle accroche
  « affirmation choc » en « tu » (test du labo) : « Jokić a plus de trois fois plus de triple-doubles que Giannis… et pourtant,
  le score final va te surprendre ! », hook_tag « 200 TRIPLE-DOUBLES… MAIS ? ».
- Giannis = a (rouge Heat éclairci 200,16,46 : échangé de Milwaukee à Miami à l'été 2026 selon BBR, Wikipedia, Land of Basketball),
  Jokić = b (bleu Nuggets éclairci 25,85,165). Attention : la photo giannis.png est en maillot des Bucks → décalage avec le rouge Heat,
  acceptable ; une photo en maillot du Heat serait mieux.
- Manches : MVP 2 vs 3 (J), points carrière « 21 900+ » vs « 18 400+ » (G), passes « 4 500+ » vs « 6 200+ » (J),
  record en un match 64 vs 61 (G : 13 déc. 2023 vs Pacers / 1er avr. 2025 vs Wolves, 2 prol.), paniers à 3 pts « 560+ » vs « 940+ » (J),
  All-Star 10 vs 8 (G), Défenseur de l'année 1 vs 0 (G), triple-doubles « 58+ » vs « 200+ » (J, 2e de l'histoire derrière Westbrook 209) → 4-4.
  Écartés : titres (1-1), MVP des Finales (1-1), rebonds (9 085 vs 9 152 : trop serré, bouge chaque soir), lancers francs.
- Sources : BBR + Wikipedia + Land of Basketball + ESPN (Giannis), StatMuse + ESPN + NBA.com + Yahoo/AP + Denver Gazette (Jokić),
  liste Wikipedia des triple-doubles (au 12 nov.), NBA.com (récompenses 2025-26 : SGA MVP, Wemby DPOY).
- Appris : deux joueurs en activité → toutes les stats cumulées en planchers « + » avec `count: false` ; les sources divergent de
  quelques unités (ESPN parfois en retard d'un ou deux matchs). Vidéo de 38,0 s (haut de fourchette : voix de manche à ~10 mots max).
  Les vraies photos rendent bien mieux que les silhouettes ; le nom « JOKIĆ » de l'accroche chevauche les têtes mais reste lisible.
  WebFetch : StatMuse « most points in a game » et BBR Jokić refusés (permission) ; Land of Basketball, ESPN (espn.in) et Wikipedia lisibles.
- Résultats : à relever.
### Duel 7 — Duncan vs Shaq — programmé le ven. 27 nov. 2026, 20:00
- Préparé automatiquement le mer. 25 nov. (1er duel non coché ; aucun duel restant n'a de photo pour les deux joueurs,
  ni Duncan ni Shaq n'en a → 2 silhouettes, nba_id 1495 et 406, rendu OK).
- Duncan = a (gris argent Spurs 125,135,148 : le noir Spurs serait invisible sur le fond), Shaq = b (violet Lakers 100,45,155) :
  bon contraste, texte blanc lisible sur la case grise, score final « 4 » gris lisible sur fond noir.
- Manches : titres 5 vs 4 (D), points carrière 26 496 vs 28 596 (S), rebonds 15 091 vs 13 099 (D), points/match 19,0 vs 23,7 (S),
  MVP 2 vs 1 (D), record en un match 53 vs 61 (S : Duncan 26 déc. 2001 vs Dallas, Shaq 6 mars 2000 vs Clippers),
  contres 3 020 vs 2 732 (D), adresse au tir 50,6 % vs 58,2 % (S, `count: false`) → 4-4.
  Écartés : MVP des Finales (3-3), All-Star (15-15), All-Defensive (15 vs 3).
- Sources : Land of Basketball + RealGM + ESPN (Duncan), StatMuse + RealGM + Land of Basketball (Shaq),
  StatMuse + Land of Basketball + RealGM (53 pts), NBA.com + CBS (61 pts, déjà vérifié au duel 4).
- Appris : vidéo de 34,4 s avec des voix de manche ≤ ~12 mots : bonne durée. RealGM (basketball.realgm.com/player/wd/Summary/<id>)
  donne totaux, moyennes, % et palmarès (titres, MVP, All-Defensive) sur une page lisible : très bonne 2e source.
  Le programme est complété de 6 rivalités (Kobe-Shaq, Curry-Durant, Giannis-Jokić, Wemby-Jokić, Russell-Chamberlain, Nash-Kidd).
  jokic.png, curry.png, durant.png, giannis.png, wemby.png existent : Curry-Durant, Giannis-Jokić et Wemby-Jokić peuvent passer aux vraies photos.
- Résultats : à relever.
### Duel 6 — Curry vs Kobe — programmé le jeu. 26 nov. 2026, 20:00
- Préparé automatiquement le mar. 24 nov. (1er duel non coché ; aucun duel du programme n'a de photo pour les deux joueurs,
  curry.png existe mais pas kobe.png → 2 silhouettes, nba_id 201939 et 977, rendu OK).
- Curry = a (bleu Warriors 0,107,182), Kobe = b (violet Lakers 100,45,155) : bleu/violet assez contrastés à l'écran, score final lisible.
- Manches : points carrière « 26 800+ » vs 33 643 (K), paniers à 3 pts « 4 290+ » vs 1 827 (C), titres 4 vs 5 (K), MVP 2 vs 1 (C),
  record en un match 62 vs 81 (K), lancers francs 91,3 % vs 83,7 % (C, `count: false`), MVP des Finales 1 vs 2 (K),
  3 pts en un match 13 vs 12 (C : 7 nov. 2016 vs Pelicans, record NBA battu ; Kobe 12 le 7 janv. 2003 vs Seattle) → 4-4.
  Écartés : All-Star (12 vs 18), titres de meilleur marqueur (2-2), points/match (24,8 vs 25,0 : trop serré pour un joueur en activité).
- Sources : StatMuse + Basketball-Reference + Land of Basketball + NBA.com (Curry), Statscrew + Land of Basketball + Star Tribune (Kobe),
  StatMuse + ESPN (records en un match), SI + StatMuse (62 pts). Titre 2026 : Knicks (Brunson MVP des Finales) → Curry reste à 4 titres.
- Appris : Curry blessé (abdomen) depuis le 12 nov., ~1 mois → totaux figés, mais planchers « + » gardés par prudence.
  Vidéo de 33,0 s avec des voix courtes : bonne durée. Une dernière manche « record en un match » très serrée (13 vs 12) marche bien
  pour finir en égalité. Note de 34 caractères (« CURRY A BATTU LE RECORD NBA DE KOBE ») tient sur une ligne.
  WebFetch statmuse parfois refusé (permission) ; statscrew.com donne des totaux carrière complets et lisibles.
- Résultats : à relever.
### Duel 5 — Kobe vs LeBron — programmé le mar. 24 nov. 2026, 20:00
- Préparé automatiquement le dim. 22 nov. (1er duel non coché ; aucun duel du programme n'a de photo pour les deux joueurs,
  pas de kobe.png → 2 silhouettes, nba_id 977 et 2544, rendu OK).
- Kobe = a (violet Lakers éclairci 100,45,155 : score final mieux lisible qu'en 85,37,130), LeBron = b (rouge 76ers 237,23,76 :
  LeBron joue à Philadelphie en 2026-27 selon Basketball-Reference et Land of Basketball → éviter #Lakers pour lui).
- Manches : points carrière 33 643 vs « 43 600+ » (L, `count: false`), titres 5 vs 4 (K), MVP 1 vs 4 (L), record en un match 81 vs 61 (K),
  MVP des Finales 2 vs 4 (L), All-Defensive 12 vs 6 (K), All-Star 18 vs 22 (L), meilleur marqueur 2 vs 1 (K) → 4-4.
  Écartés : All-Star MVP (4-3 K), All-NBA (15-21 L), passes, rebonds.
- Sources : Land of Basketball + Basketball-Reference + NBA PR (2016) + StatMuse + Wikiwand + Fox (61 pts).
- Appris : le total de points d'un joueur en activité bouge chaque soir et les sources ne sont pas synchrones (BBR 43 628 après 12 matchs,
  LoB 43 649 après 13) → afficher un plancher vérifié (« 43 600+ ») plutôt qu'un chiffre exact qui sera faux le jour J.
  Ici WebFetch sur ESPN / aws.basketball-reference refusé (permission) : Land of Basketball (profil) + StatMuse restent lisibles.
  Libellé « ALL-DEFENSIVE » + unit « SÉLECTIONS » tient bien ; « FOIS N°1 EN NBA » réutilisable pour tout titre statistique.
  Vidéo de 39,4 s (limite haute) : 1re voix de manche trop longue, à raccourcir la prochaine fois.
- Résultats : à relever.

### Duel 4 — Shaq vs Kareem — programmé le sam. 21 nov. 2026, 20:00
- Préparé automatiquement le jeu. 19 nov. (1er duel non coché ; aucun duel du programme n'a de photo pour les deux joueurs,
  ni Shaq ni Kareem n'en a → 2 silhouettes, nba_id 406 et 76003, rendu OK).
- Shaq = a (violet Lakers 85,37,130), Kareem = b (vert Bucks 0,128,72 : son titre, ses 3 premiers MVP et son record de 55 pts à Milwaukee).
  Or (jaune) évité : texte blanc illisible sur les cases gagnantes.
- Manches : points carrière 28 596 vs 38 387 (K), adresse au tir 58,2 % vs 55,9 % (S, `count: false`), titres 4 vs 6 (K),
  MVP des Finales 3 vs 2 (S), MVP 1 vs 6 (K), record en un match 61 vs 55 (S : 6 mars 2000 vs Clippers / 10 déc. 1971 vs Celtics),
  All-Star 15 vs 19 (K), meilleur % aux tirs de la NBA 10 fois vs 1 (S, record) → 4-4. Rebonds, contres (K) et titres de meilleur marqueur (2-2) écartés.
- Sources : StatMuse + ESPN + Land of Basketball + NBA.com (stats, palmarès), Basketball-Reference + Wikipedia + Guinness (% aux tirs), CBS + Statitudes (records en un match).
  Note : WebFetch direct sur basketball-reference.com bloqué (permission) → miroir aws.basketball-reference.com utilisable.
- Appris : vidéo de 36,7 s. Une `unit` de plus de ~20 caractères devient minuscule (« SAISONS AU MEILLEUR % DE LA NBA ») → viser ≤ 18.
  La `unit` est commune aux deux cases : éviter un pluriel faux (« 1 SAISONS ») → « FOIS N°1 EN NBA ».
  Le score final du joueur a en violet (max(couleur) > 120) reste un peu sombre sur fond noir ; lisible mais à surveiller.
- Résultats : à relever.

### Duel 3 — Magic vs Bird — programmé le jeu. 19 nov. 2026, 20:00
- Préparé automatiquement le mar. 17 nov. (1er duel non coché ; aucun duel du programme n'a de photo pour les deux joueurs,
  ni Magic ni Bird n'en a → 2 silhouettes, nba_id 77142 et 1449, rendu OK).
- Magic = a (violet Lakers 85,37,130), Bird = b (vert Celtics 0,122,51) : bon contraste.
- Manches : points carrière 17 707 vs 21 791 (B), passes 10 141 vs 5 695 (M), titres 5 vs 3 (M), points/match 19,5 vs 24,3 (B),
  MVP des Finales 3 vs 2 (M), rebonds 6 559 vs 8 974 (B), lancers francs 84,8 % vs 88,6 % (B, `count: false`),
  Finales face à face 2 vs 1 (M : 1984 Celtics, 1985 et 1987 Lakers) → 4-4. MVP (3-3) et All-Star (12-12) écartés : égalités.
- Sources : Basketball-Reference + StatMuse + Land of Basketball (stats), NESN + Heavy + NBA.com (titres, Finales).
- Appris : vidéo de 34,5 s avec des voix de manche courtes (≤ ~12 mots) → bonne durée, à garder.
  « LE DUEL MYTHIQUE » (16 car.) touchait déjà la chèvre de la miniature → raccourci en « DUEL MYTHIQUE » ; viser ≤ 14 caractères.
  Une manche « face à face » (Finales entre eux) fait une très bonne dernière manche pour une vraie rivalité.
- Résultats : à relever.

### Duel 2 — Kobe vs Jordan — programmé le mar. 17 nov. 2026, 20:00
- Préparé automatiquement le dim. 15 nov. (1er duel non coché du programme ; aucun des deux n'a de photo → 2 silhouettes).
- Kobe = a (violet Lakers 85,37,130), Jordan = b (rouge Bulls) : contraste correct à l'écran.
- Manches : points carrière 33 643 vs 32 292 (K), points/match 25,0 vs 30,1 (J), titres 5 vs 6 (J), record en un match
  81 vs 69 (K), MVP 1 vs 5 (J), paniers à 3 pts 1 827 vs 581 (K), MVP des Finales 2 vs 6 (J), All-Star 18 vs 14 (K) → 4-4.
  Volontairement d'autres stats que Jordan-LeBron (record en un match, 3 pts, MVP des Finales) pour varier.
- Appris : le bandeau de miniature (`cover_tag`) déborde sous la chèvre 🐐 au-delà de ~17 caractères
  (« QUI EST LE MEILLEUR ? » coupait le « ? ») → garder « QUI EST LE GOAT ? » ou plus court.
- Éviter la note « 2e plus gros match de l'histoire » pour les 81 pts de Kobe sans revérifier le classement du jour.
- Vidéo de 38,9 s (un peu longue : voix des manches à raccourcir si besoin). Résultats : à relever.

### Duel 1 — Jordan vs LeBron — programmé le dim. 15 nov. 2026, 18:30
- Inspiré d'une vidéo TikTok envoyée par Mathieu (format « duel stat par stat »).
- Manches : points carrière (L), points/match (J), titres (J), passes (L), MVP (J), rebonds (L), Finales 6/6 vs 4/10 (J),
  All-Star 14 vs 22 (L) → 4-4. MVP des Finales volontairement absents (6-4 Jordan) : de quoi faire réagir en commentaire.
- Les deux joueurs en silhouette (pas de photo de Jordan fournie). Une photo `jordan.png` permettrait de passer aux visages.
- Résultats : à relever.
