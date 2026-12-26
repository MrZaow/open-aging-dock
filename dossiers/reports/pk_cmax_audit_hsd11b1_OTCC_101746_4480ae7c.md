<!-- task_key=pk_cmax_audit:hsd11b1_OTCC_101746 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Sesamolin (`OTCC_101746`) for 11β-HSD1 (`hsd11b1`)

**Verdict:** `PK_LOW_EXPOSURE`

## 1. Compound & Target Context
- **Candidate:** Sesamolin (`OTCC_101746`), PubChem CID `101746`, CAS `526-07-8`, ChEMBL `CHEMBL2059646`.
- **Physicochemical Profile:** MW `370.4 g/mol`, `XLogP = 3`, `RotatableBondCount = 3`.
- **Target & Computational Screening:** Human 11-beta-hydroxysteroid dehydrogenase 1 (`11β-HSD1` / `HSD11B1`). Consensus docking `-10.27 kcal/mol`, MD verdict `MARGINAL_BINDER`.
- **Regulatory Status:** OTC/Nutraceutical dietary furofuran lignan (*Sesamum indicum*); no FDA or EMA approved drug label exists.

## 2. Human Dosing, Oral Bioavailability (`%F`), and Metabolism
- **Typical Human Exposure:** Consumed primarily via sesame seeds/oil/tahini (sesame seeds contain ~1.5–3% lignans, typically ~2:1 sesamin:sesamolin in conventional cultivars; PMID:41121503, PMID:25748381) or mixed sesame lignan supplements. Clinical tahini interventions administer ~50 g/day (`NCT05396079`, `NCT04608747`).
- **Oral Bioavailability (`%F`):** Absolute `%F` for isolated sesamolin has **not** been determined in humans. Preclinical rodent data indicate limited systemic availability of unchanged parent sesamolin (<25% absorbed/excreted via parent-associated pathways, with extensive intestinal/hepatic first-pass metabolism into catechols and phase-II glucuronide/sulfate conjugates; PMID:30770184, PMID:29503429). In rats, serum metabolites peak late (`Tmax ~7–9 h`, terminal `t1/2 ~7.1 h`), though comparative 15-day rat feeding (`0.2%` lignan diet, PMID:19367107) showed higher relative serum/liver accumulation for sesamolin than sesamin or episesamin.

## 3. Peak Plasma `Cmax`, Protein Binding (`fu`), and BBB Penetration
- **Human Total `Cmax`:** No dedicated human PK trial has quantified isolated parent sesamolin `Cmax`. Based on human PK benchmarks for the close structural analog sesamin after dietary/supplement oral intake:
  - Total parent plasma `Cmax` ranges from **~7.6 to 105 nmol/L**, and standard supplement dosing typically yields **< 10 nM (`< 0.01 µM`)** (PMID:32601017).
  - Circulating exposure is dominated by conjugated catechol metabolites (e.g., SC1 conjugates reaching up to `187 ± 75 ng/mL` in humans, or 5–10× parent Cmax in rats; PMID:30770184).
- **Protein Binding & Unbound `Cmax`:** Experimental human `fu` is unavailable for sesamolin; in silico ADMET (NPASS) estimates **~93–94% plasma protein binding (`fu ≈ 0.06–0.07`)**. Applying `fu ≈ 0.06–0.07` to the analog total parent `Cmax` (`~7.6–105 nM`, typically `<10 nM`) yields an **estimated unbound human `Cmax` of ~0.5–7.4 nM** (typically **< 0.7 nM**).
- **BBB Penetration:** Physicochemical properties (MW `370.4`, `XLogP = 3`, 3 rotatable bonds) and in vitro permeability studies (PMID:36483743) demonstrate high membrane permeability and low efflux ratios for sesamin and sesamolin, indicating BBB permeability potential. However, absolute human brain unbound concentrations are unquantified and strictly limited by sub-nanomolar/low-nanomolar free plasma levels.

## 4. Exposure–Potency Comparison & ClinicalTrials.gov Check
- **Potency Gap:** ChEMBL (`CHEMBL2059646`) contains 9 bioactivity entries for sesamolin with **no verified `11β-HSD1` inhibition data** (reported activities are weak/micromolar, e.g., unchecked `IC50 = 200,000 nM`, `Pseudomonas aeruginosa` MIC `150 µg/mL`, 30% alpha-glucosidase/sucrase-isomaltase inhibition). Published cellular/adipogenesis assays of sesamolin similarly require **20–100 µM** (PMID:38228077, PMID:39002358). Combined with its `MARGINAL_BINDER` MD status, estimated unbound human `Cmax` (`~0.5–7.4 nM`, typically `<0.7 nM`) is **>100- to 10,000-fold below** plausible micromolar target engagement concentrations.
- **Safety Note:** Acute zebrafish embryo toxicity occurs at `25–50 µM` (PMID:40819700), orders of magnitude above achievable oral human exposure; dietary sesame/tahini intake is well tolerated in humans, though CYP2C9/CYP46A1 interactions are noted in vitro (PMID:32601017, PMID:36483743).
- **ClinicalTrials.gov:** Two completed trials match `sesamolin` via whole tahini (`50 g`): `NCT05396079` (diabetes oxidative stress/endothelial function, `n=12`) and `NCT04608747` (healthy males, `n=20`). Broader `sesamin` searches show `NCT05678439` (sleep/antioxidative status) and `NCT01752868` (fish oil/phytochemical calorie-restriction mimetic study). None evaluate pure sesamolin PK or `11β-HSD1`/cortisol endpoints.

## 5. Conclusion
Because isolated sesamolin lacks human PK validation, undergoes heavy first-pass metabolism, exhibits high predicted PPB (`fu ≈ 0.06–0.07`), and reaches only estimated sub-nanomolar to low-nanomolar unbound plasma levels (`~0.5–7.4 nM`), it cannot sustain chronic `11β-HSD1` inhibition in humans (`PK_LOW_EXPOSURE`).