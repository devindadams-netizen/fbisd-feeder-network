"""Build viz/es_zones_2026_27.json from the 2026-27 elementary zone file.

Input: data/source_extracts/fbisd_elementary_zones_2026_27.geojson
  Layer ELEM_2627 (333 planning areas, SchYear 2026) of the public Metrostudy map service behind
  FBISD's school locator map:
  https://server.metrostudygis.com/arcgis/rest/services/Fort_Bend_Scenario_1_MIL1/MapServer/3
  Retrieved 2026-11-29. Only ELEM_NAME is used. The layer's MID_NAME / HIGH_NAME fields don't match
  the 2026-27 feeder chart (they appear to reflect 2027-28 plans), so middle and high schools come
  from the feeder chart's pathways instead.

Output: compact JSON {"source": ..., "zones": [{"es": <school id>, "pa": <planning area>, "rings": [[[lon, lat], ...], ...]}]}
Each entry's rings use the even-odd rule (outer rings and holes together).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "data" / "source_extracts" / "fbisd_elementary_zones_2026_27.geojson"
DATA = ROOT / "data" / "fbisd_feeder_2026_27.json"
OUT = ROOT / "viz" / "es_zones_2026_27.json"

# Zone-file names that differ from the feeder chart's names (checked by hand).
ALIASES = {"HENRY": "Ferndell Henry"}

geo = json.loads(SRC.read_text())
data = json.loads(DATA.read_text())
by_name = {s["name"].upper(): s["id"] for s in data["schools"] if s["level"] == "elementary"}

zones, seen = [], set()
for f in geo["features"]:
    p = f["properties"]
    if str(p["SchYear"]) != "2026":
        raise SystemExit(f"Unexpected SchYear {p['SchYear']!r} in planning area {p['PA']}")
    name = ALIASES.get(p["ELEM_NAME"], p["ELEM_NAME"]).upper()
    if name not in by_name:
        raise SystemExit(f"Zone file names an elementary school not on the 2026-27 chart: {p['ELEM_NAME']!r}")
    g = f["geometry"]
    polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
    rings = [[[round(x, 5), round(y, 5)] for x, y in ring] for poly in polys for ring in poly]
    zones.append({"es": by_name[name], "pa": p["PA"], "rings": rings})
    seen.add(by_name[name])

missing = sorted(set(by_name.values()) - seen)
if missing:
    raise SystemExit(f"Chart elementary schools with no zone: {missing}")

out = {
    "source": "FBISD 2026-27 elementary attendance zones (layer ELEM_2627, Metrostudy map service linked from FBISD's boundary planning page), retrieved 2026-11-29",
    "source_url": "https://server.metrostudygis.com/arcgis/rest/services/Fort_Bend_Scenario_1_MIL1/MapServer/3",
    "zones": zones,
}
OUT.write_text(json.dumps(out, separators=(",", ":")))
print(f"wrote {OUT.relative_to(ROOT)}: {len(zones)} planning areas, {len(seen)} elementary schools, {OUT.stat().st_size // 1024} KB")
