# Report D — Competitor Intelligence

> **Evidence status (read first):** every eBay price here is from **active listings (asking prices)** via the eBay Browse API on 2026-12-07. **Sold history (30/60/90-day units, sold prices) was not retrievable**: your eBay keyset has no Marketplace Insights access, and CompsAPI (sold data) is blocked by a Fortinet firewall on the network this research ran on. Transaction evidence is limited to lifetime `estimatedSoldQuantity` on multi-quantity listings. No item is rated BUY until sold data confirms it — see Report I for the exact searches that will.

Built from 76k+ active used listings returned across all candidate searches (2026-12-07). *Listings in sample* is how many of a seller's listings matched our candidate searches. It isn't their total store size and **isn't sales**. Feedback score is cumulative and isn't recent product-level sales.

| Seller | Feedback | Listings (sample) | Candidates | Median price | Free ship | Median age (d) | Titles w/ part # | Titles 'OEM' | Titles w/ color | Top components | Top makes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| oemusedautoparts | 111854 | 4372 | 562 | $42.54 | 100% | 4 | 7% | 10% | 27% | master_switch:1124; hvac_control:1009; sun_visor:774; headrest:436 | TOY:793; FOR:595; HON:498; GM:482 |
| partshunter203 | 96005 | 2204 | 434 | $49.97 | 100% | 36 | 5% | 68% | 5% | sun_visor:687; master_switch:677; console_lid:295; hvac_control:230 | FOR:314; HON:256; NIS:238; GM:207 |
| mta-auto-parts | 38100 | 1245 | 346 | $62.99 | 100% | 449 | 0% | 25% | 59% | hvac_control:359; master_switch:202; overhead_console:171; console_lid:149 | GM:300; FOR:228; HON:117; RAM:109 |
| fix-a-part | 16337 | 1215 | 104 | $66.45 | 100% | 184 | 0% | 0% | 83% | sun_visor:1058; master_switch:62; cupholder:46; overhead_console:44 | TOY:241; FOR:172; NIS:140; HYU:134 |
| carpartmall | 42181 | 984 | 319 | $23.23 | 100% | 50 | 25% | 61% | 5% | int_door_handle:370; master_switch:105; sun_visor:101; console_lid:63 | HON:184; FOR:182; TOY:154; GM:97 |
| godhasblessed3 | 73269 | 949 | 248 | $58.00 | 0% | 95 | 34% | 2% | 11% | cluster:332; hvac_control:286; master_switch:152; console_lid:47 | HON:224; FOR:215; GM:194; TOY:126 |
| bandrauto | 80146 | 810 | 180 | $91.00 | 100% | 40 | 96% | 0% | 0% | master_switch:219; sun_visor:199; cluster:148; ecm:40 | TOY:169; FOR:143; HON:109; ACU:79 |
| okautopartsms | 85436 | 780 | 148 | $38.00 | 0% | 35 | 12% | 12% | 38% | sun_visor:261; master_switch:152; overhead_console:75; fog_light:64 | GM:309; FOR:226; TOY:95; RAM:33 |
| butlerautorecycling | 101978 | 729 | 191 | $99.99 | 100% | 22 | 0% | 77% | 37% | hvac_control:94; console_lid:72; sun_visor:69; tail_light:56 | TOY:237; GM:209; FOR:132; JEEP:73 |
| seabreezeautopartsllc | 71286 | 704 | 176 | $25.82 | 5% | 3479 | 20% | 66% | 5% | master_switch:500; hvac_control:89; sun_visor:70; tcm:13 | TOY:106; NIS:90; FOR:86; GM:66 |
| abcrecycling.inc | 9320 | 683 | 221 | $79.40 | 100% | 531 | 7% | 45% | 1% | hvac_control:262; master_switch:124; sun_visor:108; overhead_console:51 | FOR:114; HON:79; GM:70; TOY:69 |
| aaaautoparts | 83796 | 658 | 160 | $68.40 | 100% | 112 | 0% | 60% | 49% | sun_visor:216; master_switch:165; headrest:126; hvac_control:76 | TOY:152; GM:124; FOR:106; HON:95 |
| seymourauto | 3295 | 628 | 125 | $50.00 | 100% | 104 | 0% | 0% | 0% | sun_visor:480; fog_light:44; headlight:22; master_switch:20 | HON:89; FOR:85; TOY:84; ACU:59 |
| parts4less-43 | 181038 | 565 | 103 | $54.90 | 100% | 34 | 0% | 25% | 0% | hvac_control:323; headlight:79; slide_motor:38; cluster:31 | FOR:138; HON:68; TOY:60; HYU:49 |
| 717autoparts | 8721 | 507 | 160 | $54.95 | 0% | 51 | 0% | 60% | 32% | console_lid:113; hvac_control:98; sun_visor:88; headrest:69 | FOR:109; GM:101; HON:93; TOY:64 |
| powered_by_bandr | 9237 | 505 | 129 | $98.40 | 100% | 98 | 0% | 0% | 0% | sun_visor:145; bcm:83; ecm:50; tccm:46 | GM:89; FOR:86; VW:58; TOY:49 |
| baseline4x4 | 65887 | 503 | 10 | $49.99 | 100% | 80 | 2% | 74% | 66% | master_switch:140; glove_box:118; console_lid:113; sun_visor:104 | JEEP:503 |
| lkqonline | 535228 | 486 | 179 | $82.15 | 100% | 45 | 0% | 83% | 1% | hvac_control:118; escl:77; cluster:56; master_switch:45 | NIS:88; HON:75; TOY:56; GM:49 |
| premier_parts_warehouse | 35617 | 475 | 229 | $28.00 | 98% | 52 | 0% | 95% | 0% | master_switch:151; hvac_control:76; fourwd_switch:62; overhead_console:38 | GM:107; FOR:98; TOY:58; NIS:48 |
| northverdeautosalvage | 2610 | 474 | 153 | $58.95 | 100% | 52 | 1% | 0% | 0% | sun_visor:229; master_switch:94; ext_door_handle:37; glove_box:20 | FOR:132; TOY:94; GM:68; HON:32 |
| estelavariety | 3799 | 375 | 90 | $84.99 | 100% | 133 | 0% | 90% | 94% | console_lid:321; headrest:30; overhead_console:23; cupholder:1 | HON:73; FOR:58; NIS:56; TOY:53 |
| alphahwy80 | 5107 | 335 | 155 | $63.00 | 100% | 38 | 2% | 0% | 0% | master_switch:137; sun_visor:64; hvac_control:57; headlight:35 | GM:36; FOR:30; TOY:30; HON:30 |
| aesopautoparts | 8155 | 333 | 91 | $120 | 100% | 78 | 7% | 0% | 5% | bcm:115; ecm:35; sun_visor:35; headrest:24 | TOY:76; FOR:74; JEEP:43; GM:26 |
| brushautollc | 21909 | 310 | 191 | $88.78 | 100% | 39 | 8% | 82% | 34% | sun_visor:70; hvac_control:32; cluster:30; console_lid:29 | GM:94; FOR:70; TOY:27; HON:16 |
| counselmanauto | 17307 | 309 | 126 | $52.70 | 100% | 32 | 1% | 0% | 0% | master_switch:108; sun_visor:103; overhead_console:55; ext_door_handle:16 | GM:55; TOY:52; JEEP:38; HON:37 |
| jsmithautorecycling | 34126 | 308 | 107 | $39.95 | 100% | 42 | 37% | 77% | 39% | fourwd_switch:95; master_switch:37; headrest:30; hvac_control:16 | FOR:142; GM:99; XM:14; DOD:13 |
| autocomputerwholesalers | 10319 | 306 | 133 | $59.99 | 100% | 33 | 39% | 84% | 0% | hvac_control:172; master_switch:127; amp:3; bcm:2 | TOY:49; HON:43; HYU:31; NIS:30 |
| prestigeautorecycling | 10249 | 305 | 129 | $79.00 | 22% | 279 | 97% | 29% | 16% | headrest:84; sun_visor:50; overhead_console:27; master_switch:27 | TOY:168; LEX:60; HON:36; ACU:16 |
| norbsautosalvage | 14401 | 302 | 121 | $42.00 | 1% | 236 | 1% | 0% | 1% | hvac_control:62; master_switch:50; headrest:48; ext_door_handle:38 | FOR:62; TOY:52; HON:34; GM:26 |
| qu_8632 | 28662 | 299 | 155 | $59.99 | 100% | 97 | 9% | 97% | 39% | master_switch:51; sun_visor:51; headrest:47; hvac_control:39 | FOR:87; TOY:71; HON:33; GM:16 |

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
