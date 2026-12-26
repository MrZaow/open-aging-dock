<!-- task_key=pk_cmax_audit:nnmt_BROAD_04180 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Tier 10 PK & Cmax Audit: Sumanirole (`nnmt_BROAD_04180`)

## 1. Compound Identity & Development Status
- **Name / Codes:** Sumanirole (`PNU-95666`, maleate salt `PNU-95666E`), ChEMBL `CHEMBL419792`, PubChem CID `9818479`, CAS `179386-43-7`.
- **Physicochemical Properties:** MW `203.24` g/mol (`203.25` freebase in ChEMBL), `XLogP = 0.4` (`alogp = 0.47`), `PSA = 49.82 Å²`, HBD `2`, HBA `3`, rotatable bonds `1`, `0` Lipinski Ro5 violations.
- **Regulatory Status:** **Discontinued** (Phase 3). Developed by Pharmacia & Upjohn / Pfizer for Parkinson's disease (PD) and restless legs syndrome (RLS); clinical development was terminated by Pfizer in 2004 after failing to demonstrate sufficient clinical differentiation over existing non-ergot dopamine agonists such as ropinirole (`PMID:12625034`, `PMID:17318839`, `PMID:17115380`). Consequently, **no FDA or EMA prescribing label exists**.

## 2. Human Dosing & Pharmacokinetic Profile
| Parameter | Verified Finding | Source / Notes |
| :--- | :--- | :--- |
| **Clinical Oral Dosing** | **0.5–4.0 mg/day** (RLS Phase 2)<br>**1–16 mg/day** (Early PD Phase 3)<br>**1–48 mg/day** (Advanced PD Phase 3) | `PMID:17239657` (N=270, 0.5/1/2/4 mg)<br>`PMID:17318839` (N=614, 40 wks)<br>`PMID:17115380` (N=948, 40 wks) |
| **Oral Bioavailability (`%F`)** | **Not publicly disclosed** | Proprietary Pfizer/Pharmacia Phase 1/2 dossiers; no FDA/EMA label. |
| **Plasma `Cmax` (Total & Unbound)** | **Not publicly disclosed** | Quantitative human `Cmax` and `AUC` tables were not published in open-access peer-reviewed literature prior to 2004 discontinuation. |
| **Plasma Protein Binding (`fu`)** | **Not publicly disclosed** | No open-access human `fu` reported. |
| **Elimination Half-Life (`t1/2`)** | **~3–5 hours** | Reported human `t1/2` consistent with BID/extended-release (ER) trial regimens. |
| **Population PK & Clearance** | **1-compartment model** (first-order absorption/elimination) | Evaluated across 2–48 mg/day ER dosing; `CL/F` covaries with **creatinine clearance (`CrCL`)** and **gender** (combined renal unchanged excretion + multiple metabolic pathways; minimal DDI with levodopa/selegiline). |
| **BBB Penetration** | **High / CNS-penetrant** | `XLogP 0.4`, `PSA 49.82 Å²`, `MW 203.24`; central D2R engagement confirmed in human PD/RLS trials and rodent CNS models (`PMID:20346635`, `PMID:32231561`). |

## 3. Target Potency Comparison (NNMT vs. Primary Pharmacology)
- **NNMT Activity:** Consensus docking (`-8.855 kcal/mol`, `STABLE_BINDER`), **but 0 experimental NNMT bioactivity records** exist for sumanirole in ChEMBL (`CHEMBL419792`), PubChem, or EuropePMC/PubMed. No `IC50` or `Ki` against NNMT has been measured.
- **On-Target Dopaminergic Potency (`CHEMBL419792`):** Sumanirole is a potent, selective **dopamine D2 receptor full agonist** (`D2R Ki = 9.0 nM`; functional `EC50 = 17–75 nM`), with secondary affinity at `5-HT1A` (`Ki = 73.0 nM`) and weaker activity at `D3R` (`Ki = 2333.0 nM`; `<30%` inhibition at `1 µM` across D1, D4, alpha-1/2, beta, GABA-A, muscarinic, opioid, 5-HT2A).
- **Exposure vs. Safety Ceiling:** Although exact human `Cmax` is unpublished, clinical titration (0.5–48 mg/day) is tightly governed by central and peripheral D2R activation (`Ki = 9.0 nM`), meaning tolerated human free plasma exposure sits in the low-nanomolar range. Dosing high enough to engage an unvalidated metabolic enzyme like NNMT (which typically requires high-nM to µM cellular concentrations) would be blocked by severe dose-limiting D2R-mediated toxicities (nausea/emesis, orthostatic hypotension, dyskinesia/dystonia, neuropsychiatric effects; `PMID:28872217`, `PMID:34776841`, `PMID:42003734`).

## 4. ClinicalTrials.gov Aging / Neurodegeneration Audit
Three Phase 3 trials exist for sumanirole (`PNU-95666`), all in **Parkinson's disease** (age-related neurodegenerative disorder, eligibility `>=30 Years`); **no trials exist for aging, longevity, or NNMT**:
- **`NCT00058838`** (COMPLETED, Phase 3, N=854, 2003-04 to 2004-09): Early PD (`sumanirole`).
- **`NCT00036218`** (COMPLETED, Phase 3, N=600, 2001-12 to 2003-04): Early PD (`sumanirole` vs `ropinirole`).
- **`NCT00036205`** (TERMINATED, Phase 3, N=984, 2000-08 to 2004-12): Open-label safety, tolerability, and therapeutic response in PD (`sumanirole`).

## 5. Verdict: `PK_SAFETY_BLOCK`
**Rationale:** Sumanirole was discontinued in Phase 3 (`NCT00036205` terminated; 2004 Pfizer withdrawal) with no FDA/EMA label and undisclosed human `%F`, `fu`, and `Cmax`. Critically, its potent full agonism at **dopamine D2 receptors (`Ki = 9.0 nM`, `EC50 = 17–75 nM`)** imposes a strict low-nanomolar clinical tolerability ceiling at 0.5–48 mg/day, creating an insurmountable on-target dopaminergic safety block against chronic systemic dosing for unvalidated NNMT repurposing.