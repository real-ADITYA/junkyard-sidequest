# Report K — Sales Evidence and First-Trip Shortlist

Generated 2026-12-07 from cached data (0 API calls to rebuild). Sources: CompsAPI sold listings (`data/compsapi_sold_items.csv`), eBay Browse active listings, Chesterfield inventory.

## What changed
- **Sold data is now in hand.** CompsAPI's API host (`api.compsapi.com`) works from this network; only its marketing site is intercepted. The account had **43 of 100** monthly calls left (57 were used elsewhere before this project). This project spent **38** and kept **5 in reserve**.
- **38 calls answered 49 candidates.** Each call was a broad "model + part" sold search returning up to 240 sales. Sales were split between generations by their titles, so one call could serve several candidates (e.g. *Silverado console lid* → GMT800 and GMT900).
- **A BUY now needs sold evidence.** Rule: ≥6 sold listings per 90 days, net ≥ $25 at the sold median (after fees, free shipping, packaging, returns reserve, overhead and yard price), ROI ≥ 1 and ≤ 6 months of supply. **27 candidates pass; 22 fail on sold data**; the other ~1,361 remain unverified.

## How the 38 calls were allocated
Every one of the 1,410 candidates got a **value-of-evidence score** (`data/evidence_priority.csv`):

value = upside × availability × market depth × demonstrated demand × uncertainty × practicality

- **upside:** the average of the realistic and optimistic net at asking prices. Zero if even the full asking price loses money, because sold data can't rescue it.
- **availability:** how many donors are in the yard now.
- **market depth:** active used listings.
- **demonstrated demand:** units already sold on multi-quantity listings, new or used.
- **uncertainty:** lower if transactions were already seen.
- **practicality:** heavily discounted for programming-required or high-return-risk parts.

Queries were written by hand for the top of that ranking. The checks were sample titles, plus a filter keeping only parts in Chesterfield's yard today. Airbag-circuit parts (clocksprings) were excluded under the field-guide rule.

## How sold data was cleaned
- **Title match:** a sale counts only if its title names the model (or no other model) and at least one stated year falls inside the generation. It must also carry the part words and none of the excluded words (bezels, lenses, harnesses, "for parts").
- **Not yard pulls:** rebuilt, reprogrammed, remanufactured and replica ("For 2007…") listings are dropped. 3681 of 10397 sale-candidate pairs survived.
- **Yard years:** where enough sales exist, only titles whose years overlap the model years actually on the lot count (e.g. 2006–2011 Azeras, not 2012–17).
- **Velocity:** counts *sold listings* in the window. A multi-quantity listing's `units_sold` can be lifetime, so units are only an upper bound. For busy searches the newest 240 sales span fewer than 90 days; velocity is scaled to that span.
- **Price:** sale price plus buyer-paid shipping, i.e. the delivered price. The profit model ships free, so this is the comparable figure.
- **Spoilers:** CX-9, Eclipse and Trailblazer third brake lights sell as the whole liftgate spoiler. These are costed as a 50×16×10 in, 12 lb box at the yard's SPOILER/AIR DAM price ($19), with 25 minutes of removal.

## Calibration: asking vs sold
- **Sold vs asking:** the median sold price was **80% of the median asking price**. The earlier model assumed 85%.
- **Asking-price buys:** of the 38 CONDITIONAL BUYs checked, **25 passed**. The rest were overstated by asking prices.
- **Biggest corrections:**
  - 2011–14 Charger radios: $540 ask → $96 sold for the yard's model years
  - 1999–2005 Accord climate controls
  - S-10 clusters
  - Sebring/Stratus climate controls
  - GMT800/900 window switches
  - Acura MDX/TSX headlights
- **Next step:** treat any unverified asking-price net below ~$40 as likely to fail once sold data arrives.

## First-trip shortlist: sold-verified BUYs (26)
Ranked by net at the sold median, lightly weighted by velocity. *Sold/90d* = sold listings scaled to 90 days. *Supply* = active used listings ÷ monthly sold. Donors = matching vehicles in Chesterfield's three yards today.

| # | Vehicle | Part | Donors | Yard $ | Sold/90d | Sold median | Ask median | Supply (mo) | Net @ sold | ROI | Part #s in sold titles | Variant / checks |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Hyundai Azera/Genesis 2006-2014 | Headlight assembly | 4 (Azera) | $16.00 | 116 | $249 | $200 | 2.6 | $118 | 6.07 | 92101-3V ×2; 92102-3V ×2; 92102-3V020 ×2 | HID/xenon: 42 sold, median $310; LED: 13 sold, median $300; halogen: 44 sold, median $232 |
| 2 | Mazda CX-9/CX-7 2007-2015 | Third brake light | 4 (CX-9) | $19 (spoiler) | 83 | $257 | $300 | 1.0 | $106 | 4.67 | — | — |
| 3 | Ford E-150/E-250/E-350 1992-2014 | Cup holder | 18 (E-150/E-250/E-350) | $3.00 | 46 | $135 | $140 | 3.8 | $97.63 | 17.19 | — | — |
| 4 | Lincoln MKZ/MKS/MKX/MKT 2007-2016 | Headlight assembly | 6 (MKS/MKT) | $16.00 | 147 | $221 | $271 | 1.0 | $96.48 | 4.96 | 8A5T-13C148-AD ×2 | HID/xenon: 70 sold, median $232; halogen: 1 sold, median $40 |
| 5 | Toyota Sienna 2011-2020 | Power sliding door motor / actuator | 2 (Sienna) | $24.00 | 141 | $170 | $236 | 2.6 | $83.53 | 2.99 | 426605-10200 ×55; 426605-10210 ×39 | Sold titles use the motor-label numbers 426605-10200/-10210 (left/right differ). Toyota 85620-08xxx numbers belong to the 2004-2010 Sienna; 2019-2020 uses 85006-08016 per dealer catalog. Record side + label number. |
| 6 | Toyota Prius 2004-2009 | Multi-function display / nav screen | 8 (PRIUS) | $37.00 | 704 | $173 | $255 | 0.1 | $78.92 | 1.89 | 86110-47230 ×39; 86110-47081 ×34; 86110-47220 ×34 | 47081 is consistently described as the non-navigation display; 47220/47230 appear as both nav and non-nav in seller titles. Match the donor's part number and nav option exactly; sold medians: 47220 ~$216, 47230 ~$170, 47081 ~$168. |
| 7 | Volkswagen New Beetle 1998-2010 | Glove box assembly/door | 5 (Beetle) | $22.00 | 96 | $163 | $185 | 1.3 | $78.88 | 3.06 | — | — |
| 8 | Toyota Highlander 2001-2007 | Climate/heater control panel | 5 (Highlander) | $28.00 | 564 | $149 | $149 | 0.3 | $70.91 | 2.2 | 84010-48091 ×16; 84010-48082 ×11; 84010-48270 ×8 | digital/auto: 22 sold, median $244; manual: 16 sold, median $127 48091 = manual control (sold ~$137); 48082 = digital/automatic (sold ~$248); 48250 = digital woodgrain (sold ~$350). Identify manual vs digital in the yard: digital units are the money. |
| 9 | Toyota Sienna 2004-2010 | Power sliding door motor / actuator | 9 (Sienna) | $24.00 | 48 | $150 | $160 | 2.8 | $68.03 | 2.43 | 426605-10060 ×9 | Dealer catalog lists 85620-08053 for 2004-2010 Sienna; sold titles use the motor-label number 426605-10060. |
| 10 | Toyota Tacoma 2005-2015 | Instrument cluster | 1 (Tacoma) | $37.00 | 35 | $156 | $138 | 5.3 | $66.04 | 1.58 | 83800-04D11 ×3; 83800-04A10 ×2 | — |
| 11 | Honda Pilot 2009-2015 | Center console lid / armrest | 3 (Pilot) | $8.00 | 178 | $103 | $110 | 0.6 | $60.22 | 5.48 | — | — |
| 12 | Toyota Tacoma/T100/Pickup 1989-2004 | Instrument cluster | 1 (Tacoma) | $37.00 | 35 | $147 | $195 | 2.4 | $58.56 | 1.4 | 83800-04050 ×3; 83800-04740 ×2; 83800-04650 ×2 | — |
| 13 | Chevrolet/GMC/Buick Traverse/Acadia/Enclave 2007-2017 | Factory premium amplifier | 34 (Acadia/Enclave/Traverse) | $13.00 | 254 | $112 | $150 | 0.7 | $57.20 | 3.51 | 25994310 ×151; 25796753 ×18; 25994309 ×14 | GM Genuine Parts lists 25994310 as a radio speaker amplifier with PROGRAMMING REQUIRED; 25796753 and 25811051 are listed by sellers as superseded/alternate numbers. Seller fitment 2010-2017 Acadia/Traverse/Outlook/Enclave with Bose. List it as 'may require pro |
| 14 | Lexus ES350 2007-2012 | Headlight assembly | 5 (ES) | $16.00 | 93 | $169 | $213 | 2.4 | $56.00 | 2.88 | 81107-74060 ×2; 85967-52020 ×2; 81185-33680 ×2 | HID/xenon: 30 sold, median $172; LED: 2 sold, median $334; halogen: 11 sold, median $120 |
| 15 | Mitsubishi Eclipse/Galant 2004-2012 | Third brake light | 4 (Eclipse) | $19 (spoiler) | 15 | $205 | $309 | 2.0 | $65.51 | 2.89 | — | — |
| 16 | Jeep Grand Cherokee 2011-2021 | Headlight assembly | 7 (Grand Cherokee) | $16.00 | 858 | $163 | $185 | 0.3 | $50.93 | 2.62 | 68222897AA ×9; 68426872AD ×5; 68426873AD ×4 | HID/xenon: 87 sold, median $230; LED: 40 sold, median $169; halogen: 19 sold, median $76 |
| 17 | Ford F-250/F-350 Super Duty 1999-2007 | Overhead console | 7 (F-250/F-350) | $10.00 | 122 | $90.00 | $99.50 | 1.0 | $47.28 | 3.61 | 3C3T-10D898-AC ×5 | — |
| 18 | Ford F-250/F-350 Super Duty 1999-2007 | Instrument cluster | 7 (F-250/F-350) | $37.00 | 409 | $130 | $160 | 0.7 | $45.49 | 1.09 | XC3F-10848-AA ×2 | — |
| 19 | Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Center console lid / armrest | 5 (Sierra/Silverado) | $8.00 | 96 | $77.80 | $80.44 | 1.6 | $39.62 | 3.61 | — | — |
| 20 | Dodge Ram 1500/2500/3500 1994-2001 | Center console lid / armrest | 7 (Ram) | $8.00 | 39 | $75.00 | $89.99 | 1.8 | $37.31 | 3.4 | — | — |
| 21 | Dodge Ram 1500 2002-2008 | Center console lid / armrest | 12 (Ram) | $8.00 | 90 | $74.97 | $84.97 | 3.1 | $37.28 | 3.4 | — | — |
| 22 | Toyota Corolla (pre-1998) 1988-1997 | Tail light assembly | 5 (Corolla) | $21.00 | 41 | $114 | $197 | 4.5 | $37.10 | 1.5 | — | — |
| 23 | Chrysler/Dodge 300/Charger 2011-2023 | Center console lid / armrest | 5 (Charger) | $8.00 | 74 | $69.98 | $113 | 2.5 | $33.16 | 3.02 | — | — |
| 24 | Chevrolet Malibu 2016-2022 | Headlight assembly | 3 (Malibu) | $16.00 | 112 | $135 | $275 | 2.8 | $29.38 | 1.51 | 84680167 ×4; 84088431 ×3; 84088430 ×3 | HID/xenon: 1 sold, median $170; LED: 4 sold, median $137; halogen: 44 sold, median $125 |
| 25 | Chevrolet/GMC Tahoe/Suburban/Yukon 2007-2014 | Center console lid / armrest | 4 (Tahoe/Yukon) | $8.00 | 78 | $64.95 | $91.39 | 3.1 | $29.01 | 2.64 | — | — |
| 26 | Acura TL 2009-2014 | Headlight assembly | 5 (TL) | $16.00 | 76 | $133 | $225 | 2.8 | $27.82 | 1.43 | — | HID/xenon: 23 sold, median $151 |

**Excluded although sold-verified:** HON-CIVIC-9|abs_mod. The Civic ABS module is high return risk, and some units need VIN setup.

**How to use it at the yard:**
- Pull only listed parts from listed donors.
- Match the variant where the table names one: HID vs halogen headlights, digital vs manual climate controls, nav vs non-nav displays.
- Photograph the part-number label.
- The *Recheck sold comps* link in the field guide opens the same sold search on eBay.

## Failed on sold data (do not buy)
| Vehicle | Part | Ask median | Sold median | Sold/90d | Net @ sold | Why it fails |
|---|---|---|---|---|---|---|
| Chrysler/Dodge 300/Charger 2011-2023 | Factory radio / nav / touchscreen head unit | $540 | $96.33 | 124 | $1.91 | net at sold median $2 |
| Toyota/Scion Echo/Yaris/xA 2000-2014 | Instrument cluster | $249 | $112 | 74 | $31.89 | ROI 0.76 < 1.0 |
| Acura MDX 2007-2013 | Headlight assembly | $249 | $95.00 | 68 | $-1.66 | net at sold median $-2 |
| Acura TSX/RSX 2002-2014 | Headlight assembly | $190 | $116 | 72 | $14.62 | net at sold median $15 |
| Chevrolet/GMC S-10/Sonoma/Blazer/Jimmy 1994-2005 | Instrument cluster | $189 | $88.00 | 177 | $12.90 | net at sold median $13 |
| Chevrolet/GMC Tahoe/Suburban/Yukon 2000-2006 | Instrument cluster | $150 | $108 | 504 | $28.66 | ROI 0.69 < 1.0 |
| Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Instrument cluster | $150 | $109 | 1048 | $29.14 | ROI 0.70 < 1.0 |
| Chrysler/Dodge Sebring/Stratus/Cirrus 1995-2006 | Climate/heater control panel | $147 | $55.00 | 68 | $-1.66 | net at sold median $-2 |
| Honda Accord 2003-2007 | Climate/heater control panel | $132 | $72.91 | 71 | $12.24 | net at sold median $12 |
| Chevrolet/GMC Trailblazer/Envoy 2002-2009 | Third brake light | $129 | $130 | 43 | $7.31 | net at sold median $7 |
| Hyundai Elantra 2007-2010 | OEM jack / tool kit | $125 | $62.50 | 5 | $18.00 | only 5 sold/90d; net at sold median $18; 13.8 months of supply |
| Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | OEM jack / tool kit | $118 | $69.31 | 46 | $23.62 | net at sold median $24; 8.2 months of supply |
| Volvo XC90 2003-2014 | Climate/heater control panel | $99.99 | $79.94 | 96 | $17.69 | net at sold median $18 |
| Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | OEM jack / tool kit | $94.68 | $64.22 | 106 | $19.42 | net at sold median $19 |
| Honda Accord 2008-2012 | Climate/heater control panel | $78.40 | $95.22 | 106 | $29.55 | ROI 0.92 < 1.0 |
| Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Master power window switch | $60.84 | $49.99 | 493 | $11.98 | net at sold median $12 |
| Jeep Grand Cherokee 1999-2004 | Master power window switch | $60.00 | $49.49 | 30 | $11.58 | net at sold median $12; 11.4 months of supply |
| Chevrolet/GMC Silverado/Sierra 1500 2007-2013 | Master power window switch | $53.99 | $43.37 | 154 | $6.65 | net at sold median $7 |
| Chevrolet/GMC Tahoe/Suburban/Yukon 2000-2006 | Center console lid / armrest | $47.00 | $54.87 | 202 | $20.68 | net at sold median $21 |
| Jeep Grand Cherokee 2011-2021 | Master power window switch | $45.56 | $36.49 | 46 | $1.11 | net at sold median $1 |
| Jeep Grand Cherokee 2005-2010 | Master power window switch | $29.99 | $30.00 | 43 | $-4.12 | net at sold median $-4 |
| Chevrolet/GMC Silverado/Sierra 1500 1999-2006 | Center console lid / armrest | $19.79 | $53.16 | 190 | $19.27 | net at sold median $19 |

## Market gaps shown by sales, not asks
A genuine gap is a part that sells steadily while little used stock is listed: ≤ 1 month of supply, ≥ 30 sold listings per 90 days, and profitable at the sold price. These are the parts where an extra seller is absorbed fastest.

| Vehicle | Part | Sold/90d | Active used | Supply (mo) | Sold median | Net @ sold | Donors |
|---|---|---|---|---|---|---|---|
| Toyota Prius 2004-2009 | Multi-function display / nav screen | 704 | 14.0 | 0.1 | $173 | $78.92 | 8 |
| Toyota Highlander 2001-2007 | Climate/heater control panel | 564 | 62.0 | 0.3 | $149 | $70.91 | 5 |
| Jeep Grand Cherokee 2011-2021 | Headlight assembly | 858 | 87.0 | 0.3 | $163 | $50.93 | 7 |
| Honda Civic 2012-2015 | ABS control module | 440 | 79.0 | 0.5 | $216 | $85.20 | 4 |
| Honda Pilot 2009-2015 | Center console lid / armrest | 178 | 36.0 | 0.6 | $103 | $60.22 | 3 |
| Chevrolet/GMC/Buick Traverse/Acadia/Enclave 2007-2017 | Factory premium amplifier | 254 | 63.0 | 0.7 | $112 | $57.20 | 34 |
| Ford F-250/F-350 Super Duty 1999-2007 | Instrument cluster | 409 | 101.0 | 0.7 | $130 | $45.49 | 7 |
| Mazda CX-9/CX-7 2007-2015 | Third brake light | 83 | 27.0 | 1.0 | $257 | $106 | 6 |
| Lincoln MKZ/MKS/MKX/MKT 2007-2016 | Headlight assembly | 147 | 49.0 | 1.0 | $221 | $96.48 | 6 |
| Ford F-250/F-350 Super Duty 1999-2007 | Overhead console | 122 | 40.0 | 1.0 | $90.00 | $47.28 | 7 |

## High-volume components in actual transactions
**Sold listings per 90 days, summed over the candidates checked.** Shared-platform listings can count under two generations.

| Component | Candidates checked | Sold listings/90d | Sold-verified BUYs | Donors in yard |
|---|---|---|---|---|
| Instrument cluster | 7 | 2,283 | 3 | 82 |
| Headlight assembly | 8 | 1,542 | 6 | 42 |
| Center console lid / armrest | 8 | 948 | 6 | 72 |
| Climate/heater control panel | 5 | 904 | 1 | 73 |
| Master power window switch | 5 | 766 | 0 | 43 |
| Multi-function display / nav screen | 1 | 704 | 1 | 8 |
| ABS control module | 1 | 440 | 1 | 4 |
| Factory premium amplifier | 1 | 254 | 1 | 34 |
| Power sliding door motor / actuator | 2 | 189 | 2 | 11 |
| OEM jack / tool kit | 3 | 157 | 0 | 25 |
| Third brake light | 3 | 141 | 2 | 27 |
| Factory radio / nav / touchscreen head unit | 1 | 124 | 0 | 5 |
| Overhead console | 1 | 122 | 1 | 7 |
| Glove box assembly/door | 1 | 96 | 1 | 5 |
| Cup holder | 1 | 46 | 1 | 18 |
| Tail light assembly | 1 | 41 | 1 | 5 |

**Lifetime units sold on multi-quantity listings (Browse `estimatedSoldQuantity`, first-pass probe).** New aftermarket units show where buyers replace a part at scale; used units show OEM pulls that sell repeatedly.

| Component | New units (lifetime) | New units / listing | Used units (lifetime) | Candidates | Ask-side CBs | Shortlisted |
|---|---|---|---|---|---|---|
| Center console lid / armrest | 15995 | 172.0 | 3 | 134 | 65 | 6 |
| Sun visor | 5990 | 75.8 | 53 | 99 | 37 | 0 |
| Third brake light (CHMSL) | 3295 | 549.2 | 0 | 20 | 8 | 2 |
| Master power window switch (driver) | 2875 | 50.4 | 83 | 203 | 17 | 0 |
| Cargo cover (retractable) | 1001 | 27.1 | 4 | 23 | 0 | 0 |
| Overhead console | 660 | 23.6 | 55 | 47 | 18 | 1 |
| Climate/heater control panel | 464 | 11.9 | 16 | 167 | 11 | 1 |
| Shift knob (manual/enthusiast) | 432 | 108.0 | 2 | 6 | 2 | 0 |
| Glove box assembly/door | 292 | 97.3 | 0 | 15 | 2 | 1 |
| Interior door handle | 235 | 78.3 | 0 | 78 | 0 | 0 |
| Spare tire cover | 164 | 54.7 | 0 | 4 | 1 | 0 |
| Cup holder | 145 | 9.7 | 0 | 45 | 27 | 1 |

**What the transaction data shows that the asking-price ranking missed:**
- **Electronics and lighting carry the volume and the margin.**
  - Prius multi-function displays: ~700 sold listings per 90 days against 14 active listings.
  - 2001–07 Highlander climate controls: ~560 per 90 days. Digital units sell for ~$244, manual ~$127.
  - Super Duty clusters, WK2 headlights and Lambda Bose amps each have hundreds of sales per 90 days.
  - Asking-price scoring ranked several of these below interior trim.
- **Console lids sell in volume but cheaply.** Most clear only $30–40 net. The aftermarket sells console lids and visors by the thousand (172 units per listing for lids), which caps used OEM prices.
- **Window switches are the clearest false positive.** Hundreds sell, but at $40–55 delivered, and the $15 yard price leaves under $15 net.
- **Market depth isn't the same as velocity.** The Econoline cup holder and spoiler brake lights sell only 15–90 per 90 days, but with little supply and high prices, so each pull is worth more than a fast-moving $50 part.

## OEM part numbers and compatibility (strongest opportunities)
Part numbers below come from **sold** titles (`data/sold_part_numbers.csv`, ≥2 independent sold listings). Where marked, they were checked against dealer or GM catalog pages (`data/oem_verification.csv`). Seller titles are not authoritative: match the label on the donor part.

- **GM-LAMBDA|amp** (PARTIAL (GM catalog names the part; fitment years from sellers)): GM Genuine Parts lists 25994310 as a radio speaker amplifier with PROGRAMMING REQUIRED; 25796753 and 25811051 are listed by sellers as superseded/alternate numbers. Seller fitment 2010-2017 Acadia/Traverse/Outlook/Enclave with Bose. List it as 'may require programming' to avoid returns. Sources: https://parts.gmparts.com/product/gm-genuine-parts-radio-speaker-amplifier-(programming-required)-25994310 | https://www.ebay.com/p/1434607631
- **TOY-PRIUS-XW20|mfd** (SELLER-CONSISTENT (no Toyota catalog confirmation)): 47081 is consistently described as the non-navigation display; 47220/47230 appear as both nav and non-nav in seller titles. Match the donor's part number and nav option exactly; sold medians: 47220 ~$216, 47230 ~$170, 47081 ~$168. Sources: https://www.ebay.com/itm/157083006466 | https://www.newegg.com/p/0N0-004P-02E75
- **TOY-HIGHLANDER-XU20|hvac_control** (SELLER-CONSISTENT (no Toyota catalog confirmation)): 48091 = manual control (sold ~$137); 48082 = digital/automatic (sold ~$248); 48250 = digital woodgrain (sold ~$350). Identify manual vs digital in the yard: digital units are the money. Sources: https://www.ebay.com/itm/157066555123 | https://www.ebay.com/itm/157442818857
- **TOY-SIENNA-XL30|slide_motor** (SELLER-CONSISTENT (Denso numbers on the motor; Toyota 85005-08 series per one listing)): Sold titles use the motor-label numbers 426605-10200/-10210 (left/right differ). Toyota 85620-08xxx numbers belong to the 2004-2010 Sienna; 2019-2020 uses 85006-08016 per dealer catalog. Record side + label number. Sources: https://parts.olathetoyota.com/oem-parts/toyota-power-sliding-door-motor-8500608016 | https://www.ebay.com/itm/325334361174
- **TOY-SIENNA-XL20|slide_motor** (DEALER CATALOG (85620-08053 fits 2004-2010 Sienna)): Dealer catalog lists 85620-08053 for 2004-2010 Sienna; sold titles use the motor-label number 426605-10060. Sources: https://parts.northparktoyota.com/oem-parts/toyota-power-sliding-door-motor-8562008053
- **CHR-LD|nav_radio** (FAILED ON SOLD DATA FOR YARD YEARS): 2011-2014 Charger radios sell for ~$96 median (yard cars are 2012/2014); only the 8.4in UConnect (RA3/RB5/UAQ) sells well (~$233 median across years). Pull only an 8.4in unit. Sources: CompsAPI sold data (data/compsapi_sold_items.csv)

## Next evidence to buy
- **CompsAPI, after the monthly reset:** nine second-wave queries are queued in `scripts/compsapi_run.py`. These are the CX-9, Charger and Flex headlights, Journey and Highlander amps, Compass radio, Sentra climate control, 328i headlight and Century console lid. After those, `data/compsapi_next_plan.csv` ranks 90 more.
- **Manual Terapeak (no quota):** run the first rows of `reports/terapeak_search_list.csv`. Each row has the exact keywords, filters and the BUY threshold. Enter results in `data/manual_sold_observations.csv`; `evidence.py` treats them like CompsAPI data.

| # | Terapeak keywords | Count only titles for years | BUY if |
|---|---|---|---|
| 1 | Silverado headlight | 2014-2018 | ≥6 sold in 90 days AND avg sold ≥ $130 AND ≤6 months of supply |
| 2 | Flex headlight | 2009-2019 | ≥6 sold in 90 days AND avg sold ≥ $130 AND ≤6 months of supply |
| 3 | CX-9 headlight | 2007-2015 | ≥6 sold in 90 days AND avg sold ≥ $130 AND ≤6 months of supply |
| 4 | Accord ABS | 2013-2017 | ≥6 sold in 90 days AND avg sold ≥ $159 AND ≤6 months of supply |
| 5 | Charger headlight | 2011-2023 | ≥6 sold in 90 days AND avg sold ≥ $130 AND ≤6 months of supply |
| 6 | Highlander amplifier | 2008-2013 | ≥6 sold in 90 days AND avg sold ≥ $71 AND ≤6 months of supply |
| 7 | Tacoma jack | 2005-2015 | ≥6 sold in 90 days AND avg sold ≥ $71 AND ≤6 months of supply |
| 8 | ES350 amplifier | 2007-2012 | ≥6 sold in 90 days AND avg sold ≥ $71 AND ≤6 months of supply |
| 9 | Sienna amplifier | 2011-2020 | ≥6 sold in 90 days AND avg sold ≥ $71 AND ≤6 months of supply |
| 10 | Sequoia climate control | 2000-2007 | ≥6 sold in 90 days AND avg sold ≥ $99 AND ≤6 months of supply |
| 11 | Journey amplifier | 2007-2020 | ≥6 sold in 90 days AND avg sold ≥ $71 AND ≤6 months of supply |
| 12 | 328i headlight | 2006-2011 | ≥6 sold in 90 days AND avg sold ≥ $130 AND ≤6 months of supply |
| 13 | Tucson climate control | 2005-2015 | ≥6 sold in 90 days AND avg sold ≥ $99 AND ≤6 months of supply |
| 14 | Compass radio | 2007-2017 | ≥6 sold in 90 days AND avg sold ≥ $165 AND ≤6 months of supply |
| 15 | Century console lid | 1997-2005 | ≥6 sold in 90 days AND avg sold ≥ $61 AND ≤6 months of supply |
| 16 | Focus headrest | 2000-2007 | ≥6 sold in 90 days AND avg sold ≥ $68 AND ≤6 months of supply |
| 17 | GMT-400 climate control | 1988-1999 | ≥6 sold in 90 days AND avg sold ≥ $99 AND ≤6 months of supply |
| 18 | 325i cluster | 1999-2006 | ≥6 sold in 90 days AND avg sold ≥ $125 AND ≤6 months of supply |
| 19 | RX330 amplifier | 2004-2009 | ≥6 sold in 90 days AND avg sold ≥ $71 AND ≤6 months of supply |
| 20 | Silverado amplifier | 2007-2013 | ≥6 sold in 90 days AND avg sold ≥ $71 AND ≤6 months of supply |

## Limitations
- **Coverage:** sold data covers 49 candidates (the highest-value ones with donors on the lot). Everything else is still asking-price evidence.
- **Window length:** CompsAPI returns the newest 240 sales per call. For busy searches the window is 5–30 days, and the 90-day rate is extrapolated from it. Seasonality isn't measured.
- **Missing fields:** no seller identity in the sold data, so seller concentration is unknown. Best Offer acceptance wasn't requested (`best_offer=verify` would add it, at the same cost).
- **Active-listing counts:** used for supply, these come from the eBay compatibility filter and are capped at 200 per query.
- **Price variants:** variants (HID vs halogen, digital vs manual, nav vs non-nav, colors) can move prices 2×. The medians mix them unless a variant split is shown.
