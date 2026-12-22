# Tier 1 Primary Audit: Liafensine (`CHEMBL2364614`) vs. Soluble Epoxide Hydrolase (`EPHX2` / `CHEMBL2409`)

## 1. Executive Summary & Regimen Fit
- **Verdict**: `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit**: **`CHRONIC_DAILY_CANDIDATE`** (pharmacokinetically suited for once-daily oral dosing based on Phase 1/2 clinical data with a 34 h half-life and benign tolerability at 1–2 mg QD, **pending** experimental EPHX2 validation and resolution of potent monoamine transporter off-target pharmacology).
- **CAS & Commercial Availability**: **CAS `1198790-53-2`** (PubChem `CID:58212050`, synonyms: BMS-820836, DB104). Investigational Phase 2 drug (not FDA/EMA-approved, **not available OTC**); commercially supplied strictly as a research chemical.

---

## 2. Target Engagement & Structural Novelty
- **Target**: Human Bifunctional epoxide hydrolase 2 / sEH (`EPHX2`, `CHEMBL2409`, `UniProt:P34913`).
- **Docking & Contact Profile**: Consensus score **`-11.684 kcal/mol`** (`conf1`: `-11.818 kcal/mol`; `conf2`: `-11.550 kcal/mol`) with **10 pocket contacts (3 polar)** directly engaging catalytic triad/oxyanion-stabilizing residues (`ASP335_A`, `TYR383_A`, `TYR466_A`) alongside hydrophobic tunnel residues (`PHE267_A`, `LEU408_A`, `LEU417_A`, `MET419_A`, `PHE497_A`, `VAL498_A`, `TRP525_A`).
- **Novelty**: High scaffold novelty against known sEH ligands (`max_tanimoto = 0.1605`); lacks canonical urea/amide sEH pharmacophores.
- **PubMed / Literature Novelty**: **Completely novel** for EPHX2. PubMed/Europe PMC searches for `(liafensine OR BMS-820836) AND (EPHX2 OR "epoxide hydrolase")` yield zero experimental or clinical studies linking liafensine to sEH (1 tangential conference abstract compendium `PMC6863381` with no compound-target link).
- **Gap**: No molecular dynamics (`md_verdict: null`) or biochemical sEH `IC50`/`Ki` data exist.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Liafensine is a potent, brain-penetrant **triple monoamine reuptake inhibitor (SNDRI)** (`PMID:28731336` / `CHEMBL4219032`) with single-digit nanomolar potency across all three human monoamine transporters:
- **SERT (`CHEMBL228`)**: `IC50 = 1.1 nM` (`pChEMBL = 8.96`)
- **DAT (`CHEMBL238`)**: `IC50 = 5.7 nM` (`pChEMBL = 8.24`)
- **NET (`CHEMBL222`)**: `IC50 = 8.8 nM` (`pChEMBL = 8.06`)

**Selectivity Risk**: In humans, a 3 mg oral dose achieves **82.0% SERT occupancy** (`CHEMBL4219032`, `PMID:28731336`). Repurposing liafensine for aging via EPHX2 inhibition faces a major pharmacological hurdle: unless liafensine inhibits sEH at sub-nanomolar concentrations (`< 1 nM`), any dose yielding target engagement will cause substantial SERT/DAT/NET blockade and unintended CNS psychotropic effects.

---

## 4. Pharmacokinetics, Oral Bioavailability & Exposure Margin
- **Physicochemical Profile**: MW `366.47 g/mol`, `XLogP = 3.7`, `PSA = 55.04 Å²`, HBD `1`, HBA `4`, rotatable bonds `2`, `0` Lipinski Ro5 violations, `QED = 0.5691`.
- **Human PK & Dosing**: Evaluated orally in Phase 1 SAD/MAD (`NCT00964912`, `NCT00892840`, `NCT01396252`, up to 5 mg single / 4 mg multiple daily) and Phase 2/2b trials (`0.25–2 mg QD`; `1 mg` and `2 mg QD` in `NCT05113771`). Exhibits `Tmax = 5.0 hr` (~5–7 h), long elimination half-life `T1/2 = 34.0 hr` (longer in elderly), minimal food effect on Cmax/AUC, and primary `CYP3A4` metabolism with low CYP/P-gp DDI liability at therapeutic exposures.
- **Unbound Plasma Cmax vs. Affinity Gap**: Total plasma `Cmax` at 1–2 mg QD is reported in the **low ng/mL range** (consistent with low-nM total plasma levels), but exact peer-reviewed **human absolute oral bioavailability (`%F`)**, steady-state **total/unbound `Cmax`**, and **plasma protein binding (`fu`)** are not publicly disclosed in ChEMBL/PubMed/ClinicalTrials.gov summaries. Consequently, unbound exposure at 1–2 mg QD cannot yet be quantitatively benchmarked against an experimentally measured sEH `IC50`/`Ki`.

---

## 5. Clinical Safety Profile
- **Trial Track Record**: Completed Phase 1 (`NCT00892840`, `NCT00964912`, `NCT01396252`) and Phase 2/2b TRD trials (`NCT01309945`, `NCT01369095`, `NCT05113771`). Long-term Phase 2 extension `NCT01361555` was `TERMINATED` specifically for *"Failure to meet primary endpoint"* (efficacy failure in unselected TRD, not safety). Retrospective GWAS identified the *ANK3* (DGM4) pharmacogenomic biomarker (`PMID:42321177`).
- **ENLIGHTEN Phase 2b Safety (`NCT05113771`, `PMID:40928787`)**: In 189 *ANK3*-positive TRD patients randomized to 1 mg QD, 2 mg QD, or placebo for 42 days, liafensine was well tolerated:
  - **Serious Adverse Events (SAEs)**: `0/65` (`0%`) on 1 mg, `3/64` (`4.7%`) on 2 mg, vs. `2/67` (`3.0%`) on placebo.
  - **AE Discontinuations**: `4.0%` (5 patients pooled liafensine) vs. `14.1%` (9 patients) on placebo.
  - **Systemic/Cardiac Flags**: No FDA black-box warning, DILI signal, hERG/QTc safety termination, or carcinogenicity alert reported in published Phase 1/2 datasets. Typical class AEs (headache, nausea, constipation, mild anxiety) are mild-to-moderate.

---

## 6. Recommended Next Steps
1. **Biochemical Assay**: Measure human recombinant sEH (`UniProt:P34913`) `IC50`/`Ki` to test whether potency is sub-nanomolar (competitive with `1.1–8.8 nM` SERT/DAT/NET inhibition).
2. **Molecular Dynamics**: Run MD stability/binding free-energy check (`md_verdict` currently `null`) on the catalytic pocket pose (`ASP335_A`, `TYR383_A`, `TYR466_A`).
3. **PK Verification**: Obtain human plasma protein binding (`fu`) and exact `1–2 mg` steady-state unbound `Cmax` to evaluate the therapeutic window over monoamine transporter occupancy.