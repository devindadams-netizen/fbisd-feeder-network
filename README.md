# fbisd-feeder-network

Interactive map of Fort Bend ISD's 2026–27 feeder network (elementary → middle → high), with each campus's 2026 preliminary TEA rating and 2025–26 enrollment.

**Live page:** `viz/fbisd_feeder_network.html` (the repo's `index.html` opens it when GitHub Pages is on).

## What's here

| Path | What it is |
|---|---|
| `data/fbisd_feeder_2026_27.json` | Verified dataset: 73 campuses, feeder links, and every ES → MS → HS route drawn on FBISD's chart |
| `data/verification_report.md` | How each value was sourced and checked |
| `data/source_extracts/` | Raw extracts from the official sources (feeder chart, TEA ratings file, campus websites, 2026–27 elementary zones) |
| `viz/feeder_network.src.html` | Page source (the dataset is injected at build time) |
| `viz/fbisd_feeder_network.html` | Built page, ready to open |
| `viz/es_zones_2026_27.json` | Elementary attendance zones used by the address lookup |
| `scripts/` | `build_dataset.py`, `build_zones.py`, `build_viz.py` |

## Rebuild

```
python3 scripts/build_dataset.py   # dataset + verification report
python3 scripts/build_zones.py     # elementary zones for the address lookup
python3 scripts/build_viz.py       # the page
```

## Address lookup

Typing an address finds its 2026–27 elementary zone. Zones come from layer `ELEM_2627` of the Metrostudy map service linked from FBISD's boundary planning page. Middle and high schools come from the feeder chart, because that layer's secondary fields reflect later plans. Split-feeder elementary schools list every possible route. Addresses are matched by OpenStreetMap's Nominatim search (light use only, about one search per second). The lookup needs the page served over the web (for example GitHub Pages). It doesn't work when the file is opened directly from disk. FBISD's [School Locator](https://apps.myplanware.com/schoolsearch/fortbend) is the official answer for any address. The [How Claude built this](viz/how_claude_built_this.html) page retells how the site was made. A spot check against the official locator is logged in [docs/address_lookup_validation.md](docs/address_lookup_validation.md).

## GitHub Pages

Settings → Pages → Deploy from a branch → `main`, folder `/ (root)`.
