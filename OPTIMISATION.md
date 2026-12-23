# Labo d'optimisation — NBA Daily News

Demandé par Mathieu le 23 nov. 2026 : « améliorer le contenu en continu en fonction de ce qui se fait sur chaque réseau,
en automatisant complètement, quitte à changer le contenu, pour obtenir les meilleures stats possibles ».
Ce fichier est lu et mis à jour par la tâche programmée « Labo d'optimisation » (2 fois par semaine).

## Objectif
Maximiser, dans cet ordre : **vues** (TikTok, YouTube, Instagram, Facebook), **abonnés gagnés**, **commentaires/partages**,
puis ventes de la boutique (programmes Playground Lab liés aux exercices).

## Compte rendu
Depuis le 30 nov. 2026 : RIEN sur Discord (Discord = uniquement ce que Mathieu doit poster sur TikTok). Le compte rendu
reste dans ce journal et dans le résumé de la session ; notification téléphone seulement en cas de problème.

## Données disponibles
- `publish/perf_history.json` : vues de chaque vidéo à ~J+1, réseau par réseau (rempli chaque soir par le rapport de 21h),
  avec format, heure, accroche. C'est la source principale.
- `publish/stats_history.json` : abonnés par réseau et par jour.
- Workflow « Stats Instagram » (ig-stats.yml, ligne IGSTATS du journal) : likes et commentaires Instagram par vidéo
  (les vues Instagram ne sont pas accessibles : permission #10).
- Recherche web : tendances par réseau (TikTok, YouTube Shorts, Reels, Facebook), comptes basket sans visage FR/EN.

## Leviers autorisés (le labo peut les changer lui-même)
1. **Accroches, textes, durée, ordre, visuels, légendes, hashtags** de chaque format : directement dans le code
   (chiffre/pick.py, chiffre/main.py, top10/main.py, duel, drill) ou via les consignes des séries (top10/SERIE.md,
   duel/SERIE.md : section « Consignes du labo »).
2. **Heures de publication** (dans les crons des workflows et les créneaux des SERIE.md).
3. **Répartition entre formats** (ex. plus de duels, moins d'exercices) et **arrêt d'un format** qui sous-performe
   nettement depuis 2 semaines, ou **test d'un nouveau format** (prototype d'abord, puis 1 à 2 publications de test).
   Pour changer le rythme des séries « 5 trucs fous » et « Duel », mettre aussi à jour leur tâche programmée
   (prompt + jours) pour qu'elles restent cohérentes avec la file d'attente.
4. **Réglages par réseau** : légende propre à TikTok / Instagram / YouTube (titre, hashtags, longueur, question finale).

## Méthode (une expérience = une variable)
- Au plus **2 changements par passage** (et un seul par format), sinon on ne sait plus ce qui a marché.
- Chaque changement est noté dans le journal ci-dessous avec : hypothèse, ce qui change, mesure attendue, date du bilan.
- Bilan après ≥ 5 vidéos ou 7 jours : comparer à la médiane du même format sur les 2 semaines d'avant (même réseau).
  **Gagnant** (≥ +20 %) → on garde ; **perdant** (≤ −20 %) → on revient en arrière ; entre les deux → on garde le
  plus simple. Tenir compte des effets joueur (Wemby, LeBron… font toujours plus de vues).
- Toujours vérifier le rendu (aperçu vidéo + images extraites) avant qu'un changement de code parte en production.

## Garde-fous (jamais)
- Publier un fait ou un chiffre non vérifié (≥ 2 sources fiables), une rumeur, ou quelque chose de blessant.
- Utiliser une photo trouvée sur le web, une image de match, une musique protégée.
- Toucher aux secrets, aux comptes, aux jetons, aux réglages des réseaux, à la boutique (prix, produits).
- Casser une chaîne de publication : en cas de doute, ne rien changer et le signaler.
- Supprimer l'historique, le carnet des séries ou ce journal.
- Envoyer autre chose sur Discord que le message TikTok à l'heure de la vidéo (vidéo + miniature, puis la description
  seule) : décision de Mathieu du 30 nov. 2026 (chiffre/discord_post.py : seule `tiktok()` envoie).

## Décisions de Mathieu à respecter
- 30 nov. 2026 : **nouveau visuel « arène »** pour les 5 trucs fous, les duels et le chiffre de la nuit (terrain 3D de
  « L'action », caméra qui suit le joueur, cartes vitrées ; arena/README.md). Ancien rendu disponible (« classic ») mais
  ne revenir en arrière que si les chiffres le justifient nettement (bilan à partir du 7 déc., par format et par réseau).
  Il veut le **maximum de vues sur chaque réseau, quitte à adapter par réseau** (titres, légendes, accroche, durée).
  Les accroches mystère sans nom (« c'est lui ») ne font pas de vues sur YouTube : toujours nommer le joueur tôt.
  Exercices (drills) laissés dans leur visuel actuel (meilleur format YouTube).
- 30 nov. 2026 : Discord = uniquement ce qu'il doit poster sur TikTok ; problèmes → notification téléphone.
- 23 nov. 2026 : quiz « qui est ce joueur » arrêté (le moins performant).
- 23 nov. 2026 : plus de « double dose » dans le chiffre de la nuit (accroche moins prenante). Réactivable (CHIFFRE_COMBO=1)
  seulement si une nouvelle accroche est testée et que les chiffres le justifient.
- 14 nov. 2026 : miniature v2 des « 5 trucs fous » validée (on peut l'améliorer, pas la dégrader).
- 27 nov. 2026 : nouveau format principal « L'action qui a tout changé » (action/, mode d'emploi action/FORMAT.md),
  3 par semaine : dimanche 12:30, mercredi 20:00, jeudi 12:30 (créneaux libres). Le style 3D validé par Mathieu
  (terrain, pions, titres en deux lignes, mention « reconstitution simplifiée ») peut être amélioré, pas dégradé.

## Journal du labo (le plus récent en haut)
### 23 déc. 2026 (mer.) — 9e passage
**⚠️ Chaîne à l'arrêt (notifié à Mathieu) : quota de voix ElevenLabs épuisé** (401 quota_exceeded, 10 crédits restants sur 33 007 depuis le 21 déc.).
**Dernière vidéo publiée : « 5 trucs » Curry 2, mar. 22 déc. 12:30.** Depuis : aucun chiffre (22 et 23 déc.), aucun duel (Wemby-Gobert prêt), aucun exercice
(mar. 22 en échec), aucune action (Horry 2002 prêt), aucun « 5 trucs » (Morant 2 prêt). Le labo ne touche pas au compte ElevenLabs ; à régler par Mathieu
(recharge / changement d'offre, ou date de renouvellement du quota). Les workflows d'exercice du mer. 23 ont bien sauté le jour (rythme 3/semaine OK).
**Mesure.** Abonnés : Instagram **479–481** (+1 à +3 depuis le 20 déc.), YouTube **73** (+1), Facebook 1, TikTok non relevé.
- **Instagram, médiane des likes, 17–23 déc. vs 3–16 déc.** (ig-stats du 23 déc. 21h45) : **duel 35,5 vs 27 (+31 %)** (Wemby-Giannis **78 / 6**, Luka-LeBron 41,
  SGA-Jokić 30, Jokić-Embiid 25) ; **chiffre 35 vs 11** (Dončić 50, Giannis 38, Flagg 35, Jokić 27, Dončić 19) ; « 5 trucs » 25 (Dončić 2 **69 / 7**, Wemby 3 25,
  Maxey 24, **Curry 2 5 / 1 en 34 h**) ; action 28 vs 38,5 (Fisher 50, Jordan 1989 28, Reggie Miller 4) ; exercice 2,5 vs 6,5 (4 / 0 / 1 puis **Mikan 38**, dim. 20,
  1er exercice du rythme 3/semaine, tous réseaux).
- **YouTube** : toujours peu fiable (chiffre 0 / 2 / 0 / 0, duels 0 / 1 / 0, exercices 8–12) mais action Jordan 1989 **889** et « 5 trucs » Dončić 2 **759** → exclu des verdicts.
- Meilleures : duel Wemby-Giannis 78 / 6, « 5 trucs » Dončić 2 69 / 7, chiffre Dončić 50, action Fisher 50. Pires : exercices 0–4, Curry 2 5, Reggie Miller 4.
  Effet joueur toujours dominant ; heures fixes.
**Verdict.**
1. *« 5 trucs » — appel au partage en DM* (bilan du jour) : **ANNULÉ**. 7 épisodes concernés (Brunson 22, Mitchell 39, Towns 35, Maxey 24, Wemby 3 25, Dončić 2 69,
   Curry 2 5) : médiane **25 likes** contre **36,5** pour les 10 épisodes des 2 semaines d'avant (Durant → Trae), **−32 %**. Les commentaires viennent surtout de
   « Réponds en 1 mot » (Dončić 2 : 7). Joueurs moins porteurs sur une partie de la période, mais même à joueur égal ce n'est pas mieux (Wemby 3 25 vs 33–51,
   Curry 2 5). Meta classe les « partage à un ami » parmi l'appât à engagement. → top10/main.py : la ligne « 📩 Envoie-la à un pote fan de NBA » n'est plus ajoutée
   (champ `share` gardé, vide par défaut) ; consigne de top10/SERIE.md close. Pas de changement de rendu (légende seulement) → pas d'aperçu. Effet dès le prochain
   épisode mis en file (Morant 2, quand la voix reviendra).
2. Points d'étape (bilans dim. 27 déc.) : duel « stars en activité » +31 % (4 duels) ; chiffre accroche nommée : Wemby 39, Flagg 0, Giannis 38 (3 vidéos « c'est X ») ;
   exercices republiés / rythme 3 par semaine (bilan dim. 3 janv.).
**Veille (23 déc.).** YouTube Shorts (TunePocket, Tubefilter, PPC Land, Android Headlines oct. 2026) : rien de neuf (fraîcheur, originalité, re-uploads moins poussés).
Reels (SocialPilot, MAJ sept.) et Facebook (Meta, mars 2026 ; Social Media Examiner) : inchangé (temps de visionnage, partages, originalité). TikTok (OpusClip,
ttcalculator) : inchangé (recherche, temps de visionnage). Comptes basket sans visage (ShortsFast, FluxNote, Virvid) : accroche en 2 s, question contre-intuitive ;
rien de chiffré. → aucune piste nouvelle assez forte.
**Changement (1).** Annulation ci-dessus seulement. **Aucune nouvelle expérience** : rien n'est publié tant que la voix est bloquée, donc rien ne serait mesurable,
et les expériences duel / chiffre / exercice sont en cours.
**Idées en attente.** Cache des voix (réutiliser l'audio d'un exercice republié, 0 crédit) — d'autant plus utile vu le quota ; voix de secours quand le quota est épuisé
(décision de Mathieu : change la voix de la marque) ; action : titre YouTube « recherchable » ; TikTok : mot-clé dit à voix haute dans la 1re phrase ;
jeton YouTube « lecture des stats » / vérification dans YouTube Studio (Mathieu).

### 20 déc. 2026 (dim.) — 8e passage
**Chaîne.** Publication OK jusqu'au 20 déc. 18:00 (chiffre Flagg, action Jordan 1989, exercice Mikan ; duel du 21 et « 5 trucs » des 21–22 déc. en file).
**⚠️ Blocage en cours (déjà notifié à Mathieu par les tâches du jour) : quota de voix ElevenLabs épuisé** (401 quota_exceeded, 192 crédits restants le 20 déc.) →
« 5 trucs » Morant 2 (visé mer. 23) et duel Wemby-Gobert (visé mar. 22) prêts mais NON rendus ni programmés. Le labo ne touche pas au compte ElevenLabs.
Toutes les vidéos voix (chiffre, exercice, action, duel, « 5 trucs ») puisent dans le même quota : d'où le changement 1 ci-dessous.
**⚠️ Mesure YouTube peu fiable.** Depuis le 12 déc., la plupart des relevés J+1 sont à 0–12 vues (exercices 5 / 4 / 12 / 8, duels Russell-Wilt 4, Nash-Kidd 0, Jokić-Embiid 0,
Maxey 1, chiffre Jokić **0** le 18 déc.) alors que les abonnés montent (65 → 72) et que d'autres vidéos des mêmes jours ont 154–836 vues. Compteur public lu
par le rapport (l'API refuse toujours le jeton : « insufficient authentication scopes ») ; le labo ne peut pas ouvrir YouTube d'ici (réseau bloqué) pour trancher
entre compteur raté et vraie chute. → YouTube exclu des verdicts tant que ça dure ; à vérifier dans YouTube Studio par Mathieu (ou jeton « lecture des stats »).
**Mesure.** Abonnés : Instagram **478** (+7 depuis le 16 déc.), YouTube **72** (+2, relevé du 19), Facebook 1, TikTok non relevé.
- **Instagram, médiane des likes, 14–20 déc. vs 30 nov.–13 déc.** (ig-stats du 20 déc. 21h45) :
  duel **40 vs 27 (+48 %)**, **11 commentaires en 5 duels** (Wemby-Giannis **77 / 6**, LeBron-Durant 48, Luka-LeBron 40, Jokić-Embiid 25, Nash-Kidd 16) ;
  chiffre **27 vs 30 (−10 %)** (Dončić 48, Wemby 39, Flagg 35, Jokić 27, Dončić 19, Wemby 19, Flagg 0) ;
  « 5 trucs » **25 vs 38,5 (−35 %)** (Mitchell 39, Towns 34, Maxey 24, Wemby 3 25, Brunson 22) ; action **28 vs 41** (Fisher 49, Jordan 1989 28, **Reggie Miller 4**) ;
  **exercice 2 vs 14 (−86 %)** : 0 / 2 / 7 / 4 / 0 / 1 / 8 (dont 4 republications depuis le 17 déc. : 4 / 0 / 1 / 8) contre 41 et 43 les 11–12 déc.
- **YouTube** (relevés douteux, voir plus haut) : chiffre Wemby 836, Dončić 276 ; action Reggie Miller 154 ; « 5 trucs » Brunson 118 ; le reste 0–12.
- Meilleures : duel Wemby-Giannis 77 / 6 com., chiffre Dončić 48, action Fisher 49, duel LeBron-Durant 48. Pires : exercices (0–8), chiffre Flagg 15 déc. 0, action Reggie Miller 4.
  Effet joueur toujours dominant (Wemby, LeBron, Dončić) ; heures fixes.
**Verdicts.** Aucune date de bilan échue (« 5 trucs » DM : mer. 23 déc. ; chiffre accroche nommée, duel stars en activité, exercices republiés : dim. 27 déc.).
Points d'étape : duel « stars en activité » très bien parti (Luka-LeBron 40, Wemby-Giannis 77 / 6 com. ; réf. 21 likes) ; « 5 trucs » DM en baisse (25 vs 38,5) mais
joueurs moins porteurs (Maxey, Brunson, Towns) → à trancher le 23 ; exercices republiés : 0–8 likes, la tendance est déjà nette.
**Veille (20 déc.).** YouTube Shorts (PPC Land, annonce TeamYouTube du 1er oct. ; TunePocket, SEJ, Tubefilter) : rien de neuf — fraîcheur, originalité, et
« production de masse à partir de gabarits, changements minimes » visée par la politique anti-spam. Reels (SocialPilot, MAJ sept. ; PetaPixel avr. 2026) : inchangé
(partages en DM, temps de visionnage, re-publications moins poussées). TikTok (OpusClip, Buffer) : qualité > volume (« 3–5 vidéos fortes par semaine »),
3–5 hashtags précis, mots-clés en légende et à l'écran. Facebook (Meta, mars 2026 ; Social Media Examiner) : originalité récompensée. Comptes basket sans visage :
pas de donnée chiffrée nouvelle. → la veille va dans le sens de moins de vidéos « gabarit » republiées.
**Changement (1).**
1. *Exercice — 3 par semaine au lieu de 7* (.github/workflows/drill.yml : en mode automatique, l'exercice n'est fabriqué que le **mardi, le jeudi et le dimanche** ;
   TikTok toujours le jeudi et le dimanche ; lancement manuel inchangé ; rendu inchangé, pas d'aperçu nécessaire). Hypothèses : (a) les exercices, republiés depuis
   le 17 déc., ne touchent plus personne sur Instagram (médiane 2 likes, −86 %) et les plateformes poussent moins les re-publications et les gabarits ;
   (b) chaque exercice consomme ~1 voix ElevenLabs alors que le quota épuisé bloque les formats qui marchent (duel 40 likes, « 5 trucs » 25) ;
   moins d'exercices = 4 voix par semaine rendues aux duels / « 5 trucs ». Mesure : likes Instagram par exercice (réf. médiane 2 sur 7 j), et absence de
   nouveau blocage de quota pour duels / « 5 trucs ». À partir du lun. 21 déc. (pas d'exercice lun. 21, mer. 23, ven. 25, sam. 26). **Bilan : dim. 3 janv.**
   Si les exercices restants remontent (≥ +20 %) ou si Mathieu apporte de nouveaux exercices (1re diffusion), revenir à un rythme plus élevé ; s'ils restent à ~0,
   proposer à Mathieu de les garder pour YouTube/Facebook seulement.
**Non changé, volontairement.** Chiffre, « 5 trucs », duel : expériences en cours. Action : rien à mesurer sur YouTube, et pas de nouvelle voix à dépenser.
**Idées en attente.** Cache des voix d'exercice (réutiliser l'audio à la 3e diffusion, 0 crédit) ; action : titre YouTube « recherchable » (quand YouTube sera
lisible) ; TikTok : mot-clé dit à voix haute dans la 1re phrase ; jeton YouTube « lecture des stats » (Mathieu) ; vérifier les vues YouTube dans le Studio (Mathieu).

### 16 déc. 2026 (mer.) — 7e passage
**Chaîne.** OK : toutes les vidéos de la file jusqu'au 16 déc. 20:00 publiées (TikTok compris pour chiffre, « 5 trucs », duel, action ;
exercice sur Instagram/Facebook/YouTube). Rapport : tourne (relève l'avant-veille, dernier relevé = vidéos du 14 déc.).
**⚠️ Corrigé : stock d'exercices épuisé.** Les 33 exercices de drills.json ont tous été publiés (dernier : Beat the pro, 16 déc.). `next_drill`
(drill/main.py) aurait alors renvoyé **le même exercice (form-shooting) tous les jours** (`len(done) % len(order)` ne bougeait plus).
Corrigé : on reprend la boucle par l'exercice publié il y a le plus longtemps (crossover, 12 nov.), et `mark_done` le remet en fin de liste.
Testé sur 36 tirages (33 différents, puis crossover, form-shooting, between-the-legs). Rendu inchangé. ⇒ à partir du 17 déc., les exercices sont
des **re-publications** (~5 semaines plus tard) : à surveiller (originalité Reels/Shorts) ; de nouveaux exercices viendraient de Mathieu (programmes).
**Mesure.** Abonnés : Instagram **470–471** (+1 depuis le 13 déc.), YouTube **70** (+5), Facebook 1, TikTok non relevé.
- **YouTube, médiane des vues ~J+1, 8–14 déc. vs 24 nov.–7 déc.** : chiffre **867 vs 325** (898 / 927 / 774 / 836) ; duel 389 vs 409 (1 114 / 389 / 884 / **4 / 0**) ;
  « 5 trucs » 306 vs 301 (562 / 306 / 336 / 118 ; Brown 0) ; exercice 348 vs 353 (495 / 238 / 458 / 831 / **5 / 4**) ; action 256 (Kawhi 225, Lillard 286).
  **Relevés douteux** : Russell-Wilt 4, Nash-Kidd 0, exercices des 12 et 14 déc. 5 et 4, Brown 0 (compteur public, l'API refuse toujours le jeton :
  « insufficient authentication scopes ») — exclus des verdicts ; à vérifier dans YouTube Studio par Mathieu si ça se répète.
- **Instagram, médiane des likes, 10–16 déc. vs 26 nov.–9 déc.** : chiffre **18 vs 33** (Wemby 39 / 18, Flagg **0**, « c'est lui » 30 / 11) ;
  « 5 trucs » **26 vs 34,5** (Trae 50, Mitchell 39, Brown 26, Brunson 22, Towns 21 en 10 h) ; duel **21 vs 27,5** mais **18 commentaires en 5 duels** (Edwards-SGA 8,
  Jokić-Shaq 6) ; **exercice 6 vs 22 (−73 %)** : Around the world 41, Spot shooting 43 puis **6 / 0 / 2 / 1** (13–16 déc.) ; action **37 vs 28** (Vince Carter-Wemby 41,
  Lillard 37, Fisher 2004 18 en 2 h).
- Meilleures : duel LeBron-Durant 43, « 5 trucs » Trae 50, action Vince Carter 41, Wemby chiffre 39. Pires : exercices des 13–16 déc. (0–6), chiffre Flagg 0
  (15 déc., 1re vidéo avec « c'est Flagg ! »), duels de légendes Russell-Wilt 17 et Nash-Kidd 16. Effet joueur toujours dominant ; heures fixes.
**Verdicts.** Aucune date de bilan échue (« 5 trucs » DM : mer. 23 déc. ; chiffre accroche nommée : dim. 27 déc.). Points d'étape : chiffre « c'est Flagg ! »
0 like (joueur peu porteur, pas l'accroche : 1 seule vidéo concernée) ; « 5 trucs » DM : Maxey/Mitchell/Brunson/Towns concernés, 39 / 22 / 21 likes, à trancher le 23.
**Veille (16 déc.).** YouTube Shorts (TunePocket, SEJ, Tubefilter, MediaPost) : rien de neuf (fraîcheur, recherche, originalité). Reels (SocialPilot, MAJ sept.) :
inchangé (partages en DM, temps de visionnage). TikTok (ttcalculator, récap 2026) : indexation « recherche d'abord » (voix, texte à l'écran, légende),
temps de visionnage absolu, moins de découverte par hashtags. Facebook (Meta, mars 2026) : originalité récompensée, re-publications moins poussées.
Comptes basket sans visage : pas de donnée chiffrée nouvelle. → rien qui change les priorités ; l'originalité confirme le risque des exercices republiés.
**Changements (2).**
1. *Exercice — reprise de la boucle* (drill/main.py) : correctif de chaîne ci-dessus (pas une expérience). Mesure : exercices republiés vs 1re diffusion
   (likes Instagram, vues YouTube), bilan **dim. 27 déc.** ; si les republications font nettement moins, proposer à Mathieu de nouveaux exercices ou moins d'exercices.
2. *Duel — stars en activité avec photo* (duel/SERIE.md : consigne du labo + 8 duels ajoutés en tête du programme : Wemby-Gobert, Dončić-LeBron, SGA-Jokić,
   Tatum-Brown, Edwards-Morant, Curry-Trae, Brunson-Mitchell, Durant-Kyrie). Hypothèse : les 6 duels restants étaient tous des légendes en silhouette ;
   les duels « 2 photos » font 28 likes / ~630 vues YouTube de médiane contre 25 / ~350. Règle : au plus 1 duel de légendes par semaine. Rythme et créneaux
   inchangés (tâche programmée du duel non modifiée). Pas de changement de rendu. Mesure : likes + commentaires Instagram et vues YouTube des duels
   (réf. 21 likes, 18 com. en 5 duels, ~390 vues). À partir du duel préparé jeu. 17 déc. (sam. 19). **Bilan : dim. 27 déc.**
**Non changé, volontairement.** Chiffre et « 5 trucs » (expériences en cours). Action : 2 vues YouTube mesurées seulement, Instagram en hausse (37).
**Idées en attente.** Action : titre YouTube plus « recherchable » (≥ 5 vues YouTube d'abord) ; TikTok : dire le mot-clé à voix haute dans la 1re phrase
(indexation par la voix) ; exercices : nouveaux exercices (Mathieu) ou rythme réduit si la republication décroche ; jeton YouTube « lecture des stats » (Mathieu).

### 13 déc. 2026 (dim.) — 6e passage
**Chaîne.** OK : toutes les vidéos de la file jusqu'au 13 déc. 18:00 publiées sur les 4 réseaux (TikTok compris). Pas de chiffre
les 10 et 12 déc. : « Aucun match terminé cette nuit » (nuits creuses de la Coupe NBA, comportement normal). Rapport : relève l'avant-veille
(vidéos du 12 déc. pas encore mesurées). Vues YouTube manquantes/illisibles : duel Iverson-Curry, action Kyrie 2016, « 5 trucs » Brown (0, compteur raté ?).
**Mesure.** Abonnés : Instagram **469–470** (+3 depuis le 9 déc.), YouTube **65** (+8), Facebook 1, TikTok non relevé.
- **YouTube, médiane des vues ~J+1, 5–11 déc. vs 21 nov.–4 déc.** : duel **884 vs 352 (+150 %)** (1 243 / 527 / 1 114 / 389 / 884) ;
  chiffre **888 vs 320** (1 457 / 877 / 325 / 898 / 927 / 774) ; « 5 trucs » **558 vs 262 (×2)** (1 118 / 558 / 562 / 306 ; Brown 0 exclu) ;
  exercice **458 vs 447 (=)** (22 / 193 / 549 / 495 / 238 / 458 / 831) ; action **256** (Kawhi 225, Lillard 286 ; Jordan 211) = format le plus faible sur YouTube.
- **Instagram, médiane des likes, 7–13 déc. vs 23 nov.–6 déc.** : « 5 trucs » **50 vs 29 (+72 %)** (Morant 139, Tatum 97, Booker 50, Trae 48, Brown 26) ;
  duel 27 vs 25 mais **commentaires 33 en 5 duels vs 11 en 9** ; chiffre **11 vs ~15** (Jokić 4, Curry 7, Towns 11, Mitchell 30, Wemby 33) ;
  exercice **13 vs 21 (−38 %)** (Tennis ball 1, Form shooting 5) ; action **37 vs ~63** (Kawhi 28, Lillard 37, Vince Carter 38).
- Meilleures : « 5 trucs » Morant 139 / Tatum 97, duel LeBron-Curry 122 likes + 1 114 vues YT, chiffre Wemby 1 457 vues YT.
  Pires : exercice Tennis ball 1 like, chiffre Jokić 4 / Curry 47 pts 7 likes (!), Thompson 3. Effet joueur toujours dominant ; heures fixes.
**Verdicts (bilans du 13 déc.).**
1. *Chiffre — Flagg retiré des `STARS`* : **GARDÉ (neutre)**. YouTube 836 depuis le 7 déc. (325 / 898 / 927 / 774) vs réf. ~960 (−13 %) ;
   Instagram en baisse (11 vs 34) mais sans nuit Flagg concernée : baisse due aux joueurs/nuits, pas au réglage. Entre −20 % et +20 % → on garde l'état actuel.
2. *Duel — « réponds en 1 mot »* : **GARDÉ**. Commentaires Instagram : Jokić-Shaq 6, Edwards-SGA 8, Russell-Wilt 2 (1 jour) = 16 en 3 duels
   (réf. 4 en 5 duels) ; vues YouTube 389 / 884 = médiane 636 vs réf. ~520 (+22 %). Likes en baisse (17–27) mais affiches moins vendeuses que LeBron-Curry.
3. *Exercice — titre YouTube « Exercice basket »* : **GARDÉ**. 8 exercices depuis le 4 déc. : médiane **476** vues (854 / 22 / 193 / 549 / 495 / 238 /
   458 / 831) vs réf. 353 (+35 %) et 259 sur les 7 jours d'avant (+84 %).
4. *« 5 trucs » — appel au partage en DM* : en cours (Morant/Tatum/Booker/Trae/Brown pas concernés ou trop tôt) → bilan mer. 23 déc.
**Veille (13 déc.).** Recherches YouTube Shorts, Reels, TikTok, Facebook Reels, Shorts sans visage : rien de nouveau depuis le 9 déc. (mêmes sources :
fraîcheur + recherche et originalité sur YouTube, partages en DM sur Reels, partages/revisionnages sur TikTok, originalité sur Facebook).
**Changement (1).**
1. *Chiffre — plus d'accroche mystère* (chiffre/pick.py, `hook_of`, cas par défaut) : « Le meilleur joueur de la nuit, c'est lui. » devient
   « Le meilleur joueur de la nuit, c'est Mitchell ! » (voix de la 1re seconde, 1re ligne de légende TikTok/Instagram/Facebook, titre écran
   « LE MVP DE LA NUIT / C'EST MITCHELL »). Hypothèse : décision de Mathieu (« toujours nommer le joueur tôt ») + effet du titre YouTube nommé (×400) :
   entendre/lire le nom dès la 1re seconde retient mieux que « c'est lui ». Aperçu vérifié (nuit du 12–13 déc., 23,3 s, titre lisible, rien ne déborde ;
   les noms longs sont réduits automatiquement à 1 000 px). Mesure : likes Instagram du chiffre (réf. médiane 11 sur 7 j, ~15 sur 2 sem.) et vues
   YouTube (réf. ~840), en séparant les vidéos qui ont cette accroche. À partir du chiffre du 14 déc. **Bilan : dim. 27 déc.** (accroche tirée seulement
   pour l'angle par défaut : attendre ≥ 3 vidéos concernées).
**Non changé, volontairement.** « 5 trucs » (test DM en cours), duel et exercice (gardés aujourd'hui, une variable à la fois). Action : < 5 vues YouTube
mesurées et rythme décidé par Mathieu.
**Idées en attente.** **Action : titre YouTube plus « recherchable »** (format le plus faible sur YouTube, ~250 vues, alors que 1er sur Instagram début déc.) —
à tester quand ≥ 5 vues YouTube seront mesurées ; exercice : surveiller la baisse Instagram (13 likes de médiane, YouTube en hausse) ; proposer à Mathieu
un 4e créneau action (à revoir : Instagram de l'action en baisse cette semaine) ; séries YouTube Shorts (réglage de chaîne, Mathieu) ; jeton YouTube
« lecture des stats » (Mathieu) ; « 5 trucs » ~60 s.

### 9 déc. 2026 (mer.) — 5e passage
**Chaîne.** OK : toutes les vidéos du 7 au 9 déc. publiées sur les 4 réseaux (action Kawhi 2019 partie à 20:00). Rapport quotidien : tourne,
mais part en retard (cron vers 04h–06h → rapporte l'avant-veille) ; le rapport des vidéos du 8 déc. n'est pas encore passé.
**Correctif de mesure** : les vues YouTube viennent du compteur public (l'API refuse : « insufficient authentication scopes », jeton à
re-autoriser par Mathieu s'il le souhaite) et ce compteur est parfois illisible ; un relevé raté écrasait alors une vue déjà notée
(Wemby-Shaq 1 243 → vide le 7 déc.). `save_perf` (publish/report.py) garde désormais les vues déjà relevées ; Wemby-Shaq 1 243 restauré.
Restent sans vue YouTube : duel Iverson-Curry et action Kyrie 2016 (vidéos bien en ligne d'après la file, compteur jamais lu).
**Mesure.** Abonnés : Instagram **467** (+8 depuis le 6 déc.), YouTube **57** (+7), Facebook 1, TikTok non relevé.
- **YouTube, médiane des vues ~J+1, 2–8 déc. vs 18 nov.–1er déc.** : « 5 trucs » **786 vs 250 (×3)** (271 / 1 014 / 1 118 / 558) ;
  duel **527 vs 320 (+65 %)** (352 / 1 243 / 527) ; chiffre **877** (632 / 927 / 1 457 / 877 / 325) vs ~2 avant le titre explicite ;
  exercice **371 vs 259 (+43 %)** (854 / 22 / 193 / 549) ; action : Jordan 211 seulement (pas de 2e mesure).
- **Instagram, médiane des likes, mêmes périodes** : « 5 trucs » **44 vs 29,5 (+49 %)** (Morant **134**, Tatum **95**, records) ;
  duel **43 vs 17,5 (+146 %)**, commentaires 19 vs 10 (LeBron-Curry 119 / 9 com., Dončić-SGA 80 / 8) ; exercice 28,5 vs 17,5 (+63 %) ;
  chiffre 15 vs 6 (+150 %) ; **action 64** (Kyrie 81, LeBron 64, Jordan 42) = meilleur format par vidéo.
- Meilleures : Morant 134, LeBron-Curry 119, Tatum 95, action Kyrie 81, Dončić-SGA 80. Pires : exercice Tennis ball **1** (J+1),
  chiffre Thompson 3, Jokić 4, Curry 7 (6–8 déc.), « 5 trucs » Kyrie 3. Effet joueur toujours dominant ; heure : créneaux fixes, illisible.
**Verdicts.**
1. *Arène* (décision de Mathieu, bilan à partir du 7 déc.) : **GARDÉE**. Formats arène en hausse nette sur les 2 réseaux mesurables
   (« 5 trucs » YouTube ×3 / Instagram +49 % ; duel +65 % / +146 %), plus que l'exercice resté en visuel classique (+43 % / +63 %),
   qui mesure la hausse générale de la chaîne. Aucune raison de revenir au rendu « classic ».
2. Flagg retiré des `STARS`, duel « réponds en 1 mot », exercice « Exercice basket » : bilans le dim. 13 déc. (pas encore échus).
   Exercice : 854 / 22 / 193 / 549 vues YouTube jusqu'ici ; Instagram en baisse sur les 2 derniers (Tennis ball 1, Form shooting 3 à 4 h).
**Veille (9 déc.).** YouTube (AIR Media-Tech, mois par mois) : **séries de Shorts en ligne partout depuis le 19 nov.** (saisons/épisodes,
badge « Nouvelle vidéo » 24 h) → conseil : regrouper les Shorts d'une série et garder un jour fixe ; rien de spécifique aux Shorts le 4 déc.
Reels (SocialPilot, MAJ 23 sept., rien depuis) : temps de visionnage, likes/portée, **partages en DM/portée (1er signal pour les
non-abonnés)**. TikTok (Buffer) : partages et revisionnages > likes ; 3–5 hashtags ; 2–3 mots-clés dans légende + texte à l'écran ;
légendes qui lancent la conversation. Facebook (Social Media Examiner, avr. 2026) : originalité (1er uploader suivi), pertinence de niche.
**Changement (1).**
1. *« 5 trucs » — appel au partage en DM* (top10/main.py `schedule()`, consigne dans top10/SERIE.md) : ligne « 📩 Envoie-la à un pote
   fan de NBA » sous la légende Instagram, Facebook et TikTok (YouTube inchangé). Hypothèse : les partages en DM sont le 1er signal de
   diffusion des Reels hors abonnés ; un appel explicite en déclenche plus. Mesure : médiane likes + commentaires Instagram (réf. 44) et
   vues YouTube (témoin, réf. ~790). À partir du 1er épisode mis en file après le 9 déc. (pas Brown ni Trae, déjà en file).
   **Bilan : mer. 23 déc.** Pas de changement de rendu (légende seulement) → pas d'aperçu vidéo nécessaire.
**Non changé, volontairement.** Chiffre, duel, exercice : une expérience en cours chacun (bilans 13 déc.). Action : meilleur format,
rythme décidé par Mathieu.
**Idées en attente.** **Action : proposer à Mathieu un 4e créneau** (7 épisodes, 42–81 likes) ; **séries YouTube Shorts** (regrouper
« 5 trucs », duels, actions en séries dans YouTube Studio : réglage de la chaîne → à faire par Mathieu) ; re-autoriser le jeton YouTube
avec la portée « lecture des stats » pour des vues fiables (Mathieu) ; « 5 trucs » ~60 s (Virlo) ; exercice : surveiller la baisse Instagram.

### 6 déc. 2026 (dim.) — 4e passage
**Chaîne.** La publication repart (lancements manuels/tâches, vidéos à l'heure depuis le 3 déc.). Mais le **rapport de 21h n'a pas tourné
les 4 et 5 déc.** : cron GitHub parti après minuit (02h05, 02h14) → l'étape « Attendre 21h » visait le 21h suivant (19 h d'attente) →
annulé au bout de 15 min. Corrigé (report.yml : attente seulement dans les 3 h avant 21h ; un cron parti avant midi rapporte l'avant-veille).
Rapports des 3, 4 et 5 déc. relancés par le labo → vues des 3–4 déc. relevées à J+2/J+3 (un peu gonflées) ; il manque chiffre/action/exercice
du 3 déc. et le duel du 4 déc.
**Mesure.** Abonnés : Instagram **459** (+11 depuis le 3 déc.), YouTube **50** (+6), Facebook 0, TikTok non relevé.
- **YouTube (vues ~J+1)** : la chaîne décolle depuis le 4 déc. **Chiffre** 989 / 632 / 927 / **1 446** (titre explicite) contre 1 / 0 / 8 / 2 / 4
  avant ; **« 5 trucs »** 253 / 271 puis **1 014 (Gobert) / 1 107 (Embiid)** contre ~250 ; **duel** 632 / 352 / **1 243** (Wemby-Shaq) ;
  **exercice** 175, **854** (Cone zigzag, 1er titre « Exercice basket »), 22 (Attack & finish, relevé tôt ?) ; **action** Jordan 1998 : 211.
- **Instagram, médiane des likes, 29 nov.–5 déc. vs 15–28 nov.** : chiffre **34 vs 15 (+127 %)** ; « 5 trucs » 29 vs 37 (−22 %, tiré par Flagg 2
  et Kyrie 3 pendant le creux des 1er–2 déc. ; Gobert 29, Embiid 43 ensuite) ; duel 25 vs 21,5 (+16 %) mais **commentaires 4 vs 56** ;
  exercice **30,5 vs 11 (+177 %)** ; **action 63 / 42 / 63 / 66** (Ray Allen, Jordan, LeBron 2016, Kyrie 2016) → meilleur format Instagram.
  Le creux général des 1er–2 déc. (2–8 likes partout) est terminé : 25 à 63 likes sur toutes les vidéos des 3–5 déc.
- Meilleures (7 j) : action Kyrie 66 et LeBron 63, exercice Attack & finish 57, Wemby 47 et 40, Embiid 43, Kobe-Shaq 42.
  Pires : Jokić chiffre 2, Flagg 2, combo 2, Kyrie « 5 trucs » 3, Ausar Thompson 3 (6 déc., nuit sans star), Curry-Durant 4.
- Effet joueur toujours fort (chiffre : Wemby/Giannis/Dončić 34–47 vs Siakam 15, Thompson 3) ; l'heure ne joue pas (créneaux fixes).
**Verdicts.**
1. *Chiffre — titre YouTube explicite* (bilan 6 déc.) : **GARDÉ**. Médiane ~960 vues contre ~2 (×400). Le problème venait bien du titre.
2. *Duel — accroche « affirmation choc » en « tu »* (bilan 6 déc.) : **GARDÉ**. YouTube médiane ~500 (409 / 632 / 352 / 1 243) contre 206
   (+140 %) ; Instagram +16 %. Revers : les commentaires ont disparu → expérience suivante (ci-dessous).
3. *Exercice — titre « Exercice basket »* (bilan 13 déc.) : 854 puis 22, trop tôt.
4. *Arène* : décision de Mathieu, bilan à partir du 7 déc. Premiers signes favorables (« 5 trucs » ×4 et duel Wemby-Shaq 1 243 sur YouTube,
   Instagram revenu au niveau d'avant), mais à séparer de la hausse générale de la chaîne depuis le 4 déc.
**Veille (6 déc.).** Virlo sports (6 oct.–16 nov., MAJ 19 nov., inchangé) : « tu » 27,6 %, histoire teasée 27,2 %, affirmation choc 27,1 %,
**question 19,1 % (pire type d'accroche, mais une question en FIN reste l'appel au commentaire)** ; vidéos qui percent : 62 s de médiane.
Reels (SocialPilot, MAJ sept. 2026, rien de neuf) : partages en DM = signal n°1, puis temps de visionnage ; légendes à mots-clés ; texte à l'écran.
YouTube Shorts (MediaPost, Android Authority, Tubefilter, SEJ) : contenu original favorisé, réuploads pénalisés, fraîcheur + recherche.
Facebook Reels : rien de nouveau. Pas d'étude récente sur les heures.
**Changements (2).**
1. *Chiffre — Flagg retiré des `STARS`* (chiffre/pick.py) : plus de bonus +5 pour lui (chiffre 4 et 2 likes, « 5 trucs » 2 likes, 2 vues
   YouTube). Hypothèse : à perf proche, une vraie star fait 10× plus. Testé (is_star, build sur la nuit d'exemple). Rendu inchangé.
   Mesure : likes Instagram du chiffre (réf. médiane 34) et vues YouTube (réf. ~960). À partir du chiffre du 7 déc. **Bilan : dim. 13 déc.**
2. *Duel — question finale « réponds en 1 mot »* (duel/SERIE.md, « Consignes du labo ») : outro « Alors… réponds en un mot en commentaire :
   X ou Y ? », `cta` « RÉPONDS EN 1 MOT 👇 », dernière ligne de légende « Réponds en 1 mot : X ou Y ? 👇 ». Hypothèse : une réponse sans
   effort ramène les commentaires (4 sur 5 duels, contre 56 avant). Mesure : commentaires Instagram + vues YouTube (réf. ~500). À partir du
   prochain duel préparé (après LeBron-Curry du 8 déc.). **Bilan : dim. 13 déc.** (ou dès 4 duels).
**Non changé, volontairement.** « 5 trucs » et exercices : en forte hausse, expérience exercice en cours. Action : meilleur format, rythme décidé par Mathieu.
**Idées en attente.** **Action : proposer à Mathieu un 4e créneau** (4 épisodes à 42–66 likes, condition du 29 nov. remplie) ; « 5 trucs » :
titre YouTube avec mot-clé + année si l'exercice confirme ; exercices ~60 s ; vérifier les vues de l'exercice du 5 déc. (22) au prochain rapport.

### 2 déc. 2026 (mer.) — 3e passage
**⚠️ Problème de chaîne (notifié à Mathieu).** Les crons GitHub ne partent presque plus depuis le 1er déc. : « Publication auto »
seulement 2 passages programmés en 2 jours (1er déc. 08:19 UTC, 2 déc. 06:02 UTC) au lieu de toutes les 30 min ; les vidéos
fabriquées le jour même partent grâce à l'attente de `wait_next.py`, mais celles programmées d'avance le soir non :
duel Wemby-Jokić et exercice combo du 1er déc. partis vers 23h45, **action Jordan 1998 (2 déc. 20:00) toujours pas publiée à
21h45** ; **exercice du 2 déc. jamais fabriqué** (drill.yml non lancé), rapport du 2 déc. pas encore lancé à 21h45. Le labo n'a
pas pu relancer « Publication auto » lui-même (action refusée) → à faire par Mathieu. Piste : déclencher aussi la publication
depuis les tâches programmées ou un cron moins fréquent, à voir avec Mathieu (le labo ne touche pas à la chaîne sans lui).
**Mesure.** Abonnés : Instagram 448 (+5 depuis le 29 nov.), YouTube 42 (+3), Facebook 0, TikTok non relevé.
Vues YouTube ~J+1 relevées jusqu'aux vidéos du 30 nov. (rapport du 1er déc.) ; Instagram : likes (ig-stats du 2 déc. 21h45).
- **Chiffre — YouTube** : **Wemby 40 pts, 1er titre explicite (30 nov.) : 989 vues** contre 1 / 0 / 8 / 2 / 4 du 24 au 29 nov.
  (titres sans nom ni stat). 1 seule vidéo → à confirmer (Jokić 1er déc., Siakam 2 déc. pas encore relevés).
  Instagram, likes : Tatum 55, Wemby 38, Flagg 2, Coby White 4, Wemby 47, Jokić 2, Siakam 5 (12 h).
- **Duel — YouTube** : Kobe-LeBron 231, Curry-Kobe 181 → **Giannis-Jokić 409, Curry-Durant 632** (accroche « affirmation choc ») :
  médiane 520 vs 206 (+150 %). Instagram, likes : 17, 4, 7 (Wemby-Jokić publié à 23h45) contre 13 / 28 / 23 avant → en baisse.
- **« 5 trucs » — YouTube** : 248 / 199 / 301 / 253 (stable, ~250). Instagram : Durant 30, Jokić 19, **Flagg 2, Kyrie 2 (9 h)**.
- **Exercice — YouTube** (8 vidéos, médiane 353) : 7 derniers jours (25–30 nov.) 70 / 259 / 573 / 447 / 175 → médiane 259 contre
  588 (22–24 nov.) ; meilleur format YouTube avec le chiffre « star ». Instagram : 24 / 31 / 14 puis 2 (combo, publié à 23h47).
- **Action** : Ray Allen 63 likes Instagram (meilleur score depuis le 15 nov.), pas encore de vues YouTube relevées.
- **Alerte Instagram** : depuis le 1er déc., TOUTES les vidéos font 2–7 likes, y compris l'exercice (visuel classique, non
  concerné par l'arène) → baisse générale du compte (heures de publication décalées ? portée), pas seulement l'arène.
  Arène sur YouTube : Curry-Durant 632 (meilleur duel). Trop tôt pour juger l'arène : bilan prévu par Mathieu à partir du 7 déc.
- Meilleures (Instagram, 14 j) : action Ray Allen 63, Tatum 55, Wemby 47, SGA 40, Edwards 37, V-dribble côté 31, Durant 30.
  Pires : Flagg (chiffre 2, « 5 trucs » 2), Jokić chiffre 2, Kyrie 2, combo 2, Curry-Durant 4.
**Verdicts.**
1. *Superstars dans le chiffre* (bilan du jour) : **gardé**. Nuits « star » Tatum 55 / Wemby 38 / Wemby 47 contre 2–5 pour les
   nuits sans star grand public (Coby White, Siakam) ; la médiane brute des 7 j (5 likes) est tirée vers le bas par la chute générale
   d'Instagram depuis le 1er déc. Exception nette : **Flagg** (dans la liste) fait 4 et 2 likes, 2 vues YouTube → à retirer de `STARS`
   au prochain passage (pas maintenant : l'expérience « titre YouTube » du chiffre court jusqu'au 6 déc.).
2. *Titre YouTube explicite du chiffre* (bilan 6 déc.) : très bon départ (989 vs ~2), à confirmer.
3. *Accroche « affirmation choc » des duels* (bilan 6 déc.) : YouTube +150 %, Instagram en baisse (mais chute générale) → à trancher dimanche.
**Veille (2 déc.).** Virlo sports (6 oct.–16 nov., MAJ 19 nov., inchangé) : « tu » 27,6 %, histoire teasée 27,2 %, affirmation choc
27,1 %, question 19,1 % ; tutoriels 31,6 % de vidéos à 2× (4,4× en médiane) ; commentaire d'actu : 66 % des vidéos ont du texte à
l'écran en 1re image, médiane ~68 s. YouTube Shorts (TunePocket, SEJ, Tubefilter) : priorité à la fraîcheur (Shorts > ~30 j peu
poussés) et **Shorts de plus en plus servis dans la recherche, surtout pour les « comment faire » / éducatifs** → titres avec le
mot-clé que les gens tapent. Reels / Facebook : rien de nouveau depuis le 29 nov. (originalité, mots-clés dans la légende).
**Changement (1).**
1. *Exercice — titre YouTube avec mot-clé cherché* (drill/main.py, `yt_title`, YouTube seulement) : « Ton pull-up part en avant ?
   Exercice basket : Pull-Up · 1 Dribble 🏀 #Shorts » au lieu de « … Le drill Pull-Up · 1 Dribble ». Hypothèse : en France on cherche
   « exercice basket », pas « drill » ; les Shorts tutoriels sont désormais servis via la recherche. Titres vérifiés pour les 33
   exercices (60 à 94 caractères). Rendu vidéo, Instagram, Facebook, TikTok inchangés. Mesure : médiane des vues YouTube J+1 des
   exercices (réf. 353 sur 8 vidéos, 259 sur les 7 derniers jours). À partir du prochain exercice fabriqué. **Bilan : dim. 13 déc.**
   (≥ 5 exercices).
**Non changé, volontairement.** Chiffre et duels : expériences en cours (bilan 6 déc.). « 5 trucs » : stable sur YouTube, Instagram
illisible cette semaine (chute générale). Arène : décision de Mathieu, bilan à partir du 7 déc.
**Idées en attente.** Retirer Flagg de `STARS` (6 déc.) ; duel : question finale « réponds en 1 mot » ; exercices ~60 s ;
« 5 trucs » : titre YouTube avec mot-clé + année (« … NBA 2026 ») si l'exercice confirme ; fiabiliser la publication du soir
(crons GitHub) avec Mathieu.

### 29 nov. 2026 (dim.) — 2e passage
**Mesure.** Abonnés : Instagram 443 (+17 depuis le 25 nov.), YouTube 39 (+6), Facebook 0, TikTok non relevé.
Vues : toujours YouTube seul (Instagram #10, Facebook, TikTok non lisibles) ; `perf_history.json` commence le 22 nov.
→ pas encore de « 2 semaines d'avant » pour YouTube. Aucune vue relevée pour les vidéos du ven. 27 nov. (rapport incomplet ce jour-là).
- **YouTube, médiane des vues ~J+1 (22–29 nov.)** : exercice **424** (646 / 140 / 588 / 70 / 259 / 573) ; duel 231 (231 / 181 / **409**
  Giannis-Jokić) ; « 5 trucs » 248 (248 / 199 / 301) ; quiz 785 (1 vidéo, arrêté) ; **chiffre : 967 et 867 (combos des 22–23 nov.)
  puis 1 / 0 / 8 / 2 depuis le passage en solo (24, 25, 26, 28 nov.)** alors que les autres formats publiés les mêmes jours
  font des centaines de vues → **anomalie propre au chiffre sur YouTube** (vidéos pas poussées ou bloquées : à vérifier par Mathieu
  dans YouTube Studio, le labo n'a pas accès aux statuts ni aux comptes).
- **Instagram, médiane des likes, 7 j (22–29 nov.) vs 2 semaines d'avant (8–21 nov.)** : chiffre 12 vs 11 (+9 %) ;
  « 5 trucs » 32 vs 29 (+10 %) ; duel 20 vs 21,5 (−7 %, commentaires 6 vs 49) ; exercice 15,5 vs 11 (**+41 %**) ;
  **action Ray Allen 2013 : 62 likes** (1 vidéo, meilleur score de la semaine, tous formats confondus).
- Meilleures : action Ray Allen 62, Tatum 41 pts 55, SGA « 5 trucs » 40, Wemby 44 pts 38, Edwards « 5 trucs » 37, V-dribble côté 31.
  Pires : Flagg 34 pts 2, Coby White 37 pts 3, fingertip (en cours) 20, Murray-Adebayo 6, pull-up 2.
- **Effet joueur** toujours écrasant sur le chiffre : Tatum 55, Wemby 38 contre Flagg 2, Coby White 3, McDaniels 12.
**Verdicts.** Aucune date de bilan passée. Points d'étape : (1) *superstars dans le chiffre* (bilan mer. 2 déc.) — depuis le 25 nov. :
Tatum 55, Wemby 38, Flagg 2, Coby White 3 (nuits sans star au-dessus) ; (2) *accroche « affirmation choc » des duels* (bilan dim. 6 déc.) —
1er duel concerné Giannis-Jokić (sam. 28) : 17 likes / 2 com. Instagram mais **409 vues YouTube, meilleur duel** ; Curry-Durant (lun. 30)
et Wemby-Jokić (mar. 1er) l'appliquent aussi.
**Veille (29 nov.).** Virlo sports (vidéos du 6 oct. au 16 nov. 2026, MAJ 19 nov.) : accroches « tu » 27,6 % à 2× les vues, action dès
la 1re image 26,5 %, texte à l'écran dans 59,5 % des vidéos ; vidéos qui percent : médiane 62 s (51 s pour l'ensemble) ; tutoriels 4,4×,
commentaire d'actu 3,2×, listes 3,1×. YouTube (OutlierKit, MAJ 3 nov.) : depuis le 1er oct., les Shorts originaux sont favorisés, les
gabarits répétés « sans apport » moins poussés ; bonus de publication Shorts testé hors France
(NoobClaw : une chute brutale de TOUTES les vidéos le même jour = problème d'éligibilité du compte ; ici seul le chiffre chute).
Reels (SocialPilot, sept. 2026) : pénalité d'originalité étendue (contenus à 70 % identiques), légendes à mots-clés clairs.
Facebook Reels : sources faibles (FluxNote, mars 2026 : 5–7 Reels/semaine, 18–21 h en semaine) → rien à changer.
**Changement (1).**
1. *Chiffre de la nuit — titre YouTube explicite* (chiffre/pick.py, `youtube_title` en mode solo, YouTube seulement) :
   « Prénom Nom : 31 pts, 18 reb, 10 pd cette nuit 🤯 #NBA #Shorts » au lieu de l'accroche seule (« Le meilleur joueur de la nuit,
   c'est lui », « Personne n'a fait mieux que Flagg cette nuit »). Hypothèse : un titre sans nom ni chiffre, quasi identique chaque
   jour, est classé comme gabarit répété et n'est pas proposé ; les combos (titrés avec les deux noms) faisaient ~900 vues.
   Instagram/TikTok/Facebook inchangés → l'expérience « superstars » reste mesurable sur Instagram. Testé sur la nuit d'exemple
   (71 caractères). Rendu vidéo inchangé. Mesure : vues YouTube J+1 du chiffre (réf. médiane 1,5 depuis le 24 nov., ~900 avant).
   À partir du lun. 30 nov. 08:00. **Bilan : dim. 6 déc.** Si toujours ~0 : le problème vient de la chaîne/des vidéos, pas du titre.
**Non changé, volontairement.** Duels et chiffre (Instagram) : expériences en cours. « 5 trucs » stable (+10 %). Exercices en hausse.
Action : 1 seule vidéo, rythme décidé par Mathieu (3/semaine, 1er épisode de la tâche le mer. 2 déc. 20:00).
**Idées en attente.** Si l'action confirme (≥ 2 épisodes au-dessus de 40 likes), proposer à Mathieu un 4e créneau ; exercices plus
longs (~60 s, Virlo) ; duel : question finale « réponds en 1 mot » ; vérifier pourquoi le rapport du 27 nov. n'a relevé aucune vue.

### 25 nov. 2026 (mer.) — 1er passage
**Mesure.** Vues : seules celles de YouTube sont lisibles (Instagram #10, Facebook read_insights, TikTok non relevé) ;
`perf_history.json` n'a que 9 vidéos (22–24 nov.) → données trop maigres pour YouTube seul. Instagram (likes, ig-stats
du 25 nov. 20:45, 426 abonnés, +37 depuis le 15 nov.) sert donc de mesure principale.
- **YouTube (vues ~J+1)** : chiffre 967 (Wemby-Herro), 867 (Murray-Adebayo), **1** (McDaniels, 24 nov. : anomalie
  probable du compteur public ou vidéo bloquée → à surveiller) ; drill 646 / 140 / 588 ; quiz 785 ; « 5 trucs » Giannis
  248 ; duel Kobe-LeBron 231. → sur YouTube, les formats courts du quotidien font ~3× les séries.
- **Instagram, médiane des likes, 7 derniers jours (18–25 nov.) vs 2 semaines d'avant (4–17 nov.)** :
  chiffre 12 vs 15 (−20 %) ; « 5 trucs » 32,5 vs 29 (+12 %) ; duel 18 vs 41,5 (**−57 %**, commentaires 36 → 10 → 1 → 0 → 0) ;
  exercice 11 vs 7 (+57 %, retreat 39 et two-ball 22 en tête).
- Meilleures : Jordan-LeBron 59 likes / 36 com., Wemby 43 pts 51, « 5 trucs » Dončić 48, Wemby-Herro 44, Tatum 39 en 13 h.
  Pires : pull-up 2, Harden-Sengun 4, Flagg 4, quiz 2–4, Kobe-LeBron 11.
- **Effet joueur** (chiffre, likes) : superstar ≈ 15 (Dončić 34/18/10, Tatum 39, Giannis 12, Curry 15, SGA 10), Wemby 15–51,
  autres ≈ 6 même sur 50 pts (Cunningham 52 pts → 6, Harden 51 pts → 4). C'est le 1er facteur, loin devant l'accroche.
- Heure / accroche / durée : pas d'effet lisible (créneaux fixes par format, joueur qui écrase tout).
**Verdicts.** Aucune expérience du labo à trancher (1er passage). Chiffre en solo depuis le 24 nov. : trop tôt.
**Veille (25 nov.).** Virlo sports (6 oct.–16 nov. 2026, 14 933 vidéos) : accroches « tu » 27,6 % à 2× les vues, action
dès la 1re image 26,5 %, tutoriels 31,6 % (bon signe pour les exercices) ; commentaire d'actu : « affirmation choc » 28,3 %.
YouTube Shorts : priorité au contenu original (pas de reprise de clips), Shorts > ~30 jours peu poussés (théorie Joos, SEJ).
Reels (SocialPilot, sept. 2026) : 1re image décisive, partages en DM très pondérés, légendes à mots-clés > hashtags,
comptes « agrégateurs » pénalisés. Facebook Reels (NestScale, oct. 2026) : 15–30 s, 3–5 hashtags précis.
**Changements (2).**
1. *Chiffre de la nuit — priorité aux superstars* (chiffre/pick.py, `STARS` + `is_star`) : bonus +5 au score d'impact
   (comme les Français ; Wemby +8) pour ~22 stars grand public (LeBron, Curry, Dončić, Giannis, SGA, Jokić, Edwards, Durant,
   Tatum, Embiid, Flagg, Kyrie, Morant, Booker, J. Brown, Trae, Brunson, D. Mitchell, Harden, A. Davis, Leonard, Lillard),
   prénom vérifié (pas Seth Curry ni Bronny). Hypothèse : à perf proche, une star fait ~2,5× plus. Testé sur la nuit
   d'exemple (rendu OK). Mesure : médiane likes Instagram du chiffre (réf. 15) et vues YouTube J+1 (réf. ~900).
   **Bilan : mer. 2 déc.**
2. *Duel — accroche « affirmation choc » en « tu »* (duel/SERIE.md, « Consignes du labo ») à partir du duel préparé le
   jeu. 26 nov. (publié sam. 28). Hypothèse : la question « X ou Y ? » s'use ; une affirmation chiffrée + retournement
   retient mieux. Mesure : médiane likes Instagram (réf. 18 sur 7 j, 41,5 avant), commentaires, vues YouTube (réf. 231).
   **Bilan : dim. 6 déc.**
**Idées en attente.** Duels plus courts (YouTube) ou photos des deux joueurs (jordan.png, kobe.png… à demander à Mathieu) ;
exercices : plus de dribble « sous pression » (retreat, two-ball en tête) ; accès aux vues Instagram/Facebook/TikTok
(permissions des applis : à faire par Mathieu, le labo n'y touche pas) ; question de fin « réponds en 1 mot » pour les duels.

### 23 nov. 2026 — mise en place
- Historique durable des vues par vidéo créé (`publish/perf_history.json`, rempli chaque soir à partir du 24 nov.).
- Point de départ (likes Instagram, 9–21 nov.) : duels 18–58 likes et jusqu'à 36 commentaires ; « 5 trucs fous » 25–47 ;
  chiffre de la nuit Wemby 33–51, autres joueurs 1–18 ; exercices 6–25 ; quiz 0–12 (arrêté).
- Programme en vigueur : chiffre 8:00 tous les jours ; « 5 trucs fous » lun/mar/mer/ven/sam 12:30 ;
  exercice 18:00 tous les jours ; duels lun/mar/jeu/ven/sam 20:00.
