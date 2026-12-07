# Report D — Competitor Intelligence

> **Evidence status (read first):** every eBay price here is from **active listings (asking prices)** via the eBay Browse API on 2026-12-07. **Sold history (30/60/90-day units, sold prices) was not retrievable**: your eBay keyset has no Marketplace Insights access, and CompsAPI (sold data) is blocked by a Fortinet firewall on the network this research ran on. Transaction evidence is limited to lifetime `estimatedSoldQuantity` on multi-quantity listings. No item is rated BUY until sold data confirms it — see Report I for the exact searches that will.

Built from 76k+ active used listings returned across all candidate searches (2026-12-07). *Listings in sample* is how many of a seller's listings matched our candidate searches. It isn't their total store size and **isn't sales**. Feedback score is cumulative and isn't recent product-level sales.

| Seller | Feedback | Listings (sample) | Candidates | Median price | Free ship | Median age (d) | Titles w/ part # | Titles 'OEM' | Titles w/ color | Top components | Top makes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| oemusedautoparts | 111838 | 2173 | 206 | $37.42 | 100% | 4 | 10% | 7% | 21% | master_switch:799; hvac_control:719; sun_visor:493; console_lid:105 | TOY:505; HON:291; GM:287; FOR:260 |
| partshunter203 | 95987 | 1037 | 171 | $45.97 | 100% | 36 | 6% | 69% | 4% | master_switch:429; sun_visor:259; hvac_control:182; console_lid:109 | HON:205; GM:136; FOR:135; NIS:100 |
| mta-auto-parts | 38092 | 612 | 127 | $58.49 | 100% | 349 | 0% | 17% | 66% | hvac_control:194; overhead_console:162; master_switch:98; console_lid:95 | GM:163; FOR:107; HON:99; RAM:66 |
| okautopartsms | 85436 | 545 | 79 | $35.00 | 0% | 35 | 10% | 8% | 46% | sun_visor:223; master_switch:176; overhead_console:74; hvac_control:34 | GM:241; FOR:146; TOY:54; RAM:33 |
| carpartmall | 42175 | 503 | 132 | $21.73 | 100% | 50 | 20% | 63% | 5% | int_door_handle:228; master_switch:75; sun_visor:57; hvac_control:43 | HON:125; FOR:73; TOY:73; GM:60 |
| baseline4x4 | 65887 | 503 | 10 | $49.99 | 100% | 80 | 2% | 74% | 66% | master_switch:140; glove_box:118; console_lid:113; sun_visor:104 | JEEP:503 |
| seabreezeautopartsllc | 71286 | 489 | 102 | $27.47 | 2% | 3371 | 19% | 78% | 1% | master_switch:404; hvac_control:69; sun_visor:15; overhead_console:1 | TOY:101; NIS:67; HON:52; FOR:44 |
| butlerautorecycling | 101978 | 465 | 93 | $94.04 | 100% | 22 | 0% | 77% | 48% | hvac_control:74; console_lid:61; master_switch:61; sun_visor:57 | GM:149; TOY:134; FOR:92; JEEP:57 |
| aaaautoparts | 83793 | 412 | 96 | $66.60 | 100% | 110 | 0% | 42% | 36% | sun_visor:162; master_switch:148; hvac_control:91; third_brake:11 | TOY:132; GM:113; HON:46; FOR:35 |
| abcrecycling.inc | 9320 | 327 | 86 | $75.00 | 100% | 453 | 8% | 43% | 1% | hvac_control:165; master_switch:85; overhead_console:30; sun_visor:29 | GM:59; HON:59; JEEP:35; FOR:27 |
| godhasblessed3 | 73264 | 307 | 58 | $36.00 | 0% | 54 | 40% | 0% | 17% | hvac_control:198; master_switch:90; console_lid:18; tipm:1 | GM:101; HON:86; FOR:63; TOY:22 |
| premier_parts_warehouse | 35615 | 270 | 104 | $25.00 | 100% | 51 | 0% | 94% | 0% | master_switch:115; hvac_control:55; overhead_console:29; headlight_switch:25 | GM:87; FOR:45; TOY:31; NIS:17 |
| dmw_resale | 10398 | 267 | 64 | $21.00 | 92% | 31 | 20% | 100% | 0% | master_switch:224; sun_visor:39; fourwd_switch:3; hvac_control:1 | FOR:61; GM:57; NIS:42; TOY:32 |
| parts4less-43 | 181038 | 259 | 45 | $39.39 | 100% | 32 | 0% | 13% | 0% | hvac_control:254; master_switch:2; glove_box:2; cupholder:1 | FOR:61; JEEP:43; HON:29; NIS:24 |
| zrw_wholesale | 12048 | 242 | 65 | $21.00 | 100% | 39 | 16% | 100% | 0% | master_switch:191; sun_visor:47; hvac_control:2; fourwd_switch:2 | FOR:53; GM:36; TOY:34; HYU:29 |
| foreignaut | 72361 | 227 | 41 | $24.00 | 0% | 465 | 0% | 0% | 0% | hvac_control:184; sun_visor:43 | HON:51; SUB:46; JEEP:38; GM:18 |
| fix-a-part | 16337 | 227 | 25 | $56.95 | 100% | 184 | 0% | 0% | 89% | sun_visor:209; overhead_console:14; master_switch:3; console_lid:1 | NIS:59; HON:53; TOY:38; FOR:29 |
| northverdeautosalvage | 2609 | 213 | 61 | $55.41 | 100% | 5 | 0% | 0% | 1% | sun_visor:111; master_switch:69; glove_box:12; overhead_console:9 | GM:55; FOR:52; TOY:37; HON:19 |
| bandrauto | 80142 | 205 | 32 | $91.00 | 100% | 38 | 99% | 0% | 0% | master_switch:142; sun_visor:41; int_door_handle:14; overhead_console:6 | HON:58; ACU:33; TOY:23; DOD:21 |
| alphahwy80 | 5107 | 200 | 94 | $58.50 | 100% | 44 | 3% | 0% | 0% | master_switch:84; hvac_control:61; sun_visor:28; overhead_console:11 | GM:37; HON:25; FOR:21; TOY:20 |
| 717autoparts | 8721 | 197 | 57 | $53.95 | 0% | 43 | 1% | 57% | 26% | hvac_control:67; console_lid:43; sun_visor:32; master_switch:25 | HON:56; GM:54; FOR:33; NIS:26 |
| autocomputerwholesalers | 10319 | 191 | 74 | $59.99 | 100% | 33 | 38% | 82% | 0% | hvac_control:110; master_switch:81 | HON:32; TOY:24; FOR:22; AUD:19 |
| blacktopautoparts | 25429 | 183 | 51 | $29.19 | 100% | 12 | 1% | 97% | 34% | master_switch:104; sun_visor:63; hvac_control:15; XM-CAP-FORD:1 | FOR:71; JEEP:28; NIS:20; GM:20 |
| seymourauto | 3292 | 182 | 30 | $50.00 | 100% | 174 | 0% | 0% | 0% | sun_visor:159; master_switch:10; ext_door_handle:10; fourwd_switch:2 | HON:64; TOY:31; SUB:27; GM:17 |
| estelavariety | 3799 | 174 | 31 | $80.74 | 100% | 207 | 0% | 89% | 94% | console_lid:150; overhead_console:22; cupholder:2 | HON:58; FOR:36; TOY:31; GM:28 |
| jsmithautorecycling | 34126 | 159 | 55 | $39.95 | 100% | 46 | 40% | 83% | 40% | fourwd_switch:35; master_switch:33; hvac_control:17; console_lid:15 | GM:66; FOR:66; XM:14; NIS:4 |
| discountautoparts1inc | 23483 | 158 | 53 | $23.99 | 100% | 144 | 0% | 0% | 0% | master_switch:86; hvac_control:71; fourwd_switch:1 | DOD:23; TOY:22; FOR:21; HON:17 |
| transwestauto_ut | 4131 | 156 | 70 | $86.15 | 100% | 143 | 3% | 76% | 28% | hvac_control:76; overhead_console:27; sun_visor:26; master_switch:26 | GM:36; TOY:30; HON:19; JEEP:15 |
| a1autopa814 | 33473 | 156 | 90 | $62.29 | 100% | 173 | 1% | 37% | 5% | hvac_control:75; master_switch:29; overhead_console:17; sun_visor:16 | GM:41; HON:29; FOR:17; DOD:10 |
| centercapsnet | 103268 | 156 | 13 | $17.77 | 1% | 262 | 38% | 99% | 22% | center_cap:59; XM-CAP-HON:25; XM-CAP-TOY:24; XM-CAP-FORD:17 | XM:97; FOR:18; TOY:18; GM:14 |

## What the data says about strategies
- **Volume recyclers** (oemusedautoparts, partshunter203, carpartmall, premier_parts_warehouse, dmw_resale) list thousands of switches and visors at $20–45 with free shipping and young listings (median age 4–50 days). They're dismantlers running inventory software. Don't try to beat them on commodity switches for common sedans.
- **Premium-priced recyclers** (butlerautorecycling, aaaautoparts, abcrecycling.inc, mta-auto-parts) ask 2–3x more ($66–$94 medians) with condition banners ("⚠️WORN⚠️", "OEM OE WTY"). mta-auto-parts' listings are old (median ~350 days), which suggests over-pricing and slow turnover. Use their asks as ceilings, not targets.
- **Specialists:** baseline4x4 has 503 Jeep-only listings and puts color in 66% of titles. Make- and enthusiast-focused stores show color/trim in titles far more often than volume recyclers do.
- **Weak points you can exploit:**
  1. **Part numbers are rarely in titles** (0–20% for most big sellers; godhasblessed3 at 40% is the exception). Put the OEM number plus the interchange numbers in the title and item specifics.
  2. **Color/trim is missing from most volume titles** (~0–21%). For visors, lids and overhead consoles, color is what the buyer searches for.
  3. **Photos and condition grading** are templated at the big shops. A one-person seller can show the exact latch, hinge and fabric close-ups.
  4. **Some sellers don't offer free shipping** (okautopartsms, seabreezeautopartsllc, godhasblessed3: 0–2%). Free shipping helps placement on low-weight items.
- **Replicable by one person:** pick 3–4 vehicle families (Toyota trucks/SUVs, Ford trucks, Ram, Jeep). Stock color-specific interior parts, list with part number + color + trim, and match the recyclers' free-shipping norm.
- **Not observable via API:** sell-through per seller, seller-level sold counts, and returns. Terapeak's "Sellers" tab can show top sellers by sold units for each search (Report I).
