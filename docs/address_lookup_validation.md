# Address lookup validation (2026–27)

Checked on 2026-11-29. This log compares the site's address lookup with Fort Bend ISD's official [School Locator](https://apps.myplanware.com/schoolsearch/fortbend) (School Year 2026-27) for homes near elementary-zone boundaries.

## Method

1. Took shared edges between neighboring elementary zones in the public 2026–27 Metrostudy boundary layer (`ELEM_2627`, the same file the site uses: `viz/es_zones_2026_27.json`).
2. Picked points about 70 m to each side of an edge and reverse-geocoded them with OpenStreetMap Nominatim to get real residential addresses.
3. Ran each address through the site's lookup steps: Nominatim forward search (bounded to the FBISD area), then a point-in-polygon test against the zones, then the possible middle and high school routes from the dataset's `pathways`.
4. Entered the same address in the official School Locator and recorded the elementary, middle and high school it returned.

The site only knows elementary zones, so for the middle and high school a "match" means the locator's answer is one of the routes the site lists.

## Results

| # | Address | Boundary tested | Site: elementary (planning area) | Site: possible routes (MS > HS) | Official locator (ES / MS / HS) | Result |
|---|---|---|---|---|---|---|
| 1 | 15364 Lynford Crest Dr, Houston TX 77083 | Townewest / Mission | Townewest (PA 45) | Hodges Bend > Bush; Sugar Land > Kempner; Hodges Bend > Kempner | Townewest / Hodges Bend / Bush | ES matches; official route is one of the three listed |
| 2 | 15465 Riverside Grove Dr, Houston TX 77083 | Mission / Townewest (other side of the same edge) | Mission (PA 100) | Crockett > Bush; Hodges Bend > Bush | Mission / Hodges Bend / Bush | ES matches; official route is one of the two listed |
| 3 | 3640 Oakwick Forest Dr, Missouri City TX 77459 | Schiff / Palmer | Schiff (PA 189) | Baines > Crawford; Baines > Ridge Point | Schiff / Baines / Ridge Point | ES matches; official route is one of the two listed |

Geocoded points used by the site: #1 29.67938, -95.65903 (found by the street + ZIP fallback; free-text search missed it); #2 29.68072, -95.65904; #3 29.53358, -95.51827.

All three elementary results matched. In every case the site correctly said it could not name the exact middle and high school, and the official answer was among the routes it listed.

## Excluded attempt

9353 Kitty Hollow Park, Missouri City TX 77459 (site: Schiff, PA 189) was dropped. Google's autocomplete in the official locator didn't recognize the house number and matched only the street ("Kitty Hollow Park Dr"), returning Palmer / Lake Olympia / Hightower for a point somewhere on that street. That isn't a fair comparison for one house, so it was replaced with #3. The Palmer/Schiff line mostly follows Highway 6, so few homes sit right on it.

## Limits

- Three addresses is a spot check, not a full test.
- The zone layer is a public planning file, not FBISD's live registrar database. Boundary changes after it was published, or homes split by a zone line, could give a different answer.
- OpenStreetMap and Google can place the same address at slightly different points.
- The official School Locator is the final answer for any address.
