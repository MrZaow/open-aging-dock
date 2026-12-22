# Primary Audit: LY-3381916 (`CHEMBL4778760`) vs. ROCK2 (`CHEMBL2973`)

## 1. Identity, Target & Commercial Status
- **Compound:** LY-3381916 (LY3381916; IDO1-IN-5) | **ChEMBL:** `CHEMBL4778760` (Phase 1) | **PubChem CID:** `132209614` | **CAS:** `2166616-75-5`
- **SMILES:** `C[C@@H](NC(=O)c1ccc(F)cc1)c1ccc2c(c1)CCN2C(=O)C1CCOCC1`
- **Physicochemical Profile:** MW `396.5` g/mol, XLogP `2.9`, Rotatable Bonds `4`, QED `0.8586` (Lipinski-compliant, oral drug-like space).
- **Target:** Rho-associated protein kinase 2 (**ROCK2**, `CHEMBL2973`, UniProt `O75116` / `ROCK2_HUMAN`).
- **Commercial / OTC Availability:** Verified available strictly as a preclinical/research reagent (`CAS 2166616-75-5`, e.g., Selleckchem, MedChemExpress, Axon Medchem, Chemietek). **Not** an approved drug and **not** available over the counter (OTC).

## 2. Novelty & Computational Docking Assessment
- **PubMed Novelty:** `0` publications link LY-3381916 (`CHEMBL4778760`) to **ROCK2** (`O75116`) or ROCK2-mediated aging/geroprotection (`pubmed_novelty = []`; PubMed indexed literature for LY-3381916 consists solely of oncology IDO1 work: `PMID:33928928` and review `PMID:42815525`).
- **Docking & Structural Novelty:** Consensus score `-10.275 kcal/mol` (`conf1`: `-10.731 kcal/mol`, `conf2`: `-9.819 kcal/mol`), `15` contacts (`3` polar) engaging ATP-pocket residues (`ALA102_A`, `ALA119_A`, `ALA231_A`, `ARG100_A`, `ASP218_A`, `ASP232_A`, `GLU105_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`), with low structural similarity to known ROCK2 ligands (`max_tanimoto = 0.2192`).
- **MD Status:** Not yet performed (`md_verdict: null`, `md_rmsd_mean_A: null`, `md_interaction_kcal: null`).

## 3. Pharmacology, Off-Targets & PK vs. Predicted Affinity
- **Known Primary Pharmacology:** LY-3381916 is an orally bioavailable, potent, selective **indoleamine 2,3-dioxygenase 1 (IDO1)** inhibitor (reported cell-based `IC50` ~ `7 nM` against newly synthesized, heme-limited IDO1; `PMID:33928928`). Note that Eli Lilly discovery counter-screening on related indoline scaffolds reported selectivity *away* from unrelated kinases including AKT and **ROCK2**; thus, experimental ROCK2 `IC50`/`Ki` for `CHEMBL4778760` is **unverified** and may be absent or weak. (Note: ChEMBL API returned a timeout/HTTP 500 during automated lookups; PubChem bioassays for `CID 132209614` show `Inactive` in NCI-60 tumor cell growth inhibition panels such as `AID 1`, `3`, `5`, `7`, `9`, `13`, consistent with a non-cytotoxic immunomodulator).
- **Human Oral Bioavailability (`%F`), Dosing & Unbound `Cmax`:**
  - In Phase 1 (`NCT03343613`, `PMID:33928928`), oral LY-3381916 was dosed at `60–600 mg QD` and `240 mg BID` (monotherapy, `n=21`), with `240 mg QD` selected as the RP2D in combination with anti-PD-L1 `LY3300054` (`700 mg Q2W`, `n=21` escalation + `18` expansion).
  - At `240 mg QD`, oral absorption yielded systemic exposures sufficient for maximal (`>90%`) IDO1 inhibition in plasma and tumor tissue and increased tumor CD8+ T-cell infiltration (`PMID:33928928`).
  - **Critical PK Data Gap:** Neither `PMID:33928928` nor `NCT03343613` (`hasResults: false`) publicly discloses numeric human absolute `%F`, terminal `t1/2`, plasma protein binding (`fu`), or unbound plasma `Cmax` (`nM`/`uM`). Consequently, exposure coverage against the unvalidated `-10.275 kcal/mol` docking score for ROCK2 cannot be quantified.

## 4. Clinical Safety & Trial Disposition
- **Trial Status (`NCT03343613`):** **TERMINATED** (*"Study terminated due to strategic business decision by Eli Lilly and Company"*), with limited combination antitumor activity (best response: stable disease; `PMID:33928928`).
- **Observed Toxicities (`PMID:33928928`):**
  - **Monotherapy (`240 mg BID`):** 1 DLT consisting of **ALT/AST transaminase elevation and systemic inflammatory response syndrome (SIRS)**.
  - **Combination (`240 mg QD` + anti-PD-L1):** 2 escalation DLTs (**fatigue** and **immune-related hepatitis**); in the triple-negative breast cancer expansion (`n=14`), treatment-related hepatotoxicity (Grade >=2 ALT/AST elevation or immune-related hepatitis) occurred in **35.7%** (`5/14`).
  - **Other Safety Gaps:** Public hERG, chronic (>6–12 month) toxicology, carcinogenicity, and endocrine toxicity profiles are unavailable; additionally, potent systemic IDO1 inhibition (`IC50` ~ `7 nM`) perturbs tryptophan-kynurenine immune tolerance, posing an inherent immunotoxicity/hepatitis liability in non-oncology populations.

## 5. Regimen Fit & Recommendation
- **Regimen Classification:** **`INTERMITTENT_PULSE_ONLY` (conditional / unverified)** — **`CHRONIC_DAILY_CANDIDATE` is ruled out** due to clinical DILI/hepatotoxicity (`240 mg BID` monotherapy ALT/AST elevation + SIRS; `35.7%` liver toxicity in PD-L1 combo), potent `7 nM` IDO1 immunomodulation, and absence of chronic safety data. If experimental assays later confirm sub-micromolar ROCK2 engagement well below the IDO1/DILI threshold, only intermittent pulsing could be considered; if ROCK2 `IC50` exceeds achievable safe unbound `Cmax` or hepatotoxicity persists at active doses, reclassify to **`REJECTED_CLINICAL_SAFETY`**.
- **Next Gatekeeping Steps:** (1) Run MD simulation (`md_verdict`) on the `CHEMBL4778760`–`O75116` complex; (2) obtain biochemical ROCK2 `IC50`/`Ki` (and ROCK1 selectivity); (3) retrieve human `fu` / unbound `Cmax` from Lilly PK disclosures (`PMID:33928928` full text) to verify whether a safe therapeutic window exists below the `240 mg BID` hepatotoxicity/SIRS dose.