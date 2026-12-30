#!/usr/bin/env python3
"""Vygeneruje příspěvek na LinkedIn z publikovaných denních přehledů.

Styl je pevná šablona (opakovatelná): úvodní věta z nabídky
`scripts/linkedin-uvody.json`, pak témata s prefixem zdroje (`RD:` / `HN:`) a
nakonec odkazy na Docs MD. Výchozí úvodní věta se vybírá deterministicky podle
data (každý den jiná), lze ji přebít přes `--uvod N` (1–8).

Témata se vybírají jako **nejlepší podle skóre** (z tabulky v `00-index.md`),
střídavě mezi zdroji. Ve sloučeném denním přehledu (`--den`) se do příspěvku
dávají **všechna témata dne** (žádný strop), aby v postu byly všechny titulky
článků. Odkazy bere z `logs/publish.json`. Bez argumentů použije
poslední publikovaný den pro každý zdroj; lze předat i konkrétní složky.

Příspěvek vypíše na stdout a zároveň uloží do `logs/linkedin.txt` (poslední
vygenerovaný), aby ho orchestrující agent mohl vložit do chatu.

Použití:
    python3 scripts/build-linkedin.py
    python3 scripts/build-linkedin.py --den 2026-10-26
    python3 scripts/build-linkedin.py --den 2026-10-26 --uvod 3
    python3 scripts/build-linkedin.py --den 2026-10-26 --uvody
    python3 scripts/build-linkedin.py rd/2026-10-02 hn/2026-10-04

`--den` bere sloučený denní přehled (`dny/<datum>/prehled.md` a `temata.json`)
a dá do příspěvku **jeden odkaz** na celý den; stejná témata z Redditu a HN
jsou v něm už sloučená.
"""

import datetime
import importlib.util
import json
import re
import sys
from pathlib import Path

_spec = importlib.util.spec_from_file_location(
    "build_prehled", Path(__file__).resolve().parent / "build-prehled.py"
)
build_prehled = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(build_prehled)

# Sloučený den se od 15. 11. 2026 publikuje na vlastní web (GitHub Pages),
# takže odkaz na `dny/<datum>` je trvalý a nebere se z logs/publish.json.
_site_spec = importlib.util.spec_from_file_location(
    "build_site", Path(__file__).resolve().parent / "build-site.py"
)
build_site = importlib.util.module_from_spec(_site_spec)
_site_spec.loader.exec_module(build_site)

PROJECT = Path(__file__).resolve().parent.parent
LOG = PROJECT / "logs" / "publish.json"
# Poslední vygenerovaný příspěvek (orchestrující agent ho odsud vloží do chatu).
OUT = PROJECT / "logs" / "linkedin.txt"
# Příspěvek obsahuje všechna témata dne (žádný strop).
SOURCE_NAMES = {"rd": "Reddit", "hn": "Hacker News"}
SOURCE_ABBR = {"rd": "RD", "hn": "HN"}
# Buňka tabulky s titulkem má dvě podoby:
#   1) markdown odkaz `[titulek](soubor.md)` (starší indexy; u sloučených postů
#      navíc ` <br>(sloučeno: ID)`),
#   2) prostý text (novější indexy), kde hranaté závorky patří k titulku
#      (`[Smutné] …`, `[AKTUALIZACE] …`) a odkaz na soubor je v samostatném sloupci.
# U podoby 2 se úvodní `[` nesmí odstranit – je součástí titulku. Proto titulní
# buňku bereme jako odkaz jen tehdy, když jí skutečně je (celá sedí na `[…] (….md)`).
LINK_CELL_RE = re.compile(r"^\[(?P<label>.*?)\]\((?P<target>[^()]*\.md)\)(?P<rest>.*)$", re.DOTALL)
MERGED_NOTE_RE = re.compile(r"\s*<br>\s*\(sloučeno:[^)]*\)")


def cell_title(cell):
    """Vytáhne čistý titulek z buňky tabulky (bez odkazu a poznámky o sloučení)."""
    cell = MERGED_NOTE_RE.sub("", cell).strip()
    m = LINK_CELL_RE.match(cell)
    if m:
        return (m.group("label") + m.group("rest")).strip()
    # Není to odkaz – buňka je holý titulek, případné závorky v něm necháme.
    return cell.strip()

UVODY_FILE = Path(__file__).resolve().parent / "linkedin-uvody.json"
SOURCE_INTRO = {"rd": "Redditu", "hn": "Hacker News"}


def load_uvody():
    """Načte seznam úvodních vět (šablon s `{sources}`) z JSONu."""
    try:
        data = json.loads(UVODY_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise SystemExit(f"nepodařilo se načíst {UVODY_FILE.name}: {exc}")
    if not isinstance(data, list) or not data or not all(isinstance(x, str) for x in data):
        raise SystemExit(f"{UVODY_FILE.name} musí být neprázdný seznam řetězců")
    return data


def load_published():
    try:
        return json.loads(LOG.read_text(encoding="utf-8"))
    except (FileNotFoundError, ValueError):
        return []


def latest_days():
    """Poslední publikovaný den pro každý zdroj (rd, hn)."""
    latest = {}
    for rec in load_published():
        if rec.get("service") == "docs-md":
            latest[rec.get("day", "").split("/", 1)[0]] = rec.get("day")
    return [latest[s] for s in ("rd", "hn") if s in latest]


def url_for(day):
    if day.startswith("dny/"):
        date = day.split("/", 1)[1]
        # odkaz dávej jen když je den opravdu vygenerovaný do docs/
        if (PROJECT / "dny" / date / "prehled.md").is_file():
            return build_site.site_url(date)
        return None
    for rec in reversed(load_published()):
        if rec.get("service") == "docs-md" and rec.get("day") == day:
            return rec.get("url")
    return None


def pretty_date(day):
    _, date = day.split("/", 1)
    year, month, daynum = date.split("-")
    return f"{int(daynum)}. {int(month)}. {year}"


def scored_articles(day):
    """Články z tabulky v indexu jako (skóre, titulek), seřazené od nejvyššího."""
    text = (PROJECT / day / "00-index.md").read_text(encoding="utf-8")
    header, rows, in_table = None, [], False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("## "):
            in_table = stripped.lower().startswith("## články")
            header = None
            continue
        if not in_table or not stripped.startswith("|"):
            continue
        cells = [c.strip() for c in stripped.strip("|").split("|")]
        if header is None:
            header = cells
            continue
        if all(set(c) <= set("-: ") for c in cells):
            continue
        # Sloupec s titulkem: Reddit píše „Titulek“, HN někdy „Článek“ — ber obojí.
        title_i = next(
            (
                i
                for i, c in enumerate(header)
                if "titulek" in c.lower() or "článek" in c.lower() or "clanek" in c.lower()
            ),
            None,
        )
        score_i = next(
            (i for i, c in enumerate(header) if "skóre" in c.lower() or "body" in c.lower()),
            None,
        )
        if title_i is None or score_i is None or max(title_i, score_i) >= len(cells):
            continue
        title = cell_title(cells[title_i])
        score = re.search(r"\d+", cells[score_i])
        if title and score:
            rows.append((int(score.group()), title))
    rows.sort(key=lambda r: -r[0])
    return rows


def highlights(days):
    """Témata podle skóre, střídavě mezi zdroji (všechna, bez stropu)."""
    per_day = []
    for day in days:
        abbr = SOURCE_ABBR.get(day.split("/", 1)[0], day.split("/", 1)[0].upper())
        per_day.append([(abbr, title) for _, title in scored_articles(day)])
    out, i = [], 0
    while any(i < len(t) for t in per_day):
        for t in per_day:
            if i < len(t):
                out.append(t[i])
        i += 1
    return out


def sources_label(days):
    """Genitivní podoba zdrojů pro šablonu `{sources}`."""
    sources = [s for s in ("rd", "hn") if any(d.startswith(s + "/") for d in days)]
    return " a ".join(SOURCE_INTRO.get(s, s) for s in sources) or "Redditu a Hacker News"


def pick_uvod_index(days, variant=None):
    """Index úvodu (0-based). Bez `variant` deterministicky podle datumu."""
    uvody = load_uvody()
    if variant is not None:
        if not 1 <= variant <= len(uvody):
            raise SystemExit(f"--uvod musí být 1–{len(uvody)}")
        return variant - 1
    for day in days:
        date = day.rsplit("/", 1)[-1]
        try:
            return datetime.date.fromisoformat(date).toordinal() % len(uvody)
        except ValueError:
            continue
    return 0


def intro(days, variant=None):
    """Úvodní věta podle zdrojů a vybrané varianty (1-based `variant`)."""
    uvody = load_uvody()
    idx = pick_uvod_index(days, variant)
    return uvody[idx].format(sources=sources_label(days))


def list_uvody(days):
    """Vypíše očíslovanou nabídku úvodních vět (s výchozí volbou)."""
    uvody = load_uvody()
    idx = pick_uvod_index(days)
    sources = sources_label(days)
    for i, template in enumerate(uvody, 1):
        mark = "  (výchozí)" if i - 1 == idx else ""
        print(f"{i}. {template.format(sources=sources)}{mark}")


def build(days, variant=None):
    lines = [intro(days, variant)]
    lines += [f"• {abbr}: {title}" for abbr, title in highlights(days)]
    lines += ["", "Celé přehledy:"]
    for day in days:
        source = SOURCE_NAMES.get(day.split("/", 1)[0], day)
        count = len(scored_articles(day))
        url = url_for(day) or "(nepublikováno)"
        lines.append(f"{source}, {pretty_date(day)} – {count} článků: {url}")
    return "\n".join(lines)


def den_data(date):
    """Sloučená témata dne z `dny/<date>/temata.json` (pokud existují)."""
    path = PROJECT / "dny" / date / "temata.json"
    if not path.is_file():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (ValueError, OSError):
        return None


def build_den(date, variant=None):
    """Jeden příspěvek na den: témata ze sloučeného přehledu a jeden odkaz."""
    days = [
        d
        for d in (f"rd/{date}", f"hn/{date}")
        if (PROJECT / d / "00-index.md").is_file()
    ]
    if not days:
        raise SystemExit(f"pro {date} chybí rd/ i hn/")
    data = den_data(date)
    lines = [intro(days, variant)]
    if data and data.get("temata"):
        for topic in data["temata"]:
            abbr = "+".join(SOURCE_ABBR.get(s, s.upper()) for s in topic["sources"])
            lines.append(f"• {abbr}: {topic['title']}")
        themes = len(data["temata"])
        articles = data.get("clanky") or sum(len(scored_articles(d)) for d in days)
    else:
        lines += [f"• {abbr}: {title}" for abbr, title in highlights(days)]
        articles = sum(len(scored_articles(d)) for d in days)
        themes = articles
    url = url_for(f"dny/{date}") or "(nepublikováno)"
    lines += [
        "",
        "Celý denní přehled:",
        f"Reddit + Hacker News, {pretty_date('dny/' + date)} – {themes} témat z {articles} článků: {url}",
    ]
    return "\n".join(lines)


def published_den_days():
    """Dny posledního publikovaného sloučeného dne (pro výpis úvodů)."""
    published = load_published()
    if published and str(published[-1].get("day", "")).startswith("dny/"):
        date = published[-1]["day"].split("/", 1)[1]
        return [f"rd/{date}", f"hn/{date}"]
    return latest_days()


def main(argv):
    den = None
    uvod = None
    list_only = False
    days_arg = []
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg == "--den":
            if i + 1 >= len(argv):
                raise SystemExit("použití: build-linkedin.py --den YYYY-MM-DD [--uvod N]")
            den = argv[i + 1]
            i += 2
        elif arg == "--uvod":
            if i + 1 >= len(argv):
                raise SystemExit("použití: build-linkedin.py --uvod N (1–8)")
            try:
                uvod = int(argv[i + 1])
            except ValueError:
                raise SystemExit("--uvod čeká číslo 1–8")
            i += 2
        elif arg == "--uvody":
            list_only = True
            i += 1
        else:
            days_arg.append(arg)
            i += 1

    if list_only:
        days = [f"rd/{den}", f"hn/{den}"] if den else (days_arg or published_den_days())
        list_uvody(days)
        return 0

    if den:
        text = build_den(den, uvod)
    else:
        published = load_published()
        if not days_arg and published and str(published[-1].get("day", "")).startswith("dny/"):
            date = published[-1]["day"].split("/", 1)[1]
            text = build_den(date, uvod)
        else:
            days = days_arg or latest_days()
            if not days:
                raise SystemExit("žádné publikované dny (logs/publish.json) — zadej složky ručně")
            text = build(days, uvod)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text + "\n", encoding="utf-8")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
