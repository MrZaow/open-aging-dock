# Primary Audit Dossier: K-strophanthidin (BROAD_02369) vs. 11β-HSD1 (`CHEMBL4235`)

## 1. Verdict & Regimen Classification
- **Audit Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit Classification:** `REJECTED_CLINICAL_SAFETY` (unfit for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` administration as a geroprotective 11β-HSD1 inhibitor).
- **Rationale:** K-strophanthidin (`CHEMBL111743`, `CAS 66-28-4`, PubChem `CID 6185`) is a cardenolide aglycone (cardiac glycoside core) with potent nanomolar inhibition of **Na+/K+-ATPase** (`IC50 = 2.4 nM` on `CHEMBL4106165`, `PMID:29291372`), severe dose-limiting arrhythmogenic cardiotoxicity, broad sub-micromolar cytotoxicity (`GI50` down to `94.19 nM`), poor/erratic oral absorption with extensive conjugation (`PMID:3821940`), and zero experimentally verified sub-micromolar activity against 11β-HSD1 (`CHEMBL4235`, `UniProt:P28845`).

---

## 2. Candidate & Target Identity
- **Compound:** K-strophanthidin (`CHEMBL111743`, `BROAD_02369`, `CID 6185`, `CAS 66-28-4`)
  - **Physicochemical Properties:** MW `404.5` g/mol, `XLogP = 0.6`, `RotatableBondCount = 2`, `QED = 0.4797`
  - **Regulatory & Commercial Availability:** `CAS 66-28-4` is verified in PubChem (`CID 6185`) as a naturally occurring cardenolide aglycone sold solely as a biochemical research reagent (not an OTC supplement or approved oral drug). Although tagged `Phase 2` in BroadHub, ChEMBL lists `max_phase: None` for `CHEMBL111743` and ClinicalTrials.gov returns `0` registered trials.
- **Target:** 11-beta-hydroxysteroid dehydrogenase 1 (`11β-HSD1`, `CHEMBL4235`, `UniProt:P28845`)
- **In Silico Docking Summary:** Consensus score `-10.767 kcal/mol` (`conf1: -9.734`, `conf2: -11.799 kcal/mol`), `max_tanimoto = 0.191`, `13` contacts (`1` polar) across `ILE121_A`, `THR124_A`, `LEU126_A`, `ALA172_A`, `TYR177_A`, `TYR183_A`, `LEU217_A`, `THR222_A`, `ALA223_A`, and cofactor `NDP501_A`; `md_verdict: null`.

---

## 3. PubMed Novelty & Target Validation (`11β-HSD1`)
- **PubMed Novelty:** `0` PubMed articles link strophanthidin to `HSD11B1` / `11β-HSD1`.
- **ChEMBL Target Bioactivity:** `0` curated bioactivity records exist for `CHEMBL111743` against `CHEMBL4235` (`UniProt:P28845`).
- **Biochemical Literature Context:** Secondary enzyme screening summaries (BRENDA) indicate only negligible/nominal inhibition of 11β-HSD enzymes by strophanthidin even at `0.1 mM` (`100 uM`), demonstrating that the strong `-10.767 kcal/mol` docking score is likely driven by generic steroid-core complementarity in the hydrophobic binding pocket rather than true nanomolar enzymatic inhibition.

---

## 4. Human Oral Bioavailability, PK & Exposure vs. Affinity
- **Human Oral Bioavailability (%F) & First-Pass Metabolism (`PMID:3821940`):** In a human pharmacokinetic study in `33` healthy male volunteers (`Naunyn Schmiedebergs Arch Pharmacol`, 1986, `PMID:3821940`), oral absorption of strophanthus glycosides was incomplete and highly variable:
  - `k-strophanthoside`: `16%` oral absorption (`11%` urinary recovery over `22 h` oral `t1/2` vs `99 h` IV `t1/2`), with `80%` of oral urinary excretion consisting of conjugated metabolites (including k-strophanthidin) and only `6%` unchanged drug.
  - `cymarin` (k-strophanthin-alpha): `47%` oral absorption (`t1/2 = 23 h` p.o.).
  - `ouabain`: `1.4%` minimum oral absorption.
  - Free strophanthidin aglycone undergoes extensive first-pass conjugation and erratic gastrointestinal uptake, historically requiring intravenous administration for predictable systemic exposure.
- **Unbound Plasma Cmax vs. Affinity Window:** Achieving even low-nanomolar unbound plasma `Cmax` (`~1–10 nM`) directly engages its primary toxicological target **Na+/K+-ATPase** (`IC50 = 2.4 nM` on `CHEMBL4106165`, `PMID:29291372`). Reaching hypothetical micromolar concentrations (`1–100 uM`) needed for weak 11β-HSD1 inhibition or pathway modulation is clinically unattainable and lethal.

---

## 5. Clinical Safety, Off-Targets & Toxicology (`CHEMBL111743`)
- **Primary Cardiotoxicity (Narrow Therapeutic Index):** As a cardenolide Na+/K+-ATPase inhibitor (`IC50 = 2.4 nM`, `CHEMBL4106165`, `PMID:29291372`), strophanthidin elevates intracellular `[Na+]i` and inhibits Na+/Ca2+ exchange, causing severe intracellular Ca2+ overload, resting membrane depolarization, delayed afterdepolarizations (DADs), ventricular arrhythmias, and cardiac arrest at marginally supratherapeutic exposures.
- **Broad Sub-Micromolar Cytotoxicity (ChEMBL NCI-60 / Cellular Assays):**
  - `NCI-H522` (`CHEMBL614387`): `GI50 = 94.19 nM`
  - `MOLT-4` (`CHEMBL614177`): `GI50 = 112.2 nM`
  - `ACHN` (`CHEMBL614519`): `GI50 = 141.91 nM`
  - `A549` (`CHEMBL392`): `ED50 = 0.11 ug/mL` (`~272 nM`)
  - `Vero` non-tumor kidney cells (`CHEMBL391`): `CC50 = 1220 nM` (`1.22 uM`)
- **Additional Off-Targets & DDI Liabilities:** Inhibits hepatic uptake transporters `OATP1B1` (`CHEMBL1697668`, `71.19%` inhibition) and `OATP1B3` (`CHEMBL1743121`, `88.86%` inhibition), activates/perturbs `HIF-1α/2α` (`CHEMBL2221345`, `EC50 = 2000 nM`), `p53` (`CHEMBL4096`, `501.2 nM`), and attenuates MAPK, PI3K/AKT/mTOR, and Wnt/β-catenin signaling (`PMID:32010609`).

---

## 6. Conclusion
Despite a favorable docking pose (`-10.767 kcal/mol`) and novelty (`0` PubMed hits for `HSD11B1`), K-strophanthidin is a potent `2.4 nM` Na+/K+-ATPase poison with severe arrhythmogenic cardiotoxicity, sub-micromolar cytotoxicity (`GI50` `94.19 nM`), poor/erratic oral PK (`16%` for k-strophanthoside, `PMID:3821940`), and no verified 11β-HSD1 potency. Rejected on clinical safety (`REJECTED_CLINICAL_SAFETY`).