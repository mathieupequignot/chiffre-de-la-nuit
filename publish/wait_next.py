"""Relais de publication (depuis le 2 déc. 2026 : les crons GitHub ne partent presque plus depuis le 1er déc.).

Chaque passage de « Publication auto » surveille ensuite la file (publish/queue.json sur main) pendant ~3 h 40 :
dès qu'une vidéo arrive à son heure (ou qu'une vidéo est ajoutée pour tout de suite), il écrit WAITED=1 et l'étape
suivante la publie ; le workflow se relance ensuite lui-même (dernière étape de publish.yml) → plus besoin des crons.
Toutes les 5 min il lance aussi, à leur heure, les fabrications programmées (publish/clock.py : chiffre, exercice)."""
import datetime as dt, json, os, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMIT = dt.timedelta(minutes=220)          # le job a 330 min de délai : large marge pour publier ensuite
RETRY = dt.timedelta(minutes=30)           # vidéo restée en attente au passage précédent : on la retente au bout de 30 min
DONE = ("ok", "annulé", "échec", "trop tard", "manuel")


def queue():
    try:
        subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=ROOT, check=True, timeout=60)
        return json.loads(subprocess.run(["git", "show", "origin/main:publish/queue.json"], cwd=ROOT, check=True,
                                         capture_output=True, text=True, timeout=30).stdout)
    except Exception as e:
        print("lecture de la file impossible :", e); sys.stdout.flush()
        return None


def due(q, now):
    """Clés des vidéos dont l'heure est passée (moins de 20 h) et qui ont encore un réseau à publier."""
    out = set()
    for e in q:
        at = dt.datetime.fromisoformat(e["at"])
        if at > now or now - at > dt.timedelta(hours=20):
            continue
        st, pl = e.get("status", {}), e.get("platforms")
        nets = [k for k in ("instagram", "youtube", "facebook") if not pl or k in pl]
        if any(st.get(k) not in DONE for k in nets) or ((not pl or "tiktok" in pl) and "tiktok" not in st):
            out.add(e["key"])
    return out


def main():
    start = now = dt.datetime.now(dt.timezone.utc)
    q = queue() or []
    tried = due(q, now)       # déjà tentées par l'étape « Publier ce qui est prêt » de ce passage
    if tried:
        print("Encore en attente après ce passage (retentées dans 30 min) :", ", ".join(sorted(tried)))
    last_clock = None
    while now - start < LIMIT:
        if last_clock is None or now - last_clock >= dt.timedelta(minutes=5):
            last_clock = now
            try:
                subprocess.run([sys.executable, os.path.join(ROOT, "publish", "clock.py")], cwd=ROOT, timeout=120)
            except Exception as e:
                print("horloge :", e)
        q = queue()
        if q is not None:
            ready = due(q, now) - (tried if now - start < RETRY else set())
            if ready:
                print(f"{now.isoformat()} : à publier maintenant → {', '.join(sorted(ready))}")
                open(os.environ.get("GITHUB_ENV", os.devnull), "a").write("WAITED=1\n")
                return
        sys.stdout.flush()
        time.sleep(60)
        now = dt.datetime.now(dt.timezone.utc)
    print("Rien à publier pendant ce passage : relais suivant.")


if __name__ == "__main__":
    main()
