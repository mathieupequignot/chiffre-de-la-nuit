"""Duel « X vs Y » en version arène : les deux joueurs (pions aux couleurs de leurs équipes) s'affrontent en un
contre un sur le terrain 3D ; à chaque manche, le gagnant attaque et marque ; tableau de score avec les avatars ;
carte vitrée avec les deux valeurs (gagnant surligné). Mêmes stats, même voix, même miniature."""
import os
from PIL import Image, ImageDraw

from chiffre.render import W, H, text, text_img, blit, panel, ease_out, ease_back
from . import engine as E

ASSETS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "top10", "assets")
HOME = {"a": [-4.5, 23], "b": [4.5, 20]}


def build(J):
    A, B = J["players"]["a"], J["players"]["b"]
    ep = {"file": J["file"], "brand": "LE DUEL", "floor_text": f"{A['name']} VS {B['name']}", "paint": list(A["color"]),
          "teams": {"A": {"code": A["name"][:3], "color": list(A["color"])}, "B": {"code": B["name"][:3], "color": list(B["color"])}},
          "players": {"a": {"team": "A", "num": "", "label": A["name"], "pos": HOME["a"]},
                      "b": {"team": "B", "num": "", "label": B["name"], "pos": HOME["b"]}},
          "scenes": []}
    ep["scenes"].append({"cue": "H", "small": f"{A['name']} VS {B['name']}", "big": J.get("hook_tag", "QUI GAGNE ?"),
                         "color": "yellow", "voice": J["hook"], "labels": False,
                         "cam": {"from": "celebrate", "to": "wide_close"},
                         "ball": [{"do": "dribble", "who": "a", "p": [0, 1]}]})
    n = len(J["rounds"])
    for i, R in enumerate(J["rounds"]):
        w = R["win"]; l = "b" if w == "a" else "a"
        kind = E.PLAN[(i + 1) % len(E.PLAN)]
        mv, ball, jumps, arms, sfx, end = E.moves_for(kind, w, tuple(HOME[w]), (l,))
        for pid in ("a", "b"):
            m = mv.setdefault(pid, {"to": HOME[pid], "p": [0, 0.01]}); m["from"] = HOME[pid]
        ep["scenes"].append({"cue": f"r{i}", "small": f"MANCHE {i + 1}/{n}", "big": R["label"], "color": "white",
                             "voice": R["voice"], "moves": mv, "ball": ball, "jumps": jumps, "arms": arms, "sfx": sfx,
                             "cam": E.track_cam((0, 21), (end[0] * 0.5, end[1] + 3), i, drop=-0.5), "glow": [w]})
    sa = sum(R["win"] == "a" for R in J["rounds"]); sb = n - sa
    winners = ["a", "b"] if sa == sb else (["a"] if sa > sb else ["b"])
    ep["scenes"].append({"cue": "E", "small": "SCORE FINAL", "big": J.get("verdict", "VERDICT"), "color": "yellow",
                         "voice": J["outro"], "cam": {"from": "wide_close", "to": "celebrate"}, "celebrate": winners,
                         "confetti": True, "flash": True, "moves": {p: {"from": HOME[p], "to": HOME[p], "p": [0, 0.01]} for p in "ab"},
                         "ball": [{"do": "hold", "who": winners[0], "h": 9.5, "p": [0, 1]}], "sfx": [["roar", 0.1], ["chord", 0.2]]})
    return ep


def _side_val(name, val, col, w, win, lost):
    im = Image.new("RGBA", (w, 230), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    fill = tuple(int(v * (0.45 if lost else 1)) for v in col)
    d.rounded_rectangle([0, 0, w - 1, 229], radius=30, fill=fill + (255,), outline=(E.YEL + (255,)) if win else None, width=10 if win else 0)
    t = text_img(val, "Black", 96, (255, 255, 255)); k = min(1, (w - 40) / t.width)
    t = t.resize((max(1, int(t.width * k)), max(1, int(t.height * k))))
    im.alpha_composite(t, (w // 2 - t.width // 2, 92 - t.height // 2))
    n_ = text_img(name + ("  ✓" if win else ""), "Black", 40, E.YEL if win else (235, 235, 235))
    im.alpha_composite(n_, (w // 2 - n_.width // 2, 175 - n_.height // 2))
    return im


def overlay_for(J):
    A, B = J["players"]["a"], J["players"]["b"]
    pa = os.path.join(ASSETS, A["photo"]) if A.get("photo") else None
    pb = os.path.join(ASSETS, B["photo"]) if B.get("photo") else None
    ca, cb = E.cutout(pa, 600, 760, 0.72), E.cutout(pb, 600, 760, 0.72)
    if ca is None or cb is None: ca = cb = None   # une seule photo : aucune (rendu homogène, comme le duel classique)
    ava, avb = E.avatar(pa, 84, tuple(A["color"])), E.avatar(pb, 84, tuple(B["color"]))
    rounds = J["rounds"]; n = len(rounds)

    def score_until(i, done):
        s = {"a": 0, "b": 0}
        for j, R in enumerate(rounds[:i + (1 if done else 0)]): s[R["win"]] += 1
        return s

    def board(c, s, y=478):
        im = Image.new("RGBA", (700, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, 699, 95], radius=26, fill=(12, 12, 16, 230))
        d.rounded_rectangle([0, 0, 260, 95], radius=26, fill=tuple(A["color"]) + (255,)); d.rectangle([200, 0, 260, 95], fill=tuple(A["color"]) + (255,))
        d.rounded_rectangle([439, 0, 699, 95], radius=26, fill=tuple(B["color"]) + (255,)); d.rectangle([439, 0, 500, 95], fill=tuple(B["color"]) + (255,))
        for txt, x, sz in [(A["name"], 150, 40), (f"{s['a']} – {s['b']}", 350, 56), (B["name"], 550, 40)]:
            t = text_img(txt, "Black", sz, (255, 255, 255)); k = min(1, 190 / t.width) if x != 350 else 1
            t = t.resize((max(1, int(t.width * k)), max(1, int(t.height * k))))
            im.alpha_composite(t, (int(x - t.width / 2), int(48 - t.height / 2)))
        blit(c, im, W / 2, y)
        if ava is not None: blit(c, ava, W / 2 - 350, y)
        if avb is not None: blit(c, avb, W / 2 + 350, y)

    def ov(c, k, tl, p, t):
        if k == "H":
            if ca is not None:
                blit(c, ca, 280, 1240, alpha=min(1, tl / 0.3), scale=1.0 + 0.04 * p)
                blit(c, cb, W - 280, 1240, alpha=min(1, max(0, tl - 0.25) / 0.3), scale=1.0 + 0.04 * p)
            board(c, {"a": 0, "b": 0})
            return
        if k == "E":
            s = score_until(n - 1, True); board(c, s)
            b = ease_out((tl - 0.4) / 0.4)
            E.glass(c, [140, 1060, 940, 1330], b, E.YEL)
            text(c, f"{s['a']} – {s['b']}", "Black", 150, (255, 255, 255), W / 2, 1160, alpha=b)
            text(c, J.get("cta", "C'EST QUI LE MEILLEUR ? 👇").replace(" 👇", ""), "Black", 50, E.YEL, W / 2, 1275, alpha=b, maxw=760)
            return
        i = int(k[1:]); R = rounds[i]
        rev = p > 0.62   # le gagnant est annoncé à la fin de la phrase
        board(c, score_until(i, rev))
        a_in = min(1, tl / 0.25)
        y0 = 1065
        E.glass(c, [90, y0 - 25, 990, y0 + 330], a_in)
        wa = _side_val(A["name"], R["a"], tuple(A["color"]), 400, rev and R["win"] == "a", rev and R["win"] == "b")
        wb = _side_val(B["name"], R["b"], tuple(B["color"]), 400, rev and R["win"] == "b", rev and R["win"] == "a")
        pop_ = lambda w: 1.0 + (0.06 * ease_back(min(1, (p - 0.62) * 6)) if (rev and R["win"] == w) else 0)
        blit(c, wa, W / 2 - 215, y0 + 125, alpha=a_in, scale=pop_("a"))
        blit(c, wb, W / 2 + 215, y0 + 125, alpha=a_in, scale=pop_("b"))
        note = R.get("note") or R.get("unit")
        if note: text(c, note, "Black", 34, (200, 206, 214), W / 2, y0 + 285, alpha=a_in, maxw=860)
    return ov
