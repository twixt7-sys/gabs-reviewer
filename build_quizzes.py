# -*- coding: utf-8 -*-
"""Generate comprehensive quiz bank."""
import json, os
BASE = os.path.join(os.path.dirname(__file__), "data")

quizzes = {
  "meta": {
    "title": "NCM 212 Fluids & Electrolytes Quiz Bank",
    "modes": ["section", "general", "rapid"],
    "passScore": 75
  },
  "bySection": {
    "foundations": [
      {"q": "Total body water in an average adult is approximately:", "choices": ["40%", "50%", "60%", "80%"], "answer": 2, "explain": "TBW ≈ 60% of body weight in an average adult."},
      {"q": "Which age group has the HIGHEST percentage of body water?", "choices": ["Elderly", "Adult", "Infant", "Obese adult"], "answer": 2, "explain": "Infants: 70–80% TBW."},
      {"q": "The hydrophilic head of a phospholipid:", "choices": ["Points inside the bilayer", "Faces the outside and loves water", "Is hydrophobic", "Excludes water"], "answer": 1, "explain": "Hydrophilic head faces outward; hydrophobic tails face inward."},
      {"q": "Average adult 24-hour fluid intake/output is about:", "choices": ["1000 mL", "1500 mL", "2500 mL", "4000 mL"], "answer": 2, "explain": "Approximately 2500 mL in and 2500 mL out."},
      {"q": "A practical fluid requirement estimate is:", "choices": ["10 mL/kg", "20 mL/kg", "30 mL/kg", "50 mL/kg"], "answer": 2, "explain": "30 mL/kg based on ideal body weight."},
      {"q": "Insensible water loss occurs through:", "choices": ["Urine only", "Skin, lungs, and feces", "IV lines", "Only the GI tract"], "answer": 1, "explain": "Not easily measured losses via skin, lungs, feces."},
      {"q": "The most sensitive route of fluid loss is the:", "choices": ["Skin", "Lungs", "Kidneys", "GI tract"], "answer": 2, "explain": "Kidneys are the most sensitive regulators/routes."},
      {"q": "Adult females generally have _____ TBW than males because of _____:", "choices": ["Higher; more muscle", "Lower; greater fat:lean ratio", "Equal; same composition", "Higher; less fat"], "answer": 1, "explain": "More fat relative to lean mass → lower % water."}
    ],
    "electrolytes": [
      {"q": "The most abundant ECF cation is:", "choices": ["K⁺", "Na⁺", "Ca⁺⁺", "Mg⁺⁺"], "answer": 1, "explain": "Sodium is the major ECF cation."},
      {"q": "The most abundant ICF cation is:", "choices": ["Na⁺", "Ca⁺⁺", "K⁺", "Cl⁻"], "answer": 2, "explain": "Potassium dominates ICF."},
      {"q": "Normal serum sodium is:", "choices": ["98–106", "135–145", "3.5–5.0", "22–26"], "answer": 1, "explain": "Na⁺ 135–145 mEq/L."},
      {"q": "Normal serum potassium is:", "choices": ["1.3–2.1", "8.5–10", "3.5–5.0", "135–145"], "answer": 2, "explain": "K⁺ 3.5–5.0 mEq/L."},
      {"q": "Normal serum osmolality is approximately:", "choices": ["135–145", "275–295 mOsm/kg", "7.35–7.45", "22–26"], "answer": 1, "explain": "275–295 mOsm/kg."},
      {"q": "ICF accounts for about _____ of body weight:", "choices": ["5%", "15%", "20%", "40%"], "answer": 3, "explain": "ICF ~40%; ECF ~20%."},
      {"q": "Most abundant ICF anion:", "choices": ["Cl⁻", "HCO₃⁻", "Phosphate", "Sulfate"], "answer": 2, "explain": "Phosphate/HPO₄²⁻ is most abundant in ICF."},
      {"q": "Electrolytes are measured in:", "choices": ["mg only", "mEq/L", "mmHg", "g/dL only"], "answer": 1, "explain": "Milliequivalents per liter."}
    ],
    "transport": [
      {"q": "The Na⁺/K⁺ pump moves:", "choices": ["2 Na out, 3 K in", "3 Na out, 2 K in", "3 Na in, 2 K out", "Equal Na and K"], "answer": 1, "explain": "3 sodium out, 2 potassium in per ATP."},
      {"q": "Cellular drinking is:", "choices": ["Phagocytosis", "Pinocytosis", "Exocytosis", "Osmosis"], "answer": 1, "explain": "Pinocytosis = cellular drinking."},
      {"q": "Osmosis is movement of _____ from _____ solute to _____ solute:", "choices": ["Solute; high; low", "Water; low; high", "Water; high; low", "Na; ICF; ECF"], "answer": 1, "explain": "Water moves toward higher solute concentration."},
      {"q": "Passive transport requires ATP:", "choices": ["True", "False", "Only for osmosis", "Only for diffusion"], "answer": 1, "explain": "Passive = no energy required."},
      {"q": "Serum osmolality can be estimated by:", "choices": ["Halving Na", "Doubling serum Na", "Adding K + Cl", "Ignoring glucose"], "answer": 1, "explain": "≈ 2 × serum sodium."},
      {"q": "Exocytosis moves materials:", "choices": ["Into the cell", "Out of the cell", "Only via ATP-free diffusion", "Only in kidneys"], "answer": 1, "explain": "Exocytosis = out; endocytosis = in."}
    ],
    "regulation": [
      {"q": "Thirst is stimulated by the:", "choices": ["Adrenal cortex", "Hypothalamus", "Heart atria", "Lungs"], "answer": 1, "explain": "Hypothalamus."},
      {"q": "ACE converts angiotensin I to II primarily in the:", "choices": ["Liver", "Kidney", "Lungs", "Brain"], "answer": 2, "explain": "Pulmonary ACE."},
      {"q": "ANP is released in response to:", "choices": ["FVD", "Fluid overload", "Hypokalemia only", "Hypocalcemia"], "answer": 1, "explain": "Atrial stretch from overload."},
      {"q": "Oliguria threshold often cited in lecture:", "choices": ["< 10 mL/hr", "< 30 mL/hr", "< 100 mL/hr", "< 500 mL/day only"], "answer": 1, "explain": "< 30 mL/hr."},
      {"q": "Burn shock in first 24 hours shifts fluid:", "choices": ["Interstitial → plasma", "Intravascular → interstitial", "ICF → ECF only", "No shift"], "answer": 1, "explain": "Capillary leak → hypovolemia."},
      {"q": "Pitting edema returns to position:", "choices": ["Immediately", "Slowly (about 2–3 seconds)", "Never", "Only with diuretics"], "answer": 1, "explain": "Slow return distinguishes pitting."}
    ],
    "imbalances": [
      {"q": "Most common FVD type:", "choices": ["Hyperosmolar", "Hypoosmolar", "Isoosmolar", "Iatrogenic only"], "answer": 2, "explain": "Equal Na and water loss."},
      {"q": "Hyperosmolar FVD serum osmolality is:", "choices": ["< 275", "275–295", "> 295", "Exactly 300 always"], "answer": 2, "explain": "More concentrated than normal."},
      {"q": "Severe FVD weight loss:", "choices": ["2–5%", "6–9%", "> 10%", "1%"], "answer": 2, "explain": "> 10% = severe."},
      {"q": "For hypertonic FVD, give:", "choices": ["Hypertonic IV", "Hypotonic IV", "Colloid only", "No fluids"], "answer": 1, "explain": "Match opposite tonicity for hyperosmolar deficit."},
      {"q": "Water intoxication is:", "choices": ["ECF overload only", "ICF overload", "Isoosmolar FVD", "Hypernatremia"], "answer": 1, "explain": "ICF overload / water intoxication."},
      {"q": "In FVE, hematocrit typically:", "choices": ["Increases", "Decreases (hemodilution)", "Unchanged always", "Is irrelevant"], "answer": 1, "explain": "Plasma dilution lowers Hct/Hgb."},
      {"q": "Elevated CVP suggests:", "choices": ["Hemorrhage", "Overhydration / HF", "Dehydration", "Negative pressure breathing"], "answer": 1, "explain": "High venous return / congestion."}
    ],
    "iv-therapy": [
      {"q": "Air embolism emergency position:", "choices": ["High Fowler's", "Trendelenburg", "Prone", "Lithotomy"], "answer": 1, "explain": "Trendelenburg for air embolism."},
      {"q": "D5W in the bloodstream behaves as:", "choices": ["Hypertonic", "Isotonic forever", "Physiologically hypotonic", "Colloid"], "answer": 2, "explain": "Isotonic in bag; hypotonic physiologically."},
      {"q": "Ideal adult blood transfusion gauge:", "choices": ["G-24 yellow", "G-22 blue", "G-18 green", "G-26 purple"], "answer": 2, "explain": "G-18 ideal for rapid BT."},
      {"q": "G-20 cannula color:", "choices": ["Orange", "Gray", "Pink", "Blue"], "answer": 2, "explain": "Pink = 20G."},
      {"q": "Lactated Ringer's is contraindicated in:", "choices": ["Neurosurgery always", "Severe liver disease", "All trauma", "Hypovolemia"], "answer": 1, "explain": "Cannot metabolize lactate → acidosis risk."},
      {"q": "Hypotonic fluids are avoided in:", "choices": ["Dehydration only", "Increased ICP / burns", "NPO patients", "Pediatrics always"], "answer": 1, "explain": "Risk of cerebral edema and third-spacing."},
      {"q": "Phlebitis management starts with:", "choices": ["Speed up infusion", "Discontinue catheter", "Ignore if warm", "Give K push"], "answer": 1, "explain": "Stop the IV; cold then warm compress."}
    ],
    "sodium": [
      {"q": "Hyponatremia is Na below:", "choices": ["145", "135", "125 only", "150"], "answer": 1, "explain": "< 135 mEq/L."},
      {"q": "Maximum Na rise in 24 hours should not exceed:", "choices": ["5 mEq/L", "12 mEq/L", "20 mEq/L", "50 mEq/L"], "answer": 1, "explain": "Avoid osmotic demyelination / neuro damage."},
      {"q": "1 L of 3% NaCl contains about:", "choices": ["154 mEq Na", "513 mEq Na", "855 mEq Na", "50 mEq Na"], "answer": 1, "explain": "3% ≈ 513; 5% ≈ 855; NS ≈ 154."},
      {"q": "Classic early sign of hypernatremia:", "choices": ["Diarrhea", "Thirst", "Bradycardia only", "Peaked T waves"], "answer": 1, "explain": "Thirst is classic."},
      {"q": "SIADH tends to cause:", "choices": ["Hypernatremia", "Hyponatremia", "Hyperkalemia only", "Hypercalcemia"], "answer": 1, "explain": "Water retention dilutes Na."}
    ],
    "potassium": [
      {"q": "Hypokalemia ECG hallmark:", "choices": ["Peaked T", "Prominent U wave / flat T", "Short QT only", "No changes"], "answer": 1, "explain": "Flat/inverted T + U wave."},
      {"q": "Hyperkalemia ECG hallmark:", "choices": ["U waves", "Peaked T waves", "Short QT only", "Delta waves"], "answer": 1, "explain": "Tall peaked T; later wide QRS."},
      {"q": "IV potassium must:", "choices": ["Be given as IV push", "Never be given direct IV; use pump", "Always be IM", "Be mixed in D5W only as push"], "answer": 1, "explain": "Never direct IV."},
      {"q": "Emergency stabilizer for severe hyperK:", "choices": ["Oral bananas", "Calcium gluconate slow IV", "NS bolus only", "Acetazolamide"], "answer": 1, "explain": "Protects cardiac membrane."},
      {"q": "Insulin + dextrose in hyperK works by:", "choices": ["Excreting K in stool", "Shifting K into cells temporarily", "Destroying K", "Blocking aldosterone"], "answer": 1, "explain": "Temporary intracellular shift."}
    ],
    "calcium": [
      {"q": "Positive Chvostek suggests:", "choices": ["Hypercalcemia", "Hypocalcemia", "Hypernatremia", "Hypokalemia only"], "answer": 1, "explain": "Neuromuscular irritability of low Ca."},
      {"q": "Trousseau sign is elicited by:", "choices": ["Tapping the cheek", "Inflating BP cuff above systolic 2–5 min", "Asking patient to smile", "Percussing the knee"], "answer": 1, "explain": "Carpal spasm with cuff."},
      {"q": "Too-rapid IV calcium can cause:", "choices": ["Only diarrhea", "Bradycardia → cardiac arrest", "Hypernatremia", "No risk"], "answer": 1, "explain": "Must dilute and give slowly with monitor."},
      {"q": "Most common cause of hypercalcemia:", "choices": ["Hypoparathyroidism", "Hyperparathyroidism", "Vitamin C excess only", "Hyponatremia"], "answer": 1, "explain": "HyperPTH most common."},
      {"q": "Emergency drug for hypercalcemic crisis:", "choices": ["Kayexalate", "Calcitonin", "3% saline push", "Magnesium push"], "answer": 1, "explain": "Calcitonin."},
      {"q": "After massive blood transfusion, give:", "choices": ["K push", "Calcium gluconate every 3–4 bags", "No electrolytes", "Phosphate binders only"], "answer": 1, "explain": "Citrate binds calcium."}
    ],
    "mag-phos": [
      {"q": "Rapid MgSO₄ bolus may cause:", "choices": ["Only diarrhea", "Heart block / asystole", "Hypernatremia", "Nothing"], "answer": 1, "explain": "Cardiac conduction block risk."},
      {"q": "Antagonist for hypermagnesemia:", "choices": ["Insulin", "Calcium gluconate", "Kayexalate", "3% saline"], "answer": 1, "explain": "Ca antagonizes Mg effects."},
      {"q": "Most common cause of hypophosphatemia:", "choices": ["Renal failure", "Respiratory alkalosis", "Hypoparathyroidism", "Milk-alkali"], "answer": 1, "explain": "Hyperventilation / resp alkalosis."},
      {"q": "Calcium and phosphorus are typically:", "choices": ["Directly proportional", "Reciprocal", "Unrelated", "Identical"], "answer": 1, "explain": "↑ one often ↓ the other."},
      {"q": "Hypermagnesemia most often from:", "choices": ["Diarrhea", "Renal dysfunction", "Alcohol withdrawal", "Refeeding only"], "answer": 1, "explain": "Impaired excretion."}
    ],
    "burns": [
      {"q": "Parkland formula is:", "choices": ["2 mL × % × kg", "4 mL × %TBSA × kg", "10 mL × % × kg", "1 mL × % × kg"], "answer": 1, "explain": "4 mL × %TBSA × body weight kg."},
      {"q": "Parkland fluid timing:", "choices": ["All in 24h evenly", "50% in first 8h, 50% next 16h", "100% in first 8h", "Only oral"], "answer": 1, "explain": "From time of burn."},
      {"q": "Third-degree burns are typically:", "choices": ["Very painful", "Painless (nerve destruction)", "Itchy only", "Always <1% TBSA"], "answer": 1, "explain": "Nerves destroyed → no pain."},
      {"q": "First 24h burn shock fluid shift:", "choices": ["Interstitial → IV", "Intravascular → interstitial", "No shift", "Only ICF gain"], "answer": 1, "explain": "Capillary permeability ↑."},
      {"q": "Modified Brooke uses:", "choices": ["4 mL", "2 mL × kg × %TBSA", "8 mL", "0.5 mL"], "answer": 1, "explain": "Half of Parkland coefficient."}
    ],
    "acid-base": [
      {"q": "Normal arterial pH is:", "choices": ["7.00–7.20", "7.35–7.45", "7.50–7.60", "6.8–7.0"], "answer": 1, "explain": "7.35–7.45."},
      {"q": "Fastest buffer system:", "choices": ["Renal", "Respiratory", "Chemical", "Hepatic only"], "answer": 2, "explain": "Chemical buffers act in seconds."},
      {"q": "Kussmaul respirations suggest:", "choices": ["Respiratory alkalosis only", "Metabolic acidosis", "Metabolic alkalosis", "Normal ABG"], "answer": 1, "explain": "Deep labored breathing to blow off CO₂."},
      {"q": "Severe diarrhea tends to cause:", "choices": ["Metabolic alkalosis", "Metabolic acidosis", "Respiratory alkalosis only", "No change"], "answer": 1, "explain": "Bicarb loss via stool."},
      {"q": "pH 7.26, CO₂ 53, HCO₃ 24 suggests:", "choices": ["Metabolic alkalosis", "Uncompensated respiratory acidosis", "Fully compensated metabolic acidosis", "Normal"], "answer": 1, "explain": "Low pH + high CO₂ + normal HCO₃."},
      {"q": "COPD oxygen tip from lecture:", "choices": ["15 L NRB always", "About 2 L/min", "No oxygen ever", "100% FiO₂"], "answer": 1, "explain": "Avoid removing hypoxic drive."}
    ],
    "renal": [
      {"q": "For 24-hour urine collection, the first void is:", "choices": ["Saved as start", "Discarded", "Sent alone", "Mixed with blood"], "answer": 1, "explain": "Discard first; then collect all for 24h."},
      {"q": "Anuria is urine output:", "choices": ["< 500 mL/day", "< 50 mL in 24 hours", "< 30 mL once", "> 3 L/day"], "answer": 1, "explain": "< 50 mL/24h."},
      {"q": "Stones < 4 mm:", "choices": ["Never pass", "Pass spontaneously ~80%", "Always need ESWL", "Are always uric acid"], "answer": 1, "explain": "High spontaneous passage rate."},
      {"q": "ESWL is generally for stones:", "choices": ["> 5 cm only", "< 2 cm", "Any size", "Only bladder stones"], "answer": 1, "explain": "Lecture: recommended when < 2 cm."},
      {"q": "Spastic neurogenic bladder involves disruption:", "choices": ["Only of the urethra", "Above the sacral spinal cord", "Only of the kidneys", "Of the liver"], "answer": 1, "explain": "CNS above sacral segment."},
      {"q": "Phenazopyridine is used for:", "choices": ["Dissolving stones", "Urinary pain/burning relief", "Raising K", "Lowering Ca"], "answer": 1, "explain": "Urinary analgesic (may orange urine)."}
    ]
  }
}

# Build general pool = all questions tagged with section
general = []
for sec, qs in quizzes["bySection"].items():
    for q in qs:
        item = dict(q)
        item["section"] = sec
        general.append(item)
quizzes["general"] = general

with open(os.path.join(BASE, "quizzes.json"), "w", encoding="utf-8") as f:
    json.dump(quizzes, f, indent=2, ensure_ascii=False)
print("quizzes:", len(general), "total")
