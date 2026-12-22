# Tier 1 Primary Audit: ZK-811752 (BX471) for Monoamine Oxidase B (MAO-B)

## 1. Executive Summary & Regimen Classification
* **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
* **Regimen Fit Classification:** **`INTERMITTENT_PULSE_ONLY`** *(provisional; requires enzymatic MAO-B IC50/Ki, MD stability validation, and human unbound Cmax/BBB data before any chronic daily consideration)*
* **Compound Identity:** **ZK-811752** (synonyms: **BX471**, **BX-471**, **BAY 86-5047**; `BROAD_04769`; PubChem `CID:5311124`; `CHEMBL535607` [HCl salt] / `CHEMBL232656` [free base, Max Phase 2]).
* **CAS & Commercial Status:** Verified CAS **`288262-96-4`** (HCl salt; free base `217645-70-0`). Discontinued Phase 2 investigational drug (Berlex / Schering AG / Bayer); **not FDA/EMA-approved and not available OTC** (research chemical reagent only).

---

## 2. Target Novelty & Structural Docking Profile (MAO-B)
* **Target:** Human Monoamine oxidase B (`CHEMBL2039`, UniProt `P27338`).
* **PubMed & ChEMBL Novelty:** **Novel (0 prior links).** PubMed searches combining `BX471` / `ZK-811752` with `MAO-B` or `monoamine oxidase` returned **0 publications** (`PMID` overlap = 0), and ChEMBL contains **0 bioactivity records** for `CHEMBL232656` or `CHEMBL535607` on `CHEMBL2039`.
* **In Silico Docking & Physicochemical Metrics:**
  * Consensus binding score: **`-11.299 kcal/mol`** (`conf1`: `-11.032 kcal/mol`; `conf2`: `-11.566 kcal/mol`)
  * Structural novelty: **`max_tanimoto = 0.2317`** vs. known MAO-B ligands; **`QED = 0.7309`**; MW `471.3` (HCl salt), `6` rotatable bonds, `LogP = 2.1`, `LogD7.4 = 1.91` (`CHEMBL2362975`).
  * Binding site contacts: `14` total contacts (`4` polar) involving MAO-B cavity/entrance residues (`CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU171_A`, `PHE103_A`, `PHE343_A`, `PRO102_A`, `PRO104_A`).
  * **MD Validation Gap:** `md_verdict`, `md_rmsd_mean_A`, and `md_interaction_kcal` are all `null`.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
* **Primary Validated Pharmacology:** Potent, selective **C-C chemokine receptor type 1 (CCR1, `CHEMBL2413`)** antagonist:
  * Binding affinity: **`Ki = 1.0 nM`**, **`Kd = 1.0 nM`** (`PMID:22931505`, `CHEMBL2176887`); `Ki = 1–5.5 nM` against MIP-1α/RANTES/MCP-3 (`PMID:10748002`).
  * Functional potency: **`IC50 = 0.4–31 nM`** across ChEMBL assays (`CHEMBL1141202`, `CHEMBL1147927`, `CHEMBL1148011`, `CHEMBL1140942`).
* **Selectivity & Other ChEMBL Hits:** >10,000-fold selective over 28 GPCRs (`PMID:10748002`). Weak micromolar ChEMBL hits include GPR35 (`CHEMBL1293267`, `IC50 = 1069.98 nM`), GPR65 (`CHEMBL3714081`, `IC50 = 2373.76 nM`), and FPR3 (`CHEMBL5646`, `IC50 = 3835.13 nM`). Inactive on HDAC6 (`CHEMBL1865`) and SARS-CoV-2 screens.
* **Repurposing Bottleneck:** Because CCR1 antagonism occurs at **`~1–30 nM`**, any systemic exposure high enough to inhibit MAO-B (potency unmeasured) will near-maximally block CCR1-mediated leukocyte chemotaxis.

---

## 4. Human Oral Bioavailability, PK & Unbound Cmax vs. Affinity
* **Preclinical PK:**
  * Dog oral bioavailability **`%F = 60%`** (`CL = 1.7 mL/min/kg`, `T1/2 = 4.0 hr`; `PMID:10748002`, `PMID:17383873`).
  * Rat oral **`%F = 2.0%`** for free base (`CL = 33 mL/min/kg`, `T1/2 = 0.7 hr`, `PMID:17383873`) vs. **`%F = 100%`**, `Cmax = 400 nM`, `T1/2 = 1.9 hr` for HCl salt (`CHEMBL1141202`), reflecting pH-dependent solubility.
  * Cynomolgus monkey: `CL = 8.9 mL/min/kg`, `T1/2 = 0.8 hr` (`PMID:17383873`).
* **Human PK & Unbound Fraction:**
  * Human terminal half-life **`T1/2 = 2.3 hr`** (`PMID:22931505`, `CHEMBL2176887`; up to ~7 hr reported at higher 300 mg doses in Phase 1 summaries).
  * High plasma protein binding: **`PPB = 97.95%`** (`fu ≈ 0.0205`, `CHEMBL612558`).
* **Critical PK/PD Gap:** Exact human oral `%F` and human total/unbound `Cmax` at clinical dosing (**600 mg TID oral** in `NCT00185341`) are not publicly reported in PubMed or ClinicalTrials.gov. Short human `T1/2` (`2.3 hr`), high `PPB` (`97.95%`), pH-dependent solubility, and lack of CNS/BBB exposure data prevent verifying whether unbound brain/plasma `Cmax` reaches putative MAO-B affinity.

---

## 5. Clinical Safety & Tolerability
* **Clinical Trials (Phase 2):**
  * **`NCT00185341`** (Completed Phase 2, Endometriosis-associated pelvic pain): oral **600 mg TID** (1800 mg/day) for 12 weeks vs. placebo (results not posted).
  * **`PMID:17130431`** (Phase 2 RRMS, `n = 105`, 16 weeks oral BX471 vs. placebo): well-tolerated with no significant MRI efficacy benefit vs. placebo (development discontinued for MS).
* **Cardiac / hERG / Cytotoxicity Safety:**
  * **Thorough QTc study (`PMID:19740402`, `n = 74` healthy volunteers):** No meaningful QTc prolongation at therapeutic doses (`QTcF` +2.93 ms, 95% CI 1.00–4.86 ms; `QTcB` +3.30 ms, 95% CI 0.85–5.74 ms vs. +10.26 ms positive control). No hERG (`CHEMBL240`) ChEMBL liabilities recorded.
  * **Cytotoxicity / DILI / Warnings:** No black-box warnings, DILI, or overt cytotoxicity signals in ChEMBL U2OS/Fibroblast/HEK-293T growth assays or Phase 2 human trials. Primary safety caveat for **chronic daily** aging use is sustained **CCR1 immunosuppression** (impaired CCL3/CCL5/CCL8-mediated leukocyte recruitment/host defense), motivating classification as **`INTERMITTENT_PULSE_ONLY`** pending experimental MAO-B `IC50`/`Ki` and human `Cmax,u` verification.