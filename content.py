# -*- coding: utf-8 -*-
"""Lumio Builders — service page copy (Roofing · Heating & Cooling · Solar & Battery).

Rules for this file (see OWNER-CHECKLIST.md):
  * No prices, savings, production figures, timelines, certifications or financing
    terms unless they come from an official source that is linked on the page.
  * Incentive facts live only on the incentive pages, with a "Last reviewed" date.
Tokens: {in_city} -> " in Woburn, MA"   {area} -> "Woburn"   {reviewed} -> REVIEWED
Body blocks: ("h2", text) | ("h3", text) | ("p", html) | ("ul", [html]) | ("ol", [html])
"""
from posts import POSTS  # noqa: F401  (re-exported for build.py)

REVIEWED = "December 10, 2026"   # last review date for incentive facts

PILLARS = [
  {
    "key": "roofing", "slug": "roofing", "name": "Roofing", "icon": "roof", "service": "Roofing", "photo": "roof",
    "card": "Roof replacement and roof repair, with an inspection first so you know which one you actually need.",
    "title": "Roofing in Woburn, MA | Roof Replacement & Repair",
    "desc": "Roof replacement and roof repair in Woburn, MA and nearby towns. We inspect first, explain repair vs. replacement, and give you a written estimate.",
    "h1": "Roofing in Woburn, MA",
    "lede": "Roof replacement and roof repair for Woburn and nearby communities. We inspect first and tell you plainly whether a repair will do.",
    "body": [
      ("h2", "Repair or replace: start with an inspection"),
      ("p", "Most roof problems are local: a failed pipe boot, lifted shingles, or flashing at a chimney or wall. Those can usually be repaired. When the roof covering itself is worn out, or leaks keep appearing in different places, replacement is the better value. We look at the roof and the attic before recommending either."),
      ("h2", "Roofing services"),
      ("ul", [
        "<a href=\"/roofing/roof-replacement/\"><strong>Roof replacement</strong></a>: tear-off, deck repair where needed, underlayment, flashing, ventilation and new roofing.",
        "<a href=\"/roofing/roof-repair/\"><strong>Roof repair</strong></a>: leaks, flashing, pipe boots, missing or damaged shingles.",
        "<a href=\"/roofing/storm-damage/\"><strong>Storm damage</strong></a>: inspection and photo documentation you can share with your insurer.",
        "<a href=\"/solar/solar-and-roofing/\"><strong>Roof + solar</strong></a>: replacing an aging roof before solar goes on, as one coordinated project.",
      ]),
      ("h2", "What your written estimate covers"),
      ("ul", [
        "The scope: repair area or full replacement, and how many layers come off",
        "Materials: roofing product, underlayment, flashing and ventilation",
        "How damaged decking will be handled and priced if it is found during tear-off",
        "Permits, disposal and cleanup",
        "Manufacturer and workmanship warranty terms, in writing",
      ]),
    ],
    "faqs": [
      ("Can my roof be repaired instead of replaced?", "Often, yes. If the damage is limited to one area and the rest of the roof is in good condition, a repair is usually the right call. We recommend replacement only when the roof covering is worn out or problems are widespread, and we show you photos of what we found."),
      ("What affects the cost of a roof replacement?", "Roof size and pitch, the number of existing layers, the roofing material, how much decking needs replacing, and details like chimneys, skylights and valleys. See <a href=\"/blog/roof-replacement-cost/\">what affects the cost of a roof replacement</a>."),
      ("Do you handle permits?", "Yes. Required building permits are part of the job and are listed on your estimate."),
    ],
  },
  {
    "key": "hvac", "slug": "hvac", "name": "Heating & Cooling", "icon": "hvac", "service": "Heating & Cooling", "photo": "hvac",
    "card": "Heat pumps and ductless mini-splits that heat and cool, plus central air installation and repair.",
    "title": "Heat Pumps & HVAC in Woburn, MA | Heating & Cooling",
    "desc": "Heat pump and ductless mini-split installation, central AC installation and repair in Woburn, MA and nearby towns. Mass Save rebate information included.",
    "h1": "Heating &amp; cooling in Woburn, MA",
    "lede": "Heat pump installation, ductless mini-splits and central air for Woburn and nearby communities, sized for your home after a site visit.",
    "body": [
      ("h2", "Heat pumps first"),
      ("p", "Air-source heat pumps heat and cool from one system. They come in ducted versions that use existing ductwork and ductless versions (mini-splits) for homes without ducts. Mass Save describes both on its <a href=\"https://www.masssave.com/en/for-your-home/Heat-Pumps\" target=\"_blank\" rel=\"noopener\">heat pump page</a>. We help you choose based on your home, not a sales script."),
      ("h2", "Heating & cooling services"),
      ("ul", [
        "<a href=\"/hvac/heat-pumps/\"><strong>Heat pumps</strong></a>: ducted and ductless, whole-home or for specific rooms.",
        "<a href=\"/hvac/ductless-mini-split/\"><strong>Ductless mini-splits</strong></a>: single and multi-zone systems for homes without ductwork.",
        "<a href=\"/hvac/mass-save-rebates/\"><strong>Mass Save rebates</strong></a>: current heat pump rebate and HEAT Loan information, with official links.",
        "<a href=\"/hvac/ac-installation/\"><strong>AC installation &amp; replacement</strong></a>: central air sized with a load calculation.",
        "<a href=\"/hvac/ac-repair/\"><strong>AC repair</strong></a>: diagnosis first, price before the repair.",
      ]),
    ],
    "faqs": [
      ("Ducted or ductless: which makes sense?", "If you have ductwork in good condition and in the right places, a ducted heat pump can use it. If you heat with baseboard or radiators, or the ducts are undersized or leaky, ductless mini-splits are usually simpler. See <a href=\"/hvac/heat-pumps/\">heat pumps &amp; mini-splits</a>."),
      ("Do you help with Mass Save rebates?", "Yes. We explain the current offers and paperwork. Rebate amounts and eligibility are set by Mass Save; see our <a href=\"/hvac/mass-save-rebates/\">Mass Save rebates</a> page for the official details and links."),
    ],
  },
  {
    "key": "solar", "slug": "solar", "name": "Solar & Battery", "icon": "solar", "service": "Solar & Battery", "photo": "solar",
    "card": "Solar panels and battery backup, designed around your roof, shade and electricity use.",
    "title": "Solar & Battery Installation in Woburn, MA",
    "desc": "Solar panel installation and battery backup in Woburn, MA and nearby towns. Roof check first, design based on your usage, and clear answers on who does what.",
    "h1": "Solar &amp; battery backup in Woburn, MA",
    "lede": "Solar panels and battery storage for Woburn and nearby communities, designed around your roof, shade and electricity use.",
    "body": [
      ("h2", "Roof first, then solar"),
      ("p", "Panels stay on a roof for a long time. Because we also do roofing, we check the roof before designing a system, and if it should be replaced first we can plan both as <a href=\"/solar/solar-and-roofing/\">one project</a>."),
      ("h2", "Solar & battery services"),
      ("ul", [
        "<a href=\"/solar/solar-panel-installation/\"><strong>Solar panel installation</strong></a>: site visit, design, permits, utility paperwork and installation.",
        "<a href=\"/solar/solar-battery-storage/\"><strong>Battery storage</strong></a>: backup power for the circuits that matter to you, with new solar or added later.",
        "<a href=\"/solar/solar-and-roofing/\"><strong>Roof + solar</strong></a>: a new roof and solar coordinated as one project.",
        "<a href=\"/solar/smart-incentives/\"><strong>Solar incentives</strong></a>: SMART, net metering and federal tax credit status, with official links.",
      ]),
      ("h2", "Who does what on your project"),
      ("p", "Before you sign, your proposal should state in writing who designs the system, who pulls permits and handles the utility application, who installs it, and who you call for service and warranty. Ask us and we will walk you through it.")
    ],
    "faqs": [
      ("How do roof condition, shade and electricity use affect the design?", "Roof condition decides whether to replace before installing. Shade from trees or nearby buildings and the roof's orientation decide where panels make sense. Your past electricity use, and any planned changes like a heat pump or EV, decide how big the system should be."),
      ("Who handles permitting and utility coordination?", "The permits and the utility interconnection application are part of the project. Your proposal names who submits each one."),
    ],
  },
]

CHILDREN = [
  # ---------------------------------------------------------------- roofing
  {
    "parent": "roofing", "slug": "roof-replacement", "name": "Roof Replacement", "service": "Roofing", "photo": "roof",
    "title": "Roof Replacement in Woburn, MA",
    "desc": "Roof replacement in Woburn, MA and nearby towns: inspection, written estimate, tear-off, decking, underlayment, flashing and ventilation, permits and cleanup.",
    "h1": "Roof replacement in Woburn, MA",
    "lede": "A full roof replacement, explained before it starts: what is being replaced, what it costs and why.",
    "body": [
      ("h2", "Can the roof be repaired instead?"),
      ("p", "We check that first. If the damage is limited to one area and the rest of the roof is sound, a <a href=\"/roofing/roof-repair/\">repair</a> is usually the better choice. Replacement makes sense when shingles are worn across the roof, leaks keep appearing in different places, or the decking is soft or damaged. More signs: <a href=\"/blog/roof-repair-or-replacement/\">roof repair or replacement?</a>"),
      ("h2", "What affects replacement cost"),
      ("ul", [
        "Roof size and pitch, and how many valleys, dormers, chimneys and skylights it has",
        "How many layers of old roofing must come off",
        "How much decking is damaged (only fully known after tear-off)",
        "The roofing material and the underlayment, flashing and ventilation it needs",
        "Permits and disposal",
      ]),
      ("p", "We do not quote a price without seeing the roof. Read <a href=\"/blog/roof-replacement-cost/\">what affects the cost of a roof replacement</a> to compare estimates fairly."),
      ("h2", "What the estimate includes"),
      ("ul", [
        "Scope: full tear-off or overlay where allowed, and the areas included",
        "Roofing product and color, underlayment, ice and water protection, flashing, drip edge and ventilation",
        "How damaged decking is handled and priced if found",
        "Permits, dumpster and cleanup",
        "Manufacturer and workmanship warranty terms in writing",
      ]),
      ("h2", "Planning solar?"),
      ("p", "If solar is in your plans, it is usually better to replace an aging roof first. See <a href=\"/solar/solar-and-roofing/\">roof + solar</a>."),
    ],
    "faqs": [
      ("How do I know if I need a full replacement?", "Widespread worn, curling or cracked shingles, repeated leaks in different places, soft decking or daylight in the attic all point to replacement. One leak at a pipe boot or a few missing shingles usually do not."),
      ("Will you show me what you found?", "Yes. We take photos during the inspection so you can see the condition of your roof yourself."),
      ("Who pulls the permit?", "We do, and the permit is listed on your estimate."),
    ],
  },
  {
    "parent": "roofing", "slug": "roof-repair", "name": "Roof Repair", "service": "Roofing", "photo": "roof",
    "title": "Roof Repair in Woburn, MA | Leaks, Flashing & Shingles",
    "desc": "Roof repair in Woburn, MA and nearby towns: leaks, flashing, pipe boots and damaged shingles. We find the source and tell you if a repair will last.",
    "h1": "Roof repair in Woburn, MA",
    "lede": "Leaks, flashing, pipe boots and damaged shingles. We find where the water is really coming in.",
    "body": [
      ("h2", "Can the roof be repaired?"),
      ("p", "Usually, when the problem is in one place. Common repairs include failed pipe boots, flashing at chimneys, walls and skylights, and missing or lifted shingles. If the roof is worn across the board, a patch may only buy a short time, and we will tell you so."),
      ("h2", "What we check"),
      ("ul", ["Where the stain or drip is, and where the water actually enters", "Flashing at chimneys, walls, skylights and vents", "Pipe boots and roof penetrations", "Shingle condition around the problem area and across the roof", "The attic: decking, insulation and ventilation"]),
      ("h2", "What the estimate includes"),
      ("ul", ["The cause we found, with photos", "The repair scope and materials", "Price before the work starts", "Whether we expect the repair to hold or recommend planning a replacement"]),
    ],
    "faqs": [
      ("What should I do if my roof is leaking now?", "Move belongings away from the drip, catch the water, and call us. Do not climb onto a wet roof."),
      ("When is a repair not worth it?", "When the roof covering is worn out overall, or leaks keep showing up in different places. In that case we explain <a href=\"/roofing/roof-replacement/\">replacement</a> as an option alongside the repair."),
    ],
  },
  {
    "parent": "roofing", "slug": "storm-damage", "name": "Storm Damage", "service": "Roofing", "photo": "roof",
    "title": "Roof Storm Damage Inspection in Woburn, MA",
    "desc": "Roof storm damage inspection in Woburn, MA: photo documentation of wind and fallen-limb damage, temporary protection and repair or replacement estimates.",
    "h1": "Roof storm damage in Woburn, MA",
    "lede": "After wind, heavy snow or a fallen limb, get the roof inspected and documented before small damage becomes a leak.",
    "body": [
      ("h2", "What we do after a storm"),
      ("ul", ["Inspect the roof, flashing and gutters for damage", "Photograph what we find so you can share it with your insurer", "Recommend temporary protection if water is getting in", "Give you a written repair or replacement estimate"]),
      ("h2", "About insurance"),
      ("p", "Your insurance company decides what is covered. We document the damage and provide an estimate; we do not negotiate claims on your behalf. Read <a href=\"/blog/roof-storm-damage-insurance-claim/\">storm damage and your roof</a> for the general claim steps."),
    ],
    "faqs": [
      ("Should I call my insurer or a roofer first?", "If water is coming in, protect the home first. Many homeowners get an inspection so they understand the damage before or while filing a claim. Check your policy for its own requirements."),
    ],
  },
  # ---------------------------------------------------------------- heating & cooling
  {
    "parent": "hvac", "slug": "heat-pumps", "name": "Heat Pumps", "service": "Heating & Cooling", "photo": "hvac",
    "title": "Heat Pump Installation in Woburn, MA | Ducted & Ductless",
    "desc": "Heat pump and ductless mini-split installation in Woburn, MA and nearby towns. Ducted vs. ductless, zones, the site visit, and Mass Save rebate information.",
    "h1": "Heat pumps &amp; mini-splits in Woburn, MA",
    "lede": "Ducted and ductless heat pumps that heat and cool, sized for your home after a site visit.",
    "body": [
      ("h2", "When ducted vs. ductless makes sense"),
      ("ul", [
        "<strong>Ducted</strong> can make sense when the home already has ductwork that is in good condition, reaches the rooms you need, and is sized for the airflow a heat pump requires.",
        "<a href=\"/hvac/ductless-mini-split/\"><strong>Ductless mini-splits</strong></a> usually make sense when the home heats with baseboard, radiators or a boiler, when ducts are missing or poorly placed, or when you are adding comfort to specific rooms or an addition.",
        "<strong>A mix</strong> is common: a ducted system for one floor and ductless heads where ducts cannot reach.",
      ]),
      ("h2", "What changes the number of zones"),
      ("ul", ["How open or closed the floor plan is", "How many floors and separate wings the home has", "Rooms that run warmer or colder than the rest, like sunrooms or finished attics", "Where you want separate temperature control", "Each room's heating and cooling load from the load calculation"]),
      ("h2", "What happens at the site visit"),
      ("ol", [
        "We walk the home and note room sizes, windows, insulation and how you use each space",
        "We look at existing heating equipment, ductwork and the electrical panel",
        "We discuss where indoor units and the outdoor unit could go, and the line-set route",
        "We run a load calculation and send a written proposal with equipment, zones and scope",
      ]),
      ("h2", "Whole-home or partial-home"),
      ("p", "Mass Save treats a heat pump that heats the whole home differently from one that works alongside an existing boiler or furnace, and the rebate rules differ. Details and official links: <a href=\"/hvac/mass-save-rebates/\">Mass Save heat pump rebates</a>."),
      ("h2", "Weatherization first"),
      ("p", "Mass Save recommends air sealing and insulation before a heat pump, because a tighter home can need smaller equipment. A no-cost <a href=\"https://www.masssave.com/en/for-your-home/Heat-Pumps/Efficiency-First\" target=\"_blank\" rel=\"noopener\">Home Energy Assessment</a> is the starting point."),
    ],
    "faqs": [
      ("Can a heat pump heat my home in a Massachusetts winter?", "Cold-climate heat pumps are designed for it. Whether yours can be the only heat source depends on the load calculation, the equipment chosen and how well the home is insulated. We explain this in the proposal."),
      ("Will my electrical panel need an upgrade?", "Sometimes. We check the panel at the site visit. Mass Save also notes that panel upgrades may be needed in some homes."),
      ("Do you install specific brands?", "Equipment is chosen for your home and listed by brand and model in the written proposal."),
    ],
  },
  {
    "parent": "hvac", "slug": "ductless-mini-split", "name": "Ductless Mini-Splits", "service": "Heating & Cooling", "photo": "hvac",
    "title": "Ductless Mini-Split Installation in Woburn, MA",
    "desc": "Ductless mini-split heat pump installation in Woburn, MA: single and multi-zone systems for homes with baseboard, radiators or no ducts. Free written estimate.",
    "h1": "Ductless mini-split installation in Woburn, MA",
    "lede": "Efficient heating and cooling, room by room, for homes without ductwork.",
    "body": [
      ("p", "A ductless mini-split is a heat pump that moves heat through a small refrigerant line instead of ducts. One outdoor unit connects to one or more indoor units, and each indoor unit heats and cools its own zone with its own thermostat. It is one of the most common heat pump upgrades in Massachusetts homes, because many of them heat with baseboard, radiators or a boiler and have no ductwork for central air."),
      ("h2", "When a mini-split is a good fit"),
      ("ul", [
        "The home heats with electric baseboard, hot-water baseboard, radiators or a boiler",
        "You want air conditioning without adding ductwork",
        "A room is always too hot or too cold: a sunroom, a finished attic, a basement or an addition",
        "You want to lower heating costs with an efficient heat pump while keeping your boiler as backup",
      ]),
      ("h2", "Single-zone or multi-zone"),
      ("p", "A <strong>single-zone</strong> system pairs one outdoor unit with one indoor unit, which works well for one room or an open area. A <strong>multi-zone</strong> system connects several indoor units to one outdoor unit, or uses more than one outdoor unit, so each area can be set to its own temperature. The number of zones comes from the load calculation and how you use each space."),
      ("h2", "Types of indoor units"),
      ("ul", [
        "<strong>Wall-mounted heads:</strong> the most common choice, mounted high on a wall.",
        "<strong>Ceiling cassettes:</strong> set into the ceiling for a lower profile.",
        "<strong>Floor consoles:</strong> mounted low, often where a radiator used to be.",
        "<strong>Concealed or slim-ducted units:</strong> hidden in a closet, attic or soffit, serving one or two nearby rooms with short ducts.",
      ]),
      ("h2", "Outdoor unit placement in New England"),
      ("p", "The outdoor unit needs airflow, a clear path for the refrigerant lines and protection from snow and ice. We plan the location at the site visit, raising it on a stand or wall bracket where needed, and choose a line-set route that is neat on the outside of the house."),
      ("h2", "Rebates and financing"),
      ("p", "Mass Save offers rebates for qualifying air-source heat pumps, and eligible customers may finance qualifying upgrades with the 0% HEAT Loan. Rules differ for whole-home and partial-home systems. See <a href=\"/hvac/mass-save-rebates/\">Mass Save heat pump rebates</a> and <a href=\"/financing/\">financing &amp; incentives</a>."),
      ("h2", "Care after installation"),
      ("p", "Mini-splits need little maintenance. Clean the indoor filters regularly, keep the outdoor unit clear of snow and leaves, and schedule periodic professional service. Our <a href=\"/blog/hvac-maintenance-schedule/\">HVAC maintenance schedule</a> has a simple checklist."),
    ],
    "faqs": [
      ("Can a ductless mini-split heat my whole house in winter?", "Cold-climate mini-splits are designed for Massachusetts winters. Whether they can be your only heat depends on the load calculation, the number of zones and how well the home is insulated. Many homeowners keep their existing boiler as backup."),
      ("How long does a mini-split installation take?", "It depends on the number of zones and the electrical work needed. We give you an expected schedule in the written proposal."),
      ("Is a mini-split the same as a heat pump?", "Yes. A ductless mini-split is a type of air-source heat pump. Ducted heat pumps use ductwork instead. See <a href=\"/hvac/heat-pumps/\">heat pumps</a> to compare."),
    ],
  },
  {
    "parent": "hvac", "slug": "mass-save-rebates", "name": "Mass Save Rebates", "service": "Heating & Cooling", "photo": "hvac", "incentive": True,
    "title": "Mass Save Heat Pump Rebates & HEAT Loan",
    "desc": "Mass Save air-source heat pump rebates and the 0% HEAT Loan, summarized from masssave.com with links. Last reviewed December 10, 2026.",
    "h1": "Mass Save heat pump rebates",
    "lede": "What Mass Save offers for heat pumps, summarized from the official site, with links so you can check current terms yourself.",
    "body": [
      ("p", "<strong>Last reviewed: {reviewed}.</strong> Mass Save sets these offers and can change them. Always confirm on <a href=\"https://www.masssave.com/en/Rebates-and-Incentives/residential/air-source-heat-pumps\" target=\"_blank\" rel=\"noopener\">masssave.com</a> before you decide. Lumio Builders does not set or guarantee rebate amounts."),
      ("h2", "Program 1: Air-source heat pump rebates"),
      ("p", "Mass Save offers three rebate types, based on whether the heat pump is the only heating and cooling system or works alongside an existing one. Rebates are based on equipment size (tons). According to Mass Save, the 2026 amounts are:"),
      ("ul", [
        "<strong>Whole-home:</strong> $2,650 per ton, up to $8,500, for heat pumps that are the sole source of heating and cooling.",
        "<strong>Partial-home:</strong> $1,125 per ton, up to $8,500, when an existing boiler or furnace stays in place.",
        "<strong>Basic:</strong> $250 per ton, up to $2,500.",
        "<strong>Income-based enhanced incentives:</strong> up to $16,000, or up to no cost through Turnkey Services, for eligible households.",
      ]),
      ("p", "<strong>Changing in 2027:</strong> Mass Save states that for projects installed on or after January 1, 2027, the whole-home rebate decreases to $2,350 per ton (cap $7,500) and the partial-home rebate decreases to $1,000 per ton (cap $7,500)."),
      ("h3", "Eligibility notes from Mass Save"),
      ("ul", [
        "Whole-home rebates require completing weatherization recommendations from a Home Energy Assessment (or meeting one of Mass Save's alternatives, such as a home built in 2000 or later).",
        "Partial-home customers may be eligible for a $500 weatherization bonus and a $500 sizing bonus.",
        "For the rebates listed, Mass Save says the pre-existing fuel type must be oil, propane or electric resistance.",
      ]),
      ("p", "Source: <a href=\"https://www.masssave.com/en/Rebates-and-Incentives/residential/air-source-heat-pumps\" target=\"_blank\" rel=\"noopener\">Mass Save: air-source heat pumps</a> and <a href=\"https://www.masssave.com/en/for-your-home/Heat-Pumps/Efficiency-First\" target=\"_blank\" rel=\"noopener\">Mass Save: Efficiency First</a>."),
      ("h2", "Program 2: Mass Save HEAT Loan (0% financing)"),
      ("p", "Mass Save says eligible customers may receive 0% financing up to $25,000 for qualifying upgrades, including heat pump projects, weatherization and residential batteries enrolled in ConnectedSolutions. Loan approval is subject to participating lenders' underwriting. Mass Save states that, effective January 1, 2027, 7-year terms are available to income-verified customers or customers in qualified areas, and 5-year terms to others. Mass Save asks customers to apply before any work begins."),
      ("p", "Source: <a href=\"https://www.masssave.com/en/Rebates-and-Incentives/financing\" target=\"_blank\" rel=\"noopener\">Mass Save: 0% financing</a>."),
      ("h2", "Program 3: Federal tax credit (no longer available for new installs)"),
      ("p", "The IRS states that the residential clean energy credit is not available for property placed in service after December 31, 2025. Source: <a href=\"https://www.irs.gov/credits-deductions/residential-clean-energy-credit\" target=\"_blank\" rel=\"noopener\">IRS: Residential Clean Energy Credit</a>."),
      ("h2", "About contractor networks"),
      ("p", "Mass Save keeps a list of <a href=\"https://www.masssave.com/en/for-your-home/Find-a-Contractor/Heat-Pump-Installer\" target=\"_blank\" rel=\"noopener\">participating heat pump installers</a>. Ask any contractor, including us, whether they are currently listed for the offer you plan to use."),
      ("h2", "Next step"),
      ("p", "Learn how we size and install <a href=\"/hvac/heat-pumps/\">heat pumps and mini-splits</a>, or request an estimate below. Read our longer <a href=\"/blog/mass-save-heat-pump-rebates-guide/\">Mass Save guide</a>."),
    ],
    "faqs": [
      ("Do I need a Home Energy Assessment?", "Mass Save requires one for whole-home heat pump rebates, and for partial-home projects when pursuing bonus incentives. Check the current rules on masssave.com."),
      ("Who sets the rebate amount?", "Mass Save and its sponsoring utilities. Amounts and eligibility can change, so confirm on masssave.com before you commit."),
    ],
  },
  {
    "parent": "hvac", "slug": "ac-installation", "name": "AC Installation", "service": "Heating & Cooling", "photo": "hvac",
    "title": "Central AC Installation & Replacement in Woburn, MA",
    "desc": "Central air conditioner installation and replacement in Woburn, MA, sized with a load calculation. Ask about a heat pump instead, which also heats.",
    "h1": "AC installation &amp; replacement in Woburn, MA",
    "lede": "Central air sized with a load calculation, and an honest comparison with a heat pump that also heats.",
    "body": [
      ("h2", "Consider a heat pump"),
      ("p", "If you are replacing central air, a ducted heat pump can cool like an AC and also heat. See <a href=\"/blog/heat-pump-vs-ac/\">heat pump vs. AC</a> and <a href=\"/hvac/heat-pumps/\">heat pumps &amp; mini-splits</a>."),
      ("h2", "What the proposal includes"),
      ("ul", ["Load calculation and recommended size", "Equipment brand, model and efficiency rating", "Ductwork, electrical and condensate work needed", "Permits", "Manufacturer and workmanship warranty terms in writing"]),
    ],
    "faqs": [
      ("Repair or replace my AC?", "It depends on the age of the system, the repair needed and the refrigerant it uses. We show you both options with prices."),
    ],
  },
  {
    "parent": "hvac", "slug": "ac-repair", "name": "AC Repair", "service": "Heating & Cooling", "photo": "hvac",
    "title": "AC Repair in Woburn, MA",
    "desc": "Air conditioner repair in Woburn, MA: warm air, short cycling, frozen coils and leaks. Diagnosis first, price before the repair.",
    "h1": "AC repair in Woburn, MA",
    "lede": "Warm air, short cycling, frozen coils or leaks. We find the cause and give you the price before the repair.",
    "body": [
      ("h2", "Before you call"),
      ("p", "Check the thermostat settings, the air filter and the breaker. Our <a href=\"/blog/ac-not-cooling/\">AC not cooling checklist</a> covers the safe homeowner checks."),
      ("h2", "Common problems"),
      ("ul", ["AC blowing warm air", "System not turning on", "Frozen evaporator coil", "Water leaking at the indoor unit", "Short cycling or unusual noises"]),
    ],
    "faqs": [
      ("Will you tell me the price first?", "Yes. After diagnosis we explain the cause and the price, and you decide before any repair."),
    ],
  },
  # ---------------------------------------------------------------- solar & battery
  {
    "parent": "solar", "slug": "solar-panel-installation", "name": "Solar Panel Installation", "service": "Solar & Battery", "photo": "solar",
    "title": "Solar Panel Installation in Woburn, MA",
    "desc": "Solar panel installation in Woburn, MA. How roof condition, shade and electricity use shape the design, and who handles permits and the utility.",
    "h1": "Solar panel installation in Woburn, MA",
    "lede": "A solar system designed around your roof, your shade and your actual electricity use.",
    "body": [
      ("h2", "How roof condition affects the design"),
      ("p", "Panels stay on a roof for many years. If the roof is near the end of its life, it is usually better to replace it before installing, because removing and reinstalling panels later adds cost. We inspect the roof first. See <a href=\"/solar/solar-and-roofing/\">roof + solar</a>."),
      ("h2", "How shade and orientation affect it"),
      ("p", "Trees, chimneys, dormers and nearby buildings cast shade that changes through the day and the seasons. Roof faces that get more direct sun are better places for panels. The design shows which roof areas are used and why."),
      ("h2", "How your electricity use affects it"),
      ("p", "We size the system from your past electric bills. If you plan to add a heat pump, an EV or other electric equipment, tell us, because it changes how much electricity you will use."),
      ("h2", "Who handles permits and the utility"),
      ("p", "A solar project needs a building and electrical permit and an interconnection application with your utility before the system can be turned on. Your proposal states who submits each one and who you contact along the way."),
      ("h2", "Who does what"),
      ("p", "Your agreement should list who designs the system, who installs it, and who provides the equipment and workmanship warranties and service. We will walk you through that before you sign."),

      ("h2", "Incentives"),
      ("p", "Massachusetts incentives and the federal tax credit have changed. See <a href=\"/solar/smart-incentives/\">solar incentives</a> for official links and what we could and could not verify."),
    ],
    "faqs": [
      ("Will you tell me how much I will save?", "Any production or savings estimate in a proposal should show its assumptions, such as your usage, roof orientation, shade and electricity rates. We do not publish generic savings figures."),
      ("Can I add a battery?", "Yes, with new solar or later. See <a href=\"/solar/solar-battery-storage/\">battery storage</a>."),
    ],
  },
  {
    "parent": "solar", "slug": "solar-battery-storage", "name": "Battery Storage", "service": "Solar & Battery", "photo": "solar",
    "title": "Solar Battery Storage & Home Backup in Woburn, MA",
    "desc": "Home battery storage in Woburn, MA: choosing which circuits to back up, what affects backup duration, and adding a battery to an existing solar system.",
    "h1": "Battery storage &amp; backup in Woburn, MA",
    "lede": "Keep essential circuits running during an outage, with new solar or added to a system you already have.",
    "body": [
      ("h2", "Which circuits should you back up?"),
      ("p", "Most homes start with essentials: refrigerator, some lights and outlets, internet, a well pump or sump pump if you have one, and the heating system's controls and circulators. Large loads like central air, electric ranges, dryers and EV chargers drain a battery quickly. Backing up the whole home is possible but needs more storage capacity."),
      ("h2", "What affects backup duration"),
      ("ul", ["The battery's usable storage capacity", "How much power the backed-up circuits draw, and for how long", "The season: heating and cooling loads change a lot", "Whether solar can recharge the battery during the outage", "How many batteries are installed"]),
      ("h2", "Can storage be added to an existing system?"),
      ("p", "Often, yes. It depends on your existing inverter, your electrical panel and the battery you choose. We look at the current system and panel at the site visit before recommending an approach."),
      ("h2", "Batteries and Mass Save"),
      ("p", "Mass Save lists residential batteries enrolled in ConnectedSolutions among the upgrades eligible for its 0% HEAT Loan. See <a href=\"https://www.masssave.com/en/Rebates-and-Incentives/financing\" target=\"_blank\" rel=\"noopener\">Mass Save financing</a> for current terms (last reviewed {reviewed})."),
    ],
    "faqs": [
      ("Does solar alone keep my power on in an outage?", "No. Standard grid-tied solar shuts off during an outage for safety. A battery with the right equipment is what provides backup power."),
      ("Which battery brand do you install?", "The battery is chosen for your home and listed by brand and model in your proposal."),
    ],
  },
  {
    "parent": "solar", "slug": "solar-and-roofing", "name": "Roof + Solar", "service": "Roof + Solar", "photo": "roof",
    "title": "New Roof + Solar in Woburn, MA",
    "desc": "Replacing your roof before solar in Woburn, MA: the order of work, who coordinates the crews, and which warranties apply.",
    "h1": "Roof + solar in Woburn, MA",
    "lede": "Replace an aging roof and install solar as one coordinated project, so the panels go on a roof that is ready for them.",
    "body": [
      ("h2", "What is the order of work?"),
      ("ol", [
        "Roof inspection and solar site visit",
        "One proposal or two linked proposals covering roof and solar",
        "Solar permits and utility application, while the roof is scheduled",
        "Roof replacement, with flashing and attachment points planned for the solar layout",
        "Solar installation on the new roof",
        "Inspections and utility approval to turn the system on",
      ]),
      ("h2", "Who coordinates the crews?"),
      ("p", "We do the roofing. For the solar part, your agreement names who installs it and who provides each warranty. You get one point of contact at Lumio Builders for scheduling between the two."),
      ("h2", "Which warranties apply?"),
      ("ul", ["The roofing manufacturer's warranty on roofing materials", "The roofing workmanship warranty", "The solar equipment warranties from the panel, inverter and racking manufacturers", "The solar installation workmanship warranty, and who provides it", "How roof penetrations for solar are covered"]),
      ("p", "All of these should be in writing before you sign. Ask us for each one by name."),
    ],
    "faqs": [
      ("Do I need a new roof before solar?", "Not always. If the roof is in good condition, solar can go on it. If it is near the end of its life, replacing it first avoids removing and reinstalling panels later. See <a href=\"/blog/new-roof-before-solar/\">new roof before solar?</a>"),
    ],
  },
  {
    "parent": "solar", "slug": "smart-incentives", "name": "Solar Incentives", "service": "Solar & Battery", "photo": "solar", "incentive": True,
    "title": "Massachusetts Solar Incentives: SMART & Tax Credits",
    "desc": "Massachusetts solar incentives with official links: SMART, net metering, state and federal tax credits. Last reviewed December 10, 2026.",
    "h1": "Massachusetts solar incentives",
    "lede": "Where to find the official terms for SMART, net metering and tax credits, and what changed for 2026.",
    "body": [
      ("p", "<strong>Last reviewed: {reviewed}.</strong> Incentives change. We link to the official source for each program. Where we could not verify current terms, we say so instead of guessing. Lumio Builders does not set or guarantee incentives."),
      ("h2", "Federal residential clean energy credit: ended for new systems"),
      ("p", "<strong>Verified.</strong> The IRS states the credit equaled 30% of costs for property installed from 2022 through December 31, 2025, and \"is not available for any property placed in service after December 31, 2025.\" Source: <a href=\"https://www.irs.gov/credits-deductions/residential-clean-energy-credit\" target=\"_blank\" rel=\"noopener\">IRS: Residential Clean Energy Credit</a>."),
      ("h2", "SMART (Solar Massachusetts Renewable Target)"),
      ("p", "SMART is the Commonwealth's solar incentive program, administered by the Massachusetts Department of Energy Resources (DOER). <strong>Current terms not verified by us:</strong> program rules, eligibility and incentive levels have changed, and we have not confirmed the current residential terms. Check the official <a href=\"https://www.mass.gov/solar-massachusetts-renewable-target-smart\" target=\"_blank\" rel=\"noopener\">SMART program page</a>, and ask us to show you the current terms in writing as part of any proposal."),
      ("h2", "Net metering"),
      ("p", "Net metering credits you for excess electricity your system sends to the grid. Rules are set by the state and your utility. <strong>Not verified by us for this page;</strong> see the <a href=\"https://www.mass.gov/guides/net-metering-guide\" target=\"_blank\" rel=\"noopener\">mass.gov net metering guide</a>."),
      ("h2", "Massachusetts residential renewable energy income tax credit"),
      ("p", "Massachusetts has offered a state income tax credit for residential renewable energy systems. <strong>Not verified by us for this page;</strong> confirm the current amount and eligibility with the Massachusetts Department of Revenue at <a href=\"https://www.mass.gov/info-details/learn-about-the-residential-renewable-energy-income-tax-credit\" target=\"_blank\" rel=\"noopener\">mass.gov</a> or a tax professional."),
      ("h2", "Batteries: Mass Save HEAT Loan"),
      ("p", "<strong>Verified.</strong> Mass Save lists residential batteries enrolled in ConnectedSolutions among upgrades eligible for 0% financing up to $25,000. Source: <a href=\"https://www.masssave.com/en/Rebates-and-Incentives/financing\" target=\"_blank\" rel=\"noopener\">Mass Save: 0% financing</a>."),
      ("h2", "Next step"),
      ("p", "See <a href=\"/solar/solar-panel-installation/\">solar panel installation</a> and <a href=\"/solar/solar-battery-storage/\">battery storage</a>, or request an estimate below."),
    ],
    "faqs": [
      ("Is the 30% federal solar tax credit still available?", "Not for homeowner systems placed in service after December 31, 2025, according to the IRS."),
      ("Will you include incentives in my proposal?", "Any incentive shown in a proposal should name the program and link to its current official terms. Ask us to point out each one."),
    ],
  },
]
