#!/usr/bin/env python3
"""Sestaví rd/2026-12-13/00-index.md z plánu, přeložených titulků a appendixu."""
import json
import datetime as dt
from pathlib import Path

BASE = Path("rd/2026-12-13")
D = BASE / "_data"
plan = json.loads((D / "plan-clanku.json").read_text(encoding="utf-8"))
app = json.loads((D / "appendix.json").read_text(encoding="utf-8"))
data = json.loads((D / "dataset.json").read_text(encoding="utf-8"))

tit = {}
p = D / "titulky.json"
if p.exists():
    for row in json.loads(p.read_text(encoding="utf-8")):
        tit[row["id"]] = row["title"].strip()

fname = {a["id"]: f"{a['id']}_{a['slug']}.md" for a in plan}
merged = {}
for a in plan:
    for mid in a.get("dalsi_ids", []):
        merged[mid] = a["id"]

n_excluded = 12  # vyřazeno kvůli logs/recent-2026-12-13-rd.md

L = []
L.append("# AI novinky z Redditu – 13. 12. 2026")
L.append("")
L.append("## Metodika")
L.append("")
L.append(
    f"Data pochází z Redditu, který pro den 13. 12. 2026 (Europe/Prague) stáhl "
    f"`scripts/rd-collect-web.py` přímo z webu. V okně dne bylo **{len(data)} postů**, "
    f"z toho **{len(app)}** s alespoň 10 komentáři (příloha níže). "
    f"Z **{len(json.loads((D / 'candidates.json').read_text(encoding='utf-8')))}** kandidátů "
    f"sestavených podle skóre a počtu komentářů vzniklo **{len(plan)} článků**."
)
L.append("")
L.append(
    "Před výběrem jsem porovnal každého kandidáta se seznamem témat z posledních tří dnů "
    f"(`logs/recent-2026-12-13-rd.md`). **Vyřazeno bylo {n_excluded} témat**, která už vyšla "
    "nebo se překrývala se stejnou událostí, produktem či demem – bez ohledu na skóre a i když "
    "šlo o nový post. Šlo hlavně o matematické důkazy OpenAI, TensorFlow, Opus 5.6, "
    "persistent mode, 3D scény v prohlížeči, deriváty Qwen4-35B-A3B a další."
)
L.append("")
L.append(
    "Duplicitní posty ke stejnému tématu jsou sloučené do jednoho článku a uvedené v sekci "
    "„Další diskuse“; v tabulce i v příloze odkazují na společný soubor. U paywallových "
    "a obrázkových postů se externí článek nenačetl, články proto vycházejí z popisu, "
    "metadat a komentářů. Anglické originální titulky zůstávají v příloze, české jsou jen v tabulce."
)
L.append("")
L.append("## Články")
L.append("")
L.append("| # | Článek | Skóre | Komentářů |")
L.append("|---:|---|---:|---:|")
for i, a in enumerate(plan, 1):
    t = tit.get(a["id"]) or a["titulek"]
    meta = next((x for x in app if x["id"] == a["id"]), None)
    sc = meta["score"] if meta else ""
    nc = meta["num_comments"] if meta else ""
    L.append(f"| {i} | [{t}]({fname[a['id']]}) | {sc} | {nc} |")
L.append("")
L.append(f"## Příloha: všechny posty s ≥ 10 komentáři ({len(app)})")
L.append("")
L.append("| Post | Subreddit | Skóre | Komentářů | Čas | Titulek |")
L.append("|---|---|---:|---:|---|---|")
for x in sorted(app, key=lambda r: -r["score"]):
    ts = dt.datetime.fromtimestamp(x["created_utc"], dt.timezone.utc) + dt.timedelta(hours=1)
    hod = ts.strftime("%H:%M")
    target = fname.get(x["id"]) or fname.get(merged.get(x["id"], ""))
    title = x["title"].replace("|", "\\|")
    if target:
        cell = f"[{x['id']}]({target})"
    else:
        cell = x["id"]
    L.append(f"| {cell} | r/{x['subreddit']} | {x['score']} | {x['num_comments']} | {hod} | {title} |")
L.append("")
L.append(
    "Poznámka: čas je uveden v Europe/Prague. Posty bez odkazu nemají samostatný článek – "
    "buď šlo o témata vyřazená jako už publikovaná, nebo o krátké diskuse bez nové události."
)
L.append("")
(BASE / "00-index.md").write_text("\n".join(L), encoding="utf-8")
print("index:", len(L), "řádků,", len(plan), "článků,", len(app), "postů v příloze")
