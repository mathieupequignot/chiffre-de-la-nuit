# Format « L'ACTION QUI A TOUT CHANGÉ » — mode d'emploi et carnet

Lu (et mis à jour) à chaque épisode. Une action mythique de l'histoire de la NBA, racontée comme un thriller et
reconstituée sur un terrain 3D stylisé : pions aux couleurs des équipes, caméra qui bouge, voix « Mathieu NBA »,
gros titre en deux lignes, sous-titres mot à mot, nappe sonore maison. Validé par Mathieu le 27 nov. 2026
(« plus propre que les autres » → contenu principal).

## Rythme
**3 épisodes par semaine : DIMANCHE 12:30, MERCREDI 20:00 et JEUDI 12:30** (heure de Paris) — les créneaux libres de
la semaine (pas de « 5 trucs » le dimanche et le jeudi, pas de duel le mercredi). Décidé le 27 nov. 2026.
Préparés 2 jours avant par la tâche programmée : le vendredi (→ dim.), le lundi (→ mer.), le mardi (→ jeu.).
Créneau visé = le prochain dim./mer./jeu. à au moins 2 jours ; s'il a déjà une entrée `action_*` dans
publish/queue.json ce jour-là, prendre le créneau libre suivant (jamais deux épisodes le même jour), à l'heure de ce
jour (12:30 le dimanche et le jeudi, 20:00 le mercredi).
Exception : épisode 1 (Ray Allen) publié le ven. 27 nov. 2026 à 18:00 (exercice du jour décalé à 19:00).

## La recette (v2 — 27 nov. 2026)
- **40 à 50 s**, ~120 à 150 mots de voix, 10 à 13 scènes de 2 à 5 s (une relance toutes les 4–5 s).
- **Structure** : accroche (temps qui reste / situation désespérée, dès la 1re seconde) → contexte (date, enjeu,
  score) → montée (ce qui se passe, action par action) → relance « Et là… regarde bien X » (le joueur clé s'allume,
  les autres s'estompent) → le geste décisif au ralenti (bandes noires, battements de cœur) → l'explosion (flash,
  « DEDANS ! », foule) → « pas un hasard » / anecdote (replay vu de haut avec étapes numérotées) → conséquence
  (titre, record…) → **question de débat oui/non** (« Le plus grand tir de l'histoire des finales : oui ou non ? »).
- **Titre en deux lignes à chaque scène** : petite ligne blanche (contexte) + grande ligne colorée (3 mots max,
  ~22 caractères max). Jaune = suspense, rouge = danger/échec, vert = réussite, blanc = neutre.
- **Score + chrono** en haut ; n'afficher un chrono QUE s'il est vérifié par les sources (sinon `clock` absent).
- Mention « RECONSTITUTION SIMPLIFIÉE » pendant l'action (champ `chip`), « REPLAY · RECONSTITUTION » sur le replay.
- Miniature : 2 lignes (« LE TIR QUI A » / « TOUT CHANGÉ ») + bandeau rouge court (année + chiffre clé), image du
  geste décisif (champ `cover`).

## Règles absolues
1. **Chaque fait de la voix et des titres est vérifié par au moins 2 sources fiables** (NBA.com, ESPN, AP, SI,
   The Athletic, L'Équipe, Basketball-Reference, Andscape, theScore…), listées dans le JSON (`sources`). Dans le
   doute (deux sources qui se contredisent sur une seconde ou un score), on enlève le détail ou on reste général.
2. Les positions des joueurs sont une **reconstitution simplifiée** : fidèles au déroulé raconté (qui passe à qui,
   d'où part le tir), sans prétendre à la précision au pied près. Ne pas nommer un joueur dont le rôle n'est pas
   vérifié (les autres pions restent sans nom ni numéro).
3. Aucune image de match, aucune photo, aucun logo d'équipe ou de la NBA, aucune musique protégée (sons générés).
4. Rien de blessant envers un joueur ou une équipe (l'humour et la dramaturgie visent la situation).
5. Au plus 1 ou 2 améliorations par épisode, notées dans le carnet.

## Fabriquer un épisode
1. Écrire `action/episodes/<slug>.json` (schéma ci-dessous ; partir de `ray_allen_2013.json`).
2. Test local rapide (sans voix) : `python -m action.main --episode action/episodes/<slug>.json --out /tmp/x
   --frames "k:CUE:0.5,…"` → images + `cover.jpg` ; vérifier cadrages, pions visibles, ballon, titres.
3. Aperçu avec voix : workflow « Prototype « L'action qui a tout changé » » (action.yml) avec `episode=…` (sans
   queue_at) → docs/proto/<file>.mp4 + .jpg ; vérifier une quinzaine d'images ; puis `git rm -r docs/proto`.
4. Programmation : relancer action.yml avec `episode=…` et `queue_at=AAAA-MM-JJ HH:MM` (12:30 ou 20:00 selon le jour) → mise en file
   SANS rien envoyer sur Discord (décision du 30 nov. 2026) ; à l'heure prévue, publish/run.py envoie le message « à poster
   sur TikTok » et publie Instagram + YouTube + Facebook. Vérifier publish/queue.json.

## Schéma JSON
Repère du terrain (en pieds) : panier en (0, 5.25), cercle à 3,05 m (z = 10) ; ligne de fond y = 0 ; x de −25
(gauche) à +25 (droite) vu depuis le milieu de terrain ; milieu de terrain y = 47 ; ligne à 3 points : coins à
x = ±22 (jusqu'à y = 14), arc de rayon 23,75 ; raquette x ∈ [−8, 8], y ∈ [0, 19] ; lancer franc y = 19.
- `file` (clé de publication, commence par `action_`), `title`, `teams` {A, B : `code`, `color` [R,G,B], `num`
  (couleur des numéros), `shorts` optionnel}. A = équipe à gauche du score, couleur de la raquette par défaut.
- `floor_text` (inscription au sol, ex. « FINALE NBA 2013 »), `rope_scene` / `empty_scene` (optionnels : scène où
  les cordes jaunes apparaissent / où les tribunes se vident, et qui restent ensuite).
- `players` : {id : {`team`, `num`, `label` (étiquette jaune, seulement pour les joueurs nommés), `pos` [x, y],
  `height` optionnel = taille du pion en pieds, défaut 6,6 (ex. 7,2 pour un pivot de 2,18 m)}}.
- `scenes` (dans l'ordre) : `cue`, `small`, `big`, `color`, `voice` (balises [excited], [surprised] avec parcimonie),
  `score` [A, B], `clock`, `clock_run` [s début, s fin, p0, p1] (chrono qui défile pendant la scène), `cam` (nom de plan ou {"from": plan, "to": plan} ; plan = nom ou [[pos], [cible], focale]),
  `moves` {id : {`to` [x,y], `p` [début, fin] en fraction de scène, `from` optionnel}}, `jumps` {id : [p0, p1, hauteur]},
  `arms` {id : [p0, p1]} (bras levés ; une hauteur de `jumps` NÉGATIVE avec p1 > 1 fait « tomber » un pion : il s'enfonce et y reste jusqu'à la fin de la scène), `celebrate` [ids], `ball` (liste d'opérations, voir ci-dessous), `labels`
  (true / false / [ids]), `focus` [ids] (les autres s'estompent), `glow` [ids], `chip`, `slowmo`, `cut`, `shake`,
  `flash`, `swish`, `confetti`, `rim_shake` [p0, p1], `paths` [{`pts`, `color`, `p`}], `steps` [[p, "1 · REBOND",
  [x,y,z]]], `sfx` [["clang", p] | ["heartbeat"] | ["swish", p] | ["roar", p] | ["chord", p]].
- Ballon : `{"do": "dribble"|"hold"|"pass"|"arc"|"shot"|"through"|"at", "p": [début, fin], …}` — `who`, `h`
  (hauteur de main), `from`/`to` (id de joueur, "rim" ou [x,y,z]), `apex`, `result` ("make"/"miss"), `at`.
  `"rimbounce"` : rebonds sur le cercle, `hops` [hauteurs en pieds, une par rebond, ex. [2.4, 1.6, 1, 0.5]] ; le
  ballon arrive au 1er contact (arrière du cercle, [0.25, 4.63, 10.45]) puis alterne arrière/avant et finit au
  centre (enchaîner `through` à la scène suivante). Contacts à p ≈ 0, .34, .62, .84 de l'opération pour 4 rebonds
  (caler `sfx` « clang » et `steps` 1, 2, 3, 4 dessus). `paint` [R,G,B] optionnel = couleur de la raquette ; `center` [R,G,B] optionnel = rond central rempli (le « logo », sans logo).
- Plans de caméra prêts : wide, wide_close, wide_left, wide_right, high_left, high_right, top, top_left, top_right,
  paint, rim, wing_left, wing_right, corner_left, corner_right, side_left, side_right, top_key, celebrate.
- `cover` {`scene`, `p`, `lines` [2 lignes], `band`}, `caption`, `yt_title`, `hashtags`, `source_names`, `sources` (URLs).

## Programme des actions (une coche = épisode fait)
Critère : action ultra-connue, avec un vrai suspense et un geste lisible en reconstitution. Priorité au public FR.
- [x] Ray Allen, tir dans le coin, finale 2013 match 6 (Heat–Spurs) — ven. 27 nov. 2026
- [x] Michael Jordan, « The Last Shot », finale 1998 match 6 (interception sur Malone puis tir sur Russell) — mer. 2 déc. 2026
- [x] LeBron James, le contre sur Iguodala, finale 2016 match 7 — jeu. 3 déc. 2026
- [x] Kyrie Irving, le 3 points sur Curry, finale 2016 match 7 — dim. 6 déc. 2026
- [x] Kawhi Leonard, le tir au buzzer qui rebondit 4 fois, demi-finale de conférence 2019 match 7 (Sixers) — mer. 9 déc. 2026
- [x] Damian Lillard, le tir de loin au buzzer contre OKC, 1er tour 2019 match 5 — jeu. 10 déc. 2026
- [x] Vince Carter, le dunk par-dessus Frédéric Weis, JO de Sydney 2000 (France !) — dim. 13 déc. 2026
- [x] Derek Fisher, le tir à 0,4 seconde, demi-finale de conférence 2004 (Spurs) — mer. 16 déc. 2026
- [x] Reggie Miller, 8 points en 9 secondes au Madison Square Garden, 1995 — jeu. 17 déc. 2026
- [x] Michael Jordan, « The Shot » sur Craig Ehlo, 1989 — dim. 20 déc. 2026
- [ ] Robert Horry, le 3 points au buzzer contre Sacramento, finale de conférence 2002 match 4 — **épisode prêt
  (action/episodes/horry_2002.json), NON programmé** : quota ElevenLabs épuisé le 21 déc. (voir carnet)
- [ ] Tracy McGrady, 13 points en 33 secondes contre les Spurs, 2004
- [ ] Larry Bird, l'interception contre les Pistons, finale de conférence 1987 match 5
- [ ] Magic Johnson, le « junior sky hook », finale 1987 match 4
- [ ] Stephen Curry, le tir de très loin en prolongation à OKC, 2016
- [ ] Giannis Antetokounmpo, le contre sur Ayton, finale 2021 match 4
Quand il reste moins de 5 actions non cochées, en ajouter (moments très connus, toutes époques).

## Carnet (un bloc par épisode, le plus récent en haut)
### Épisode 11 — Robert Horry 2002 (le 3 points au buzzer contre Sacramento) — PRÊT, NON PROGRAMMÉ (créneau visé : mer. 23 déc. puis jeu. 24 déc. 2026, 12:30)
- **Toujours bloqué (22 déc.)** : nouvel essai de l'aperçu action.yml (run 51036173629) → ElevenLabs « quota_exceeded »
  (10 crédits restants sur 33 007, 353 nécessaires) ; même erreur ce matin pour le chiffre de la nuit et l'exercice.
  Rien de programmé pour le jeu. 24 déc. ; pas de nouvel épisode préparé (Horry reste le prochain, prêt à tourner dès
  que le quota est rechargé). Mathieu prévenu par notification.
- Résultats (Instagram, relevé du 22 déc.) : Jordan 1989 = **28 likes, 0 commentaire** à J+2 (inchangé) ; Fisher 2004 =
  49/2 ; Reggie Miller 1995 = 4/0. À côté : « 5 trucs fous » Doncic 2 = **62/7** (record de commentaires du format),
  Wemby 3 = 25/2 ; duels Wemby–Giannis 78/6, Luka–LeBron 41/1, SGA–Jokic 25/1 ; chiffre de la nuit 27–49 ; drills 0–38.
  Les questions « Réponds en 1 mot : X ou Y ? » (duels, 5 trucs) font commenter, les « action » non : piste pour la
  suite, une question de débat en « X ou Y » nominatif plutôt qu'en oui/non.
- **Blocage (21 déc.)** : l'aperçu avec voix (action.yml) a échoué — ElevenLabs « quota_exceeded » (10 crédits restants,
  353 nécessaires). Rien n'a été programmé. À faire une fois le quota rechargé : action.yml avec
  `episode=action/episodes/horry_2002.json` (aperçu, vérifier durée 38–52 s, puis `git rm -r docs/proto`), puis avec
  `queue_at` sur le prochain créneau libre ; cocher alors la ligne du programme.
- Faits : 26 mai 2002, match 4 de la finale de l'Ouest à Los Angeles (Lakers Nation, NBA.com Lakers « on this day », AP
  « Sunday ») ; Sacramento mène 2-1, une défaite = 1-3 (AP via LJWorld/News On 6, Lakers Nation, Yahoo/Sporting News) ;
  Lakers menés de 24 points (AP, NBA.com, Wikipedia Horry) ; 99-97 pour les Kings après un lancer franc sur deux de
  Divac (AP, NBA.com, Yahoo, Wikipedia, SLAM) ; Kobe attaque face à Christie et rate (AP, NBA.com, Grantland, SLAM) ; Shaq
  rate la reprise (AP, NBA.com, Grantland, Wikipedia, SLAM) ; Divac tape le ballon loin du panier (AP, NBA.com, SLAM,
  Wikipedia « in an attempt to run out the clock », Yahoo « to stop a put-back ») ; Horry seul derrière la ligne, face
  au panier (NBA.com « top of the key », AP « straightaway », SLAM « dead-center », Yahoo « open just beyond ») ; Webber
  se jette sur lui (NBA.com « sprinted », Lakers Nation « over the reach of Webber ») ; 3 points au buzzer, 100-99
  (toutes) ; 2-2 ; les Lakers gagnent le match 7 en prolongation à Sacramento (Grantland, NBA.com saison 2001-02, SLAM)
  puis balaient les Nets 4-0 (NBA.com saison 2001-02 + SLAM) : 3e titre de suite (NBA.com Lakers « three-peat », SLAM,
  Lakers Nation) ; Horry, 7 titres NBA (Wikipedia + Fox Sports) ; Divac parle de chance (AP « Just a lucky shot » +
  SLAM « dismissed the shot as pure luck »).
  Écartés : chrono exact (11,8 s AP/Wikipedia/Yahoo, 11,3 s SLAM, 11 s NBA.com) → voix « onze secondes », pas de
  `clock` avant le 0:00.0 du buzzer ; tir de Kobe contré ou simplement raté (Grantland vs NBA.com/SLAM) → « raté » ;
  remise en jeu de Shaq pour Horry puis Kobe (SLAM seul) ; « I wanted the three all the way » (AP seul) ; citation de
  Webber « pas de la chance » (SLAM seul) ; 61 victoires des Kings (Grantland seul) ; surnom « Big Shot Bob/Rob »
  (graphies différentes) ; numéros (8, 34, 5, 21, 4 : légende Lakers Nation + notoriété) ; couleurs (Lakers en or à
  domicile, Kings en violet — non vérifiés noir sur blanc).
- Mise en scène : quatre « gestes » au même panier sans `cut` (Kobe → Shaq → tape de Divac → Horry) ; le ballon reste
  en l'air de scène en scène (tape de Divac, rebond au sol pendant « Et là… regarde bien Robert Horry », réception) ;
  tir filmé de profil depuis la droite (Horry à gauche, Webber entre lui et le cercle), arc abaissé (`apex` 3) pour ne
  pas passer sous le score ; raquette bleue (`paint`) pour détacher l'or et le violet. Replay vu de haut, 4 étapes
  (KOBE : RATÉ / SHAQ : RATÉ / DIVAC TAPE / HORRY). Miniature à mi-saut, ballon au-dessus de Horry et Webber.
- Amélioration testée : question de débat appuyée sur la citation du perdant (« Divac a parlé d'un tir chanceux. Il
  avait raison : oui ou non ? ») — même mécanique nominative que Fisher (2 commentaires) ; et un enjeu « 2-1 / 1-3 »
  posé dès la 2e scène.
- Voix : 151 mots (13 scènes) — durée réelle inconnue tant que l'aperçu n'a pas tourné.
- Résultats (Instagram, relevé du 21 déc.) : Jordan 1989 = **28 likes, 0 commentaire** en un jour (dim. 12:30) ;
  Fisher 2004 = 49/2 ; Reggie Miller 1995 = 4/0 ; Vince Carter 2000 = 41/1. À côté : duels Wemby–Giannis **77/6** et
  Luka–LeBron 40/1, Jokic–Embiid 25/2 ; « 5 trucs fous » 24–34 ; chiffre de la nuit 19–48 ; drills 0–37. Les duels
  reprennent la tête et restent les seuls à faire commenter ; les « action » oscillent (Fisher 49, Jordan 28 à J+1).
  Vues toujours indisponibles (permission insights refusée).
### Épisode 10 — Michael Jordan 1989 (« The Shot » sur Craig Ehlo) — programmé le dim. 20 déc. 2026, 12:30
- Faits : 7 mai 1989, match 5 décisif (série au meilleur des 5, 2-2) à Richfield, près de Cleveland (Wikipedia, NBA.com
  Bulls, NBA.com top moments) ; Cleveland 57 victoires, Chicago 47 (Wikipedia + NBA.com) ; Cavs 6-0 contre les Bulls en
  saison (Wikipedia, SI, CBS, NBA.com Bulls) ; Jordan avait prédit une victoire en 4 matchs (SI, CBS, NBA.com Bulls) ;
  à 6 s, tir de Jordan par-dessus Larry Nance → Bulls +1, 99-98 (CBS, SI, NBA.com Bulls « 6 seconds ») → `clock` 0:06 ;
  Ehlo remet en jeu à Nance, récupère le ballon et marque → 100-99 Cleveland (Wikipedia, NBA.com Bulls, CBS, SI) ;
  temps mort des Bulls, 3 s → `clock` 0:03 (Wikipedia, SI, NBA.com Bulls) ; remise en jeu de Brad Sellers (Wikipedia,
  CBS, SI) ; Jordan pris à deux par Ehlo et Nance (Wikipedia + CBS) ; il se débarrasse de Nance, attrape, dribble vers
  la ligne des lancers francs (Wikipedia, NBA.com « dribbled toward the key », SI « a couple of feet behind the free
  throw line ») ; Ehlo saute, Jordan reste en l'air jusqu'à ce qu'il redescende (NBA.com top moments + CBS) ; 101-100 à
  la sirène (Wikipedia, SI, NBA.com Bulls « at the final buzzer », titre ESPN « beats the buzzer ») ; 44 points (Wikipedia,
  SI, NBA.com Bulls) ; 24 points d'Ehlo (CBS + SI) ; début de l'ascension, six titres en huit saisons (NBA.com Bulls,
  NBA.com top moments, Wikipedia « beginning of the ascent »).
  Écartés : distance du tir (15 pieds NBA.com Bulls, 18 pieds SI) ; nombre de dribbles (2, SI seul) ; « double-clutch »
  et ballon qui tape l'arrière du cercle (SI seul) ; côté exact de la remise en jeu (SI « près du milieu de terrain »,
  côté non trouvé → reconstitution) ; Harper qui voulait défendre sur Jordan (CBS seul) ; 50 points de Jordan au match 4
  et lancer franc raté (une source chacun) ; chute d'Ehlo et poing levé (non retenus) ; numéros d'Ehlo/Nance/Sellers et
  couleurs exactes (Bulls en rouge, Cavs en blanc à domicile — non vérifiés noir sur blanc ; seul le 23 de Jordan affiché).
- Mise en scène : trois actions au même panier comme Fisher 2004 — `cut` sur le tir de Jordan à 6 s, `cut` sur le un-deux
  d'Ehlo (Cavs à l'attaque, reconstitution), `cut` retour sur la remise en jeu de Sellers (près du milieu de terrain,
  côté droit). Tir filmé de profil depuis la droite (Jordan à gauche, Ehlo entre lui et le cercle, cercle à droite) ;
  Nance, Cartwright et Daugherty écartés du champ sur les plans serrés (ils masquaient l'image). Miniature à mi-saut, Ehlo
  qui redescend. Raquette orange (`paint`) pour les pions rouges et blancs.
- Amélioration testée : le chrono défile sur deux scènes à la suite (`clock_run` 3,0 → 1,4 puis 1,4 → 0,0 : réception puis
  tir), pour faire sentir les 3 secondes qui fondent, sans toucher au moteur ; et un enjeu posé dès la 3e scène (la
  promesse « en 4 matchs ») pour relancer avant l'action.
- Durée : 41,4 s (152 mots).
- Résultats (Instagram, relevé du 18 déc.) : Fisher 2004 = **48 likes, 2 commentaires** (mer. 20:00, 2 jours) — à égalité
  avec le meilleur post de la semaine (duel LeBron–Durant 48/1) et 2 commentaires grâce à la question nominative ;
  Reggie Miller 1995 = **4/0** après un jour (jeu. 12:30) — le plus faible des « action » (moment moins connu en France ?) ;
  Vince Carter 2000 = 41/1. À côté : « 5 trucs fous » Towns 34/1, Mitchell 39/0 ; duels Jokic–Embiid 23/2 ; chiffre de la
  nuit 0–39 ; drills 0–43. Piste : rester sur les moments ultra-connus (Jordan, finales) et la question nominative. Vues
  toujours indisponibles (permission insights refusée).
### Épisode 9 — Reggie Miller 1995 (8 points en 9 secondes) — programmé le jeu. 17 déc. 2026, 12:30
- Faits : 7 mai 1995, match 1 de demi-finale de conférence Est au Madison Square Garden (Wikipedia, NBA.com/Pacers) ;
  Indiana mené 105-99 à 18,7 s → `clock` 0:18.7 (Wikipedia, NBA.com, SI, CBS ; AP « 18 seconds ») ; remise en jeu de Mark
  Jackson pour Miller (Wikipedia + NBA.com) ; 3 points par-dessus John Starks (Wikipedia « over a trailing Starks » + CBS
  « three over Starks ») → 102-105 (CBS + calcul) ; remise en jeu d'Anthony Mason (NBA.com, SI « errant inbounds pass »,
  CBS), Greg Anthony tombe (NBA.com « Anthony fell », Wikipedia « slipped »), Miller intercepte (toutes) ; il recule
  derrière la ligne et égalise 105-105 (Wikipedia, NBA.com, SI, AP) ; Starks rate ses deux lancers francs (toutes) ;
  Ewing prend le rebond offensif et rate (Wikipedia, NBA.com, AP) ; Miller récupère, subit la faute et met ses deux
  lancers à 7,5 s → `clock` 0:07.5 (AP, NBA.com, SI ; Wikipedia donne 7 et 7,5) ; 107-105 (toutes) ; 1994 : les Knicks
  avaient éliminé Indiana en finale de conférence (NBA.com 1994 + CBS + Wikipedia) ; Indiana gagne la série au match 7 à
  New York, 97-95 (Wikipedia + NBA.com + CBS « Game 7 by two points »).
  Écartés : qui fait la faute sur Miller (Starks pour NBA.com, Mason pour CBS) → « il subit la faute » ; chrono des deux
  3 points (16,4 s CBS / 16 s AP ; 13,2 s NBA.com / « just over 13 » CBS) — pas affichés ; Miller qui attrape « sur l'aile
  gauche » et « se retourne » (NBA.com seul) ; plus de temps mort pour les Knicks (NBA.com seul) ; Sam Mitchell qui croit
  Indiana encore mené (NBA.com seul) ; « Choke artists » dans le couloir (AP seul) ; geste de l'étranglement devant
  Spike Lee en 1994 (Wikipedia + CBS, coupé pour rester à 150 mots) ; 31 points de Miller, 34 de Smits (coupés) ;
  numéros et couleurs exactes (Indiana en bleu marine, Knicks en blanc à domicile — non vérifiés ; pions sans numéro).
- Mise en scène : quatre actions enchaînées au même panier — 3 points sur l'aile gauche après la remise en jeu de
  Jackson (depuis la ligne de touche), remise en jeu des Knicks sous le panier (Anthony « tombe », Miller intercepte),
  recul derrière la ligne au ralenti, puis `cut` sur les lancers de Starks + raté d'Ewing (joués au même panier :
  reconstitution) et `cut` sur les lancers de Miller. Raquette orange (`paint`) pour que les pions bleu marine se
  détachent. Replay vu de haut avec 4 étapes (3 PTS / INTERCEPTION / 3 PTS / 2 LANCERS) : les deux tirs à 3 points
  placés à deux endroits distincts de l'aile gauche pour que les étiquettes ne se chevauchent pas. Miniature au lâcher
  du 2e tir (« L'ACTION QUI A / TOUT CHANGÉ », bandeau « 1995 · 8 POINTS EN 9 SECONDES »).
- Amélioration testée : une « chute » sans toucher au moteur — `jumps` à hauteur négative (Greg Anthony qui tombe),
  documentée dans le schéma. Question de débat élargie (« le plus grand money time de l'histoire ») : on revient à une
  question ouverte au plus grand nombre, en complément des questions nominatives (Lillard, Fisher).
- Durée : 41,9 s (152 mots).
- Résultats (Instagram, relevé du 15 déc.) : Vince Carter 2000 = **40 likes, 1 commentaire** en deux jours (dim. 12:30),
  toujours le post le plus aimé de la semaine ; à côté : chiffre de la nuit Wemby 38/0 et Mitchell 30/1, « 5 trucs fous »
  Brunson 19/0, duels Russell–Wilt 17/2 et Nash–Kidd 16/1, drills 0–6. Fisher 2004 pas encore publié (mer. 16 déc.).
  Les « action » restent en tête du compte, mais les commentaires restent rares (0–1). Vues toujours indisponibles
  (permission insights refusée).
### Épisode 8 — Derek Fisher 2004 (le tir à 0,4 seconde) — programmé le mer. 16 déc. 2026, 20:00
- Faits : 13 mai 2004, match 5 de demi-finale de conférence Ouest à San Antonio, série 2-2 (Wikipedia, Bleacher Report,
  AP via Deseret News) ; Spurs champions en titre (AP + Wikipedia) ; Lakers menaient de 16 points, les Spurs reviennent
  (AP « down 16 », Basketball-Reference : plus gros écart 61-45) ; panier de Kobe → 72-71 à 11,9 s (AP + B-Ref) ;
  Duncan tire à 5,4 s (B-Ref, HuffPost, Lakers Nation), en déséquilibre (AP « off-balance », HuffPost) par-dessus
  Shaquille O'Neal (Wikipedia, Lakers Nation, HuffPost) → 73-72 à 0,4 s (toutes) ; les Spurs croient avoir gagné (B/R) ;
  temps mort des Lakers (Wikipedia + B-Ref) ; remise en jeu de Gary Payton (Wikipedia, AP, B-Ref) ; Kobe pris à deux (AP
  « two defenders followed Bryant », HuffPost « double-teamed ») ; Fisher se démarque côté gauche (B/R « left elbow »,
  HuffPost « left wing »), attrape, se retourne (AP, Wikipedia, Lakers Nation) et tire par-dessus Ginobili (AP + HuffPost) ;
  74-73 (Wikipedia, AP) ; les Spurs protestent, la vidéo valide le panier (Wikipedia + AP) ; Popovich : le chrono est
  parti en retard (Wikipedia « no doubt the clock started late », AP « definitely started late ») ; règle « Trent Tucker » :
  sous 0,3 s, seule une claquette (ou un lob) compte (Wikipedia Trent Tucker + Wikipedia 0.4 Shot + Deadspin/Jezebel
  « catch-and-shoot… no later than 0.4 ») ; match 6 deux jours plus tard (15 mai, B-Ref ; AP « Saturday ») gagné 88-78
  par les Lakers, qui éliminent les Spurs (Wikipedia + Deadspin).
  Écartés : distance des tirs (Duncan 18 ou 20 pieds, Fisher 16 ou 18) ; « 11 s » pour Kobe (Wikipedia) contre 11,9 s
  (AP, B-Ref) → 0:11.9 ; « deux pas vers Payton » et le plan prévu (lob pour Shaq, Kobe vers la ligne de touche) — AP
  seule ; série de 17 victoires à domicile des Spurs (AP seule) ; « One lucky shot deserves another » de Shaq (AP seule) ;
  Fisher qui file vers le vestiaire (AP + Lakers Nation, coupé pour la durée, mais joué à l'image sur la scène IN) ;
  numéros/couleurs (Lakers en violet, Spurs en blanc à domicile — non vérifiés noir sur blanc).
- Mise en scène : comme Jordan 1998, deux actions au même panier — remise en jeu des Lakers au départ (accroche sur
  0,4), `cut` pour le tir de Duncan (Spurs à l'attaque, Duncan qui part vers sa gauche face à Shaq), puis `cut` retour
  sur la remise en jeu. Tir de Fisher filmé depuis l'aile droite (Fisher et Ginobili côte à côte, cercle à droite) ;
  plan de dos abandonné (Ginobili caché derrière Fisher). Arc du ballon abaissé (`apex` 4,5) pour passer sous le score.
  Question de débat nominative et clivante, comme Lillard : « Popovich jure que le chrono est parti en retard. Il a
  raison : oui ou non ? » ; légende « Réponds en 1 mot ».
- Amélioration testée : moteur — champ `clock_run` : le chrono défile pendant la scène (0:00.4 → 0:00.0 au ralenti,
  entre la réception et le lâcher), pour rendre visible « le temps d'un clignement d'yeux » (action/main.py `scoreboard`).
- Durée : 45,0 s (148 mots) — enfin au milieu de la fourchette.
- Résultats (Instagram, relevé du 14 déc.) : Vince Carter 2000 = **38 likes, 1 commentaire** en un jour (dim. 12:30) —
  le meilleur des trois derniers « action » (Lillard 37/0, Kawhi 28/0) et le 1er commentaire depuis LeBron ; à côté :
  « 5 trucs fous » Trae 49/0 et Brown 26/0, duels Edwards–SGA 27/8 et Russell–Wilt 17/2, drills 3–43, chiffre de la
  nuit 7–30. Les « action » sont maintenant dans la moyenne du compte (loin des 60–80 des premières finales) ; les duels
  restent seuls à faire commenter. Piste : revenir aux finales / moments très connus en France, et tester la question
  nominative au mercredi soir. Vues toujours indisponibles (permission insights refusée).
### Épisode 7 — Vince Carter 2000 (le « dunk de la mort » sur Frédéric Weis) — programmé le dim. 13 déc. 2026, 12:30
- Faits : 25 sept. 2000, JO de Sydney, États-Unis – France, dernier match de poule (Wikipedia, NBA.com/The Athletic,
  Fox, theScore) ; USA +15 (Wikipedia + ESPN) ; 69-54 juste avant (theScore « opening minutes of the second half ») →
  71-54 après le dunk (ESPN via TSN) ; début de 2e période (theScore + NBA.com « near the 16-minute mark of the second
  half ») ; lay-up raté de Gary Payton, la France récupère (Wikipedia, ESPN, NBA.com) ; passe dans le dos de Yann
  Bonato (ESPN, NBA.com, Yahoo « behind-the-back outlet », Wikipedia) ; interception de Carter (toutes) ; deux dribbles
  (Wikipedia, ESPN, Yahoo) ; Weis 2,18 m / 7-2 (Wikipedia, ESPN, Fox, Yahoo), sous le cercle (theScore, NBA.com) ;
  Carter 1,98 m / 6-6 (Wikipedia + NBA.com) ; « le dunk de la mort » (Wikipedia, NBA.com, NBC) ; vainqueur du concours
  de dunks 2000 quelques mois avant (Wikipedia + Fox « months earlier ») ; Weis 15 ans plus tard : « j'ai appris que
  les gens pouvaient voler » (Wikipedia + NBA.com/The Athletic) ; finale olympique USA – France 85-75, médaille d'or
  (Wikipedia USA 2000, SI, ESPN).
  Écartés : chrono (16:08 au lay-up de Payton, ESPN seul → pas de `clock`) ; réaction de Carter (cri, Garnett qui lui
  attrape la tête — ESPN seul) ; temps mort et Weis remplacé (Wikipedia + ESPN, coupé pour la durée) ; Weis drafté
  n° 15 par les Knicks en 1999, jamais en NBA (Fox, NBC, Yahoo — coupé : risque de lien implicite avec le dunk, règle 4) ;
  vie personnelle de Weis (sujet sensible, jamais) ; Carter remplaçant de Gugliotta ; « finale une semaine après »
  (ESPN) vs 30 sept. (SI) → « quelques jours plus tard » ; numéros de maillot et couleurs exactes (USA en blanc, France
  en bleu — non vérifiés noir sur blanc ; pions sans numéro).
- Mise en scène : toute l'action au même panier (pas de `cut` pour remonter) ; interception sur l'aile gauche, deux
  dribbles, appel juste hors de la raquette ; saut filmé de profil (caméra perpendiculaire à la course, Carter passe
  au-dessus de Weis, ballon tenu au-dessus de la tête) ; dunk en plan de face, Carter suspendu au cercle (`jumps` avec
  p0 négatif pour démarrer en l'air). Miniature à mi-saut (« LE DUNK QUI A / TOUT CHANGÉ »), plus haut le ballon passe
  sous le bandeau rouge.
- Améliorations testées : (1) moteur — champ `height` par joueur (taille du pion) : Weis 7,2 pieds contre 6,5 pour
  Carter, pour que l'écart de taille se voie (action/main.py `draw_player`). (2) légende — « Réponds en 1 mot : oui ou
  non » (la formule des duels, qui font commenter ; la voix garde « Dis-le en commentaire »).
- Durée : 40,0 s (141 mots) — encore en bas de fourchette ; la voix est rapide, viser 150 mots.
- Résultats (Instagram, relevé du 11 déc.) : Kyrie 2016 = 81 likes / 0 commentaire ; Kawhi 2019 = **28/0** (mer.
  20:00) ; Lillard 2019 = **36/0** (jeu. 12:30, 1 jour). Les « action » décrochent : sur la même semaine, « 5 trucs
  fous » Morant 137/2 et Tatum 96/1, duels LeBron–Curry 122/9 et Doncic–SGA 81/8, Booker 49/0, Jokic–Shaq 14/3 ;
  drills 1–20, chiffre de la nuit 2–33. Les duels restent les seuls à faire commenter (« réponds en 1 mot »). Piste :
  le soir (20:00) et les actions « playoffs » récentes marchent moins que les finales ; Carter teste un moment
  « France » le dimanche midi. Vues toujours indisponibles (permission insights refusée).
### Épisode 6 — Damian Lillard 2019 (le tir du logo contre OKC) — programmé le jeu. 10 déc. 2026, 12:30
- Faits : 23 avril 2019, match 5 du 1er tour à Portland (AP via Fox News) ; 115-115 (CBS, Yahoo, B/R) ; lay-up raté de
  Westbrook à 18,3 s → `clock` 0:18.3 (ESPN + AP) ; OKC menait de 15 points dans le dernier quart (ESPN, AP, Yahoo) ;
  série « tendue » (ESPN « contentious » + Lillard dans Yahoo « a lot of back and forth, a lot of talk ») ; Lillard
  laisse filer le temps près du logo (ESPN « held his dribble near the logo », CBS « waited until the last second »,
  Yahoo « logo area ») ; Paul George en défense (ESPN + Bleacher Report) ; pas de recul (CBS + B/R) ; 37 pieds ≈ 11 m
  (ESPN, AP, Sky, Yahoo) ; au buzzer, 118-115 (AP, CBS, Sky) ; il se retourne et fait au revoir au banc d'OKC (ESPN,
  AP, Sky, B/R) ; série 4-1 (AP, Sky, CBS) ; 50 points, record du club en playoffs (AP + Yahoo) ; 2014 : déjà un
  3 points au buzzer qui élimine Houston (ESPN 2019 + SI 2014) ; Paul George « bad shot » (AP + Sky).
  Écartés : « pas de temps mort » et « franchit le milieu à 10 s » (ESPN seul) ; chrono et score du +15 (7:55 pour
  ESPN, 105-90 à 7:45 pour AP) → score 115-115 laissé affiché ; 10 trois points (AP + Sky, coupé pour la durée) ;
  0,9 s en 2014 (une seule source lue) ; 8/12 à plus de 30 pieds (Second Spectrum via ESPN seul) ; Nurkic sur le banc ;
  « Dame Time » ; couleurs des maillots (Portland en blanc, OKC en bleu — non vérifié noir sur blanc).
- Mise en scène : premier tir pris loin du panier → le lay-up de Westbrook est joué au même panier puis coupe (`cut`),
  et Lillard remonte depuis l'autre moitié jusqu'au rond central ; tir filmé de trois-quarts arrière gauche (Lillard
  et George côte à côte, panier à gauche, arc du ballon abaissé `apex` 8 pour rester sous les titres) ; plan de profil
  abandonné (pions minuscules). Question de débat nominative et clivante : « Paul George a dit "mauvais tir". Il avait
  raison : oui ou non ? » (piste du carnet : les duels « c'est qui le meilleur » font 7 commentaires).
- Amélioration testée : moteur — champ `center` (rond central rempli d'une couleur unie, ici rouge foncé) pour rendre
  « le logo » lisible sans logo. Un noir plein écrasait l'image → rouge foncé proche de la raquette.
- Durée : 39,7 s (135 mots) — juste au-dessus du minimum ; viser 140+ mots la prochaine fois.
- Résultats (Instagram, relevé du 8 déc.) : Kyrie 2016 = **79 likes, 0 commentaire** ; à côté, « 5 trucs fous » Tatum =
  87/1 (nouveau record du compte), duel Doncic–SGA = 62/7 (le plus commenté), duel Wemby–Shaq 36/0, drills 8–11,
  chiffre de la nuit 3–4. Les « action » restent dans le haut du panier mais ne font toujours pas commenter ; Kawhi
  pas encore publié (mer. 9 déc.). Vues toujours indisponibles (permission insights refusée).

### Épisode 5 — Kawhi Leonard 2019 (le tir aux 4 rebonds) — programmé le mer. 9 déc. 2026, 20:00
- Faits : 12 mai 2019, match 7 de demi-finale de conférence Est à Toronto (AP, NBA.com) ; lay-up de Jimmy Butler pour
  90-90 à 4,2 s (AP, NBA.com, ESPN, Basketball-Reference) → `clock` 0:04.2 avant la remise en jeu ; remise en jeu de
  Marc Gasol (NBA.com + ESPN/6abc) ; Simmons sur Kawhi, loin du panier (ESPN, 6abc, NBA.com) ; Kawhi part vers le
  coin droit (AP + ESPN) ; Embiid arrive sur lui (ESPN « pursued him », 6abc, NBA.com) ; tir en reculant, très haut,
  par-dessus Embiid (ESPN « fadeaway », « I knew I had to shoot it high » ; AP « high-arching… over Joel Embiid ») ;
  au buzzer (ESPN, NBA.com, Basketball-Reference 0:00.0) ; 4 rebonds sur le cercle (NBA.com, CBC, ESPN) ; 92-90
  (AP, ESPN) ; « plus grand, alors un endroit que je travaille » (ESPN ×2 + Slam) ; premier tir au buzzer gagnant
  de l'histoire en match 7 (ESPN, AP, NBA.com) ; Toronto en finale de conférence puis 1er titre de son histoire
  (AP ; CBS Sports + PBS).
  Écartés : distance du tir (15 pieds pour Basketball-Reference, 21 pour ESPN) ; « dernier temps mort » de Toronto
  (AP seul, absent du play-by-play) ; « Embiid quitte Siakam » (une seule origine, ESPN) ; Lowry 1re option (Nurse,
  une source) ; détail des rebonds (haut de la planche pour AP) ; photo de Kawhi accroupi primée au World Press Photo
  (vérifiée WPP + Slate, coupée pour rester sous 150 mots — piste pour un autre épisode) ; 41 points (coupé).
  Couleurs : Toronto en blanc (domicile), Philadelphie en bleu — non trouvées noir sur blanc dans les sources ;
  raquette rouge (`paint`).
- Mise en scène : accroche sur « 4,2 s + un ballon qui va rebondir quatre fois » ; tir filmé depuis l'avant de la
  ligne de fond (Kawhi et Embiid côte à côte, cercle à gauche) ; scène BOUNCE en gros plan sur le cercle, comptage
  « Une fois… deux… trois… quatre… » calé sur les rebonds (étiquettes 1-2-3-4 + « clang ») : synchro parfaite à
  l'aperçu. Miniature au lâcher du ballon au-dessus d'Embiid.
- Améliorations testées : (1) moteur — opération ballon `rimbounce` (rebonds sur le cercle) pour le geste clé ;
  (2) correctif — une équipe A en blanc avait son code (TOR) invisible dans le tableau de score : sa case est
  maintenant assombrie comme celle de l'équipe B.
- Durée : 39,9 s (130 mots) — dans la fourchette basse ; ne pas descendre sous 125 mots.
- Résultats (Instagram, relevé du 7 déc.) : Kyrie 2016 = **77 likes, 0 commentaire** en un jour, meilleur post de la
  semaine ; LeBron 2016 = 63/2 ; Jordan 1998 = 42/0 (mercredi soir). En comparaison : drills 11–57, « 5 trucs fous »
  29–43, duels 25–42, chiffre de la nuit 1–40. Les 4 épisodes « action » restent en tête ; les commentaires restent
  rares (0–2) malgré la question oui/non → piste : une question plus clivante ou nominative. Vues toujours
  indisponibles (permission insights refusée).

### Épisode 4 — Kyrie Irving 2016 (le 3 points sur Curry) — programmé le dim. 6 déc. 2026, 12:30
- Faits : 699-699 au cumul de la série au moment du temps mort (NBA.com + News 5 Cleveland) ; 89-89 (AP, Fox, WKYC,
  News 5) ; plus aucun panier depuis plus de trois minutes (Fox « over three and a half minutes », NBA.com « since the
  4:39 mark ») ; temps mort de Cleveland (NBA.com « came out of a timeout », News 5 « Lue called a timeout ») ; écran de
  J.R. Smith sur Klay Thompson → changement, Curry sur Kyrie (NBA.com + NBC Sports Bay Area) ; hésitation puis pas de
  recul (NBC Sports Bay Area, Fox avec la citation de Curry « tough step-back ») ; tir à 53 s → `clock` 0:53 (NBA.com,
  AP, Fox, WKYC) ; aile droite (NBA.com + WKYC) ; 92-89 (AP + Fox) ; Curry rate son 3 points derrière (AP, WKYC,
  News 5) ; 93-89 (AP, WKYC) ; rotule gauche fracturée au match 1 de la finale 2015 contre Golden State (NBA.com +
  Andscape) ; « plus grand tir de l'histoire de la NBA » selon le Wall Street Journal (NBA.com + News 5) ;
  73 victoires des Warriors (vérifié pour l'épisode 3).
  Écartés : distance du tir (24 pieds pour AP, 25 pour NBA.com/WKYC) ; horloge des tirs qui expire (une seule source) ;
  « Love tient Curry » (« The Stop », NBA.com + WKYC, mais coupé pour rester sous 150 mots) ; lancer franc de LeBron à
  10,6 s (pas raconté) ; 26 points de Kyrie (AP + WKYC, coupé faute de place) ; positions exactes de Smith et Klay
  après l'écran (reconstitution simplifiée).
- Mise en scène : accroche sur le 699-699 (fait inédit, pas encore utilisé dans l'épisode 3 sur le même match) ; écran
  vu de haut, duel Kyrie–Curry filmé de profil depuis le côté droit (sinon Curry est caché derrière Kyrie) ; tir vu de
  loin depuis le côté gauche pour avoir tireur, défenseur et cercle dans le même plan ; miniature sur le face-à-face
  Kyrie–Curry (scène DANCE) plutôt que sur le tir, trop petit à l'image. Question de débat appuyée sur le WSJ.
- Amélioration testée : moteur — les étiquettes jaunes des joueurs ne se chevauchent plus (`place_tags` dans
  action/main.py : la plus proche garde sa place, l'autre monte juste au-dessus). Avant, KYRIE et CURRY collés
  l'un à l'autre se masquaient (miniature comprise).
- Durée : 45,2 s (147 mots).
- Résultats (Instagram, relevé du 4 déc.) : LeBron 2016 = **63 likes, 2 commentaires** en moins d'un jour, à égalité
  avec Ray Allen (63/2) ; Jordan 1998 = 41 likes, 0 commentaire (publié un mercredi 20:00 à côté d'un duel). Les trois
  épisodes « action » sont les 3 posts les plus aimés des 10 derniers jours ; en comparaison : chiffre de la nuit 2–47
  (Wemby 47), duels 4–37 (Kobe/Shaq 37), « 5 trucs fous » 2–37, drills 2–32. Créneau du midi (12:30) > soir pour
  l'instant (à confirmer). Vues/portée toujours indisponibles (permission insights refusée).

### Épisode 3 — LeBron James 2016 (« The Block ») — programmé le jeu. 3 déc. 2026, 12:30
- Faits : 19 juin 2016, match 7 à Oakland, série à 3-3 (NBA.com ×2) après un retard de 1-3 (NBA.com + Wikipedia) ;
  Warriors à 73 victoires en saison (Wikipedia + The Ringer) ; 89-89 (NBA.com, ESPN, SI, Wikipedia), plus aucun point
  depuis plusieurs minutes (ESPN « several minutes », NBA.com « since the 4:39 mark ») ; Irving rate, rebond
  d'Iguodala (NBA.com, ESPN, Wikipedia, SI) ; passe à Curry puis retour immédiat (ESPN, Wikipedia, The Ringer, SI) ;
  J.R. Smith gêne Iguodala (NBA.com, ESPN, Wikipedia) ; LeBron revient en défense et plaque le ballon contre la planche
  (NBA.com, ESPN, SI, Wikipedia) ; « plus de 30 km/h » = « just over 20 mph » d'ESPN Sport Science (ESPN + NBA.com
  « 20.1 mph », attribué à ESPN dans la voix) ; les Warriors ne marquent plus (Wikipedia + NBA.com + score final) ;
  3 pts de Kyrie sur Curry à 53 s (ESPN, NBA.com, Wikipedia) ; 93-89 (SI, Wikipedia, The Ringer) ; 1er grand titre de
  Cleveland depuis 1964 / 52 ans (Wikipedia, WKYC, SI, ESPN). Maillots : Cavs en noir à manches (SI + theScore),
  Warriors en blanc.
  Écartés : chrono du contre (1:50 pour ESPN/Wikipedia/Ringer, 1:51 pour WKYC → « moins de deux minutes », pas de
  `clock`) ; « première équipe à remonter 1-3 en finale » (une seule source, WKYC) ; type de tir d'Irving (floater ou
  jumper selon les sources) ; layup ou dunk prévu d'Iguodala ; 35 pouces de détente ; stats de LeBron (10 ou 11 rebonds
  selon les sources) ; MVP « à l'unanimité » (non trouvé) ; lancer franc final (pas raconté pour rester sous 150 mots).
- Mise en scène : départ de la contre-attaque au milieu de terrain (le raté de Kyrie part vers l'autre panier, hors
  champ), contre filmé de profil depuis la droite pour que LeBron, Iguodala et Smith ne se cachent pas, ballon
  « plaqué » (`at`) sur la planche. Raquette noire (couleur de l'équipe A = Cleveland) : lisible, gardée.
- Amélioration testée : moteur — `schedule()` n'envoie plus d'aperçu Discord à la programmation (décision de Mathieu du
  30 nov. : sur Discord, uniquement le message « à poster sur TikTok » envoyé par publish/run.py). FORMAT.md mis à jour.
- Durée : 45,9 s (142 mots).
- Résultats (Instagram, relevé du 1er déc.) : Ray Allen 2013 = **63 likes, 2 commentaires**, toujours le meilleur post
  des 15 derniers jours hors « Jordan ou LeBron » (61 likes, 38 commentaires). En comparaison sur la même période :
  chiffre de la nuit 2–55 (Wemby 38–47), « 5 trucs fous » 19–40, duels 4–28, drills 10–31. Jordan 1998 pas encore
  publié (mer. 2 déc.). Vues/portée toujours indisponibles (permission insights refusée).

### Épisode 2 — Michael Jordan 1998 (« The Last Shot ») — programmé le mer. 2 déc. 2026, 20:00
- Faits (NBA.com, ESPN, UPI 1998, Deseret News 1998, CBS Sports) : 14 juin 1998, match 6 à Salt Lake City, Chicago
  mène 3-2 ; 3 pts de Stockton à 41,9 s → 86-83 Utah (UPI + Deseret) ; layup de Jordan → 86-85 (UPI + Deseret) ;
  Jordan arrache le ballon à Karl Malone au poste (NBA.com, UPI, ESPN, Deseret) ; remontée, feinte/crochet, Russell
  qui glisse (NBA.com « crossover », UPI « fake to the right », Deseret « Russell skidding past ») ; tir à 5,2 s →
  87-86 (4 sources) ; Stockton rate au buzzer (UPI + Deseret) ; 45 points (ESPN, UPI, Deseret) ; 6e titre, 3e de
  suite (NBA.com + UPI) ; dernier tir de Jordan avec les Bulls (NBA.com + ESPN) ; la poussée sur Russell fait débat
  (NBA.com « slight shove », CBS « may or may not »).
  Écartés : chrono de l'interception (18,9 / 19 / 20 s selon les sources) ; chrono du layup (37,1 s, une seule
  source) ; distance du tir (17, 19 ou 20 pieds) ; « les 8 derniers points des Bulls » (une seule source) ;
  « pas de temps mort » (non vérifié) ; Jordan « vient à deux » sur Malone (une seule source → « il surgit ») ;
  dos de Pippen ; anecdote Kerr 1997 (résumé seulement).
- Mise en scène : un seul panier modélisé → interception jouée au même panier puis coupe (`cut`) et Jordan qui
  remonte depuis le milieu de terrain ; repositionnement de tous les pions par `moves` avec `from` = `to` et
  p [0, 0.001]. Jazz en blanc et violet (maillot domicile), Bulls en rouge. Question de débat sur la poussée.
- Amélioration testée : sous-titres — la ponctuation isolée (« ballon ! », « Russell : ») est collée au mot
  précédent (action/main.py) ; avant, un sous-titre « : » apparaissait seul et la fin de scène paraissait décalée.
- Durée : 40,8 s (150 mots).
- Résultats des épisodes précédents (Instagram, relevé du 30 nov.) : Ray Allen 2013 = **62 likes, 2 commentaires**,
  meilleur post de la semaine (devant Tatum chiffre 55, Wemby chiffre 41/38, SGA « 5 trucs » 40, Edwards 37,
  duels 13–28 likes). Le format confirme son statut de contenu principal. Vues/portée indisponibles (permission
  insights refusée par l'API).

### Épisode 1 — Ray Allen 2013 — publié le ven. 27 nov. 2026, 18:00
- Faits (NBA.com, Andscape, SI, theScore, Yahoo Sports) : Spurs +5 à 28,2 s ; cordes jaunes sorties, milliers de fans
  partis ; 3 pts de LeBron (−2) ; Leonard 1 lancer franc sur 2 (+3) ; LeBron rate, rebond offensif de Bosh ; Allen
  recule dans le coin droit, tire à 5,2 s ; 95-95, Miami gagne 103-100 en prolongation puis le match 7 ; Allen
  travaillait ce recul vers le coin à l'entraînement (NBA.com ; Yahoo « after practice » ; Bosh via theScore).
  Écartés : horaires 19,4 s / 20,1 s (sources en désaccord), Duncan sur le banc, « meilleur shooteur à 3 pts de
  l'histoire » à l'époque (non trouvé).
- Version 1 (45 s) → version 2 (43 s) après retour de Mathieu : pions avec bras/jambes, traînée du ballon, cercle qui
  tremble, replay en 4 étapes, nappe sonore (tic-tac + basse jusqu'au tir, silence au ralenti, accord final),
  miniature. Scènes calées sur les mots prononcés (horodatage ElevenLabs).
- Résultats (30 nov.) : 62 likes, 2 commentaires sur Instagram — meilleur post de la semaine.
