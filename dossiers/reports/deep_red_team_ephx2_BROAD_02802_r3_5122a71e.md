<!-- task_key=deep_red_team:ephx2_BROAD_02802:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

# Deep Red-Team Review: MK-0557 (`BROAD_02802`) for EPHX2 (`CHEMBL2409`)

**Verdict:** `DOWNGRADE_RISK`  
**Candidate:** MK-0557 (`CHEMBL595573` / `CHEMBL4591460`, PubChem CID `11491176`, CAS `328232-95-7` / `935765-76-7`)  
**Target:** Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`)  
**In Silico Consensus:** `-11.51 kcal/mol` (`STABLE_EXPLICIT`)

---

## 1. Novelty & Target Validation Audit
- **PubMed Novelty:** Zero published articles link MK-0557 to `EPHX2` or soluble epoxide hydrolase (`pubmed_novelty: []`, confirmed via E-utilities search). MK-0557 is exclusively characterized clinically as a brain-penetrant **neuropeptide Y5 receptor (NPY5R, `CHEMBL4561`) antagonist** (PMID `17011500`, `17426325`, `17712121`, `17979781`). One recent ML repurposing screen (PMID `42793211`, 2026) also computationally flagged `DB12168` (MK-0557) against IRAK4, underscoring the need for wet-lab validation before trusting virtual potency.
- **ChEMBL Bioactivity on `CHEMBL2409`:** No `EPHX2` assays exist in ChEMBL for `CHEMBL595573` or any structural analog.

## 2. ChEMBL Close-Analog Selectivity (>= 0.70 Tanimoto)
A ChEMBL similarity search at `>= 70%` Tanimoto returned 7 entries (`CHEMBL4591460` and `CHEMBL595573` at 100%, plus 5 analogs from 73.5% to 80.3%):
- `CHEMBL595573` (MK-0557, 100%): `NPY5R` (`CHEMBL4561`) `IC50 = 1.259–1.3 nM`, `Ki = 1.6 nM`; rat `NPY5R` (`CHEMBL2548`) `IC50 = 2.1 nM`.
- `CHEMBL4591460` (100%): Tested only in SARS-CoV-2 screens (`CHEMBL4523582` 7.09% inhibition; `CHEMBL4303835` 0.16% inhibition).
- `CHEMBL2016734` (80.3%): `NPY5R` `Ki = 849.0 nM`.
- `CHEMBL595560` (77.8%): `NPY5R` `IC50 = 2.3 nM`.
- `CHEMBL595790` (76.9%): `NPY5R` `IC50 = 0.92 nM`.
- `CHEMBL2016682` (76.8%): `NPY5R` `Ki = 0.8 nM`.
- `CHEMBL594164` (73.5%): `NPY5R` `IC50 = 2.0 nM`.

**Selectivity Liability:** The entire spiro-isobenzofuran-pyrazole scaffold is tightly optimized for low-nanomolar `NPY5R` blockade. Because MK-0557 engages human `NPY5R` at `Ki = 1.6 nM` and crosses the blood-brain barrier, **100% central NPY5R antagonism is an unavoidable off-target pharmacology risk** at any systemic dose capable of engaging `EPHX2`. Mandatory `EPHX2` enzymatic IC50 plus `NPY5R` counter-screening is required.

## 3. Patent / Freedom-to-Operate (FTO) & Prior Art
- **Composition of Matter:** Original Merck/Banyu patent disclosures covering this spirocyclic NPY5R antagonist series (`WO0114376` / `US6514979`, early-2000s filings) have reached or passed standard 20-year statutory expiration, eliminating core composition-of-matter barriers.
- **Method-of-Use / Prior Art:** Secondary patent filings cover obesity combinations (e.g., with orlistat) and exploratory oncology claims, but **no `EPHX2`/`sEH` or geroprotective prior art or patent blocks** were identified. FTO is favorable (`PATENT_BLOCK` not warranted).

## 4. Oral Bioavailability, Clinical PK & Dose Realism
- **Physicochemical & Preclinical PK:** `MW = 406.42`, `XLogP = 2.6` (`ALogP = 3.60`), `PSA = 86.11`, `HBD = 1`, `HBA = 6`, `RTB = 3` (0 Lipinski violations, `QED = 0.67`). ChEMBL preclinical data show low-to-moderate hepatocyte clearance (`9.0 mL/min/kg`), passive LLC-PK1 permeability (`ratio = 1.05–1.74`), and rat CNS penetration (`1.59 uM` uptake; `2.15 nmol/g` brain; `0.152 uM` CSF).
- **Clinical Dosing & Bioavailability Gap:** Orally active in humans at **1 mg/day** (established via PET brain receptor occupancy and 12-week dose-ranging in PMID `17011500`; tested across 5 completed Merck trials including Phase 3 `NCT00092859` and `NCT00092872`, and Phase 2 `NCT00533598`, `NCT00533481`, `NCT00482430`). No specialized delivery (liposomal/phytosome/sublingual) was required for oral CNS activity. **However**, exact human `%F`, first-pass glucuronidation/sulfation fraction, `t1/2`, and unbound plasma `Cmax` at 1 mg/day are **not disclosed in open peer-reviewed literature** (and ChEMBL `oral` metadata is marked `False` due to program discontinuation). Consequently, unbound systemic exposure relative to the predicted `-11.51 kcal/mol` affinity cannot yet be quantitatively verified.

## 5. Safety, Toxicity (AMES/hERG/DILI/QT) & Regimen Classification
- **Off-Target & Ion Channel (hERG/QT):** Broad safety pharmacology profiling reported no significant activity across ~180 receptors, enzymes, and ion channels up to `1 uM`, and `NPY5R` selectivity >7,500-fold over other NPY subtypes, suggesting low intrinsic hERG/QT liability. ChEMBL cytotoxicity readouts (`HEK-293T`, `U2OS`, `Fibroblast`) show `0.0` growth suppression; `black_box_warning = 0`.
- **DILI & Clinical Tolerability:** Across 52-week randomized trials (`n = 1,661` in PMID `17011500`; `n = 359` randomized post-VLCD in PMID `17426325`) and 24-week combination trials (`n = 497` in PMID `17712121`), MK-0557 (1 mg/day) was generally well tolerated with no reported clinical DILI or serious safety termination signals; development was halted strictly for lack of meaningful weight-loss efficacy (~1.1–1.6 kg vs placebo). Formal AMES and ICH S7B hERG IC50 reports are not publicly archived and remain a confirmatory gate.
- **Regimen Classification:** `CHRONIC_DAILY_CANDIDATE` (based on 52-week daily oral human tolerability at 1 mg/day), conditional on de-risking central NPY5R antagonism and verifying peripheral `EPHX2` potency.

## 6. Lab & OTC Access
- **CAS & Availability:** CAS `328232-95-7` (free base; `935765-76-7` also associated in PubChem). Available from specialty chemical vendors (e.g., Cayman Chemical, MedChemExpress) for research use.
- **Regulatory/Generic Status:** Discontinued investigational compound; **not** FDA/EMA-approved, **not** OTC, and **not** available as a low-cost pharmacy generic.

---

## Gate Recommendations
1. Run recombinant human `EPHX2` (`sEH`) biochemical IC50 alongside a human `NPY5R` (`Ki = 1.6 nM`) selectivity counter-screen.
2. Obtain or measure human unbound plasma `Cmax` / `fu,p` at 1 mg/day (and AMES / GLP hERG IC50) to confirm whether peripheral `EPHX2` engagement is achievable without CNS `NPY5R` saturation.