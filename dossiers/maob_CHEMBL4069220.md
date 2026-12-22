## Executive Summary & Regimen Classification

- **Verdict / Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** (Neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY` is viable for aging/MAO-B repurposing).
- **Candidate:** **DNDI-0690** (`CHEMBL4069220`, PubChem `CID:137634027`, CAS `2097881-13-3`, MW `370.3 g/mol`, XLogP `3`, QED `0.5057`).
- **Target:** **Monoamine oxidase B (MAO-B)** (`CHEMBL2039`).
- **Rationale:** Despite strong consensus docking (`-11.517 kcal/mol`) and structural novelty (`max_tanimoto = 0.2209`), DNDI-0690 is a discontinued 7-substituted 2-nitroimidazooxazine antiparasitic candidate whose clinical development was **terminated by DNDi** after a 10-day Phase 1 multiple-ascending dose (MAD) study produced unexplained biological/laboratory abnormalities in healthy volunteers. It also carries a measurable **hERG cardiac liability** (`IC20 = 0.8 µM`, `IC50 = 10.29 µM`) overlapping with achievable oral plasma concentrations, and lacks any experimental MAO-B `IC50`/`Ki` validation.

---

## 1. Computational Binding & Target Novelty (MAO-B / `CHEMBL2039`)

- **Docking & Interaction Profile:** Consensus binding energy of **`-11.517 kcal/mol`** (conformer 1: `-11.822 kcal/mol`; conformer 2: `-11.212 kcal/mol`), `13` protein-ligand contacts (`3` polar) engaging the MAO-B substrate/cofactor cavity (`FAD600_A`, `CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU171_A`, `PHE168_A`, `PHE343_A`). Molecular dynamics (`md_verdict`) has not been run (`null`).
- **PubMed & ChEMBL Novelty:** Zero PubMed publications link DNDI-0690 (`CHEMBL4069220`) to MAO-B (`CHEMBL2039`) or aging indications. Its established mechanism is antileishmanial activity mediated by parasitic nitroreductase (NTR) bioactivation (`PMID:31262757`, `PMID:33268145`). Broad preclinical off-target screening showed no `>50%` inhibition across tested receptors/enzymes/ion channels up to `10 µM`, though direct MAO-B `IC50`/`Ki` data are not publicly available (ChEMBL API queries timed out during audit).

---

## 2. Human Oral PK, Bioavailability & Plasma Exposure vs. Affinity

- **Oral Absorption & Tissue Distribution:** Orally active in rodents and humans. In mice (`50 mg/kg` PO), unbound drug rapidly distributes from plasma into peripheral tissues (`fAUC0-6h,skin / fAUC0-6h,blood > 80%`, `t1/2 > 4 h`; `PMID:31262757`). Exact human absolute oral bioavailability (`%F`) and human plasma protein binding (`fu`) percentages are not disclosed in public Phase 1 summaries (no IV arm in `NCT03929016`).
- **Human Phase 1 SAD Exposure (`NCT03929016`):** Completed single oral dose escalation in healthy volunteers (`10, 30, 150, 400, 1200, and 3600 mg` capsules; `Tmax` `1.5–4 h`; food increases `Cmax` and `AUC`).
  - **10 mg fasted:** geometric mean total `Cmax` = **`173 ng/mL`** (`0.467 µM` / `467 nM`).
  - **3,600 mg fasted:** geometric mean total `Cmax` = **`2,560 ng/mL`** (`6.91 µM` / `6,913 nM`), showing sub-proportional absorption at high doses.
- **PK/PD Gap:** While total human `Cmax` reaches `0.47–6.91 µM`, unbound brain `Cmax` in humans is unverified and no experimental MAO-B `IC50`/`Ki` exists to establish a target-engagement margin over toxicity.

---

## 3. Clinical Safety, Cardiac Liability & Discontinuation

- **Phase 1 MAD Failure & Program Termination:** Although single oral doses in `NCT03929016` were tolerated, a subsequent **Phase 1 MAD study (5–10 consecutive days)** revealed **temporary biological abnormalities** in participants dosed for 10 days. Follow-up *in vitro* mechanistic studies failed to fully elucidate or predict the frequency/severity of these findings, prompting **DNDi to terminate clinical development of DNDI-0690**.
- **hERG Liability:** GLP whole-cell patch-clamp assays in HEK293 cells measured **hERG `IC50 = 10.29 µM`** and **`IC20 = 0.8 µM` (`800 nM`)**—overlapping with human oral total `Cmax` at higher doses (`6.91 µM`). This cardiac risk specifically motivated medicinal chemistry backup efforts to reduce hERG inhibition (`PMID:33268145`, `PMID:33603975`).
- **Preclinical Toxicology:** Negative in mini-Ames and *in vitro* micronucleus (IVMN) genotoxicity screens; 14-day GLP rat NOAEL was `250 mg/kg`. However, the unexplained 10-day human MAD abnormalities and nitroimidazooxazine reactive-metabolite class alert preclude chronic or repeated longevity dosing.

---

## 4. CAS Verification & Commercial Status

- **CAS:** `2097881-13-3` (verified via PubChem `CID:137634027` and biochemical vendor catalogs).
- **Availability:** **Not an approved drug and not available OTC.** Available strictly as a preclinical research reagent from specialty chemical suppliers (e.g., MedChemExpress).
- **Literature Cited:** `PMID:31262757`, `PMID:33268145`, `PMID:33603975`, `PMID:40568808`, `NCT03929016`, `CHEMBL4069220`, `CHEMBL2039`.