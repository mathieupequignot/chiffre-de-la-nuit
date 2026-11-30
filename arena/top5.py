"""« 5 trucs fous sur… » en version arène : le joueur (pion aux couleurs de son équipe, nom en étiquette) joue sur le
terrain 3D pendant le décompte ; chaque fait garde son visuel (grand nombre, barres, versus, liste, emoji) sur une
carte vitrée ; photo détourée de Mathieu en ouverture et en fin. Même voix, mêmes textes, même miniature."""
import os
from PIL import Image

from chiffre.render import W, H, text, blit, ease_out, ease_back
from top10 import main as T10
from . import engine as E

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "top10", "assets")


def build(J):
    """J : épisode JSON des « 5 trucs » → épisode du moteur arène."""
    key = os.path.splitext(J.get("photo", ""))[0]
    color = tuple(J.get("color") or T10.TEAM.get(key) or (40, 90, 200))
    name = J["title"][1].replace("SUR ", "", 1).strip()
    facts = J["facts"]; n = len(facts)
    ep = {"file": J["file"], "brand": "5 TRUCS FOUS", "floor_text": f"5 TRUCS FOUS SUR {name}", "paint": list(color),
          "teams": {"A": {"code": name[:3], "color": list(color)}, "B": {"code": "DEF", "color": [70, 74, 84], "num": [200, 200, 200]}},
          "players": {"P": {"team": "A", "num": str(J.get("num", "")), "label": name, "pos": [0, 30]},
                      "d1": {"team": "B", "num": "", "pos": [-3, 24]}, "d2": {"team": "B", "num": "", "pos": [5, 21]}},
          "scenes": []}
    pos = (0.0, 30.0)
    # accroche : photo + titre, le joueur arrive en dribblant
    ep["scenes"].append({"cue": "H", "small": J["title"][0], "big": J["title"][1], "color": "yellow", "voice": J["hook"],
                         "cam": {"from": "celebrate", "to": "wide_close"}, "labels": False,
                         "moves": {"P": {"to": [0, 26], "p": [0, 0.9]}}, "ball": [{"do": "dribble", "who": "P", "p": [0, 1]}]})
    HOME = {"P": [0, 24], "d1": [-3, 19], "d2": [4, 17]}   # chaque fait repart du haut de la raquette
    for i, f in enumerate(facts):
        num = n - i
        kind = "celebrate" if num == 1 else E.PLAN[i % len(E.PLAN)]
        mv, ball, jumps, arms, sfx, end = E.moves_for(kind, "P", tuple(HOME["P"]), ("d1", "d2"))
        for pid, home in HOME.items():
            m = mv.setdefault(pid, {"to": home, "p": [0, 0.01]})
            m["from"] = home
        sc = {"cue": f"f{i}", "small": J["header"], "big": f"N°{num}", "color": "red" if num == 1 else "yellow",
              "voice": f["voice"], "cam": E.track_cam(HOME["P"], end if kind not in ("drive", "dunk") else (end[0], end[1] + 6), i), "moves": mv, "ball": ball,
              "jumps": jumps, "arms": arms, "sfx": sfx, "glow": ["P"], "focus": ["P"]}
        if num == 1:
            sc.update(celebrate=["P"], confetti=True, flash=True, cam={"from": "wide_close", "to": "celebrate"})
        ep["scenes"].append(sc)
    ep["scenes"].append({"cue": "E", "small": (J.get("end") or ["LEQUEL T'A LE PLUS", "SURPRIS ?"])[0],
                         "big": (J.get("end") or ["", "SURPRIS ?"])[1], "color": "yellow", "voice": J["outro"],
                         "cam": {"from": "celebrate", "to": "wide"}, "celebrate": ["P"], "labels": False,
                         "ball": [{"do": "hold", "who": "P", "h": 9.5, "p": [0, 1]}], "sfx": [["chord", 0.0]],
                         "moves": {pid: {"from": h, "to": h, "p": [0, 0.01]} for pid, h in HOME.items()}})
    return ep, color


def overlay_for(J, color):
    VIS = {f"f{i}": f["visual"] for i, f in enumerate(J["facts"])}
    path = os.path.join(ASSETS, J["photo"]) if J.get("photo") else None
    big = E.cutout(path, 1000, 1050, 0.7)
    mid = E.cutout(path, 760, 820, 0.62)
    av = E.avatar(path, 96, E.YEL, float(J.get("avatar_scale", 1.0)))
    n = len(J["facts"])

    def ov(c, k, tl, p, t):
        if k == "H":
            if big is not None:
                blit(c, big, W / 2, 1290, alpha=min(1, tl / 0.35), scale=0.96 + 0.05 * p)
            return
        if k == "E":
            if mid is not None:
                blit(c, mid, W / 2, 1330, alpha=min(1, tl / 0.4))
            b = ease_out((tl - 1.6) / 0.5)
            E.glass(c, [170, 470, 910, 570], b, color)
            text(c, "TU CHOISIS LE PROCHAIN JOUEUR", "Black", 44, E.YEL, W / 2, 520, alpha=b, maxw=680)
            return
        V = VIS.get(k)
        if V is None: return
        i = int(k[1:]); num = n - i
        # pastilles de progression sous le titre
        for j in range(n):
            done = j < i or (j == i)
            x = W / 2 + (j - (n - 1) / 2) * 46
            E.panel(c, [x - 15, 430, x + 15, 446], (E.YEL if done else (255, 255, 255)) + ((255,) if done else (70,)), 1, r=8)
        if av is not None:
            blit(c, av, 96, 438)
        d = max(0.5, tl / max(p, 1e-3)) if p > 0 else 5.0
        sp = max(1.0, 6.0 / d)   # fait court : animations accélérées (comme la version classique)
        E.scaled_card(c, lambda lay, cy: T10.generic(lay, V, tl * sp, cy), alpha=min(1, tl / 0.25),
                      accent=E.RED if num == 1 else color)
    return ov
