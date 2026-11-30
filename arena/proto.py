"""Prototypes « arène » (rien n'est publié) : python -m arena.proto --top5 <json> --duel <json> --date AAAA-MM-JJ --out docs/proto"""
import argparse, datetime as dt, json, os, shutil


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--top5"); ap.add_argument("--duel"); ap.add_argument("--date"); ap.add_argument("--out", default="docs/proto")
    a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
    from . import engine as E
    if a.top5:
        from . import top5
        J = json.load(open(a.top5, encoding="utf-8")); ep, col = top5.build(J)
        E.render(ep, a.out, "arena_" + J["file"], top5.overlay_for(J, col))
    if a.duel:
        from . import duel
        J = json.load(open(a.duel, encoding="utf-8"))
        E.render(duel.build(J), a.out, "arena_" + J["file"], duel.overlay_for(J))
    if a.date:
        from chiffre import data, pick
        from . import chiffre as C
        day = dt.date.fromisoformat(a.date)
        games = data.fetch_night(day)
        D, segs, cap = pick.build(games, day)
        ep, _ = C.build(D, segs)
        E.render(ep, a.out, f"arena_chiffre_{day}", C.overlay_for(D))
        open(os.path.join(a.out, f"arena_chiffre_{day}.txt"), "w", encoding="utf-8").write(json.dumps(cap, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
