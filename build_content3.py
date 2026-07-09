# -*- coding: utf-8 -*-
"""Generate sections 09-13 JSON content."""
import json, os
BASE = os.path.join(os.path.dirname(__file__), "data")

def save(name, data):
    path = os.path.join(BASE, name)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("wrote", name)

save("09-calcium.json", {
  "id": "calcium",
  "title": "Calcium Imbalances",
  "subtitle": "Hypocalcemia · Hypercalcemia · PTH · Chvostek & Trousseau",
  "objectives": [
    "Describe Ca forms, regulation by PTH/calcitonin, and organ roles",
    "Recognize hypocalcemia signs including Chvostek/Trousseau",
    "Manage hypo/hypercalcemia safely (IV calcium, calcitonin, Fosamax)"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Calcium Overview",
      "body": "Lecture ranges: ~4.5–5.5 mEq/L (also serum tables 8.5–10). 99% in bones/teeth; 1% in serum/soft tissue. Sources: milk, green leafy veggies, legumes. Functions: coagulation; skeletal/heart muscle activation-relaxation-contraction; cellular permeability; nerve impulse transmission."
    },
    {
      "type": "cards",
      "title": "3 Forms of Calcium in Plasma",
      "items": [
        {"term": "45% protein-bound", "def": "Mostly albumin. More albumin = better fluid shifting; less albumin → edema."},
        {"term": "40% ionized", "def": "Physiologically active; clinically important for neuromuscular transmission."},
        {"term": "15% complexed", "def": "Bound to phosphate, citrate, carbonate. Absorption needs gastric acidity + Vit D (calcitriol). Excreted mainly feces then urine."}
      ]
    },
    {
      "type": "split",
      "title": "Hormonal Regulation",
      "columns": [
        {"heading": "↓ Ca (Hypocalcemia) → PTH", "points": ["Parathyroid releases PTH", "↑ reabsorption GIT & renal tubules", "Releases Ca from bones → plasma", "Organs: GIT, kidneys, bones"]},
        {"heading": "↑ Ca (Hypercalcemia) → Calcitonin", "points": ["Inhibits Ca reabsorption GIT/renal", "Returns Ca from plasma → bones/teeth", "Above ~5.5 mEq/L in lecture scale"]}
      ]
    },
    {
      "type": "cards",
      "title": "Hypocalcemia (< 4.5 mEq/L lecture)",
      "items": [
        {"term": "Causes", "def": "Inadequate intake; hypoPTH (radical neck/thyroid surgery — 1st 24h); malabsorption; Vit D deficiency; massive BT (citrate) — give Ca gluconate every 3–4 bags; chronic diarrhea; ARF diuretic phase (↑ PO₄ → ↓ Ca); burns; meds (Al antacids, aminoglycosides, caffeine, cisplatin, loops, PPIs)."},
        {"term": "Path", "def": "↓ ionized Ca → ↑ neuromuscular irritability → spasm. Positive Chvostek & Trousseau."},
        {"term": "Chvostek", "def": "Facial muscle contraction when tapping facial nerve in front of ear."},
        {"term": "Trousseau", "def": "Carpal spasm after BP cuff above systolic 2–5 min."},
        {"term": "Other S/Sx", "def": "Anxiety→seizures; paresthesia/cramps/tremors; diarrhea (chronic); hyperactive reflexes; fractures; brittle nails/dry hair; ↓ CO/arrhythmias; prolonged QT."},
        {"term": "Labs", "def": "↓ total & ionized Ca; low albumin; prolonged QT (vs shortened in hyperCa). Interpret with albumin & ABG."}
      ]
    },
    {
      "type": "cards",
      "title": "Hypocalcemia Management",
      "items": [
        {"term": "Medical", "def": "Diet; oral Ca carbonate or IV Ca chloride/gluconate; Vit D; antacids in CKD."},
        {"term": "Gluconate vs chloride", "def": "Chloride higher ionized Ca but very irritating/sloughing. Gluconate preferred. Too rapid IV → bradycardia → arrest. Dilute in D5W; slow bolus/infusion pump; cardiac monitor."},
        {"term": "Dosing tip", "def": "Oral ~1000–1500 mg/day adults in divided doses ≤ 500 mg each for absorption."},
        {"term": "Nursing", "def": "VS (bradycardia, hypotension); cardiac monitor; Chvostek/Trousseau; seizure precautions; teach: alcohol/caffeine inhibit absorption; smoking ↑ urinary Ca; avoid excess P-containing antacids/laxatives."}
      ]
    },
    {
      "type": "cards",
      "title": "Hypercalcemia (> 5.5 mEq/L lecture)",
      "items": [
        {"term": "Danger", "def": "Prolonged/severe most dangerous. Hypercalcemic crisis ~50% mortality untreated. Crisis: Ca ≥ 17 mg/dL (4.3 mmol/L). Emergency drug: calcitonin."},
        {"term": "Causes", "def": "Hyperparathyroidism (most common); metastatic malignancy; thiazides; ↑ Vit D / alkaline antacids; prolonged immobility."},
        {"term": "S/Sx", "def": "Muscle weakness; bradycardia; shortened QT; ↓ GI motility (anorexia N/V constipation); stones; thirst/polyuria; bone pain; lethargy→coma→arrest."},
        {"term": "Labs", "def": "↑ total & ionized Ca; double-antibody PTH (↑ primary hyperPTH; ↓ malignancy); X-rays; shortened QT."},
        {"term": "Medical", "def": "Treat cause; ECG; IV PNSS (dilutes Ca, ↑ urinary excretion); loop diuretics (furosemide); calcitonin IM/SC (IM preferred — poor SQ perfusion); bisphosphonates/Fosamax (↑ HOB, NPO 30 min after — esophageal irritation)."},
        {"term": "Nursing", "def": "VS/arrhythmias; mobilize; limit Vit D/Ca; fluids 2.8–3.8 L/day with Na; fiber for constipation."}
      ]
    },
    {"type": "viz-ecg", "title": "ECG: Hypo vs Hypercalcemia", "focus": "calcium"}
  ],
  "flashcards": [
    {"q": "Chvostek sign?", "a": "Facial twitch when tapping facial nerve"},
    {"q": "Trousseau sign?", "a": "Carpal spasm with BP cuff above systolic 2–5 min"},
    {"q": "IV calcium danger?", "a": "Too rapid → bradycardia → cardiac arrest"},
    {"q": "HyperCa crisis drug?", "a": "Calcitonin"},
    {"q": "Most common hyperCa cause?", "a": "Hyperparathyroidism"},
    {"q": "Ca after massive BT?", "a": "Calcium gluconate every 3–4 bags"}
  ]
})

save("10-mag-phos.json", {
  "id": "mag-phos",
  "title": "Magnesium & Phosphorus",
  "subtitle": "Hypo/Hyper Mg · Hypo/Hyper PO₄ · ECG Summary",
  "objectives": [
    "Compare Mg and Ca neuromuscular effects",
    "Manage MgSO₄ safely and recognize hypermagnesemia",
    "Explain Ca–PO₄ reciprocity and phosphate disorders"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Magnesium",
      "body": "Normal: 1.5–2.5 mEq/L (also 1.3–2.1). Functions: enzyme reactions (CHO/protein); vasodilation & cardiac irritability/contractility; neurotransmission & hormone-receptor binding; PTH production. ~1/3 serum Mg protein-bound. Excess Mg diminishes muscle excitability; deficit similar to hypocalcemia. Evaluate with albumin."
    },
    {
      "type": "cards",
      "title": "Hypomagnesemia (< 1.5 mEq/L)",
      "items": [
        {"term": "Causes", "def": "Poor intake/absorption; GI loss (lower GI ~14 mEq/L Mg vs upper 1–2 — diarrhea/fistula worse); urinary loss; alcohol withdrawal (check Mg day 2–3); TPN/tube feeds without Mg."},
        {"term": "S/Sx", "def": "Altered LOC, tetany, seizures; emotional lability, hallucinations; vomiting; tremors/hyperactive DTR; tachycardia; Chvostek/Trousseau."},
        {"term": "Labs/ECG", "def": "Low Mg (± albumin); low K & Ca; tall T, ST depression, prolonged QRS; arrhythmias; ↑ digoxin levels if on dig."},
        {"term": "Management", "def": "Diet (greens, nuts, legumes, seafood, whole grain, chocolate). IV/IM Mg after assessing renal function. MgSO₄ binds ionized Ca — slow drip/pump. Rapid bolus → heart block/asystole. Rate ≤ 150 mg/min or 67 mEq over 8 hrs. Keep Ca gluconate at bedside. Nursing: mental status, NM status, I&O q4h, dig toxicity watch."}
      ]
    },
    {
      "type": "cards",
      "title": "Hypermagnesemia (> 2.5 mEq/L)",
      "items": [
        {"term": "Causes", "def": "Impaired excretion (renal dysfunction — most common); excess intake (MgSO₄, Mg antacids/laxatives, ↓ GI motility meds); soft tissue injury/necrosis."},
        {"term": "S/Sx", "def": "CNS depression/drowsiness; muscle weakness; ↓ RR; hypotension; diaphoresis; cardiac arrest/coma."},
        {"term": "ECG", "def": "Prolonged PR, widened QRS, tall T."},
        {"term": "Management", "def": "Correct cause; IV Ca gluconate antagonizes Mg. Nursing: VS (hypotension, shallow RR), flushed skin, DTRs, mentation. Cool room if on MgSO₄."}
      ]
    },
    {
      "type": "table",
      "title": "ECG Changes Summary (Lecture)",
      "headers": ["Imbalance", "ECG Findings"],
      "rows": [
        ["Hypokalemia", "ST depression; flat/inverted T; U wave"],
        ["Hyperkalemia", "Flat P; prolonged PR; QRS widening; tall peaked T"],
        ["Hypocalcemia", "Prolonged ST; prolonged QT"],
        ["Hypercalcemia", "Shortened ST; widened T"],
        ["Hypomagnesemia", "Tall T; ST depression"],
        ["Hypermagnesemia", "Prolonged PR; QRS widening"]
      ]
    },
    {
      "type": "concept",
      "title": "Phosphorus",
      "body": "Normal ~1.2–3.0 mEq/L. ICF anion as phosphate. Excreted in urine. Functions: acid–base buffer; ATP for muscle/nerve/electrolyte transport; regulates 2,3-DPG (O₂ affinity in RBCs)."
    },
    {
      "type": "cards",
      "title": "Hypophosphatemia (< 1.2 mEq/L)",
      "items": [
        {"term": "Causes", "def": "Respiratory alkalosis (most common — hyperventilation); malabsorption; diuretics (thiazides, loops, acetazolamide)."},
        {"term": "S/Sx", "def": "Anemia/bruising; seizures/coma; constipation; muscle weakness (most common); hypoactive bowel sounds; malaise; rhabdomyolysis; osteomalacia/fracture."},
        {"term": "Labs", "def": "Low PO₄; ↑ CK if rhabdo; X-ray skeletal changes; ↓ Mg, ↑ Ca possible."},
        {"term": "Management", "def": "Treat cause; oral/IV supplements. Nursing: VS; muscle strength (hand grasp, speech); assist ADLs."}
      ]
    },
    {
      "type": "cards",
      "title": "Hyperphosphatemia (> 3 mEq/L)",
      "items": [
        {"term": "Causes", "def": "Renal failure; hypoPTH; respiratory acidosis; ↑ tissue breakdown."},
        {"term": "S/Sx", "def": "Few direct symptoms (tetany, tissue calcification); often from reciprocal ↓ Ca; skin issues."},
        {"term": "Labs", "def": "↑ PO₄; ↓ Ca (reciprocal)."},
        {"term": "Management", "def": "Treat cause; restrict dairy/beans/red meat/banana; phosphate binders (Ca acetate, Al hydroxide). Nursing: VS, I&O (notify if UO < 30 mL/hr), monitor Ca/PO₄, watch tetany."}
      ]
    },
    {"type": "viz-ecg", "title": "Full Electrolyte ECG Map", "focus": "all"}
  ],
  "flashcards": [
    {"q": "MgSO₄ too fast causes?", "a": "Heart block / asystole"},
    {"q": "Antagonist for hyperMg?", "a": "Calcium gluconate"},
    {"q": "Most common hypoPO₄ cause?", "a": "Respiratory alkalosis"},
    {"q": "Ca–PO₄ relationship?", "a": "Reciprocal (↑ one → ↓ other)"},
    {"q": "Lower GI Mg content?", "a": "~14 mEq/L (higher loss in diarrhea)"}
  ]
})

save("11-burns.json", {
  "id": "burns",
  "title": "Burns & Fluid Resuscitation",
  "subtitle": "Types · Depth · Rule of 9s · Parkland · Burn Phases",
  "objectives": [
    "Classify burn types, depth, and severity categories",
    "Apply Rule of 9s and Parkland/Brooke formulas",
    "Prioritize resuscitative-phase interventions"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "Burns Definition & Goals",
      "body": "Injury from heat, chemicals, radiation, or electric current causing local/systemic physiologic events. Often preventable (home cooking, appliances). Elderly at greater risk (comorbidities). Four major goals: (1) prevent infection (1st 24h — topical abx); (2) life-saving measures including fluid resuscitation for burn shock (intra→interstitial shift); (3) prevent disability/disfigurement with early specialized care/debridement; (4) rehabilitation via reconstructive surgery and programs."
    },
    {
      "type": "table",
      "title": "Types of Burn Injury",
      "headers": ["Type", "Agents", "Priority Treatment"],
      "rows": [
        ["Thermal", "Flame, steam, hot liquids/metals", "Stop-drop-roll; flush cool water; fire dept"],
        ["Chemical", "Acids, strong alkalis, organics", "Neutralize/dilute; remove clothing; poison control"],
        ["Electrical", "DC, AC, lightning", "Disconnect source; CPR if needed; move to safety; electrical expert"],
        ["Radiation", "Solar, X-rays, radioactive agents", "Shield skin; limit exposure; move away; radiation expert"]
      ]
    },
    {
      "type": "cards",
      "title": "Fire Extinguishers",
      "items": [
        {"term": "CO₂ (black)", "def": "Oil/petrol/gasoline/wood/paper/electricity/flammable liquid/metal; classes B,C,D,E,F"},
        {"term": "Foam (beige)", "def": "Class A solids; Class D metals"},
        {"term": "Wet chemicals (yellow)", "def": "Kitchen/wet chemical use"},
        {"term": "Water (red)", "def": "Class A — paper, wood, flammable solids"},
        {"term": "Powder (blue)", "def": "May harm breathing; open areas; electricity outside"}
      ]
    },
    {
      "type": "table",
      "title": "Burn Depth",
      "headers": ["Depth", "Appearance", "Sensation", "Healing"],
      "rows": [
        ["1st° — epidermis", "Dry, no blister; minimal edema; red", "Painful", "2–5 days; peeling; no scarring; may discolor"],
        ["2nd° — dermal/partial", "Blister, moist, pink (superficial)", "Painful", "5–21 days no graft (superficial); 21–35 deep"],
        ["3rd° — SQ/muscle/bone", "Dry leathery eschar; white/charred/black/dark red", "No pain", "No healing potential; excision & grafting"]
      ],
      "note": "1st/2nd° painful — need IV pain meds. 3rd° reaches muscle — no pain."
    },
    {
      "type": "cards",
      "title": "Categories of Burn Injury",
      "items": [
        {"term": "Mild", "def": "Partial <15% adult TBSA; full <2%. No eyes/ears/nose/hands/face/feet/perineum; no electrical/inhalation; adult <60; no preexisting disease/other injury."},
        {"term": "Moderate", "def": "Partial 15–25%; full 2–10% + minor criteria."},
        {"term": "Severe", "def": "Partial >25%; full >10%; burns with other injuries; or other high-risk criteria."}
      ]
    },
    {"type": "viz-rule9", "title": "Rule of Nines (Adult TBSA)"},
    {
      "type": "concept",
      "title": "Fluid Resuscitation",
      "body": "IV fluids to restore circulating volume during acute capillary permeability — prevent burn shock. Crystalloid isotonic (PNSS, LR) in first 24 hours. Foley for hourly UO to gauge effectiveness; monitor cardiac/respiratory status."
    },
    {
      "type": "cards",
      "title": "Formulas",
      "items": [
        {"term": "Parkland", "def": "4 mL × %TBSA × kg. Give 50% in first 8 hours from burn time, 50% over next 16 hours. Downside: may cause edema."},
        {"term": "Modified Brooke", "def": "2 mL × kg × %TBSA — same timing pattern, half the Parkland volume."}
      ]
    },
    {
      "type": "callout",
      "tone": "tip",
      "title": "Worked example (Parkland)",
      "body": "4 mL × 27% × 52 kg = 5616 mL total. Half = 2808. First 8h: 2808÷8 = 351 mL/hr. Next 16h: 2808÷16 = 176 mL/hr. Larger example: 63% TBSA, 82 kg → 20,664 mL; half 10,332; 8h rate 1,292 mL/hr; 16h rate 646 mL/hr."
    },
    {
      "type": "table",
      "title": "Stages of Burn Care",
      "headers": ["Phase", "Duration / Focus", "Priorities"],
      "rows": [
        ["Emergent / Resuscitative", "Onset to ~48–72h (fluid shift period)", "Airway, breathing, circulation; fluid resuscitation; prevent shock/infection; wound care start"],
        ["Acute", "Diuresis begins until wounds nearly healed", "Infection control, wound care, nutrition, pain, PT"],
        ["Rehabilitative", "Overlaps acute → months/years", "Function, cosmetics, psychosocial, reconstructive surgery"]
      ],
      "note": "Lecture details additional resuscitative interventions (antimicrobials, monitoring) — review full notes for topical agents and supportive care."
    }
  ],
  "flashcards": [
    {"q": "Parkland formula?", "a": "4 mL × %TBSA × kg"},
    {"q": "Parkland timing?", "a": "50% in 8h, 50% in next 16h (from burn time)"},
    {"q": "3rd degree sensation?", "a": "No pain (nerve destruction)"},
    {"q": "Burn shock shift?", "a": "Intravascular → interstitial"},
    {"q": "Adult head Rule of 9s?", "a": "9% total (4.5% anterior + 4.5% posterior)"}
  ]
})

save("12-acid-base.json", {
  "id": "acid-base",
  "title": "Acid–Base Balance",
  "subtitle": "Buffers · 4 Imbalances · ABG Steps · Compensation",
  "objectives": [
    "Explain chemical, respiratory, and renal buffers and timing",
    "Differentiate the four acid–base imbalances",
    "Interpret ABGs including compensation and hypoxemia"
  ],
  "blocks": [
    {
      "type": "concept",
      "title": "pH & Definitions",
      "body": "Normal pH 7.35–7.45 (mean 7.4). Slightly alkaline 7.41–7.45; slightly acidic 7.35–7.39. Plasma pH indicates H⁺; inversely proportional to [H⁺]. Acids = H⁺ donors; bases = H⁺ acceptors. pCO₂ = partial pressure of CO₂; HCO₃⁻ = bicarbonate (metabolic byproduct). Homeostasis via chemical, kidney, and lung buffers."
    },
    {
      "type": "cards",
      "title": "Buffer Systems & Timing",
      "items": [
        {"term": "Chemical buffers", "def": "Seconds. Bind H⁺ to minimize pH change. Carbonic–bicarbonate (major ECF; 20 HCO₃ : 1 carbonic acid); phosphates (ICF); proteins (ECF & ICF)."},
        {"term": "Respiratory", "def": "Minutes; good by ~2h; complete ~12–14h. Eliminates/retains CO₂. ↑ RR/depth blows off CO₂; ↓ RR retains CO₂. COPD: chronic high CO₂ — O₂ usually 2 L/min (don't erase hypoxic drive)."},
        {"term": "Renal", "def": "Hours; complete 5–7 days. Regenerate/reabsorb HCO₃. Acidosis: excrete H⁺, reabsorb HCO₃. Alkalosis: retain H⁺, excrete HCO₃. NaHCO₃ for kidney failure/ESRD."}
      ]
    },
    {
      "type": "split",
      "title": "Volatile vs Nonvolatile",
      "columns": [
        {"heading": "Volatile", "points": ["Eliminated as gas", "e.g., carbonic acid / CO₂"]},
        {"heading": "Nonvolatile", "points": ["Excreted in urine", "Lactic, HCl, phosphoric, sulfuric acids"]}
      ]
    },
    {"type": "viz-abg", "title": "ABG Quick Map"},
    {
      "type": "cards",
      "title": "Respiratory Acidosis (Carbonic Acid Excess)",
      "items": [
        {"term": "ABG", "def": "pH ≤ 7.35; PaCO₂ > 45; HCO₃ normal or ↑ if compensating."},
        {"term": "Causes", "def": "Pulmonary edema, pneumonia, COPD, aspiration, pneumothorax, obesity hypoventilation; respiratory center depression (narcotics, head injury); inadequate mechanical ventilation (hypercapnia)."},
        {"term": "S/Sx", "def": "Hypercapnia: ↑ PR/RR/BP, confusion, fullness of head, ↓ LOC; headache (pCO₂ > 60 — cerebral vasodilation); warm flushed skin; hyperkalemia shift; fine flapping tremors; ↓ reflexes; rapid shallow respirations."},
        {"term": "Management", "def": "ABG, CXR, electrolytes; bronchodilators; O₂; treat hyperK. Nursing: patent airway, VS, neuro, I&O, ABG trends, C&DB."}
      ]
    },
    {
      "type": "cards",
      "title": "Metabolic Acidosis (Base Bicarb Deficit)",
      "items": [
        {"term": "ABG", "def": "pH < 7.35; HCO₃ < 22; PaCO₂ normal or ↓ compensating."},
        {"term": "Causes", "def": "DKA; renal insufficiency; severe diarrhea ('ass' = acidosis). Prolonged vomiting more often alkalosis."},
        {"term": "S/Sx", "def": "Weakness, malaise, anorexia N/V abd pain, ↓ LOC; Kussmaul respirations (first clue); ↓ CO/BP if pH < 7; warm dry skin; ↓ tone/reflexes."},
        {"term": "Management", "def": "ABG; K (often hyperK); rapid insulin for DKA; IV NaHCO₃ if bicarb loss; fluids; treat hypoCa in chronic; dialysis. Nursing: VS, neuro, cardiac output, FVD risk."}
      ]
    },
    {
      "type": "cards",
      "title": "Respiratory Alkalosis",
      "items": [
        {"term": "Pattern", "def": "↑ pH, ↓ PaCO₂ (hyperventilation blowing off CO₂)."},
        {"term": "Management themes", "def": "Treat cause; allay anxiety; O₂ if hypoxemia; sedatives/anxiolytics carefully; calm environment; monitor VS/ABG/ECG."}
      ]
    },
    {
      "type": "cards",
      "title": "Metabolic Alkalosis",
      "items": [
        {"term": "Causes (lecture)", "def": "Diuretics; NaHCO₃ ingestion; aldosterone excess; prolonged steroids; prolonged gastric suctioning/vomiting; massive whole-blood transfusion."},
        {"term": "Management themes", "def": "Eliminate cause; antiemetics (dexamethasone, metoclopramide); acetazolamide (Diamox) ↑ renal excretion; monitor VS/LOC/I&O; O₂ for hypoxemia."}
      ]
    },
    {
      "type": "table",
      "title": "ABG Practice Interpretations (Lecture)",
      "headers": ["pH", "CO₂", "HCO₃", "PO₂", "Interpretation"],
      "rows": [
        ["7.26", "53", "24", "50", "Uncompensated respiratory acidosis + moderate hypoxemia"],
        ["7.52", "29", "23", "100", "Uncompensated respiratory alkalosis; no hypoxemia"],
        ["7.18", "44", "20", "92", "Uncompensated metabolic acidosis; no hypoxemia"],
        ["7.48", "33", "21", "100", "Partially compensated respiratory alkalosis"],
        ["7.41", "47", "28", "79", "Fully compensated respiratory acidosis (or fully compensated metabolic alkalosis) + mild hypoxemia"]
      ]
    },
    {
      "type": "callout",
      "tone": "tip",
      "title": "COPD case tip",
      "body": "69 y/o COPD + acute infection: antibiotics, O₂ 2 L/min, bronchodilator, deep breathing, CPT for secretions — avoid excess O₂ that removes drive to breathe."
    },
    {
      "type": "numbered",
      "title": "Steps to ABG Analysis",
      "items": [
        "Look at pH — acid (<7.35) or alkaline (>7.45) or normal",
        "Look at PaCO₂ — respiratory component (opposite direction to pH in respiratory disorders)",
        "Look at HCO₃ — metabolic component (same direction as pH in metabolic disorders)",
        "Determine which matches the pH (primary disorder)",
        "Check if the other is moving to compensate",
        "Assess PaO₂ / hypoxemia severity",
        "Match with clinical picture"
      ]
    }
  ],
  "flashcards": [
    {"q": "Normal pH / PaCO₂ / HCO₃?", "a": "7.35–7.45; 35–45 mmHg; 22–26 mEq/L"},
    {"q": "Fastest buffer?", "a": "Chemical (seconds)"},
    {"q": "Kussmaul = clue for?", "a": "Metabolic acidosis"},
    {"q": "Diarrhea tends toward?", "a": "Metabolic acidosis"},
    {"q": "Vomiting/NG suction tends toward?", "a": "Metabolic alkalosis"},
    {"q": "COPD O₂ starting tip?", "a": "~2 L/min"}
  ]
})

save("13-renal.json", {
  "id": "renal",
  "title": "Renal & Urinary Disorders",
  "subtitle": "Diagnostics · UTI · Stones · Neurogenic Bladder",
  "objectives": [
    "Perform/interpret renal excretory studies and nursing responsibilities",
    "Differentiate urethritis, cystitis, pyelonephritis care",
    "Manage renal calculi (acute → prevention) and neurogenic bladder types"
  ],
  "blocks": [
    {
      "type": "cards",
      "title": "Renal Excretory Studies",
      "items": [
        {"term": "Urinalysis", "def": "Color, pH, SG, glucose, protein, ketones, hematuria; UTI screen. Cleanse perineum front→back; males retract foreskin; analyze within 1 hour. 24-hr: discard first void, collect all subsequent."},
        {"term": "Catheter sample", "def": "Kink tubing 2/3 for 30 min; 10–20 mL syringe + 25G 5/8; disinfect; insert bevel 15°; aspirate; release kink."},
        {"term": "KUB X-ray", "def": "Size/number of kidneys; tumors/malformations; no special prep."},
        {"term": "IVP", "def": "Radiopaque dye visualization. Nursing: iodine sensitivity, enema, NPO 8h, push fluids after."},
        {"term": "Ultrasound KUB", "def": "Supine; NPO usually not required; bring 1–2 L water; cleanse gel after."},
        {"term": "Cystoscopy", "def": "Visualize bladder; can remove tumors/stones. Consent, sedative, NPO (general) or light breakfast (local), lithotomy. Post: analgesic/sitz, I&O/temp; hematuria 24–48h expected; force fluids."},
        {"term": "Renal biopsy", "def": "Open vs closed aspiration. Consent, NPO after midnight, Hgb/coags; prone + pillow under abdomen; pressure 20 min. Post: flat bedrest 24h; watch hemorrhage; avoid strain; fluids; hematuria should cease ~24h."},
        {"term": "BUN/Creatinine/Hgb", "def": "NPO not required; avoid red meat day before creatinine."}
      ]
    },
    {
      "type": "table",
      "title": "Key Renal Terms",
      "headers": ["Term", "Meaning"],
      "rows": [
        ["Aldosterone", "Adrenal cortex hormone → kidney reabsorbs Na"],
        ["ADH / Vasopressin", "Posterior pituitary → kidney reabsorbs water"],
        ["Anuria", "< 50 mL urine / 24h"],
        ["Oliguria", "< 0.5 mL/kg/hr"],
        ["Dysuria", "Painful/difficult urination"],
        ["GFR", "Plasma filtered through glomeruli per unit time"],
        ["Nephron", "Structural/functional unit of kidney"],
        ["Specific gravity", "Degree of urine concentration"]
      ]
    },
    {
      "type": "table",
      "title": "Urine Color & Possible Causes",
      "headers": ["Color", "Possible Causes"],
      "rows": [
        ["Colorless–pale yellow", "Diuretics, alcohol, DI, glycosuria, excess fluids, kidney disease"],
        ["Yellow–milky white", "Pyuria, infection, vaginal cream"],
        ["Bright yellow", "Multivitamins"],
        ["Pink–red", "Blood/Hb, menses, surgery, beets/blackberries, phenytoin/rifampin/etc."],
        ["Blue–blue green", "Dyes, methylene blue, Pseudomonas, amitriptyline/triamterene"],
        ["Orange–amber", "Dehydration, fever, bile/bilirubin/carotene, phenazopyridine, nitrofurantoin"],
        ["Brown–black", "Old RBCs, urobilinogen, bilirubin, melanin, concentrated urine, metronidazole/iron/etc."]
      ]
    },
    {
      "type": "cards",
      "title": "Infectious Disorders",
      "items": [
        {"term": "Urethritis", "def": "Urethral inflammation. Causes: E. coli, chlamydia, trichomonas, HSV, gonorrhea; trauma (cystoscopy/rigid catheter); chemicals (deodorants, spermicides, bubble baths). S/Sx: dysuria, frequency, urgency, spasms, discharge. Tx: antimicrobials. Nursing: sitz; wipe front→back; void before/after sex; no bubble baths/sprays; clean under foreskin; void after swimming."},
        {"term": "Cystitis", "def": "Bladder infection. Medical tx per protocol; nursing: complete antibiotics, fluids, hygiene, symptom relief."},
        {"term": "Pyelonephritis", "def": "Kidney infection — systemic S/Sx possible. Fluids ≥ 8 glasses/day; complete abx; limit activity; protein/salt restriction if ordered."}
      ]
    },
    {
      "type": "table",
      "title": "Selected Urinary Medications",
      "headers": ["Class", "Examples", "Use"],
      "rows": [
        ["Fluoroquinolone", "Levofloxacin", "Uncomplicated UTI; pyelo"],
        ["Penicillin", "Ampicillin, Amoxicillin", "UTI (E. coli resistance limits alone use); pyelo"],
        ["TMP-SMX", "Co-trimoxazole (Bactrim/Septra)", "UTI; pyelo"],
        ["Urinary analgesic", "Phenazopyridine (Pyridium)", "Burning/pain relief (may orange urine)"]
      ]
    },
    {
      "type": "list",
      "title": "Strategies Promoting Continence",
      "items": [
        "Timed voiding / habit training",
        "Pelvic floor exercises as appropriate",
        "Adequate but timed fluid intake; reduce bladder irritants",
        "Easy toilet access; treat constipation/UTI"
      ]
    },
    {
      "type": "cards",
      "title": "Renal Calculi",
      "items": [
        {"term": "Composition", "def": "Often Ca phosphate/oxalate; uric acid if high uric acid; struvite (Mg ammonium phosphate). Inhibitors: citrate, Mg, nephrocalcin, etc."},
        {"term": "Risk factors", "def": "Concentrated urine; excess Vit D, animal protein, oxalates, Na, sucrose, Vit C, Ca antacids; family Hx; immobility/stasis; altered urine pH; lack of inhibitors."},
        {"term": "S/Sx", "def": "Pain, N/V, hematuria, UTI signs."},
        {"term": "Dx", "def": "UA, C/S, IVP, ultrasound, CT."}
      ]
    },
    {
      "type": "numbered",
      "title": "Phases of Stone Management",
      "items": [
        "Acute: narcotics, antispasmodics (Buscopan, etc.), antiemetics, warm bath; Pyridium for spasms",
        "Elimination: <4 mm ~80% pass (~31 days avg); 4–6 mm often need Rx (~60% pass); ≥8 mm ~20% pass spontaneously. ESWL if <2 cm. Strain urine with gauze.",
        "Long-term prevention: OFI 3–4 L/day, diet, meds"
      ]
    },
    {
      "type": "list",
      "title": "Stone Meds & Procedures",
      "items": [
        "K citrate — binds Ca, prevents acidic urine crystals",
        "Thiazides — ↑ urinary Ca excretion",
        "Allopurinol / Febuxostat — uric acid stones",
        "Alpha blockers (tamsulosin) — relax ureter",
        "NaHCO₃, analgesics",
        "Nephrolithotomy, ureterolithotomy, stent, ESWL, cystoscopy, PCNL",
        "ESWL complications: colic, incomplete fragments, ureteral block; bruising/hematoma, urosepsis"
      ]
    },
    {
      "type": "table",
      "title": "Dietary Management by Stone Type",
      "headers": ["Approach", "Guidance"],
      "rows": [
        ["Acid ash (acidify)", "Ca stones: cranberry/prune, meat, egg, poultry, fish, grapes, whole grains; limit milk/dairy"],
        ["Alkaline ash / oxalate", "Milk, veggies, fruits (except prunes/cranberry/plums); avoid tea, chocolate, rhubarb, spinach"],
        ["Uric acid", "Reduce purines: liver, brain, kidney, venison, shellfish, meat soups, gravies, legumes"]
      ]
    },
    {
      "type": "split",
      "title": "Neurogenic Bladder",
      "columns": [
        {
          "heading": "Spastic",
          "points": [
            "Sensory/voluntary control disrupted",
            "Frequent spontaneous detrusor contraction / involuntary emptying",
            "CNS disruption above sacral cord",
            "Causes: SCI (most common), stroke, MS, CNS lesions"
          ]
        },
        {
          "heading": "Flaccid",
          "points": [
            "Damage at sacral reflex arc / cauda equina / sacral roots",
            "Overdistention, ineffective contraction",
            "Causes: spinal shock 6–12 wks, myelomeningocele, diabetic neuropathy, MS, alcoholism, prolonged overdistention"
          ]
        }
      ]
    },
    {
      "type": "list",
      "title": "Neurogenic Bladder S/Sx & Diagnostics",
      "items": [
        "Overactive bladder, frequency, stress/urge incontinence, retention, underactive bladder",
        "UA/C&S; BUN/creatinine (avoid meat); postvoid scan: PVR >50 ineffective, <50 adequate, >200 inadequate (kids >20 abnormal; elderly 50–100 may be normal)",
        "Cystometrography: filling/detrusor function (~10 cm H₂O for 50–400 mL)",
        "Cystoscopy for lesions",
        "Medical management per cause: catheterization regimens, meds, surgery as indicated"
      ]
    }
  ],
  "flashcards": [
    {"q": "24-hr urine first void?", "a": "Discard it"},
    {"q": "Anuria definition?", "a": "< 50 mL / 24h"},
    {"q": "Stone <4 mm pass rate?", "a": "~80%"},
    {"q": "ESWL size limit (lecture)?", "a": "Generally < 2 cm"},
    {"q": "Spastic vs flaccid level?", "a": "Spastic: above sacral; Flaccid: sacral reflex arc"},
    {"q": "Pyridium effect on urine?", "a": "Orange color; analgesic for UTI pain"}
  ]
})

print("09-13 done")
