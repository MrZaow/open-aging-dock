<!-- task_key=deep_red_team:ephx2_CHEMBL6068043:r3 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Review: BALINATUNFIB (`CHEMBL6068043`) vs. EPHX2 (`CHEMBL2409`)

**Overall Verdict:** `PATENT_BLOCK` (Proprietary Sanofi/UCB Phase 2 NCE with active composition-of-matter patents, zero EPHX2 experimental validation, and potent systemic TNFR1 immunosuppressive off-target liability)

---

## 1. Identity, Physicochemical Profile & Lab/OTC Access
* **Compound:** Balinatunfib (`CHEMBL6068043`, corporate code **SAR441566**, PubChem CID `132042903`, CAS **`2248726-53-4`**)
* **Structure / Formula:** `C27H24F2N6O2`, MW `502.53` Da (1 Lipinski Ro5 violation: MW > 500), ChEMBL `alogp` `4.55` (PubChem `XLogP` `2.7`), PSA `99.16` Å², HBD `1`, HBA `7`, rotatable bonds `4`, QED `0.44`.
* **Commercial / OTC Status:** **Not approved, not generic, not OTC.** Available strictly as a research reagent from specialty chemical vendors (e.g., MedChemExpress, Selleckchem, MedKoo) for preclinical laboratory testing only.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Audit
* **FTO Status — BLOCKED (`PATENT_BLOCK`):** Balinatunfib was discovered via fragment-based drug discovery at **UCB Pharma** and co-developed clinically by **Sanofi**. Its fused pentacyclic/hexacyclic scaffold and composition-of-matter are covered by active UCB/Sanofi patent families, including **WO2016050975A1**, **WO2017167995A1**, and **WO2018197503A1** (2015–2018 priority/filing window, conferring exclusivity into the mid-to-late 2030s). Unpartnered clinical or commercial repurposing lacks FTO without a Sanofi/UCB license.
* **Development Status:** Across 9 ClinicalTrials.gov records, Sanofi completed Phase 1 (`NCT05453942`, `NCT05844735`, `NCT05858788`, `NCT07272629`) and Phase 2 trials in psoriasis (`NCT06073119`, results posted) and rheumatoid arthritis (`NCT06073093`), but **terminated** three Phase 2 IBD trials (`NCT06637631` Crohn's, `NCT06867094` UC, `NCT07222189` SPECIFI-IBD-LTS) citing `"Business decision"` after monotherapy psoriasis failed to meet primary statistical endpoints.
* **PubMed Novelty for EPHX2:** `0` publications link balinatunfib / SAR441566 to soluble epoxide hydrolase (`EPHX2` / sEH). The `-11.402` kcal/mol `STABLE_BINDER` prediction is strictly a novel *in silico* repurposing hypothesis.

---

## 3. ChEMBL Potency, Close-Analog Selectivity & Primary-Target Liability
* **ChEMBL Bioactivity & >= 0.70 Tanimoto Search:**
  * `CHEMBL6068043` has **`0` experimental activity records** in ChEMBL.
  * A ChEMBL similarity search at **>= 70% Tanimoto** returned **only 1 molecule** (`CHEMBL6068043` itself at 100% similarity). No close structural analogs with EPHX2 potency or selectivity data exist in ChEMBL.
* **Severe Primary-Target Liability (sTNFα / TNFR1 Blockade):**
  * Balinatunfib is a potent, clinical-stage **allosteric inhibitor of soluble TNFα trimers** that selectively blocks **TNF–TNFR1** signaling while sparing TNFR2 (`PMID: 40159671`, `PMID: 41671079`).
  * In humans, **complete TNFα target occupancy** was observed across all evaluated clinical time points (`PMID: 40159671`). Any systemic dose intended to engage sEH will simultaneously impose full TNFR1 immunosuppressive blockade unless EPHX2 affinity vastly exceeds TNFα potency (unproven; requires direct biochemical counter-screening).

---

## 4. Oral Bioavailability, Clinical PK/Dose Realism & Delivery
* **Human Oral PK (`PMID: 40159671`, FIH SAD 5–600 mg & MAD 100–600 mg/day up to 14 days):**
  * **Absorption & Half-Life:** Median $t_{\max}$ `2.5–5 h`; mean terminal $t_{1/2}$ `22–30 h`; steady state in `5–6 days`; no clinically relevant food effect; supra-proportional exposure increase (attenuated at ≥ 180 mg).
  * **Systemic Exposure:** Reported clinical plasma $C_{\max}$ scales up to >500 ng/mL (~1 µM total) across ascending cohorts, supported preclinically by low metabolic clearance, high $V_d$, and high fraction unbound (exact human unbound $C_{\max}$ in nM is not disclosed in the public abstract).
  * **Formulation Verdict:** Standard oral dosing achieves robust systemic exposure; specialized phytosome, liposomal, or sublingual delivery is **not** required.

---

## 5. AMES / hERG / DILI / QT Safety & Regimen Classification
* **Cardiac / QT & Preclinical Genotoxicity:**
  * Public ChEMBL/PubMed records lack quantitative **AMES** or **hERG** $\text{IC}_{50}$ values. Sanofi completed a dedicated single-dose cardiac repolarization (QT/QTc) Phase 1 study (`NCT07272629`) and a photosafety study (`NCT05844735`), but results are not yet posted on ClinicalTrials.gov.
* **Clinical Safety Signals (`NCT06073119`, 12-week Phase 2 psoriasis, N=221; `PMID: 41671079`, 4-week Phase 1, N=38):**
  * **Infection / Immunosuppression:** 1 SAE of **Staphylococcal Sepsis** (`1/45`, 100 mg QD) in `NCT06073119`, alongside mild/moderate infections (nasopharyngitis `5/47` at 200 mg BID vs `0/35` placebo, influenza, localized abscess, furuncle).
  * **Liver Enzymes (DILI watch):** At 200 mg BID (`N=47`) in `NCT06073119`, **ALT increased** (`3/47` vs `2/35` placebo) and **ALP increased** (`3/47` vs `0/35` placebo; `1/24` at 100 mg BID).
  * **Tolerability:** High **dysgeusia** (`61.5%` at 200 mg vs `0%` placebo in `PMID: 41671079`; `5/47` at 200 mg BID in `NCT06073119`) and **nausea** (`19.2%` vs `0%` in `PMID: 41671079`).
* **Regimen & Safety Classification:** **`INTERMITTENT_PULSE_ONLY`** (unsuitable for chronic daily administration in healthy aging populations due to systemic TNFR1 immunosuppression/sepsis risk, dysgeusia, and mild LFT elevations at high doses; not `REJECTED_CLINICAL_SAFETY` as no overt black-box/cytotoxic/QT failure is proven, though clinical development is blocked by IP).

---

## 6. Red-Team Recommendations
1. **Do not advance for unpartnered repurposing** due to active UCB/Sanofi composition-of-matter patents (`WO2016050975A1`, `WO2017167995A1`, `WO2018197503A1`).
2. **If evaluated purely as a tool scaffold (CAS `2248726-53-4`):** run a head-to-head biochemical **sEH (`EPHX2`) $\text{IC}_{50}$ vs. sTNFα/TNFR1 counter-screen** plus **hERG/AMES** profiling before considering structural modification to remove TNFα trimer binding.