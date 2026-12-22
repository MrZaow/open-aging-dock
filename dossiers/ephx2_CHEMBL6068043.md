# Tier 1 Primary Audit: Balinatunfib (`CHEMBL6068043`) vs. sEH / EPHX2 (`CHEMBL2409`)

## 1. Executive Summary & Regimen Classification
- **Verdict:** `PROMISING_NOVEL`
- **Regimen Fit:** **`CHRONIC_DAILY_CANDIDATE`** *(conditional on enzymatic sEH validation; note that clinical doses also drive near-complete TNFα/TNFR1 blockade, which requires infection and tolerability monitoring)*
- **Candidate:** **Balinatunfib** (SAR441566; `CHEMBL6068043`; PubChem CID `132042903`; CAS `2248726-53-4`; MW `502.5 g/mol`; XLogP `2.7`; QED `0.4396`)
- **Target:** Human Soluble Epoxide Hydrolase (`EPHX2` / sEH; `CHEMBL2409`; UniProt `P34913`)

## 2. Target Novelty & Structural Binding Hypothesis
- **Literature Novelty:** An Europe PMC literature search for `(Balinatunfib OR SAR441566)` yielded `22` total records, of which **`0` hits** co-mention `EPHX2`, `epoxide hydrolase`, or `sEH`. Similarly, ChEMBL37 reports `0` bioactivity records (`chembl_total_nM_records: 0`) and `0` annotated mechanisms for `CHEMBL6068043` on `CHEMBL2409` or any other target.
- **Structural Novelty & Docking Fit:** `max_tanimoto = 0.1515` indicates a scaffold distinct from known ChEMBL EPHX2 inhibitors. Consensus docking against `P34913` yields **`-11.402 kcal/mol`** (`conf1`: `-11.44 kcal/mol`; `conf2`: `-11.364 kcal/mol`) with `13` protein–ligand contacts (`3` polar) engaging core catalytic and active-site residues: `ASP335_A`, `ASP496_A`, `GLN384_A`, `TRP336_A`, `TRP525_A`, `LEU408_A`, `LEU417_A`, `LEU499_A`, `MET419_A`, and `PHE497_A`. Tier 2 MD (`md_verdict: null`) and direct sEH biochemical `IC50`/`Ki` assays remain to be executed.

## 3. Known Pharmacology & Off-Target Considerations
- **Primary Mechanism:** Balinatunfib is a clinical Phase 2 oral allosteric inhibitor of soluble TNFα trimers that stabilizes an asymmetric, receptor-incompetent conformation to selectively block TNFR1 signaling while sparing TNFR2 (`PMID:40537931`, `PMID:40159671`, `PMID:41671079`).
- **Preclinical Potency:** In mouse models, balinatunfib showed TNFα `OCC90 = 16 nM`, `IC50 = 35 nM`, and average free efficacious exposure of `24 nM` (`PMID:40159671`).
- **Pathway Cross-Talk:** Because sEH (`EPHX2`) inhibition elevates anti-inflammatory epoxyeicosatrienoic acids (EETs) while TNFR1 blockade suppresses NF-κB/MAPK inflammation, dual modulation could be synergistic for inflammaging, though primary TNFα target engagement at clinical doses may confound sEH-specific attribution.

## 4. Human Oral Bioavailability, PK & Exposure vs. Predicted Affinity
- **Bioavailability & Absorption:** Absolute human oral `%F` is not numerically disclosed in published FIH results, but preclinical studies demonstrated moderate-to-high oral bioavailability across species, low human hepatocyte clearance, direct intestinal elimination of parent drug, high tissue distribution, and "high fraction unbound" (`fu`; exact human numerical `fu` unpublished) (`PMID:40159671`). In vitro P-gp efflux explains supra-proportional exposure from `20–180 mg`, flattening ≥ `180 mg`. Renal excretion of unchanged drug is low (`Fe0–24 = 9.07%–15.6%`).
- **Food Effect & Half-Life:** Minimal food effect at `200 mg` (`Cmax` geometric mean ratio fed/fasted `1.14`, `123` vs. `138 ng/mL`). Terminal `t1/2z` is `22.5–30.3 h`, reaching steady state in `5.45–5.82 days` (`PMID:40159671`).
- **Human `Cmax` vs. Affinity:** At MW `502.5 g/mol`:
  - **SAD (`20–600 mg` fasted):** `Cmax` ranges from `5.25 ng/mL` (`~10.4 nM`) at `20 mg` to `525 ng/mL` (`~1,045 nM`) at `600 mg` (`PMID:40159671`).
  - **MAD Day 14 (`100 mg QD` to `300 mg BID`):** Steady-state total `Cmax` reaches `161 ng/mL` (`~320 nM`, `Ctrough ~74 nM`) at `100 mg QD`, `547 ng/mL` (`~1,089 nM`, `Ctrough ~762 nM`) at `200 mg BID`, and `982 ng/mL` (`~1,954 nM`) at `300 mg BID`, achieving `95%–100%` sTNFα occupancy (`PMID:40159671`).
  - Even accounting for plasma protein binding (qualitatively high `fu`), clinical plasma concentrations (`320–1,954 nM` total) are well positioned to cover nanomolar-range engagement if `-11.402 kcal/mol` translates to low-nM sEH `Ki`/`IC50`.

## 5. Clinical Safety, Trial Status & Availability
- **Safety & Tolerability:** No QTcF prolongation, Grade ≥3 TEAEs, or SAEs were observed in FIH SAD/MAD (`5–600 mg`) (`PMID:40159671`), with one asymptomatic reversible ALT ≥ 2× ULN event recovering by Day 21. Dedicated Phase 1 cardiac repolarization (`NCT07272629`) and photosafety (`NCT05844735`) trials are `COMPLETED`. In a 4-week Phase 1 psoriasis study at `200 mg BID` (`NCT05453942`, `PMID:41671079`), no serious/severe TEAEs occurred; common TEAEs were dysgeusia (`61.5%` vs. `0%` placebo) and nausea (`19.2%` vs. `0%`).
- **Clinical Development Status:** Phase 2 trials in plaque psoriasis (`NCT06073119`) and rheumatoid arthritis (`NCT06073093`) are `COMPLETED`. Three Phase 2 IBD trials (`NCT07222189` SPECIFI-IBD-LTS, `NCT06867094`, `NCT06637631`) were `TERMINATED` explicitly due to **"Business decision"**, not safety signals.
- **CAS & Commercial/OTC Status:** CAS `2248726-53-4` is verified (`PubChem CID 132042903`). Balinatunfib is **not approved and not available OTC**; it is an investigational clinical drug supplied only via specialty research chemical vendors (e.g., Selleckchem).