# Primary Audit: Alfatradiol (`CHEMBL286452`) vs. 11β-HSD1 (`CHEMBL4235`)

**Audit Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` *(chronic systemic daily dosing is limited by <1% unconjugated oral bioavailability and low-nanomolar estrogen receptor off-target potency; only 0.025% topical scalp use is clinically established)*

---

## 1. Compound & Target Identity
- **Candidate:** Alfatradiol (`17α-estradiol`), `CHEMBL286452`, PubChem CID `68570`, CAS `57-91-0` (MW `272.4` Da, XLogP `4`, `0` rotatable bonds, QED `0.7572`).
- **Target:** Human 11-beta-hydroxysteroid dehydrogenase 1 (`11β-HSD1` / `HSD11B1`), `CHEMBL4235`, UniProt `P28845`.
- **In Silico Docking & MD:** Consensus score `-10.455 kcal/mol` (`conf1`: `-10.238 kcal/mol`, `conf2`: `-10.672 kcal/mol`), `max_tanimoto = 0.1548` vs. known actives, `12` contacts (`1` polar) involving catalytic/cofactor-pocket residues `SER170_A`, `TYR177_A`, `NDP501_A`, `ILE121_A`, `THR124_A`, `LEU126_A`, `ALA172_A`, `THR222_A`, `ALA223_A`, and `ALA226_A`. MD (`STABLE_BINDER`) yields mean RMSD `2.728 Å` and interaction energy `-27.02 kcal/mol`.

---

## 2. PubMed Novelty & Aging Biology
- **Target Novelty (`HSD11B1`):** Pre-fetched PubMed novelty search returned `0` direct hits, and ChEMBL37 contains `0` bioactivity records for `CHEMBL286452` on `CHEMBL4235`. Targeted literature search identified only `PMID:9931459` (1999), which evaluated promoter transactivation in ER-co-transfected JEG-3 cells and showed that `10 nM` `17β-estradiol` induced `11β-HSD1` promoter activity (`8.1 ± 1.5`-fold) whereas `17α-estradiol` had no effect. **No biochemical `IC50` or `Ki` assay confirming direct enzymatic inhibition of human `11β-HSD1` (`P28845`) by `17α-estradiol` exists in PubMed or ChEMBL.**
- **Aging Relevance:** `17α-estradiol` is a validated NIA Interventions Testing Program (ITP) compound (`PMID:27312235`) that extends median and maximal lifespan in male mice (without lifespan benefit in females). While `11β-HSD1` inhibition is an intriguing mechanistic hypothesis for its male-specific metabolic benefits, direct target engagement remains unverified.

---

## 3. ChEMBL Pharmacology & Off-Target Liability
Out of `12` ChEMBL nM activity records for `CHEMBL286452`, pharmacology is dominated by **low-nanomolar Estrogen Receptor (ER) agonism**, alongside weak micromolar nuclear/epigenetic off-targets:
- **Estrogen signaling:** `MCF7` (`CHEMBL387`) `EC50 = 0.382 nM` (`pChEMBL = 9.42`); `Estrogen receptor` (`CHEMBL206`) `EC50 = 1.5 nM` (`pChEMBL = 8.82`), `Potency = 4.0 nM`, and `EC50 = 570.0 nM` (`pChEMBL = 6.24`); `Estrogen receptor beta` (`CHEMBL242`) `EC50 = 4.5 nM` (`pChEMBL = 8.35`) and `1230.0 nM` (`pChEMBL = 5.91`).
- **Micromolar off-targets:** `EHMT2` (`CHEMBL6032`, `Potency = 6.31 µM`), `Glucocorticoid receptor` (`CHEMBL2034`, `Potency = 12.59 µM`), `NR1I2` (`CHEMBL2146315`, `Potency = 39.81 µM`), and `Androgen receptor` (`CHEMBL3072`, `IC50 = 75.86 µM`, `pChEMBL = 4.12`).
- **Selectivity Warning:** Although `17α-estradiol` is ~200-fold weaker at ER transactivation than `17β-estradiol` (`PMID:16024755`), its `0.382–4.5 nM` ER activity in ChEMBL is not negligible. Indeed, `PMID:29843514` reports that peripheral **uterotrophic estrogenic effects occur in animal models at lower doses than those required for central/systemic efficacy**, motivating brain-targeted prodrugs (`α-DHED`).

---

## 4. Human Bioavailability, PK & Exposure Margin
- **Commercial/Clinical Formulation:** Marketed in Europe (e.g., *Ell-Cranell Alpha*, *Pantostin*) **solely as a `0.025%` (`0.25 mg/mL`) topical scalp solution** (`1–2 mL/day`, `0.25–0.5 mg/day`) for androgenetic alopecia (`PMID:17451383`), with minimal systemic absorption. ChEMBL lists `max_phase = 2.0`, `oral = False`, `topical = False` (no FDA-approved oral product), and ClinicalTrials.gov has `0` active/registered trials (`clinical_trials_count = 0`).
- **Oral `%F` & First-Pass Clearance:** In human male volunteers (`PMID:12234624`), oral `17α-estradiol` undergoes rapid, extensive first-pass intestinal/hepatic sulfation and glucuronidation: **unconjugated (free) `17α-estradiol` accounts for `<1%` of total circulating steroid in serum**, with enzyme-resistant 17-sulfate and disulfate conjugates predominating (sublingual dosing only transiently elevates free steroid for up to `3 h`). An oral sodium sulfate conjugate completed a Phase I neuroprotection study (`PMID:16024755`).
- **Exposure vs. Affinity:** Given `<1%` free oral bioavailability (`PMID:12234624`), negligible systemic absorption from `0.025%` topical use, and the absence of any measured `11β-HSD1` `IC50`/`Ki`, an unbound `Cmax` therapeutic margin for `11β-HSD1` inhibition cannot be established—and systemic concentrations high enough to inhibit `11β-HSD1` would likely saturate `ERα/ERβ` (`EC50 = 0.382–4.5 nM`).

---

## 5. Clinical Safety & Next Steps
- **Safety Profile:** No `black_box_warning` (`0` in ChEMBL), no reported clinical hERG/DILI signals, good topical tolerability (`PMID:17451383`), and short-term Phase I oral tolerability (`PMID:16024755`). However, chronic systemic administration poses **endocrine/estrogenic risk** (uterotrophic/feminizing potential at systemic doses, `PMID:29843514`).
- **Required Experiments:** (1) Direct biochemical human `11β-HSD1` (`P28845`) enzymatic inhibition assay (`IC50`/`Ki`, plus `11β-HSD2` counter-screen) for parent `17α-estradiol` and its major human 3-/17-sulfate conjugates; (2) human free `Cmax` PK modeling vs. `11β-HSD1` `IC50` and `ERα/ERβ` (`0.382–4.5 nM`) engagement.