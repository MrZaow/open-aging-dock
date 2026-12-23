# Tier 1 Primary Audit: SN-38 (`BROAD_04048`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Summary & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(explicitly ruled out for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` aging regimens)*
- **Summary:** Although SN-38 (`CHEMBL837`, PubChem CID `104842`, CAS `86639-52-3`) exhibits a strong consensus docking score (`-10.06 kcal/mol`) and low structural similarity (`max_tanimoto = 0.1458`) to known ROCK2 (`CHEMBL2973`, UniProt `O75116`) inhibitors, it is the active cytotoxic metabolite of the oncology prodrug irinotecan and the payload of sacituzumab govitecan. It acts primarily as a nanomolar DNA topoisomerase I (`CHEMBL1781`) poison with **FDA Black Box Warnings** for severe/fatal neutropenia and life-threatening diarrhea, negligible oral bioavailability as free drug, and genotoxic DNA-damaging pharmacology incompatible with geroprotection.

---

## 2. Compound & Target Identity
- **Candidate:** SN-38 (7-ethyl-10-hydroxycamptothecin; `BROAD_04048`)
- **Identifiers:** ChEMBL `CHEMBL837` | PubChem CID `104842` | InChIKey `FJHBVJOVLFPMQE-QFIPXVFZSA-N` | CAS `86639-52-3` (related CAS: `113015-38-6`, `110714-48-2`)
- **Physicochemicals:** MW `392.4 g/mol`, XLogP `1.4`, Rotatable Bonds `2`, QED `0.508`
- **Target:** Rho-associated protein kinase 2 (ROCK2), ChEMBL `CHEMBL2973`, UniProt `O75116`
- **Docking Metrics:** Consensus `-10.06 kcal/mol` (`conf1 = -10.142`, `conf2 = -9.978`), `8` contacts (`2` polar) at `ALA119_A, ASP218_A, GLY99_A, ILE98_A, LEU221_A, MET169_A, PHE384_A, VAL106_A`; MD simulation not performed (`md_verdict: null`).

---

## 3. Literature Novelty & ChEMBL Pharmacology
- **ROCK2 Novelty:** ChEMBL contains **0** recorded bioactivity measurements for SN-38 (`CHEMBL837`) against ROCK2 (`CHEMBL2973`). Literature searches in EuropePMC show co-mentions of irinotecan/SN-38 alongside RhoA/ROCK oncology pathways (e.g., `PMID:42495630`, `PMID:42635798`), but **no experimental validation of direct ROCK2 kinase inhibition** by SN-38.
- **Canonical Pharmacology / Off-Target Dominance:** SN-38 is a potent **DNA topoisomerase I (`CHEMBL1781`)** inhibitor (`EC50 = 320.0 nM` in `CHEMBL1137998`; `CC50 = 800.0 nM` in `CHEMBL1125761`; cell-free DNA synthesis inhibition `IC50 ~ 77 nM`). It exhibits ~1,000-fold greater potency than irinotecan and nanomolar cytotoxicity across human cancer cell lines (`IC50 ~ 3.3–50 nM` in HCT-116, `19 nM` in HL-60, `20 nM` in LoVo, `22 nM` in HeLa).

---

## 4. Human Oral Bioavailability, PK & Exposure Window
- **Oral Bioavailability (%F):** Free SN-38 is **not orally bioavailable / clinically unfeasible for oral dosing** due to extreme aqueous insolubility, pH-dependent lactone ring instability, and severe gastrointestinal mucosal toxicity. Clinically, systemic SN-38 is generated via IV irinotecan (carboxylesterase cleavage) or delivered via antibody-drug conjugate (`PMID:25944802`, `PMID:25915780`; active/completed oncology trials include `NCT00969033`, `NCT03977233`, `NCT05954078`).
- **Human Cmax & Unbound Fraction:** After IV irinotecan, total plasma SN-38 `Cmax` reaches ~`10–100 ng/mL` (`~25–255 nM`), with `88%–94%` plasma protein binding (primarily albumin), corresponding to an **unbound plasma `Cmax` of ~`1.5–30 nM`** and terminal `t1/2` of `10–20 h`.
- **PK/Affinity Risk:** Unbound systemic concentrations (`~1.5–30 nM`) already sit directly within the cytotoxic TOP1 poisoning range (`3.3–77 nM`), leaving **no safe therapeutic margin** for putative ROCK2 engagement.

---

## 5. Clinical Safety & Commercial Status
- **FDA Boxed Warnings:** Irinotecan (SN-38 prodrug) and SN-38 ADCs carry **FDA Black Box Warnings** for:
  1. **Severe/fatal myelosuppression (neutropenia / neutropenic sepsis)**;
  2. **Severe early (cholinergic) and late (>24 h) diarrhea** causing life-threatening dehydration, electrolyte imbalance, and hypovolemic shock.
- **Pharmacogenomic & Metabolic Toxicity:** SN-38 clearance depends on hepatic **UGT1A1** glucuronidation; `UGT1A1*28` and `UGT1A1*6` reduced-function genotypes cause toxic SN-38 accumulation and severe grade 3–4 neutropenia (`PMID:9466980`, `PMID:12181437`).
- **Genotoxicity & Organ Toxicity:** Stabilizing TOP1-DNA cleavage complexes causes double-strand DNA breaks, clastogenicity, bone marrow ablation, and GI mucosal destruction—completely disqualifying it for chronic daily or intermittent pulse longevity use.
- **Commercial / OTC Status:** **Not OTC.** Free SN-38 (`CAS 86639-52-3`) is strictly a research chemical / ADC payload; clinical exposure occurs solely via prescription oncology formulations.