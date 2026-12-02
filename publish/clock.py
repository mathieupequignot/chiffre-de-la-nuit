"""Horloge de secours (lancée toutes les 5 min par le relais publish/wait_next.py) : depuis le 1er déc. 2026 les crons
GitHub ne partent presque plus. À chaque créneau (heure de Paris), si aucun passage du workflow n'a démarré depuis
l'heure du créneau, on le lance comme le ferait le cron (input auto). Les workflows ignorent eux-mêmes ce qui est déjà fait
(chiffre déjà en file, exercice du jour déjà programmé), donc un cron GitHub qui partirait quand même ne fait pas doublon."""
import datetime as dt, json, os, subprocess
from zoneinfo import ZoneInfo

PARIS = ZoneInfo("Europe/Paris")
REPO = os.environ.get("GITHUB_REPOSITORY", "mathieupequignot/chiffre-de-la-nuit")
WINDOW = dt.timedelta(hours=2)       # créneau rattrapable pendant 2 h
SLOTS = [  # (workflow, heure de Paris, inputs) — mêmes heures que les crons (hiver)
    ("chiffre.yml", "06:47", {"auto": "early"}),
    ("chiffre.yml", "07:30", {"auto": "normal"}),
    ("chiffre.yml", "08:10", {"auto": "normal"}),
    ("drill.yml", "10:17", {"auto": "1"}),
]


def gh(*a):
    return subprocess.run(["gh", "api", *a], capture_output=True, text=True, timeout=60)


def main():
    now = dt.datetime.now(PARIS)
    for wf, hm, inputs in SLOTS:
        h, m = map(int, hm.split(":"))
        slot = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if not (slot <= now < slot + WINDOW):
            continue
        since = slot.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        r = gh(f"repos/{REPO}/actions/workflows/{wf}/runs?created=>={since}&per_page=1")
        if r.returncode != 0:
            print(f"horloge : {wf} illisible ({r.stderr.strip()[:200]})"); continue
        if json.loads(r.stdout).get("total_count", 0):
            continue
        args = ["-X", "POST", f"repos/{REPO}/actions/workflows/{wf}/dispatches", "-f", "ref=main"]
        for k, v in inputs.items():
            args += ["-f", f"inputs[{k}]={v}"]
        d = gh(*args)
        print(f"horloge : {wf} (créneau {hm}) lancé" if d.returncode == 0 else f"horloge : {wf} non lancé ({d.stderr.strip()[:200]})")


if __name__ == "__main__":
    main()
