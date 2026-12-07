# Report B — Top 100 Small OEM Components (ranked)

> **Evidence status (read first):** every eBay price here is from **active listings (asking prices)** via the eBay Browse API on 2026-12-07. **Sold history (30/60/90-day units, sold prices) was not retrievable**: your eBay keyset has no Marketplace Insights access, and CompsAPI (sold data) is blocked by a Fortinet firewall on the network this research ran on. Transaction evidence is limited to lifetime `estimatedSoldQuantity` on multi-quantity listings. No item is rated BUY until sold data confirms it — see Report I for the exact searches that will.

Rows 1–50 are CONDITIONAL BUY; the rest are RESEARCH REQUIRED (economics look viable but evidence is thin, or there's risk). **No row is BUY**, because no sold data was available.
Column notes: *Active* = used listings with EXACT fitment for that generation (sample capped at 200 per query). *Median ask* = median asking price of those listings.
*Exp. sale* = Realistic sale price = 85% of median ACTIVE asking price (sold data unavailable on this network). Conservative = min(p25, 70% of median). Optimistic = median. *Aftermarket* = best-selling new substitute (lifetime units sold at its price). Net = after fees (13.6% FVF on item+ship+tax and $0.4/order), free-shipping label, packaging, return reserve, $2.5 visit overhead and 6% yard tax.
30/60/90-day sold units are **not available** (Report I).

| # | Vehicle | Component | OEM part # (title-mined, unverified) | Active | Sellers | Median ask | Exp. sale | Aftermarket | AM pressure | Yard $ | Ship | Net cons/real/opt | ROI | Max pay | Min | Return risk | Score | Confidence | Class |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Honda Pilot 2009-2015 | Center console lid / armrest |  | 37 | 26 | $110 | $93.50 | 545 sold @ $28.99 | HIGH | $8.00 | $11.75 | $38.96 / $52.59 / $66.21 | 479% | $28.80 | 5 | low | 95.3 | MEDIUM-LOW | CONDITIONAL BUY |
| 2 | Mazda MX-5 Miata 2006-2015 | Sun visor | (no repeated token) | 86 | 41 | $110 | $93.42 | 268 sold @ $88.55 | MODERATE | $7.00 | $10.25 | $41.46 / $55.08 / $68.69 | 555% | $29.48 | 4 | low | 89.5 | MEDIUM-LOW | CONDITIONAL BUY |
| 3 | Toyota 4Runner 2003-2009 | Center console lid / armrest | 58908-32050 (x4); 58905-35091 (x4); 58905-35100 (x2) | 45 | 22 | $93.99 | $69.99 | 464 sold @ $10.27 | HIGH | $8.00 | $11.75 | $29.70 / $33.17 / $52.99 | 302% | $19.65 | 5 | low | 86.6 | MEDIUM-LOW | CONDITIONAL BUY |
| 4 | Ford F-150 2015-2020 | Center console lid / armrest |  | 73 | 37 | $150 | $128 | 3 sold @ $56.99 | LOW/UNKNOWN | $8.00 | $11.75 | $31.53 / $80.66 / $99.25 | 735% | $42.05 | 5 | low | 86.1 | MEDIUM-LOW | CONDITIONAL BUY |
| 5 | Toyota Camry 2012-2014 | Center console lid / armrest | 58920-06011 (x2) | 30 | 20 | $99.99 | $84.99 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $33.17 / $45.56 / $57.95 | 415% | $25.49 | 5 | low | 86.0 | MEDIUM-LOW | CONDITIONAL BUY |
| 6 | Honda Element 2003-2011 | Sun visor |  | 19 | 15 | $86.10 | $73.18 | none seen | LOW/UNKNOWN | $7.00 | $10.25 | $27.70 / $38.37 / $49.03 | 387% | $21.60 | 4 | low | 85.0 | LOW | CONDITIONAL BUY |
| 7 | Toyota Sienna 2011-2020 | Sliding door handle (minivan) | 69080-08031 (x2) | 36 | 25 | $100 | $85.00 | 3 sold @ $20.89 | LOW/UNKNOWN | $6.00 | $6.25 | $37.27 / $49.69 / $61.32 | 561% | $26.44 | 12 | med | 84.0 | MEDIUM-LOW | CONDITIONAL BUY |
| 8 | Ford Explorer 2011-2019 | Center console lid / armrest |  | 71 | 45 | $94.48 | $80.31 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $29.99 / $41.69 / $53.40 | 380% | $23.67 | 5 | low | 83.9 | MEDIUM-LOW | CONDITIONAL BUY |
| 9 | Ford F-250/F-350 Super Duty 2008-2016 | Center console lid / armrest |  | 11 | 9 | $150 | $127 | 198 sold @ $604 | MODERATE | $8.00 | $11.75 | $16.66 / $80.66 / $99.24 | 735% | $42.05 | 5 | low | 83.9 | LOW | CONDITIONAL BUY |
| 10 | Honda CR-V 2012-2016 | Sun visor |  | 178 | 69 | $84.99 | $72.24 | 27 sold @ $67.78 | LOW/UNKNOWN | $7.00 | $10.25 | $27.06 / $37.59 / $48.12 | 379% | $21.23 | 4 | low | 83.7 | MEDIUM-LOW | CONDITIONAL BUY |
| 11 | Jeep Grand Cherokee 2011-2021 | Center console lid / armrest |  | 96 | 62 | $89.99 | $76.49 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $27.39 / $38.54 / $49.69 | 351% | $22.18 | 5 | low | 82.5 | MEDIUM-LOW | CONDITIONAL BUY |
| 12 | Toyota Tacoma 2005-2015 | Overhead console |  | 92 | 64 | $98.97 | $84.12 | 8 sold @ $66.66 | LOW/UNKNOWN | $10.00 | $10.25 | $30.58 / $42.54 / $54.50 | 325% | $25.07 | 6 | low-med | 82.0 | MEDIUM-LOW | CONDITIONAL BUY |
| 13 | Ram 1500 2009-2018 | Center console lid / armrest | (no repeated token) | 64 | 45 | $135 | $115 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $49.69 / $70.14 / $86.86 | 639% | $37.08 | 5 | low | 82.0 | MEDIUM-LOW | CONDITIONAL BUY |
| 14 | Dodge Challenger 2008-2014 | Sun visor |  | 198 | 108 | $90.15 | $76.63 | none seen | LOW/UNKNOWN | $7.00 | $10.25 | $30.04 / $41.21 / $52.38 | 415% | $22.94 | 4 | low | 81.7 | MEDIUM-LOW | CONDITIONAL BUY |
| 15 | Toyota Tundra 2007-2013 | Center console lid / armrest |  | 18 | 14 | $85.71 | $72.85 | 2 sold @ $157 | LOW/UNKNOWN | $8.00 | $11.75 | $20.79 / $35.54 / $46.15 | 324% | $20.76 | 5 | low | 80.8 | LOW | CONDITIONAL BUY |
| 16 | Dodge Ram 1500 2002-2008 | Center console lid / armrest |  | 94 | 43 | $84.97 | $72.22 | 23 sold @ $35.49 | LOW/UNKNOWN | $8.00 | $11.75 | $24.49 / $35.02 / $45.54 | 319% | $20.52 | 5 | low | 80.7 | MEDIUM-LOW | CONDITIONAL BUY |
| 17 | Jeep Wrangler 1997-2006 | Center console lid / armrest |  | 13 | 7 | $170 | $144 | 2 sold @ $46.70 | LOW/UNKNOWN | $8.00 | $11.75 | $73.64 / $94.70 / $116 | 862% | $48.67 | 5 | low | 80.5 | LOW | CONDITIONAL BUY |
| 18 | Lexus GX470 2003-2009 | Sun visor | 74348-34010 (x7) | 146 | 59 | $79.70 | $67.75 | 4 sold @ $204 | LOW/UNKNOWN | $7.00 | $10.25 | $24.00 / $33.88 / $43.75 | 341% | $19.48 | 4 | low | 80.3 | MEDIUM-LOW | CONDITIONAL BUY |
| 19 | Lexus GX470 2003-2009 | Master power window switch (driver) | 84040-48140 (x7); 84040-60072 (x2) | 24 | 18 | $89.99 | $76.49 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $20.05 / $33.34 / $44.22 | 181% | $23.23 | 6 | low-med | 79.8 | MEDIUM-LOW | CONDITIONAL BUY |
| 20 | Toyota Tacoma 2005-2015 | Glove box assembly/door |  | 54 | 20 | $146 | $124 | 5 sold @ $39.09 | LOW/UNKNOWN | $22.00 | $26.00 | $28.74 / $46.84 / $64.94 | 181% | $33.10 | 8 | low | 78.1 | MEDIUM-LOW | CONDITIONAL BUY |
| 21 | Toyota Tacoma 2005-2015 | OEM jack / tool kit | 09111-04040 (x2) | 29 | 10 | $171 | $145 | 43 sold @ $110 | LOW/UNKNOWN | $12.00 | $16.50 | $65.23 / $86.41 / $108 | 568% | $46.76 | 3 | low | 78.1 | MEDIUM-LOW | CONDITIONAL BUY |
| 22 | Honda (multi)  | Auto-dimming rearview mirror (HomeLink/compass) |  | 59 | 41 | $99.99 | $84.99 | none seen | LOW/UNKNOWN | $15.00 | $10.25 | $18.48 / $35.39 / $47.03 | 192% | $24.19 | 3 | med | 77.8 | MEDIUM | CONDITIONAL BUY |
| 23 | Honda Pilot 2009-2015 | Master power window switch (driver) | 35750-SZA-A31 (x22) | 119 | 71 | $84.54 | $71.86 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $19.39 / $29.61 / $39.83 | 161% | $21.47 | 6 | low-med | 77.5 | MEDIUM | CONDITIONAL BUY |
| 24 | Ford F-150 2015-2020 | Third brake light (CHMSL) | FL34-13A613-AM (x6); FL3Z-13A613-C (x4); FL34-13A613-BG (x2) | 95 | 61 | $79.99 | $67.99 | 48 sold @ $49.85 | LOW/UNKNOWN | $10.00 | $10.25 | $19.87 / $29.54 / $39.21 | 225% | $18.93 | 8 | low-med | 76.8 | MEDIUM-LOW | CONDITIONAL BUY |
| 25 | Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Sun visor | 15798461 (x3) | 162 | 56 | $64.61 | $54.92 | 12 sold @ $69.99 | LOW/UNKNOWN | $7.00 | $10.25 | $15.28 / $23.28 / $31.29 | 235% | $10.10 | 4 | low | 76.6 | MEDIUM-LOW | CONDITIONAL BUY |
| 26 | Ram 1500 2009-2018 | Overhead console | 68105822AB (x6); 68105821AB (x4) | 101 | 55 | $79.99 | $67.99 | 46 sold @ $28.49 | LOW/UNKNOWN | $10.00 | $10.25 | $16.86 / $29.54 / $39.21 | 225% | $18.93 | 6 | low-med | 76.6 | MEDIUM-LOW | CONDITIONAL BUY |
| 27 | Toyota Highlander 2008-2013 | Sun visor | 74320-48500 (x4); 74320-48490 (x2); 74320-48170 (x2) | 173 | 70 | $80.00 | $55.33 | 119 sold @ $22.99 | HIGH | $7.00 | $10.25 | $23.62 / $23.62 / $44.00 | 238% | $10.42 | 4 | low | 76.5 | MEDIUM-LOW | CONDITIONAL BUY |
| 28 | Toyota RAV4 2006-2012 | Spare tire cover | (no repeated token) | 10 | 9 | $223 | $189 | 12 sold @ $36.71 | LOW/UNKNOWN | $14.00 | $67.00 | $40.52 / $68.12 / $95.71 | 393% | $39.13 | 3 | low | 76.1 | LOW | CONDITIONAL BUY |
| 29 | Ford Mustang 2005-2009 | Center console lid / armrest |  | 26 | 21 | $75.74 | $64.38 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $19.15 / $28.54 / $37.92 | 260% | $16.05 | 5 | low | 75.5 | MEDIUM-LOW | CONDITIONAL BUY |
| 30 | Toyota RAV4 2013-2018 | Sun visor | 74348-33040 (x2) | 113 | 40 | $66.60 | $56.61 | 39 sold @ $115 | LOW/UNKNOWN | $7.00 | $10.25 | $10.34 / $24.68 / $32.93 | 249% | $11.42 | 4 | low | 75.4 | MEDIUM-LOW | CONDITIONAL BUY |
| 31 | Chevrolet Camaro 2010-2015 | Center console lid / armrest | (no repeated token) | 31 | 20 | $70.99 | $60.34 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $15.69 / $25.20 / $34.00 | 230% | $12.91 | 5 | low | 75.4 | MEDIUM-LOW | CONDITIONAL BUY |
| 32 | Honda Accord 2008-2012 | Center console lid / armrest |  | 37 | 24 | $70.00 | $59.50 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $15.84 / $24.51 / $33.18 | 223% | $12.25 | 5 | low | 75.1 | MEDIUM-LOW | CONDITIONAL BUY |
| 33 | Mercedes-Benz ML W163 1998-2005 | Cup holder | (no repeated token) | 16 | 6 | $65.99 | $56.09 | 5 sold @ $11.71 | LOW/UNKNOWN | $3.00 | $6.25 | $24.32 / $32.49 / $40.67 | 572% | $14.79 | 6 | low | 75.1 | LOW | CONDITIONAL BUY |
| 34 | Chevrolet/GMC Tahoe/Suburban/Yukon 2007-2014 | Center console lid / armrest | (no repeated token) | 118 | 75 | $80.37 | $56.14 | 51 sold @ $37.43 | HIGH | $8.00 | $11.75 | $16.66 / $21.74 / $41.74 | 198% | $9.64 | 5 | low | 74.9 | MEDIUM | CONDITIONAL BUY |
| 35 | Chevrolet/GMC Tahoe/Suburban/Yukon 2000-2006 | Sun visor | 15269592 (x2) | 149 | 61 | $69.00 | $58.65 | none seen | LOW/UNKNOWN | $7.00 | $10.25 | $17.82 / $26.37 / $34.91 | 266% | $13.01 | 4 | low | 74.8 | MEDIUM-LOW | CONDITIONAL BUY |
| 36 | Jeep Wrangler 1997-2006 | Sun visor |  | 112 | 50 | $69.97 | $55.41 | 67 sold @ $21.99 | HIGH | $7.00 | $10.25 | $18.38 / $23.69 / $35.71 | 239% | $10.48 | 4 | low | 74.7 | MEDIUM-LOW | CONDITIONAL BUY |
| 37 | Ford F-250/F-350 Super Duty 1999-2007 | Sun visor |  | 177 | 71 | $60.00 | $51.00 | 218 sold @ $200 | MODERATE | $7.00 | $10.25 | $12.62 / $20.05 / $27.48 | 202% | $7.05 | 4 | low | 74.3 | MEDIUM-LOW | CONDITIONAL BUY |
| 38 | Chevrolet/GMC Silverado/Sierra 1500 2014-2018 | Center console lid / armrest | 22881398 (x4) | 59 | 38 | $67.00 | $56.95 | 15 sold @ $44.33 | LOW/UNKNOWN | $8.00 | $11.75 | $2.61 / $22.40 / $30.70 | 204% | $10.27 | 5 | low | 72.7 | MEDIUM-LOW | CONDITIONAL BUY |
| 39 | Mercedes-Benz ML W164 2006-2011 | Cup holder | A1646800314 (x6); 1646800314 (x5); A1646801714 (x2); 1646801 | 176 | 30 | $49.59 | $42.15 | none seen | LOW/UNKNOWN | $3.00 | $6.25 | $14.84 / $20.98 / $27.12 | 369% | $3.92 | 6 | low | 71.1 | MEDIUM-LOW | CONDITIONAL BUY |
| 40 | Toyota (multi)  | Auto-dimming rearview mirror (HomeLink/compass) |  | 195 | 130 | $99.88 | $84.90 | none seen | LOW/UNKNOWN | $15.00 | $10.25 | $12.12 / $35.32 / $46.94 | 192% | $24.16 | 3 | med | 70.4 | MEDIUM-LOW | CONDITIONAL BUY |
| 41 | Acura MDX 2007-2013 | Master power window switch (driver) | 35750-STX-A01 (x6) | 162 | 83 | $77.99 | $66.29 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $15.69 / $25.12 / $34.55 | 137% | $19.35 | 6 | low-med | 70.1 | MEDIUM-LOW | CONDITIONAL BUY |
| 42 | Dodge Ram 1500 2002-2008 | Overhead console | (no repeated token) | 133 | 74 | $69.00 | $58.65 | 14 sold @ $19.99 | LOW/UNKNOWN | $10.00 | $10.25 | $7.38 / $22.01 / $30.35 | 168% | $11.90 | 6 | low-med | 69.9 | MEDIUM | CONDITIONAL BUY |
| 43 | Ford F-250/F-350 Super Duty 2008-2016 | Overhead console | 7L1A-13D776-C (x9); 9L3Z-15B691-DA (x3) | 173 | 83 | $71.99 | $61.19 | 8 sold @ $192 | LOW/UNKNOWN | $10.00 | $10.25 | $15.04 / $24.06 / $32.76 | 184% | $13.83 | 6 | low-med | 69.8 | MEDIUM | CONDITIONAL BUY |
| 44 | Honda Accord 2003-2007 | Climate/heater control panel | (no repeated token) | 50 | 31 | $121 | $103 | none seen | LOW/UNKNOWN | $28.00 | $10.25 | $-25.72 / $35.29 / $49.34 | 110% | $30.65 | 15 | med | 69.6 | MEDIUM-LOW | CONDITIONAL BUY |
| 45 | Nissan Frontier/Xterra 2005-2015 | Overhead console |  | 49 | 38 | $69.95 | $59.46 | none seen | LOW/UNKNOWN | $10.00 | $10.25 | $11.62 / $22.66 / $31.12 | 173% | $12.51 | 6 | low-med | 69.4 | MEDIUM-LOW | CONDITIONAL BUY |
| 46 | Honda CR-V 2012-2016 | Master power window switch (driver) | (no repeated token) | 169 | 66 | $72.12 | $61.30 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $12.38 / $21.10 / $29.82 | 115% | $16.04 | 6 | low-med | 68.6 | MEDIUM-LOW | CONDITIONAL BUY |
| 47 | Toyota Tacoma 2005-2015 | Climate/heater control panel | (no repeated token) | 155 | 72 | $160 | $136 | none seen | LOW/UNKNOWN | $28.00 | $10.25 | $42.48 / $61.09 / $79.69 | 190% | $42.81 | 15 | med | 66.9 | MEDIUM-LOW | CONDITIONAL BUY |
| 48 | Honda CR-V 2002-2006 | Cargo floor / picnic table |  | 8 | 6 | $140 | $119 | none seen | LOW/UNKNOWN | $10.00 | $50.00 | $13.93 / $31.27 / $48.62 | 239% | $19.75 | 2 | low | 65.2 | LOW | CONDITIONAL BUY |
| 49 | Jeep Wrangler 2007-2018 | Center console lid / armrest | 68197652AA (x6); 68089579AD (x2) | 134 | 17 | $69.99 | $59.49 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $15.83 / $24.50 / $33.17 | 223% | $12.25 | 5 | low | 64.9 | MEDIUM-LOW | CONDITIONAL BUY |
| 50 | Mazda MX-5 Miata 2006-2015 | Master power window switch (driver) | NH19-66-350 (x3); NE51-66-350 (x2) | 25 | 11 | $94.89 | $80.66 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $11.98 / $36.70 / $48.17 | 199% | $24.81 | 6 | low-med | 62.7 | MEDIUM-LOW | CONDITIONAL BUY |
| 51 | Dodge Challenger 2008-2014 | Center console lid / armrest |  | 2 | 2 | $140 | $119 | 10 sold @ $36.99 | LOW/UNKNOWN | $8.00 | $11.75 | $42.05 / $73.55 / $90.88 | 670% | $38.70 | 5 | low | 81.6 | VERY LOW | RESEARCH REQUIRED |
| 52 | Volkswagen Jetta/Golf/GTI Mk4 1999-2005 | Cup holder | (no repeated token) | 4 | 4 | $101 | $85.99 | 41 sold @ $49.90 | LOW/UNKNOWN | $3.00 | $6.25 | $44.65 / $57.18 / $69.71 | 1007% | $28.47 | 6 | low | 77.9 | VERY LOW | RESEARCH REQUIRED |
| 53 | Toyota Prius 2010-2015 | Shift knob (manual/enthusiast) | 33504-20120 (x2) | 28 | 25 | $47.49 | $35.00 | 737 sold @ $14.95 | HIGH | $4.00 | $6.25 | $13.31 / $14.76 / $25.08 | 219% | $0.00 | 2 | low | 77.6 | MEDIUM-LOW | RESEARCH REQUIRED |
| 54 | Ford Mustang 2005-2009 | Sun visor | 4U5A-00014-AB (x3) | 161 | 65 | $56.95 | $48.41 | 119 sold @ $32.99 | MODERATE | $7.00 | $10.25 | $7.66 / $17.91 / $24.96 | 181% | $5.03 | 4 | low | 74.3 | MEDIUM-LOW | RESEARCH REQUIRED |
| 55 | Toyota 4Runner 2003-2009 | Sun visor | 74304-35010 (x7); 74348-34010 (x5); 74303-35010 (x5); 74310- | 174 | 58 | $60.86 | $49.99 | 88 sold @ $26.54 | HIGH | $7.00 | $10.25 | $13.11 / $19.21 / $28.19 | 194% | $6.26 | 4 | low | 73.9 | MEDIUM-LOW | RESEARCH REQUIRED |
| 56 | Lexus RX330/RX350 2004-2009 | Sun visor | 74348-12040 (x2) | 184 | 72 | $60.11 | $48.01 | 168 sold @ $23.32 | HIGH | $7.00 | $10.25 | $12.68 / $17.58 / $27.57 | 177% | $4.72 | 4 | low | 73.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 57 | Honda CR-V 2007-2011 | Cargo cover (retractable) |  | 1 | 1 | $189 | $161 | 274 sold @ $59.99 | HIGH | $14.00 | $50.00 | $37.99 / $61.40 / $84.80 | 354% | $35.96 | 2 | low | 72.9 | VERY LOW | RESEARCH REQUIRED |
| 58 | Nissan Altima 2007-2012 | Center console lid / armrest | 96920-JA04C (x2) | 97 | 44 | $55.00 | $46.75 | 39 sold @ $11.65 | LOW/UNKNOWN | $8.00 | $11.75 | $7.16 / $13.98 / $20.79 | 127% | $2.32 | 5 | low | 72.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 59 | Toyota Tundra 2007-2013 | Interior door handle | (no repeated token) | 35 | 19 | $59.00 | $41.40 | 93 sold @ $27.60 | HIGH | $6.00 | $6.25 | $12.64 / $17.93 / $32.46 | 202% | $4.05 | 8 | low | 72.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 60 | Honda Civic 2006-2011 | Center console lid / armrest | (no repeated token) | 112 | 39 | $64.80 | $49.49 | 643 sold @ $23.50 | HIGH | $8.00 | $11.75 | $12.83 / $16.24 / $28.88 | 148% | $4.45 | 5 | low | 71.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 61 | Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Third brake light (CHMSL) | 25890530 (x2) | 23 | 16 | $79.99 | $48.86 | 2181 sold @ $19.80 | HIGH | $10.00 | $10.25 | $14.12 / $14.12 / $39.21 | 108% | $4.46 | 8 | low-med | 71.0 | MEDIUM-LOW | RESEARCH REQUIRED |
| 62 | Toyota Camry 2012-2014 | Sun visor | 74320-06610 (x3) | 185 | 71 | $51.00 | $43.35 | 34 sold @ $21.99 | LOW/UNKNOWN | $7.00 | $10.25 | $6.35 / $13.73 / $20.05 | 138% | $1.09 | 4 | low | 70.8 | MEDIUM-LOW | RESEARCH REQUIRED |
| 63 | Dodge/Chrysler Grand Caravan/Town & Country 2008-2016 | Totally Integrated Power Module (TIPM) | 68105507AD (x13); 68105507AC (x13); 68244884AA (x9); 6810550 | 50 | 29 | $170 | $145 | 35 sold @ $110 | LOW/UNKNOWN | $16.00 | $12.75 | $46.43 / $63.69 / $80.95 | 327% | $38.04 | 15 | high | 70.3 | MEDIUM-LOW | RESEARCH REQUIRED |
| 64 | Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | 4WD selector switch | 20945129 (x5); 20922511 (x3); 26128584 (x2); 25810643 (x2);  | 136 | 70 | $51.62 | $43.88 | 47 sold @ $11.99 | LOW/UNKNOWN | $8.00 | $6.25 | $6.06 / $15.66 / $21.67 | 143% | $3.91 | 6 | med | 70.3 | MEDIUM-LOW | RESEARCH REQUIRED |
| 65 | Subaru Forester 2009-2013 | Sun visor |  | 178 | 56 | $56.32 | $47.87 | 13 sold @ $19.38 | LOW/UNKNOWN | $7.00 | $10.25 | $10.49 / $17.46 / $24.44 | 176% | $4.61 | 4 | low | 70.3 | MEDIUM-LOW | RESEARCH REQUIRED |
| 66 | Subaru Outback/Legacy 2010-2014 | Center console lid / armrest | (no repeated token) | 66 | 39 | $60.97 | $51.82 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $10.62 / $18.17 / $25.72 | 165% | $6.27 | 5 | low | 69.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 67 | Chevrolet/GMC Tahoe/Suburban/Yukon 2007-2014 | Overhead console | 15911049 (x4); 15853948 (x4); 25835387 (x3); 25977641 (x2) | 141 | 67 | $59.99 | $50.99 | 3 sold @ $50.95 | LOW/UNKNOWN | $10.00 | $10.25 | $8.59 / $15.84 / $23.09 | 121% | $6.08 | 6 | low-med | 69.0 | MEDIUM | RESEARCH REQUIRED |
| 68 | Nissan Altima 2007-2012 | Sun visor | 96401-3TA2A (x4); 96400-ZX00A (x2) | 180 | 47 | $52.20 | $44.37 | 13 sold @ $69.20 | LOW/UNKNOWN | $7.00 | $10.25 | $8.11 / $14.57 / $21.04 | 147% | $1.88 | 4 | low | 68.7 | MEDIUM-LOW | RESEARCH REQUIRED |
| 69 | Honda CR-V 2002-2006 | Master power window switch (driver) | 35750-S9A-C020 (x3); 35750-S9A-409 (x3) | 140 | 72 | $69.98 | $59.48 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $11.17 / $19.63 / $28.09 | 107% | $14.65 | 6 | low-med | 68.6 | MEDIUM-LOW | RESEARCH REQUIRED |
| 70 | Toyota Tacoma 2005-2015 | Center console lid / armrest |  | 59 | 43 | $55.79 | $47.42 | 11 sold @ $15.95 | LOW/UNKNOWN | $8.00 | $11.75 | $7.62 / $14.53 / $21.44 | 132% | $2.84 | 5 | low | 68.5 | MEDIUM-LOW | RESEARCH REQUIRED |
| 71 | Toyota Camry 2007-2011 | Center console lid / armrest | 58905-06200 (x2) | 131 | 69 | $60.00 | $51.00 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $10.06 / $17.49 / $24.92 | 159% | $5.63 | 5 | low | 68.4 | MEDIUM-LOW | RESEARCH REQUIRED |
| 72 | Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Center console lid / armrest |  | 114 | 74 | $70.55 | $44.99 | 468 sold @ $20.69 | HIGH | $8.00 | $11.75 | $12.52 / $12.52 / $33.63 | 114% | $0.95 | 5 | low | 68.4 | MEDIUM-LOW | RESEARCH REQUIRED |
| 73 | Jeep Wrangler 2007-2018 | Sun visor | (no repeated token) | 200 | 25 | $49.99 | $42.49 | 559 sold @ $27.50 | HIGH | $7.00 | $10.25 | $6.83 / $13.02 / $19.21 | 131% | $0.42 | 4 | low | 67.7 | MEDIUM-LOW | RESEARCH REQUIRED |
| 74 | Chrysler/Dodge 300/Charger/Magnum 2005-2010 | Center console lid / armrest |  | 28 | 18 | $50.98 | $43.33 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $4.84 / $11.16 / $17.47 | 102% | $0.00 | 5 | low | 67.2 | MEDIUM-LOW | RESEARCH REQUIRED |
| 75 | Dodge Challenger 2008-2014 | Master power window switch (driver) |  | 184 | 69 | $64.80 | $55.08 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $1.85 / $16.09 / $23.92 | 87% | $11.31 | 6 | low-med | 67.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 76 | Ford F-150 2009-2014 | Sun visor | BU5A-00014-DA (x2) | 163 | 69 | $50.00 | $42.50 | 9 sold @ $45.00 | LOW/UNKNOWN | $7.00 | $10.25 | $2.71 / $13.03 / $19.22 | 131% | $0.42 | 4 | low | 66.9 | MEDIUM-LOW | RESEARCH REQUIRED |
| 77 | Ford Expedition 2003-2006 | Overhead console |  | 88 | 67 | $58.00 | $49.30 | 34 sold @ $9.89 | LOW/UNKNOWN | $10.00 | $10.25 | $6.98 / $14.48 / $21.49 | 111% | $4.79 | 6 | low-med | 66.8 | MEDIUM | RESEARCH REQUIRED |
| 78 | Chevrolet Camaro 2010-2015 | Sun visor | 24409340 (x2); 24409339 (x2) | 188 | 75 | $50.52 | $42.94 | 1 sold @ $20.99 | LOW/UNKNOWN | $7.00 | $10.25 | $7.14 / $13.39 / $19.65 | 135% | $0.77 | 4 | low | 66.5 | MEDIUM-LOW | RESEARCH REQUIRED |
| 79 | Toyota RAV4 2006-2012 | Sun visor | 74320-42501 (x5) | 174 | 59 | $47.27 | $40.18 | 24 sold @ $24.65 | LOW/UNKNOWN | $7.00 | $10.25 | $5.26 / $11.11 / $16.97 | 112% | $0.00 | 4 | low | 66.4 | MEDIUM-LOW | RESEARCH REQUIRED |
| 80 | Lexus RX330/RX350 2004-2009 | Master power window switch (driver) | 84040-48140 (x13); 04040-48140 (x6); 84040-48080 (x3) | 109 | 68 | $67.45 | $57.33 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $8.49 / $17.90 / $26.05 | 97% | $13.02 | 6 | low-med | 65.9 | MEDIUM-LOW | RESEARCH REQUIRED |
| 81 | Honda CR-V 2007-2011 | Master power window switch (driver) | 35750-SWA-A01 (x3) | 130 | 81 | $69.99 | $59.49 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $11.18 / $19.64 / $28.10 | 107% | $14.66 | 6 | low-med | 65.8 | MEDIUM-LOW | RESEARCH REQUIRED |
| 82 | Chevrolet Camaro 2010-2015 | Master power window switch (driver) | 22806290 (x22); 20955380 (x2) | 167 | 82 | $69.99 | $59.49 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $7.95 / $19.64 / $28.10 | 107% | $14.66 | 6 | low-med | 65.8 | MEDIUM-LOW | RESEARCH REQUIRED |
| 83 | Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Overhead console | 15853948 (x4); 15911049 (x3); 25819664 (x2); 22750000 (x2) | 179 | 69 | $59.99 | $44.99 | 418 sold @ $12.99 | HIGH | $10.00 | $10.25 | $8.59 / $11.00 / $23.09 | 84% | $1.51 | 6 | low-med | 65.6 | MEDIUM-LOW | RESEARCH REQUIRED |
| 84 | Mazda MX-5 Miata 2006-2015 | Climate/heater control panel | NE51-61-190 (x2) | 28 | 19 | $101 | $86.14 | none seen | LOW/UNKNOWN | $28.00 | $10.25 | $10.71 / $22.50 / $34.29 | 70% | $24.61 | 15 | med | 65.6 | MEDIUM | RESEARCH REQUIRED |
| 85 | Honda Accord 2008-2012 | Master power window switch (driver) | 35750-TE0-A32 (x2); 35750-TA0-A310 (x2) | 78 | 38 | $57.59 | $48.95 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $4.19 / $11.15 / $18.11 | 61% | $6.65 | 6 | low-med | 65.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 86 | Hyundai Santa Fe 2007-2012 | Master power window switch (driver) | 93570-2B000 (x5) | 109 | 72 | $69.99 | $59.49 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $11.18 / $19.64 / $28.10 | 107% | $14.66 | 6 | low-med | 65.1 | MEDIUM-LOW | RESEARCH REQUIRED |
| 87 | Ford F-150 2009-2014 | Center console lid / armrest |  | 129 | 67 | $59.99 | $50.99 | 4 sold @ $257 | LOW/UNKNOWN | $8.00 | $11.75 | $10.05 / $17.48 / $24.91 | 159% | $5.62 | 5 | low | 64.9 | MEDIUM-LOW | RESEARCH REQUIRED |
| 88 | Ford F-250/F-350 Super Duty 1999-2007 | Center console lid / armrest |  | 143 | 88 | $49.95 | $42.46 | 21 sold @ $141 | LOW/UNKNOWN | $8.00 | $11.75 | $4.25 / $10.43 / $16.62 | 95% | $0.00 | 5 | low | 64.8 | MEDIUM-LOW | RESEARCH REQUIRED |
| 89 | Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Master power window switch (driver) | 15112971 (x5); 15883320 (x3); 15186208 (x3); 15883319 (x2);  | 122 | 61 | $58.75 | $49.94 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $4.84 / $11.94 / $19.04 | 65% | $7.40 | 6 | low-med | 64.6 | MEDIUM | RESEARCH REQUIRED |
| 90 | Honda CR-V 2007-2011 | Sun visor | 83230-SWA-A82 (x2) | 181 | 82 | $53.58 | $45.54 | none seen | LOW/UNKNOWN | $7.00 | $10.25 | $8.90 / $15.54 / $22.18 | 157% | $2.79 | 4 | low | 64.5 | MEDIUM-LOW | RESEARCH REQUIRED |
| 91 | Chevrolet/GMC Tahoe/Suburban/Yukon 2000-2006 | Overhead console | 15090162 (x4) | 81 | 49 | $55.00 | $46.75 | 1 sold @ $61.73 | LOW/UNKNOWN | $10.00 | $10.25 | $5.77 / $12.42 / $19.07 | 95% | $2.85 | 6 | low-med | 64.3 | MEDIUM-LOW | RESEARCH REQUIRED |
| 92 | Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Overhead console | (no repeated token) | 101 | 50 | $59.99 | $50.99 | 72 sold @ $64.98 | MODERATE | $10.00 | $10.25 | $8.59 / $15.84 / $23.09 | 121% | $6.08 | 6 | low-med | 64.2 | MEDIUM-LOW | RESEARCH REQUIRED |
| 93 | Ford F-150 2004-2008 | Center console lid / armrest |  | 131 | 64 | $61.75 | $52.49 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $11.07 / $18.72 / $26.37 | 170% | $6.79 | 5 | low | 64.2 | MEDIUM-LOW | RESEARCH REQUIRED |
| 94 | Honda Accord 2003-2007 | Sun visor |  | 170 | 55 | $48.11 | $40.89 | 3 sold @ $65.00 | LOW/UNKNOWN | $7.00 | $10.25 | $5.74 / $11.70 / $17.66 | 118% | $0.00 | 4 | low | 64.0 | MEDIUM-LOW | RESEARCH REQUIRED |
| 95 | Honda Accord 2003-2007 | Center console lid / armrest |  | 137 | 36 | $59.00 | $50.15 | none seen | LOW/UNKNOWN | $8.00 | $11.75 | $9.48 / $16.79 / $24.09 | 153% | $4.97 | 5 | low | 63.6 | MEDIUM-LOW | RESEARCH REQUIRED |
| 96 | Jeep Grand Cherokee 2005-2010 | Center console lid / armrest |  | 113 | 56 | $49.99 | $42.49 | 6 sold @ $62.49 | LOW/UNKNOWN | $8.00 | $11.75 | $4.27 / $10.46 / $16.65 | 95% | $0.00 | 5 | low | 63.5 | MEDIUM-LOW | RESEARCH REQUIRED |
| 97 | Toyota Sienna 2004-2010 | Overhead console | 83290-08011 (x9); 83290-08030 (x5); 86680-45060 (x3); 63651- | 142 | 86 | $57.36 | $48.76 | 4 sold @ $13.80 | LOW/UNKNOWN | $10.00 | $10.25 | $7.11 / $14.04 / $20.97 | 107% | $4.38 | 6 | low-med | 62.7 | MEDIUM-LOW | RESEARCH REQUIRED |
| 98 | Volvo XC90 2003-2014 | Climate/heater control panel | 30782330 (x4); 30746026 (x2) | 79 | 63 | $99.99 | $84.99 | none seen | LOW/UNKNOWN | $28.00 | $10.25 | $9.97 / $21.61 / $33.25 | 67% | $24.19 | 15 | med | 62.6 | MEDIUM-LOW | RESEARCH REQUIRED |
| 99 | Nissan Frontier/Xterra 2005-2015 | Master power window switch (driver) | 25401-ZP70A (x6); 25401-ZP50A (x3) | 171 | 92 | $61.20 | $52.02 | none seen | LOW/UNKNOWN | $15.00 | $8.75 | $4.34 / $13.62 / $21.02 | 74% | $8.98 | 6 | low-med | 62.5 | MEDIUM-LOW | RESEARCH REQUIRED |
| 100 | BMW X5 E53 2000-2006 | Climate/heater control panel | 6926882 (x4); 64116926882 (x4); 51458402255 (x4); 6927900 (x | 109 | 63 | $105 | $89.24 | none seen | LOW/UNKNOWN | $28.00 | $10.25 | $12.69 / $24.91 / $37.13 | 77% | $25.75 | 15 | med | 62.5 | MEDIUM | RESEARCH REQUIRED |

Tools and test procedure for each component are in `data/components.csv` and Report F.

## Ranking: sales-velocity proxy (sellers breadth + listing freshness + aftermarket demand)

| Vehicle | Component | s_velocity_proxy | Class |
|---|---|---|---|
| Honda Pilot 2009-2015 | Center console lid / armrest | 24.3 | CONDITIONAL BUY |
| Toyota 4Runner 2003-2009 | Center console lid / armrest | 22.9 | CONDITIONAL BUY |
| Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Master power window switch (driver) | 21.9 | RESEARCH REQUIRED |
| Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | 4WD selector switch | 21.5 | RESEARCH REQUIRED |
| Chevrolet/GMC Tahoe/Suburban/Yukon 2007-2014 | Center console lid / armrest | 21.3 | CONDITIONAL BUY |
| Dodge/Chrysler Grand Caravan/Town & Country 2008-2016 | Totally Integrated Power Module (TIPM) | 21.3 | RESEARCH REQUIRED |
| Ford Mustang 2005-2009 | Sun visor | 21.1 | RESEARCH REQUIRED |
| Toyota Camry 2012-2014 | Sun visor | 21.1 | RESEARCH REQUIRED |
| Chevrolet/GMC Tahoe/Suburban/Yukon 2007-2014 | Overhead console | 21.1 | RESEARCH REQUIRED |
| Ford F-250/F-350 Super Duty 1999-2007 | Sun visor | 21.0 | CONDITIONAL BUY |
| Honda Civic 2006-2011 | Center console lid / armrest | 21.0 | RESEARCH REQUIRED |
| Toyota RAV4 2006-2012 | Sun visor | 20.7 | RESEARCH REQUIRED |
| Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Overhead console | 20.7 | RESEARCH REQUIRED |
| Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Center console lid / armrest | 20.6 | RESEARCH REQUIRED |
| Nissan Altima 2007-2012 | Center console lid / armrest | 20.4 | RESEARCH REQUIRED |
| Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Overhead console | 20.2 | RESEARCH REQUIRED |
| Ram 1500 2009-2018 | Overhead console | 20.1 | CONDITIONAL BUY |
| Lexus RX330/RX350 2004-2009 | Sun visor | 20.1 | RESEARCH REQUIRED |
| Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Sun visor | 20.0 | CONDITIONAL BUY |
| Toyota RAV4 2013-2018 | Sun visor | 19.9 | CONDITIONAL BUY |
| Toyota 4Runner 2003-2009 | Sun visor | 19.9 | RESEARCH REQUIRED |
| Toyota Highlander 2008-2013 | Sun visor | 19.7 | CONDITIONAL BUY |
| Ford F-150 2009-2014 | Sun visor | 19.7 | RESEARCH REQUIRED |
| Jeep Grand Cherokee 1999-2004 | Master power window switch (driver) | 19.7 | RESEARCH REQUIRED |
| Mazda MX-5 Miata 2006-2015 | Sun visor | 19.5 | CONDITIONAL BUY |

## Ranking: realistic net profit per unit

| Vehicle | Component | net_real | Class |
|---|---|---|---|
| Jeep Wrangler 1997-2006 | Center console lid / armrest | 94.7 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | OEM jack / tool kit | 86.41 | CONDITIONAL BUY |
| Ford F-150 2015-2020 | Center console lid / armrest | 80.66 | CONDITIONAL BUY |
| Ford F-250/F-350 Super Duty 2008-2016 | Center console lid / armrest | 80.66 | CONDITIONAL BUY |
| Dodge Challenger 2008-2014 | Center console lid / armrest | 73.55 | RESEARCH REQUIRED |
| Ram 1500 2009-2018 | Center console lid / armrest | 70.14 | CONDITIONAL BUY |
| Toyota RAV4 2006-2012 | Spare tire cover | 68.12 | CONDITIONAL BUY |
| Dodge/Chrysler Grand Caravan/Town & Country 2008-2016 | Totally Integrated Power Module (TIPM) | 63.69 | RESEARCH REQUIRED |
| Honda CR-V 2007-2011 | Cargo cover (retractable) | 61.4 | RESEARCH REQUIRED |
| Toyota Tacoma 2005-2015 | Climate/heater control panel | 61.09 | CONDITIONAL BUY |
| Volkswagen Jetta/Golf/GTI Mk4 1999-2005 | Cup holder | 57.18 | RESEARCH REQUIRED |
| Mazda MX-5 Miata 2006-2015 | Sun visor | 55.08 | CONDITIONAL BUY |
| Honda Pilot 2009-2015 | Center console lid / armrest | 52.59 | CONDITIONAL BUY |
| Toyota Sienna 2011-2020 | Sliding door handle (minivan) | 49.69 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | Glove box assembly/door | 46.84 | CONDITIONAL BUY |
| Toyota Camry 2012-2014 | Center console lid / armrest | 45.56 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | Overhead console | 42.54 | CONDITIONAL BUY |
| Ford Explorer 2011-2019 | Center console lid / armrest | 41.69 | CONDITIONAL BUY |
| Dodge Challenger 2008-2014 | Sun visor | 41.21 | CONDITIONAL BUY |
| Jeep Grand Cherokee 2011-2021 | Center console lid / armrest | 38.54 | CONDITIONAL BUY |
| Honda Element 2003-2011 | Sun visor | 38.37 | CONDITIONAL BUY |
| Honda CR-V 2012-2016 | Sun visor | 37.59 | CONDITIONAL BUY |
| Mazda MX-5 Miata 2006-2015 | Master power window switch (driver) | 36.7 | CONDITIONAL BUY |
| Toyota Tundra 2007-2013 | Center console lid / armrest | 35.54 | CONDITIONAL BUY |
| Honda (multi)  | Auto-dimming rearview mirror (HomeLink/compass) | 35.39 | CONDITIONAL BUY |

## Ranking: supply-demand imbalance proxy

| Vehicle | Component | s_imbalance_proxy | Class |
|---|---|---|---|
| Honda Pilot 2009-2015 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Toyota Camry 2012-2014 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Honda Element 2003-2011 | Sun visor | 20 | CONDITIONAL BUY |
| Toyota Sienna 2011-2020 | Sliding door handle (minivan) | 20 | CONDITIONAL BUY |
| Ford F-250/F-350 Super Duty 2008-2016 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Dodge Challenger 2008-2014 | Center console lid / armrest | 20 | RESEARCH REQUIRED |
| Toyota Tundra 2007-2013 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Jeep Wrangler 1997-2006 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Lexus GX470 2003-2009 | Master power window switch (driver) | 20 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | OEM jack / tool kit | 20 | CONDITIONAL BUY |
| Volkswagen Jetta/Golf/GTI Mk4 1999-2005 | Cup holder | 20 | RESEARCH REQUIRED |
| Toyota Prius 2010-2015 | Shift knob (manual/enthusiast) | 20 | RESEARCH REQUIRED |
| Toyota RAV4 2006-2012 | Spare tire cover | 20 | CONDITIONAL BUY |
| Ford Mustang 2005-2009 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Chevrolet Camaro 2010-2015 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Honda Accord 2008-2012 | Center console lid / armrest | 20 | CONDITIONAL BUY |
| Mercedes-Benz ML W163 1998-2005 | Cup holder | 20 | CONDITIONAL BUY |
| Honda CR-V 2007-2011 | Cargo cover (retractable) | 20 | RESEARCH REQUIRED |
| Toyota Tundra 2007-2013 | Interior door handle | 20 | RESEARCH REQUIRED |
| Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Third brake light (CHMSL) | 20 | RESEARCH REQUIRED |
| Chrysler/Dodge 300/Charger/Magnum 2005-2010 | Center console lid / armrest | 20 | RESEARCH REQUIRED |
| Mazda MX-5 Miata 2006-2015 | Climate/heater control panel | 20 | RESEARCH REQUIRED |
| Honda CR-V 2007-2011 | Center console lid / armrest | 20 | RESEARCH REQUIRED |
| Lexus RX330/RX350 2004-2009 | Center console lid / armrest | 20 | RESEARCH REQUIRED |
| Honda CR-V 2012-2016 | Cargo cover (retractable) | 19.6 | RESEARCH REQUIRED |

## Ranking: operational efficiency (realistic net per labor hour)

| Vehicle | Component | profit_per_hr | Class |
|---|---|---|---|
| Jeep Wrangler 1997-2006 | Center console lid / armrest | 189.39 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | OEM jack / tool kit | 185.16 | CONDITIONAL BUY |
| Ford F-150 2015-2020 | Center console lid / armrest | 161.33 | CONDITIONAL BUY |
| Ford F-250/F-350 Super Duty 2008-2016 | Center console lid / armrest | 161.32 | CONDITIONAL BUY |
| Dodge Challenger 2008-2014 | Center console lid / armrest | 147.11 | RESEARCH REQUIRED |
| Toyota RAV4 2006-2012 | Spare tire cover | 145.96 | CONDITIONAL BUY |
| Ram 1500 2009-2018 | Center console lid / armrest | 140.27 | CONDITIONAL BUY |
| Honda CR-V 2007-2011 | Cargo cover (retractable) | 136.44 | RESEARCH REQUIRED |
| Mazda MX-5 Miata 2006-2015 | Sun visor | 113.95 | CONDITIONAL BUY |
| Volkswagen Jetta/Golf/GTI Mk4 1999-2005 | Cup holder | 110.67 | RESEARCH REQUIRED |
| Honda Pilot 2009-2015 | Center console lid / armrest | 105.17 | CONDITIONAL BUY |
| Dodge/Chrysler Grand Caravan/Town & Country 2008-2016 | Totally Integrated Power Module (TIPM) | 95.54 | RESEARCH REQUIRED |
| Toyota Tacoma 2005-2015 | Climate/heater control panel | 91.63 | CONDITIONAL BUY |
| Toyota Camry 2012-2014 | Center console lid / armrest | 91.12 | CONDITIONAL BUY |
| Dodge Challenger 2008-2014 | Sun visor | 85.27 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | Glove box assembly/door | 85.17 | CONDITIONAL BUY |
| Ford Explorer 2011-2019 | Center console lid / armrest | 83.38 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | Overhead console | 82.34 | CONDITIONAL BUY |
| Toyota Sienna 2011-2020 | Sliding door handle (minivan) | 80.57 | CONDITIONAL BUY |
| Honda Element 2003-2011 | Sun visor | 79.38 | CONDITIONAL BUY |
| Honda CR-V 2012-2016 | Sun visor | 77.77 | CONDITIONAL BUY |
| Jeep Grand Cherokee 2011-2021 | Center console lid / armrest | 77.08 | CONDITIONAL BUY |
| Honda (multi)  | Auto-dimming rearview mirror (HomeLink/compass) | 75.84 | CONDITIONAL BUY |
| Toyota (multi)  | Auto-dimming rearview mirror (HomeLink/compass) | 75.68 | CONDITIONAL BUY |
| Toyota Tundra 2007-2013 | Center console lid / armrest | 71.07 | CONDITIONAL BUY |

## Ranking: profit per cubic foot of storage

| Vehicle | Component | profit_per_cuft | Class |
|---|---|---|---|
| Mazda MX-5 Miata 2006-2015 | Master power window switch (driver) | 330.27 | CONDITIONAL BUY |
| Volkswagen Jetta/Golf/GTI Mk4 1999-2005 | Cup holder | 308.78 | RESEARCH REQUIRED |
| Lexus GX470 2003-2009 | Master power window switch (driver) | 300.06 | CONDITIONAL BUY |
| Toyota Sienna 2011-2020 | Sliding door handle (minivan) | 298.12 | CONDITIONAL BUY |
| Honda Pilot 2009-2015 | Master power window switch (driver) | 266.46 | CONDITIONAL BUY |
| Acura MDX 2007-2013 | Master power window switch (driver) | 226.08 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | OEM jack / tool kit | 194.42 | CONDITIONAL BUY |
| Honda CR-V 2012-2016 | Master power window switch (driver) | 189.9 | CONDITIONAL BUY |
| Toyota Tacoma 2005-2015 | Climate/heater control panel | 183.26 | CONDITIONAL BUY |
| Toyota Prius 2010-2015 | Shift knob (manual/enthusiast) | 177.17 | RESEARCH REQUIRED |
| Honda CR-V 2007-2011 | Master power window switch (driver) | 176.77 | RESEARCH REQUIRED |
| Chevrolet Camaro 2010-2015 | Master power window switch (driver) | 176.77 | RESEARCH REQUIRED |
| Hyundai Santa Fe 2007-2012 | Master power window switch (driver) | 176.77 | RESEARCH REQUIRED |
| Honda CR-V 2002-2006 | Master power window switch (driver) | 176.7 | RESEARCH REQUIRED |
| Mercedes-Benz ML W163 1998-2005 | Cup holder | 175.46 | CONDITIONAL BUY |
| Toyota Tundra 2007-2013 | Interior door handle | 172.13 | RESEARCH REQUIRED |
| Mazda MX-5 Miata 2006-2015 | Sun visor | 165.23 | CONDITIONAL BUY |
| Lexus RX330/RX350 2004-2009 | Master power window switch (driver) | 161.11 | RESEARCH REQUIRED |
| Dodge Challenger 2008-2014 | Master power window switch (driver) | 144.77 | RESEARCH REQUIRED |
| Volvo XC90 2003-2014 | Master power window switch (driver) | 144.15 | RESEARCH REQUIRED |
| Jeep Wrangler 1997-2006 | Center console lid / armrest | 142.05 | CONDITIONAL BUY |
| Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | 4WD selector switch | 140.95 | RESEARCH REQUIRED |
| Acura TL 2004-2008 | Master power window switch (driver) | 133.67 | RESEARCH REQUIRED |
| Honda (multi)  | Auto-dimming rearview mirror (HomeLink/compass) | 127.4 | CONDITIONAL BUY |
| Toyota (multi)  | Auto-dimming rearview mirror (HomeLink/compass) | 127.14 | CONDITIONAL BUY |
