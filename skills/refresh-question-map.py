#!/usr/bin/env python3
"""Rewrite montis-coaching/references/question_map/ from the Montis question map in the Help database.

The map is 21 published pages of D1 montis_help (table help_pages): questions_map_<topic> for each of the
20 topics, and questions_map_how, the page every topic shares. Each page's body_md is written exactly as
stored to question_map/<topic>.md (questions_map_how -> how.md). Read only: one SELECT, run with wrangler
from the staging worker folder (its wrangler.toml binds montis_help). Stops, writing nothing, if a page is
missing, not published or empty. Prints which files changed.

Release steps: run `py -3 -I -X utf8 refresh-question-map.py` from this folder, then bump the coaching
skill's version and run build-zips.py.
"""
import json, os, re, shutil, subprocess

TOPICS = [
    "coaching_durability", "coaching_repeatability", "coaching_neural_density", "coaching_training_load",
    "coaching_fatigue_balance", "coaching_progression", "coaching_system_balance", "coaching_adaptation_stability",
    "next_activity_analysis", "next_training_load", "next_physiology", "next_performance_intelligence",
    "next_adaptation", "next_nutrition", "next_planning", "next_events_performance", "next_forecasting",
    "next_optimization", "next_system_explanations", "next_data_exploration", "how",
]
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "montis-coaching", "references", "question_map")
WORKER_DIR = os.path.join(HERE, "..", "..", "cloudflare-intervalsicugptcoach-staging")

ids = [f"questions_map_{t}" for t in TOPICS]
sql = ("SELECT id, body_md FROM help_pages WHERE status = 'published' AND id IN ("
       + ", ".join(f"'{i}'" for i in ids) + ")")
npx = shutil.which("npx")
if not npx:
    raise SystemExit("npx not found")
if not os.path.isfile(os.path.join(WORKER_DIR, "wrangler.toml")):
    raise SystemExit(f"{WORKER_DIR}: staging worker folder (with wrangler.toml) not found")
run = subprocess.run([npx, "wrangler", "d1", "execute", "montis_help", "--remote", "--json", "--command", sql],
                     cwd=WORKER_DIR, capture_output=True, text=True, encoding="utf-8")
if run.returncode != 0:
    raise SystemExit(f"wrangler failed ({run.returncode}):\n{run.stderr}{run.stdout}")
try:
    # The JSON starts at the first line that is "[" (wrangler may print a warning before it)
    rows = json.loads(run.stdout[re.search(r"^\[", run.stdout, re.M).start():])[0]["results"]
except (AttributeError, ValueError, KeyError, IndexError) as err:
    raise SystemExit(f"wrangler answer not understood ({err}):\n{run.stdout}")

bodies = {r["id"]: r.get("body_md") for r in rows}
bad = [i for i in ids if not str(bodies.get(i) or "").strip()]
if bad:
    raise SystemExit("missing, not published or empty, nothing written: " + ", ".join(bad))

os.makedirs(OUT, exist_ok=True)
changed = []
for topic, page_id in zip(TOPICS, ids):
    path = os.path.join(OUT, f"{topic}.md")
    body = bodies[page_id]
    old = open(path, encoding="utf-8", newline="").read() if os.path.exists(path) else None
    if old != body:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(body)
        changed.append(f"{'changed' if old is not None else 'added'}: question_map/{topic}.md")
print("\n".join(changed) if changed else "no file changed")
print(f"{len(ids)} pages read")
