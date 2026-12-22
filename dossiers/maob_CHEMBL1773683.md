### Executive Summary & Regimen Fit
- **Candidate:** **Ezutromid** (SMT C1100; `CHEMBL1773683`; PubChem `CID:25109292`; `CAS:945531-77-1`)
- **Target:** Monoamine oxidase B (MAO-B, `CHEMBL2039`)
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit:** `INTERMITTENT_PULSE_ONLY` *(not suitable as a `CHRONIC_DAILY_CANDIDATE` due to repeat-dose metabolic auto-clearance, high `2500 mg BID` + full-fat milk burden, and chronic AhR/HDAC6 off-target engagement; not `REJECTED_CLINICAL_SAFETY` as Phase 1/2 trials showed mild AEs without clinical DILI).*

---

### 1. Structural Docking & PubMed Novelty
- **In Silico Docking (`CHEMBL2039`):** Consensus score `-11.519 kcal/mol` (`conf1: -11.588`, `conf2: -11.450 kcal/mol`), forming `16` contacts (`2` polar) with active-site and cofactor residues (`CYS172_A`, `FAD600_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`). Structural similarity to known MAO-B ligands is low (`max_tanimoto = 0.3091`, `QED = 0.5543`).
- **Literature Novelty & Metabolite Precedent:** Pre-fetched PubMed novelty returned `0` direct hits for parent ezutromid as an aging/MAO-B inhibitor, and ChEMBL holds `0` bioactivity records for `CHEMBL1773683` on `CHEMBL2039`. However, Chatzopoulou et al. (*J. Med. Chem.* 2020; `PMID:31599580`) isolated hepatic *1,2-trans*-dihydro-1,2-diol metabolites of ezutromid (notably **DHD1**) and demonstrated via secondary pharmacology profiling that **DHD1 interacts with MAO-B** and adenosine transporters. Wet-lab `IC50`/`Ki` testing is required to distinguish direct parent MAO-B inhibition from metabolite-driven activity (and reversible vs. irreversible FAD-adduct kinetics).

---

### 2. ChEMBL Pharmacology & Off-Target Profile
Among `13` nM-scale ChEMBL records for `CHEMBL1773683`, ezutromid shows potent off-target pharmacology relative to typical CNS exposures:
- **Aryl Hydrocarbon Receptor (AhR, `CHEMBL3201`):** High-affinity antagonist with `Kd = 50.0 nM` (`pChEMBL = 7.30`), identified via chemical proteomics as the primary target driving utrophin transcriptional upregulation (`PMID:31755636`).
- **Utrophin (`CHEMBL4523230`) / `Mus musculus` (`CHEMBL375`):** `EC50 = 110.0 nM` (`pChEMBL = 6.96`), `187.0 nM` (`6.73`), and `1280.0 nM` (`5.89`); murine `EC50 = 910.0–1800.0 nM`.
- **HDAC6 (`CHEMBL1865`):** `IC50 = 527.9 nM` (`pChEMBL = 6.28`).
- **CYP1A2 (`CHEMBL3356`):** `IC50 = 5400.0 nM` (`5.4 µM`; `pChEMBL = 5.27`).
- **Physicochemical & Solubility Liabilities (`CHEMBL2362975`):** `MW = 337.4 g/mol`, `XLogP = 4.3`, `3` rotatable bonds; aqueous solubility is very poor (`1000–3000 nM` / `1–3 µM`).

---

### 3. Human PK, Oral Bioavailability (%F), and Unbound Cmax vs. Affinity
- **Oral Absorption & Formulation:** Ezutromid is orally bioavailable but dissolution-limited, requiring a microfluidized aqueous suspension (F3) and co-administration with food/full-fat milk (`100 mL`), which increased `AUC0-inf` by `4.2-fold` and `Cmax` by `4.8-fold` in healthy volunteers (`PMID:25651188`, `PMID:30650257`). Exact absolute oral `%F` is not established in public trial summaries.
- **Clinical Dosing & Total vs. Unbound Cmax:** In Phase 1 healthy male volunteers (`50–400 mg/kg` single dose; `100–200 mg/kg BID` repeat dose; `PMID:25651188`), `Tmax` was `2–3.5 h` with high inter-subject variability and sub-proportional exposure (8-fold dose increase yielded only `2.4-fold` higher `Cmax`, spanning `~122 to ~531 ng/mL`, i.e., **total plasma Cmax `~0.36–1.57 µM`**). In pediatric DMD Phase 1b/2 (`1250–2500 mg BID`; `PMID:30650257`, `NCT02858362`), steady state was reached in `3–5 days`, but **systemic exposure declined upon repeat dosing** due to extensive hepatic oxidation of the 2-naphthyl group into dihydrodiol metabolites (DHD1/DHD3) whose plasma levels exceed parent drug (`PMID:31599580`).
- **PK/PD Gap:** Exact human unbound fraction (`fu`) and CSF/brain-to-plasma ratio are missing from public datasets. Given `XLogP = 4.3` (high expected plasma protein binding) and total `Cmax ~0.36–1.57 µM` at multi-gram doses, unbound parent `Cmax` is likely in the low-to-mid nanomolar range (near AhR `Kd = 50 nM`), making sustained parent MAO-B occupancy uncertain without measured `IC50`, `fu`, and CNS penetration.

---

### 4. Clinical Safety, Commercial Status & Gaps
- **Trial History & Termination:** Evaluated in Phase 1 healthy adults (`PMID:25651188`), Phase 1 pediatric DMD (`NCT02383511`, `PMID:27055247`), Phase 1b (`PMID:30650257`), and Phase 2 *PhaseOut DMD* (`NCT02858362`, `2500 mg BID` for 48 weeks). `NCT02858362` was **TERMINATED due to lack of efficacy** (failure on MRI muscle and 6-minute walk endpoints), not acute safety or DILI.
- **Safety Profile:** Generally well tolerated across 48 weeks (mostly mild AEs; 1 moderate psychiatric AE of abnormal behavior/mood swings in `PMID:27055247`; baseline ALT/AST/CPK tended to fall). No black-box warning or clinical DILI is reported, though chronic AhR antagonism (`50 nM`), HDAC6 inhibition (`527.9 nM`), CYP1A2 inhibition (`5.4 µM`), and 2-naphthyl bioactivation warrant caution.
- **Commercial / OTC Status:** Confirmed `CAS:945531-77-1`; discontinued clinical candidate, **not FDA/EMA-approved or OTC** (research chemical supply only).
- **Required Next Data:** (1) Biochemical MAO-B vs. MAO-A `IC50`/`Ki` for parent `CHEMBL1773683` and metabolite DHD1; (2) human plasma `fu` and BBB/brain-to-plasma ratio; (3) hERG and repeat-dose hepatotoxicity/AhR safety profiling at target exposure.