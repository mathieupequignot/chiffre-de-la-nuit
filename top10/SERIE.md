# Série « 5 trucs fous sur… » — mode d'emploi et carnet d'apprentissage

Ce fichier est lu (et mis à jour) à chaque nouvel épisode. Il contient la recette du format,
les règles à ne jamais enfreindre et ce qu'on a appris épisode après épisode.

## La recette (v1 — 9 nov. 2026)
- **5 faits**, vidéo de **30 à 40 s**, décompte du n°5 au n°1, barre de progression en haut.
- **Accroche dès la 1re image** : titre géant (« 5 TRUCS FOUS / SUR <JOUEUR> ») + phrase d'accroche
  à la voix (« Tu crois connaître X ? … »). Jamais d'écran vide au début.
- **Sous-titres mot à mot** (mot prononcé en jaune), voix « Mathieu NBA » (eleven_v3, +12 % de vitesse),
  balises d'émotion [excited], [laughs], [surprised] avec parcimonie.
- **Le n°1 est la meilleure chute** : drôle ou improbable (c'est lui qui fait partager). Le n°5 doit déjà
  accrocher (pas de fait banal en ouverture).
- **Mélanger les types de faits** : un chiffre physique, une anecdote d'enfance, une anecdote hors terrain,
  une histoire drôle. Éviter 5 stats d'affilée.
- **Fin** : « Lequel t'a le plus surpris ? » + « Tu choisis le joueur du prochain épisode » (pousse aux commentaires).
- **Joueurs prioritaires** : ceux que le public FR suit (Wemby et les Français, puis LeBron, Curry, Jokić,
  Dončić, Giannis, Edwards, SGA…), ou le joueur le plus réclamé en commentaire.
- **Publication** : voir « Rythme » ci-dessous (5 par semaine, lun/mar/mer/ven/sam 12:30) (Instagram + YouTube + Facebook auto ; brouillon TikTok
  à la même heure), en plus du chiffre de la nuit, des duels et de l'exercice.
- **Discord (décidé par Mathieu le 30 nov. 2026)** : Mathieu ne veut voir sur Discord QUE ce qu'il doit poster sur TikTok,
  au moment de le poster (vidéo + miniature, puis la description). Plus d'aperçu, de récapitulatif, d'alerte ni de rapport
  sur Discord (`chiffre/discord_post.py` : seule `tiktok()` envoie). Les problèmes (publication en échec, workflow en
  échec, blocage d'une tâche) → notification Claude sur son téléphone (PushNotification), jamais Discord.
  Conséquence : plus d'annulation par ❌ (pas de message d'aperçu).

## Visuel « arène » (décidé par Mathieu le 30 nov. 2026)
Depuis le 30 nov., la vidéo est rendue sur le terrain 3D de « L'action » (arena/ : pions aux couleurs des équipes,
caméra qui suit le joueur, titres en deux lignes, cartes vitrées avec les visuels du JSON). Le JSON ne change pas ;
`"style": "classic"` remet l'ancien rendu. La miniature ne change pas. À l'aperçu, vérifier aussi : pion visible
au-dessus de la carte, carte lisible, rien sous le titre ou le tableau de score.

## Consignes du labo (OPTIMISATION.md — à appliquer tant qu'elles sont là)
- **Test du 9 déc. 2026 — appel au partage en DM** : `schedule()` (top10/main.py) ajoute automatiquement, juste sous la
  légende, la ligne « 📩 Envoie-la à un pote fan de NBA » (Instagram, Facebook, TikTok ; description YouTube inchangée).
  Rien à faire dans le JSON (champ optionnel `share` pour une autre phrase : ne pas l'utiliser pendant le test). Ne PAS
  ajouter d'autre appel au partage dans `caption`. Pourquoi : les partages en DM sont le 1er signal des Reels pour toucher
  les non-abonnés (SocialPilot ; Buffer pour TikTok). À partir du 1er épisode mis en file après le 9 déc. (donc pas Brown
  ni Trae). Mesure : likes + commentaires Instagram (réf. médiane 44 likes, 7 j au 8 déc.) et vues YouTube (réf. ~790).
  Bilan : mer. 23 déc. → **Bilan du 23 déc. : ANNULÉ** (likes Instagram des 7 épisodes concernés, Brunson → Curry 2 :
  médiane **25** contre **36,5** pour les 10 épisodes des 2 semaines d'avant, −32 % ; commentaires surtout venus de
  « Réponds en 1 mot » ; YouTube illisible). La ligne n'est plus ajoutée (top10/main.py). Ne PAS mettre d'appel au partage
  dans `caption` ni dans `share`.

## Miniature (v2, 10/11)
Fond aux couleurs de l'équipe (table TEAM dans top10/main.py, ou champ JSON `color`), rayons, joueur détouré avec contour blanc
+ ombre, badge rond « 5 », nom géant jaune incliné, bandeau rouge (champ JSON optionnel `cover_tag`, défaut « LE N°1 VA TE CHOQUER »).
Nouveau joueur hors table : ajouter sa couleur dans TEAM.

## Programme des joueurs (photos fournies par Mathieu dans top10/assets/)
Rythme (décidé par Mathieu le 23 nov. 2026, quiz supprimé) : 5 épisodes par semaine, LUNDI, MARDI, MERCREDI, VENDREDI et
SAMEDI à 12:30. Préparés le samedi (→ lun), le dimanche (→ mar), le lundi (→ mer), le mercredi (→ ven) et le jeudi (→ sam),
toujours sur le prochain créneau libre à au moins 2 jours. (Avant : 3 par semaine lun/mer/ven, décidé le 14 nov.) Ordre de passage par défaut : Si un joueur est très réclamé en commentaire ou fait l'actualité
de la semaine, on peut le faire passer devant. Joueur traité = on le coche [x].
- [x] Victor Wembanyama — wemby.png (épisodes 1 et 2 ; 3e épisode le sam. 19 déc. 2026, pris car d'actu et stock épuisé)
- [x] LeBron James — lebron.png (épisode du 18 nov. 2026)
- [x] Stephen Curry — curry.png (épisode du lun. 16 nov. 2026 ; 2e épisode le mar. 22 déc. 2026, pris car d'actu et stock épuisé)
- [x] Luka Dončić — doncic.png (épisode du ven. 20 nov. 2026 ; 2e épisode le lun. 21 déc. 2026, pris car d'actu et stock épuisé)
- [x] Giannis Antetokounmpo — giannis.png (épisode du lun. 23 nov. 2026 ; joue au Heat depuis l'été 2026 → `color` Heat dans le JSON)
- [x] Shai Gilgeous-Alexander — sga.png (épisode du mer. 25 nov. 2026)
- [x] Anthony Edwards — edwards.png (épisode du ven. 27 nov. 2026)
- [x] Nikola Jokić — jokic.png (épisode du sam. 28 nov. 2026)
- [x] Kevin Durant — durant.png (épisode du lun. 30 nov. 2026)
- [x] Cooper Flagg — flagg.png (épisode du mar. 1er déc. 2026)
- [x] Kyrie Irving — kyrie.png (épisode du mer. 2 déc. 2026)
- [x] Joel Embiid — embiid.png (ajouté le 14/11 ; épisode du sam. 5 déc. 2026)
- [x] Jayson Tatum — tatum.png (ajouté le 14/11 ; épisode du lun. 7 déc. 2026)
- [x] Rudy Gobert — gobert.png (ajouté le 14/11, Français ; épisode du ven. 4 déc. 2026)
- [x] Ja Morant — morant.png (ajouté le 14/11 ; épisode du mar. 8 déc. 2026 ; Trail Blazers depuis le 29/06/2026 → `color` Blazers dans le JSON)
- [x] Devin Booker — booker.png (ajouté le 14/11 ; épisode du mer. 9 déc. 2026)
- [x] Jaylen Brown — brown.png (ajouté le 14/11 ; épisode du ven. 11 déc. 2026 ; 76ers depuis juillet 2026 → `color` Sixers dans le JSON)
- [x] Trae Young — trae.png (ajouté le 14/11 ; épisode du sam. 12 déc. 2026 ; Wizards depuis janvier 2026 → `color` Wizards dans le JSON)
- [x] Jalen Brunson — brunson.png (ajouté le 14/11 ; épisode du lun. 14 déc. 2026)
- [x] Donovan Mitchell — mitchell.png (ajouté le 14/11 ; épisode du mar. 15 déc. 2026)
- [x] Karl-Anthony Towns — towns.png (réserve, pris car d'actualité : 33 pts à Charlotte le 10/12 ; épisode du mer. 16 déc. 2026)
- [x] Tyrese Maxey — maxey.png (réserve, pris car d'actualité : meilleur marqueur des Sixers 18-5 ; épisode du ven. 18 déc. 2026)
(Photos aussi présentes mais jugées pas assez « grand public » pour la série : banchero, coulibaly, cunningham,
reaves, risacher, sarr — à utiliser seulement s'ils font l'actualité.)
Critère de choix : uniquement des superstars très connues du grand public (objectif : un maximum de vues).
Si la photo du joueur est présente dans top10/assets/, mettre `"photo": "<fichier>"` dans le JSON de l'épisode.
**Quand il ne reste plus que 4 joueurs non traités avec photo**, le signaler à Mathieu par notification Claude sur son téléphone (pas Discord) pour qu'il en envoie
de nouvelles (avec une proposition de prochains joueurs : superstars actuelles et légendes très connues —
Jordan, Kobe, Shaq, Iverson, Magic, Bird, Dirk, Tony Parker…).

## Règles absolues
1. **Chaque fait est vérifié par au moins 2 sources fiables** (ESPN, The Athletic, L'Équipe, AP, NBA.com,
   CBS, Basketball-Reference, presse nationale…). Les sources sont listées dans le JSON de l'épisode.
   Aucune rumeur, aucun fait « on dit que ». Dans le doute, on enlève le fait.
2. Pas d'image de match ni de musique protégée. Jamais de photo trouvée sur le web par Claude : on utilise uniquement
   les photos fournies par Mathieu (top10/assets/) ; sans photo, silhouette du joueur.
3. Rien de blessant ou de dégradant sur un joueur (l'humour vise la situation, pas la personne).
4. On ne change pas la recette d'un coup : au plus 1 ou 2 améliorations par épisode, notées dans le carnet,
   pour savoir ce qui a marché.

## Fabriquer un épisode
1. Écrire `top10/episodes/<slug>.json` (voir le modèle ci-dessous).
2. Aperçu : lancer le workflow « Vidéo spéciale (10 trucs fous) » avec `episode = top10/episodes/<slug>.json`
   (sans date) → la vidéo arrive dans docs/proto/ ; vérifier les images (textes qui débordent, chevauchements).
3. Publication : relancer avec `queue_at = AAAA-MM-JJ 12:30` → mise en file et publication auto (rien sur Discord avant l'heure).

### Modèle de JSON
```json
{
  "file": "5_trucs_fous_curry",
  "nba_id": "curryst01",
  "photo": "curry.png",
  "title": ["5 TRUCS FOUS", "SUR CURRY"],
  "header": "5 TRUCS FOUS SUR CURRY",
  "cover": ["5 TRUCS", "FOUS SUR", "CURRY"],
  "hook": "[excited] Tu crois connaître Steph Curry ? Voici cinq trucs complètement fous sur lui.",
  "facts": [
    {"voice": "Numéro cinq. …", "visual": {"type": "big", "value": "1,88", "unit": " m", "label": "…", "sub": "…"}, "sources": ["https://…", "https://…"]},
    {"voice": "Numéro quatre. …", "visual": {"type": "bars", "value": "…", "label": "…", "bars": [["CURRY", "…", 1.0, "accent"], ["…", "…", 0.6, "silver"]], "note": "…"}, "sources": []},
    {"voice": "Numéro trois. …", "visual": {"type": "versus", "no": "…", "yes": "… ✓", "sub": "…"}, "sources": []},
    {"voice": "Numéro deux. …", "visual": {"type": "list", "value": "…", "label": "…", "items": ["…", "…", "…"]}, "sources": []},
    {"voice": "[excited] Et numéro un. …", "visual": {"type": "emoji", "emoji": "😂", "top": "…", "bottom": "…", "shout": "INCROYABLE !"}, "sources": []}
  ],
  "outro": "[excited] Lequel t'a le plus surpris ? Dis-le en commentaire… et dis-moi quel joueur tu veux dans le prochain épisode !",
  "caption": "5 trucs fous sur Curry 🤯 Le n°1 va te faire rire 😂\nLequel t'a le plus surpris ? Et quel joueur pour le prochain épisode ? 👇",
  "yt_title": "5 trucs fous sur Steph Curry 🤯",
  "hashtags": ["#NBA", "#StephenCurry", "#Curry", "#Warriors", "#basketball", "#NBAFrance", "#basket", "#lesaviezvous"],
  "sources": ["ESPN", "AP"]
}
```
Option `end` : ["LIGNE 1", "LIGNE 2"] remplace la question de l'écran de fin (défaut « LEQUEL T'A LE PLUS / SURPRIS ? »).
Option `avatar_scale` (défaut 1) : < 1 resserre l'avatar rond sur le visage (photo en pied large, bras tendu ; Flagg : 0,55).
Avec 3 barres dans `bars`, ne pas mettre de `note` (elle tombe sur les sous-titres).
Types de visuels : `big` (grand nombre animé), `bars` (comparaison en barres, `frac` entre 0 et 1),
`versus` (choix barré → choix retenu), `list` (titre + 3 cases), `emoji` (emoji + bandeaux). Option `shout`
(texte géant jaune qui claque vers 3,4 s). Textes courts, en MAJUSCULES, 30 caractères max par ligne.
`nba_id` : identifiant Basketball-Reference présent dans quiz/nba_ids.json, ou identifiant NBA direct.

## Carnet (un bloc par épisode, le plus récent en haut)
### Tâche du jeu. 24 déc. 2026 — toujours bloqué (ElevenLabs), rien de programmé
- Relance de l'aperçu de `morant_2.json` (top10.yml, run 51592483894) : **encore en échec, quota ElevenLabs épuisé**
  (401 quota_exceeded : 10 crédits restants sur 33 007, 298 demandés). Le chiffre de la nuit du 24/12 (12:50) a échoué
  pour la même raison. **Sam. 26/12 reste sans épisode** (après mer. 23 et ven. 25) ; Mathieu prévenu par notification.
  Aucun nouvel épisode écrit. **Prochaine tâche** : relancer d'abord l'aperçu de Morant 2 ; s'il passe, le programmer sur
  le prochain créneau libre à ≥ 2 jours et compléter le bloc 27.
- Stats Instagram (24 déc. ~14:15, 479 abonnés, plus aucune vidéo publiée depuis le 22/12) : **Dončić 2 = 70 / 7**
  (3 j, meilleur épisode depuis Morant 1) ; **Curry 2 = 5 / 1** (2 j : confirmé anormalement bas, probable souci de
  diffusion Instagram ce jour-là, pas un problème de sujet) ; Wemby 3 25 / 2, Maxey 24 / 0 ; duels Wemby-Giannis 79 / 6,
  Luka-LeBron 41 / 1, Shai-Jokić 31 / 1 ; chiffre Dončić 50, Giannis 38, Flagg 35.
- Tendances : non refaites (aucun épisode à produire).
- Photos : stock épuisé ; alerte déjà envoyée le lun. 21/12 → pas de relance avant le lun. 28/12.
### Tâche du mer. 23 déc. 2026 — toujours bloqué (ElevenLabs), rien de programmé
- Relance de l'aperçu de `morant_2.json` (top10.yml, run 51341049981) : **encore en échec, quota ElevenLabs épuisé**
  (401 quota_exceeded : 10 crédits restants sur 33 007, 298 demandés). Le chiffre de la nuit du 23/12 a échoué pour la
  même raison, ainsi que le duel Wemby-Gobert (22/12). **Ven. 25/12 reste sans épisode** ; Mathieu prévenu par
  notification. Aucun nouvel épisode écrit. **Prochaine tâche** : relancer d'abord l'aperçu de Morant 2 ; s'il passe,
  le programmer sur le prochain créneau libre à ≥ 2 jours et compléter le bloc 27.
- Stats Instagram (23 déc. ~14:15, 479 abonnés) : **Dončić 2 = 68 / 7** (2 j : meilleur épisode depuis Morant 1, record
  de commentaires de la série) ; **Curry 2 = 4 / 1** (~26 h : anormalement bas, peut-être un souci de diffusion — à
  revérifier) ; Wemby 3 25 / 2, Maxey 24 / 0, Towns 35 / 1 ; duels Wemby-Giannis 78 / 6, Luka-LeBron 41 / 1, Shai-Jokić
  30 / 1 ; chiffre Doncic 50, Giannis 38, Flagg 35 ; action Jordan 1989 28 / 0. → « Réponds en 1 mot » : 11 commentaires
  sur 7 épisodes mesurés, dont 10 sur les 3 derniers : à garder.
- Tendances : non refaites (aucun épisode à produire ; dernières relevées le 21/12 : gabarit conforme).
- Photos : stock épuisé ; alerte déjà envoyée le lun. 21/12 → pas de relance avant le lun. 28/12.
### Tâche du lun. 21 déc. 2026 — toujours bloqué (ElevenLabs), rien de programmé
- Relance de l'aperçu de `morant_2.json` (top10.yml) : **à nouveau en échec, quota ElevenLabs épuisé** (401
  quota_exceeded : **10 crédits restants** sur 33 007, 298 demandés pour un segment). Mer. 23/12 reste donc **sans
  épisode** ; Mathieu prévenu par notification. Aucun nouvel épisode écrit (Morant 2 est prêt, inutile d'en empiler un
  autre tant que la voix ne marche pas). **Prochaine tâche** : relancer d'abord l'aperçu de Morant 2 ; s'il passe, le
  programmer sur le prochain créneau libre (ven. 25/12 si mer. 23/12 est trop proche) et compléter le bloc 27.
- Stats Instagram (21 déc. ~13:15, 480 abonnés) : **Dončić 2 = 20 / 4 en ~2 h** (record de commentaires de la série
  depuis Dončić 1 ; « Réponds en 1 mot : Luka ou Shai ? ») ; Wemby 3 25 / 2, Maxey 24 / 0, Towns 34 / 1 ; duels
  Wemby-Giannis 77 / 6, Luka-LeBron 40 / 1, Jokić-Embiid 25 / 2 ; action Jordan 1989 28 / 0, Fisher 0,4 s 49 / 2 ;
  chiffre Dončić 48, Flagg 35, Giannis 33 ; drill Mikan 37. → « Réponds en 1 mot » : 7 commentaires sur 6 épisodes
  mesurés, dont 6 sur les 2 derniers (Wemby 3, Dončić 2) : la formule prend, à garder.
- Tendances : Virlo listicles sport toujours au 19/11 ; Virvid (mars 2026) : listicle 30–50 s, hook dans les 2 premières
  secondes → gabarit conforme, rien à changer.
- **Alerte photos envoyée à Mathieu le 21/12** (notification, nouvelle semaine) : stock épuisé ; proposition Jordan,
  Kobe, Shaq, Iverson, Magic, Bird, Dirk, Tony Parker, Kawhi Leonard, Anthony Davis. Ne pas relancer avant le lun. 28/12.
### Épisode 27 (EN ATTENTE) — Ja Morant, 2e épisode — prévu le mer. 23 déc. 2026, 12:30, NON programmé
- **Blocage (dim. 20/12)** : aperçu top10.yml en échec, **quota ElevenLabs épuisé** (401 quota_exceeded : 192 crédits
  restants, 298 demandés pour un seul segment). Rien n'est programmé ; Mathieu prévenu par notification. Le JSON
  `top10/episodes/morant_2.json` est prêt et vérifié (139 mots) : **la prochaine tâche le rend et le programme** sur le
  prochain créneau libre dès que le quota est rétabli (puis cocher, compléter ce bloc, supprimer docs/proto).
- Choix : stock toujours épuisé → **Morant 2** (option prévue au carnet de Curry 2 ; Morant 1 = 139 likes, record).
  Équipe vérifiée : **Trail Blazers** (ESPN, 16-11 ; expulsé avec Jokić après une échauffourée cette semaine → non
  utilisé, règle 3). Créneau : lun. 21/12 trop proche, mar. 22/12 pris (Curry 2) → **mer. 23/12**. `color` Blazers.
- Faits : savait à peine dunker (≈ 1 sur 25) avant l'été de sa terminale (NBA.com, Complex) ; coéquipier AAU de Zion
  (South Carolina Hornets, 2014) puis Zion n°1 / Ja n°2 de la draft 2019 (NBA.com, 12up, ESPN) ; rookie, 27/10/2019 :
  panier égalisateur, contre sur Kyrie au buzzer, passe décisive pour Crowder au buzzer de la prolongation, 134-133
  (NBC Sports, CBS/AP) ; ROY 2020 avec 99 votes de 1re place sur 100, le seul autre à Zion (ESPN, NBA.com, NBC Sports) ;
  n°1 : refuse de taper dans la main d'un petit fan en maillot de Steph Curry (11/01/2022), « disrespectful », le club
  lance un échange de maillots et Ja lui dédicace un maillot Morant le 28/03/2022 (ESPN, Yahoo, Audacy). Lien avec Curry 2
  (la veille). Écartés : pierre-feuille-ciseaux pour ses chaussures (SI seul), « starstruck » par Kyrie (Audacy seul),
  chaussures Kobe offertes puis regrettées (BroBible seul).
- Améliorations : aucune nouvelle variable (7e mesure, bilan du labo le 23/12) : « Réponds en 1 mot : Ja ou Zion ? » +
  accroche cliffhanger. Tendances : Virlo listicles toujours au 19/11, Revid 19/12 sans détail basket → rien de neuf.
- Stats Instagram (20 déc. ~14:15, 479 abonnés) : Wemby 3 **25 / 2** (1 j), Maxey 24 / 0, Towns 34 / 1, Mitchell 39 / 0 ;
  duels Wemby-Giannis 76 / 6, Luka-LeBron 35 / 1 ; action Jordan 1989 25 / 0 (3 h) ; chiffre Dončić 48, Flagg 35.
  → « Réponds en 1 mot » : 3 commentaires sur 5 épisodes mesurés (Towns 1, Wemby 3 2).
- Photos : stock épuisé ; la tâche du lun. 21/12 doit envoyer la relance (nouvelle semaine).
### Épisode 26 — Stephen Curry, 2e épisode (« 5 nouveaux trucs fous sur Curry ») — programmé le mar. 22 déc. 2026, 12:30
- Choix du joueur : **stock toujours épuisé** (aucune nouvelle photo dans top10/assets/). Option prévue au carnet de
  Dončić 2 (2e épisode de Morant, Curry ou LeBron) → **Curry** : d'actu (retour à l'entraînement après blessure, ABC7 ;
  23 pts dans la victoire 142-117 contre Denver, theScore/TSN), n°3 du public FR, et lien JO de Paris contre la France.
  LeBron écarté (duel Dončić-LeBron ce soir, Dončić 2 lundi). Équipe : **Warriors**. Créneau : lun. 21/12 pris
  (Dončić 2) → **mar. 22/12**. Couleur `curry` de TEAM. Faits de l'épisode 1 (même hôpital que LeBron, 402 trois-points,
  Ayesha, 4 000 trois-points, gaffe Nike) **non repris**.
- Faits : aucune bourse des grandes facs, même Virginia Tech (fac où son père est une légende) ne lui propose qu'une
  place de walk-on → Davidson (Yahoo Sports, Bleacher Report) ; 1er MVP unanime, 131 votes sur 131 en 2016 (SI, NBC
  Sports) ; finale des JO 2024 contre la France : 4 trois-points dans les 2:43–2:46 de la fin + geste « night night »
  (AP via ABC News, theScore, Olympics.com) ; golf 2023 : trou en un au 7e le samedi, victoire à l'American Century avec un
  eagle au 18e (CBS Sacramento, PGA Tour) ; n°1 : conférence de presse après le match 1 de la finale de conférence 2015,
  Riley (2 ans) le coupe, il lui dit « hold on a second », elle répond « Be quiet » → « Tais-toi ! » (SI/AP, CBS SF).
  Écartés : tir à ~30 m avant son retour (The Athletic seul), possession à 7 points contre Denver (ClutchPoints seul).
- Améliorations testées : **aucune nouvelle variable** (6e mesure des tests en cours) : **« Réponds en 1 mot : Curry ou
  Magic ? »** (meilleur meneur de l'histoire, débat ouvert) et **accroche cliffhanger** (« Il a endormi la France aux JO…
  et sa fille de deux ans l'a fait taire ! »). Titre « 5 NOUVEAUX TRUCS FOUS / SUR CURRY ».
- Tendances relevées : Virlo listicles sport toujours au 19/11 (accroches « avertissement » 25,8 %, affirmation choc
  21,6 %) ; rien de neuf côté FR (takema, metricool) → pas de changement de gabarit ni de code.
- Stats Instagram (19 déc. ~14:15, 478 abonnés) : Wemby 3 **17 / 1** (~2 h), Maxey **24 / 0** (1 j), Towns 34 / 1, Mitchell
  39 / 0, Brunson 22 / 0, Trae 50 / 0 ; duels Wemby-Giannis **65 / 6**, LeBron-Durant 48 / 1, Jokić-Embiid 25 / 2 ; action
  Fisher 0,4 s 48 / 2 ; chiffre Dončić 36 (7 h), Jokić 27 / 1. → « Réponds en 1 mot » : 2 commentaires sur 4 épisodes
  mesurés (Towns, Wemby 3), contre 6 sur le duel Wemby-Giannis ; les épisodes « réserve » (Maxey, Brunson) restent
  sous les 25 likes → les 2e épisodes de stars sont la meilleure option tant que le stock est vide.
- Rendu (arène) : 1er rendu **35,3 s** avec `shout` « MDR ! » au n°1 → il **chevauche le bandeau du haut** de la carte
  emoji (à éviter en arène avec un emoji : pas de `shout`) ; retiré, 2e rendu **32,0 s**, propre. Pion visible, cartes
  complètes (versus, 131/131, 3 cases, ⛳ et 🤫 bien rendus), avatar centré. Miniature OK (« SA FILLE LE FAIT TAIRE ! »).
  Ligne « 📩 Envoie-la à un pote » présente dans la file.
- Photos : stock épuisé ; Mathieu prévenu le lun. 14/12 (semaine du 14 au 20/12) → **pas de relance aujourd'hui**.
  **La tâche du lun. 21/12 doit envoyer la relance** si rien n'est arrivé (Jordan, Kobe, Shaq, Iverson, Magic, Bird,
  Dirk, Tony Parker, Kawhi Leonard, Anthony Davis). Tâche du dim. 20/12 : 2e épisode de Morant (meilleur épisode, 139
  likes) ou de LeBron avec des faits nouveaux.
### Épisode 25 — Luka Dončić, 2e épisode (« 5 nouveaux trucs fous sur Luka ») — programmé le lun. 21 déc. 2026, 12:30
- Choix du joueur : **stock toujours épuisé** (aucune nouvelle photo dans top10/assets/). Option prévue au carnet de Wemby 3
  (2e épisode d'un joueur très porteur) → **Dončić** : d'actu (35,9 pts de moyenne et meilleur marqueur avant sa
  contusion au mollet, Eurohoops 15/12 ; chiffre de la nuit du 17/12 : 42 pts contre Minnesota), épisode 1 = 48 likes /
  3 com. (2e meilleur de la série). Équipe vérifiée : **Lakers** (ABC7/AP, victoire à OKC le 6/12/2026). Créneau : sam. 19/12
  pris (Wemby 3) → **lun. 21/12**. Couleur `doncic` de TEAM (violet Lakers). Faits de l'épisode 1 (Real à 16 ans, MVP
  Euroligue, 73 pts, lancer raté exprès, faux enterrement) **non repris**.
- Faits : champion d'Europe à 18 ans avec la Slovénie, 1er titre du pays, 93-85 contre la Serbie (FIBA, CBS) ; été 2025 :
  un mois sans basket, sans gluten, peu de sucre (NBC News, ABC7, Al Jazeera) ; 60 pts à Miami le 19/03/2026, 1er Laker à
  60 depuis le dernier match de Kobe (Yahoo via AOL, SI, WTOP/AP) ; meilleur marqueur 2025-26, 33,5 devant SGA 31,1 et
  Edwards 28,8 (SI, NBA.com) ; n°1 : qualifié pour la finale 2024 à Minneapolis (30/05/2024), il boit une bière avec son
  père et Michael Finley (dirigeant des Mavs) la lui confisque (Star Tribune, SI). Écartés : bousculade du fan des Spurs
  et e-mail pour qu'il ne soit pas banni (ESPN/ABC7 + EssentiallySports, mais un doigt d'honneur rapporté → sujet trop
  sensible), bière renversée sur Ben Affleck (une seule source : HITC/Yardbarker), 42 pts contre Minnesota cette nuit
  (pas 2 sources trouvées → pas à la voix), 35,9 pts cette saison (Eurohoops seul).
- Améliorations testées : **aucune nouvelle variable** (5e mesure des tests en cours) : **« Réponds en 1 mot : Luka ou
  Shai ? »** (lié au n°2) et **accroche cliffhanger** (« Meilleur marqueur de la NBA… et on lui a confisqué sa bière ! »).
  Titre « 5 NOUVEAUX TRUCS FOUS / SUR LUKA » (comme Wemby 3). 2e « 2e épisode » de la série : à comparer à Dončić 1.
- Tendances relevées : Virlo (listicles sport et sans visage) toujours à jour du 19/11 ; rien de nouveau et mesuré → pas de
  changement de gabarit ni de code.
- Stats Instagram (17 déc. ~14:15, 473 abonnés) : Towns **32 / 1** (~1 j, 1er commentaire sur un « Réponds en 1 mot » de
  la série), Mitchell **39 / 0** (2 j), Brunson 22 / 0, Trae 50 / 0, Brown 26 / 0 ; duels LeBron-Durant 44 / 1, Nash-Kidd
  16 / 1 ; action Fisher 0,4 s 42 / 2 ; chiffre Dončić 18 (7 h), Wemby 19 / 1. → « Réponds en 1 mot » : 1 commentaire sur
  2 épisodes mesurés ; on continue jusqu'au bilan.
- Rendu (arène) : **35,4 s** (141 mots). Aucun débordement, pion « LUKA » visible, cartes complètes (3 cases, 3 barres
  sans note), versus barré lisible, emoji 🍺 bien rendu, avatar centré. Miniature OK (« BIÈRE CONFISQUÉE ! » ne touche
  pas l'emoji). Ligne « 📩 Envoie-la à un pote » présente dans la file.
- Photos : stock épuisé ; Mathieu prévenu le lun. 14/12 (cette semaine) → **pas de relance**. **La tâche du lun. 21/12
  doit envoyer la relance** si rien n'est arrivé (proposition : Jordan, Kobe, Shaq, Iverson, Magic, Bird, Dirk, Tony Parker,
  Kawhi Leonard, Anthony Davis). D'ici là (tâches des 19 et 20/12) : réserve qui fait l'actu, ou 2e épisode de Morant,
  Curry ou LeBron avec des faits nouveaux.
### Épisode 24 — Wemby, 3e épisode (« 5 nouveaux trucs fous sur Wemby ») — programmé le sam. 19 déc. 2026, 12:30
- Choix du joueur : **stock toujours épuisé** (aucune nouvelle photo dans top10/assets/). Réserve vérifiée : Sarr en
  petite forme (2–13 pts sur ses 10 derniers matchs, ESPN), Banchero blessé (cheville, sans date de retour, RotoBaller),
  Cunningham blessé ; rien de fort pour Reaves, Risacher, Coulibaly. → **Wemby 3e épisode** (option prévue au carnet de
  Maxey) : n°1 du public FR et d'actu (finale de la Coupe NBA le 11/12, 30 pts / 14 rbd ; 46 pts / 15 rbd / 8 pd et −24
  remontés contre les Clippers le 13/12 ; le chiffre de la nuit Wemby du 14/12 a fait 39 likes). Équipe : **Spurs**.
  Créneau : ven. 18/12 pris (Maxey) → **sam. 19/12**. Couleur `wemby` de TEAM (noir, comme les épisodes 1–2).
  Faits des épisodes 1–2 (taille à 11 ans, envergure, Barça, échecs, Shaolin, muscle, père, croissance) **non repris**.
- Faits : 46 pts contre les Clippers après −24, victoire en prolongation (theScore, Eurohoops) ; 1er DPOY unanime de
  l'histoire, 100 votes sur 100, plus jeune lauréat à 22 ans, 20/04/2026 (theScore, WTOP/AP, Fox) ; LeBron en 2022 :
  « Everybody's been a unicorn… he's more like an alien » (CBS, SI, NBC Sports) ; pointure 55 (US 20,5) + échauffement
  pieds nus en avançant avec les orteils, exercices de son préparateur (SI, ESPN, NBC DFW) ; n°1 : chauve-souris pendant
  Spurs-Wolves (27/01/2024), la mascotte The Coyote revient en Batman, l'attrape au filet, check de Wemby (KSAT/AP, SI,
  Fox Sports). Écartés : fan sur le terrain pour un selfie en finale NBA 2026 (pas drôle, bannissements), « au lit à
  21 h » d'après Castle (paraphrase seule, pas de citation), règle « pas d'appel après 21 h 30 » (The Athletic repris par
  des sites faibles), « je suis comme Shaq aux lancers francs » (une seule source : Eurohoops), marche pieds nus (CBS seul).
- Améliorations testées : **aucune nouvelle variable** (4e mesure des tests en cours, Towns publié aujourd'hui, Maxey le
  18/12) : **question de fin « Réponds en 1 mot : alien ou licorne ? »** (liée au n°3, débat léger) et **accroche
  cliffhanger** (« Quarante-six points en un match… et c'est Batman qui lui vole la vedette ! »). Titre « 5 NOUVEAUX
  TRUCS FOUS / SUR WEMBY » pour signaler la suite (les épisodes 1–2 existent). Attention code : le nom du pion de l'arène
  = `title[1]` sans « SUR » (arena/top5.py) → la 2e ligne du titre doit être « SUR <NOM> » (1er rendu : pion « FOUS WEMBY »).
- Tendances relevées : Virlo listicles sport toujours au 19/11 (inchangé), récap semaine 50 (7–13/12) vide ; rien de
  nouveau et mesuré → pas de changement de gabarit ni de code.
- Stats Instagram (16 déc. ~14:15, 470 abonnés) : Trae **50 / 0**, Mitchell **38 / 0** (~1 j, 1er « Réponds en 1 mot »
  de la série : pas de commentaire pour l'instant), Brown 26 / 0, Brunson **22 / 0** (2 j, 1re ligne « 📩 Envoie-la à un
  pote »), Towns 0 / 0 (publié il y a ~15 min) ; duels LeBron-Durant 35 / 1, Nash-Kidd 16 / 1, Ant-Shai 28 / 8, Jokić-Shaq
  20 / 6 ; action Gobert/Vince Carter 41 / 1 ; chiffre Wemby 39 (14/12) et 17 / 1 (16/12), Mitchell 30 / 1, Flagg 0 ;
  drills 0–43. → « Réponds en 1 mot » marche sur les duels, pas encore sur la série (1 seul épisode mesuré).
- Rendu (arène) : 1er rendu à 166 mots annulé, texte ramené à **133 mots** → **35,7 s**. Aucun débordement, pion
  visible, cartes complètes (3 cases), versus barré lisible, emoji 🦇 bien rendu, avatar centré. Miniature OK
  (« BATMAN EN MATCH ! » ne touche pas l'emoji).
- Photos : stock épuisé ; Mathieu prévenu le lun. 14/12 (cette semaine) → **pas de relance**. Relancer à partir du
  lun. 21/12 si rien n'est arrivé (proposition : Jordan, Kobe, Shaq, Iverson, Magic, Bird, Dirk, Tony Parker, Kawhi
  Leonard, Anthony Davis). D'ici là : réserve (celui qui fait l'actu) ou un 2e épisode d'un joueur très porteur (Morant,
  Dončić, Curry, LeBron) avec des faits nouveaux.
### Épisode 23 — Tyrese Maxey (« 5 trucs fous sur Tyrese Maxey ») — programmé le ven. 18 déc. 2026, 12:30
- Choix du joueur : **stock toujours épuisé** (aucune nouvelle photo dans top10/assets/ depuis le 12/12) → on prend dans
  la réserve le plus connu qui fait l'actu : **Maxey** (ESPN/6abc 4/12/2026 : meilleur marqueur des Sixers, 25,1 pts,
  Philadelphie 18-5, meilleur départ depuis plus de 20 ans, 13-0 dans les fins serrées ; SI 29/10 : « clear No. 1
  option » devant LeBron, Embiid, Jaylen Brown). Cunningham écarté (blessé au genou depuis le 22/11, TSN 4/12). Équipe
  vérifiée : **76ers**. Créneau : mer. 16/12 pris (Towns) → **ven. 18/12**. Couleur Sixers via `color` [0,107,182]
  (TEAM non modifiée). `nba_id` = maxeyty01. Liens avec les épisodes LeBron, Embiid, Brown (coéquipiers).
- Faits : rookie, 1re titularisation, 7 Sixers disponibles (Covid), 39 pts contre Denver le 9/01/2021 (NBA.com Sixers,
  SI, Yahoo/NBC Sports Philly) ; 21e choix 2020 et meilleur marqueur devant LeBron/Embiid/Brown (theScore, SI, ESPN via
  6abc) ; match 5 contre les Knicks (30/04/2024) : −6 à moins de 30 s, 7 pts (dont un « 4 points » et un tir à ~10 m),
  victoire en prolongation (ESPN, Fox Sports) ; 54 pts à Milwaukee le 20/11/2025 au lendemain d'un match de 39 min,
  ancien record 52 (CBS/AP, SI) ; n°1 : au match d'entraînement Blue x White (3/10/2026), il confie sa fille Marvel à
  LeBron sur le banc, « Uncle Bron », LeBron : « Quand elle aura 10 ans, j'aurai la cinquantaine » (Complex, ClutchPoints,
  EssentiallySports). Écartés : surnom « Papa Bron » / « Pawpaw Bron » (transcriptions différentes → « tonton Bron »,
  la légende de la NBA), crossover sur son père à un camp (Heavy seul), incendie de la maison à Noël 2021 (pas drôle),
  minutes exactes à Milwaukee (46 ½ ou 47 selon les sources → non dit à la voix).
- Améliorations testées : **aucune nouvelle variable**, 3e mesure des deux tests de Mitchell/Towns (ni l'un ni l'autre
  n'est encore publié) : **question de fin « Réponds en 1 mot : Maxey ou LeBron ? »** (patron des Sixers, lié au n°4) et
  **accroche cliffhanger** (« Il marque plus que LeBron… et LeBron lui sert de baby-sitter ! » : le n°1 annoncé sans
  être expliqué).
- Tendances relevées : Virlo semaine du 30/11 (POV 33,3 %, cliffhanger 33,2 %, story tease 25,6 %, affirmation forte
  22,4 %) → conforte l'accroche cliffhanger ; listicles sport toujours au 19/11 ; semaine du 7/12 inaccessible ; Revid
  (13/12) : sport 2e thème tendance, « stable ». Rien de nouveau et mesuré → pas de changement de gabarit ni de code.
- Stats Instagram (14 déc. ~14:15, 467 abonnés) : Trae **49 / 0** (2 j, au niveau de Booker 50), Brown **26 / 0** (3 j),
  Brunson 2 / 0 en ~3 h (1er épisode avec « 📩 Envoie-la à un pote ») ; Morant 139 / 2, Tatum 97 / 1 ; duels « Réponds en
  1 mot » : Ant-Shai 27 / 8, Jokić-Shaq 20 / 6, Russell-Wilt 17 / 2 ; action Vince Carter 39 / 1 ; chiffre Mitchell 30 / 1,
  Wemby 15 (7 h) ; drills 3–43. → « Réponds en 1 mot » amène toujours des commentaires sur les duels ; à vérifier sur la
  série à partir de Mitchell (15/12).
- Rendu (arène) : **38,2 s** (≈135 mots de voix). Aucun débordement, pion visible, cartes complètes (3 cases, 2 barres +
  note), shout « INCROYABLE ! » lisible, emoji 🍼 bien rendu, avatar centré. Miniature OK (« LEBRON EN NOUNOU ! »).
- **Alerte photos envoyée à Mathieu le 14/12** (notification téléphone, nouvelle semaine) : 0 joueur « grand public »
  non traité avec photo ; proposition Jordan, Kobe, Shaq, Iverson, Magic, Bird, Dirk, Tony Parker, Kawhi Leonard,
  Anthony Davis. Ne pas relancer avant le lun. 21/12. En attendant, réserve restante : banchero, coulibaly, cunningham
  (blessé), reaves, risacher, sarr → prendre celui qui fait l'actu (ou Wemby 3e épisode s'il n'y a rien).
### Épisode 22 — Karl-Anthony Towns (« 5 trucs fous sur Karl-Anthony Towns ») — programmé le mer. 16 déc. 2026, 12:30
- Choix du joueur : **stock épuisé** (tous les joueurs « grand public » avec photo sont traités, aucune nouvelle photo dans
  top10/assets/) → comme prévu au carnet de Mitchell, on prend dans la réserve le plus connu qui fait l'actu : **Towns**
  (chiffre de la nuit du 11/12 : 33 pts / 10 rbd à Charlotte le 10/12 ; 8 doubles-doubles de suite au journal de match
  ESPN). Équipe vérifiée : **Knicks** (ESPN, journal de match 2026-27). Créneau : lun. 14/12 trop proche, mar. 15/12 pris
  (Mitchell) → **mer. 16/12**. Couleur Knicks via `color` [0,107,182] (TEAM non modifiée). `nba_id` = townska01. Lien
  avec l'épisode Brunson (lun. 14/12, coéquipier). Attention : le chiffre de la nuit Towns n'a fait que 11 likes (Mitchell
  29) → joueur moins porteur, à comparer.
- Faits : à 16 ans, encore au lycée (St. Joseph, NJ), sélectionné en équipe nationale dominicaine coachée par Calipari
  (ESPN, Yahoo) ; étudiant en kinésiologie à Kentucky, veut devenir médecin « quand le ballon sera dégonflé » (Bleacher
  Report, Fox Sports) ; concours à 3 points 2022 gagné avec la pire cote (13 contre 1), 29 en finale contre 26 pour Trae
  Young et Kennard, 1er pivot vainqueur (CBS, KSAT/AP, ESPN) ; 62 pts (record des Wolves, 44 en 1re mi-temps) et défaite
  128-125 contre Charlotte le 22/01/2024 (CBS News/AP, NBA.com) ; n°1 : blessé au pouce, sur le banc des Knicks à
  Philadelphie en pull des Eagles (janv. 2025), se change à la mi-temps : « Sweat stains ain't it on ESPN » (Bleacher
  Report, Philadelphia Inquirer, SI). Écartés : « l'une des pires équipes de l'Est » (une seule source : CBS News), date
  exacte du match à Philly (15 ou 16/01 selon les sources → « janvier »), explication « pit stains » chez Fallon (SI seul).
- Améliorations testées : **aucune nouvelle variable** : 2e mesure des deux tests de Mitchell (pas encore publié) pour ne
  pas trancher sur un seul épisode : **question de fin « Réponds en 1 mot : Towns ou Dirk ? »** (débat sur sa phrase « le
  meilleur grand shooteur de l'histoire », liée au n°3) et **accroche cliffhanger** (« Soixante-deux points en un match…
  mais c'est son pull qui a fait le buzz ! »). Texte ramené à 137 mots (consigne ≤ 140).
- Tendances relevées : Virlo listicles sport toujours au 19/11 (rien de neuf) ; faceless.so (benchmark 2026, 1 an de
  séries sans visage) : le titre d'accroche à l'écran ne change rien aux vues, la durée un peu (< 30 s : indice 110,
  45–59 s : 88) → on reste à 30–40 s, piste « ~30 s » déjà testée sur Flagg. Pas de changement de gabarit ni de code.
- Stats Instagram (13 déc. ~14:15, 470 abonnés) : Trae **48 / 0** (~1 j, bon niveau), Brown **26 / 0** (2 j), Booker
  50 / 0, Morant 139 / 2, Tatum 97 / 1 ; duels « Réponds en 1 mot » : Ant-Shai 27 / 8, Jokić-Shaq 19 / 6, Russell-Wilt
  17 / 2 ; action Vince Carter 2000 (« Réponds en 1 mot : oui ou non ») 35 / 1 en ~2 h ; drills 41–42 ; chiffre Mitchell
  29 / 1, Towns 11 / 0. → la formule « Réponds en 1 mot » continue d'amener des commentaires ailleurs : à vérifier sur
  Mitchell (15/12) et Towns (16/12).
- Rendu (arène) : **37,1 s** (137 mots). Aucun débordement, pion visible, cartes complètes (3 barres sans note), emoji 💦
  bien rendu, avatar centré. Miniature OK (« PULL DES EAGLES ?! » ne touche pas l'emoji).
- **Photos : stock épuisé** (0 joueur « grand public » non traité avec photo ; réserve restante : banchero, coulibaly,
  cunningham, maxey, reaves, risacher, sarr). Mathieu prévenu le 9/12 (même semaine) → pas de relance aujourd'hui.
  **La tâche du lun. 14/12 doit envoyer la relance** (nouvelle semaine) avec la proposition Jordan, Kobe, Shaq, Iverson,
  Magic, Bird, Dirk, Tony Parker, Kawhi Leonard, Anthony Davis, et prendre en attendant un joueur de la réserve qui fait
  l'actu (Cunningham, Maxey, Banchero ; Sarr/Risacher/Coulibaly pour le public FR).
### Épisode 21 — Donovan Mitchell (« 5 trucs fous sur Donovan Mitchell ») — programmé le mar. 15 déc. 2026, 12:30
- Choix du joueur : **Mitchell**, dernier non coché du programme (pas de vote en cours). Créneau : lun. 14/12 pris
  (Brunson) → mar. 15/12. Équipe vérifiée : **Cavaliers** (journal de match ESPN 2026-27 : 20 pts à Miami le 10/12,
  31 pts contre Orlando le 6/12). Couleur Cavs via `color` [134,0,56] (TEAM non modifiée). `nba_id` = 1628378.
- Faits : rêvait de baseball, père coach/manager dans l'organisation des Mets, poignet cassé au lycée → basket (MLB.com,
  NBA.com Cavs, SI) ; 13e choix de Denver échangé le soir même à Utah contre Trey Lyles + le 24e choix, lien avec
  l'épisode Gobert (NBA.com ×2, Bleacher Report) ; concours de dunks 2018 gagné en rookie avec le maillot de Vince Carter
  et son 360 (NBC Sports, ESPN) ; 71 pts le 2/01/2023 contre Chicago, lancer franc raté exprès à 3 s de la fin avec
  2 pts de retard, rebond, égalisation, prolongation, le plus depuis les 81 de Kobe (ABC7/AP, CBS, NBC Sports) ; n°1 :
  sweat avec la définition du mot « rookie » (10/04/2018) contre Ben Simmons (absent toute sa 1re saison), et Simmons
  gagne le trophée (NBA.com, CBS ×2, NBC Sports). Écartés : bat boy des Kingsport Mets (une seule source : MLB.com),
  dunk « par-dessus » Kevin Hart (NBC dit par-dessus, ESPN dit Hart comme accessoire → doute), remplaçant d'Aaron
  Gordon au concours (non vérifié), « J'étais nul au basket » (SI seul, NBA.com dit le contraire).
- Améliorations testées (2) : **(1) question de fin « Réponds en 1 mot : Mitchell ou Simmons ? »** (voix, écran `end`,
  légende), reprise mot pour mot de la formule des duels. Pourquoi : stats du 12/12 → les duels avec « Réponds en 1 mot »
  font 5–7 commentaires (Ant-Shai 24 / 7, Jokić-Shaq 19 / 5) même avec peu de likes, alors que les « A ou B » des
  « 5 trucs » retombent à 0 (Brown 26 / 0, Trae 28 / 0, Booker 49 / 0). **(2) accroche « cliffhanger »** (« Soixante et
  onze points… mais un sweat s'est retourné contre lui ! » : le n°1 est annoncé sans être expliqué) au lieu de
  l'affirmation choc. Pourquoi : Virlo semaine du 30/11/2026 : cliffhanger 33,2 % de percées, mystère 32,4 % (choc 32,4 %,
  question 26,7 %). Ligne « 📩 Envoie-la à un pote » (test labo) présente dans la file.
- Tendances relevées : Virlo listicles sport toujours au 19/11 (médiane des percées 85 s, mais on garde 30–40 s : nos
  meilleurs épisodes sont à ~38 s) ; rien de neuf côté FR. Pas de changement de code.
- Stats Instagram (12 déc. ~14:15, 469 abonnés) : Morant **139 / 2**, Tatum 97 / 1, Booker 49 / 0, Embiid 44 / 0, Brown
  **26 / 0** (1 j), Trae **28 / 0** en ~2 h (bon départ) ; duels LeBron-Curry 122 / 9, Luka-SGA 81 / 8, Ant-Shai 24 / 7,
  Jokić-Shaq 19 / 5 ; actions Lillard 37, Kawhi 28 ; drills 1–41 ; chiffre Towns 11.
- Rendu (arène) : **39,8 s** (149 mots, à la limite : viser ≤ 140 la prochaine fois). Aucun débordement, pion visible,
  cartes complètes (3 cases), shout « RATÉ EXPRÈS ! » lisible, emoji 😂, avatar centré. Miniature OK (« CLASH EN SWEAT ! »).
- **Photos : stock épuisé** (0 joueur non traité avec photo dans le programme). Mathieu a été prévenu le 9/12 (cette
  semaine) → pas de relance aujourd'hui ; **la tâche du dim. 13/12 n'a plus de joueur** : prendre un « pas assez grand
  public » qui fait l'actu (Towns : chiffre de la nuit du 11/12, 33 pts avec les Knicks) ou, à défaut, notifier Mathieu
  (nouvelle semaine dès le lun. 14/12 : relancer l'alerte photos avec la proposition Jordan, Kobe, Shaq, Iverson, Magic,
  Bird, Dirk, Tony Parker, Kawhi Leonard, Anthony Davis).
### Épisode 20 — Jalen Brunson (« 5 trucs fous sur Jalen Brunson ») — programmé le lun. 14 déc. 2026, 12:30
- Choix du joueur : **Brunson**, 1er non coché du programme (pas de vote en cours). Créneau : sam. 12/12 pris (Trae)
  → lun. 14/12. Équipe vérifiée : **Knicks** (NBC Sports, 6/12/2026 : 37 pts contre Washington, 5e défaite de suite ;
  CBS). Couleur Knicks via `color` [0,107,182] (TEAM non modifiée). `nba_id` = 1628973 (NBA direct).
- Faits : joueur de l'année NCAA et 2 titres avec Villanova (2016, 2018), puis seulement 33e choix (Britannica, theScore,
  NBA.com Mavs) ; hué « You effing bum! » par son propre père au concours à 3 points 2024 (CBS, SI, Fox) ; prolongation
  de 156,5 M$ au lieu de 269 M$ possibles, ~113 M$ laissés aux Knicks (NBA.com, NBC Sports, ESPN) ; MVP de la Coupe NBA
  2025, 124-113 contre les Spurs de Wemby, 1re Coupe des Knicks (NBC News, Bleacher Report, NBC New York) ; n°1 : match 1
  de la finale de conférence 2025 contre Indiana, il tombe sur Martha Stewart (84 ans, en sandales) au bord du terrain et
  lui casse l'orteil ; elle reçoit un ballon pour son petit-fils (NBC New York, WJLA, Newsweek). Écartés : « 1er trophée
  depuis 1973 » (une seule source : NBC News), Rick Brunson encore assistant des Knicks (non revérifié depuis le
  changement de coach), ballon « dédicacé » (Newsweek ne le dit pas).
- Amélioration testée (1) : **question de fin « A ou B » sur une décision du joueur (« 113 M$ laissés : génie ou
  folie ? », le n°3)** au lieu d'un transfert d'actualité ; **pas** de question au milieu. Pourquoi : la question au
  milieu de Booker n'a rien donné (49 / 0) alors que les « A ou B » liées à un fait font 2 commentaires (Morant) et les
  duels « X ou Y ? » 8–9 ; on teste si un choix moral/argent déclenche autant de débat qu'un transfert. Accroche
  « affirmation choc » (« MVP de la Coupe NBA… et il a cassé l'orteil d'une star de la télé ! »), Wemby cité au n°2 pour
  le public FR. 1er épisode de la série avec la ligne « 📩 Envoie-la à un pote fan de NBA » (test labo du 9/12, ajoutée
  automatiquement, vérifiée dans la file).
- Tendances relevées : Virlo sans visage (MAJ 19/11, inchangé : affirmation choc 31,3 %, story tease 27,9 %, médiane 24 s,
  texte dès la 1re image) ; rien de neuf ailleurs. Pas de changement de gabarit ni de code.
- Stats Instagram (10 déc. ~14:15, 466 abonnés) : **Morant 137 / 2**, Tatum 95 / 1, **Booker 49 / 0** (question au
  milieu : 0 commentaire → abandonnée), Embiid 44 / 0, Gobert 29 / 0 ; duels LeBron-Curry 122 / 9, Luka-SGA 81 / 8 ;
  actions Kawhi 16, Lillard 11 (quelques heures) ; chiffre Wemby 33. → les « A ou B » liées à un fait restent la piste.
- Rendu (arène) : 1er rendu 41,9 s (145 mots) → texte ramené à 139 mots → **37,9 s**. Aucun débordement, pion visible,
  cartes complètes (2 barres + note, 3 cases), emoji 🦶 bien rendu, avatar centré. Miniature OK (« ORTEIL CASSÉ ! »).
  Incident : 1er lancement de top10.yml en échec (« Unable to locate package ffmpeg » sur l'image ubuntu-26.04), relancé
  tel quel → OK : passager, rien modifié. À surveiller si ça se répète (piste : `runs-on: ubuntu-24.04`).
- Photos : il ne reste que **1** joueur non traité avec photo (Mitchell) → stock épuisé après le prochain épisode.
  Mathieu a déjà été prévenu le 9/12 (cette semaine) → pas de relance ; **relancer à partir du lun. 14/12** si aucune
  nouvelle photo n'est arrivée (et proposer de prendre en attendant banchero/towns/maxey… si l'un fait l'actu).
### Épisode 19 — Trae Young (« 5 trucs fous sur Trae Young ») — programmé le sam. 12 déc. 2026, 12:30
- Choix du joueur : **Trae Young**, 1er non coché du programme (pas de vote en cours). Créneau : ven. 11/12 pris (Brown)
  → sam. 12/12. Équipe vérifiée : **Wizards** (échangé contre CJ McCollum + Corey Kispert, accord du 7/01/2026 :
  NBC New York, AJC, SI ; matchs avec Washington les 3 et 6/12/2026 : FanDuel Research, CBS). La photo le montre en
  maillot Atlanta : OK (cf. Giannis, Morant, Brown). Couleur Wizards via `color` [227,25,55] (TEAM non modifiée).
  `nba_id` = 1629027 (NBA direct).
- Faits : 1er de l'histoire de la D1 à mener la NCAA aux points (27,4) et aux passes (8,7) en 2017-18 (NBA.com, CBS) ;
  draft 2018 : Atlanta prend Dončić puis l'échange contre lui (CBS, SI) ; 56 pts + 14 pd et défaite 136-131 à Portland le
  3/01/2022 (ESPN, SI) ; transfert aux Wizards conclu pendant Hawks-Pelicans du 7/01/2026, lui sur le banc en civil (SI,
  AJC) ; n°1 : révérence au public du Garden en éliminant les Knicks (match 5, 2/06/2021 : ESPN, CBS), puis 3 mois plus
  tard hué à WWE SmackDown au Garden, s'en prend à Rey Mysterio et se fait expulser (CBS, NBA.com, SI).
  Écartés : « chut » au public du match 1 (non confirmé par ESPN), geste « scénarisé » (une seule source), record
  « points + passes en totaux » 2024-25 (formulation Wikipédia confuse).
- Amélioration testée (1) : **n°1 raconté en mini-histoire en deux temps (« storytime » : révérence → retour au Garden
  pour du catch)**. Pourquoi : Virlo (listicles sport, MAJ 19/11) : le format « storytime » a le meilleur taux de percée
  (34,4 %) devant les listicles (20,5 %) ; on l'injecte seulement dans le n°1. Conservés : question de fin « A ou B » liée
  à un fait de la vidéo (« Trae ou Luka : qui a gagné l'échange ? », le n°4), accroche « affirmation choc », hashtags mixtes.
- Stats Instagram (9 déc. ~14:15, 465 abonnés) : **Morant 131 / 2** (record de la série, question « A ou B » liée à
  l'actu), **Tatum 94 / 1**, Booker 18 / 0 en ~2 h (question au milieu, à revoir dans 2 jours) ; duels LeBron-Curry
  101 / 8, Luka-SGA 79 / 8 ; chiffre Wemby 33, autres 7 ; drills 1–20. → la question « A ou B » liée à un fait de la
  vidéo est la piste qui marche : on la garde par défaut.
- Rendu (arène) : 1er rendu 41,9 s (144 mots) → texte ramené à 136 mots → **40,1 s**. Aucun débordement, pion visible,
  cartes complètes (3 cases de la liste), emoji 🤼 bien rendu, avatar centré. Miniature OK (« VIRÉ DU CATCH ! »).
- **Alerte photos envoyée à Mathieu le 9/12** (notification téléphone, nouvelle semaine) : il ne reste que **2** joueurs
  non traités avec photo (Brunson, Mitchell) → stock épuisé vers le 14–15/12. Proposition : Jordan, Kobe, Shaq, Iverson,
  Magic, Bird, Dirk, Tony Parker, Kawhi Leonard, Anthony Davis. Ne pas relancer avant le 14/12.
### Épisode 18 — Jaylen Brown (« 5 trucs fous sur Jaylen Brown ») — programmé le ven. 11 déc. 2026, 12:30
- Choix du joueur : **Brown**, 1er non coché du programme (pas de vote en cours). Créneau : mer. 9/12 pris (Booker) → ven. 11/12.
  Équipe vérifiée : **76ers** (échangé contre Paul George + 4 choix de draft, accord du 1/07/2026 : WHYY/AP, Al Jazeera/AP,
  NBA.com Sixers 6/07 ; journal de match ESPN 2026-27 avec Philadelphie, dernier match le 25/11, blessé depuis
  (ischio/genou selon PhillyVoice, Bleacher Report : non utilisé dans la vidéo)). La photo le montre en maillot Celtics :
  OK (cf. Giannis, Morant). Couleur Sixers via `color` [0,107,182] (TEAM non modifiée). `nba_id` = 1627759 (NBA direct).
- Faits : capitaine de l'équipe d'échecs du lycée (Wheeler, Géorgie) + cours de niveau master dès sa 1re année à Cal
  (SF Chronicle 2016, Andscape) ; supermax de 304 M$ en 2023, plus gros contrat de l'histoire à l'époque (NBC Sports,
  PBS/AP) ; Director's Fellow du MIT Media Lab à 22 ans en 2019 (MIT News, NESN) ; échange à Philadelphie, coéquipier
  d'Embiid (WHYY/AP, Al Jazeera, NBA.com) ; n°1 : hué par les fans des Celtics à la soirée draft du TD Garden en 2016,
  MVP des Finales 2024 avec Boston (ESPN, CBS Sports, Boston.com : « probablement la pire réaction » d'après Grousbeck).
  Écartés : visite payée de sa poche à Cal et regards « comme s'il s'était trompé de salle » au cours d'échecs (une seule
  source chacun : Andscape), langues apprises (sources vagues).
- Amélioration testée (1) : **2e mesure de la question de fin « A ou B » liée à un fait de la vidéo ET à l'actu**
  (« Qui a gagné l'échange : Boston ou Philly ? », le n°2), comme Morant (mar. 8/12) ; **pas** de question au milieu
  (pour isoler l'effet testé sur Booker, mer. 9/12). Pourquoi : Tatum (débat « X ou Y » relié au n°3) = **1er commentaire
  de la série depuis Durant** ; GoFaceless (MAJ 17/10/2026) : tester une seule variable et publier plusieurs exemples
  avant de trancher. Accroche « affirmation choc » (« Hué par ses propres fans… et pourtant MVP des Finales ! ») et
  hashtags mixtes conservés. Le n°2 rappelle l'épisode Embiid (coéquipier) : lien entre épisodes de la série.
- Tendances relevées : Virlo listicles sport toujours au 19/11 (rien de neuf : voix off sans visage 25,2 % > face caméra,
  texte dès la 1re image) ; GoFaceless : vues TikTok −31 % sur un an (Metricool), juger une vidéo par rapport à la même
  série. Pas de changement de gabarit ni de code.
- Stats Instagram (7 déc. ~14:15, 458 abonnés) : **Tatum 29 / 1** en ~2 h (meilleur départ de la série, 1er commentaire
  depuis Durant), Embiid **43 / 0** (2 j) ; action Kyrie 2016 **77 / 0** (1 j, record du compte) ; duel Wemby-Shaq 35 / 0 ;
  drills 11–57 ; chiffre Wemby 40, autres 2–3. → la série tient 29–43 likes et l'« action » reste le format n°1.
- Rendu (arène) : **38,8 s** (143 mots de voix), aucun débordement, pion visible, cartes complètes (3 cases des listes),
  emoji 😂 bien rendu, avatar centré. Miniature OK (« HUÉ PAR SES FANS » ne touche pas l'emoji, nom « J. BROWN »).
- Photos : il reste **3** joueurs non traités avec photo (Trae, Brunson, Mitchell). Mathieu a déjà été prévenu le 6/12
  (notification) → pas de relance cette fois ; relancer à partir du 13/12 si aucune nouvelle photo n'est arrivée.
### Épisode 17 — Booker (« 5 trucs fous sur Booker ») — programmé le mer. 9 déc. 2026, 12:30
- Choix du joueur : **Booker**, 1er non coché du programme (pas de vote en cours). Équipe vérifiée : **Suns** (NBA.com Suns,
  20/11/2026 : 24,8 pts de moyenne, Phoenix 7-7 ; CBS, journal de match 2026-27 : 23 pts à Utah le 29/11). Couleur Suns
  via `color` [29,17,96] (TEAM non modifiée).
- Faits : jamais titulaire à Kentucky (38 matchs, 6e homme de la SEC) puis 13e choix 2015 (NCAA.org, NBA.com) ; concours à
  3 points 2018 : 28 pts en finale, record de Curry (2015) et Klay (2016, 27) battu (SI, ABC7, NBA.com) ; Kobe lui signe ses
  chaussures « Be legendary » le 23/03/2016, devenu un tatouage (NBC Sports, Bleacher Report, NBA.com) ; 70 pts à Boston
  le 24/03/2017 (un an et un jour plus tard), plus jeune à 70, défaite 130-120 (NBC Sports, NBA.com Suns, CBS) ; n°1 :
  match 2 contre les Pelicans (19/04/2022), il tombe au bord du terrain et fait un check à un bébé, « What's good
  homie? » (Arizona Sports, ClutchPoints, Pro Football Network). Écartés : histoire Redick « what a loser » (une seule
  source, un podcast), emplacement exact du tatouage (une seule source), Melvin Booker en NBA (doublon d'idée, non
  revérifié par 2 sources).
- Amélioration testée (1) : **question de commentaire posée aussi au milieu** (fin du n°3, juste après « Be legendary » :
  « Légende ou pas ? Dis-le en commentaire ! »), puis répétée en fin (« Booker : légende ou pas encore ? »). Pourquoi :
  Crescitaly (MAJ 4/07/2026) : quand les commentaires sont faibles, avancer la question de débat ; chez nous la question
  de fin seule reste à 0 commentaire (Gobert, Embiid). Accroche « affirmation choc » avec chiffre et hashtags mixtes conservés.
- Tendances relevées : Virlo listicles sport toujours au 19/11 (rien de neuf) ; Hooked basket : actu des matchs, edits,
  playoffs. Pas de changement de gabarit.
- Stats Instagram (6 déc. ~14:15, 459 abonnés) : Embiid **43 / 0** (~1 j, meilleur « 5 trucs » depuis SGA), Gobert
  **29 / 0** (2 j) ; action Kyrie 2016 39 / 0 en ~2 h ; drills 38–56 ; duels Wemby-Shaq 28 / 0, Iverson-Curry 25 / 2 ;
  chiffre Wemby 40, autres ~2. → la série tient 29–43 likes en arène ; commentaires toujours nuls partout sauf duels.
- Code : **carte vitrée de l'arène coupée en bas** depuis le passage à l'arène (30/11) : la 3e case des `list` et la
  dernière barre des `bars` étaient rognées (recadrage limité à y=1290 dans `arena/engine.scaled_card`) → limite portée à
  1440 (seul appelant : arena/top5.py ; taille max de la carte inchangée, contenu un peu réduit). Vérifié sur la carte
  « bars » à 3 barres et la liste de cet épisode, et sur la carte barres de Tatum.
- Rendu (arène) : 1er rendu à 169 mots = 43,7 s → texte ramené à 142 mots → **31,9 s**. Aucun débordement, pion visible,
  cartes complètes, emoji 👶 bien rendu, avatar centré. Miniature OK (« UN CHECK À UN BÉBÉ »).
- **Alerte photos envoyée à Mathieu le 6/12** (notification téléphone) : il reste 4 joueurs non traités avec photo
  (Brown, Trae, Brunson, Mitchell). Proposition : Jordan, Kobe, Shaq, Iverson, Magic, Bird, Dirk, Tony Parker, Kawhi
  Leonard, Anthony Davis. Ne pas relancer avant la semaine prochaine.
### Épisode 16 — Ja Morant (« 5 trucs fous sur Ja Morant ») — programmé le mar. 8 déc. 2026, 12:30
- Choix du joueur : **Morant**, 1er non coché du programme (pas de vote en cours : Gobert/Embiid posent un débat, pas un
  choix de joueur). Équipe vérifiée : **Trail Blazers** (échangé le 29/06/2026 contre Jerami Grant + Kris Murray : ESPN,
  NBA.com ; 14 pts / 4 pd dans la victoire 118-109 contre Utah le 3/12 : FanDuel Research). La photo fournie le montre
  en maillot Memphis : OK (cf. Giannis). Couleur Blazers via `color` [224,58,62] (TEAM non modifiée). Sujets judiciaires
  et suspensions volontairement laissés de côté (règle 3).
- Faits : sauts sur des pneus de camion dans le jardin familial, terrain construit par son père (NBA.com 2019, Andscape) ;
  24,4 pts / 10,2 pd à Murray State en 2018-19, 1er à 20 + 10 depuis que la NCAA compte les passes (1983-84) (SI,
  NBA.com/AP) ; 52 pts contre les Spurs le 28/02/2022, record des Grizzlies (le sien, 46, deux jours avant) + dunk sur
  Poeltl (2,13 m) (ESPN, AP via News4Jax) ; transfert à Portland (ESPN, NBA.com) ; n°1 : l'assistant de Murray State
  James Kane part s'acheter « des Doritos et un soda » et entend un ballon dans le gymnase annexe (USA Today HSS via inkl,
  Sportskeeda, Yahoo ; NBA.com pour le gymnase/la buvette). Écartés : père coéquipier de Ray Allen au lycée (sources
  faibles : Fadeaway, Heavy), nombre exact d'offres de bourse (Yahoo : 2, USA Today : 6 → doute).
- Amélioration testée (1) : **question de fin « A ou B » liée à un fait de la vidéo ET à l'actu** (« Ja à Portland : bon
  ou mauvais transfert ? », le n°2) au lieu d'un duel avec un joueur absent des faits. Pourquoi : Socialinsider (benchmarks
  2026, MAJ 19/10) : relier la question à ce que montre la vidéo, choix simple « l'un ou l'autre » ; le débat « X ou
  Y ? » reste à 0 commentaire sur Gobert (29 / 0) et Embiid (36 / 0). Accroche « affirmation choc » avec chiffre
  (« Cinquante-deux points en un match… et il doit tout à un paquet de Doritos ! ») et hashtags mixtes conservés.
- Tendances relevées : Virlo listicles sport toujours au 19/11 (rien de neuf) ; Socialinsider : commentaires +3 % sur un
  an, partages +13 %, surveiller le ratio commentaires/vues. Pas de changement de gabarit ni de code.
- Stats Instagram (5 déc. ~14:15, 455 abonnés) : **les « 5 trucs » remontent** : Gobert **29 / 0** (~1 j), Embiid
  **36 / 0** en ~2 h (meilleur départ depuis SGA) ; Kyrie resté à 3 / 1, Flagg 2 / 0. Le creux des 1er–2 déc. touchait
  tout le compte (chiffre Jokić 2, drill 2) : **ce n'était pas le visuel arène** (Gobert, Embiid sont en arène).
  Ailleurs : action LeBron 63 / 2, chiffre Wemby 40, Giannis 40, duels Kobe-Shaq 42 / 0, Iverson-Curry 25 / 2, drills 37.
  Commentaires toujours ~0 sur la série malgré le débat → piste de cet épisode.
- Rendu (arène) : **38,4 s** (142 mots de voix ; 1re version à 151 mots raccourcie avant rendu). Aucun débordement, pion
  visible, cartes lisibles, emoji 🥤 bien rendu, avatar centré. Miniature OK (« MERCI LES DORITOS » ne touche pas l'emoji).
- Pas d'alerte photos : 5 joueurs non traités avec photo (Booker, Brown, Trae, Brunson, Mitchell). Alerte au prochain
  épisode (il en restera 4).
### Épisode 15 — Tatum (« 5 trucs fous sur Tatum ») — programmé le lun. 7 déc. 2026, 12:30
- Choix du joueur : **Tatum**, 1er non coché du programme et l'autre nom du vote Kyrie (« Embiid ou Tatum ? »), promis
  au prochain créneau libre (sam. 5/12 = Embiid → lun. 7/12). Équipe vérifiée : Celtics, actif (ESPN, saison 2026-27 :
  26,4 pts / 6,9 rbd / 6,9 pd, Boston 13-8 ; retour du tendon d'Achille le 6/03/2026 contre Dallas, 298 jours après la
  rupture : NBC/AP, CBS). Couleur Celtics via `color` [0,122,51] (TEAM non modifiée). Le chiffre de la nuit Tatum du
  25/11 avait fait 55 likes : joueur porteur pour notre public.
- Faits : petit, il annonce la NBA en classe et un prof lui conseille un objectif plus réaliste (SI Vault 2021, CBS News
  Boston ; la classe varie selon les sources : CP/CE1/CM1 → « petit », sans classe) ; parrain Larry Hughes (12 saisons
  NBA, meilleur ami de son père) qui lui fait rencontrer Kobe (Andscape, NBC Sports Boston) ; 60 pts contre les Spurs le
  30/04/2021 après −32, record des Celtics de Bird (1985) égalé (NBA.com, CBS, ESPN) ; 51 pts au match 7 contre les
  Sixers le 14/05/2023, record pris à Curry (50, deux semaines avant) (NBA.com, WHYY/AP, CBS) ; n°1 : après le concours
  de dunks 2025, Deuce dit à Kevin Garnett que son père « ne sait faire aucun de ces dunks », Tatum : « Why you
  hating? » (SI, Pro Football Network, Sportskeeda). Écartés : 1-contre-1 contre LeBron à 9 ans (Andscape) vs autographe
  raté de LeBron à 11 ans (ABC7) — deux histoires différentes, une seule source chacune ; Tyronn Lue « cousin » (une
  seule source, surprenant) ; ligne exacte du retour (10 ou 12 rebonds selon NBC/CBS).
- Amélioration testée (1) : **3e mesure du débat « X ou Y ? » relié à un fait de la vidéo** (« Tatum ou Larry Bird : le
  meilleur Celtic ? », Bird étant dans le n°3) : Gobert (4/12) et Embiid (5/12) ne sont pas encore publiés, on garde la
  même question pour pouvoir comparer 3 épisodes. Accroche « affirmation choc » avec chiffre (« Cinquante et un points
  dans un match sept… et clashé par son propre fils ! »), hashtags mixtes conservés. Pas d'autre changement.
- Tendances relevées : Virlo (MAJ 19/11, inchangé) : formats sport qui percent le plus = storytime 34,4 %, tutos
  31,6 %, listicles 20,5 % ; hooks avertissement 25,8 %, question 23,8 %, affirmation 21,6 %. Hooked : ce qui perce en
  basket = actu des matchs et edits. Rien de neuf et mesuré → pas de changement de gabarit. Piste notée : le n°1 raconté
  comme une mini-scène avec dialogue (déjà le cas) ; l'« action » (histoire racontée) reste notre meilleur format.
- Stats Instagram (3 déc. ~13:15, 449 abonnés) : **« 5 trucs » en chute nette** : Flagg **2 / 0** (2 j), Kyrie **3 / 1**
  (~26 h ; le commentaire n'est pas lisible via l'API, vote non exploitable), alors que le reste du compte remonte :
  action Jordan 40 / 0 (16 h), chiffre Dončić 34 / 1 (6 h), Siakam 15, LeBron action 9 en 2 h ; duels faibles (Wemby-Jokić
  8 / 1, Curry-Durant 4 / 1). Avant : Durant 30 / 2, Edwards 37, SGA 40. → la baisse ne touche plus tout le compte mais
  les « 5 trucs » (et les duels) : 2 épisodes de suite à 2–3 likes. Coïncide avec le passage au visuel arène (30/11 ; date
  de rendu exacte de Flagg/Kyrie non vérifiable dans l'historique) et avec deux joueurs moins porteurs chez nous. **Signalé à Mathieu par
  notification le 3/12** (décision visuelle = la sienne, rien changé). À relever sur Gobert, Embiid, Tatum.
- Rendu (arène) : 1er rendu à 161 mots = **41,9 s** (trop long) → texte raccourci à 143 mots → **38,2 s**. Aucun
  débordement, pion visible, cartes lisibles, emoji 😂 bien rendu, avatar centré sur le visage. Miniature OK (« TRAHI
  PAR SON FILS », 18 caractères, ne touche pas l'emoji).
- Pas d'alerte photos : 6 joueurs non traités avec photo (Morant, Booker, Brown, Trae, Brunson, Mitchell).
### Épisode 14 — Embiid (« 5 trucs fous sur Embiid ») — programmé le sam. 5 déc. 2026, 12:30
- Choix du joueur : vote Kyrie (« Embiid ou Tatum ? ») illisible : Kyrie publié le 2/12 à 12:31, **1 like / 0 commentaire**
  au moment de préparer (2/12 vers 14:15). On prend donc **Embiid**, 1er non coché du programme et l'un des deux noms du
  vote ; **Tatum passe au prochain créneau libre** (l'autre nom du vote, déjà promis au public). Aucun des deux ne fait
  une actu plus forte que l'autre cette semaine. Équipe vérifiée : 76ers (ESPN, journal de match 2026-27 : 14 pts à
  Indiana le 28/11, 37 pts à Brooklyn le 17/11). Couleur Sixers via `color` [0,107,182] (TEAM non modifiée).
- Faits : ado au Cameroun il rêvait de volley, déclic devant la finale NBA 2009 (Britannica, CBS Sports, NBA.com Sixers) ;
  3e choix 2014, 2 saisons sans jouer (fracture du naviculaire), 1er match le 26/10/2016, MVP 2023 (6abc/AP, ABC7/AP,
  Britannica, NBA.com) ; 70 pts contre les Spurs de Wemby le 22/01/2024, record des Sixers de Wilt (68, 1967) (NBA.com,
  WHYY/AP, Britannica) ; naturalisé français en 2022, choisit Team USA, sifflé à chaque ballon aux JO, or contre la France
  98-87 le 10/08/2024 (WHYY/AP, CBS, MPR/NPR, NBC Washington) ; n°1 : à Kansas il raconte avoir tué un lion à 6 ans, ses
  coéquipiers le croient, « peut-être vrai, peut-être faux, je ne sais pas » (NBC Sports, NBA.com, Complex).
  Écartés : Rihanna « reviens quand tu seras All-Star » (Embiid n'a jamais nommé la star), « 2e Africain MVP après
  Olajuwon » (Steve Nash né à Johannesburg : formulation discutable), « basket commencé à 15 ans » (Britannica/CBS = 15,
  NBA.com = camp de l'été 2011 → doute, remplacé par le déclic de 2009 sur lequel les sources s'accordent).
- Amélioration testée (1) : **débat « X ou Y ? » relié à un fait de la vidéo** (« Embiid ou Wemby : le meilleur pivot ? »,
  Wemby étant déjà dans le n°3 et l'accroche) — 2e mesure du format débat après Gobert (ven. 4/12), pour ne pas trancher
  sur un seul épisode. Pourquoi : stats du 2/12 → Durant (question « KD plus fort que Jordan ? ») a eu 2 commentaires,
  les duels « X ou Y ? » 1 à 3, alors que le vote « prochain joueur » (Kyrie) et le oui/non Flagg restent à 0 ;
  Socialync (févr. 2026) : les choix « A ou B » sont la question de commentaire la plus facile, CTA dans les 2 dernières
  secondes ET dans la légende (déjà le cas). Accroche « affirmation choc » avec chiffre (« Soixante-dix points contre
  Wemby… et il a fait croire qu'il avait tué un lion ! ») et hashtags mixtes conservés.
- Tendances relevées : peu de données nouvelles (Hooked : en basket, ce qui perce = actu des matchs et edits ;
  ShortsFast oct. 2026 : aucune mesure publiée sur les hooks) → pas de changement de gabarit cette fois.
- Stats Instagram (2 déc. ~13:20, 448 abonnés) : **chute nette depuis le 1er déc.** sur tout le compte : Flagg **2 / 0**
  en ~26 h (Edwards 37, Jokić 19, Durant 30 / 2), duel Wemby-Jokić 7 / 1, chiffre Jokić 2, drill 2 ; Kyrie 1 / 0 en 2 h.
  Avant : Durant 30 / 2, chiffre Wemby 47, drills 14–31. → baisse générale de portée (pas propre aux « 5 trucs ») :
  à surveiller au prochain épisode ; si elle dure, le signaler à Mathieu.
- Rendu (arène) : **36,7 s** (144 mots de voix ; 1re version à 168 mots raccourcie avant rendu), aucun débordement, pion
  et cartes lisibles, emoji 🦁 bien rendu, avatar centré. Miniature OK (« UN LION À 6 ANS ?! » ne touche pas l'emoji).
- Pas d'alerte photos : 7 joueurs non traités avec photo (Tatum, Morant, Booker, Brown, Trae, Brunson, Mitchell).

### Épisode 13 — Gobert (« 5 trucs fous sur Gobert ») — programmé le ven. 4 déc. 2026, 12:30
- Choix du joueur : Embiid et Tatum (1ers non cochés) sont mis de côté car l'épisode Kyrie (mer. 2/12) fait voter
  « Embiid ou Tatum ? » et le vote n'est pas encore ouvert → on prend le suivant, **Gobert** (Français). **Le gagnant du
  vote passe au prochain créneau libre** (préparé mer. 2/12 ou jeu. 3/12, après lecture des commentaires Kyrie).
  Équipe vérifiée : Timberwolves (ESPN, journal de match 2026-27 : dernier match le 27/11 contre Memphis, statut actif).
  Couleur Wolves via `color` [12,35,64] dans le JSON (TEAM non modifiée).
- Faits : 27e choix de Denver en 2013, revendu à Utah contre le 46e choix (Erick Green) + de l'argent (NBA.com Jazz, SI,
  Deseret) ; 2022 : Minnesota donne 5 joueurs (dont Walker Kessler) + 4 premiers tours (ESPN, CBS News, NBC Sports) ;
  4e trophée de meilleur défenseur le 7/05/2024, record égalé avec Mutombo et Ben Wallace, Wemby 2e (Star Tribune, CBS,
  NBC/AP) ; geste de l'argent aux arbitres : 100 000 $ (10/03/2024) puis 75 000 $ (14/05/2024, match 4 contre Denver,
  une semaine après le trophée) (NBA.com officiel, CBS, NBC Bay Area, theScore) ; n°1 : son père Rudy Bourgarel (Marist
  College 1985-88) apparaît dans « Un prince à New York » (1988), scène Marist–St. John's au Madison Square Garden
  (Andscape, Deseret). Écartés : envergure « record » au combine 2013 (sources contradictoires : 7'8,5'' ou 7'9'',
  record / 4e / 2e), Covid de mars 2020 (sujet sensible, pas drôle).
- Amélioration testée (1) : **question de fin = débat français « X ou Y ? »** (« Gobert ou Tony Parker : le meilleur
  Français de l'histoire ? », écran via `end`, voix, légende). Pourquoi : stats du 30/11 → les duels « X ou Y ? »
  ont des commentaires (Duncan-Shaq 23 / 3, Giannis-Jokić 17 / 2, Curry-Kobe 28 / 2) alors que les « 5 trucs » à
  question oui/non restent à 0 (Edwards 37 / 0, Jokić 19 / 0, Durant 13 / 0 en 2 h) ; un débat franco-français touche
  directement notre public. Accroche « affirmation choc » avec chiffre (« Quatre fois meilleur défenseur… et son père a
  joué dans un film d'Eddie Murphy ! ») et hashtags mixtes conservés.
- Tendances relevées (Virlo, MAJ 19/11/2026) : listicles sport : avertissement 25,8 % (petit échantillon), question
  23,8 %, affirmation forte 21,6 % ; vidéos sans visage : choc 31,3 %, médiane des vidéos qui percent 24 s ; voix off sans
  visage 25,2 % > face caméra 19,9 % ; texte à l'écran dès la 1re image dans 85 % des vidéos sport → gabarit conforme.
  Opus : les nombres précis battent les nombres ronds. Aucune source ne mesure les appels au commentaire → on mesure nous-mêmes.
- Stats Instagram (30 nov. 13:20, 446 abonnés) : Edwards **37 / 0** (3 j), Jokić **19 / 0** (2 j), Durant 13 / 0 en
  ~2 h ; chiffre Wemby 43 / 0 ; action Ray Allen 62 / 2 ; duels Duncan-Shaq 23 / 3, Giannis-Jokić 17 / 2 ; drills 10–31.
  → likes des « 5 trucs » en baisse depuis Edwards (Jokić, Durant), commentaires toujours nuls.
- Rendu (visuel arène) : **36,5 s** (142 mots de voix), aucun débordement, pion visible, cartes lisibles, emoji 🎬 bien
  rendu, avatar centré. Miniature : « SON PÈRE DANS UN FILM ?! » puis « SON PÈRE AU CINÉMA ?! » touchaient l'emoji 🤯
  → **« PAPA AU CINÉMA ?! »** (bandeau ≤ 18 caractères avec « ?! »).
- Pas d'alerte photos : 8 joueurs non traités avec photo (Embiid, Tatum, Morant, Booker, Brown, Trae, Brunson, Mitchell).

### Épisode 12 — Kyrie (« 5 trucs fous sur Kyrie ») — programmé le mer. 2 déc. 2026, 12:30
- Équipe vérifiée : Mavericks (NBA.com Mavs : 25 pts contre les Clippers le 21/11/2026, 16 pts / 8 pd à Utah le 22/11 ;
  retour après 586 jours de rupture du LCA le 11/10/2026 : Bleacher Report, ClutchPoints) → 1er non coché du programme
  et d'actualité. Couleur `kyrie` déjà dans TEAM.
- Faits : né à Melbourne (1992), son père jouait aux Bulleen Boomers, double nationalité (Britannica, NBA.com Cavs, AAP) ;
  11 matchs à Duke (orteil) et n°1 de la draft 2011 (Britannica, Andscape) ; Uncle Drew, déguisé en papy pour Pepsi Max
  sur un playground du New Jersey en 2012 (Complex, NBC Sports) ; match 7 de 2016, égalité 89-89, 3 pts sur Curry à
  53 s, 1er titre de Cleveland (NBA.com, Fox News, Bangor Daily News/AP) ; n°1 : « la Terre est plate » (2017), puis
  excuses aux profs de sciences en oct. 2018 (NBA.com/AP, theScore, Fortune). Écartés : heures de maquillage, âge
  d'Uncle Drew et film de 2018 (non trouvés dans les sources lues), « 52 ans sans titre » (non sourcé), volonté de jouer
  pour l'Australie (article AAP non daté), « 586 jours » (le calcul donne 587 → on ne le met pas).
- Amélioration testée (1) : **question de fin = vote pour le prochain joueur entre deux noms** (« Prochain épisode :
  Embiid ou Tatum ? Vote en commentaire ! », à l'écran via `end`, à la voix et dans la légende) au lieu du oui/non sur
  le joueur. Pourquoi : depuis Dončić, les « 5 trucs » restent à 0 commentaire (Edwards 37 / 0, Jokić 19 / 0), alors
  que les duels « X ou Y ? » en ont 1 à 3 avec moins de likes ; Vidpal (sept. 2026) : finir en annonçant la vidéo
  suivante plutôt qu'en outro ; Anijam (nov. 2026) : le format série fidélise. → **le prochain épisode doit être le
  gagnant du vote (Embiid ou Tatum)**, à annoncer dans son accroche si possible. Accroche « affirmation choc » et
  hashtags mixtes conservés ; ~130 mots de voix → **35,4 s**.
- Tendances relevées : Revid (76 889 TikToks 2026) : vidéo médiane 57 s mais médiane du top 100 = 36,5 s → on reste à
  30–40 s ; Volume (nov. 2026) : formats « [nombre] faits sur [sujet] » avec beaucoup de texte à l'écran = 9× les vues
  habituelles (petit échantillon) → notre gabarit va dans ce sens.
- Stats Instagram (29 nov. ~14:00, 442 abonnés) : Edwards **37 / 0** (2 j), Jokić **19 / 0** (~1 j) ; action Ray Allen
  62 / 2 (toujours n°1) ; duels Duncan-Shaq 23 / 3, Curry-Kobe 27 / 1, Giannis-Jokić 15 / 2 ; drills 10–25 ; chiffre de
  la nuit 1–2 en quelques heures. → likes stables, commentaires toujours nuls sur les « 5 trucs ».
- Rendu : aucun débordement, emoji 🌍 bien rendu, avatar centré, miniature OK (« LA TERRE EST PLATE ?! »).
- Pas d'alerte photos : 9 joueurs non traités avec photo.

### Épisode 11 — Flagg (« 5 trucs fous sur Flagg ») — programmé le mar. 1er déc. 2026, 12:30
- Équipe vérifiée : Mavericks (NBA.com, 4/11/2026 : 2e saison, 25,2 pts / 6,5 pd ; 34 pts, 8 pd contre Phoenix la nuit
  du 27/11, notre chiffre de la nuit) → joueur d'actualité, 1er non coché du programme. Couleur `flagg` déjà dans TEAM.
- Faits : Dallas gagne la loterie 2025 avec 1,8 % de chances, du 11e au 1er rang (ESPN, NBC Sports) ; à 17 ans, un mois
  après son bal de lycée, 3 pts sur Anthony Davis face à l'équipe olympique (juillet 2024 : NBA.com, AP via NBC DFW) ;
  42 pts à 18 ans contre Utah le 15/12/2025, record des 18 ans (LeBron 37) (Al Jazeera, NBC Sports, CBS News) ; 51 pts
  contre Orlando le 3/04/2026, 1er ado à 50 (CBS Sports, Flashscore, People/AOL) ; n°1 : jeu Chime « Mama, I Made It » :
  sa carte rookie, lui 2,5 M$, sa mère 1 $, « You've gotta make sure you're not a bust first » (SI, Yardbarker ×2 :
  Athlon et SportsRush). Écartés : sa mère jamais battue en 1 contre 1 (doublon « maman » avec le n°1), Celtics 1986
  en DVD dans la voiture (une source lue en entier), ROY 2025-26 (vainqueur non vérifié).
- Amélioration testée (1) : **vidéo plus courte, ~30 s** (128 mots de voix contre 138–147 ; 1er rendu 31,3 s, rendu
  final **34,0 s**, la voix varie d'un rendu à l'autre) : piste notée sur Durant (médiane 24 s des vidéos sans visage qui
  percent, Virlo) ; Opus/Virlo 2026 : le taux de complétion pèse plus que la durée. Accroche « affirmation choc » avec
  chiffre + nom (« Dix-neuf ans… et Cooper Flagg a déjà battu un record de LeBron ! ») reconduite (3e mesure après
  Jokić et Durant). Question de fin oui/non et hashtags mixtes conservés.
- Code : **avatar rond recentré** : `head_box` ne regarde plus que le haut du crâne (30 % du carré au lieu de 60 %, le
  bras tendu de Flagg décentrait l'avatar) + option JSON `avatar_scale` (0,55 ici : photo quasi en pied). Vérifié sur
  toutes les photos de top10/assets/ : cadrage identique ou meilleur (Kyrie). Duel non concerné (chiffre/photos.py).
  Bandeau de miniature : « SA MÈRE VA TE FAIRE RIRE » passait sous l'emoji 🤯 → « SA MÈRE L'A CLASHÉ ».
- Stats Instagram (28 nov. 13:15, 438 abonnés) : **Edwards 37 likes / 0 com.** en ~1 j (accroche mystère : niveau SGA
  40 / 0) ; Jokić 6 / 0 en 50 min ; SGA 40 ; Giannis 27 ; Dončić 48 / 2. Nouveau format « action » Ray Allen 2013 =
  **62 / 2** (meilleur du compte cette semaine) ; duels Duncan-Shaq 21 / 3, Curry-Kobe 27 / 1 ; chiffre Wemby 38, Tatum
  55, autres 2–12 ; drills 10–22. → les « 5 trucs » tiennent 27–48 likes, mais les commentaires restent rares (seul
  Dončić) malgré la question oui/non : à surveiller ; l'histoire racontée (action) fait mieux que la liste.
- Pas d'alerte photos : 10 joueurs non traités avec photo.

### Épisode 10 — Durant (« 5 trucs fous sur Durant ») — programmé le lun. 30 nov. 2026, 12:30
- Équipe vérifiée : Rockets (Washington Post 23/11/2026 : 32 pts contre les Clippers ; ESPN, Rockets-Suns 25/11/2026).
  Couleur `durant` (rouge Rockets) déjà dans TEAM. La photo fournie le montre en t-shirt Warriors : OK (cf. Giannis).
- Faits : 0 répétition à 84 kg (185 lb) au développé couché, seul prospect dans ce cas en 2007, puis drafté n°2 (ESPN
  TrueHoop, Complex, NBA.com) ; discours de MVP du 6 mai 2014, « You the real MVP », « You went to sleep hungry » (NBA.com,
  SI) ; 1er basketteur avec 4 médailles d'or olympiques (Bleacher Report, Andscape) ; dépasse Jordan (32 292) le
  21/03/2026 avec Houston, 32 294 pts (NBA.com/AP, SI) ; n°1 : tweets de 2017 à la 3e personne contre le Thunder et
  Billy Donovan depuis son vrai compte, excuses ensuite (SI, NBC Sports, CBS). Écartés : « 33 000 points » le 25/11
  (une seule source faible), classement exact « 5e » en nov. 2026 (non revérifié → « Jordan dépassé » seulement).
- Amélioration testée (1) : **accroche « affirmation choc » reconduite** (« Kevin Durant a dépassé Michael Jordan… mais
  il s'est fait piéger par son propre Twitter ! »), pour avoir 2 mesures avant de trancher (Jokić = 1re). Virlo (MAJ
  19/11/2026, 6 sem.) : vidéos sans visage, « shock statement » 31,3 % > story tease 27,9 % > question 25,2 % ; listicles
  sport : la « bold claim » est la plus utilisée (44 %), l'avertissement à 25,8 % (petit échantillon). Question de fin
  clivante avec la légende de comparaison (« KD plus fort que Jordan : oui ou non ? ») pour tenter de relancer les
  commentaires (SGA à 0). Piste suivante : viser ~30 s (médiane des vidéos sans visage qui percent = 24 s chez Virlo).
- Stats Instagram (26 nov. 13:16, 434 abonnés) : **SGA 40 likes / 0 com.** en ~1 j (accroche avertissement + hashtags
  mixtes : 3e meilleur épisode après Dončić 48 / 2 et Curry 46 / 0) ; Giannis 27 / 0 ; LeBron 26 ; Wemby 2 = 29.
  Chiffre : Tatum 55 / 1, Wemby 34–44, autres 4–15 ; duels récents en baisse (Kobe-LeBron 11, Shaq-Kareem 19) ; drills
  2–39. → les « 5 trucs » restent au niveau des meilleurs chiffres ; commentaires toujours rares hors Dončić.
- Rendu : **38,1 s** (138 mots de voix), aucun débordement ; emoji 🤦 bien rendu ; avatar centré.
- Pas d'alerte photos : 11 joueurs non traités avec photo.

### Épisode 9 — Jokić (« 5 trucs fous sur Jokić ») — programmé le sam. 28 nov. 2026, 12:30
- Équipe vérifiée : Nuggets (joueur de la semaine à l'Ouest le 23/11/2026 : NBA.com Nuggets, Denver Gazette) → joueur
  d'actualité, passé en tête comme prévu par l'ordre du programme. Couleur `jokic` déjà dans TEAM.
- Faits : ~3 L de Coca par jour avant la NBA, dernier dans l'avion pour Denver (CBS, SI, Fox Sports) ; triple-double en
  14 min 33 s contre les Bucks (15/02/2018), record de 1955 effacé (SI, CBS, Guinness) ; 2025-26 : 1er de l'histoire
  meilleur rebondeur ET passeur (NBA.com, theScore) ; champion 2023 : « I need to go home. On Sundays, I have my horse
  racing » + courses de trot à Sombor (Yahoo Sports, AP via ESPN et CBS News) ; n°1 : drafté (41e, 2014) pendant une
  pub Taco Bell, dit n'en avoir jamais mangé (Fox News, Bleacher Report, SI, CBS). Écartés : « il dormait pendant la
  draft » (une seule source solide), « top 3 points/rebonds/passes 2024-25 » (la source parle aussi des interceptions),
  « record toujours en vigueur » pour le triple-double (non vérifié en 2026 → formulé « effacé en 2018 »).
- Amélioration testée (1) : **accroche « affirmation choc » avec un chiffre concret** (« Quarante joueurs choisis avant
  lui à la draft… et c'est lui le génie de la NBA ! ») au lieu de l'accroche mystère : Virlo, vidéos sans visage
  (oct.–nov. 2026, 36 443 vidéos) : hooks « shock statement » 31,3 % de vidéos à 2× les vues habituelles, contre 27,9 %
  pour le teasing d'histoire et 25,2 % pour la question. Question de fin oui/non (« plus fort que Wemby ? », débat FR)
  et hashtags mixtes conservés. Outro raccourcie (« choisis le prochain joueur » reste à l'écran et dans la légende).
- Stats Instagram (25 nov. 13:18, 423 abonnés) : Dončić 48 likes / 2 com. (5 j) ; Curry 46 / 0 ; Giannis **27 / 0**
  en 2 j (accroche d'actu : pas d'effet visible, en dessous de Curry/Dončić) ; LeBron 26 ; Wemby 2 = 29 ; Wemby 1 = 25 ;
  SGA 3 / 0 après ~1 h. Duels : Jordan-LeBron 59 / 36, Kobe-Jordan 24 / 10, Kobe-LeBron 11 / 0 en 17 h. Chiffre :
  Wemby-Herro 44, Tatum 23, autres 4–15 ; drills 2–39. → la notoriété du joueur reste le 1er facteur ; la question
  oui/non n'a donné des commentaires que sur Dončić : à confirmer avec SGA/Edwards/Jokić.
- Rendu : **35,8 s** (145 mots de voix), aucun débordement ; emoji 🌮 bien rendu ; accent du « Ć » qui frôle le bandeau
  rouge sur la miniature (acceptable).
- Pas d'alerte photos : 12 joueurs non traités avec photo.

### Épisode 8 — Edwards (« 5 trucs fous sur Edwards ») — programmé le ven. 27 nov. 2026, 12:30
- Équipe vérifiée : Timberwolves (ESPN 27/10/2026 ; AP via MPR News 20/11/2026 : en rééducation après une arthroscopie
  du genou droit le 29/10, pas de date de retour). Couleur `edwards` déjà dans TEAM.
- Faits : enfant star du football américain à Atlanta + promet la NFL s'il gagne un titre (Star Tribune, CBS, Fox
  Sports) ; ~21 paquets de Hot Fries par semaine, d'après lui (GQ via Bleacher Report, TMZ, FanSided) ; dunk sur John
  Collins (18/03/2024) élu dunk + photo de l'année, doigt déboîté (NBA.com, FOX 9, CBS) ; la veille de la draft 2020
  (n°1) : « I can't watch basketball » (CBS, Complex, SI) ; n°1 : rookie, ne sait pas qui est A-Rod, son futur
  propriétaire, « I don't know nothing about baseball » (Star Tribune, CBS, SI). Écartés : « un chien ou un lion »
  (sources faibles), « youngest to 1,000 3PM » (une seule source), McDonald's commandé en conférence (doublon « bouffe »).
- Amélioration testée (1) : **accroche mystère avec un nom concret** (« Quel rapport entre Anthony Edwards et une star
  du baseball ? Réponse au numéro un ! ») au lieu de l'avertissement générique : Virlo, semaine du 2 nov. 2026
  (1,1 M de TikToks) : hooks curiosité/mystère 31,6 % de réussite contre 21,8 % pour l'affirmation forte ; Opus (2026) :
  mettre le nom/chiffre le plus concret dans les 3 premières secondes. Question de fin oui/non et hashtags mixtes conservés.
- Stats Instagram (23 nov. 13:22, 418 abonnés) : **Dončić = 48 likes / 3 com.** (3 j, record de la série) ; Curry
  46 / 0 ; LeBron 26 / 0 ; Wemby 2 = 29 / 0 ; Wemby 1 = 25 / 0 ; Giannis publié il y a 50 min (0 / 0). Duels : Jordan-LeBron
  58 / 36, Kobe-Jordan 24 / 10, Shaq-Kareem 19 / 0, Magic-Bird 18 / 1. Chiffre Wemby-Herro 44, autres 4–35 ; drill
  retreat 39. → les « 5 trucs » restent au niveau des meilleurs formats en likes ; seul l'épisode à question oui/non
  a des commentaires : on la garde. SGA (oui/non + avertissement) et Giannis à relever au prochain épisode.
- Rendu : **36,6 s** (147 mots de voix), aucun débordement. 1er aperçu en échec (apt coupé par le timeout → « dpkg was
  interrupted » aux essais suivants) → top10.yml lance désormais `sudo dpkg --configure -a` avant chaque essai ; relancé, OK.
- Pas d'alerte photos : 13 joueurs non traités avec photo.

### Épisode 7 — SGA (« 5 trucs fous sur SGA ») — programmé le mer. 25 nov. 2026, 12:30
- Équipe vérifiée : Thunder (CBS Sports nov. 2026 ; AP 22/10/2026). Couleur `sga` déjà dans TEAM.
- Faits : mère sur 400 m aux JO de Barcelone 1992 pour Antigua-et-Barbuda (Olympics.com, Wikipedia, Heavy) ; recalé de
  l'équipe JV de St. Thomas More en 1re année de lycée (News On 6/KOTV, On3) ; MVP + meilleur marqueur + MVP des Finales
  en 2025, comme Jordan, Shaq, Kareem (CBS, SI) ; 141 matchs de suite à 20 pts+, record de Chamberlain (126) battu,
  série arrêtée le 22/10/2026 (AP/AJC, NBC Sports, Fox/AP) ; n°1 : son père garde le trophée de MVP de la finale de
  conférence Ouest 2025, « You acting like it's yours! » (SI, AOL, Yardbarker). Écarté : Ares qui fait presque tomber le
  trophée de MVP des Finales (une seule source solide). Durée **40,0 s** (1er rendu 40,8 s : hook et 3 faits raccourcis ;
  ~150 mots de voix = limite, viser 140).
- Améliorations testées (2) : (1) **accroche « avertissement »** (« Attention : tu ne verras plus jamais SGA pareil »)
  + aperçu du n°1 (« c'est la faute de son père ») : étude Virlo sur 1 977 listicles sport (oct.–nov. 2026), les hooks
  avertissement / affirmation forte font le plus souvent 2× les vues habituelles du compte. (2) **hashtags mixtes**
  (11 : niche + génériques #pourtoi #fyp) : OpusClip (13,5 M de TikToks 2026) voit des vues médianes ~2,5× plus hautes
  avec un mélange niche + générique qu'avec des hashtags de niche seuls (corrélation). Question de fin oui/non conservée.
- Stats Instagram (21 nov. 13:15, 408 abonnés) : **Dončić = 46 likes / 3 commentaires** en ~1 j → premiers commentaires
  de la série : la question oui/non fonctionne, on la garde. Curry 47 / 0, LeBron 26 / 0, Wemby 2 = 29 / 0,
  Wemby 1 = 25 / 0. Duels : Jordan-LeBron 58 / 36, Kobe-Jordan 24 / 10, Magic-Bird 18 / 1. Chiffre de la nuit Wemby 33,
  autres 1–15 ; quiz 0–8. → les « 5 trucs » restent la 2e série en likes, derrière les duels pour les commentaires.
- Pas d'alerte photos : 14 joueurs non traités avec photo.

### Épisode 6 — Giannis (« 5 trucs fous sur Giannis ») — programmé le lun. 23 nov. 2026, 12:30
- Équipe vérifiée : Miami Heat (échangé cet été contre Herro, Ware, Jaquez, Jakucionis + 3 premiers tours ; AP 18/11,
  Yahoo, NBA.com Heat). Il retrouve les Bucks le 18/11 → joueur d'actualité. `color` Heat [152,0,46] dans le JSON
  (la table TEAM garde le vert Bucks, non modifiée). La photo fournie le montre en maillot Bucks : OK, mais une photo
  au Heat serait mieux.
- Faits : vendait des lunettes de soleil dans les rues d'Athènes avec Thanasis (Olympics.com, NBC Sports) ; MVP + DPOY
  la même saison 2019-20, seuls Jordan et Olajuwon avant (AP via Fox 6, Audacy) ; 50 pts au match 6 de la finale 2021,
  1er titre des Bucks en 50 ans (AP/Bangor Daily News, Sky Sports) ; Giannis, Thanasis, Kostas = 1er trio de frères
  champions NBA (CBS News, Eurohoops) ; n°1 : rookie, il envoie son argent à sa famille, plafond de retrait atteint,
  court vers la salle en plein hiver, un couple le reconnaît et le dépose (SI ×2, Complex, NBC Sports).
- Améliorations testées (2) : (1) **accroche d'actualité** (« Giannis, le patron du Heat ? ») : les guides sport 2026
  (fluxnote) conseillent d'ouvrir sur le contexte le plus fort ; l'actu (transfert + retour à Milwaukee) donne une
  raison de regarder maintenant. (2) **vidéo plus courte** : ~140 mots de voix → **34,5 s** (Dončić 37 s, LeBron 40 s) ;
  les mêmes guides donnent < 30 s comme meilleur taux de complétion pour le sport. Question de fin oui/non conservée
  (« Giannis au Heat : oui ou non ? ») pour confirmer l'effet testé sur Dončić.
- Rendu : l'emoji 🕶️ s'affichait en petit pictogramme noir presque invisible (variante texte) → remplacé par 😎.
  À éviter : emojis avec sélecteur de variante (FE0F). Titre de l'accroche qui frôle le haut de la tête : acceptable.
- 1er passage de programmation en échec (installation ffmpeg/apt > 8 min côté GitHub) → relancé, OK.
- Stats Instagram (18 nov. 13:20, 396 abonnés) : Curry = **47 likes** / 0 com. (2 j, record de la série) ; LeBron =
  8 / 0 en ~2 h ; Wemby 2 = 29 / 0 ; Wemby 1 = 25 / 0. Duels : Jordan-LeBron 56 / **33 com.**, Kobe-Jordan 20 / 8 en
  ~17 h. Chiffre Giannis 35 / 2. → les « 5 trucs » sont la série qui fait le plus de likes après les duels, mais
  toujours 0 commentaire : la question débat (Dončić, puis Giannis) reste LA piste à mesurer.
- Pas d'alerte photos : 15 joueurs non traités avec photo.

### Épisode 5 — Dončić (« 5 trucs fous sur Luka ») — programmé le ven. 20 nov. 2026, 12:30
- Faits : pro au Real Madrid à 16 ans, plus jeune de l'histoire du club (Eurohoops, Bleacher Report) ; MVP de l'Euroligue
  à 19 ans, record (CBS, STA, Arizona Sports) ; 73 points à Atlanta en 2024, seuls Chamberlain et Kobe au-dessus (Yahoo,
  Fox 4, TSN) ; lancer franc raté exprès → égalisation, 60-21-10 inédit (CBS/AP, SI, ESPN) ; n°1 : faux enterrement avec
  cercueil par des fans de Dallas après l'échange aux Lakers, 2 fév. 2025 (Fox News, SI, Complex). Équipe actuelle
  vérifiée : Lakers (43 pts contre Phoenix la nuit du 15/11, en pleine série de 40 pts → joueur d'actualité).
  Durée 37,0 s (1er rendu 40,2 s : 2 phrases raccourcies).
- Amélioration testée (1) : **question de fin fermée et clivante** (« Luka top 3 de la NBA : oui ou non ? ») au lieu de
  « Lequel t'a le plus surpris ? », à l'écran (nouvelle option JSON `end`), à la voix et dans la légende. Pourquoi : les
  « 5 trucs » ont 0 commentaire, alors que le Duel Jordan/LeBron (« C'est qui le GOAT pour toi ? ») en a 20 ; les guides
  2026 (socialk.it) : un avis tranché à donner en un mot = le commentaire le plus facile. Relance au milieu et aperçu du
  n°1 dans l'accroche conservés.
- Code : `end` dans top10/main.py (défaut inchangé, Duel non concerné). Avec 3 barres, la `note` chevauchait les
  sous-titres → enlevée sur cet épisode.
- Stats Instagram (16 nov. 13:20, 393 abonnés) : Curry = 8 likes / 0 com. en ~1,5 h ; Wemby 2 = 29 likes / 0 com. ;
  Duel Jordan-LeBron = 46 likes / **20 com.** ; chiffre Dončić 33 / 1, chiffre Giannis 35 / 2, drill Mikan 22 / 0,
  quiz 2–4. → les « 5 trucs » sont au niveau des bons chiffres en likes mais toujours à 0 commentaire : le débat
  binaire est la piste n°1. À relever : effet de la question oui/non sur cet épisode.
- Pas d'alerte photos : 16 joueurs non traités avec photo.

### Épisode 4 — Curry (« 5 trucs fous sur Curry ») — programmé le lun. 16 nov. 2026, 12:30
- Faits : né dans le même hôpital que LeBron à Akron (NBA.com Warriors, NBC Sports, Bleacher Report) ; 402 trois-points
  en 2015-16, ancien record 286… le sien (ESPN, AP/ABC, Guinness) ; rencontre Ayesha à 15 ans à l'église, elle le trouve
  « pas pour elle » (ET, The Knot) ; 1er joueur à 4 000 trois-points, mars 2025 (ESPN, CBS, AP/ABC) ; n°1 : la réunion
  ratée de Nike en 2013 (« Steph-on » + diapo au nom de Kevin Durant) → Under Armour (NBC Sports/Dell Curry, Fox, Complex).
  Écarté : « seule Davidson lui a offert une bourse » (Virginia Tech/Greenberg contestent → doute = on enlève).
  Durée 38,1 s (151 mots de voix, outro raccourcie).
- Amélioration testée (1) : **relance au milieu** (« Et reste jusqu'au bout pour le un ! » au début du n°3, ~14 s) :
  les guides rétention 2026 (socialk.it, joyspace) conseillent un « re-hook » vers 30–40 % de la vidéo, là où
  l'attention chute. Hook gardé avec aperçu du n°1 (« c'est une gaffe énorme »), comme LeBron.
- Stats Instagram (14 nov., 391 abonnés) : Wemby 1 = 25 likes / 0 com. (2 j) ; Wemby 2 = 28 likes / 0 com. en ~4 h
  → au niveau des meilleurs chiffres de la nuit Wemby (15–51) et 3–5× les autres vidéos (chiffre hors Wemby 5–18,
  quiz 2–12, drills 5–10). Point faible : **0 commentaire** malgré l'appel en fin de vidéo (les quiz en ont 1–2) →
  piste pour un prochain épisode : une question fermée et facile (« Tu en connaissais combien sur 5 ? »).
  Insights (vues) toujours inaccessibles (#10).
- Programme : 9 joueurs ajoutés (photos arrivées le 12/11). Pas d'alerte photos : 17 joueurs non traités avec photo.

### Épisode 3 — LeBron (« 5 trucs fous sur LeBron ») — programmé le mer. 18 nov. 2026, 18:30
- Faits : salaire 52,6 M$ → 3,9 M$ aux Sixers (Fortune, CBS, IBTimes) ; 83 jours d'école manqués en CM1
  (The 74, FutureEd, GMA, ESPN) ; gaucher qui tire de la droite (Complex, GiveMeSport) ; jamais de 27-7-7 en saison
  régulière (AP, ESPN via Sportskeeda, LarryBrownSports) ; n°1 : gorgée du vin d'un fan en plein match contre
  Chicago le 2 nov., « c'était correct » (AP, 6abc, SI). Durée finale 40,2 s (limite haute : viser ~150 mots de voix).
- Amélioration testée (1) : **accroche avec aperçu du n°1** (« …et le numéro un s'est passé ce mois-ci, en plein
  match ! ») : écart de curiosité dès les 3 premières secondes ; les études 2026 sur les hooks TikTok (opus.pro,
  34 k clips) montrent que l'algorithme juge en ~1,5 s et que les hooks « résultat/aperçu » font ~2× plus de vues.
  À comparer avec les épisodes Wemby (hook sans teasing).
- Code : dans le visuel `emoji`, l'emoji est réduit (×0,75) quand il y a un bandeau en haut ET en bas
  (le verre chevauchait le bandeau). Option `shout` à éviter avec `emoji` + `top` (chevauchement à y≈610).
- Code : vidéo de 20 Mo refusée par Discord (413, limite ~10 Mo) → `schedule` envoie désormais un aperçu allégé
  en 720p (~7 Mo) si l'envoi pleine qualité échoue ; la publication reste en pleine qualité.
- docs/proto supprimé : ses fichiers suivis (aperçus d'autres séries) faisaient échouer le commit de mise en file
  (`rm -rf docs/proto` + `pull --rebase`). Un 1er message Discord LeBron (sans file) est orphelin : seul le 2e compte.
- Stats Instagram (12 nov.) : aucun épisode « 5 trucs » encore publié (Wemby 1 décalé au 12 nov. 19:00).
  Repère : les vidéos Wemby du chiffre de la nuit font 39–51 likes, les autres 5–18, les quiz 4–11 →
  la notoriété du joueur pèse énormément. Insights (vues) non accessibles : permission #10 de l'appli.
- Pas d'alerte photos : 9 joueurs non traités avec photo restent.

### Épisodes 1 et 2 — Wemby (« 5 trucs fous », « 5 trucs que tu ignores ») — programmés les 11 et 14 nov. 2026
- Construits d'après l'analyse du 9 nov. : formats viraux sans visage = « 10 trucs bizarres sur X »
  (Why Guy, 180 k–1 M vues), anecdotes coulisses (@nbafacts_fr, 5–170 k), data animée (@justcodingvibes, jusqu'à 1,4 M).
- Version 10 faits (58 s) jugée trop longue par Mathieu → passage à 5 faits (35 s).
- Photo officielle fournie par Mathieu (wemby.png).
- Résultats : à relever.
