# Tier 1 Primary Audit: XO-176 (`CHEMBL6068547`) vs. ROCK2 (`CHEMBL2973`)

## 1. Executive Verdict & Regimen Classification
- **Audit Verdict:** `UNCERTAIN_NEEDS_DATA`
- **Regimen Fit Classification:** `INTERMITTENT_PULSE_ONLY` (conservative classification pending experimental data; `CHRONIC_DAILY_CANDIDATE` cannot be justified because human pharmacokinetic exposure, safety/AE tables, and ROCK2/kinome selectivity are unpublished, even though once-daily oral dosing was explored in `NCT03516331`).
- **Summary Rationale:** `XO-176` (`FDL-176`, `CHEMBL6068547`) is an investigational oral small-molecule **CFTR potentiator** (not a validated kinase inhibitor) developed by Flatley Discovery Lab LLC that completed two Phase 1 trials (`NCT03173573`, `NCT03516331`) in 2018 without posted quantitative PK or safety results. While in silico docking to ROCK2 (`CHEMBL2973`) shows a strong consensus score (`-10.758 kcal/mol`) on a scaffold-novel chemotype (`max_tanimoto = 0.2278`), zero experimental ROCK2 `IC50`/`Ki`, kinome selectivity, human `%F`, or unbound plasma `Cmax` values exist in public repositories.

---

## 2. Chemical Identity, CAS Verification & Commercial Status
- **Preferred / Synonyms:** `XO-176`, `FDL-176`, `FDL176`
- **Identifiers:** `CHEMBL6068547` | PubChem `CID:121249960` | CAS `1897372-00-7` | FDA UNII `6B6JDK6JD5` | `CHEBI:760455` | InChIKey `DZNYUTXBISIQEO-UHFFFAOYSA-N`
- **IUPAC Name:** 6-(phenylsulfonyl)-N-[[4-(2-pyridinyl)phenyl]methyl][1,2,4]triazolo[1,5-a]pyridin-2-amine
- **SMILES:** `O=S(=O)(c1ccccc1)c1ccc2nc(NCc3ccc(-c4ccccn4)cc3)nn2c1`
- **Physicochemical Profile (PubChem / Task Input):** Formula `C24H19N5O2S`, MW `441.5 g/mol`, `XLogP = 3.9`, rotatable bonds `6`, `QED = 0.424`.
- **Commercial / OTC Availability:** **None.** `XO-176` / `FDL-176` is an unapproved, investigational Phase 1 clinical asset (not FDA-approved, not OTC, no Phase 2/3 trials registered after 2018).

---

## 3. Target Novelty & In Silico Docking Assessment (ROCK2 / `CHEMBL2973`)
- **ROCK2 Aging Relevance:** Peer-reviewed studies link ROCK2 activity to age-related vascular and metabolic decline—selective ROCK2 inhibition reverses age-induced cerebral arterial endothelial dysfunction (`PMID:29523533`) and enhances adipose thermogenesis / reduces age-related fat gain (`PMID:31914704`), while dual ROCK1/ROCK2 loss promotes cardiomyocyte autophagy and reduces aging cardiac fibrosis (`PMID:30848941`), regulates cell-cycle arrest/senescence (`PMID:26765561`), and modulates senescence escape in renal cell carcinoma (`PMID:41033616`).
- **Compound Novelty:** **100% novel for ROCK2 and aging.** Pre-fetched PubMed novelty (`[]`) and EuropePMC searches for `"XO-176"` / `"1897372-00-7"` / `"CHEMBL6068547"` returned **0 hits**; EuropePMC queries for `"FDL-176"` / `"FDL176"` returned 11 hits, all focused on cystic fibrosis / CFTR modulation (e.g., `PMID:32259083`, `PMID:32153386`), with zero links to ROCK2, senescence, or longevity.
- **In Silico Binding Profile:** Consensus docking score `-10.758 kcal/mol` (`conf1 = -10.833 kcal/mol`, `conf2 = -10.684 kcal/mol`), `16` total contacts, `2` polar contacts across ATP-pocket/hinge residues (`GLY99_A`, `ARG100_A`, `GLY101_A`, `ALA102_A`, `ALA119_A`, `LYS121_A`, `LEU123_A`, `GLU170_A`, `LEU221_A`, `ASP232_A`). Scaffold similarity to known ROCK2 actives is low (`max_tanimoto = 0.2278`). No molecular dynamics validation has been performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

---

## 4. ChEMBL Pharmacology & Off-Target Profile
- **Primary Known Mechanism:** Class III **CFTR potentiator** (designed to increase channel open probability of mutant CFTR in cystic fibrosis, often co-studied with CFTR corrector `FDL-169`; `NCT03173573`, `NCT03516331`, `PMID:32259083`).
- **Public Bioactivity Gaps:** Direct ChEMBL37 API queries for `CHEMBL6068547` failed with server errors/timeouts (HTTP 500 / read timeout), and PubChem BioAssay returned `HTTP 404 (PUGREST.NotFound)`. Consequently, **no public `IC50`, `Ki`, or `EC50` values (in `nM` or `uM`)** exist for ROCK2 (`CHEMBL2973`), ROCK1, CFTR, or broader kinome off-targets. Docking affinity (`-10.758 kcal/mol`) remains strictly computational and uncalibrated against biochemical `IC50`/`Ki`.

---

## 5. Human Oral Bioavailability, PK & Cmax vs. Affinity Margin
- **Clinical Oral Dosing Experience:**
  - `NCT03173573` (Completed May 2018; *N* = 109): 5-part Phase 1 study of single ascending oral doses (SAD Levels 1–6), food-effect crossover, female PK, multiple ascending oral doses (MAD), and single oral dose in CF patients.
  - `NCT03516331` (Completed Aug 2018; *N* = 16): Phase 1 open-label DDI study of single and once-daily (`QD`) oral `FDL176` ± `FDL169`, with `Cmax` as primary PK endpoint.
- **Unresolved PK Gap:** Neither trial posted results on ClinicalTrials.gov nor published peer-reviewed PK datasets. Thus, **human oral `%F`, first-pass gut-liver metabolism, clinical mg dose, plasma protein binding (`fu`), and unbound plasma `Cmax` (in `nM`/`uM`) are undisclosed**. Without measured ROCK2 `IC50`/`Ki` or unbound human `Cmax`, an exposure-to-potency ratio (`Cmax,u / Ki`) cannot be computed.

---

## 6. Clinical Safety & Next-Step Requirements
- **Known Safety Status:** No black-box warnings, DILI cases, carcinogenicity findings, endocrine toxicity, or industrial/non-drug flags are documented, and both Phase 1 oral studies (`NCT03173573`, `NCT03516331`) reached completion. However, detailed treatment-emergent adverse event (TEAE) tables, `hERG` channel `IC50`, cytotoxicity (`CC50`), and systemic hemodynamic effects (critical if any pan-ROCK inhibition causes vasodilation/hypotension) are absent from public disclosures, and chronic CFTR potentiation in non-CF aging cohorts carries uncharacterized risk.
- **Required Data to Advance:**
  1. Biochemical ROCK2 and ROCK1 `IC50`/`Ki` assays (and kinome-wide selectivity + `hERG` `IC50` in `uM`).
  2. Explicit MD simulation (`md_verdict`, `md_rmsd_mean_A`, `md_interaction_kcal`) to test pose stability in ROCK2.
  3. Disclosure/extraction of Phase 1 SAD/MAD PK (`%F`, `Cmax`, `AUC`, `t1/2`) and safety data from `NCT03173573` / `NCT03516331` or patent filings.