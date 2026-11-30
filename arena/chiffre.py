"""Chiffre de la nuit en version arène : le match de la nuit sur le terrain 3D (couleurs des deux équipes, score
final en haut), le joueur du jour marque à chaque stat annoncée, cartes vitrées (stats, adresse, +/-, résultat).
Photo uniquement si Mathieu l'a fournie (chiffre/photos.py). Mêmes textes, même voix, même miniature."""
import os
from PIL import Image

from chiffre.render import W, H, text, blit, ease_out, ease_back
from chiffre import photos
from . import engine as E

HOME = {"P": [0, 25], "d1": [-3, 20], "d2": [4, 18]}


def build(D, segs):
    me, op = D["me"], D["opp"]
    last = D["last"]
    ep = {"file": "chiffre", "brand": "LE CHIFFRE DE LA NUIT", "floor_text": D["date_label"], "paint": list(me["bg"]),
          "teams": {"A": {"code": me["code"], "color": list(me["bg"]), "num": list(me["fg"])},
                    "B": {"code": op["code"], "color": list(op["bg"]), "num": list(op["fg"])}},
          "players": {"P": {"team": "A", "num": "", "label": last, "pos": HOME["P"]},
                      "d1": {"team": "B", "num": "", "pos": HOME["d1"]}, "d2": {"team": "B", "num": "", "pos": HOME["d2"]}},
          "scenes": []}
    score = [D["my_pts"], D["op_pts"]]
    cues, ia = [], 0
    for cue, txt in segs:
        if cue == "A": cue = f"A{ia}"; ia += 1
        cues.append((cue, txt))
    rows = D["rows"]
    for i, (cue, txt) in enumerate(cues):
        sc = {"cue": cue, "voice": txt, "score": score}
        base = cue[0]
        if base == "H":
            # le nom du joueur dès la 1re seconde (les accroches mystère « c'est lui » font ~0 vue sur YouTube)
            hk = list(D["hook"])
            if last not in " ".join(hk) and D["first"] not in " ".join(hk):
                hk = [f"{D['first']} {last}", " ".join(hk)]
            sc.update(small=hk[0], big=hk[1], color="yellow", labels=False,
                      cam={"from": "celebrate", "to": "wide_close"}, ball=[{"do": "dribble", "who": "P", "p": [0, 1]}])
        elif base == "A":
            j = int(cue[1:])
            kind = ["three", "drive", "dunk", "cross", "three"][j % 5]
            mv, ball, jumps, arms, sfx, end = E.moves_for(kind, "P", tuple(HOME["P"]), ("d1", "d2"))
            for pid, h in HOME.items():
                m = mv.setdefault(pid, {"to": h, "p": [0, 0.01]}); m["from"] = h
            big = f"{rows[j][0]} {rows[j][1]}" if j < len(rows) else (D.get("banner") or D["stamp"])
            sc.update(small=f"{D['first']} {last}", big=big, color="yellow" if j < len(rows) else "green", moves=mv, ball=ball,
                      jumps=jumps, arms=arms, sfx=sfx, glow=["P"], cam=E.track_cam(HOME["P"], (end[0], end[1] + 5), j, drop=-0.5))
        elif base == "B":
            sc.update(small="LE PATRON DE LA NUIT", big=last, color="yellow", cam={"from": "wide_close", "to": "celebrate"},
                      ball=[{"do": "hold", "who": "P", "h": 9.5, "p": [0, 1]}], arms={"P": [0.3, 1]}, glow=["P"])
        elif base == "C":
            m_, a_ = D["fg"]
            mv, ball, jumps, arms, sfx, end = E.moves_for("three", "P", tuple(HOME["P"]), ("d1", "d2"))
            for pid, h in HOME.items():
                m = mv.setdefault(pid, {"to": h, "p": [0, 0.01]}); m["from"] = h
            sc.update(small="ADRESSE AU TIR", big=f"{m_} SUR {a_}", color="green", moves=mv, ball=ball, jumps=jumps, arms=arms,
                      sfx=sfx, cam=E.track_cam(HOME["P"], (end[0], end[1] + 5), 3, drop=-0.5))
        elif base == "D":
            sc.update(small="QUAND IL ÉTAIT SUR LE TERRAIN", big=f"+{D['pm']}", color="green", cam=E.track_cam(HOME["P"], HOME["P"], 1, drop=-0.5),
                      ball=[{"do": "dribble", "who": "P", "p": [0, 1]}])
        elif base == "E":
            sc.update(small="SCORE FINAL", big="VICTOIRE !" if D["win"] else "DÉFAITE…", color="green" if D["win"] else "red",
                      cam={"from": "wide", "to": "wide_close"}, celebrate=["P"] if D["win"] else [],
                      ball=[{"do": "hold", "who": "P", "h": 7.6, "p": [0, 1]}], sfx=[["roar", 0.2]] if D["win"] else [])
        elif base == "F":
            sc.update(small=D["punch"][0], big=D["punch"][1], color="yellow", cam={"from": "wide_close", "to": "celebrate"},
                      celebrate=["P"] if D["win"] else [], confetti=D["win"], ball=[{"do": "hold", "who": "P", "h": 9.5, "p": [0, 1]}],
                      sfx=[["chord", 0.0]])
        else:  # G : abonnement
            sc.update(small="LE CHIFFRE DE LA NUIT", big="ABONNE-TOI", color="yellow", cam="celebrate", labels=False,
                      ball=[{"do": "hold", "who": "P", "h": 9.5, "p": [0, 1]}])
        if "moves" not in sc:   # le joueur et les défenseurs repartent toujours de leur place (pas de pion hors champ)
            sc["moves"] = {pid: {"from": h, "to": h, "p": [0, 0.01]} for pid, h in HOME.items()}
        ep["scenes"].append(sc)
    return ep, cues


def overlay_for(D):
    ph = photos.find(D["first"], D["last"])
    big = mid = None
    if ph is not None:
        from top10.main import _fit, _fade
        big = _fade(_fit(ph, 980, 1000), 0.7); mid = _fade(_fit(ph, 640, 700), 0.62)
    rows = D["rows"]

    def ov(c, k, tl, p, t):
        a_in = min(1, tl / 0.25)
        if k == "H":
            if big is not None: blit(c, big, W / 2, 1300, alpha=a_in, scale=0.97 + 0.04 * p)
            return
        if k.startswith("A"):
            j = int(k[1:])
            n = min(len(rows), j + 1)
            E.glass(c, [90, 1060, 990, 1330], a_in, D["me"]["bg"])
            for i in range(len(rows)):
                x = W / 2 + (i - (len(rows) - 1) / 2) * 290
                on = i < n
                b = 1 if i < j else (ease_out(tl / 0.3) if i == j else 0)
                E.panel(c, [x - 130, 1085, x + 130, 1305], (255, 255, 255, 20 if not on else 34), a_in, r=26)
                if on:
                    text(c, str(rows[i][0]), "Black", 120, E.YEL if i == j else (255, 255, 255), x, 1170, alpha=b,
                         scale=0.85 + 0.15 * ease_back(min(1, tl / 0.3)) if i == j else 1)
                    text(c, rows[i][1], "Black", 36, (200, 206, 214), x, 1262, alpha=b)
            if j >= len(rows) and D.get("banner"):
                E.glass(c, [160, 1350, 920, 1430], ease_out(tl / 0.3), E.GREEN)
                text(c, D["banner"], "Black", 40, E.GREEN, W / 2, 1390, alpha=ease_out(tl / 0.3), maxw=700)
            return
        if k == "B":
            if mid is not None: blit(c, mid, W / 2, 1290, alpha=a_in)
            else:
                E.glass(c, [140, 1080, 940, 1300], a_in, D["me"]["bg"])
                text(c, D["line"], "Black", 58, (255, 255, 255), W / 2, 1190, alpha=a_in, maxw=760)
            return
        if k == "C":
            m_, a_ = D["fg"]
            E.glass(c, [190, 1070, 890, 1320], a_in, E.GREEN)
            text(c, f"{round(100 * m_ / a_)} %", "Black", 140, (255, 255, 255), W / 2, 1170, alpha=a_in,
                 scale=0.85 + 0.15 * ease_back(min(1, tl / 0.3)))
            text(c, "DE RÉUSSITE AU TIR", "Black", 40, E.GREEN, W / 2, 1275, alpha=a_in)
            return
        if k == "E":
            me, op = D["me"], D["opp"]
            E.glass(c, [110, 1070, 970, 1320], a_in, E.GREEN if D["win"] else E.RED)
            for x, tm, pts, win in ((W / 2 - 220, me, D["my_pts"], D["win"]), (W / 2 + 220, op, D["op_pts"], not D["win"])):
                text(c, str(pts), "Black", 130, E.YEL if win else (190, 190, 190), x, 1165, alpha=a_in)
                text(c, tm["name"], "Black", 38, (230, 230, 230), x, 1272, alpha=a_in, maxw=380)
            text(c, "–", "Black", 110, (255, 255, 255), W / 2, 1160, alpha=a_in)
            return
        if k == "G":
            b = ease_out(tl / 0.3)
            E.glass(c, [240, 1110, 840, 1250], b, E.YEL)
            text(c, "+ ABONNE-TOI", "Black", 64, E.YEL, W / 2, 1180, alpha=b, scale=0.9 + 0.1 * ease_back(min(1, tl / 0.4)))
    return ov
