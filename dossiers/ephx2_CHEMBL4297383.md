## Executive Summary: GSK-1521498 (`CHEMBL4297383`) for sEH / EPHX2 (`CHEMBL2409`, UniProt `P34913`)

**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` *(conditional on biochemical EPHX2 IC50/Ki validation and assessment of chronic μ-opioid receptor blockade tolerability; PK supports once-daily dosing, with no severe organ toxicity reported, though Phase 2 efficacy failure led to discontinuation)*

---

## 1. Computational Binding & Target Rationale
- **Docking & Molecular Dynamics:** GSK-1521498 achieved a strong consensus docking score of **-11.902 kcal/mol** (`conf1`: -11.541 kcal/mol; `conf2`: -12.263 kcal/mol) against human sEH (`CHEMBL2409`, UniProt `P34913`). Subsequent MD classified it as a **`STABLE_BINDER`** (`md_rmsd_mean_A`: **0.992 Å**; `md_interaction_kcal`: **-40.07 kcal/mol**).
- **Binding Pocket Footprint:** Forms **12 contacts (5 polar)** engaging core sEH active-site/catalytic residues including **ASP335_A** (catalytic nucleophile), **TRP336_A**, **MET339_A**, **PHE267_A**, **GLN384_A**, **LEU408_A**, **SER412_A**, **LYS495_A**, **PHE497_A**, and **GLY523_A**.
- **Aging Target Relevance (`EPHX2`):** Genetic deletion or pharmacological inhibition of sEH attenuates cellular senescence markers (`p21`, `p16`, `Tp53`, SA-β-gal) and ER stress in aged mouse colon (`PMID:36856748`), and sEH dysregulation is implicated in age-related vascular cognitive decline (`PMID:25261395`).

---

## 2. Novelty & ChEMBL / PubMed Audit
- **Structural Novelty:** Low similarity to known ChEMBL sEH inhibitors (`max_tanimoto`: **0.1923**), lacking the canonical urea/amide pharmacophore of clinical sEH inhibitors such as GSK2256294.
- **Zero Experimental EPHX2 Evidence:** Both ChEMBL37 (`chembl_total_nM_records: 0` across all targets in the public activity endpoint) and PubMed contain **0 experimental records** testing GSK-1521498 against `EPHX2`/sEH or aging/senescence endpoints.
- **Known Primary Pharmacology (Major Off-Target):** GSK-1521498 is a potent, selective orthosteric **μ-opioid receptor (MOPr / `OPRM1`) inverse agonist/antagonist** (`Ki` ≈ **0.74–4.7 nM**, `PMID:24973897`) developed by GlaxoSmithKline for compulsive eating and substance use disorders (`PMID:21610207`, `PMID:23299095`, `PMID:26044906`).

---

## 3. Human PK, Bioavailability (%F) & Exposure vs. Potency Gap
- **Physicochemical & Chemical Identity:** `CID:24737629`, **CAS `1007573-18-3`**, MW **402.4 Da**, `XLogP` **4.9**, 5 rotatable bonds, QED **0.5099**.
- **Clinical Dosing & PK (`NCT00857883`, `NCT00976105`, `NCT01195792`, `NCT01366573`, `NCT01738867`):**
  - Evaluated orally (solution and capsules) at single doses of **10–150 mg** (`PMID:21610207`), **20 mg** (`PMID:23934621`), and repeat once-daily doses of **2, 5, and 10 mg/day** (`PMID:23147384`, `PMID:23245760`).
  - **Absorption & Half-life:** `Tmax` **2–5 h** (range 1–8 h; ~3.9 h at 20 mg); terminal `t1/2` ≈ **20–24 h**, reaching steady state by ~Day 7 with once-daily dosing. Exposure is dose-proportional from 10–150 mg and slightly greater-than-dose-proportional at 2–10 mg QD (`PMID:21610207`).
  - **Human `Cmax` vs. Unbound Gap:** A 20 mg single oral dose yields a geometric mean total plasma **`Cmax` of 118 ng/mL** (~**293 nM** total at MW 402.4). However, **absolute oral bioavailability (`%F`) and human plasma protein binding (`fu`) are not publicly reported** in indexed literature. Given high lipophilicity (`XLogP` 4.9), unbound `Cmax` (`Cmax,u`) is likely in the low-nanomolar range.
  - **CNS Target Engagement Threshold:** Central MOPr occupancy `EC50` is ~**7.10 ng/mL** (~**17.6 nM** total plasma). Consequently, any human exposure capable of engaging sEH will strongly antagonize central μ-opioid receptors (`Ki` 0.74–4.7 nM) unless GSK-1521498 inhibits EPHX2 at sub-nanomolar unbound concentrations.

---

## 4. Clinical Safety, Development Status & Availability
- **Safety Profile:** Generally well tolerated in humans up to **100 mg** single oral dose (`PMID:21610207`), **20 mg + ethanol** (`PMID:23934621`), and **2–5 mg/day for 28–35 days** (`NCT01195792`, `PMID:23147384`). Adverse events were mild-to-moderate and comparable overall to placebo, consisting mainly of GI effects (mild diarrhea, abdominal discomfort, nausea), mild-to-moderate attention impairment, and transient reductions in pressure pain threshold/tolerance at higher doses; no drug-related SAEs, DILI, hERG QT warnings, carcinogenicity signals, or C-SSRS/psychiatric safety flags were reported.
- **Regulatory & Commercial Status:** **Discontinued** from active clinical development after failing to separate from placebo on body weight, fat mass, and binge-eating scores in Phase 2 (`PMID:23147384`). **Not approved and not available OTC**; commercially accessible only as a research reagent (`CAS 1007573-18-3`).

---

## 5. Recommended Next Steps
1. Run an in vitro human recombinant **sEH (`P34913`) enzymatic `IC50`/`Ki` assay** for GSK-1521498 (`CAS 1007573-18-3`).
2. Measure human **plasma protein binding (`fu`)** and hepatic microsomal stability to estimate `Cmax,u / EPHX2 IC50` selectivity over **`OPRM1` (`Ki` 0.74–4.7 nM)**.