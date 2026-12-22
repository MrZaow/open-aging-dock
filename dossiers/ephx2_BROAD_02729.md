## Executive Summary & Regimen Fit

- **Compound:** Metatinib (`BROAD_02729`, `BMS-794833`, `CHEMBL2143592`, PubChem CID `44155856`, CAS `1174046-72-0`, UNII `SAY8KVM4HU`; clinical salt: metatinib tromethamine; prodrug: `BMS-817378`)
- **Target:** Human Soluble Epoxide Hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, UniProt `P34913` / `HYES_HUMAN`)
- **Verdict & Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`**
- **Rationale:** Although metatinib shows strong *in silico* docking to `EPHX2` (`-11.396 kcal/mol`) with high scaffold novelty (`max_tanimoto = 0.2195`), it is an unapproved Phase 1 oncology multi-kinase inhibitor (`c-Met IC50 = 1.7 nM`, `VEGFR2 IC50 = 15 nM`, `Ron/Axl/Flt3 IC50 < 3 nM`) that forms a reactive metabolite (`SCR-1510`) and caused frequent dose-limiting hepatotoxicity (`27.8%`), skin toxicity (`50%`), and diarrhea (`33.3%`) in humans (`PMID:33749934`). It is unsafe for chronic daily or intermittent geroprotective repurposing.

---

## 1. Computational Docking & Novelty vs. EPHX2

- **Docking Affinity & Pose:** Consensus score `-11.396 kcal/mol` (`conf1 = -11.489 kcal/mol`, `conf2 = -11.303 kcal/mol`), `16` protein-ligand contacts (`3` polar interactions) spanning active-site residues `ASP335_A`, `GLN384_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE381_A`, `PHE387_A`, `LEU408_A`, `LEU428_A`, and `LEU499_A`. Molecular dynamics (`md_verdict`) has not yet been performed (`null`).
- **Physicochemical Profile:** MW `468.8 g/mol`, `XLogP = 3.8`, `5` rotatable bonds, `QED = 0.3817`.
- **PubMed / Literature Novelty:** Pre-fetched PubMed novelty (`[]`) and EuropePMC searches (`("BMS-794833" OR "metatinib") AND ("EPHX2" OR "epoxide hydrolase")`) returned **0 hits**. No experimental biochemical or cellular evidence links `metatinib` / `BMS-794833` to `EPHX2` (`P34913`) inhibition or modulation (`max_tanimoto = 0.2195` vs. known `CHEMBL2409` ligands).

---

## 2. ChEMBL Pharmacology & Off-Target Liability

Metatinib (`CHEMBL2143592` / `BMS-794833`) is a potent, ATP-competitive receptor tyrosine kinase inhibitor developed for solid tumors (`PMID:33749934`, `PMID:38532893`):
- **Primary & Secondary Kinase Targets:**
  - **c-Met (MET):** `IC50 = 1.7 nM` (cell-free biochemical assay)
  - **VEGFR2 (KDR):** `IC50 = 15 nM` (cell-free biochemical assay)
  - **Ron, Axl, Flt3:** `IC50 < 3 nM`
  - **MERTK:** `IC50 ≈ 28.7 nM`
  - **Cellular Potency:** `IC50 ≈ 39 nM` proliferation inhibition in `GTL-16` gastric carcinoma cells
- **Polypharmacology Conflict:** Achieving systemic exposures even in the low-nanomolar range to test potential `EPHX2` engagement would inevitably trigger potent, systemic anti-angiogenic (`VEGFR2`) and growth-factor/immune-kinase (`c-Met`, `Flt3`, `Axl`, `Ron`, `MERTK`) blockade, which is incompatible with safe geroprotection.

---

## 3. Human Pharmacokinetics & Oral Bioavailability

- **Clinical Formulations & Trials:** Evaluated orally as **metatinib tromethamine** tablets by Jiangsu Simcere Pharmaceutical Co., Ltd. in `NCT02004548` (Phase 1, `COMPLETED`, `N = 18`, 25–800 mg/day) and `NCT02650375` (Phase 1, `UNKNOWN` status, 200 mg QD or 100 mg BID). BMS's prodrug `BMS-817378` Phase 1 study was withdrawn.
- **Absorption, Metabolism & Exposure (`PMID:33749934` / `PMC8342607`):**
  - Rapidly absorbed orally and rapidly metabolized to the active/reactive metabolite **`SCR-1510`**.
  - For `SCR-1510`, mean `Tmax = 2.0–3.0 h` and terminal `t1/2 = 8–14 h`. Mean `SCR-1510` `Cmax` scaled across escalating cohorts up to `~1,300 to >3,600 ng/mL` (~`2.8–7.7 µM` parent-MW equivalent).
  - **PK Gaps:** Exact absolute human oral bioavailability (`%F`) and plasma protein binding / unbound fraction (`fu`, `Cmax,u`) for parent `metatinib` vs. `SCR-1510` are not publicly reported in `PMC8342607`. Preclinical murine xenograft efficacy was observed at ~`25 mg/kg` PO.

---

## 4. Clinical Safety, DILI Risk & Commercial Status

- **Human MTD & Dose-Limiting Toxicities (`PMID:33749934`):**
  - Continuous daily oral **MTD = 200 mg/day** (`NCT02004548`).
  - **DLTs:** Hand-foot skin reaction, diarrhea, and liver dysfunction.
  - **Treatment-Related Adverse Events (`N = 18`):** Skin toxicity (`50%`), diarrhea (`33.3%`), and liver dysfunction (`27.8%`).
  - **Severe (Grade 3/4) TRAEs:** Observed in `3/18` (`16.7%`) patients—`1/6` at the `200 mg/day` MTD (severe liver dysfunction) and `2` patients at `300 mg/day` (severe liver dysfunction and skin toxicity).
- **Mechanistic Toxicity Liabilities:** Formation of a **reactive metabolite (`SCR-1510`)** indicates direct drug-induced liver injury (DILI) and idiosyncratic toxicity risk, compounded by on-target `VEGFR2`/`c-Met`/`Flt3` mucocutaneous, GI, vascular, and hematologic class toxicities.
- **Commercial / Regulatory Status:** `CAS 1174046-72-0` is **not approved** in any jurisdiction and has **no OTC or clinical availability**; it is sold strictly as a preclinical research reagent (e.g., Cayman, Selleckchem, MedChemExpress, Sigma-Aldrich).

---

## 5. Final Audit Decision

**`REJECTED_CLINICAL_SAFETY`** — Metatinib (`CHEMBL2143592` / `BMS-794833`) has zero published validation against `EPHX2` (`CHEMBL2409`, UniProt `P34913`), exhibits potent nanomolar off-target inhibition of `c-Met` (`1.7 nM`), `Ron/Axl/Flt3` (`<3 nM`), and `VEGFR2` (`15 nM`), generates a reactive metabolite (`SCR-1510`), and caused Grade 3/4 liver dysfunction and severe skin toxicity even at its Phase 1 MTD (`200 mg/day`, `PMID:33749934`). Neither chronic daily nor intermittent pulse dosing is clinically justifiable.