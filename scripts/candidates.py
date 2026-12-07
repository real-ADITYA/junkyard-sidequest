"""Candidate database (pre-validation). Built from public knowledge of common failures / loss / breakage.
Everything here is UNVALIDATED until scripts/validate.py attaches eBay evidence.
COMPONENTS: operational specs per component type. Weights/boxes are packaged estimates (to verify on a scale).
GENERATIONS: vehicle generations with eBay compatibility string (mid-generation year) and candidate components."""

# yard_item = exact Chesterfield price-list line (data/chesterfield_price_list.csv)
COMPONENTS = {
 "master_switch":   dict(name="Master power window switch (driver)", q="master window switch", must=["switch"], excl=["harness","pigtail","plug","connector","passenger","rear ","bezel only","trim only","cover only","for parts","broken","right","front right","rh "],
                         yard_item="POWER WINDOW SWITCH - MASTER", lb=1.0, box="8x6x4", mins=6, tools="trim tool, small flat screwdriver, 10mm socket (some)", test="bench: 12V + multimeter continuity per switch position; check every button/lock/auto-down; check backlight", prog="none", risk="low-med", notes="Failure: worn contacts/broken auto-down, cracked bezels. Match trim (auto-up, # of buttons, mirror control) and connector."),
 "sun_visor":       dict(name="Sun visor", q="sun visor", must=["visor"], excl=["clip","bracket","extension","organizer","mirror cover","universal","for parts"],
                         yard_item="SUN VISOR (INTERIOR)", lb=2.0, box="18x8x4", mins=4, tools="T25/T30 Torx, Phillips, trim tool", test="hinge holds at any angle; vanity mirror cover/light works (9V/12V); fabric clean, no sag/tears", prog="none", risk="low", notes="Failure: hinge loses tension, mirror cover breaks, fabric fades. Color + side (L/R) + vanity light option must match."),
 "int_door_handle": dict(name="Interior door handle", q=["interior door handle","inside door handle"], must=["handle"], excl=["exterior","outside","outer","for parts","broken","armrest","panel","trim panel","cable","rod","bezel only","grab","pull strap"],
                         yard_item="DOOR HANDLE INSIDE", lb=0.6, box="10x6x3", mins=8, tools="trim tool, Phillips, 10mm", test="visual: mounting tabs intact, chrome not peeling, lever springs back", prog="none", risk="low", notes="Failure: pot-metal/plastic levers snap; chrome peels. Side/position specific."),
 "ext_door_handle": dict(name="Exterior door handle", q=["exterior door handle","outside door handle"], must=["handle"], excl=["interior","inside","inner","for parts"],
                         yard_item="DOOR HANDLE OUTSIDE", lb=0.8, box="12x6x4", mins=15, tools="door panel tools, 10mm, flashlight", test="visual; rod clips intact; paint code", prog="none", risk="med", notes="Color/paint-code specific; removal requires door panel off on most."),
 "slide_door_handle":dict(name="Sliding door handle (minivan)", q="sliding door handle", must=["handle"], excl=["for parts"],
                         yard_item="DOOR HANDLE OUTSIDE", lb=0.8, box="12x6x4", mins=12, tools="trim tools, 10mm, Torx", test="cable/rod attachment intact; paint", prog="none", risk="med", notes="Minivan sliding door handles break from heavy use; often bought by color."),
 "hvac_control":    dict(name="Climate/heater control panel", q=["climate control","heater control"], must=["control"], excl=["knob only","for parts","bezel only","radio only","broken","pigtail","harness","actuator","core","blend","resistor","motor","valve","plug","connector","wire","hose","switch only","box","case","housing"],
                         yard_item="HEATER CONTROL-ELECTRONIC", lb=1.5, box="12x8x6", mins=15, tools="trim tool, 7/10mm, Phillips", test="electronic: bench 12V power-up for display/backlight; buttons click; manual: cables/knobs move", prog="none (most)", risk="med", notes="Failure: display pixels, knobs, rear defrost button, illumination."),
 "console_lid":     dict(name="Center console lid / armrest", q="center console lid", must=["lid"], excl=["assembly","complete","full console","floor console","w/lid","with lid","w/ lid","latch only","hinge only","media hub","sliding door","hinge only","cover only","for parts","aftermarket"],
                         yard_item="CONSOLE COVER", lb=3.0, box="16x12x6", mins=5, tools="10mm, Phillips, T30", test="latch works; hinge tight; vinyl/leather condition", prog="none", risk="low", notes="Failure: latch breaks, vinyl tears. Color specific."),
 "overhead_console":dict(name="Overhead console", q="overhead console", must=["console"], excl=["for parts"],
                         yard_item="DOMELIGHT", lb=2.0, box="16x10x5", mins=6, tools="trim tool, Phillips", test="lights/garage/compass power-up 12V", prog="none", risk="low-med", notes="Sunglass door hinges break; color/options (HomeLink, sunroof, OnStar) vary."),
 "glove_box":       dict(name="Glove box assembly/door", q="glove box", must=["glove"], excl=["latch","for parts","damper","lock","light","switch","hinge","strut","bumper","stop"],
                         yard_item="GLOVE BOX ASSEM", lb=4.0, box="20x12x8", mins=8, tools="Phillips, 10mm, trim tool", test="latch, lock, light", prog="none", risk="low", notes="Latch/hinge failure; color specific."),
 "cupholder":       dict(name="Cup holder", q="cup holder", must=["cup"], excl=["for parts","aftermarket"],
                         yard_item="CUPHOLDER", lb=0.7, box="10x8x4", mins=6, tools="trim tool, Phillips/Torx", test="mechanism opens/closes, springs/arms intact", prog="none", risk="low", notes="Famous breakers: VW Mk4, BMW E46/E90, Mercedes W163/W203, Jeep."),
 "cargo_cover":     dict(name="Cargo cover (retractable)", q="cargo cover", must=["cargo","cover"], excl=["net","for parts","floor","mat","aftermarket","bumper","fuel","valve","vent","trim","molding","bezel","panel","hinge","bracket","clip"],
                         yard_item="CARGO COVER", lb=9.0, box="44x8x8", mins=2, tools="none", test="retracts fully, end caps intact, no stains", prog="none", risk="low", notes="Often missing on used SUVs (dealer adds). Oversize-ish box: ship cost matters."),
 "cargo_table":     dict(name="Cargo floor / picnic table", q="picnic table", must=["table"], excl=["for parts"],
                         yard_item="CARGO TABLE", lb=12.0, box="34x22x4", mins=2, tools="none", test="legs fold, surface intact", prog="none", risk="low", notes="Honda CR-V 2002-06 picnic table is a known collectible-ish item."),
 "third_brake":     dict(name="Third brake light (CHMSL)", q="third brake light", must=["light"], excl=["led strip","aftermarket","smoked","for parts","harness","bulb","socket","gasket"],
                         yard_item="THIRD BRAKE LIGHT", lb=2.0, box="18x6x5", mins=8, tools="T15/T20 Torx, 7mm, trim tool", test="12V: brake + cargo lamp illuminate; lens not cracked/hazed", prog="none", risk="low-med", notes="Trucks: cargo-light leaks, cracked lens."),
 "fourwd_switch":   dict(name="4WD selector switch", q="4wd switch", must=["switch"], excl=["for parts"],
                         yard_item="MISC.ELECTRICAL SWITCH", lb=0.5, box="8x6x4", mins=6, tools="trim tool, Phillips", test="multimeter resistance per position; backlight", prog="none", risk="med", notes="Known failure on GMT800/900, F-150, Ram; aftermarket exists."),
 "headlight_switch":dict(name="Headlight switch", q="headlight switch", must=["switch"], excl=["for parts"],
                         yard_item="HEAD LAMP SWITCH", lb=0.5, box="8x6x4", mins=8, tools="trim tool, 7mm", test="multimeter per position; dimmer", prog="none", risk="med", notes=""),
 "center_cap":      dict(name="Wheel center cap (OEM)", q="center cap", must=["cap"], excl=["sticker","decal","aftermarket","replica","emblem only","for parts"],
                         yard_item="WHEEL CENTER CAP", lb=0.4, box="8x8x3", mins=1, tools="flat screwdriver / trim tool", test="all clips intact, finish not peeling", prog="none", risk="low", notes="Match OD/clip style + part number. Sets of 4 earn more."),
 "spare_cover":     dict(name="Spare tire cover", q="spare tire cover", must=["cover"], excl=["aftermarket","for parts","universal"],
                         yard_item="SPARE TIRE COVER", lb=10.0, box="32x32x10", mins=3, tools="10mm", test="visual", prog="none", risk="low", notes=""),
 "jack_kit":        dict(name="OEM jack / tool kit", q="jack tool kit", must=["jack"], excl=["floor jack","for parts","trim","module","radio","holder","retainer","mount","aux","bracket only","usb"],
                         yard_item="JACK", lb=6.0, box="16x8x6", mins=3, tools="none", test="jack screw turns freely", prog="none", risk="low", notes="Missing in many used vehicles; yard price JACK $12 + handle $4 + lug wrench $5."),
 "mirror_switch":   dict(name="Power mirror switch", q="mirror switch", must=["switch"], excl=["for parts","master"],
                         yard_item="MISC.ELECTRICAL SWITCH", lb=0.4, box="6x4x3", mins=6, tools="trim tool", test="multimeter per direction", prog="none", risk="med", notes=""),
 "auto_dim_mirror": dict(name="Auto-dimming rearview mirror (HomeLink/compass)", q="auto dimming rear view mirror homelink", must=["mirror"], excl=["for parts","glass only","side","door"],
                         yard_item="MIRROR INSIDE ELECTRIC", lb=1.5, box="12x8x5", mins=3, tools="T15 Torx / mirror removal tool", test="12V bench: dimming gel clear (no bubbles/leaks), HomeLink LED, compass", prog="none (HomeLink re-learn by buyer)", risk="med", notes="Gentex-made; mounts shared widely. Leaking electrochromic gel = defect."),
 "key_fob":         dict(name="OEM key fob / smart key", q="oem key fob", must=[], excl=["shell only","case only","aftermarket","for parts"],
                         yard_item="KEY FOB", lb=0.2, box="6x4x2", mins=1, tools="none", test="LED blink on button press (CR2032 test)", prog="REQUIRED by buyer (dealer/locksmith/OBD)", risk="med-high", notes="List by FCC ID + part number. Some smart keys are locked once programmed — list clearly."),
 "fog_light":       dict(name="Fog light (OEM)", q="fog light", must=["fog"], excl=["aftermarket","led kit","bezel only","cover only","for parts"],
                         yard_item="FOG LAMP", lb=2.0, box="10x8x6", mins=10, tools="7/10mm, trim clips", test="12V bulb lights; lens clear; tabs intact", prog="none", risk="low-med", notes="Collision-prone; check tabs."),
 "fuel_door":       dict(name="Fuel filler door", q="fuel door", must=["door"], excl=["for parts","aftermarket","lock"],
                         yard_item="FUEL FILLER DOOR", lb=1.0, box="12x10x3", mins=3, tools="Phillips/10mm", test="hinge spring", prog="none", risk="low", notes="Paint code specific."),
 "door_lock_act":   dict(name="Door lock actuator", q="door lock actuator", must=["actuator"], excl=["for parts"],
                         yard_item="POWER DOOR LOCK ACTUATOR", lb=1.5, box="10x8x4", mins=20, tools="door panel tools, Torx, 10mm", test="12V: lock/unlock both directions", prog="none", risk="high", notes="Used units fail the same way as the buyer's; high return risk."),
 "tipm":            dict(name="Totally Integrated Power Module (TIPM)", q="tipm", must=["tipm"], excl=["for parts","cover only"],
                         yard_item="FUSE BOX", lb=4.0, box="12x10x8", mins=15, tools="10mm, flat screwdriver", test="visual (burnt/corrosion); real test only in vehicle", prog="VIN-programming on many 2011+ units", risk="high", notes="High return risk; only plug-and-play years."),
 "shift_knob":      dict(name="Shift knob (manual/enthusiast)", q="shift knob", must=["knob"], excl=["aftermarket","for parts","universal"],
                         yard_item="SHIFT KNOB", lb=0.5, box="6x6x4", mins=2, tools="none / pliers", test="visual (leather wear)", prog="none", risk="low", notes=""),
 "headrest":        dict(name="Headrest", q="headrest", must=["headrest"], excl=["for parts","dvd","monitor"],
                         yard_item="HEADREST", lb=3.0, box="14x12x6", mins=1, tools="none", test="visual, color", prog="none", risk="low", notes=""),
 "floor_mats":      dict(name="OEM all-weather floor mats", q="all weather floor mats oem", must=["mat"], excl=["carpet","aftermarket","universal"],
                         yard_item="FLOOR MATS", lb=8.0, box="30x20x5", mins=2, tools="none", test="visual; clean", prog="none", risk="low", notes="Bulky; only rubber/liner sets."),
}

# gen_id: (make, model, years, compat "Year:YYYY;Make:X;Model:Y", why-popular/notes, [components])
GENERATIONS = {
 # ---------------- TOYOTA / LEXUS ----------------
 "TOY-CAMRY-XV40": ("Toyota","Camry","2007-2011","Year:2009;Make:Toyota;Model:Camry","#1 US car for years; huge salvage supply",["master_switch","sun_visor","hvac_control","console_lid","int_door_handle"]),
 "TOY-CAMRY-XV50": ("Toyota","Camry","2012-2014","Year:2013;Make:Toyota;Model:Camry","Very high volume",["master_switch","sun_visor","console_lid"]),
 "TOY-COROLLA-E140":("Toyota","Corolla","2009-2013","Year:2011;Make:Toyota;Model:Corolla","Very high volume",["master_switch","sun_visor","hvac_control"]),
 "TOY-RAV4-XA30":  ("Toyota","RAV4","2006-2012","Year:2009;Make:Toyota;Model:RAV4","Popular CUV; visor hinge complaints",["sun_visor","master_switch","cargo_cover","spare_cover","hvac_control"]),
 "TOY-RAV4-XA40":  ("Toyota","RAV4","2013-2018","Year:2015;Make:Toyota;Model:RAV4","Popular CUV; visor breakage widely reported",["sun_visor","cargo_cover","master_switch"]),
 "TOY-HIGHLANDER-XU40":("Toyota","Highlander","2008-2013","Year:2010;Make:Toyota;Model:Highlander","Popular 3-row",["master_switch","sun_visor","cargo_cover","hvac_control"]),
 "TOY-SIENNA-XL20":("Toyota","Sienna","2004-2010","Year:2007;Make:Toyota;Model:Sienna","Minivan; sliding door handle breakage",["slide_door_handle","master_switch","overhead_console","hvac_control"]),
 "TOY-SIENNA-XL30":("Toyota","Sienna","2011-2020","Year:2014;Make:Toyota;Model:Sienna","Minivan",["slide_door_handle","master_switch"]),
 "TOY-TACOMA-N200":("Toyota","Tacoma","2005-2015","Year:2010;Make:Toyota;Model:Tacoma","Cult truck, high used values, owners repair",["master_switch","hvac_control","int_door_handle","console_lid","overhead_console","glove_box","center_cap","jack_kit"]),
 "TOY-TUNDRA-XK50":("Toyota","Tundra","2007-2013","Year:2010;Make:Toyota;Model:Tundra","Full-size truck",["master_switch","console_lid","hvac_control","int_door_handle"]),
 "TOY-4RUNNER-N210":("Toyota","4Runner","2003-2009","Year:2006;Make:Toyota;Model:4Runner","Enthusiast SUV, long-lived",["master_switch","hvac_control","console_lid","sun_visor"]),
 "TOY-PRIUS-XW20": ("Toyota","Prius","2004-2009","Year:2007;Make:Toyota;Model:Prius","High mileage fleet; hybrid owners keep cars",["hvac_control","cargo_cover","master_switch"]),
 "TOY-PRIUS-XW30": ("Toyota","Prius","2010-2015","Year:2012;Make:Toyota;Model:Prius","Hybrid volume",["cargo_cover","master_switch","shift_knob"]),
 "LEX-RX-XU30":    ("Lexus","RX330/RX350","2004-2009","Year:2007;Make:Lexus;Model:RX350","Luxury CUV, dealer parts expensive",["master_switch","console_lid","sun_visor","int_door_handle"]),
 "LEX-ES-XV40":    ("Lexus","ES350","2007-2012","Year:2009;Make:Lexus;Model:ES350","Luxury sedan",["master_switch","sun_visor"]),
 "LEX-GX470":      ("Lexus","GX470","2003-2009","Year:2006;Make:Lexus;Model:GX470","Enthusiast overlanders",["master_switch","sun_visor","hvac_control"]),
 # ---------------- HONDA / ACURA ----------------
 "HON-ACCORD-7":   ("Honda","Accord","2003-2007","Year:2005;Make:Honda;Model:Accord","Huge volume; climate display failures",["master_switch","hvac_control","console_lid","sun_visor","ext_door_handle"]),
 "HON-ACCORD-8":   ("Honda","Accord","2008-2012","Year:2010;Make:Honda;Model:Accord","Huge volume; master switch failures",["master_switch","hvac_control","console_lid","sun_visor","int_door_handle"]),
 "HON-CIVIC-8":    ("Honda","Civic","2006-2011","Year:2008;Make:Honda;Model:Civic","Huge volume; enthusiast + commuters",["master_switch","hvac_control","console_lid","sun_visor","int_door_handle"]),
 "HON-CIVIC-7":    ("Honda","Civic","2001-2005","Year:2003;Make:Honda;Model:Civic","Old but numerous",["master_switch","int_door_handle"]),
 "HON-CRV-2":      ("Honda","CR-V","2002-2006","Year:2004;Make:Honda;Model:CR-V","Very common; picnic table",["master_switch","int_door_handle","cargo_table","spare_cover"]),
 "HON-CRV-3":      ("Honda","CR-V","2007-2011","Year:2009;Make:Honda;Model:CR-V","Very common",["master_switch","cargo_cover","sun_visor","console_lid","hvac_control"]),
 "HON-CRV-4":      ("Honda","CR-V","2012-2016","Year:2014;Make:Honda;Model:CR-V","Very common",["master_switch","cargo_cover","hvac_control","sun_visor"]),
 "HON-ODYSSEY-3":  ("Honda","Odyssey","2005-2010","Year:2007;Make:Honda;Model:Odyssey","Minivan; sliding door handle failures",["slide_door_handle","master_switch","hvac_control","overhead_console"]),
 "HON-ODYSSEY-4":  ("Honda","Odyssey","2011-2017","Year:2013;Make:Honda;Model:Odyssey","Minivan",["slide_door_handle","master_switch"]),
 "HON-PILOT-1":    ("Honda","Pilot","2003-2008","Year:2006;Make:Honda;Model:Pilot","3-row SUV",["master_switch","hvac_control","console_lid","cargo_cover"]),
 "HON-PILOT-2":    ("Honda","Pilot","2009-2015","Year:2012;Make:Honda;Model:Pilot","3-row SUV",["master_switch","hvac_control","console_lid","cargo_cover"]),
 "HON-ELEMENT":    ("Honda","Element","2003-2011","Year:2007;Make:Honda;Model:Element","Cult following, discontinued",["hvac_control","master_switch","sun_visor"]),
 "ACU-TL-3":       ("Acura","TL","2004-2008","Year:2006;Make:Acura;Model:TL","Enthusiast; climate display failures",["master_switch","hvac_control","sun_visor"]),
 "ACU-MDX-2":      ("Acura","MDX","2007-2013","Year:2010;Make:Acura;Model:MDX","Luxury 3-row",["master_switch","cargo_cover"]),
 # ---------------- NISSAN / INFINITI ----------------
 "NIS-ALTIMA-4":   ("Nissan","Altima","2007-2012","Year:2009;Make:Nissan;Model:Altima","Huge fleet/rental volume",["master_switch","hvac_control","sun_visor","console_lid"]),
 "NIS-ALTIMA-5":   ("Nissan","Altima","2013-2018","Year:2015;Make:Nissan;Model:Altima","Huge volume",["master_switch","sun_visor"]),
 "NIS-ROGUE-1":    ("Nissan","Rogue","2008-2013","Year:2010;Make:Nissan;Model:Rogue","Popular CUV",["master_switch","cargo_cover"]),
 "NIS-FRONTIER-D40":("Nissan","Frontier/Xterra","2005-2015","Year:2010;Make:Nissan;Model:Frontier","Long-running truck",["master_switch","overhead_console","hvac_control","int_door_handle"]),
 "NIS-PATHFINDER-R51":("Nissan","Pathfinder","2005-2012","Year:2008;Make:Nissan;Model:Pathfinder","SUV",["master_switch","hvac_control"]),
 "NIS-MURANO-Z50": ("Nissan","Murano","2003-2007","Year:2005;Make:Nissan;Model:Murano","CUV",["hvac_control","master_switch"]),
 "INF-G35-V35":    ("Infiniti","G35","2003-2006","Year:2005;Make:Infiniti;Model:G35","Enthusiast",["master_switch","hvac_control","int_door_handle"]),
 "INF-G37-V36":    ("Infiniti","G37/G25","2008-2013","Year:2010;Make:Infiniti;Model:G37","Enthusiast; interior handle chrome peeling",["int_door_handle","master_switch"]),
 # ---------------- SUBARU / MAZDA ----------------
 "SUB-OUTBACK-4":  ("Subaru","Outback/Legacy","2010-2014","Year:2012;Make:Subaru;Model:Outback","Loyal owners, high miles",["master_switch","hvac_control","cargo_cover","console_lid"]),
 "SUB-FORESTER-3": ("Subaru","Forester","2009-2013","Year:2011;Make:Subaru;Model:Forester","Loyal owners",["master_switch","cargo_cover","sun_visor"]),
 "SUB-IMPREZA-3":  ("Subaru","Impreza/WRX","2008-2014","Year:2011;Make:Subaru;Model:Impreza","Enthusiast",["shift_knob","master_switch","hvac_control"]),
 "MAZ-3-BK":       ("Mazda","Mazda3","2004-2009","Year:2007;Make:Mazda;Model:3","Common; HVAC knob issues",["hvac_control","master_switch","console_lid"]),
 "MAZ-MX5-NC":     ("Mazda","MX-5 Miata","2006-2015","Year:2009;Make:Mazda;Model:MX-5 Miata","Enthusiast",["master_switch","sun_visor","hvac_control","int_door_handle"]),
 "MAZ-MX5-NB":     ("Mazda","MX-5 Miata","1999-2005","Year:2001;Make:Mazda;Model:MX-5 Miata","Enthusiast, aging interiors",["sun_visor","hvac_control","int_door_handle","console_lid"]),
 # ---------------- FORD / LINCOLN ----------------
 "FOR-F150-11":    ("Ford","F-150","2004-2008","Year:2006;Make:Ford;Model:F-150","Best-selling vehicle in US",["master_switch","int_door_handle","sun_visor","hvac_control","console_lid","overhead_console","third_brake","center_cap","fourwd_switch"]),
 "FOR-F150-12":    ("Ford","F-150","2009-2014","Year:2011;Make:Ford;Model:F-150","Best-selling vehicle in US",["master_switch","int_door_handle","hvac_control","console_lid","third_brake","center_cap","fourwd_switch","sun_visor"]),
 "FOR-F150-13":    ("Ford","F-150","2015-2020","Year:2017;Make:Ford;Model:F-150","Best-selling vehicle in US",["master_switch","console_lid","third_brake"]),
 "FOR-SD-1":       ("Ford","F-250/F-350 Super Duty","1999-2007","Year:2004;Make:Ford;Model:F-250 Super Duty","Work trucks kept forever",["int_door_handle","master_switch","overhead_console","sun_visor","console_lid"]),
 "FOR-SD-2":       ("Ford","F-250/F-350 Super Duty","2008-2016","Year:2012;Make:Ford;Model:F-250 Super Duty","Work trucks kept forever",["master_switch","int_door_handle","console_lid","overhead_console"]),
 "FOR-EXPLORER-3": ("Ford","Explorer","2002-2005","Year:2004;Make:Ford;Model:Explorer","Very common",["master_switch","int_door_handle","hvac_control","overhead_console"]),
 "FOR-EXPLORER-5": ("Ford","Explorer","2011-2019","Year:2015;Make:Ford;Model:Explorer","Very common",["master_switch","cargo_cover","console_lid"]),
 "FOR-ESCAPE-2":   ("Ford","Escape","2008-2012","Year:2010;Make:Ford;Model:Escape","Very common",["master_switch","console_lid","hvac_control"]),
 "FOR-ESCAPE-3":   ("Ford","Escape","2013-2019","Year:2015;Make:Ford;Model:Escape","Very common",["master_switch","cargo_cover"]),
 "FOR-FUSION-1":   ("Ford","Fusion","2010-2012","Year:2011;Make:Ford;Model:Fusion","Very common",["master_switch","hvac_control","console_lid"]),
 "FOR-MUSTANG-S197":("Ford","Mustang","2005-2009","Year:2007;Make:Ford;Model:Mustang","Enthusiast",["master_switch","sun_visor","console_lid","hvac_control","center_cap"]),
 "FOR-RANGER-3":   ("Ford","Ranger","1998-2011","Year:2005;Make:Ford;Model:Ranger","Cult small truck, discontinued",["int_door_handle","master_switch","hvac_control","glove_box"]),
 "FOR-EXPEDITION-2":("Ford","Expedition","2003-2006","Year:2005;Make:Ford;Model:Expedition","Full-size SUV",["master_switch","overhead_console"]),
 "FOR-EDGE-1":     ("Ford","Edge","2007-2014","Year:2010;Make:Ford;Model:Edge","Common CUV",["master_switch","cargo_cover"]),
 # ---------------- GM ----------------
 "GM-GMT800":      ("Chevrolet/GMC","Silverado/Sierra 1500","1999-2006","Year:2004;Make:Chevrolet;Model:Silverado 1500","Massive fleet still on road",["int_door_handle","master_switch","hvac_control","console_lid","glove_box","sun_visor","overhead_console","fourwd_switch","third_brake","headlight_switch","center_cap"]),
 "GM-GMT900":      ("Chevrolet/GMC","Silverado/Sierra 1500","2007-2013","Year:2010;Make:Chevrolet;Model:Silverado 1500","Massive fleet still on road",["master_switch","int_door_handle","sun_visor","hvac_control","console_lid","overhead_console","fourwd_switch","third_brake","headlight_switch","center_cap"]),
 "GM-K2XX":        ("Chevrolet/GMC","Silverado/Sierra 1500","2014-2018","Year:2016;Make:Chevrolet;Model:Silverado 1500","Massive fleet",["master_switch","console_lid","sun_visor"]),
 "GM-GMT800-SUV":  ("Chevrolet/GMC","Tahoe/Suburban/Yukon","2000-2006","Year:2004;Make:Chevrolet;Model:Tahoe","Full-size SUVs",["master_switch","console_lid","overhead_console","sun_visor"]),
 "GM-GMT900-SUV":  ("Chevrolet/GMC","Tahoe/Suburban/Yukon","2007-2014","Year:2010;Make:Chevrolet;Model:Tahoe","Full-size SUVs",["master_switch","console_lid","overhead_console","sun_visor","hvac_control"]),
 "GM-GMT360":      ("Chevrolet/GMC","Trailblazer/Envoy","2002-2009","Year:2005;Make:Chevrolet;Model:Trailblazer","Known master switch & HVAC failures",["master_switch","hvac_control","int_door_handle","overhead_console"]),
 "GM-IMPALA-9":    ("Chevrolet","Impala","2006-2013","Year:2009;Make:Chevrolet;Model:Impala","Fleet volume",["master_switch","sun_visor","hvac_control"]),
 "GM-MALIBU-7":    ("Chevrolet","Malibu","2008-2012","Year:2010;Make:Chevrolet;Model:Malibu","Common",["master_switch","hvac_control"]),
 "GM-EQUINOX-2":   ("Chevrolet/GMC","Equinox/Terrain","2010-2017","Year:2013;Make:Chevrolet;Model:Equinox","Very common CUV",["hvac_control","master_switch","cargo_cover"]),
 "GM-LAMBDA":      ("Chevrolet/GMC/Buick","Traverse/Acadia/Enclave","2007-2017","Year:2012;Make:GMC;Model:Acadia","3-row CUV",["hvac_control","master_switch","cargo_cover","console_lid"]),
 "GM-COLORADO-1":  ("Chevrolet/GMC","Colorado/Canyon","2004-2012","Year:2008;Make:Chevrolet;Model:Colorado","Small truck",["master_switch","int_door_handle","hvac_control"]),
 "GM-CAMARO-5":    ("Chevrolet","Camaro","2010-2015","Year:2012;Make:Chevrolet;Model:Camaro","Enthusiast",["master_switch","console_lid","sun_visor"]),
 # ---------------- STELLANTIS ----------------
 "RAM-DR":         ("Dodge","Ram 1500","2002-2008","Year:2005;Make:Dodge;Model:Ram 1500","Very common truck",["master_switch","hvac_control","console_lid","int_door_handle","overhead_console","glove_box"]),
 "RAM-DS":         ("Ram","1500","2009-2018","Year:2013;Make:Ram;Model:1500","Very common truck",["master_switch","hvac_control","console_lid","overhead_console"]),
 "JEEP-WJ":        ("Jeep","Grand Cherokee","1999-2004","Year:2002;Make:Jeep;Model:Grand Cherokee","Known master switch failures",["master_switch","int_door_handle","hvac_control","overhead_console"]),
 "JEEP-WK":        ("Jeep","Grand Cherokee","2005-2010","Year:2007;Make:Jeep;Model:Grand Cherokee","Common",["master_switch","int_door_handle","console_lid"]),
 "JEEP-WK2":       ("Jeep","Grand Cherokee","2011-2021","Year:2014;Make:Jeep;Model:Grand Cherokee","Common",["master_switch","hvac_control","console_lid"]),
 "JEEP-JK":        ("Jeep","Wrangler","2007-2018","Year:2012;Make:Jeep;Model:Wrangler","Huge enthusiast market",["master_switch","hvac_control","sun_visor","glove_box","console_lid","center_cap","third_brake"]),
 "JEEP-TJ":        ("Jeep","Wrangler","1997-2006","Year:2002;Make:Jeep;Model:Wrangler","Huge enthusiast market",["hvac_control","glove_box","sun_visor","console_lid"]),
 "JEEP-KJ":        ("Jeep","Liberty","2002-2007","Year:2005;Make:Jeep;Model:Liberty","Known window switch failures",["master_switch","int_door_handle","hvac_control"]),
 "DOD-RT":         ("Dodge/Chrysler","Grand Caravan/Town & Country","2008-2016","Year:2012;Make:Dodge;Model:Grand Caravan","Minivan volume",["slide_door_handle","overhead_console","master_switch","hvac_control","tipm"]),
 "CHR-LX":         ("Chrysler/Dodge","300/Charger/Magnum","2005-2010","Year:2007;Make:Chrysler;Model:300","Common",["master_switch","hvac_control","console_lid"]),
 "DOD-CHALLENGER-3":("Dodge","Challenger","2008-2014","Year:2011;Make:Dodge;Model:Challenger","Enthusiast",["master_switch","console_lid","sun_visor"]),
 "DOD-DURANGO-2":  ("Dodge","Durango/Dakota","2004-2009","Year:2006;Make:Dodge;Model:Durango","Common",["master_switch","hvac_control"]),
 "JEEP-MK":        ("Jeep","Patriot/Compass","2007-2017","Year:2012;Make:Jeep;Model:Patriot","Common",["master_switch","hvac_control"]),
 # ---------------- HYUNDAI / KIA ----------------
 "HYU-SONATA-6":   ("Hyundai","Sonata","2011-2014","Year:2012;Make:Hyundai;Model:Sonata","High volume",["master_switch","hvac_control"]),
 "HYU-ELANTRA-5":  ("Hyundai","Elantra","2011-2016","Year:2013;Make:Hyundai;Model:Elantra","High volume",["master_switch","hvac_control"]),
 "HYU-SANTAFE-2":  ("Hyundai","Santa Fe","2007-2012","Year:2009;Make:Hyundai;Model:Santa Fe","Common",["master_switch","int_door_handle"]),
 "KIA-SOUL-1":     ("Kia","Soul","2010-2013","Year:2011;Make:Kia;Model:Soul","Common",["hvac_control","master_switch"]),
 "KIA-OPTIMA-3":   ("Kia","Optima","2011-2015","Year:2013;Make:Kia;Model:Optima","High volume",["master_switch"]),
 # ---------------- VW / AUDI ----------------
 "VW-MK4":         ("Volkswagen","Jetta/Golf/GTI Mk4","1999-2005","Year:2003;Make:Volkswagen;Model:Jetta","Famous cupholder/handle failures; enthusiasts",["cupholder","int_door_handle","master_switch","hvac_control"]),
 "VW-MK5":         ("Volkswagen","Jetta/Golf/GTI Mk5-6","2005-2014","Year:2009;Make:Volkswagen;Model:Jetta","Common",["master_switch","int_door_handle","hvac_control"]),
 "VW-BEETLE-1":    ("Volkswagen","New Beetle","1998-2010","Year:2004;Make:Volkswagen;Model:Beetle","Cult",["master_switch","int_door_handle"]),
 "AUD-A4-B67":     ("Audi","A4","2002-2008","Year:2005;Make:Audi;Model:A4","Enthusiast; HVAC display failures",["hvac_control","master_switch","cupholder"]),
 # ---------------- BMW / MERCEDES / VOLVO ----------------
 "BMW-E46":        ("BMW","3 Series E46","1999-2006","Year:2003;Make:BMW;Model:325i","Enthusiast; cupholders & door pulls break",["cupholder","int_door_handle","master_switch","hvac_control","glove_box"]),
 "BMW-E90":        ("BMW","3 Series E90","2006-2011","Year:2008;Make:BMW;Model:328i","Door pull trim breaks",["int_door_handle","cupholder","master_switch"]),
 "BMW-E53":        ("BMW","X5 E53","2000-2006","Year:2003;Make:BMW;Model:X5","Enthusiast",["master_switch","hvac_control"]),
 "MB-W163":        ("Mercedes-Benz","ML W163","1998-2005","Year:2002;Make:Mercedes-Benz;Model:ML320","Cupholder/handle failures",["cupholder","master_switch","int_door_handle"]),
 "MB-W164":        ("Mercedes-Benz","ML W164","2006-2011","Year:2008;Make:Mercedes-Benz;Model:ML350","Common",["master_switch","cupholder"]),
 "MB-W203":        ("Mercedes-Benz","C-Class W203","2001-2007","Year:2004;Make:Mercedes-Benz;Model:C230","Common",["cupholder","master_switch","hvac_control"]),
 "VOL-XC90-1":     ("Volvo","XC90","2003-2014","Year:2008;Make:Volvo;Model:XC90","Long-lived",["master_switch","hvac_control","cargo_cover"]),
}

# Cross-make component searches (no compat filter), extracted by brand.
CROSS = {
 "XM-KEYFOB-TOY": ("Toyota/Lexus","key_fob","toyota oem key fob remote"),
 "XM-KEYFOB-HON": ("Honda/Acura","key_fob","honda oem key fob remote"),
 "XM-KEYFOB-FORD":("Ford","key_fob","ford oem key fob remote"),
 "XM-KEYFOB-GM":  ("GM","key_fob","gm chevrolet oem key fob remote"),
 "XM-MIRROR-GM":  ("GM","auto_dim_mirror","gm auto dimming rear view mirror onstar"),
 "XM-MIRROR-TOY": ("Toyota","auto_dim_mirror","toyota auto dimming rear view mirror homelink"),
 "XM-MIRROR-FORD":("Ford","auto_dim_mirror","ford auto dimming rear view mirror"),
 "XM-MIRROR-HON": ("Honda","auto_dim_mirror","honda auto dimming rear view mirror homelink"),
 "XM-CAP-TOY":    ("Toyota","center_cap","toyota oem center cap"),
 "XM-CAP-HON":    ("Honda","center_cap","honda oem center cap"),
 "XM-CAP-GM":     ("GM","center_cap","chevrolet oem center cap"),
 "XM-CAP-FORD":   ("Ford","center_cap","ford oem center cap"),
 "XM-CAP-LEX":    ("Lexus","center_cap","lexus oem center cap"),
 "XM-CAP-MB":     ("Mercedes-Benz","center_cap","mercedes oem center cap"),
}

# Coverage expansion (2026-12-07): vehicle-specific component types (TCM, ESCL, clusters, displays, modules...).
from components_ext import EXT as _EXT
COMPONENTS.update(_EXT)

# Coverage expansion (2026-12-07): every generation in data/coverage_matrix.csv becomes a candidate generation.
# LEGACY_* keep the first pass exactly as it was, for the audit. Hypothesis components come from generations_all.py,
# market-discovered components from data/discovered_components.json (written by scripts/discover.py).
import os as _os, json as _json
LEGACY_GENERATIONS = {k: (v[0], v[1], v[2], v[3], v[4], list(v[5])) for k, v in GENERATIONS.items()}
import generations_all as _GA
ORIGIN = {}  # (gid, comp) -> "legacy" | "hypothesis" | "discovered" | "shared"
for gid, g in GENERATIONS.items():
    for c in g[5]: ORIGIN[(gid, c)] = "legacy"
for g in _GA.GENS:
    mk, md = g["compat"].split("|"); mid = (g["y0"] + g["y1"]) // 2
    if g["gid"] in GENERATIONS:
        old = GENERATIONS[g["gid"]]
        GENERATIONS[g["gid"]] = old[:5] + (old[5] + [c for c in g["hyp"] if c not in old[5]],)
    else:
        GENERATIONS[g["gid"]] = (g["make"], g["model"], f'{g["y0"]}-{g["y1"]}', f"Year:{mid};Make:{mk};Model:{md}", g["why"], list(g["hyp"]))
    for c in g["hyp"]: ORIGIN.setdefault((g["gid"], c), "hypothesis")
for _sid, _c, _gl, _compat, _why in _GA.SHARED:
    for _gid in _gl: ORIGIN[(_gid, _c)] = ORIGIN.get((_gid, _c), "shared") if ORIGIN.get((_gid, _c)) == "legacy" else "shared"
_DISC = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), "data", "discovered_components.json")
if _os.path.exists(_DISC):
    for _gid, _comps in _json.load(open(_DISC)).items():
        if _gid in GENERATIONS:
            g = GENERATIONS[_gid]
            GENERATIONS[_gid] = g[:5] + (g[5] + [c for c in _comps if c in COMPONENTS and c not in g[5]],)
            for c in _comps: ORIGIN.setdefault((_gid, c), "discovered")
