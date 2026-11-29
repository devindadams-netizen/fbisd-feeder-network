"""Build data/fbisd_feeder_2026_27.json from the two source extracts.

Inputs (both extracted from the official sources, see data/source_extracts/):
  - fbisd_feeder_chart_2026_27_extract.json : campuses + feeder edges (FBISD chart)
  - tea_2026_campus_rate_079907.tsv          : TEA 2026 ratings + 2025-26 enrollment, District 079907 only

Every chart name -> TEA campus mapping is listed explicitly in NAME_MAP below with a
match_type, so nothing is matched silently. Run: python3 scripts/build_dataset.py
"""
import csv
import json
import re
from collections import OrderedDict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXTRACTS = ROOT / "data" / "source_extracts"
OUT = ROOT / "data" / "fbisd_feeder_2026_27.json"
REPORT = ROOT / "data" / "verification_report.md"

DISTRICT = "079907"

# (level, chart name) -> (tea_campus_id or None, match_type, note)
# match_type: "short_name"  = chart label is a unique short form of the TEA name within 079907 at that level
#             "uncertain"   = needs manual sign-off (see note)
#             "no_tea_record" = no TEA 2026 record in District 079907
NAME_MAP = {
    ("high", "Bush"): ("079907011", "short_name", None),
    ("high", "Travis"): ("079907013", "short_name", None),
    ("high", "Austin"): ("079907007", "short_name", "TEA name 'STEPHEN F AUSTIN H S'; not Austin Parkway EL (elementary)."),
    ("high", "Kempner"): ("079907005", "short_name", None),
    ("high", "Dulles"): ("079907001", "short_name", "Level-disambiguated: TEA also has DULLES MIDDLE and DULLES EL."),
    ("high", "Hightower"): ("079907008", "short_name", None),
    ("high", "Clements"): ("079907004", "short_name", None),
    ("high", "Elkins"): ("079907006", "short_name", None),
    ("high", "Marshall"): ("079907012", "short_name", None),
    ("high", "Crawford"): ("079907018", "short_name", None),
    ("high", "Ridge Point"): ("079907016", "short_name", None),
    ("high", "Willowridge"): ("079907002", "short_name", None),
    ("middle", "Crockett"): ("079907053", "short_name", None),
    ("middle", "Hodges Bend"): ("079907047", "short_name", None),
    ("middle", "Bowie"): ("079907054", "short_name", None),
    ("middle", "Garcia"): ("079907049", "short_name", None),
    ("middle", "Sartartia"): ("079907050", "short_name", None),
    ("middle", "Sugar Land"): ("079907043", "short_name", None),
    ("middle", "Dulles"): ("079907041", "short_name", "Level-disambiguated: TEA also has DULLES H S and DULLES EL."),
    ("middle", "Lake Olympia"): ("079907048", "short_name", None),
    ("middle", "Baines"): ("079907052", "short_name", None),
    ("middle", "First Colony"): ("079907045", "short_name", None),
    ("middle", "Fort Settlement"): ("079907051", "short_name", None),
    ("middle", "Quail Valley"): ("079907044", "short_name", "Level-disambiguated: TEA also has QUAIL VALLEY EL."),
    ("middle", "Missouri City"): ("079907042", "short_name", None),
    ("middle", "Thornton"): ("079907055", "short_name", None),
    ("middle", "McAuliffe"): ("079907046", "short_name", None),
    ("middle", "Coleman"): (None, "no_tea_record", "Amy Coleman Middle School opened in 2026-27 (confirmed by Devin; FBISD March 9, 2026 board approval of its attendance boundaries), so it has no 2026 TEA rating or 2025-26 enrollment."),
    ("elementary", "Jordan"): ("079907141", "short_name", None),
    ("elementary", "Seguin"): ("079907149", "short_name", None),
    ("elementary", "Patterson"): ("079907155", "short_name", None),
    ("elementary", "Mission"): ("079907164", "confirmed_by_user", "Matched to MISSION EL (079907164), not MISSION WEST EL (079907129), which is absent from the chart."),
    ("elementary", "Holley"): ("079907143", "short_name", None),
    ("elementary", "Townewest"): ("079907114", "short_name", None),
    ("elementary", "Oakland"): ("079907145", "short_name", None),
    ("elementary", "Neill"): ("079907154", "short_name", None),
    ("elementary", "Pecan Grove"): ("079907125", "short_name", None),
    ("elementary", "Malala"): ("079907156", "confirmed_by_user", "TEA name is 'MALALA YOUSAFZAI' (no 'EL' suffix in TEA file); campus type E, PK-05."),
    ("elementary", "Madden"): ("079907151", "short_name", None),
    ("elementary", "Oyster Creek"): ("079907138", "short_name", None),
    ("elementary", "Lakeview"): ("079907102", "short_name", None),
    ("elementary", "Walker Station"): ("079907130", "short_name", None),
    ("elementary", "Cornerstone"): ("079907147", "short_name", None),
    ("elementary", "Brazos Bend"): ("079907136", "short_name", None),
    ("elementary", "Meadows"): ("079907110", "confirmed_by_user", "Matched to MEADOWS EL (079907110); 'Colony Meadows' (079907128) is a separate chart campus."),
    ("elementary", "Barrington Place"): ("079907127", "short_name", None),
    ("elementary", "Drabek"): ("079907140", "short_name", None),
    ("elementary", "Highlands"): ("079907123", "short_name", None),
    ("elementary", "Lexington Creek"): ("079907132", "short_name", None),
    ("elementary", "Parks"): ("079907146", "short_name", None),
    ("elementary", "Goodman"): ("079907139", "short_name", None),
    ("elementary", "Burton"): ("079907134", "short_name", None),
    ("elementary", "Lantern Lane"): ("079907115", "short_name", None),
    ("elementary", "Palmer"): ("079907121", "short_name", None),
    ("elementary", "Colony Bend"): ("079907117", "short_name", None),
    ("elementary", "Settlers Way"): ("079907120", "short_name", None),
    ("elementary", "Colony Meadows"): ("079907128", "short_name", None),
    ("elementary", "Commonwealth"): ("079907135", "short_name", None),
    ("elementary", "Quail Valley"): ("079907111", "short_name", "Level-disambiguated: TEA also has QUAIL VALLEY MIDDLE."),
    ("elementary", "Bhuchar"): ("079907160", "short_name", None),
    ("elementary", "Sullivan"): ("079907152", "short_name", None),
    ("elementary", "Armstrong"): ("079907144", "short_name", None),
    ("elementary", "Jones"): ("079907101", "short_name", None),
    ("elementary", "Hunters Glen"): ("079907122", "confirmed_by_user", "Matched to HUNTERS GLEN EL (079907122, grades 02-05). TEA also lists HUNTERS GLEN EARLY LITERACY CENTER (079907161, EE-01, B/82, 203 students), which the chart does not name separately; the ELC is not included as a node."),
    ("elementary", "Schiff"): ("079907148", "short_name", None),
    ("elementary", "Ferguson"): ("079907162", "short_name", None),
    ("elementary", "Leonetti"): ("079907153", "short_name", None),
    ("elementary", "Heritage Rose"): ("079907150", "short_name", None),
    ("elementary", "Ferndell Henry"): ("079907166", "short_name", None),
    ("elementary", "Sienna Crossing"): ("079907137", "short_name", None),
    ("elementary", "Scanlan Oaks"): ("079907142", "short_name", None),
    ("elementary", "Aldridge"): ("079907163", "short_name", None),
    ("elementary", "Ridgemont"): ("079907109", "confirmed_by_user", "Matched to RIDGEMONT EL (079907109, grades 02-05). TEA also lists RIDGEMONT EARLY LITERACY CENTER (079907158, EE-01, B/82, 357 students), which the chart does not name separately; the ELC is not included as a node."),
}

APPROVED_BOUNDARIES_URL = ("https://www.fortbendisd.gov/departments/collaborative-communities/"
                           "long-range-boundry-planning-and-enrollment-management/2026-2027-approved-boundaries")

# Closed elementary campus -> (receiving chart campuses, FBISD resource id, resolved PDF filename).
# Source: the per-closure maps linked under "2026-2027 Approved Elementary School Closures" on
# APPROVED_BOUNDARIES_URL. Each map's text reads "Closure of <X> and movement to <Y>".
CLOSURES = OrderedDict([
    ("AUSTIN PARKWAY EL", (["Settlers Way", "Bhuchar"], "a7826c5b-cac8-4ac8-a0cb-e34dc07e00e4", "PDF_MapsforSurveyLRBP_APEClose.pdf")),
    ("DULLES EL", (["Highlands", "Lexington Creek"], "ad23a0bc-f239-424e-a06d-7726cf8eace8", "PDF_MapsforSurveyLRBP_DullesClose.pdf")),
    ("ARIZONA FLEMING EL", (["Drabek", "Townewest"], "dff9d9fe-63f5-413a-a95c-d6ec7e9018d4", "PDF_MapsforSurveyLRBP_FlemingClose.pdf")),
    ("EDGAR GLOVER JR EL", (["Armstrong", "Hunters Glen"], "394d6c84-b43d-42a6-9706-6332984f980b", "PDF_MapsforSurveyLRBP_GloverClose.pdf")),
    ("MISSION WEST EL", (["Mission"], "48bd9e1b-24ef-4c64-9bee-528ffce53283", "PDF_MapsforSurveyLRBP_MWEClose.pdf")),
    ("SUGAR MILL EL", (["Barrington Place", "Lakeview", "Drabek"], "b4874e65-5d9f-4cf2-a593-794ed1475d8d", "PDF_MapsforSurveyLRBP_SMEClose.pdf")),
    ("RIDGEGATE EL", (["Aldridge", "Ridgemont"], "13792a6c-9c5b-4bbf-a038-1b743dadeb11", "PDF_MapsforSurveyLRBP_RGEClose.pdf")),
])

# Campuses named in the other 2026-27 approved boundary-change map titles on APPROVED_BOUNDARIES_URL.
BOUNDARY_CHANGE_GROUPS = [
    ("elementary", ["Cornerstone", "Walker Station"]),
    ("elementary", ["Drabek", "Holley", "Meadows", "Townewest"]),
    ("elementary", ["Jordan", "Seguin"]),
    ("elementary", ["Madden", "Malala", "Neill", "Pecan Grove"]),
    ("elementary", ["Aldridge", "Lantern Lane", "Ridgemont"]),
    ("elementary", ["Bhuchar", "Colony Bend", "Commonwealth", "Settlers Way"]),
    ("elementary", ["Heritage Rose", "Leonetti", "Scanlan Oaks"]),
    ("elementary", ["Lantern Lane", "Palmer"]),
    ("middle", ["Coleman", "Baines", "Thornton"]),
]
EXTRA_NOTES = {
    ("elementary", "Malala"): "FBISD: students rezoned from Malala to Madden stay at Malala for 2026-27 until Madden campus repairs are complete.",
    ("elementary", "Madden"): "FBISD: students rezoned from Malala to Madden will not move until Madden campus repairs are complete (they remain at Malala for 2026-27).",
}

LEVEL_CODE = {"high": "S", "middle": "M", "elementary": "E"}
LEVEL_PREFIX = {"high": "hs", "middle": "ms", "elementary": "es"}


def split_label(label):
    m = re.match(r"^(.*?)\s*\((\d+)\)$", label.strip())
    return (m.group(1).strip(), int(m.group(2))) if m else (label.strip(), None)


def fmt_grades(span):
    if not span:
        return None
    parts = [p.strip() for p in span.split("-")]
    return "-".join(p.lstrip("0") if p.isdigit() else p for p in parts)


def slug(level, name):
    return LEVEL_PREFIX[level] + "-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


WEBSITES = json.loads((EXTRACTS / "fbisd_school_websites.json").read_text())


def website_for(level, name):
    """Campus website from FBISD's school menu; every chart campus must have one."""
    sub = WEBSITES[level].get(name)
    if sub is None:
        raise SystemExit(f"No FBISD website listed for {level} school {name!r}")
    return f"https://{sub}.fortbendisd.gov/"


def main():
    chart = json.loads((EXTRACTS / "fbisd_feeder_chart_2026_27_extract.json").read_text())
    with open(EXTRACTS / "tea_2026_campus_rate_079907.tsv", newline="") as f:
        tea = {r["campus_id"]: r for r in csv.DictReader(f, delimiter="\t")}
    assert all(cid.startswith(DISTRICT) for cid in tea), "TEA extract must be District 079907 only"

    nodes = OrderedDict()  # id -> dict
    markers = {}  # id -> set of (n) markers seen on chart labels
    es_ms, ms_hs = set(), set()
    pathways = []  # (es_id, ms_id, hs_id) exactly as drawn on the chart
    appearances = {}  # id -> list of HS clusters it appears in

    def add(level, label, hs_name):
        name, n = split_label(label)
        nid = slug(level, name)
        if nid not in nodes:
            nodes[nid] = {"level": level, "name": name}
            markers[nid] = []
            appearances[nid] = []
        markers[nid].append(n)
        appearances[nid].append(hs_name)
        return nid

    for c in chart["clusters"]:
        hs_id = add("high", c["hs"], c["hs"])
        for ms in c["ms"]:
            ms_id = add("middle", ms["name"], c["hs"])
            ms_hs.add((ms_id, hs_id))
            for es in ms["es"]:
                es_id = add("elementary", es, c["hs"])
                es_ms.add((es_id, ms_id))
                if (es_id, ms_id, hs_id) not in pathways:
                    pathways.append((es_id, ms_id, hs_id))

    out_deg = {}
    for s, _t in es_ms | ms_hs:
        out_deg[s] = out_deg.get(s, 0) + 1

    used_tea = set()
    schools, match_rows, marker_issues = [], [], []
    for nid, n in nodes.items():
        key = (n["level"], n["name"])
        if key not in NAME_MAP:
            raise SystemExit(f"Unmapped chart campus {key}; add it to NAME_MAP explicitly")
        cid, mtype, mnote = NAME_MAP[key]
        rec = tea.get(cid) if cid else None
        if cid and not rec:
            raise SystemExit(f"{key} mapped to {cid}, which is not in the TEA 079907 extract")
        if rec and rec["campus_type"] != LEVEL_CODE[n["level"]]:
            raise SystemExit(f"{key} level mismatch with TEA campus type {rec['campus_type']}")
        if cid:
            assert cid not in used_tea, f"duplicate TEA id {cid}"
            used_tea.add(cid)
        feeds = out_deg.get(nid, 0)
        notes = []
        if rec:
            rating = rec["overall_rating"]
            score = int(rec["overall_scaled_score"]) if rec["overall_scaled_score"] else None
            enroll = int(rec["students_2025_26"]) if rec["students_2025_26"] else None
            grades = fmt_grades(rec["grade_span"])
        else:
            rating, score, enroll, grades = "Not Rated", None, None, None
            notes.append(mnote or "New campus for 2026-27: no 2026 TEA rating or 2025-26 enrollment in the TEA District 079907 file.")
        if mtype == "uncertain" and mnote:
            notes.append("TEA match needs sign-off: " + mnote)
        if mtype == "confirmed_by_user" and mnote and "EARLY LITERACY" in mnote:
            notes.append("TEA match confirmed: " + mnote)
        received = [c.title().replace(" El", " Elementary").replace("Jr ", "Jr. ") for c, (rcv, _i, _f) in CLOSURES.items()
                    if n["level"] == "elementary" and n["name"] in rcv]
        if received:
            notes.append("Received students from closed " + " and ".join(received) +
                         " for 2026-27; its 2025-26 enrollment and 2026 rating reflect the pre-consolidation population.")
        if rec and any(lv == n["level"] and n["name"] in grp for lv, grp in BOUNDARY_CHANGE_GROUPS):
            notes.append("Attendance boundary changed for 2026-27 (FBISD approved boundary changes); 2025-26 figures reflect the prior boundary.")
        if key in EXTRA_NOTES:
            notes.append(EXTRA_NOTES[key])
        # Single-middle-school elementaries whose students still reach two high schools
        if n["level"] == "elementary" and feeds == 1 and len(set(appearances[nid])) > 1:
            ms_name = next(nodes[t]["name"] for s, t in es_ms if s == nid)
            notes.append(f"Feeds one middle school ({ms_name}), but the chart draws it under {ms_name} in "
                         f"{' and '.join(sorted(set(appearances[nid])))} high school clusters, so its students split at the "
                         "middle-to-high transition."
                         + (" The chart marks it '(2)'." if any(markers[nid]) else " The chart does not mark it '(2)'."))
        # chart (n) marker vs. derived out-degree
        seen = sorted({m for m in markers[nid] if m is not None})
        marked = seen[0] if seen else None
        if n["level"] == "high":
            pass
        elif len(seen) > 1 or (None in markers[nid] and seen):
            marker_issues.append((n["name"], n["level"], markers[nid], feeds, sorted(set(appearances[nid]))))
        elif (marked or 1) != feeds:
            marker_issues.append((n["name"], n["level"], markers[nid], feeds, sorted(set(appearances[nid]))))
        schools.append(OrderedDict([
            ("id", nid),
            ("name", n["name"]),
            ("tea_campus_id", cid),
            ("level", n["level"]),
            ("website", website_for(n["level"], n["name"])),
            ("grades_served", grades),
            ("tea_rating_2026", rating),
            ("tea_score_2026", score),
            ("enrollment_2025_26", enroll),
            ("feeds_into_count", feeds),
            ("is_split_feeder", feeds > 1),
            ("data_note", " ".join(notes) if notes else None),
        ]))
        match_rows.append((n["level"], n["name"], cid, rec["campus_name"] if rec else None, mtype, mnote))

    links = []
    for s, t in sorted(es_ms):
        links.append(OrderedDict([("source", s), ("target", t), ("transition", "ES_to_MS"), ("is_split_edge", out_deg[s] > 1)]))
    for s, t in sorted(ms_hs):
        links.append(OrderedDict([("source", s), ("target", t), ("transition", "MS_to_HS"), ("is_split_edge", out_deg[s] > 1)]))

    # HS have no outgoing edges in this graph
    order = {"high": 0, "middle": 1, "elementary": 2}
    schools.sort(key=lambda x: (order[x["level"]], x["name"]))

    excluded = [r for cid, r in sorted(tea.items()) if cid not in used_tea]

    data = OrderedDict([
        ("meta", OrderedDict([
            ("feeder_year", "2026-27"),
            ("tea_rating_label", "2026 Preliminary TEA Ratings (2025-26 cohorts)"),
            ("enrollment_year", "2025-26"),
            ("tea_data_published", "2026-08-14"),
            ("tea_data_published_note", "TEA released the 2026 A-F ratings and accompanying data on Aug. 14, 2026 (per TEA's 2026 Accountability Rating System page). This copy was retrieved from TEA's live 2026 Accountability Data Downloads on 2026-11-29; the download carries no separate publication or revision date."),
            ("feeder_chart_published", "2026-07-29"),
            ("feeder_chart_published_note", "CreationDate in the feeder chart PDF's metadata (file name prefix 072926)."),
            ("sources", [
                "https://www.fortbendisd.gov/departments/collaborative-communities/long-range-boundry-planning-and-enrollment-management/2026-2027-district-maps-and-feeders",
                "https://www.fortbendisd.gov/fs/resource-manager/view/07094f28-ccc8-4f3f-8fdf-5278b69a6e4b",
                "https://resources.finalsite.net/images/v1785967936/fortbendisdcom/kfyeuq016ccxx3mgt9mz/0729262026-27FeederPattern.pdf",
                "https://rptsvr1.tea.texas.gov/perfreport/account/acct_download (2026 Accountability Data Downloads; School Year 2025-26; Campus level; Accountability Summary; all categories; CSV)",
                "https://tea.texas.gov/school-and-district-leaders/accountability/academic-accountability/performance-reporting/2026-accountability-rating-system",
                APPROVED_BOUNDARIES_URL,
                "https://www.fortbendisd.gov/select-school (campus websites)",
            ] + [f"https://www.fortbendisd.gov/fs/resource-manager/view/{rid} ({fn})" for _c, (_r, rid, fn) in CLOSURES.items()]),
            ("field_notes", OrderedDict([
                ("tea_rating_2026", "TEA '2026 Overall Rating' (C_RATING)."),
                ("tea_score_2026", "TEA '2026 Overall Scaled Score'."),
                ("enrollment_2025_26", "TEA 'SY 2025-26, # of Students' (CPETALLC) from the same accountability file."),
                ("grades_served", "TEA 'SY 2025-26, Grade Span' (GRDSPAN), reformatted (e.g. 'EE - 05' -> 'EE-5'). Reflects 2025-26, not necessarily 2026-27."),
                ("website", "Campus website as linked from FBISD's school menu (www.fortbendisd.gov/select-school), retrieved 2026-11-29."),
                ("feeds_into_count", "Distinct next-level campuses derived from the chart layout. 0 for high schools."),
                ("pathways", "Supplementary: every elementary -> middle -> high path exactly as drawn on the chart. Use it to avoid implying paths the chart does not show (e.g. Parks -> Lake Olympia -> Elkins is not drawn, although Lake Olympia also feeds Elkins)."),
            ])),
        ])),
        ("schools", schools),
        ("links", links),
        ("pathways", [OrderedDict([("elementary", e), ("middle", m), ("high", h)]) for e, m, h in pathways]),
    ])
    OUT.write_text(json.dumps(data, indent=2) + "\n")

    # ---------- Verification report ----------
    by_level = {lv: [s for s in schools if s["level"] == lv] for lv in ("elementary", "middle", "high")}
    L = []
    L.append("# Verification Report: 2026-27 FBISD Feeder Dataset\n")
    L.append(f"Output: `data/fbisd_feeder_2026_27.json` ({len(schools)} schools, {len(links)} links: "
             f"{sum(1 for l in links if l['transition']=='ES_to_MS')} ES_to_MS, {sum(1 for l in links if l['transition']=='MS_to_HS')} MS_to_HS)\n")
    L.append("## 1. Active campus counts\n")
    for lv in ("elementary", "middle", "high"):
        L.append(f"- {lv.title()}: {len(by_level[lv])}")
    L.append(f"- Total: {len(schools)}\n")

    L.append("## 2. Excluded TEA 079907 campuses (in TEA 2026 file, not on 2026-27 chart)\n")
    L.append("Elementary campuses closed for 2026-27 (absent from the chart; closures confirmed by FBISD's 2026-27 Approved Boundaries page and March 9, 2026 board vote):\n")
    for r in excluded:
        if r["campus_type"] == "E" and "EARLY LITERACY" not in r["campus_name"]:
            L.append(f"- {r['campus_name']} ({r['campus_id']}): 2026 {r['overall_rating']}/{r['overall_scaled_score']}, {r['students_2025_26']} students 2025-26")
    L.append("\nEarly literacy centers not shown separately on the chart (exclusion confirmed by Devin):\n")
    for r in excluded:
        if "EARLY LITERACY" in r["campus_name"]:
            L.append(f"- {r['campus_name']} ({r['campus_id']}): grades {r['grade_span']}, 2026 {r['overall_rating']}/{r['overall_scaled_score']}, {r['students_2025_26']} students")
    L.append("\nNon-zoned / alternative campuses excluded:\n")
    for r in excluded:
        if r["campus_type"] != "E":
            L.append(f"- {r['campus_name']} ({r['campus_id']}): {r['overall_rating']}, DAEP={r['daep']}, JJAEP={r['jjaep']}")

    L.append("\n## 3. Campuses that absorbed students from closed campuses\n")
    L.append(f"Source: per-closure maps linked under '2026-2027 Approved Elementary School Closures' on [FBISD 2026-2027 Approved Boundaries]({APPROVED_BOUNDARIES_URL}). "
             "Each map reads 'Closure of <school> and movement to <school>'.\n")
    L.append("| Closed campus | Receiving campuses | Map |")
    L.append("|---|---|---|")
    for c, (rcv, rid, fn) in CLOSURES.items():
        L.append(f"| {c.title().replace(' El', ' Elementary').replace('Jr ', 'Jr. ')} | {', '.join(rcv)} | [{fn}](https://www.fortbendisd.gov/fs/resource-manager/view/{rid}) |")
    receivers = sorted({r for rcv, _i, _f in CLOSURES.values() for r in rcv})
    L.append(f"\nReceiving campuses ({len(receivers)}): {', '.join(receivers)}. Each carries a data_note that its 2025-26 enrollment and 2026 rating are pre-consolidation.\n")
    L.append("Caveats: the map files are titled 'Proposed Closure' and named 'MapsforSurvey', but FBISD posts them as the approved closures. They show which campuses received each closed zone, not how many students moved. "
             "The two Community Impact articles you linked (Oct. 6 and Nov. 27, 2026) cover the secondary boundary changes approved Oct. 5, 2026, which take effect in 2027-28, so they don't change this 2026-27 dataset.\n")

    L.append("## 4. Split-feeder campuses\n")
    n_split = {lv: sum(1 for s in by_level[lv] if s["is_split_feeder"]) for lv in ("elementary", "middle")}
    L.append(f"{sum(n_split.values())} split-feeder campuses ({n_split['elementary']} elementary, {n_split['middle']} middle), defined strictly as "
             "campuses that send students directly to two or more schools at the next level (`is_split_feeder`). "
             "Elementaries that feed one middle school whose students later split at high school are listed separately at the end of section 5.\n")
    tgt = {}
    for l in links:
        tgt.setdefault(l["source"], []).append(l["target"])
    name_of = {s["id"]: s["name"] for s in schools}
    for lv in ("elementary", "middle"):
        L.append(f"**{lv.title()}**\n")
        for s in by_level[lv]:
            if s["is_split_feeder"]:
                L.append(f"- {s['name']} -> " + ", ".join(sorted(name_of[t] for t in tgt[s["id"]])))
        L.append("")

    L.append("## 5. Missing values, Not Rated campuses and name matches\n")
    L.append("**Not Rated / missing values**\n")
    for s in schools:
        if s["tea_rating_2026"] == "Not Rated" or s["tea_score_2026"] is None or s["enrollment_2025_26"] is None:
            L.append(f"- {s['name']} ({s['level']}): rating={s['tea_rating_2026']}, score={s['tea_score_2026']}, enrollment={s['enrollment_2025_26']}, tea_campus_id={s['tea_campus_id']}. {s['data_note']}")
    L.append("\n**Name-to-TEA-ID matches you confirmed**\n")
    for lv, nm, cid, tname, mtype, note in match_rows:
        if mtype == "confirmed_by_user":
            L.append(f"- {nm} ({lv}) -> {cid} {tname}. {note}")
    open_items = [r for r in match_rows if r[4] == "uncertain"]
    L.append("\nStill uncertain: " + (", ".join(r[1] for r in open_items) if open_items else "none."))
    L.append("\n**Elementaries that feed one middle school but split between two high schools**\n")
    L.append("Resolved with Devin: their ES_to_MS link stays `is_split_edge: false` because they feed one next-level campus. The high-school split shows on the middle school's MS_to_HS links and in the `pathways` array. The chart's '(2)' marker is applied to some of these but not others:\n")
    by_id = {s["id"]: s for s in schools}
    for nid, n in nodes.items():
        if n["level"] == "elementary" and out_deg.get(nid, 0) == 1 and len(set(appearances[nid])) > 1:
            mk = ", ".join("none" if m is None else f"({m})" for m in markers[nid])
            ms_name = next(nodes[t]["name"] for s2, t in es_ms if s2 == nid)
            L.append(f"- {n['name']} -> {ms_name} -> {' / '.join(sorted(set(appearances[nid])))} (chart labels: {mk})")
    L.append("\n**All chart-name to TEA-name matches (for spot-checking)**\n")
    L.append("| Level | Chart name | TEA campus ID | TEA campus name | Match |")
    L.append("|---|---|---|---|---|")
    for lv, nm, cid, tname, mtype, note in sorted(match_rows):
        L.append(f"| {lv} | {nm} | {cid or '-'} | {tname or '-'} | {mtype} |")
    L.append("\n**Data publication dates**\n")
    L.append("- TEA 2026 ratings and 2025-26 enrollment: published Aug. 14, 2026 (TEA 2026 Accountability Rating System page). Retrieved from TEA's live data download on Nov. 29, 2026; the file carries no separate revision date.")
    L.append("- FBISD 2026-27 Feeder Patterns chart: PDF created July 29, 2026.")
    REPORT.write_text("\n".join(L) + "\n")
    print(REPORT.read_text())


if __name__ == "__main__":
    main()
