<!-- task_key=interaction_evidence_audit:vitamin_d3_plus_etidronate | type=interaction_evidence_audit | verdict=CAUTION | by=@MrZaow (gemini-pro) -->

## Pharmacological & Clinical Audit: Vitamin D3 + Etidronate (OTC×Rx)

**Classification:** `CAUTION` — Severity **2/4** (moderate, conditional management required; no direct contraindication between native cholecalciferol and etidronate, and no direct hepatic metabolic conflict).

### 1. Pharmacokinetic Assessment
- **Metabolism & Transporters:** Disodium etidronate (EHDP), a first-generation non-nitrogen-containing bisphosphonate, undergoes no hepatic metabolism (no CYP450, UGT, or P-gp interaction with cholecalciferol). The absorbed fraction binds hydroxyapatite or is excreted renally unchanged; plasma half-life is 1–6 h.
- **GI Absorption & Chelation Risk:** Etidronate oral bioavailability is very low (~3% per FDA product labeling; ~10% in older kinetic work, PMID `824086`). Pure fat-soluble cholecalciferol does not directly chelate etidronate, **but** OTC vitamin D3 is commonly co-formulated with calcium or taken with meals/dairy. Polyvalent cations (Ca²⁺, Mg²⁺, Al³⁺, Fe²⁺) and food sharply reduce etidronate absorption, driving the standard **≥2-hour pre/post separation** in regulatory labeling.

### 2. Pharmacodynamic & Clinical Homeostasis
- **Narrow Mineralization Window:** Unlike newer amino-bisphosphonates, etidronate suppresses both osteoclast resorption and bone mineralization at higher or continuous doses (nearly equal suppression at 20 mg/kg/d in PMID `824086`), carrying a risk of iatrogenic osteomalacia. Clinically overt osteomalacia (often tied to severe vitamin D deficiency) is a contraindication to starting etidronate.
- **Hypocalcemia & Hyperphosphatemia:** Adequate vitamin D and calcium status helps mitigate bisphosphonate-associated hypocalcemia and secondary hyperparathyroidism (PMID `21811962`). Conversely, etidronate increases renal tubular phosphate reabsorption (serum phosphorus +1.1 mg/dL in PMID `824086`), and mineralization defects correlated with hyperphosphatemia rather than serum vitamin D metabolites in Paget's disease (PMID `3137773`).

### 3. Human Clinical Evidence Summary
| Study (PMID) | Design & Population | Key Finding |
| :--- | :--- | :--- |
| **Cranney 2001** (`11303715`) | Meta-analysis, 13 RCTs, postmenopausal osteoporosis | Etidronate vs placebo or Ca/vit D: vertebral fracture RR 0.63 (95% CI 0.44–0.92), nonvertebral RR 0.99; lumbar BMD +4.06%. Background nutritional support, not a factorial D3 synergy test. |
| **Siffledeen 2005** (`15704046`) | RCT (n=154, 24 mo), Crohn's disease | Cyclical etidronate (400 mg × 14 d) added to Ca 500 mg + vit D 400 IU × 76 d did **not** improve BMD beyond Ca + vit D alone. |
| **Gilfraguas 2012** (`22951500`) | Cohort (n=222, 24 mo), heart transplant | Cyclical etidronate + Ca 1 000 mg/d + D3 800 IU/d still showed lumbar (−1.87%) and total femur (−4.6%) BMD loss (inferior to alendronate +4.9% lumbar). |
| **Ralston 1987** (`3137773`) | DB-RCT (n=29, 3 mo), Paget's disease | Active 1α-hydroxyvitamin D3 (0.5 µg/d, distinct from native D3) lowered EHDP-linked mineralization defects (90% → 45%) but yielded poorer symptomatic response. |
| **Steiniche 1991** (`1910957`) | RCT (n=37, 60 wk), postmenopausal osteoporosis | Intermittent cyclic etidronate + Ca 120 mg/d + D3 400 IU/d produced no biopsy-proven osteomalacia. |
| **Ishida 2019** (`30712064`) | Preclinical **rat** study | High-dose D3 induced aortic calcification inhibited by etidronate. Strictly experimental; not human clinical guidance. |

### 4. Clinical Discussion Points (Physician / Pharmacist Only)
- Because etidronate is a prescription agent with a narrow mineralization safety margin, any co-use with OTC vitamin D3 (especially high-dose D3 or Ca+D3 tablets) requires physician or pharmacist review.
- Clinicians typically confirm baseline 25(OH)D, serum calcium, phosphate, and renal function before therapy, distinguish native cholecalciferol from active vitamin D analogs (alfacalcidol/calcitriol), verify the intermittent regimen (when prescribed), and enforce ≥2-hour spacing from food, dairy, and mineral supplements.
- Note that modern guidelines generally favor newer nitrogen-containing bisphosphonates over etidronate for osteoporosis and Paget's disease.

*Disclaimer: Informational clinical pharmacology synthesis only; not personalized medical or dosing advice.*

```json
{
  "id": "vitamin_d3_plus_etidronate",
  "pair_a": "Vitamin D3",
  "pair_b": "Etidronate",
  "interaction_type": "CAUTION",
  "severity": 2,
  "name_fr": "Vitamine D3 + Étidronate",
  "name_en": "Vitamin D3 + Etidronate",
  "subtitle_fr": "Aucune interaction CYP directe, mais risque de chélation (calcium), d'ostéomalacie et de suivi phosphocalcique requis",
  "subtitle_en": "No direct CYP conflict, but calcium chelation timing, osteomalacia margin, and mineral monitoring apply",
  "verdict_fr": "Prudence conditionnelle (niveau 2/4). Le cholécalciférol pur n'entre pas en conflit métabolique direct avec l'étidronate et aide à prévenir l'hypocalcémie sous bisphosphonate. Toutefois, les suppléments D3+calcium chélatent l'étidronate s'ils sont pris trop près, l'étidronate expose à un défaut de minéralisation osseuse (ostéomalacie) et les essais cliniques montrent un gain osseux inconstant au-delà du calcium/vitamine D. Avis médical ou pharmaceutique indispensable.",
  "verdict_en": "Conditional caution (severity 2/4). Plain cholecalciferol has no direct metabolic conflict with etidronate and helps prevent bisphosphonate-related hypocalcemia. However, calcium-containing D3 products chelate oral etidronate if taken too closely, etidronate carries a narrow mineralization-defect (osteomalacia) margin, and human trials show inconsistent added BMD benefit beyond calcium plus vitamin D. Discuss with a physician or pharmacist.",
  "mechanism_fr": "L'étidronate (bisphosphonate non azoté de 1re génération) n'est pas métabolisé par le foie : aucune interaction CYP450, UGT ou P-gp avec la vitamine D3. En revanche, sa biodisponibilité orale est très faible (~3 % selon l'étiquetage FDA ; ~10 % en cinétique ancienne) et fortement réduite par les aliments, produits laitiers et cations polyvalents (calcium, magnésium, fer, aluminium) souvent associés au D3. Sur le plan pharmacodynamique, l'étidronate freine à la fois la résorption et la minéralisation osseuse et favorise l'hyperphosphatémie (+1,1 mg/dL, PMID 824086), tandis que la vitamine D3 régule l'absorption intestinale du calcium et du phosphate.",
  "mechanism_en": "Etidronate (a first-generation non-nitrogen bisphosphonate) is not hepatically metabolized, so no CYP450, UGT, or P-gp interaction occurs with cholecalciferol. Oral bioavailability is very low (~3% per FDA labeling; ~10% in older kinetics) and sharply lowered by food, dairy, and polyvalent cations (Ca, Mg, Fe, Al) frequently bundled with OTC vitamin D3. Pharmacodynamically, etidronate suppresses both bone resorption and mineralization and raises serum phosphate (+1.1 mg/dL, PMID 824086), while vitamin D3 enhances intestinal calcium and phosphate absorption.",
  "clinical_evidence_fr": "Les essais chez l'humain associent souvent calcium et vitamine D en traitement de fond plutôt qu'en synergie factorielle isolée. Une méta-analyse (13 essais, PMID 11303715) montre moins de fractures vertébrales (RR 0,63 ; IC 95 % 0,44-0,92) et +4,06 % de DMO lombaire, mais chez 154 patients Crohn (24 mois, PMID 15704046) l'ajout d'étidronate cyclique au calcium/vitamine D n'améliore pas la DMO. Chez 222 greffés cardiaques (PMID 22951500), la perte osseuse persiste (-1,87 % lombaire, -4,6 % fémur). Dans la maladie de Paget (PMID 3137773), la 1α-hydroxyvitamine D3 (analogue actif, distinct du D3 natif) réduit les défauts de minéralisation (90 % vs 45 %) liés à l'hyperphosphatémie, mais dégrade la réponse symptomatique. Le modèle rat (PMID 30712064) reste préclinique.",
  "clinical_evidence_en": "Human trials typically use calcium plus vitamin D as background therapy rather than testing native D3 synergy directly. A meta-analysis of 13 RCTs (PMID 11303715) found lower vertebral fracture risk (RR 0.63, 95% CI 0.44-0.92) and +4.06% lumbar BMD, yet in 154 Crohn's patients over 24 months (PMID 15704046) adding cyclical etidronate to Ca/vitamin D yielded no extra BMD gain. Among 222 heart transplant recipients (PMID 22951500), BMD still fell (-1.87% lumbar, -4.6% femur). In Paget's disease (PMID 3137773), active 1α-hydroxyvitamin D3 (distinct from native D3) reduced mineralization defects (90% to 45%) tied to hyperphosphatemia, but worsened symptom response. Rat data (PMID 30712064) remain preclinical.",
  "guidance_fr": "Ne jamais ajuster ni associer l'étidronate (médicament sur ordonnance) et la vitamine D3 en automédication : en discuter exclusivement avec le médecin prescripteur ou le pharmacien. Les points habituellement vérifiés incluent : correction préalable d'une carence sévère en vitamine D ou d'une hypocalcémie avant initiation (PMID 21811962), exclusion d'une ostéomalacie avérée (contre-indication), surveillance de la calcémie, de la phosphatémie et de la fonction rénale, distinction entre cholécalciférol natif et analogues actifs, et espacement strict d'au moins 2 heures entre l'étidronate et tout repas, laitage ou supplément contenant du calcium ou d'autres minéraux.",
  "guidance_en": "Do not start, stop, or adjust prescription etidronate or vitamin D3 supplements independently; review strictly with your prescribing physician or pharmacist. Standard clinical discussion points include confirming calcium and vitamin D repletion before starting therapy (PMID 21811962), ruling out overt osteomalacia (a contraindication to etidronate), monitoring serum calcium, phosphate, and renal function, distinguishing OTC cholecalciferol from active vitamin D analogs, and keeping at least a 2-hour separation between oral etidronate and food, dairy, or any calcium/mineral-containing supplement.",
  "pmids": [
    "15704046",
    "3137773",
    "11303715",
    "21811962",
    "22951500",
    "1910957",
    "824086",
    "30712064"
  ],
  "refs": [
    {
      "label": "Siffledeen et al., 2005 - Crohn's RCT (etidronate + Ca/vitamin D)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/15704046/"
    },
    {
      "label": "Ralston et al., 1987 - Paget's DB-RCT (EHDP + 1alpha-D3)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/3137773/"
    },
    {
      "label": "Cranney et al., 2001 - Meta-analysis (13 RCTs, osteoporosis)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/11303715/"
    },
    {
      "label": "Polyzos et al., 2011 - Paget's & calcium homeostasis review",
      "url": "https://pubmed.ncbi.nlm.nih.gov/21811962/"
    },
    {
      "label": "Gilfraguas et al., 2012 - Heart transplant cohort (etidronate + Ca/D3)",
      "url": "https://pubmed.ncbi.nlm.nih.gov/22951500/"
    },
    {
      "label": "NIH ODS - Vitamin D Health Professional Fact Sheet",
      "url": "https://ods.od.nih.gov/factsheets/VitaminD-HealthProfessional/"
    }
  ]
}
```