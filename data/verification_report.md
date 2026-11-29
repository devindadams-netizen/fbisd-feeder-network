# Verification Report: 2026-27 FBISD Feeder Dataset

Output: `data/fbisd_feeder_2026_27.json` (73 schools, 85 links: 59 ES_to_MS, 26 MS_to_HS)

## 1. Active campus counts

- Elementary: 45
- Middle: 16
- High: 12
- Total: 73

## 2. Excluded TEA 079907 campuses (in TEA 2026 file, not on 2026-27 chart)

Elementary campuses closed for 2026-27 (absent from the chart; closures confirmed by FBISD's 2026-27 Approved Boundaries page and March 9, 2026 board vote):

- DULLES EL (079907112): 2026 C/71, 608 students 2025-26
- RIDGEGATE EL (079907116): 2026 C/77, 397 students 2025-26
- SUGAR MILL EL (079907119): 2026 C/74, 521 students 2025-26
- AUSTIN PARKWAY EL (079907126): 2026 B/85, 533 students 2025-26
- MISSION WEST EL (079907129): 2026 C/78, 498 students 2025-26
- EDGAR GLOVER JR EL (079907131): 2026 C/71, 347 students 2025-26
- ARIZONA FLEMING EL (079907133): 2026 B/81, 416 students 2025-26

Early literacy centers not shown separately on the chart (exclusion confirmed by Devin):

- RIDGEMONT EARLY LITERACY CENTER (079907158): grades EE - 01, 2026 B/82, 357 students
- HUNTERS GLEN EARLY LITERACY CENTER (079907161): grades EE - 01, 2026 B/82, 203 students

Non-zoned / alternative campuses excluded:

- FORT BEND CO ALTER (079907010): Not Rated, DAEP=N, JJAEP=Y
- M R WOOD CENTER FOR LEARNING (079907038): Not Rated, DAEP=Y, JJAEP=N

## 3. Campuses that absorbed students from closed campuses

Source: per-closure maps linked under '2026-2027 Approved Elementary School Closures' on [FBISD 2026-2027 Approved Boundaries](https://www.fortbendisd.gov/departments/collaborative-communities/long-range-boundry-planning-and-enrollment-management/2026-2027-approved-boundaries). Each map reads 'Closure of <school> and movement to <school>'.

| Closed campus | Receiving campuses | Map |
|---|---|---|
| Austin Parkway Elementary | Settlers Way, Bhuchar | [PDF_MapsforSurveyLRBP_APEClose.pdf](https://www.fortbendisd.gov/fs/resource-manager/view/a7826c5b-cac8-4ac8-a0cb-e34dc07e00e4) |
| Dulles Elementary | Highlands, Lexington Creek | [PDF_MapsforSurveyLRBP_DullesClose.pdf](https://www.fortbendisd.gov/fs/resource-manager/view/ad23a0bc-f239-424e-a06d-7726cf8eace8) |
| Arizona Fleming Elementary | Drabek, Townewest | [PDF_MapsforSurveyLRBP_FlemingClose.pdf](https://www.fortbendisd.gov/fs/resource-manager/view/dff9d9fe-63f5-413a-a95c-d6ec7e9018d4) |
| Edgar Glover Jr. Elementary | Armstrong, Hunters Glen | [PDF_MapsforSurveyLRBP_GloverClose.pdf](https://www.fortbendisd.gov/fs/resource-manager/view/394d6c84-b43d-42a6-9706-6332984f980b) |
| Mission West Elementary | Mission | [PDF_MapsforSurveyLRBP_MWEClose.pdf](https://www.fortbendisd.gov/fs/resource-manager/view/48bd9e1b-24ef-4c64-9bee-528ffce53283) |
| Sugar Mill Elementary | Barrington Place, Lakeview, Drabek | [PDF_MapsforSurveyLRBP_SMEClose.pdf](https://www.fortbendisd.gov/fs/resource-manager/view/b4874e65-5d9f-4cf2-a593-794ed1475d8d) |
| Ridgegate Elementary | Aldridge, Ridgemont | [PDF_MapsforSurveyLRBP_RGEClose.pdf](https://www.fortbendisd.gov/fs/resource-manager/view/13792a6c-9c5b-4bbf-a038-1b743dadeb11) |

Receiving campuses (13): Aldridge, Armstrong, Barrington Place, Bhuchar, Drabek, Highlands, Hunters Glen, Lakeview, Lexington Creek, Mission, Ridgemont, Settlers Way, Townewest. Each carries a data_note that its 2025-26 enrollment and 2026 rating are pre-consolidation.

Caveats: the map files are titled 'Proposed Closure' and named 'MapsforSurvey', but FBISD posts them as the approved closures. They show which campuses received each closed zone, not how many students moved. The two Community Impact articles you linked (Oct. 6 and Nov. 27, 2026) cover the secondary boundary changes approved Oct. 5, 2026, which take effect in 2027-28, so they don't change this 2026-27 dataset.

## 4. Split-feeder campuses

22 split-feeder campuses (13 elementary, 9 middle), defined strictly as campuses that send students directly to two or more schools at the next level (`is_split_feeder`). Elementaries that feed one middle school whose students later split at high school are listed separately at the end of section 5.

**Elementary**

- Barrington Place -> Dulles, Sugar Land
- Burton -> Baines, Lake Olympia
- Commonwealth -> First Colony, Fort Settlement
- Drabek -> Hodges Bend, Sugar Land
- Goodman -> Baines, Lake Olympia
- Holley -> Garcia, Hodges Bend
- Lakeview -> Garcia, Sugar Land
- Lantern Lane -> Lake Olympia, McAuliffe, Quail Valley
- Leonetti -> Coleman, Thornton
- Malala -> Bowie, Garcia
- Meadows -> Dulles, Sugar Land
- Mission -> Crockett, Hodges Bend
- Townewest -> Hodges Bend, Sugar Land

**Middle**

- Baines -> Crawford, Hightower, Ridge Point
- Crockett -> Bush, Travis
- First Colony -> Clements, Elkins
- Fort Settlement -> Clements, Elkins
- Garcia -> Austin, Travis
- Hodges Bend -> Bush, Kempner
- Lake Olympia -> Elkins, Hightower
- Sartartia -> Austin, Clements
- Thornton -> Crawford, Ridge Point

## 5. Missing values, Not Rated campuses and name matches

**Not Rated / missing values**

- Coleman (middle): rating=Not Rated, score=None, enrollment=None, tea_campus_id=None. Amy Coleman Middle School opened in 2026-27 (confirmed by Devin; FBISD March 9, 2026 board approval of its attendance boundaries), so it has no 2026 TEA rating or 2025-26 enrollment.

**Name-to-TEA-ID matches you confirmed**

- Mission (elementary) -> 079907164 MISSION EL. Matched to MISSION EL (079907164), not MISSION WEST EL (079907129), which is absent from the chart.
- Malala (elementary) -> 079907156 MALALA YOUSAFZAI. TEA name is 'MALALA YOUSAFZAI' (no 'EL' suffix in TEA file); campus type E, PK-05.
- Meadows (elementary) -> 079907110 MEADOWS EL. Matched to MEADOWS EL (079907110); 'Colony Meadows' (079907128) is a separate chart campus.
- Hunters Glen (elementary) -> 079907122 HUNTERS GLEN EL. Matched to HUNTERS GLEN EL (079907122, grades 02-05). TEA also lists HUNTERS GLEN EARLY LITERACY CENTER (079907161, EE-01, B/82, 203 students), which the chart does not name separately; the ELC is not included as a node.
- Ridgemont (elementary) -> 079907109 RIDGEMONT EL. Matched to RIDGEMONT EL (079907109, grades 02-05). TEA also lists RIDGEMONT EARLY LITERACY CENTER (079907158, EE-01, B/82, 357 students), which the chart does not name separately; the ELC is not included as a node.

Still uncertain: none.

**Elementaries that feed one middle school but split between two high schools**

Resolved with Devin: their ES_to_MS link stays `is_split_edge: false` because they feed one next-level campus. The high-school split shows on the middle school's MS_to_HS links and in the `pathways` array. The chart's '(2)' marker is applied to some of these but not others:

- Patterson -> Crockett -> Bush / Travis (chart labels: none, none)
- Cornerstone -> Sartartia -> Austin / Clements (chart labels: none, none)
- Palmer -> Lake Olympia -> Elkins / Hightower (chart labels: (2), (2))
- Settlers Way -> First Colony -> Clements / Elkins (chart labels: none, (2))
- Schiff -> Baines -> Crawford / Ridge Point (chart labels: (2), (2))
- Ferguson -> Thornton -> Crawford / Ridge Point (chart labels: none, none)

**All chart-name to TEA-name matches (for spot-checking)**

| Level | Chart name | TEA campus ID | TEA campus name | Match |
|---|---|---|---|---|
| elementary | Aldridge | 079907163 | ALLEN ALDRIDGE JR EL | short_name |
| elementary | Armstrong | 079907144 | DR LYNN ARMSTRONG EL | short_name |
| elementary | Barrington Place | 079907127 | BARRINGTON PLACE EL | short_name |
| elementary | Bhuchar | 079907160 | SONAL S BHUCHAR EL | short_name |
| elementary | Brazos Bend | 079907136 | BRAZOS BEND EL | short_name |
| elementary | Burton | 079907134 | WALTER MOSES BURTON EL | short_name |
| elementary | Colony Bend | 079907117 | COLONY BEND EL | short_name |
| elementary | Colony Meadows | 079907128 | COLONY MEADOWS EL | short_name |
| elementary | Commonwealth | 079907135 | COMMONWEALTH EL | short_name |
| elementary | Cornerstone | 079907147 | CORNERSTONE EL | short_name |
| elementary | Drabek | 079907140 | RITA DRABEK EL | short_name |
| elementary | Ferguson | 079907162 | ALYSSA FERGUSON EL | short_name |
| elementary | Ferndell Henry | 079907166 | FERNDELL HENRY EL | short_name |
| elementary | Goodman | 079907139 | LULA BELLE GOODMAN EL | short_name |
| elementary | Heritage Rose | 079907150 | HERITAGE ROSE EL | short_name |
| elementary | Highlands | 079907123 | HIGHLANDS EL | short_name |
| elementary | Holley | 079907143 | MARY AUSTIN HOLLEY EL | short_name |
| elementary | Hunters Glen | 079907122 | HUNTERS GLEN EL | confirmed_by_user |
| elementary | Jones | 079907101 | E A JONES EL | short_name |
| elementary | Jordan | 079907141 | BARBARA JORDAN EL | short_name |
| elementary | Lakeview | 079907102 | LAKEVIEW EL | short_name |
| elementary | Lantern Lane | 079907115 | LANTERN LANE EL | short_name |
| elementary | Leonetti | 079907153 | DONALD LEONETTI EL | short_name |
| elementary | Lexington Creek | 079907132 | LEXINGTON CREEK EL | short_name |
| elementary | Madden | 079907151 | CAROLYN AND VERNON MADDEN EL | short_name |
| elementary | Malala | 079907156 | MALALA YOUSAFZAI | confirmed_by_user |
| elementary | Meadows | 079907110 | MEADOWS EL | confirmed_by_user |
| elementary | Mission | 079907164 | MISSION EL | confirmed_by_user |
| elementary | Neill | 079907154 | JAMES C NEILL EL | short_name |
| elementary | Oakland | 079907145 | OAKLAND EL | short_name |
| elementary | Oyster Creek | 079907138 | OYSTER CREEK EL | short_name |
| elementary | Palmer | 079907121 | PALMER EL | short_name |
| elementary | Parks | 079907146 | ROSA PARKS EL | short_name |
| elementary | Patterson | 079907155 | JAMES PATTERSON EL | short_name |
| elementary | Pecan Grove | 079907125 | PECAN GROVE EL | short_name |
| elementary | Quail Valley | 079907111 | QUAIL VALLEY EL | short_name |
| elementary | Ridgemont | 079907109 | RIDGEMONT EL | confirmed_by_user |
| elementary | Scanlan Oaks | 079907142 | SCANLAN OAKS EL | short_name |
| elementary | Schiff | 079907148 | JAN SCHIFF EL | short_name |
| elementary | Seguin | 079907149 | JUAN SEGUIN EL | short_name |
| elementary | Settlers Way | 079907120 | SETTLERS WAY EL | short_name |
| elementary | Sienna Crossing | 079907137 | SIENNA CROSSING EL | short_name |
| elementary | Sullivan | 079907152 | ANNE MCCORMICK SULLIVAN EL | short_name |
| elementary | Townewest | 079907114 | TOWNEWEST EL | short_name |
| elementary | Walker Station | 079907130 | WALKER STATION EL | short_name |
| high | Austin | 079907007 | STEPHEN F AUSTIN H S | short_name |
| high | Bush | 079907011 | GEORGE BUSH H S | short_name |
| high | Clements | 079907004 | CLEMENTS H S | short_name |
| high | Crawford | 079907018 | ALMETA CRAWFORD H S | short_name |
| high | Dulles | 079907001 | DULLES H S | short_name |
| high | Elkins | 079907006 | LAWRENCE E ELKINS H S | short_name |
| high | Hightower | 079907008 | HIGHTOWER H S | short_name |
| high | Kempner | 079907005 | KEMPNER H S | short_name |
| high | Marshall | 079907012 | THURGOOD MARSHALL H S | short_name |
| high | Ridge Point | 079907016 | RIDGE POINT H S | short_name |
| high | Travis | 079907013 | WILLIAM B TRAVIS H S | short_name |
| high | Willowridge | 079907002 | WILLOWRIDGE H S | short_name |
| middle | Baines | 079907052 | BILLY BAINES MIDDLE | short_name |
| middle | Bowie | 079907054 | JAMES BOWIE MIDDLE | short_name |
| middle | Coleman | - | - | no_tea_record |
| middle | Crockett | 079907053 | DAVID CROCKETT MIDDLE | short_name |
| middle | Dulles | 079907041 | DULLES MIDDLE | short_name |
| middle | First Colony | 079907045 | FIRST COLONY MIDDLE | short_name |
| middle | Fort Settlement | 079907051 | FORT SETTLEMENT MIDDLE | short_name |
| middle | Garcia | 079907049 | MACARIO GARCIA MIDDLE | short_name |
| middle | Hodges Bend | 079907047 | HODGES BEND MIDDLE | short_name |
| middle | Lake Olympia | 079907048 | LAKE OLYMPIA MIDDLE | short_name |
| middle | McAuliffe | 079907046 | CHRISTA MCAULIFFE MIDDLE | short_name |
| middle | Missouri City | 079907042 | MISSOURI CITY MIDDLE | short_name |
| middle | Quail Valley | 079907044 | QUAIL VALLEY MIDDLE | short_name |
| middle | Sartartia | 079907050 | SARTARTIA MIDDLE | short_name |
| middle | Sugar Land | 079907043 | SUGAR LAND MIDDLE | short_name |
| middle | Thornton | 079907055 | RONALD THORNTON MIDDLE | short_name |

**Data publication dates**

- TEA 2026 ratings and 2025-26 enrollment: published Aug. 14, 2026 (TEA 2026 Accountability Rating System page). Retrieved from TEA's live data download on Nov. 29, 2026; the file carries no separate revision date.
- FBISD 2026-27 Feeder Patterns chart: PDF created July 29, 2026.
