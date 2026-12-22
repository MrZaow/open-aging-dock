## Tier 1 Primary Audit: MK-2206 (`ephx2_BROAD_02809`) vs. Soluble Epoxide Hydrolase (`EPHX2` / sEH)

### 1. Verdict & Regimen Fit Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)*

---

### 2. Compound Identity, CAS & Commercial Availability
- **Name / IDs:** MK-2206 (`BROAD_02809`, `CHEMBL1079175`, PubChem CID `24964624`, Max Phase `2.0`).
- **CAS Numbers (verified):** `1032349-93-1` (free base) and `1032349-77-1` (monohydrochloride salt).
- **Physicochemical Profile:** MW `407.5` g/mol, XLogP `3`, rotatable bonds `3`, `QED = 0.4681`.
- **Commercial / OTC Status:** Investigational oncology clinical candidate only; **not FDA-approved** and **not available OTC** (available solely as a research reagent).

---

### 3. Target Novelty & In Silico Docking Assessment
- **Aging Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`, UniProt `P34913`).
- **Novelty:** High computational novelty (`pubmed_novelty = []`, zero ChEMBL bioactivity records for `CHEMBL1079175` on `CHEMBL2409`, and no experimental sEH inhibition studies found in literature). Structural similarity to known `EPHX2` ligands is very low (`max_tanimoto = 0.1319`).
- **Docking & Contact Geometry:** Consensus docking score `-11.914 kcal/mol` (`conf1: -11.63 kcal/mol`, `conf2: -12.198 kcal/mol`), `15` total contacts (`2` polar) engaging `ASP335_A` (catalytic nucleophile), `GLN384_A`, `LEU408_A`, `LEU428_A`, `LEU499_A`, `MET419_A`, `PHE267_A`, `PHE387_A`, `PRO268_A`, and `SER412_A`. Molecular dynamics validation has not yet been performed (`md_verdict = null`).

---

### 4. ChEMBL Pharmacology & Off-Target Dominance
MK-2206 is a potent, selective allosteric pan-AKT inhibitor (`CHEMBL2111353`; ChEMBL document `CHEMBL1155389`):
- **AKT1 (`CHEMBL4282`):** `IC50 = 8.0 nM`
- **AKT2 (`CHEMBL2431`):** `IC50 = 12.0 nM`
- **AKT3 (`CHEMBL4816`):** `IC50 = 65.0 nM`

Because `AKT1/2/3` inhibition occurs in the low-nanomolar range (`8–65 nM`), any hypothetical `EPHX2` engagement in humans would be completely confounded by systemic blockade of the PI3K/AKT survival, metabolic, and epithelial homeostasis pathway.

---

### 5. Human PK, Bioavailability (%F) & Unbound Exposure vs. Predicted Affinity
- **Oral Absorption & Disposition:** Orally absorbed in humans (`Tmax ~4–6 h`) with a very long terminal half-life (`t1/2 ~60–80 h`) and `1.5–2`-fold steady-state accumulation (`PMID:22025163` / clinical PK reports). Exact absolute human oral bioavailability (`%F`) and exact unbound plasma `Cmax` values at the `60 mg` QOD MTD were not publicly disclosed in the retrieved PubMed abstracts.
- **Plasma Protein Binding:** High (`>90%` bound), leaving `<10%` unbound free fraction.
- **Clinical Dosing Schedules:** Continuous daily dosing was poorly tolerated due to cumulative toxicity; trials used intermittent **60 mg every other day (QOD)** (MTD in `PMID:22025163`) or **135–200 mg once weekly (QW)**. At `60 mg QOD`, pharmacodynamic AKT suppression was already confirmed in tumor biopsies (`pSer473-AKT` reduction, `P = 0.015`) and hair follicles (`PMID:22025163`), demonstrating that clinical exposures sit squarely in the AKT-inhibitory window rather than an `EPHX2`-selective regime.

---

### 6. Clinical Safety & Why It Fails Aging Repurposing
In the landmark Phase I trial of MK-2206 (`PMID:22025163`, `n = 33` advanced solid tumor patients, 30–90 mg QOD):
- **Dose-Limiting Toxicities (DLTs):** **Skin rash** and **stomatitis** established `60 mg QOD` as the MTD.
- **Common Drug-Related Toxicities:** **Skin rash (`51.5%`)**, **nausea (`36.4%`)**, **pruritus (`24.2%`)**, **hyperglycemia (`21.2%`)** (accompanied by reversible hyperinsulinemia / elevated C-peptide from on-target AKT metabolic blockade), and **diarrhea (`21.2%`)**.
- **Clinical Development Status:** Evaluated strictly in oncology settings (`NCT01480154`, `NCT01235897`, `NCT01248247`, plus withdrawn `NCT01249105` and terminated `NCT01319539`; class safety reviewed in `PMID:39216745`) and largely deprioritized due to its narrow therapeutic index.

**Conclusion:** Despite a strong unvalidated docking score (`-11.914 kcal/mol`) against `EPHX2` (`UniProt:P34913`), MK-2206 (`CHEMBL1079175`) is a cytotoxic/cytostatic oncology pan-AKT inhibitor (`IC50 = 8–65 nM`) with severe on-target toxicities (maculopapular rash, mucositis/stomatitis, and insulin-pathway hyperglycemia) at its clinical MTD (`60 mg QOD`). It is fundamentally unsafe for chronic or intermittent aging/geroprotective repurposing.