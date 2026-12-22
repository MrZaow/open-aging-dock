# Primary Audit: Soxataltinib (`SY-5007` / `CHEMBL6068075`) vs. ROCK2 (`CHEMBL2973`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging regimens)*
- **Rationale:** Soxataltinib (`SY-5007`) is an unapproved Phase 2/3 investigational oncology **RET** kinase inhibitor (`IC50 ≈ 0.601 nM`) with zero experimental ROCK2 (`UniProt:O75116`) validation and severe clinical multi-organ toxicities in humans (Grade ≥ 3 TRAEs in **57.4%** of Phase 1 and **76.2%** of Phase 2 patients, including transaminitis, neutropenia, CPK-MB elevation, diarrhea, and Grade ≥ 3 hypertension).

---

## 2. Compound Identity & Commercial Availability
- **INN / Synonyms:** Soxataltinib, `SY-5007` (`CHEMBL6068075`, PubChem `CID:155296190`)
- **CAS Number (Verified):** `2546116-88-3`
- **SMILES:** `COc1ccc(CN2C3CC2CN(c2ccc(-c4cc(N5CC(C)(O)C5)cn5ncc(C#N)c45)cn2)C3)cn1`
- **Physicochemical Profile:** MW `522.61` g/mol (`C29H30N8O2`), `ALogP 2.71` (`XLogP 2.1`), `PSA 106.05 Å²`, HBD `1`, HBA `10`, `RTB 6`, `QED 0.4091`.
- **Regulatory & Commercial / OTC Status:** **Not approved** (FDA/EMA/NMPA) and **not available OTC**. Developed by Shouyao Holdings for RET-altered solid tumors (`NCT05278364` Phase 1/2; `NCT06031558` Phase 3); commercially supplied only as a research reagent.

---

## 3. Target Novelty, ChEMBL Pharmacology & Docking Hypothesis
- **Aging Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, `UniProt:O75116`).
- **ChEMBL Bioactivity & PubMed Novelty:** `0` ChEMBL nM bioactivity records for `CHEMBL6068075` (and `0` records against `CHEMBL2973`); `0` PubMed articles linking soxataltinib/`SY-5007` to ROCK2 or aging (`max_tanimoto = 0.1695` vs. known ROCK2 ligands).
- **Known Primary Pharmacology:** ATP-competitive, CNS-penetrant selective **RET** tyrosine kinase inhibitor (`IC50 ≈ 0.601 nM` against RET; active against wild-type RET and resistance mutations, `PMID:39489747`, `PMID:42988049`).
- **Computational Docking Hypothesis (Unvalidated):** Consensus `-9.854 kcal/mol` (`-10.128` / `-9.579 kcal/mol`), `13` contacts (`2` polar) spanning ROCK2 ATP-site residues (`ILE98_A`, `GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `LYS121_A`, `LEU123_A`, `MET169_A`, `LEU221_A`, `ASP232_A`). While hinge/P-loop/DFG kinase cross-reactivity cannot be ruled out without kinome screening, ROCK2 inhibition remains purely hypothetical.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Exposure
- **Clinical Dosing:** RP2D is **160 mg BID** orally (`PMID:39489747`, `NCT06031558`); Phase 1 evaluated `20 mg QD` to `200 mg BID` (`NCT05278364`).
- **Oral Bioavailability (`%F`) & Metabolism:** Absolute human `%F` is **not publicly disclosed** in `PMID:39489747` or `PMID:42988049`. Mass-balance (`NCT06352190`), food-effect (`NCT06325761`), and itraconazole/rifampicin CYP3A DDI studies (`NCT06332053`) are registered; robust plasma exposure and CNS penetration (intracranial ORR `100%` [4/4] treatment-naive and `60.0%` [3/5] previously treated in `PMID:42988049`) confirm substantial oral absorption and BBB permeability.
- **Human Plasma `Cmax` (`PMID:39489747`, Table 3):**
  - Dose-proportional exposure from `20 mg` to `160 mg` BID with saturation above `160 mg` BID (`Tmax 0.5–4.0 h`; `T1/2 6.8–44.4 h` single-dose).
  - At **20 mg QD** (Cycle 1 Day 1 / Day 28): total `Cmax = 391.0 / 388.0 ng/mL` (`~0.74–0.75 uM`).
  - At **160 mg BID (RP2D)**, Day 1 `Cmax = 3468.0 ng/mL` (`~6.64 uM`); **Day 28 steady-state `Cmax = 4734.7 ng/mL`** (`~9.06 uM`, `AUC0-12h = 36,825.6 hr*ng/mL`, `T1/2 = 9.0 h`, `Tmax = 2.0 h`).
- **Unbound `Cmax` vs. Predicted Affinity:** Human plasma protein binding (`fu`) is not published. Even assuming conservative high protein binding (`fu = 0.01–0.05`), unbound steady-state `Cmax` at 160 mg BID (`~91–453 nM`) exceeds primary RET `IC50` (`0.601 nM`) by >150-fold. Any hypothetical sub-micromolar ROCK2 engagement in humans would occur concurrently with full systemic and CNS RET ablation.

---

## 5. Clinical Safety Profile & Geroscience Suitability
Human oncology trials reveal prohibitive toxicity for non-oncology or longevity repurposing:
- **Overall Severe Toxicity Burden:**
  - **Phase 1 (`PMID:39489747`, `n = 122`):** Any TRAE **`96.7%`** (`118/122`); **Grade ≥ 3 TRAEs `57.4%`** (`70/122`, and **`61.4%`** at the `160 mg BID` RP2D); TRSAEs `10.7%`; dose reductions `23.8%`; AE discontinuations `1.6%`.
  - **Phase 2 (`PMID:42988049`, `n = 105`):** **Grade ≥ 3 TRAEs `76.2%`**; AE discontinuations `1.9%`.
- **Specific Organ Toxicities (`PMID:39489747`, `n = 122`, all-grade / Grade ≥ 3):**
  - **Hepatotoxicity / DILI Signal:** AST increased **`69.7%`** / `3.3%`, ALT increased **`56.6%`** / `4.9%`, hyperbilirubinemia **`41.8%`** / `0.8%`.
  - **Myelosuppression:** Neutropenia **`54.1%`** / `6.6%`, leukopenia **`45.9%`** / `4.1%`.
  - **Cardiovascular / Metabolic:** Grade ≥ 3 **hypertension `22.1%`**, hypertriglyceridemia **`45.1%`** / `6.6%`, blood CPK-MB increased **`44.3%`** / `0.8%`.
  - **Gastrointestinal:** Diarrhea **`54.1%`** / `16.4%`.
- **On-Target RET Liability:** Chronic or pulsed inhibition of RET impairs GDNF-mediated neuronal, renal, and enteric nervous system homeostasis (`PMID:39489747`), precluding prophylactic aging use.

---

## 6. Conclusion
Soxataltinib (`CHEMBL6068075`) is **rejected (`REJECTED_CLINICAL_SAFETY`)**. Despite favorable docking to ROCK2 (`CHEMBL2973`, `-9.854 kcal/mol`) and high human oral plasma exposure (`~9.06 uM` steady-state `Cmax` at 160 mg BID), it is an unapproved RET inhibitor with no validated ROCK2 activity and unacceptable multi-organ clinical toxicities (57.4%–76.2% Grade ≥ 3 TRAEs, transaminitis, neutropenia, CPK-MB elevation, and hypertension).