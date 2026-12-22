# Primary Scientific Audit: Linustedastat (`CHEMBL6068020`) vs. sEH / EPHX2 (`CHEMBL2409`)

## 1. Candidate & Structural Docking Summary
- **Compound**: Linustedastat (developmental codes: `OG-6219`, `FOR-6219`; `CHEMBL6068020`; PubChem CID `171390018`; CAS `2254299-48-2`).
- **Physicochemical Profile**: Steroidal fluorophenyl-pyridinyl oxime scaffold; MW `453.5 Da`, `XLogP 4.7`, 4 rotatable bonds, QED `0.4612`.
- **Target**: Soluble epoxide hydrolase (`sEH` / `EPHX2`, `CHEMBL2409`).
- **In Silico Affinity & Binding Mode**:
  - Consensus docking score: **-11.177 kcal/mol** (Conf1: `-11.507 kcal/mol`; Conf2: `-10.846 kcal/mol`), which is strong and consistent with potential sub-micromolar (`nM`) binding if confirmed biochemically.
  - Novelty vs. known sEH ligands: `max_tanimoto = 0.2021` (structurally distinct from classical urea/amide sEH inhibitors).
  - Binding interactions: 13 total contacts (4 polar) engaging key catalytic/active-site residues (`ASP335_A`, `TRP336_A`, `GLN384_A`, `TRP525_A`, `MET339_A`, `MET419_A`, `PHE267_A`, `PHE387_A`, `LEU408_A`, `LEU499_A`), including the catalytic nucleophile `ASP335_A`.
  - **MD Validation**: Not yet run (`md_verdict: null`).

## 2. PubMed Novelty & ChEMBL Pharmacology
- **Target Novelty (`EPHX2`)**: **Novel.** `pubmed_novelty` returned 0 publications linking linustedastat (`OG-6219` / `FOR-6219`) to `EPHX2`, soluble epoxide hydrolase, or aging/longevity.
- **Known Primary Target & Off-Target Risk**: ChEMBL holds `0` quantitative `nM` `IC50`/`Ki` records for `CHEMBL6068020`. External clinical/pharmacological records establish that linustedastat is an oral, selective steroidal inhibitor of **17β-hydroxysteroid dehydrogenase type 1 (`HSD17B1`)**, designed to block local conversion of estrone (E1) to estradiol (E2) in endometriotic tissue.
- **Repurposing Implication**: Predicted `EPHX2` binding is an unverified off-target hypothesis; any repurposing must reckon with potent on-target `HSD17B1` enzymatic inhibition (endocrine modulation).

## 3. Human Oral Bioavailability, Clinical Dosing & Exposure vs. Affinity
- **Oral Formulations & PK**: Evaluated orally in Phase 1 single/multiple ascending-dose and relative bioavailability studies (`NCT03709420`, `NCT04686669`) in capsules and tablets in healthy pre- and postmenopausal women. Phase 1 data reported **dose-proportional systemic exposure** and **no significant food effect**, supporting **twice-daily (BID)** oral administration.
- **Clinical Doses Tested**: In the Phase 2a/b **ELENA** trial (`NCT05560646`; `PMID:42733850`), women (18–49 years) with moderate-to-severe endometriosis-related pain received **50 mg, 100 mg, or 150 mg oral BID** for up to 12 weeks.
- **Critical PK/PD Data Gap**: Exact human absolute oral bioavailability (`%F`), plasma protein binding (`fu`), and unbound plasma `Cmax` (`nM`/`uM`) are not publicly disclosed in ChEMBL, PubMed, or trial registries. Given `XLogP = 4.7`, high plasma protein binding is expected, making it impossible to verify whether unbound systemic `Cmax` at 50–150 mg BID reaches the concentration required to engage `EPHX2` (`CHEMBL2409`) without experimental `IC50`/`Ki` and human PK data.

## 4. Clinical Safety, Development Status & Commercial Availability
- **Clinical Safety Profile**: Across Phase 1 and the 12-week Phase 2a/b ELENA trial (`NCT05560646`; `PMID:42733850`), linustedastat demonstrated an overall favorable safety and tolerability profile without systemic hypoestrogenic side effects, though the **150 mg BID** cohort showed a higher incidence of treatment-emergent adverse events (TEAEs). No FDA black-box warning, clinical DILI, hERG prolongation alert, or carcinogenicity flag has been reported publicly, though chronic long-term (>12 weeks) safety and male/elderly endocrine effects remain uncharacterized.
- **Program Discontinuation**: In July 2025, Organon announced that the Phase 2 ELENA study **failed to meet its primary efficacy endpoint** (pelvic pain reduction vs. placebo) and **discontinued** clinical development of `OG-6219`.
- **CAS & Commercial Availability**: CAS `2254299-48-2` is verified; however, linustedastat is a **discontinued investigational drug**, **not** FDA/EMA-approved and **not** commercially available as an OTC or prescription product (research chemical supply only).

## 5. Regimen Fit & Audit Verdict
- **Regimen Fit Classification**: **`CHRONIC_DAILY_CANDIDATE` (provisional / unvalidated)**. Oral BID dosing (50–150 mg) for 12 weeks was tolerated in Phase 2 (`PMID:42733850`), compatible in principle with chronic daily dosing rather than strictly pulse-only toxicity; however, chronic daily aging use is currently gated by: (1) unverified biochemical `IC50`/`Ki` vs. `EPHX2`, (2) undisclosed human `%F` and unbound `Cmax`, and (3) potential chronic endocrine consequences of `HSD17B1` inhibition across sexes/ages.
- **Final Verdict**: **`UNCERTAIN_NEEDS_DATA`** — Novel, high-scoring docking hit (`-11.177 kcal/mol`, `max_tanimoto = 0.2021`) with acceptable short-term Phase 2 tolerability, but lacks `EPHX2` biochemical `IC50`/`Ki` confirmation, MD validation, and public human `%F`/unbound `Cmax` data, and originates from a discontinued steroidal `HSD17B1` inhibitor program.

## 6. Recommended Next Validation Steps
1. Run molecular dynamics (`MD`) on the `CHEMBL2409`–`CHEMBL6068020` complex to verify pose stability around `ASP335_A` and `TRP336_A`.
2. Measure direct human recombinant `sEH` (`EPHX2`) hydrolase `IC50`/`Ki` in vitro alongside `HSD17B1` selectivity profiling.
3. Obtain or measure human `fu`, hepatocyte clearance, and unbound `Cmax` projections at ≤100 mg BID before considering further advancement.