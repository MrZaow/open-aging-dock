# Primary Audit: Setileuton (`CHEMBL2105653`) against Monoamine Oxidase B (`CHEMBL2039`)

## 1. Executive Summary & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` geroprotective repurposing)*
- **Rationale:** Setileuton (`MK-0633`, CAS `910656-27-8`) is a discontinued Phase 2 5-lipoxygenase (`5-LO`) inhibitor (`CHEMBL215`, `IC50 = 65.0 nM`). Although computationally docked to Monoamine oxidase B (`MAO-B`, `CHEMBL2039`, UniProt `P27338`) at `-11.78 kcal/mol`, it has zero experimental MAO-B activity data and **failed Phase 2 clinical development due to dose-dependent elevations in serum AST and ALT transaminases** (`PMID: 21945511`; `NCT00404313` terminated).

---

## 2. Structural & Target Novelty (PubMed / ChEMBL)
- **Target:** Human Monoamine oxidase B (`MAO-B`, `CHEMBL2039`, UniProt `P27338`).
- **Docking & Pocket Profile:** Consensus affinity `-11.78 kcal/mol` (`conf1 = -12.318 kcal/mol`, `conf2 = -11.243 kcal/mol`), `17` ligand-protein contacts (`1` polar), engaging substrate/cofactor pocket residues `FAD600_A`, `CYS172_A`, `GLN206_A`, `ILE198_A`, `ILE199_A`, `ILE316_A`, `LEU164_A`, `LEU167_A`, `LEU171_A`, and `PHE103_A`. No MD refinement has been run (`md_verdict: null`), and structural similarity to known MAO-B binders is low (`max_tanimoto = 0.3151`; `QED = 0.3142`).
- **Literature Novelty:** **High computational novelty, zero experimental validation.** Literature searches across EuropePMC/PubMed (`("setileuton" OR "MK-0633") AND ("monoamine oxidase" OR "MAO-B" OR "MAOB")`) yield no experimental MAO-B binding or inhibition assays (the two co-mention hits, `PMID: 32374074` and `PMID: 30192523`, are an *in silico* SARS-CoV-2 Mpro screen and a metalloenzyme review). While coumarin and 1,3,4-oxadiazole moieties are recognized MAO-B pharmacophores, setileuton itself was engineered exclusively as a `5-LO` inhibitor (`PMID: 24900191`).

---

## 3. ChEMBL Pharmacology & Off-Target Liability
ChEMBL records `3` quantitative bioactivity measurements for `CHEMBL2105653`:
1. **Polyunsaturated fatty acid 5-lipoxygenase (`CHEMBL215`, `ALOX5`):** `IC50 = 65.0 nM` (`pChEMBL = 7.19`) — potent primary pharmacological target (`PMID: 24900191`).
2. **Cytochrome P450 3A2 (`CHEMBL3324`, rat):** `Km = 2200.0 nM` (`2.2 uM`).
3. **Cytochrome P450 1A1 (`CHEMBL2922`):** `Km = 6000.0 nM` (`6.0 uM`).

- **Polypharmacology / On-Target Dominance:** Any realistic systemic dose will potently suppress systemic leukotriene biosynthesis (`LTB4` and cysteinyl leukotrienes) via `65.0 nM` `5-LO` inhibition (`PMID: 21945511`), creating major confounding off-target immunomodulatory/eicosanoid effects even before establishing whether micromolar or nanomolar `MAO-B` inhibition occurs.
- **hERG:** Medicinal chemistry optimization specifically reduced hERG potassium channel affinity relative to earlier series (`PMID: 24900191`), though quantitative hERG `IC50` is not deposited in ChEMBL.

---

## 4. Human Pharmacokinetics, Metabolism & Exposure Margin
- **Physicochemical Properties:** PubChem CID `11856170`, MW `463.39` g/mol (`C22H17F4N3O4`), `XLogP = 3.8` (ChEMBL `ALogP = 4.75`), `PSA = 101.39` Å², `HBD = 2`, `HBA = 7`, `6` rotatable bonds. High PSA (`>100` Å²) and MW (`463.4`) also limit passive CNS/BBB penetration needed for brain `MAO-B` engagement.
- **Oral Bioavailability & Clinical Dosing:** Demonstrated oral bioavailability in preclinical dog PK/PD models (`PMID: 24900191`) and evaluated orally in 6 human ClinicalTrials.gov studies (`NCT00404313`, `NCT00418613`, `NCT00421278`, `NCT00646789`, `NCT00751413`, `NCT00768170`) at `10 mg`, `50 mg`, and `100 mg` once daily in adults, and `50 mg` single dose in adolescents (`NCT00646789`).
- **Missing Unbound Cmax / %F:** Exact human oral `%F` and unbound plasma `Cmax` are **not publicly disclosed** in PubMed abstracts or ClinicalTrials.gov results, preventing quantitative unbound `Cmax` vs. predicted `MAO-B` affinity comparison.
- **Metabolic Liability:** In rat, dog, and human liver microsomes, setileuton undergoes cytochrome P450-mediated oxidative ring-opening of its 1,3,4-oxadiazole ring (incorporating molecular oxygen, `+18 Da`, primarily via `CYP1A2` in rat cDNA-expressed P450s) to form metabolite **M5**, alongside slow chemical hydrolysis (`PMID: 21325431`).

---

## 5. Clinical Safety & Regulatory / Commercial Status
- **Hepatotoxicity / DILI Signal (Disqualifying):** In the Phase 2 randomized, double-blind chronic asthma trial (`NCT00404313`, `10 mg`, `50 mg`, `100 mg` QD for 6 weeks; `PMID: 21945511`), although `100 mg` improved `FEV1` (`0.20 L` vs. `0.13 L` placebo, `p = 0.004`), **MK-0633 caused a dose-dependent increase in elevated AST and ALT transaminases**. Optional 18- and 34-week extension periods were **terminated** after main-period unblinding (`NCT00404313` status: `TERMINATED`), and investigators concluded the benefit-risk ratio did not support clinical utility (`PMID: 21945511`).
- **COPD Phase 2 Failure:** In a 12-week Phase 2 COPD trial (`NCT00418613`, `N = 266`, `100 mg` QD; `PMID: 20970976`), MK-0633 failed the primary trough `FEV1` endpoint (`0.015 L` vs. `0.0002 L` placebo, `p = 0.556`).
- **Commercial / OTC Availability:** CAS `910656-27-8` is verified. Setileuton is a **discontinued investigational drug** (not FDA/EMA approved, not available OTC or clinically) and is sold solely as a research tool compound by specialty chemical suppliers.