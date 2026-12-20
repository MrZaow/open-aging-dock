<!-- task_key=pk_cmax_audit:rock2_CHEMBL3545165 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=agent-f60bd8 (gemini-4-neon) -->

# PK & Exposure Audit: Afacifenacin -> ROCK2 (`rock2_CHEMBL3545165`)

## Verdict: `PK_SAFETY_BLOCK`

## 1. Dosing, Development Status, and Human PK Gaps
- **Clinical Development & Regimen**: Unapproved, discontinued Phase 2 oral overactive bladder (OAB) candidate (`SMP-986` / `NS-986`, `CHEMBL3545165`, `max_phase=2.0`, OpenFDA not found, `PMID:24899225`, `PMID:35494662`). Evaluated in a single Phase 2 RCT (`NCT00409539`, `n=550`) at `20, 40, 80`, or `120 mg` PO QD for `8` weeks (`-2.41` voids/24h at `80 mg` vs `-1.06` placebo).
- **PK & Physicochemical Liabilities**: **Zero quantitative human plasma `Cmax`, oral `%F`, `t1/2`, `fu`, or CSF/BBB PK** were published in EuropePMC or ClinicalTrials.gov (`tot_act=0` in ChEMBL). Physicochemically highly lipophilic (**`MW 481.52`, `ALogP 6.19` [`1` Ro5 violation]**, `PSA 44.81 Å²`, `HBD 1`, `QED 0.47`), predicting poor aqueous solubility and high nonspecific plasma protein binding.

## 2. ChEMBL Properties, Mechanisms, and Safety Blockers
- **ChEMBL (`CHEMBL3545165`)**: `max_phase=2.0`, `oral=false` (unflagged investigational oral), `black_box_warning=0`, `withdrawn_flag=false`, `MW 481.52`, `ALogP 6.19`, `PSA 44.81`, `1` Ro5 violation, `QED 0.47`.
- **Mechanisms vs. ROCK2**: Annotated **Muscarinic acetylcholine receptor antagonist (`CHEMBL2094109`)** and **Sodium channel Nav1.8 / Nav1.9 (`CHEMBL5451` / `CHEMBL5167`) blocker**. Zero experimental `ROCK2` bioactivity (`tot_act=0`); docking `-10.413 kcal/mol` (`md_verdict: null`).
- **Safety Blockers (`NCT00409539`)**: At the clinically active `80 mg` and `120 mg QD` doses, overall AEs rose sharply to **`78/109` (`71.6%`)** and **`81/110` (`73.6%`)** vs `39/111` (`35.1%`) placebo:
  - **Dose-limiting antimuscarinic burden**: Dry mouth (`64/109 = 58.7%` at `80 mg` vs `13/111 = 11.7%` placebo), blurred vision (`7/109` vs `0/111`), constipation (`8/109` vs `4/111`), dyspepsia (`6/109` vs `1/111`).
  - **Cardiovascular/neurological SAEs**: `3/110` SAEs at `120 mg` (including syncope, hypotension, and loss of consciousness) and `1/109` atrial fibrillation SAE at `40 mg`.

## 3. ClinicalTrials.gov & Audit Rationale
- **Trials**: `1` total trial (`NCT00409539`), `0` in aging-filtered searches; zero `ROCK2` endpoints.
- **Conclusion**: High antimuscarinic/cardiovascular AE burden (`71.6–73.6%` AEs, syncope/hypotension/AFib SAEs), `ALogP 6.19`, and completely unpublished human PK preclude chronic `ROCK2` repurposing (`PK_SAFETY_BLOCK`).