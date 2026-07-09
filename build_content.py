# -*- coding: utf-8 -*-
"""Generate complete F&E reviewer JSON content from NCM 212 lecture notes."""
import json, os
BASE = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(BASE, exist_ok=True)

def save(name, data):
    path = os.path.join(BASE, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("wrote", name, "bytes", os.path.getsize(path))

# ─── 01 FOUNDATIONS ───────────────────────────────────────────
save("01-foundations.json", {
  "id": "foundations",
  "title": "Foundational Concepts & Assessments",
  "subtitle": "Cell · Membrane · Body Water · Fluid Gain/Loss",
  "objectives": [
    "Describe the cell as the basic unit and the role of the semi-permeable membrane",
    "Explain phospholipid bilayer, proteins, and cell coat",
    "State factors affecting total body water and its functions",
    "Compare sensible vs insensible water loss and 24-hour I&O values",
    "List routes of fluid loss"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Key Elements Underlying Fluid & Electrolyte Imbalance",
      "body": "The cell membrane is the central structure that separates intracellular from extracellular compartments and controls exchange of water, nutrients, electrolytes, and waste. Understanding membrane structure and transport is the foundation for all fluid and electrolyte concepts."
    },
    {
      "type": "cards",
      "title": "The Cell",
      "items": [
        {"term": "Cell", "def": "Smallest autonomous functional unit of the body. Fetal cells are undifferentiated; with growth they differentiate into specific tissue types forming organs and systems."},
        {"term": "Undifferentiated cell", "def": "Cell or tissue without specialized ('mature') structures or functions. Example: an undifferentiated cell becomes a cardiac cell or a gastric cell."},
        {"term": "Differentiated cell", "def": "A cell that has become a specific cell type with specialized structure and function."}
      ]
    },
    {
      "type": "cards",
      "title": "Cell Wall / Cell Membrane",
      "items": [
        {"term": "Security guard / gate", "def": "Accepts what enters and exits the cell. Separates intracellular from extracellular components."},
        {"term": "Semi-permeable membrane", "def": "Thin biological sheet that allows certain molecules to pass more easily than others — mostly from ECF to ICF. Enables energy exchange, synthesis of complex molecules, electrical events, and cell replication."},
        {"term": "Diffusion", "def": "Molecules tend to move from areas of high concentration to areas of low concentration."}
      ]
    },
    {
      "type": "split",
      "title": "Cell Membrane Composition",
      "columns": [
        {
          "heading": "a. Phospholipids (bilayer)",
          "points": [
            "Arranged with one hydrophilic end and one hydrophobic end",
            "Hydrophilic head (loving water): faces outside of membrane, retains water, adheres to neighboring cells",
            "Hydrophobic tail (hating water): associates with other fatty groups to exclude hydrophilic groups; points inside the membrane",
            "Sometimes called the central part of the cell membrane"
          ]
        },
        {
          "heading": "b. Proteins",
          "points": [
            "Second major component — most membrane functions occur here",
            "Transport lipid-insoluble particles as carriers through the membrane",
            "Some proteins form ion channels for electrolyte exchange",
            "A lipoprotein is needed for lipid-insoluble particles to pass",
            "Na+ stays in ECF; K+ stays in ICF — they do not freely cross"
          ]
        },
        {
          "heading": "c. Cell Coat",
          "points": [
            "Long chains of complex carbohydrates: glycoproteins, glycolipids, lectins",
            "Forms the outside surface of the cell",
            "Helps in cell-to-cell recognition and adhesion",
            "Lets cells communicate location so they do not stick incorrectly"
          ]
        }
      ]
    },
    {
      "type": "viz-bilayer",
      "title": "Phospholipid Bilayer Visualization"
    },
    {
      "type": "concept",
      "title": "Body Fluid Composition",
      "body": "Body fluid is composed of water and various dissolved substances (solutes). Water is absorbed in the gastrointestinal tract."
    },
    {
      "type": "list",
      "title": "Functions of Water",
      "items": [
        "Provides a medium for transport and exchange of nutrients, O₂, CO₂, and metabolic wastes to/from cells",
        "Provides a medium for metabolic reactions within cells",
        "Assists in regulating body temperature through evaporation of perspiration (thermoregulation)"
      ]
    },
    {
      "type": "table",
      "title": "Factors Affecting Body Water",
      "headers": ["Factor", "Values / Notes"],
      "rows": [
        ["Age — Infant", "70% – 80%"],
        ["Age — Adult", "50% – 60%"],
        ["Age — Elderly", "45% – 50%"],
        ["Gender — Male", "~60%"],
        ["Gender — Female", "~50% (greater fat:lean ratio → lower % water)"],
        ["Body fat / Obesity", "Fat cells contain little water → TBW ↓ to 45–50% with obesity and aging"],
        ["Very thin person", "Greater proportion of water to total body weight"]
      ]
    },
    {
      "type": "callout",
      "tone": "tip",
      "title": "Memory tip",
      "body": "Thin > normal > obese for body water %. Infant > adult > elderly. Males > females (muscle mass vs fat distribution)."
    },
    {
      "type": "numbered",
      "title": "8 Functions of Body Water",
      "items": [
        "Temperature regulation (by perspiration)",
        "Transport of materials to/from the cells",
        "Aqueous medium for cellular metabolism",
        "Assist in food digestion (hydrolysis)",
        "Act as solvent in which solutes are available for cell function",
        "Maintain blood volume (for the body to compensate)",
        "Medium of waste excretion (helps avoid constipation)",
        "Cushion body parts from injury"
      ]
    },
    {
      "type": "concept",
      "title": "Fluid Balance Rule",
      "body": "To maintain normal fluid balance, body water intake and output should be approximately equal. Average fluid intake and output is about 2500 mL over a 24-hour period. Variations within a client may not exceed 50 mL and should always be equal. Can also estimate as 30 mL/kg (e.g., 52 kg × 30 = 1560 mL)."
    },
    {
      "type": "cards",
      "title": "Insensible Water Loss",
      "items": [
        {"term": "Definition", "def": "Amount of body fluid lost daily that is not easily measured — from respiratory system and sweating from the skin."},
        {"term": "Routes", "def": "Skin, lungs, and feces."},
        {"term": "Increases with", "def": "Exercise (perspiration), high environmental temperatures, illnesses that ↑ RR, perspiration, or GI losses. ↑ RR → water loss via lung evaporation. Diarrhea → abnormal fluid loss."}
      ]
    },
    {
      "type": "viz-io",
      "title": "24-Hour Fluid Gain & Loss (Adult ~2500 mL)"
    },
    {
      "type": "table",
      "title": "Approximate 24-Hour Intake & Output",
      "headers": ["Intake", "mL", "Output", "mL"],
      "rows": [
        ["H₂O (orally)", "1000", "Urine", "1500"],
        ["Water in food", "1300", "Feces", "200"],
        ["Oxidation", "200", "Perspiration", "500"],
        ["", "", "Respiration", "300*"],
        ["Total", "2500", "Total", "2500"]
      ],
      "note": "*Lecture notes also list respiration ~30 mL in one table and ~300 mL in notes — clinically, insensible respiratory loss is typically ~300–400 mL/day. Intake must equal output. Psychogenic polydipsia = excessive drinking → water intoxication / FVE."
    },
    {
      "type": "list",
      "title": "Routes of Fluid Loss",
      "items": [
        "A. Kidneys — most sensitive route of water/fluid loss",
        "B. Skin",
        "C. Lungs",
        "D. Gastrointestinal Tract"
      ]
    },
    {
      "type": "callout",
      "tone": "note",
      "title": "Urine timing tip",
      "body": "Urinate every 2–3 hours, 5–7 times/day to help prevent UTI. Specific times: upon waking, before meals, around 7 pm, and before sleeping."
    }
  ],
  "flashcards": [
    {"q": "What % TBW does an infant have?", "a": "70–80%"},
    {"q": "Adult male vs female TBW?", "a": "Male ~60%, Female ~50%"},
    {"q": "Average 24-hr I&O?", "a": "~2500 mL each"},
    {"q": "Fluid estimate by weight?", "a": "30 mL/kg IBW"},
    {"q": "What faces outside in the phospholipid bilayer?", "a": "Hydrophilic head"},
    {"q": "Most sensitive route of fluid loss?", "a": "Kidneys"},
    {"q": "Insensible losses occur via?", "a": "Skin, lungs, feces (not easily measured)"}
  ]
})

# ─── 02 ELECTROLYTES ─────────────────────────────────────────
save("02-electrolytes.json", {
  "id": "electrolytes",
  "title": "Electrolytes & Body Fluid Compartments",
  "subtitle": "Ions · Distribution · Serum Values · ICF vs ECF",
  "objectives": [
    "Define electrolytes, cations, anions, and mEq/L",
    "List 4 major functions of electrolytes",
    "Identify major electrolytes per compartment",
    "Recall serum component normal values",
    "Describe ICF, ECF, interstitial, intravascular, and transcellular fluid"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "What Are Electrolytes?",
      "body": "Body fluids contain water molecules and chemical compounds that can remain intact or dissociate into discrete particles. Electrolytes are substances that dissociate in solution to form charged particles called ions. Cations = positively charged; anions = negatively charged. Expressed in milliequivalents per liter (mEq/L)."
    },
    {
      "type": "split",
      "title": "Ion Charges",
      "columns": [
        {"heading": "Cations (+)", "points": ["Positively charged electrolytes", "Examples: Na⁺, K⁺, Ca⁺⁺, Mg⁺⁺"]},
        {"heading": "Anions (−)", "points": ["Negatively charged electrolytes", "Examples: Cl⁻, HCO₃⁻, HPO₄²⁻, SO₄²⁻, proteins"]}
      ]
    },
    {
      "type": "numbered",
      "title": "Four Major Functions of Electrolytes",
      "items": [
        "Assisting with regulation of water balance",
        "Regulating and maintaining acid–base balance",
        "Contributing to enzyme reactions",
        "Essential for neuromuscular activity"
      ]
    },
    {
      "type": "callout",
      "tone": "tip",
      "title": "Where electrolytes go, water will follow",
      "body": "Homeostasis = steady internal physical and chemical conditions. Maintain proportion of water and electrolytes or physiological malfunction occurs. Compensatory mechanisms promote balance."
    },
    {
      "type": "table",
      "title": "Strong / Weak / Non-Electrolytes",
      "headers": ["Type", "Behavior", "Examples"],
      "rows": [
        ["Strong electrolytes", "Fully dissociate in water", "NaOH, NaCl, HCl"],
        ["Weak electrolytes", "Incompletely dissociate", "Water, acetic acid, ammonia"],
        ["Non-electrolytes", "Do not dissociate", "Sugar, alcohol, oil"]
      ]
    },
    {
      "type": "split",
      "title": "Major Electrolyte per Body Compartment",
      "columns": [
        {
          "heading": "Extracellular Fluid (ECF)",
          "points": [
            "Anions: Chloride Cl⁻ (most abundant), Bicarbonate HCO₃⁻",
            "Cations: Sodium Na⁺ (most abundant), Calcium Ca⁺⁺, Magnesium Mg⁺⁺",
            "Note: Sodium chloride for burn patients (equal proportions)"
          ]
        },
        {
          "heading": "Intracellular Fluid (ICF)",
          "points": [
            "Anions: Phosphorus/Phosphate HPO₄²⁻ (most abundant), Sulfates SO₄²⁻, Proteins",
            "Cations: Potassium K⁺ (most abundant), Magnesium Mg⁺⁺"
          ]
        }
      ]
    },
    {
      "type": "viz-compartments",
      "title": "Body Fluid Compartment Distribution"
    },
    {
      "type": "table",
      "title": "Cation Distribution (mEq/L approx.)",
      "headers": ["Cation", "Plasma", "Interstitial", "ICF"],
      "rows": [
        ["Sodium (Na⁺)", "142", "146", "15"],
        ["Potassium (K⁺)", "5", "5", "150"],
        ["Calcium (Ca⁺⁺)", "5", "3", "2"],
        ["Magnesium (Mg⁺⁺)", "2", "1", "27"],
        ["Total", "154", "—", "—"]
      ]
    },
    {
      "type": "table",
      "title": "Anion Distribution (mEq/L approx.)",
      "headers": ["Anion", "Plasma", "Interstitial", "ICF"],
      "rows": [
        ["Chloride (Cl⁻)", "102", "114*", "1"],
        ["Bicarbonate (HCO₃⁻)", "27", "30", "10"],
        ["Phosphate (HPO₄²⁻)", "2", "2", "100"],
        ["Sulfate (SO₄²⁻)", "1", "1", "20"],
        ["Organic acid", "5", "8", "0"],
        ["Proteinate (Prot⁻)", "16", "1", "73"]
      ],
      "note": "*PDF lists interstitial Cl as 14 in one place — clinically interstitial Cl is closer to plasma. Use lecture table as given for exams."
    },
    {
      "type": "electrolyte-grid",
      "title": "Common Electrolytes — Function & Sources",
      "items": [
        {
          "name": "Sodium (Na⁺)",
          "ecf": "134–145 mEq/L",
          "icf": "15–20 mEq/L",
          "functions": ["Regulates fluid volume within ECF", "Regulates vascular osmotic pressure", "Controls water distribution ECF↔ICF", "Nerve impulse conduction", "Neuromuscular excitability"],
          "sources": ["Table salt", "Cheese", "Milk", "Processed meat", "Poultry", "Shellfish", "Fish", "Eggs", "Ham/bacon"]
        },
        {
          "name": "Potassium (K⁺)",
          "ecf": "3.5–5 mEq/L",
          "icf": "150–155 mEq/L",
          "functions": ["Regulates osmolality of ICF", "Transmission of nerve impulses", "Skeletal & smooth muscle contraction", "Acid–base balance via H⁺ exchange"],
          "sources": ["Bananas", "Oranges", "Dried fruits", "Vegetables", "Meats", "Nuts"]
        },
        {
          "name": "Calcium (Ca⁺)",
          "ecf": "8.5–10 mEq/L",
          "icf": "1–2 mEq/L",
          "functions": ["Strength of bones & teeth", "Cell membrane thickness/strength", "Nerve impulse transmission", "Neuromuscular excitability", "Blood coagulation", "Enzyme & hormone activation"],
          "sources": ["Dairy", "Sardines", "Whole grains", "Green leafy vegetables"]
        },
        {
          "name": "Magnesium (Mg⁺)",
          "ecf": "1.3–2.1 mEq/L",
          "icf": "27–29 mEq/L",
          "functions": ["Activates enzyme systems (Vit B, K, Ca, protein)", "Regulates serum Ca, P, K", "Promotes neuromuscular activity"],
          "sources": ["Green leafy vegetables", "Grains", "Fish", "Nuts"]
        }
      ]
    },
    {
      "type": "table",
      "title": "Serum Component & Normal Values",
      "headers": ["Component", "Conventional", "SI"],
      "rows": [
        ["Sodium (Na⁺)", "135–145 mEq/L", "135–145 mmol/L"],
        ["Chloride (Cl⁻)", "98–106 mEq/L", "98–106 mmol/L"],
        ["Bicarbonate (HCO₃⁻)", "22–26 mEq/L", "22–26 mmol/L"],
        ["Calcium (Ca⁺)", "8.5–10.0 mEq/L", "2.1–2.6 mmol/L"],
        ["Potassium (K⁺)", "3.5–5.0 mEq/L", "3.5–5.0 mmol/L"],
        ["Phosphate / Inorganic P", "1.7–2.6 mEq/L (2.5–4.5 mg/dL)", "0.8–1.5 mmol/L"],
        ["Magnesium (Mg⁺)", "1.6–2.6 mg/dL (1.3–2.1 mEq/L)", "0.8–1.3 mmol/L"],
        ["Serum Osmolality", "275–295 mOsm/kg", "275–295 mmol/L"]
      ]
    },
    {
      "type": "cards",
      "title": "Body Fluid Compartments",
      "items": [
        {"term": "Total Body Water", "def": "~60% of body weight of an average adult. 1 L fluid ≈ 2.2 lb (1 kg)."},
        {"term": "ICF (40%)", "def": "Within cells; 2/3 of body water; medium for metabolic processes. Rich in K⁺, Mg⁺⁺, phosphates, proteins."},
        {"term": "ECF (20%)", "def": "Outside cells; rich in Na⁺, Cl⁻, HCO₃⁻."},
        {"term": "Interstitial (15%)", "def": "Spaces between most cells; includes lymph; immediate microenvironment for ion/protein/nutrient movement."},
        {"term": "Intravascular (5%)", "def": "Plasma within arteries, veins, capillaries."},
        {"term": "Transcellular (~1%)", "def": "Urine, digestive secretions, perspiration, CSF, pleural, synovial, intraocular, gonadal, pericardial fluids. Significant daily gains/losses usually do not occur here."}
      ]
    }
  ],
  "flashcards": [
    {"q": "Most abundant ECF cation?", "a": "Sodium (Na⁺)"},
    {"q": "Most abundant ICF cation?", "a": "Potassium (K⁺)"},
    {"q": "Most abundant ECF anion?", "a": "Chloride (Cl⁻)"},
    {"q": "Most abundant ICF anion?", "a": "Phosphate (HPO₄²⁻)"},
    {"q": "Normal Na⁺?", "a": "135–145 mEq/L"},
    {"q": "Normal K⁺?", "a": "3.5–5.0 mEq/L"},
    {"q": "Normal serum osmolality?", "a": "275–295 mOsm/kg"},
    {"q": "ICF vs ECF % of body weight?", "a": "ICF 40%, ECF 20% (of ~60% TBW)"}
  ]
})

# ─── 03 TRANSPORT ────────────────────────────────────────────
save("03-transport.json", {
  "id": "transport",
  "title": "Active & Passive Transport",
  "subtitle": "Na/K Pump · Endocytosis · Osmosis · Diffusion · Filtration",
  "objectives": [
    "Differentiate active vs passive transport",
    "Describe the Na⁺/K⁺ pump steps (3 Na out, 2 K in)",
    "Compare phagocytosis, pinocytosis, RME, and exocytosis",
    "Define osmosis, osmolality, diffusion, filtration, hydrostatic pressure"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Active Transport",
      "body": "Allows molecules to move across cell/epithelial membranes against a concentration gradient. Requires energy (ATP) and a carrier mechanism to maintain higher concentration on one side. Transports complex sugars, ions, large cells, proteins. Concentration gradient = inequality of solute concentration between two compartments."
    },
    {
      "type": "split",
      "title": "Types of Active Transport",
      "columns": [
        {"heading": "1. Primary Active Transport", "points": ["Uses the initial source of energy to carry the substance"]},
        {"heading": "2. Secondary Active Transport (cotransport)", "points": ["Harnesses energy from primary active transport as a cotransporter of a secondary substance"]}
      ]
    },
    {
      "type": "viz-nak-pump",
      "title": "Sodium–Potassium Pump (3 Na⁺ out · 2 K⁺ in)"
    },
    {
      "type": "numbered",
      "title": "Na⁺/K⁺ Pump Process",
      "items": [
        "1st: Pump binds three sodium ions and a molecule of ATP",
        "2nd: Splitting of ATP provides energy to change channel shape; Na⁺ driven through channel",
        "3rd: Na⁺ released outside; new shape allows two K⁺ to bind",
        "4th: Release of phosphate reverts channel; K⁺ released inside the membrane"
      ]
    },
    {
      "type": "cards",
      "title": "Endocytosis (into the cell)",
      "items": [
        {"term": "Definition", "def": "Plasma membrane surrounds the substance and transports it into the cell."},
        {"term": "Phagocytosis", "def": "Cellular eating — plasma membrane engulfs solid material forming a phagocytic vesicle (fluid inside)."},
        {"term": "Pinocytosis", "def": "Cellular drinking — membrane folds inward forming a channel; dissolved substances enter; closed channel = pinocytic vesicle."},
        {"term": "Receptor-Mediated Endocytosis (RME)", "def": "Also clathrin-mediated; cells absorb metabolites, hormones, proteins (and sometimes viruses) by inward budding of plasma membrane."}
      ]
    },
    {
      "type": "numbered",
      "title": "Exocytosis (out of the cell)",
      "items": [
        "Moves materials out of the cell",
        "Material carried in a membranous vesicle",
        "Vesicle migrates to the plasma membrane",
        "Vesicle combines with the plasma membrane",
        "Material emptied to the outside"
      ]
    },
    {
      "type": "concept",
      "title": "Passive Transport",
      "body": "No energy needed. Molecules move from higher to lower concentration to maintain balance/equilibrium. Waste molecules including water and CO₂ move out of the cell this way."
    },
    {
      "type": "cards",
      "title": "Kinds of Passive Transport",
      "items": [
        {"term": "Osmosis", "def": "Water moves across a selectively permeable membrane from lower solute concentration to higher solute concentration until concentrations equalize. Membrane allows water but is relatively impermeable to solutes."},
        {"term": "Osmolality", "def": "Concentration of a solution = number of solutes per kg of water (mOsm/kg). ECF osmolality depends chiefly on Na⁺. Estimate ≈ 2 × serum Na⁺ (~142). Glucose and urea also contribute. Normal: 280–300 mOsm/kg (uniformity) / 275–295 in serum table."},
        {"term": "Diffusion — Simple", "def": "Solutes move from high to low concentration without a carrier."},
        {"term": "Diffusion — Facilitated", "def": "Uses a carrier/channel protein but still no ATP."},
        {"term": "Filtration", "def": "Movement of fluid and solutes through a membrane due to hydrostatic pressure."},
        {"term": "Hydrostatic Pressure", "def": "Pressure exerted by fluid; drives filtration (e.g., capillary filtration)."}
      ]
    }
  ],
  "flashcards": [
    {"q": "Na/K pump ratio?", "a": "3 Na⁺ out, 2 K⁺ in per ATP"},
    {"q": "Cellular eating vs drinking?", "a": "Phagocytosis vs pinocytosis"},
    {"q": "Osmosis direction for water?", "a": "From low solute → high solute concentration"},
    {"q": "Estimate serum osmolality?", "a": "≈ 2 × serum sodium"},
    {"q": "Does passive transport need ATP?", "a": "No"}
  ]
})

print("batch1 done")
