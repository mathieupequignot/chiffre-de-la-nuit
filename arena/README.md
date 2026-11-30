# Formats « arène » (prototype du 30 nov. 2026)

Demande de Mathieu (30 nov.) : le contenu est trop redondant (même fond noir/orange et cartes plates partout) ; garder
la même base (textes, faits, stats, voix) avec un visuel au niveau de « L'action qui a tout changé ».

Principe : chaque format est traduit en scènes pour le moteur 3D de l'action (action/main.py : terrain, tribunes, pions,
caméra qui bouge, titres en deux lignes, sous-titres mot à mot), avec une carte d'information vitrée par-dessus.
- `arena/top5.py` : 5 trucs fous (pion du joueur, N°5 → N°1, visuels des faits sur la carte, photo en ouverture/fin).
- `arena/duel.py` : duel (deux pions en un contre un, tableau de score avec avatars, gagnant de chaque manche surligné).
- `arena/chiffre.py` : chiffre de la nuit (couleurs des deux équipes, score final, stats qui s'empilent, nom dès la 1re seconde).
- `arena/engine.py` : rendu, caméra qui suit le joueur, petites actions génériques (dribble, tir à 3 points, lay-up, dunk).
Les pions font de l'animation de décor (pas une reconstitution du match) ; aucune image de match, aucun logo.

Prototype (rien n'est publié) : workflow « Prototypes « arène » » (arena-proto.yml) → docs/proto/arena_*.mp4.
Pas encore branché sur la publication : en attente de la validation de Mathieu. Les miniatures restent celles de chaque format.
