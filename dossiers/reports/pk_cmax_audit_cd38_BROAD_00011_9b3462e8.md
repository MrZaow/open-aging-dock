<!-- task_key=pk_cmax_audit:cd38_BROAD_00011 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: 10-Hydroxycamptothecin (`BROAD_00011` / `10-HCPT`) -> CD38 (`cd38_BROAD_00011`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Clinical Status and Pharmacokinetic Profile
- **Identity & Regulatory**: Natural-product-derived topoisomerase I inhibitor (`CHEMBL273862`, `HYDROXYCAMPTOTHECIN`, `max_phase=3.0`, `oral=false`; PubChem `CID 97226`). **OpenFDA returned not found**; **ClinicalTrials.gov returned `8` trials** (including Phase 3 intravesical `NCT07424287` and TACE `NCT02755311`, plus `AR-67` prodrug trials).
- **PK Limitations (`PMID:31990625`, `42361999`, `29378456`)**: Clinical utility is constrained by poor aqueous solubility, rapid lactone-ring hydrolysis at physiological pH, rapid clearance, low oral bioavailability, and P-gp/CYP3A4-mediated efflux (`PMID:29378456`, `42361999`). In rats dosed **`50 mg/kg` PO**, plasma **`Cmax = 91.97 ng/mL` (`252 nM`)** (`125.3 ng/mL` with verapamil, `PMID:31990625`). Quantitative human `Cmax`/`%F`/`fu`/BBB were unreported in retrieved abstracts (`MW 364.36`, `ALogP 1.79`, `PSA 101.65 Å²`).

## 2. ChEMBL Cytotoxicity and Target Assessment
- **On/Off-Target Potency (`CHEMBL273862`, `366` activities)**: **Zero `CD38` bioactivity** in ChEMBL (docking `-10.765 kcal/mol`, `md_verdict: STABLE_BINDER`, `RMSD = 1.624 Å`). Inhibits **human DNA topoisomerase I** (`IC50 = 110 nM`, `pChEMBL = 6.96`) and exhibits **low-nanomolar pan-cellular cytotoxicity**: `A2780 IC50 = 4.0 nM` (`PMID:22959246`), `HepG2 5.4 nM`, `HT-29 8.8 nM`, `COLO 205 9.1 nM` (`PMID:18318465`), `P388 12.0 nM` (`PMID:12565975`), `L1210 18.0 nM` (`PMID:1846923`), `Jurkat 30 nM`, and `HL-60 40 nM` (`PMID:20402524`).

## 3. Audit Conclusion
- Cytotoxic DNA-damaging topoisomerase I poison (`4–40 nM` cell killing, myelosuppression/GI toxicity) with zero CD38 activity is strictly `PK_SAFETY_BLOCK`.