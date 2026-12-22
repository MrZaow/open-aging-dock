## Executive Summary & Verdict
**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Classification:** `INTERMITTENT_PULSE_ONLY` (contingent on biochemical ROCK2 IC50 and MD validation; chronic daily administration causes continuous HPA-axis/adrenal androgen stimulation via primary 11β-HSD1 blockade).

**ABT-384** (`CHEMBL4297256`, PubChem CID `11670435`, CAS `868623-40-9`) is a clinical-stage Phase 2 oral **11β-hydroxysteroid dehydrogenase type 1 (11β-HSD1 / HSD11B1)** inhibitor (`CHEMBL4235`) originally developed by Abbott/AbbVie for Alzheimer's disease and metabolic disorders. In silico docking against **Rho-associated protein kinase 2 (ROCK2)** (`CHEMBL2973`, UniProt `O75116`) yielded a strong consensus score (`-10.075 kcal/mol`; `conf1 = -10.441 kcal/mol`, `conf2 = -9.708 kcal/mol`) with `15` pocket contacts (`2` polar interactions) involving canonical ATP-site residues (`ILE98_A, ARG100_A, GLY101_A, ALA102_A, ALA119_A, LYS121_A, LEU123_A, GLU170_A, LEU221_A, ASP232_A`) and high scaffold novelty (`max_tanimoto = 0.1919`, `QED = 0.6584`). However, **no experimental ROCK2 bioactivity (`0` ChEMBL nM records) or MD stability (`md_verdict: null`) exists**, and high-potency on-target 11β-HSD1 inhibition (`Ki = 0.1–2.7 nM`) occurs at 10–100× lower systemic exposure than typical kinase off-target thresholds.

---

## 1. PubMed Novelty & Target Pharmacology
* **PubMed Novelty:** `0` PubMed hits linking `ABT-384` to `ROCK2` or Rho-kinase (`(ABT-384) AND (ROCK2 OR ROCK OR "Rho kinase")` = `[]`). While ROCK2 (`O75116`, EC `2.7.11.39`) is a validated driver of cytoskeletal remodeling, cellular senescence, and tissue fibrosis (e.g., hepatic fibrosis; `PMID:43055920`, `PMID:43218748`), ABT-384 represents an **untested, purely computational repurposing hypothesis**.
* **Known Primary Pharmacology (`CHEMBL4235`):** ChEMBL mechanism record `mec_id: 7892` annotates ABT-384 (`max_phase: 2`) as a direct, selective **11β-HSD1 inhibitor** (`PMID:23982627`, `PMID:25041811`, `PMID:26305888`), with preclinical `Ki = 0.1–2.7 nM` across human, monkey, and rodent orthologs.
* **Structural Caveat:** ABT-384 (`C25H34F3N5O2`, MW `493.57`, `ALogP = 2.80`, `PSA = 91.56` Å², `HBD = 2`, `HBA = 5`, `RTB = 5`, 0 Ro5 violations) contains an adamantyl-carboxamide linked to a trifluoromethylpyridinyl-piperazine (`max_tanimoto = 0.1919`), lacking a classic ATP-hinge kinase donor-acceptor motif. Biochemical profiling against ROCK2/ROCK1 (`IC50`/`Ki`) and MD refinement are mandatory to rule out docking false positives.

---

## 2. Human Oral Bioavailability, PK & Unbound Cmax vs Predicted Affinity
* **Oral Bioavailability (`%F`) & Absorption:** Preclinical oral `%F` is moderate (`~34%` rat, `~50%` dog, `~54%` mouse). In humans (`1–240 mg` single doses; `1–100 mg` QD multiple doses), oral ABT-384 is rapidly absorbed (`Tmax = 1.5–3 h` plasma, `2.5–5 h` CSF) with terminal plasma `t1/2 = 4–14 h` (`PMID:23982627`, `PMID:27121668`).
* **TMDD & CYP3A Metabolism:** Single doses `< 8 mg` exhibit nonlinear Target-Mediated Drug Disposition (TMDD) driven by saturable binding to high-affinity/low-capacity hepatic HSD-1, transitioning to linear PK by Day 7 (`PMID:25041811`, `PMID:25931139`). ABT-384 is a **sensitive CYP3A substrate** forming two active metabolites (`A-1331480` / M1 and `A-847082` / acid); ketoconazole co-administration increases parent AUC **18-fold** and `Cmax` **3.5-fold** (`PMID:23431112`).
* **Unbound Exposure vs. Predicted ROCK2 Affinity:**
  * Heuristic conversion of consensus docking (`-10.075 kcal/mol`) equates to apparent `Kd ≈ 41 nM` at 298 K (noting docking frequently overestimates true kinase `Ki` by 10–1,000×).
  * In human CSF/plasma partitioning (`PMID:23982627`), CSF ABT-384 is `~10–50%` of *free* plasma levels and `0.3–1%` of *total* plasma levels, indicating ~97–98% plasma protein binding (`fu,p ≈ 0.02–0.03`).
  * At the `50 mg QD` Phase 2 dose (`NCT01137526`), reported CSF `Cmax` (`~2.3 ng/mL` ≈ `4.7 nM`) corresponds to unbound plasma `Cmax,u ≈ 9–47 nM` (total plasma `Cmax ≈ 0.47–1.56 µM`). Thus, even at top clinical dosing, free systemic concentration barely reaches the optimistic ~41 nM docking estimate and would fail to engage ROCK2 if true `IC50` is `≥ 0.5–1 µM`, while completely saturating 11β-HSD1 (`≥ 81%` hepatic inhibition at `1 mg/day`, full CNS inhibition at `≥ 2 mg/day`; `PMID:23982627`).

---

## 3. Clinical Safety, Endocrine Liabilities & Commercial Status
* **Clinical Trial Record:** 3 completed trials—`NCT00968422` (Phase 1 elderly PK/PD, `10–100 mg QD` x 21 days), `NCT01009216` (Phase 1 CSF PK/PD), and `NCT01137526` (Phase 2 mild-to-moderate Alzheimer's disease, `10 mg` or `50 mg QD` vs donepezil/placebo for 12 weeks, `n = 267`, **terminated early for futility**; `PMID:24418055`).
* **Safety & Tolerability:** Across `n = 103` Phase 1 subjects (`PMID:27121668`) and `n = 267` Phase 2 patients (`PMID:24418055`), no maximum-tolerated dose was reached, overall adverse event rates matched placebo, and no clinical DILI, hERG/QT, or black-box signals emerged.
* **Endocrine Liability (Why `INTERMITTENT_PULSE_ONLY`):** Full 11β-HSD1 inhibition elevates circulating **ACTH, cortisol production rate, adrenal androgens, and estradiol** (`PMID:27121668`). Chronic multi-year endocrine/HPA-axis perturbation has not been cleared beyond 12 weeks.
* **Commercial / OTC Availability:** CAS `868623-40-9` is discontinued clinically and is **not OTC or FDA/EMA-approved**; available exclusively as a **research chemical** (e.g., MedChemExpress).

---

## Recommended Next Validation Steps
1. Run `100 ns` MD simulation on the ABT-384–ROCK2 (`O75116`) complex to test pose stability (`md_verdict` currently `null`).
2. Obtain biochemical `IC50`/`Ki` against human ROCK2 and ROCK1 (e.g., TR-FRET/radiometric kinase assay) plus a kinome selectivity panel to determine whether ROCK2 affinity is `< 100 nM` (`≤ Cmax,u`).