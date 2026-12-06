"""Moteur commun des formats « arène » : chaque format (5 trucs fous, duel, chiffre de la nuit…) est traduit en
scènes pour le moteur 3D de « L'action qui a tout changé » (terrain, tribunes, pions, caméra qui bouge, titres en
deux lignes), avec par-dessus une carte d'information propre au format (fonction `overlay`).

Le contenu (faits, stats, voix, légendes) ne change pas : seul le visuel change. Mode d'emploi : arena/README.md."""
import math, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw

from chiffre import tts
from chiffre.render import W, H, FPS, WHITE, text, text_img, blit, panel, ease_out, ease_back
from action import main as A
from top10.main import outlined, chunks, words_from_last

YEL, RED, GREEN = A.YEL, A.RED, A.GREEN
GLASS = (10, 12, 18, 205)


# ---------------------------------------------------------------- caméras et chorégraphies
# plans qui tournent d'une scène à l'autre (le décor change à chaque relance, sans rien inventer sur le jeu)
CAM_CYCLE = [
    {"from": "wide", "to": "wide_close"},
    {"from": "wing_right", "to": "top_right"},
    {"from": "high_left", "to": "top_key"},
    {"from": "corner_left", "to": "wing_left"},
    {"from": "side_right", "to": "rim"},
    {"from": "top_left", "to": "paint"},
]


def moves_for(kind, who, start, defenders=()):
    """Petite action générique du joueur `who` (pas une reconstitution : de l'animation de décor).
    Renvoie (moves, ball, jumps, arms, sfx, end_pos)."""
    sx, sy = start
    if kind == "drive":        # dribble vers le cercle puis lay-up réussi
        end = (2.5, 8.0)
        mv = {who: {"to": list(end), "p": [0.05, 0.55]}}
        for i, d in enumerate(defenders):
            mv[d] = {"to": [end[0] - 2 - 2 * i, end[1] + 1.5 + i], "p": [0.1, 0.6]}
        ball = [{"do": "dribble", "who": who, "p": [0, 0.55]}, {"do": "shot", "who": who, "p": [0.55, 0.8], "apex": 4},
                {"do": "through", "p": [0.8, 1.0]}]
        return mv, ball, {who: [0.5, 0.8, 2.6]}, {who: [0.5, 0.8]}, [["swish", 0.78]], end
    if kind == "three":        # recule derrière l'arc, tir à 3 points
        end = (-17.0, 18.0) if sx < 0 else (17.0, 18.0)
        mv = {who: {"to": list(end), "p": [0.0, 0.4]}}
        for i, d in enumerate(defenders):
            mv[d] = {"to": [end[0] * 0.8 + 2 * i, end[1] - 3 + i], "p": [0.15, 0.55]}
        ball = [{"do": "dribble", "who": who, "p": [0, 0.42]}, {"do": "shot", "who": who, "p": [0.45, 0.85], "apex": 11},
                {"do": "through", "p": [0.85, 1.0]}]
        return mv, ball, {who: [0.42, 0.62, 1.8]}, {who: [0.42, 0.66]}, [["swish", 0.84]], end
    if kind == "dunk":         # accélération et dunk
        end = (0.6, 6.4)
        mv = {who: {"to": list(end), "p": [0.0, 0.5]}}
        ball = [{"do": "dribble", "who": who, "p": [0, 0.45]}, {"do": "hold", "who": who, "h": 10.5, "p": [0.45, 0.62]},
                {"do": "through", "p": [0.62, 0.9]}]
        return mv, ball, {who: [0.4, 0.75, 3.6]}, {who: [0.42, 0.7]}, [["clang", 0.6]], end
    if kind == "cross":        # changements de main sur place (crossover)
        end = (sx + (3 if sx < 6 else -3), sy - 1)
        mv = {who: {"to": list(end), "p": [0.3, 0.7]}}
        for i, d in enumerate(defenders):
            mv[d] = {"to": [sx - 2 + 3 * i, sy - 4], "p": [0.35, 0.8]}
        return mv, [{"do": "dribble", "who": who, "p": [0, 1]}], {}, {}, [], end
    if kind == "celebrate":
        return {}, [{"do": "hold", "who": who, "h": 9.5, "p": [0, 1]}], {}, {}, [["roar", 0.3]], (sx, sy)
    # "hold" : il garde le ballon, attaque arrêtée
    return {}, [{"do": "dribble", "who": who, "p": [0, 1]}], {}, {}, [], (sx, sy)


PLAN = ["cross", "three", "drive", "dunk", "three", "drive"]

# caméra qui suit le joueur : (décalage x, décalage y vers la caméra, hauteur, focale) ; la cible est sous le joueur
# pour qu'il apparaisse dans le haut de l'image, au-dessus de la carte d'information
OFFSETS = [(0, 30, 20, 1250), (20, 24, 18, 1200), (-20, 24, 18, 1200), (8, 36, 30, 1150), (-10, 32, 14, 1300)]


def track_cam(start, end, i, drop=-3.0, zoom=1.3):
    ox, oy, oz, f = OFFSETS[i % len(OFFSETS)]
    o2 = OFFSETS[(i + 1) % len(OFFSETS)]
    a = [[start[0] + ox, start[1] + oy, oz], [start[0] * 0.8, start[1] - 2, drop], f * zoom]
    b = [[end[0] + o2[0] * 0.8, end[1] + o2[1] * 0.85, o2[2]], [end[0] * 0.8, end[1] - 2, drop], o2[3] * zoom]
    return {"from": a, "to": b}


# ---------------------------------------------------------------- cartes d'information
def glass(c, box, alpha=1.0, accent=None, r=34):
    panel(c, box, GLASS, alpha, r=r)
    if accent:
        x0, y0, x1, y1 = box
        panel(c, [x0, y0, x0 + 14, y1], accent + (255,), alpha, r=7)


def scaled_card(c, draw, cy_src=900, crop=(470, 1440), scale=0.8, cy_dst=1190, alpha=1.0, accent=None, pad=26):
    """Dessine une carte « plein écran » (fonction draw(layer, cy)) sur un calque, la recadre et la réduit,
    puis la pose sur un panneau vitré entre le terrain et les sous-titres."""
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw(lay, cy_src)
    bb = lay.getbbox()
    if not bb: return
    y0, y1 = max(crop[0], bb[1] - 10), min(crop[1], bb[3] + 10)
    x0, x1 = max(0, bb[0] - 10), min(W, bb[2] + 10)
    if y1 <= y0 or x1 <= x0: return
    part = lay.crop((x0, y0, x1, y1))
    k = min(scale, 980 / part.width, 470 / part.height)
    part = part.resize((max(1, int(part.width * k)), max(1, int(part.height * k))), Image.LANCZOS)
    bw, bh = max(part.width + 2 * pad, 560), part.height + 2 * pad
    box = [W / 2 - bw / 2, cy_dst - bh / 2, W / 2 + bw / 2, cy_dst + bh / 2]
    glass(c, box, alpha, accent)
    if alpha < 1: part.putalpha(part.getchannel("A").point(lambda v: int(v * alpha)))
    c.alpha_composite(part, (int(W / 2 - part.width / 2), int(cy_dst - part.height / 2)))


def pill(txt, size, bg, fg=(20, 20, 24), padx=None):
    t = text_img(txt, "Black", size, fg); padx = padx or size // 2
    im = Image.new("RGBA", (t.width + 2 * padx, t.height + size // 2), (0, 0, 0, 0))
    ImageDraw.Draw(im).rounded_rectangle([0, 0, im.width - 1, im.height - 1], radius=size // 2.6, fill=tuple(bg) + (255,))
    im.alpha_composite(t, (padx, size // 4)); return im


def cutout(path, maxw, maxh, fade=0.7):
    """Photo détourée fournie par Mathieu (top10/assets), fondue en bas."""
    if not path or not os.path.exists(path): return None
    from top10.main import _fit, _fade
    ph = Image.open(path).convert("RGBA")
    return _fade(_fit(ph, maxw, maxh), fade)


def avatar(path, size=112, ring=YEL, scale=1.0):
    if not path or not os.path.exists(path): return None
    from top10.main import head_box
    ph = Image.open(path).convert("RGBA")
    face = ph.crop(head_box(ph, scale)).resize((size, size), Image.LANCZOS)
    av = Image.new("RGBA", (size + 12, size + 12), (0, 0, 0, 0)); d = ImageDraw.Draw(av)
    d.ellipse([0, 0, size + 11, size + 11], fill=tuple(ring) + (255,))
    bg = Image.new("RGBA", (size, size), (30, 30, 40, 255)); bg.alpha_composite(face)
    m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).ellipse([0, 0, size - 1, size - 1], fill=255)
    av.paste(bg, (6, 6), m); return av


# ---------------------------------------------------------------- rendu complet
def render(ep, out_dir, stem, overlay=None, frames=None):
    """ep : épisode au format du moteur « action » (dict). Renvoie (mp4, durée) ; `frames` = liste de
    (cue, fraction) → images de test seulement (pas de vidéo)."""
    os.makedirs(out_dir, exist_ok=True)
    A.load(ep); A.build(); A.OVERLAY = overlay
    segs = [(s["cue"], s["voice"]) for s in ep["scenes"]]
    vw = os.path.join(out_dir, f"voix_{stem}.wav")
    cues, total = tts.synth(segs, vw)
    words = words_from_last()
    if words:
        idx, fixed = 0, []
        for k, txt in segs:
            n = len([w for w in re.findall(r"\[[^\]]*\]|\S+", txt) if not w.startswith("[")])
            if idx + n > len(words): fixed = []; break
            fixed.append((k, words[idx][1], words[idx + n - 1][2])); idx += n
        if fixed: cues = fixed
    T = A.TL(cues, total)
    if not words:
        for k, s, e in cues:
            txt = re.sub(r"\[[^\]]*\]", "", dict(segs)[k]).split()
            for i, w_ in enumerate(txt): words.append((w_, s + (e - s) * i / len(txt), s + (e - s) * (i + 1) / len(txt)))
    merged = []
    for w_ in words:
        if merged and re.fullmatch(r"[!?:;…»]+", w_[0]): merged[-1] = (merged[-1][0] + " " + w_[0], merged[-1][1], w_[2])
        else: merged.append(w_)
    groups = chunks(merged)
    if frames:
        outs = []
        for k, f in frames:
            s_, e_ = T.span[k]; t = s_ + (e_ - s_) * f
            fn = os.path.join(out_dir, f"f_{stem}_{k}_{f}.jpg"); A.frame(t, T, groups).save(fn, quality=85); outs.append(fn)
        print("durée", round(T.total, 1)); return outs, T.total
    silent = os.path.join(out_dir, f"{stem}_silent.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
    for i in range(int(T.total * FPS)):
        p.stdin.write(A.frame(i / FPS, T, groups).tobytes())
    p.stdin.close(); p.wait()
    aud = os.path.join(out_dir, f"{stem}_audio.wav"); A.mix(vw, T, aud)
    final = os.path.join(out_dir, stem + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", aud, "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-shortest", "-movflags", "+faststart", final], check=True)
    for f in (silent, aud, vw, vw.replace(".wav", ".mp3")):
        if os.path.exists(f): os.remove(f)
    A.OVERLAY = None
    print("Vidéo :", final, f"{T.total:.1f}s")
    return final, T.total
