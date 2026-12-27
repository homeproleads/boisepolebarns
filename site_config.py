"""Site config for boisepolebarns.com (Boise / Treasure Valley, Idaho - Ada & Canyon counties) - pole barns and post-frame buildings."""

ADA_PF = ("Ada County Development Services, post frame building submittal requirements", "https://adacounty.id.gov/developmentservices/wp-content/uploads/sites/37/Post_Frame_letter.pdf")
ADA_AG = ("Ada County agricultural structure zoning certificate application", "https://adacounty.id.gov/developmentservices/wp-content/uploads/sites/37/Agricultural-Structure-Final-2025.pdf")
ADA_DS = ("Ada County Development Services permitting", "https://adacounty.id.gov/developmentservices/permitting-division/")
CANYON_AG = ("Canyon County agricultural building exemption", "https://www.canyoncounty.id.gov/wp-content/uploads/2026/09/Agricultural-Building-Exemption-Rev.pdf")
CANYON_BLDG = ("Canyon County Building Department", "https://www.canyoncounty.id.gov/development-services/building-department/")
DOPL = ("Idaho DOPL contractor registration FAQ", "https://dopl.idaho.gov/con/con-faq/")
BOISE = ("City of Boise homeowner's guide", "https://www.cityofboise.org/departments/planning-and-development-services/building/homeowners-guide/")
MERIDIAN = ("City of Meridian residential detached accessory structures", "https://engage.goenumerate.com/site/10417/files/10417/dyn398999/Accessory%20Structures%20City%20of%20Meridian.pdf")
EAGLE = ("City of Eagle Building Division", "https://www.cityofeagle.org/153/Building")
STAR = ("City of Star Building Department", "https://staridaho.org/1243/Building-Department")
NAMPA = ("City of Nampa residential FAQ", "https://www.cityofnampa.us/1380/Residential-FAQ")
CALDWELL = ("City of Caldwell Building Safety Division", "https://www.cityofcaldwell.org/Departments/Community-Development/Building-Safety-Division")
KUNA = ("City of Kuna", "https://www.kunacity.id.gov/")
GEM = ("Gem County Development Services", "https://gemcounty.org/departments_offices/development_services/")

ADA_UNINC = ("{n} is largely unincorporated, so Ada County Development Services handles building permits and zoning. "
             "Ada County states that post frame buildings are engineered structures, because the residential code does not address buildings where posts or poles used as columns are embedded in earth or concrete, and that permit submittal documents must be prepared by a licensed design professional. "
             "For agricultural structures, Ada County uses a zoning certificate process; its application defines a farm as a property in agricultural use that is five acres or larger.")

CONFIG = dict(
  domain="boisepolebarns.com",
  name="Boise Pole Barns",
  city="Boise", county="Treasure Valley", state="Idaho", state_abbr="ID",
  phone_display="", phone_tel="",
  form_subject="New Boise pole barn lead",
  contractor_plural="pole barn builders", contractor_singular="pole barn builder",
  credential="registered", audience="property owners",
  service_label="Pole Barn", service_summary="pole barns and post-frame shops, garages, horse barns, and RV or agricultural storage",
  disclaimer="Boise Pole Barns is an independent referral service and is not a contractor. All work is performed by independent, registered and insured Idaho contractors. Idaho registers contractors through the Division of Occupational and Professional Licenses (DOPL) rather than licensing them.",
  home_title="Pole Barn Builders in Boise, ID | Free Quotes from Local Post-Frame Builders",
  home_desc="Get free quotes for pole barns and post-frame shops, garages, horse barns, and RV or agricultural storage in Boise and the Treasure Valley, ID. Boise Pole Barns is an independent referral service connecting property owners with local builders.",
  home_h1="Pole Barn &amp; Post-Frame Builders in Boise, ID",
  services_link_text="See Pole Barn Options",
  cta_h2="Ready to Plan Your Pole Barn?",
  area_h1_prefix="Pole Barn Builders",
  area_intro_h2="Pole Barns",
  area_permit_h2="Pole Barn Permits",
  details_placeholder="Building size, use (shop, garage, horses, RV), acreage, concrete floor, anything else",
  budget_options=["Under $20,000", "$20,000 - $40,000", "$40,000 - $60,000", "$60,000 - $100,000", "Over $100,000"],
  license_footer="Contractor registration can be verified with the Idaho Division of Occupational and Professional Licenses (DOPL), which registers contractors under the Idaho Contractor Registration Act.",
  license_verify_phrase="verify each contractor's Idaho registration with DOPL",
  hero_lead="Tell us about your building and we'll connect you with local pole barn builders who serve Boise and Treasure Valley communities in Ada and Canyon counties. Free quotes, no obligation.",
  home_services_h2="Pole Barn Projects We Help Treasure Valley Owners Plan",
  home_local_h2="What to Know Before Building a Pole Barn in the Treasure Valley",
  home_local_html="""<p>Ada County Development Services states that post frame buildings are engineered structures in Ada County. Its guidance explains that the residential code does not address buildings where posts or poles used as columns are embedded in earth or concrete, so an engineered design is required, and permit submittal documents must be prepared by a licensed design professional.</p>
<p>Agricultural buildings can be treated differently from shops and garages. In unincorporated Canyon County, the agricultural building exemption applies to farm buildings used to store farm products or equipment or shelter livestock, generally on agriculturally zoned land of more than five acres, and even exempt buildings still need a zoning compliance permit. Ada County uses a zoning certificate for agricultural structures and defines a farm as a property in agricultural use that is five acres or larger.</p>
<p>Inside city limits, each city handles its own permits. Boise, Meridian, Nampa, Caldwell, Eagle, Kuna, Star, and Emmett each have their own building departments or processes, so confirm requirements for your address.</p>
<p class="fine">Sources: <a href="https://adacounty.id.gov/developmentservices/wp-content/uploads/sites/37/Post_Frame_letter.pdf" rel="nofollow noopener" target="_blank">Ada County post frame building requirements</a>; <a href="https://www.canyoncounty.id.gov/wp-content/uploads/2026/09/Agricultural-Building-Exemption-Rev.pdf" rel="nofollow noopener" target="_blank">Canyon County agricultural building exemption</a>; <a href="https://adacounty.id.gov/developmentservices/wp-content/uploads/sites/37/Agricultural-Structure-Final-2025.pdf" rel="nofollow noopener" target="_blank">Ada County agricultural structure application</a>.</p>""",
  cta_text="Send one request and get connected with a local pole barn builder serving Boise and the Treasure Valley.",
  hire_cards=[
    ("Check contractor registration", "Idaho requires contractors to be registered, not licensed, under the Idaho Contractor Registration Act, administered by the Division of Occupational and Professional Licenses (DOPL). Registration applies to construction jobs over $2,000 in materials and labor unless an exemption applies. Ask for the registration number and verify it with DOPL."),
    ("Ask for proof of insurance", "DOPL's registration requirements include proof of general liability insurance of at least $300,000 and workers' compensation coverage or a statement of why it is not required. Ask for current certificates."),
    ("Ask about engineering", "Ada County requires engineered designs for post frame buildings, with documents prepared by a licensed design professional. Ask whether engineering is included in the quote."),
    ("Confirm permits and exemptions", "Permits come from the city or county depending on your address, and agricultural exemptions have specific conditions. Make sure the quote says who handles permits and whether an exemption really applies."),
  ],
  project_types=["Shop / workshop", "Garage", "Horse barn", "RV storage", "Agricultural storage / equipment barn", "Other post-frame building"],
  services=[
    ("Post-Frame Shops &amp; Workshops", "Post-frame shops give open floor space for woodworking, equipment repair, or a home business. In Ada County, post frame buildings are treated as engineered structures, so plan for engineered drawings as part of the permit."),
    ("Pole Barn Garages", "A post-frame garage can house vehicles, boats, or a hobby space, often at a larger size than a typical attached garage. Door sizes, ceiling height, and whether the building will be heated affect the design."),
    ("Horse Barns", "Horse barns can combine stalls, tack storage, and hay storage under one roof. If the building is meant to qualify as agricultural, check the county's definition and acreage conditions."),
    ("RV Storage", "RV and boat storage buildings need tall doors and enough depth and width for the rig. Tell builders the dimensions of what you plan to store."),
    ("Agricultural Storage", "Equipment barns and hay or feed storage are common on Treasure Valley acreage. In unincorporated Canyon County, the agricultural building exemption generally requires farm use on agriculturally zoned land of more than five acres, plus a zoning compliance permit."),
    ("Concrete Floors, Doors &amp; Electrical", "Many pole barn projects add a concrete slab, overhead or sliding doors, insulation, or electrical service. Ask that these be listed separately in the quote, and remember electrical work needs its own permit."),
  ],
  services_title="Pole Barn Services in Boise, ID: Post-Frame Shops, Garages, Horse Barns & RV Storage",
  services_desc="Compare post-frame shops, pole barn garages, horse barns, RV storage, and agricultural storage buildings in Boise and the Treasure Valley, ID. Get connected with local pole barn builders.",
  services_lead="A plain-language guide to the pole barn and post-frame projects Treasure Valley property owners commonly ask about. Boise Pole Barns is an independent referral service that connects you with local builders who do this work.",
  services_extra_html="""<section class="svc"><h2>Engineering and Permits for Post-Frame Buildings</h2>
<p>Ada County Development Services says post frame buildings are engineered structures, and that submittal documents for a building permit must be prepared by a licensed design professional; if the work is primarily structural, the stamp of a licensed professional engineer is acceptable. If the building will be heated or cooled, the county notes that an energy code compliance report is required. Agricultural exemptions are separate from engineering questions and depend on use, zoning, and acreage.</p>
<p class="fine">Source: <a href="https://adacounty.id.gov/developmentservices/wp-content/uploads/sites/37/Post_Frame_letter.pdf" rel="nofollow noopener" target="_blank">Ada County post frame building requirements</a>.</p></section>""",
  areas_title="Pole Barn Service Areas Around Boise, ID | Treasure Valley Post-Frame Buildings",
  areas_desc="Pole barns and post-frame shops, garages, horse barns, and RV or agricultural storage across Boise, Meridian, Eagle, Kuna, Star, Nampa, Caldwell, and Emmett in the Treasure Valley, Idaho.",
  areas_lead="Boise Pole Barns connects property owners with local pole barn builders across Boise and the Treasure Valley. Choose your area for local notes on permits and agricultural exemptions.",
  areas=[
    dict(slug="boise", name="Boise", county="Ada County",
      intro="Boise is Idaho's capital and the largest city in the Treasure Valley. Most in-city lots are residential, while properties on the edges of the city and in nearby unincorporated Ada County more often have room for a shop, garage, or barn.",
      permit="Inside Boise city limits, the City of Boise handles building permits. The city's homeowner guide notes that some stand-alone structures over 200 square feet require a building permit, and that pole construction projects require structural engineering by an Idaho licensed engineer. Properties outside city limits fall under Ada County, which states that post frame buildings are engineered structures and that permit documents must be prepared by a licensed design professional.",
      permit_src=BOISE,
      notes=["Confirm whether your property is inside Boise city limits or in unincorporated Ada County.",
             "Check setbacks and easements before choosing a building location.",
             "If an HOA applies, review its rules on accessory buildings."]),
    dict(slug="meridian", name="Meridian", county="Ada County",
      intro="Meridian is a fast-growing city west of Boise, with subdivisions as well as larger lots and acreage toward its edges. Pole barn projects here range from backyard shops to larger buildings on rural parcels.",
      permit="Inside Meridian city limits, the City of Meridian handles permits. Its accessory structure guidance says detached accessory structures over 200 square feet require a permit, and that accessory structures must meet placement rules and avoid easements. Properties outside city limits fall under Ada County, which requires engineered designs for post frame buildings.",
      permit_src=MERIDIAN,
      notes=["Check the recorded plat for rear and side yard easements before placing a building.",
             "Ask about setbacks for accessory buildings in your zone.",
             "Confirm whether your lot is inside Meridian city limits."]),
    dict(slug="eagle", name="Eagle", county="Ada County",
      intro="Eagle is north of Boise along the Boise River, known for larger homesites, equestrian properties, and rural acreage. Horse barns, shops, and RV storage buildings are common requests on these properties.",
      permit="Inside Eagle city limits, the City of Eagle Building Division handles permits; it states that a building permit is required for new construction of residential and commercial structures. Outside city limits, Ada County Development Services handles permits, and Ada County states that post frame buildings are engineered structures requiring documents prepared by a licensed design professional.",
      permit_src=EAGLE,
      notes=["Confirm whether your property is inside Eagle city limits or in unincorporated Ada County.",
             "On equestrian properties, ask whether the building could qualify under Ada County's agricultural structure process.",
             "Plan door heights for hay, equipment, or RV access."]),
    dict(slug="kuna", name="Kuna", county="Ada County",
      intro="Kuna is south of Boise, surrounded by farmland and rural residential properties. Acreage around Kuna often has space for equipment barns, shops, and horse facilities.",
      permit="Inside Kuna city limits, the City of Kuna handles building permits. Outside city limits, Ada County Development Services handles permits and zoning. Ada County uses a zoning certificate for agricultural structures and defines a farm as a property in agricultural use that is five acres or larger.",
      permit_src=ADA_AG,
      notes=["If you hope to use an agricultural exemption, confirm the acreage and use requirements with the county.",
             "Check irrigation easements and ditches common on farmland before choosing a site.",
             "Ask whether site grading or a gravel pad is included in the quote."]),
    dict(slug="star", name="Star", county="Ada County / Canyon County",
      intro="Star sits northwest of Boise on the border of Ada and Canyon counties, with newer subdivisions alongside farms and rural homesites. Larger lots in the area are well suited to shops, barns, and RV storage.",
      permit="Inside Star city limits, the City of Star Building Department administers building codes. Outside city limits, permits are handled by Ada County or Canyon County depending on which county the parcel is in. Canyon County's agricultural building exemption generally applies to farm buildings on agriculturally zoned land of more than five acres, and still requires a zoning compliance permit.",
      permit_src=STAR,
      notes=["Confirm which county your parcel is in, since Star straddles Ada and Canyon counties.",
             "Check whether your land is agriculturally zoned before assuming an exemption applies.",
             "Ask builders whether engineered drawings are included."]),
    dict(slug="nampa", name="Nampa", county="Canyon County",
      intro="Nampa is the largest city in Canyon County, with residential neighborhoods and agricultural land around its edges. Pole barn projects in the area include shops, garages, and farm storage buildings.",
      permit="Inside Nampa city limits, the City of Nampa handles building permits. Its residential FAQ notes that a building permit is not required for a garden shed of 200 square feet or less, unless it is in a flood plain or hard wired for electricity. Outside city limits, Canyon County handles permits; its agricultural building exemption generally requires farm use on agriculturally zoned land of more than five acres.",
      permit_src=NAMPA,
      notes=["Confirm whether your property is inside Nampa city limits or in unincorporated Canyon County.",
             "A pole barn is much larger than an exempt shed, so expect a permit unless an agricultural exemption applies.",
             "Ask about flood plain status if your property is near a river or drainage."]),
    dict(slug="caldwell", name="Caldwell", county="Canyon County",
      intro="Caldwell is the Canyon County seat, surrounded by farmland and rural residential properties. Equipment barns, shops, and horse barns are common on acreage around the city.",
      permit="Inside Caldwell city limits, the City of Caldwell Building Safety Division handles permits. Outside city limits, Canyon County handles permits. Canyon County explains that an agricultural building is a farm building used for storing farm products and equipment or sheltering livestock, generally on agriculturally zoned land of more than five acres, and that exempt buildings still need a zoning compliance permit to check setbacks, easements, and flood hazard rules.",
      permit_src=CANYON_AG,
      notes=["Canyon County notes that if you are not farming the ground, you probably do not qualify for the agricultural building exemption.",
             "Even exempt agricultural buildings need a zoning compliance permit in unincorporated Canyon County.",
             "Confirm whether your parcel is inside Caldwell city limits."]),
    dict(slug="emmett", name="Emmett", county="Gem County",
      intro="Emmett is the Gem County seat, north of the Treasure Valley's core, in an area of farms, orchards, and rural homesites. Agricultural storage, shops, and barns are common building projects on acreage around Emmett.",
      permit="Inside Emmett city limits, the City of Emmett handles building permits. Outside city limits, Gem County Development Services enforces the county's building and zoning regulations. Ask the county whether any agricultural exemption applies to your building and property.",
      permit_src=GEM,
      notes=["Confirm whether your property is inside Emmett city limits or in unincorporated Gem County.",
             "Ask builders whether travel to Gem County affects scheduling.",
             "Share how the building will be used so the builder can advise on permits and design."]),
  ],
  faq_title="Pole Barn FAQ for Boise & Treasure Valley, ID: Permits, Engineering & Ag Exemptions",
  faq_desc="Answers about pole barn permits, post-frame engineering requirements, agricultural building exemptions in Ada and Canyon counties, and Idaho contractor registration in the Boise area.",
  faq_h1="Pole Barn FAQ: Boise &amp; Treasure Valley",
  faq_lead="Common questions about permits, engineering, agricultural exemptions, and hiring for pole barns in the Boise area.",
  faqs=lambda D: [
    ("Do pole barns need engineered plans in Ada County?",
     "Yes. Ada County Development Services states that post frame buildings are engineered structures in Ada County, because the residential code does not address buildings where posts or poles used as columns are embedded in earth or concrete. It requires an engineered design and says permit submittal documents must be prepared by a licensed design professional; if the work is primarily structural, a licensed professional engineer's stamp is acceptable.",
     [ADA_PF]),
    ("Can an agricultural pole barn be exempt from a building permit?",
     "Sometimes, depending on the county and the building's use. In unincorporated Canyon County, the agricultural building exemption generally applies to farm buildings used to store farm products or equipment or shelter livestock, on agriculturally zoned land of more than five acres, and the county notes that owners who are not farming the ground probably do not qualify. Exempt buildings still need a zoning compliance permit. Ada County uses a zoning certificate for agricultural structures and defines a farm as a property in agricultural use that is five acres or larger. Confirm with the county before relying on an exemption.",
     [CANYON_AG, ADA_AG]),
    ("Who issues permits for a pole barn in the Treasure Valley?",
     "It depends on the address. Inside city limits, the city's building department handles permits. In unincorporated areas, Ada County Development Services, Canyon County, or Gem County handles them. A mailing address does not always show which jurisdiction applies.",
     [ADA_DS, CANYON_BLDG]),
    ("Do pole barn builders need to be licensed in Idaho?",
     "Idaho requires contractor registration rather than licensure. The Idaho Contractor Registration Act requires registration for construction jobs over $2,000 in materials and labor unless an exemption applies, and registration is administered by the Division of Occupational and Professional Licenses (DOPL). Ask for the registration number and verify it.",
     [DOPL]),
    ("Is Boise Pole Barns a contractor?",
     "No. " + D + " We do not design or build pole barns, and we do not provide quotes ourselves. Builders you are connected with set their own prices and terms.",
     []),
    ("What does it cost to use this referral service?",
     "Nothing. Requesting quotes through this site is free for property owners.",
     []),
  ],
  cost_html="",
  theme=dict(primary="#7a3b2e", primary_light="#a85a45", css_replacements=[
    ("#0b6e8a", "#7a3b2e"), ("#084f64", "#5a2a20"), ("#19a7c9", "#a85a45"), ("#e6f5f8", "#f5ece7"),
    ("#0a8aa8", "#8f4838"), ("#9fd8e6", "#e0bfb2"), ("#eaf6f9", "#f7efeb"), ("#102a33", "#2e1f1b"),
    ("#173a45", "#3d2a24"), ("#bfe6f0", "#ecd2c8"), ("#d6e3e7", "#e8dcd6")]),
  favicon_svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#7a3b2e"/><path d="M14 32 32 16l18 16v16H14z" fill="#f3efe6"/><path d="M27 48V36h10v12z" fill="#7a3b2e"/></svg>\n',
  og_line1="Pole Barn & Post-Frame Builders",
)
