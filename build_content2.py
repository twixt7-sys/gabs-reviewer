# -*- coding: utf-8 -*-
"""Generate sections 04-08 JSON content."""
import json, os
BASE = os.path.join(os.path.dirname(__file__), "data")

def save(name, data):
    path = os.path.join(BASE, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("wrote", name)

save("04-regulation.json", {
  "id": "regulation",
  "title": "Fluid Regulation & Shifting",
  "subtitle": "Thirst · Kidneys · RAAS · ADH · ANP · Edema",
  "objectives": [
    "List primary fluid regulators and their roles",
    "Trace the RAAS cascade and effects",
    "Compare ADH, ANP, cortisol, and PTH actions",
    "Explain four major causes of edema and plasma↔interstitial shifts"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Fluid Regulation Principle",
      "body": "Intake should equal output. Regulators respond to deficit or overload and affect volume, distribution, and composition of body fluids. High-risk for dehydration: babies, elderly, coma patients. Independent nursing: pat water on dry lips. Manifestation of ↓ water volume: urine output < 30 mL/hr (reabsorption)."
    },
    {
      "type": "cards",
      "title": "Primary Regulators",
      "items": [
        {"term": "1. Thirst", "def": "Maintains fluid balance. Stimulated by hypothalamus."},
        {"term": "2. Kidneys", "def": "Regulate fluid volume and electrolyte balance. Major functions: (a) regulate ECF volume & osmolality by selective retention/excretion; (b) regulate ECF electrolytes; (c) regulate pH by retaining H⁺; (d) excrete metabolic waste/toxins. ↑ creatinine, phosphorus, serum K → possible cardiac concern (K manages smooth muscle contractility)."},
        {"term": "3. Respiratory system", "def": "Excretes moisture; plays role in acid–base balance; regulates CO₂ excretion (esp. respiratory acidosis)."},
        {"term": "4. RAAS", "def": "Maintains intravascular fluid balance and blood pressure."},
        {"term": "5. ADH (Vasopressin)", "def": "Promotes water reabsorption in deficit states."},
        {"term": "6. ANP", "def": "Released by atrial muscle cells in fluid overload. Affects CV, renal, GI, neuro, endocrine. Opposes renin; blocks Na-retaining effect of aldosterone; promotes Na wasting & ↑ UO in FVE."},
        {"term": "7. Cortisol", "def": "↑ GFR, ↑ renal plasma flow, ↑ phosphate excretion, ↑ Na and water retention."},
        {"term": "8. PTH", "def": "Most important endocrine regulator of Ca and phosphorus in ECF. Acts mainly on bones and kidneys."}
      ]
    },
    {
      "type": "viz-raas",
      "title": "RAAS Cascade Visualization"
    },
    {
      "type": "numbered",
      "title": "RAAS Example (FVD / Hemorrhage)",
      "items": [
        "↓ blood flow and ↓ BP",
        "Renin released from juxtaglomerular cells of kidney",
        "Renin + angiotensinogen (plasma protein) → Angiotensin I",
        "Travels to lungs → ACE converts to Angiotensin II",
        "Angiotensin II = potent vasoconstrictor (↑ BP)",
        "Also stimulates thirst and adrenal cortex → aldosterone",
        "Manifestations: ↑ BP, ↓ urine output, ↑ water intake"
      ]
    },
    {
      "type": "split",
      "title": "Fluid Shifting",
      "columns": [
        {
          "heading": "A. Plasma → Interstitial (Edema)",
          "points": [
            "Shown in extremities and head; localized or generalized (anasarca)",
            "Pitting: pressure returns slowly (2–3 sec)",
            "Non-pitting: returns immediately"
          ]
        },
        {
          "heading": "B. Interstitial → Plasma",
          "points": [
            "Edema fluid moves back to circulation",
            "Occurs with excess hypertonic infusion",
            "Osmosis: fluid moves toward higher solute"
          ]
        }
      ]
    },
    {
      "type": "numbered",
      "title": "Four Major Causes of Edematous State",
      "items": [
        "Decreased colloid osmotic pressure in capillary — e.g., burn shock (1st 24 hrs: intravascular → interstitial → hypovolemia; needs fluid resuscitation); liver failure; low serum albumin",
        "Increased capillary hydrostatic pressure — e.g., CHF",
        "Increased capillary permeability — e.g., burn, allergic reaction (capillary leak → swelling)",
        "Lymphatic obstruction or ↑ interstitial colloid osmotic pressure — e.g., removal of lymph structures"
      ]
    },
    {
      "type": "list",
      "title": "Edema Management",
      "items": [
        "Diuretic therapy (e.g., furosemide/Acro cemide, spironolactone)",
        "Elevate affected extremity → ↑ venous return",
        "Wear elastic support stockings in the morning",
        "Low albumin: albumin IV (colloid; store fridge 2–8°C for efficacy)"
      ]
    }
  ],
  "flashcards": [
    {"q": "Where is thirst stimulated?", "a": "Hypothalamus"},
    {"q": "What converts Ang I → Ang II?", "a": "ACE in the lungs"},
    {"q": "ANP response to FVE?", "a": "Na wasting, ↑ urine output; opposes renin/aldosterone"},
    {"q": "Oliguria threshold mentioned?", "a": "< 30 mL/hr"},
    {"q": "Burn shock fluid shift (1st 24h)?", "a": "Intravascular → interstitial (hypovolemia)"}
  ]
})

save("05-imbalances.json", {
  "id": "imbalances",
  "title": "Fluid Volume Imbalances",
  "subtitle": "FVD Types · Labs · FVE · ECF/ICF Overload · Nursing Care",
  "objectives": [
    "Differentiate iso-/hyper-/hypo-osmolar FVD",
    "Recognize FVD/FVE signs, labs, and complications",
    "Apply medical and nursing management for FVD and FVE",
    "Interpret CVP changes"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Fluid Volume Deficit (FVD)",
      "body": "Decrease in intravascular, interstitial, and/or ICF. Examples: diarrhea, insufficient intake, failed regulatory mechanisms. May combine with electrolyte or acid–base imbalances. Continued dehydration → hypovolemic shock → death."
    },
    {
      "type": "cards",
      "title": "Three Types of FVD",
      "items": [
        {"term": "1. Isoosmolar FVD", "def": "Most common. Na and water lost in equal amounts."},
        {"term": "2. Hyperosmolar FVD", "def": "More fluid lost than sodium → serum osmolality more concentrated (> 295 mOsm/kg)."},
        {"term": "3. Hypoosmolar FVD", "def": "Electrolyte loss > fluid loss (rare)."}
      ]
    },
    {
      "type": "list",
      "title": "Causes of FVD",
      "items": [
        "Diarrhea (e.g., 6× watery stools), vomiting, GI suctioning (NGT), interstitial fistula",
        "Diuretics, renal disorder, endocrine disorder",
        "Excessive exercise / extreme heat (perspiration)",
        "Hemorrhage, chronic laxative abuse",
        "Patient not responsive to thirst"
      ]
    },
    {
      "type": "split",
      "title": "FVD Manifestations by System",
      "columns": [
        {"heading": "General / CV", "points": ["Weight loss", "Poor skin turgor", "Flat neck veins", "Orthostatic hypotension (↓ 15 mmHg systolic)", "Compensatory: vasoconstriction, ↑ BP attempt, tachycardia, pale cool skin, ↓ UO"]},
        {"heading": "Oral / GU / Neuro / Skin", "points": ["Dry lips, sticky mucous membranes, tongue furrows", "↓ UO, ↑ specific gravity", "Anxious, restless, altered mentation; severe → comatose", "Dry, pale, cool skin"]}
      ]
    },
    {
      "type": "table",
      "title": "FVD Severity by Weight Loss",
      "headers": ["Severity", "% Weight Loss"],
      "rows": [
        ["Mild FVD", "2–5%"],
        ["Moderate FVD", "6–9%"],
        ["Severe FVD", "> 10%"]
      ]
    },
    {
      "type": "cards",
      "title": "Laboratory & Diagnostic Tests (FVD)",
      "items": [
        {"term": "Serum electrolytes", "def": "K and others may fall; Na may be delayed."},
        {"term": "Serum osmolality", "def": "FVD → highly concentrated."},
        {"term": "CBC", "def": "Hct ↑ when concentrated; ↓ Hct = more fluid; ↓ Hgb may = internal bleeding."},
        {"term": "Urine SG & osmolality", "def": "Concentrated in FVD."},
        {"term": "CVP", "def": "Catheter at SVC/right atrium for fluid volume status. Normal ~2–6 mmHg or 8–12 mmHg (packaging-dependent; avoid rise to 15). Elevated = overhydration; decreased = hemorrhage, dehydration, fluid shifting, negative pressure breathing."}
      ]
    },
    {
      "type": "split",
      "title": "CVP Changes",
      "columns": [
        {"heading": "Elevated CVP", "points": ["Overhydration / ↑ venous return", "Heart failure → venous congestion", "Positive pressure breathing"]},
        {"heading": "Decreased CVP", "points": ["Hypovolemic shock / hemorrhage", "Negative pressure breathing (retractions, SCI)"]}
      ]
    },
    {
      "type": "cards",
      "title": "Medical Management of FVD",
      "items": [
        {"term": "Goal", "def": "Correct fluid loss based on acuteness and severity."},
        {"term": "Oral rehydration", "def": "Safest if tolerated. Adults: min ~1500 mL/day or 30 mL/kg IBW (e.g., 54 kg → 1620 mL). Vomiting → NPO ≥ 2 hrs; don't force fluids. Gradual rehydration in older adults."},
        {"term": "IV rehydration", "def": "If severe/unable to ingest. Match tonicity: Isotonic FVD→isotonic; Hypertonic FVD→hypotonic; Hypotonic FVD→hypertonic."},
        {"term": "Monitor complications", "def": "Liver/heart/kidney disease may not tolerate large volumes — avoid fast drip; monitor urine, I&O, CVP, weight, labs."},
        {"term": "Correct cause", "def": "Antiemetic, antidiarrheal, antibiotics, antipyretics as indicated."}
      ]
    },
    {
      "type": "numbered",
      "title": "Nursing Management of FVD",
      "items": [
        "Identify risk; initiate orders; treat FVD; monitor therapy effects",
        "Monitor I&O (severe: q hourly / q4 / q shift)",
        "Monitor VS and CVP if line present",
        "Daily weights (early AM, before meals, after void; drain urine bag)",
        "Capillary refill (bleeding source?)",
        "Report UO < 30 mL for 2 consecutive hours",
        "Assess mucous membranes & skin turgor; oral care",
        "Keep fluids accessible; administer/monitor oral fluids; infusion pumps for flow rate",
        "Safety for fatigue/dizziness"
      ]
    },
    {
      "type": "concept",
      "title": "Excess Fluid Volume (EFV / FVE)",
      "body": "Both water and sodium retained. Caused by fluid overload or impaired homeostasis. May lead to intravascular hypervolemia and interstitial edema (excess interstitial fluid)."
    },
    {
      "type": "list",
      "title": "Causes of EFV",
      "items": [
        "Heart failure, cirrhosis, renal failure, adrenal disorders",
        "Corticosteroid administration",
        "Stress → release of ADH and aldosterone"
      ]
    },
    {
      "type": "concept",
      "title": "Pathophysiology Snapshot",
      "body": "Expanded ECF → ↑ vascular pressure → baroreceptors fire to CNS → SNS inhibited → RAAS declines → vasodilation, ↓ BP, ↓ Na reabsorption, ↑ urine output (compensatory)."
    },
    {
      "type": "list",
      "title": "FVE Signs & Symptoms",
      "items": [
        "Peripheral edema, distended neck veins, dyspnea, tachycardia, hypertension",
        "Reduced O₂ sat, crackles, weight gain, puffy eyelids, I&O changes"
      ]
    },
    {
      "type": "split",
      "title": "ECF vs ICF Overload",
      "columns": [
        {
          "heading": "ECF Overload",
          "points": [
            "Edema / hypervolemia / isotonic FVE (Na & water equal)",
            "Causes: excess Na intake, hypertonic fluids, DI, CHF, cirrhosis, renal failure, Cushing's, hyperaldosteronism",
            "S/Sx: pitting edema, periorbital edema, SOB, rapid weight gain, tachycardia, HTN"
          ]
        },
        {
          "heading": "ICF Overload (Water Intoxication)",
          "points": [
            "Causes: hypotonic IV (0.45% NS, D5W), free water via enteral tube, SIADH, psychogenic polydipsia",
            "S/Sx: headache, irritability, confusion, anxiety/muscle weakness/twitching, dyspnea on exertion, ↑ RR, N/V, thirst, ↑ BP, ↓ pulse"
          ]
        }
      ]
    },
    {
      "type": "cards",
      "title": "FVE Diagnostics & Management",
      "items": [
        {"term": "Labs", "def": "Electrolytes/osmolality often normal; Hct/Hgb ↓ (hemodilution); creatinine, BUN, LFTs; chest radiograph."},
        {"term": "Loop diuretics", "def": "Inhibit Na/Cl reabsorption in ascending loop of Henle (e.g., furosemide)."},
        {"term": "Thiazides", "def": "↓ absorption in distal tubule → excrete Na, Cl, K, water (e.g., chlorothiazide)."},
        {"term": "K-sparing", "def": "Inhibit Na–K exchange in distal tubule (spironolactone, triamterene)."},
        {"term": "Other", "def": "Fluid management (KVO); LSLF / Na-restricted diet."}
      ]
    },
    {
      "type": "list",
      "title": "Nursing Management of FVE",
      "items": [
        "Assess VS; Fowler's if dyspnea/orthopnea; O₂ as needed",
        "Daily weights (same time, clothing, scale)",
        "Scenario (neck veins, 500 mL IV in 1 hr, CHF, low SpO₂): close roller clamp, O₂, call MD; diuretics likely"
      ]
    }
  ],
  "flashcards": [
    {"q": "Most common FVD type?", "a": "Isoosmolar (equal Na & water loss)"},
    {"q": "Hyperosmolar FVD osmolality?", "a": "> 295 mOsm/kg"},
    {"q": "Severe FVD weight loss?", "a": "> 10%"},
    {"q": "Match IV for hypertonic FVD?", "a": "Hypotonic solution"},
    {"q": "Water intoxication = ?", "a": "ICF overload"},
    {"q": "Hct in FVE?", "a": "Decreased (hemodilution)"}
  ]
})

save("06-iv-therapy.json", {
  "id": "iv-therapy",
  "title": "IV Therapy & Solutions",
  "subtitle": "Complications · Tonicity · Solutions · Cannulas · Vein Selection",
  "objectives": [
    "Identify local and systemic IV complications and management",
    "Classify crystalloids by tonicity and purpose",
    "Select appropriate IV solutions and cannula gauges",
    "Apply vein selection considerations"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "IV Therapy",
      "body": "Administration of fluids via catheter/needle into bloodstream. Effect within seconds to 15–30 minutes. Indications: life-sustaining fluids/electrolytes/nutrition (TPN), rapid meds in emergencies, hemorrhage/anemia (BT; O-neg initially), NPO/GI issues (e.g., Kabiven)."
    },
    {
      "type": "cards",
      "title": "Types of Infusions",
      "items": [
        {"term": "Continuous", "def": "Prescribed rate for set time; discontinue when ordered."},
        {"term": "Intermittent", "def": "Capped off; used periodically. Check backflow before giving."},
        {"term": "Bolus", "def": "Rapid to bloodstream. Check if med must be slow (e.g., calcium gluconate)."},
        {"term": "Piggyback / secondary", "def": "e.g., antibiotic ~30 min. Side drip OK with PNSS; don't side drip D5W if BT — change mainline to PNSS."}
      ]
    },
    {
      "type": "split",
      "title": "Methods of Infusion",
      "columns": [
        {"heading": "Gravity Drip", "points": ["IV stand ~3 ft above", "Lower position → higher drip", "Flow affected by position (fold → arm board), height, catheter patency"]},
        {"heading": "Electronic (Infusion Pump)", "points": ["Alarms for occlusion/bubbles", "Orient patient/guardian to avoid unnecessary movement"]}
      ]
    },
    {
      "type": "split",
      "title": "Colloids vs Crystalloids",
      "columns": [
        {"heading": "Colloids", "points": ["Large particles cannot cross membrane", "Pull interstitial → intravascular", "Expand circulatory volume", "After isotonic for bleeding/OR hypovolemic shock prevention", "Synthetic (Gelofusine) or natural (plasma)"]},
        {"heading": "Crystalloids", "points": ["Isotonic / hypotonic / hypertonic", "Fluid shifts by osmosis", "Primary content: electrolytes (lack large proteins)"]}
      ]
    },
    {
      "type": "callout",
      "tone": "warn",
      "title": "Tonicity matching reminder",
      "body": "Isotonic FVD → isotonic. Hypertonic FVD → hypotonic. Hypotonic FVD → hypertonic."
    },
    {
      "type": "viz-tonicity",
      "title": "Cell Response to Tonicity"
    },
    {
      "type": "cards",
      "title": "Isotonic Solutions",
      "items": [
        {"term": "Definition", "def": "Same concentration as plasma. Examples: NS, plain LR. Watch for fluid overload (distended neck veins, nasal flaring, DOB). Discontinue, notify MD, document time."},
        {"term": "LR caution", "def": "Do NOT give in severe liver disease (can't convert lactate → bicarb → acidosis). Not if pH reaches 7.5. Prefer NS if liver problem. Monitor K and cardiac rhythm with LR."}
      ]
    },
    {
      "type": "cards",
      "title": "Hypertonic Solutions",
      "items": [
        {"term": "Definition", "def": "More solutes; tonicity often > ~350 mEq/L. Examples: D5NS, D5LR (often when NPO)."},
        {"term": "Monitor", "def": "Inflammation/infiltration (cells shrink, vein basement membrane exposed); Na levels; circulatory overload (esp. DKA, impaired kidney)."}
      ]
    },
    {
      "type": "cards",
      "title": "Hypotonic Solutions",
      "items": [
        {"term": "Definition", "def": "Fewer solutes. Examples: 0.45%, 0.25%, D5W (physiologically hypotonic). Cells swell/may burst."},
        {"term": "Contraindications", "def": "↑ ICP risk (trauma, neurosurgery, stroke) — use isotonic LR instead. Burns (third-space shifting risk)."}
      ]
    },
    {
      "type": "table",
      "title": "Common IV Solutions",
      "headers": ["Solution", "Tonicity / Osm", "Key Points"],
      "rows": [
        ["0.9% NS", "Isotonic ~308 mOsm", "↑ plasma volume; Na replacement (burns/trauma); check Na first in burns; alternate with LR if ↑ Na"],
        ["Lactated Ringer's", "Isotonic ~275", "Electrolytes + buffer; surgery/neurosurgery; avoid liver failure; caution renal/HF"],
        ["Normosol-R", "Isotonic ~295; pH 7.4", "Na, Cl, Ca, K, Mg; common OR/PACU (PH)"],
        ["D5W", "Isotonic in bag → hypotonic in body ~260", "Raises fluid volume; med diluent (e.g., tramadol); NOT for resuscitation (hyperglycemia)"],
        ["D5 ½ NS", "Hypertonic ~406", "Post-op use"],
        ["D5NS", "Hypertonic ~560", "Na replacement (diarrhea, N/V); watch FVE"],
        ["D5LR", "Hypertonic ~575", "LR + ~180 cal/L; avoid kidney problems / lactic acidosis"],
        ["0.45% NaCl", "Hypotonic ~154", "Raises total fluid volume"]
      ]
    },
    {
      "type": "table",
      "title": "Electrolytes Lost",
      "headers": ["Condition", "Losses / Risks"],
      "rows": [
        ["Vomiting", "Na, K, Cl, HCO₃ → hyponatremia, hypokalemia, hypochloremia"],
        ["Diarrhea", "Na⁺, K⁺, Mg⁺, Cl⁻; vascular collapse may occur"]
      ]
    },
    {
      "type": "list",
      "title": "IVF by Purpose",
      "items": [
        "Hydration — replace water loss",
        "Nutritional — vomiting, post-op GI",
        "Maintenance — electrolyte losses",
        "Volume expander — ↑ osmotic pressure for circulatory volume (hemorrhage); colloids while awaiting BT"
      ]
    },
    {
      "type": "complication-grid",
      "title": "Local Complications of Peripheral IV",
      "items": [
        {"name": "Hematoma", "sx": ["Ecchymoses", "Swelling"], "mgmt": ["Remove catheter", "Apply pressure", "Elevate extremity"]},
        {"name": "Thrombosis", "sx": ["Slow infusion", "Fever/malaise", "Hard to flush"], "mgmt": ["Discontinue", "Cold compress", "Assess circulation"]},
        {"name": "Phlebitis", "sx": ["Redness", "Warmth", "Swelling", "Pain", "Palpable cord", "Sluggish rate"], "mgmt": ["Discontinue", "Cold then warm", "MD if severe"]},
        {"name": "Infiltration / Extravasation", "sx": ["Cool skin", "Taut skin", "Edema", "No backflow", "Slow rate"], "mgmt": ["Discontinue", "Cold compress", "Elevate"]},
        {"name": "Local infection", "sx": ["Redness/swelling", "Exudate", "↑ WBC", "↑ T lymphocytes"], "mgmt": ["Discontinue", "Culture tip", "Sterile dressing", "Antibiotics if ordered"]},
        {"name": "Venous spasm", "sx": ["Sharp pain", "Slow infusion"], "mgmt": ["Warm compress", "Restart opposite side"]}
      ]
    },
    {
      "type": "complication-grid",
      "title": "Systemic Complications",
      "items": [
        {"name": "Septicemia", "sx": ["Fluctuating temp", "Sweating", "N/V/diarrhea", "Abd pain", "Hypotension"], "mgmt": ["New IV system bottle→needle", "C/S before antibiotics", "Close monitoring"]},
        {"name": "Fluid overload", "sx": ["Weight gain", "Puffy lids", "Edema", "HTN", "I&O changes", "SOB", "Crackles", "Distended neck veins"], "mgmt": ["↓/close rate", "High Fowler's", "Keep warm", "VS", "O₂", "Microdrip/controller"]},
        {"name": "Air embolism", "sx": ["Lightheaded", "Dyspnea", "Cyanosis", "Tachypnea", "Wheeze", "Cough", "Chest pain", "Hypotension"], "mgmt": ["Call for help", "Trendelenburg", "O₂", "VS/SpO₂", "Intubation assist"]}
      ]
    },
    {
      "type": "list",
      "title": "Vein Selection Considerations",
      "items": [
        "Age: peds difficult; elderly — loose/no tight tourniquet (burst/'dancing' veins)",
        "Sites: burn on R → use L; AVF planned/created → opposite arm; mastectomy → unaffected side",
        "Catheter size; purpose (BT needs larger gauge — adult 18 or 20)",
        "Osmolarity (concentrated → larger veins); volume/rate/length; mobility (non-dominant; kids often foot + splint)",
        "Max 2–3 attempts then ask colleague; start distal → proximal; change ideally ≤ 72 hrs; avoid BP/venipuncture on affected arms"
      ]
    },
    {
      "type": "viz-gauges",
      "title": "IV Cannula Gauge Color Chart"
    },
    {
      "type": "table",
      "title": "IV Cannula Gauges",
      "headers": ["Gauge", "Color", "Diameter", "Length", "Flow", "Uses"],
      "rows": [
        ["G-14", "Orange", "2.1 mm", "45 mm", "240 mL/min", "Trauma, rapid BT, surgery"],
        ["G-16", "Gray", "1.8 mm", "45 mm", "180 mL/min", "Rapid fluid/BT, trauma"],
        ["G-18", "Green", "1.3 mm", "32 mm", "90 mL/min", "Rapid fluid/BT (ideal), trauma"],
        ["G-20", "Pink", "1.1 mm", "32 mm", "60 mL/min", "Most infusions, routine BT"],
        ["G-22", "Blue", "0.9 mm", "25 mm", "36 mL/min", "Neonate/pedia/elderly; slow BT"],
        ["G-24", "Yellow", "0.7 mm", "19 mm", "20 mL/min", "Neonate/pedia/elderly; pedia BT; gluta"],
        ["G-26", "Purple", "0.6 mm", "19 mm", "13 mL/min", "Pedia/neonate (preterm)"]
      ]
    }
  ],
  "flashcards": [
    {"q": "Air embolism position?", "a": "Trendelenburg"},
    {"q": "D5W in the body is?", "a": "Physiologically hypotonic"},
    {"q": "Ideal adult BT gauge?", "a": "G-18 (green)"},
    {"q": "G-20 color?", "a": "Pink"},
    {"q": "LR contraindicated in?", "a": "Severe liver disease"},
    {"q": "Hypotonic contraindicated in?", "a": "↑ ICP, burns"}
  ]
})

save("07-sodium.json", {
  "id": "sodium",
  "title": "Sodium Imbalances",
  "subtitle": "Hyponatremia · Hypernatremia · SIADH",
  "objectives": [
    "State Na normal range and functions",
    "Classify hyponatremia types and manage safely",
    "Recognize hypernatremia causes, S/Sx, and treatment"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Sodium Overview",
      "body": "Normal: 135–145 mEq/L. Maintains ECF osmolality; attracts fluid and preserves ECF volume/distribution; transmits nerve and muscle impulses. Low Na → water into cells (swell). High Na → water out of cells (shrink). SIADH: serum Na can be < 100 mEq/L. ADH also called AVP. SIADH risk: older adults, AIDS, mechanical ventilation, SSRIs (e.g., Prozac)."
    },
    {
      "type": "cards",
      "title": "Hyponatremia (< 135 mEq/L)",
      "items": [
        {"term": "Definition", "def": "Loss of Na and/or water gain. Acute (fluid overload/surgical) or chronic (community). Exercise-associated: petite women. Cerebral changes common; acute has higher mortality."},
        {"term": "Hypovolemic", "def": "Both Na & water ↓ in ECF (Na loss greater). Causes: vomiting, diarrhea, sweating, burn, wound drainage, diuretics."},
        {"term": "Hypervolemic", "def": "Water gain > Na; edema. Causes: liver/heart failure, nephrotic syndrome, hypotonic IV excess, hyperaldosteronism."},
        {"term": "Isovolemic", "def": "Too much water; may not show FVE; total body Na stable. Causes: renal failure, hypothyroidism, glucocorticoid deficiency."}
      ]
    },
    {
      "type": "list",
      "title": "Hyponatremia S/Sx & Labs",
      "items": [
        "Poor turgor, dry mucosa, ↓ saliva, orthostatic hypotension, nausea, abdominal cramping",
        "Neuro: lethargy, confusion, seizure, twitching, ↑ ICP (cerebral edema)",
        "Labs: Na < 135; osmolality < 275; urine SG < 1.010; CBC may show Hct/protein changes"
      ]
    },
    {
      "type": "cards",
      "title": "Hyponatremia Management",
      "items": [
        {"term": "Key rule", "def": "Do not ↑ serum Na by more than 12 mEq/L in 24 hrs (neurologic damage)."},
        {"term": "Hypervolemic/Isovolemic", "def": "Fluid restriction; oral Na supplements if able."},
        {"term": "Severe", "def": "Small volumes of 3% or 5% saline — extremely dangerous if fast. 1 L 3% ≈ 513 mEq Na; 5% ≈ 855 mEq. 1 L PNSS ≈ 154 mEq."},
        {"term": "Drugs", "def": "Conivaptan IV (Vaprisol) — CI in seizure/delirium/coma. Tolvaptan (Samsca) — hypervolemic/euvolemic; not for home Rx (needs neuro monitoring)."},
        {"term": "Nursing", "def": "I&O, daily weight, restrict water, neuro checks, safety, seizure precautions, report ↓ sensorium."}
      ]
    },
    {
      "type": "cards",
      "title": "Hypernatremia (> 145 mEq/L)",
      "items": [
        {"term": "Definition", "def": "Excess Na or more water lost than Na. Can occur with FVD or FVE."},
        {"term": "Common causes", "def": "Fluid deprivation; hypertonic enteral feeds without water; watery diarrhea; DI. Less common: heatstroke, seawater drowning, dialysis machine malfunction."},
        {"term": "S/Sx", "def": "Thirst, low-grade fever, flushed skin, dry MM, oliguria, orthostatic hypotension, lethargy, weakness → seizure/coma."},
        {"term": "Labs", "def": "Na > 145; osmolality > 295–300; ↑ urine osmolality & SG (conserve water)."},
        {"term": "Management", "def": "Treat cause; gradual fluids over 48 hrs (hypotonic electrolyte or isotonic non-saline: LR/D5W/0.3% NaCl). D5W when water needed without Na. Diuretics (furosemide). Nursing: strict I&O, Na restriction, oral hygiene, safety, skin/MM care."}
      ]
    }
  ],
  "flashcards": [
    {"q": "Max Na correction / 24h?", "a": "≤ 12 mEq/L"},
    {"q": "Hyponatremia neuro risk?", "a": "Cerebral edema / seizures"},
    {"q": "3% NaCl Na content per L?", "a": "~513 mEq"},
    {"q": "Hypernatremia thirst?", "a": "Classic early sign"},
    {"q": "SIADH Na can fall below?", "a": "100 mEq/L"}
  ]
})

save("08-potassium.json", {
  "id": "potassium",
  "title": "Potassium Imbalances",
  "subtitle": "Hypokalemia · Hyperkalemia · ECG · Emergency Care",
  "objectives": [
    "State K normal values and cardiac urgency",
    "Identify causes, ECG changes, and management of hypo/hyperkalemia",
    "Apply safe IV potassium and emergency hyperkalemia protocols"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Potassium Overview",
      "body": "Normal often cited 3.5–5.0 (or 3.5–5.5) mEq/L. Major ICF cation. Correct imbalances immediately — high or low can lead to cardiac arrest. Aldosterone promotes K excretion. Associated with disease, ACEIs, NSAIDs. ↑ ECF K → adrenal aldosterone → kidney ↑ K excretion. Functions: smooth/skeletal muscle contractility; cellular electrical neutrality/osmolality; neuromuscular transmission; acid–base via H⁺ relationship."
    },
    {
      "type": "cards",
      "title": "Hypokalemia (< 3.5 mEq/L)",
      "items": [
        {"term": "Causes", "def": "Inadequate intake; severe GI losses; vomiting; laxatives/diuretics; ↓ bowel motility; thiazides; furosemide; corticosteroids; acid–base changes."},
        {"term": "S/Sx", "def": "Skeletal muscle weakness, leg cramps, paresthesia, ↓ bowel sounds (post-abd surgery), fatigue, anorexia, orthostatic hypotension."},
        {"term": "ECG", "def": "Inverted/flattened T wave, prominent U wave."},
        {"term": "Labs", "def": "Serum K < 3.5; 24-hr urine; ECG."},
        {"term": "Management", "def": "Treat cause; oral (Kalium Durule) or IV KCl in NS via pump — NEVER direct IV; 40–80 mEq/day typical; diet 50–100 mEq/day (fruits, veggies, legumes). Watch digitalis toxicity (N/V, irregular rhythm). Nursing: VS, I&O, RR, serum K."}
      ]
    },
    {
      "type": "cards",
      "title": "Hyperkalemia (> 5 mEq/L)",
      "items": [
        {"term": "Causes", "def": "Excess K intake; aged blood BT (esp. renal failure); fast IV K; renal insufficiency; hypoaldosteronism; Addison's; metabolic acidosis; pseudohyperkalemia (collection error)."},
        {"term": "S/Sx", "def": "Early: nausea, abd cramping, diarrhea. Muscle weakness → flaccid paralysis. Bradycardia, irregular pulse, ↓ CO, hypotension (esp. K ~7)."},
        {"term": "ECG", "def": "Narrow elevated/peaked T; shortened ST; then prolonged PR, loss of P waves; QRS widening."},
        {"term": "Management", "def": "Diet restriction (cranberry juice, ginger ale, jellybeans, butter). Mild: loop diuretics, Kayexalate (SPS) — watch HF. Severe: Ca gluconate IV slow (diluted; cardiac monitor); insulin + hypertonic dextrose (temporary); hemodialysis if renal failure. Nursing: apical pulse, I&O, VS."}
      ]
    },
    {
      "type": "viz-ecg",
      "title": "ECG Pattern Comparison (K / Ca / Mg)",
      "focus": "potassium"
    },
    {
      "type": "callout",
      "tone": "warn",
      "title": "Critical safety",
      "body": "Never give potassium as direct IV push. Always dilute and use infusion pump. Hyperkalemia emergencies need cardiac monitoring."
    }
  ],
  "flashcards": [
    {"q": "Hypokalemia classic ECG?", "a": "Flattened/inverted T + prominent U wave"},
    {"q": "Hyperkalemia classic ECG?", "a": "Peaked T waves; later wide QRS"},
    {"q": "IV K rule?", "a": "Never direct IV; use pump"},
    {"q": "Emergency membrane stabilizer in hyperK?", "a": "Calcium gluconate (slow IV)"},
    {"q": "Temporary shift K into cells?", "a": "Insulin + hypertonic dextrose"}
  ]
})

print("04-08 done")
