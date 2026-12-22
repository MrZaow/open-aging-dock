# Tier 1 Primary Audit: AZD-8154 (`CHEMBL4558527`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Regimen Fit Classification
- **Verdict / Regimen Fit:** `REJECTED_CLINICAL_SAFETY`
- **Target:** Soluble epoxide hydrolase (sEH / *EPHX2*, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`)
- **Candidate:** AZD-8154 (`CHEMBL4558527`, PubChem CID `141754136`, CAS `2215022-45-8`, MW `551.7` g/mol, XLogP `3.4`, QED `0.4587`)
- **Rationale:** Despite strong predicted docking affinity (`-11.232 kcal/mol`) and high structural novelty (`max_tanimoto = 0.1604`, zero PubMed/EuropePMC co-mentions with `EPHX2`), AZD-8154 is an unapproved, discontinued inhaled dual PI3Kδ/γ inhibitor (`IC50 = 0.631–0.794 nM`) whose Phase 1 (`NCT04480879`) and Phase 2 (`NCT04187508`) trials were halted due to **emerging pre-clinical toxicology findings**. Moreover, it was deliberately engineered for inhaled lung retention with poor oral/systemic exposure (BCS Class 4), creating an untenable systemic safety and PK mismatch for sEH repurposing.

---

## 2. Computational Docking & Literature Novelty
- **Docking Consensus:** `-11.232 kcal/mol` (`conf1: -11.173 kcal/mol`, `conf2: -11.291 kcal/mol`), `12` contacts (`4` polar) involving sEH active-site residues `ASP335_A`, `GLN384_A`, `ILE363_A`, `LEU408_A`, `MET339_A`, `MET419_A`, `MET503_A`, `PHE267_A`, `PHE387_A`, and `PRO361_A`. Molecular dynamics has not yet been run (`md_verdict: null`).
- **Scaffold & Literature Novelty:** `max_tanimoto = 0.1604` against known `CHEMBL2409` ligands. A EuropePMC/PubMed search for `(AZD8154 OR AZD-8154) AND (EPHX2 OR "epoxide hydrolase")` returned **0 hits**, confirming complete novelty for this target-repurposing pair.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
AZD-8154 is a sub-nanomolar dual PI3Kδ/γ inhibitor originally discovered by AstraZeneca for inhaled asthma therapy (`PMID:34080862`). Verified ChEMBL bioactivities (`13` records) reveal potent kinase pharmacology at concentrations orders of magnitude below realistic systemic sEH-engaging exposures:
- **PI3Kδ (`CHEMBL3130`):** `IC50 = 0.631 nM` (`pChEMBL 9.20`), `0.7 nM` (`pChEMBL 9.15`), `3.981 nM` (`pChEMBL 8.40`)
- **PI3Kγ (`CHEMBL2189158`):** `IC50 = 0.7943 nM` (`pChEMBL 9.10`)
- **PI3KC2β (`CHEMBL5554`):** `IC50 = 3.162 nM` (`pChEMBL 8.50`)
- **PI3Kα (`CHEMBL4005`):** `IC50 = 63.1 nM` (`pChEMBL 7.20`)
- **PI3KC2γ (`CHEMBL1163120`):** `IC50 = 63.1 nM` (`pChEMBL 7.20`)
- **PIK3C3 / VPS34 (`CHEMBL1075165`):** `IC50 = 501.19 nM` (`pChEMBL 6.30`)
- **Weak/Inactive PI4Ks & PI3KC2α:** PI4Kβ (`CHEMBL3268`, `IC50 = 3162.28 nM`), PI3KC2α (`CHEMBL1075102`, `IC50 = 3981.07 nM`), PI4Kα (`CHEMBL3667`, `IC50 > 10000 nM`).

Systemic exposure sufficient to inhibit sEH would cause profound dual PI3Kδ/γ leukocyte suppression (infection/immune toxicity risk) and potential PI3Kα/PI3KC2β off-target metabolic/signaling toxicity.

---

## 4. Human PK, Oral Bioavailability & Exposure vs. Affinity
- **Route & Oral Bioavailability (`%F`):** AZD-8154 was specifically optimized for **inhaled delivery** with low solubility and low Caco-2 permeability (BCS Class 4) to achieve prolonged lung retention while minimizing systemic exposure from swallowed fractions (`PMID:34080862`). Human oral `%F` is uncharacterized and expected to be very low.
- **Clinical PK (`NCT03436316`, `PMID:34182611`):** In 78 healthy volunteers receiving single inhaled doses (`0.1–7.7 mg`), a single IV dose (`0.15 mg`), or multiple once-daily inhaled doses (`0.6, 1.8, 3.1 mg` Days 4–12), geometric mean **absolute pulmonary bioavailability** was `94.1%` with a terminal mean `t1/2` of `18.0–32.0 h`.
- **Unbound Plasma `Cmax` vs. Predicted Affinity:** Exact unbound plasma `Cmax` values were not reported in the published abstract (`PMID:34182611`), and oral systemic `Cmax` is unavailable due to non-oral development. Regardless, any systemic plasma concentration approaching nanomolar-to-micromolar sEH engagement would saturate PI3Kδ/γ (`IC50 < 1 nM`) first.

---

## 5. Clinical Safety & Commercial / Regulatory Status
- **Clinical Trial Terminations (ClinicalTrials.gov):**
  - `NCT03436316` (Phase 1 SAD/MAD in healthy volunteers): `COMPLETED`; no SAEs reported over short-term dosing (`PMID:34182611`).
  - `NCT04480879` (Phase 1 PK blood concentration study): **`TERMINATED`** — *whyStopped*: `"Need for evaluation of emerging pre-clinical toxicology findings"`.
  - `NCT04187508` (Phase 2 nebulized QD allergic asthma study): **`WITHDRAWN`** — *whyStopped*: `"The reason is: emerging pre-clinical toxicology findings."`
- **Regulatory & Commercial Availability:** CAS `2215022-45-8` is **not FDA-approved** and **not OTC**; AstraZeneca discontinued its clinical asthma development, and the compound is only sold as a preclinical research reagent by chemical suppliers (e.g., MedChemExpress).

## 6. Conclusion
Classified as **`REJECTED_CLINICAL_SAFETY`** due to clinical program termination/withdrawal for emerging pre-clinical toxicology (`NCT04480879`, `NCT04187508`), sub-nanomolar PI3Kδ/γ immunosuppressive off-target potency (`CHEMBL3130`, `CHEMBL2189158`), and BCS Class 4 non-oral PK design.