# Primary Scientific Audit: TASOSARTAN (`CHEMBL432162`) vs. ROCK2 (`CHEMBL2973`)

## Verdict & Regimen Classification
- **Overall Verdict:** `REJECTED_CLINICAL_SAFETY`
- **Regimen Fit:** `REJECTED_CLINICAL_SAFETY` — Discontinued late-stage clinical candidate withdrawn from regulatory review due to clinical hepatotoxicity (transaminase elevations / DILI signal). Unsuitable for chronic daily or intermittent pulse anti-aging repurposing.

---

## 1. Compound & Target Identification
- **Compound:** TASOSARTAN (`CHEMBL432162`, PubChem `CID 60919`, `CAS 145733-36-4`, MW `411.5`, XLogP `3`, QED `0.5522`)
- **SMILES:** `Cc1nc(C)c2c(n1)N(Cc1ccc(-c3ccccc3-c3nnn[nH]3)cc1)C(=O)CC2`
- **Target:** Rho-associated protein kinase 2 / ROCK2 (`CHEMBL2973`, `UniProt: O75116`)
- **Commercial / OTC Status:** **Not commercially available and not OTC.** Investigated clinically up to Phase 2/3 (`max_phase: 2.0` in ChEMBL; Phase 3 hypertension trials reported in literature) and subsequently **abandoned/withdrawn from FDA NDA review**.

---

## 2. Computational Docking & Novelty Assessment
- **Docking Profile:** Consensus affinity `-10.07 kcal/mol` (`conf1: -9.832 kcal/mol`, `conf2: -10.308 kcal/mol`), `max_tanimoto = 0.1932` against known ROCK2 actives, forming `12` contacts (`2` polar) across `ALA102_A`, `ALA231_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`, `LEU122_A`, and `LEU123_A`. No MD simulation data (`md_verdict: null`).
- **PubMed & Literature Novelty:** Pre-fetched PubMed novelty search returned `0` hits (`pubmed_novelty: []`), and targeted literature review confirms **no direct biochemical ROCK2 kinase inhibition data** for tasosartan. Published links between angiotensin II receptor blockers (ARBs) and ROCK2 reflect indirect downstream suppression of Ang II/AT1R-mediated RhoA/ROCK signaling rather than direct enzymatic ROCK2 blockade.

---

## 3. ChEMBL Pharmacology & Off-Target Selectivity
Tasosartan (`36` nM activity records in ChEMBL) is an ultrapotent, selective **Angiotensin II Type 1 receptor (AT1R)** antagonist:
- `CHEMBL2094250` (Angiotensin II receptor AT-1 type-1): `IC50 = 1.2 nM` (`pChEMBL = 8.92`), `5.2 nM` (`pChEMBL = 8.28`)
- `CHEMBL227` (Type-1 angiotensin II receptor): `Affinity = 1.2 nM`, `IC50 = 32.0 nM` (`pChEMBL = 7.50`), `38.0 nM` (`pChEMBL = 7.42`)
- `CHEMBL2094256` (Angiotensin II receptor): `Kd = 3.981 nM` (`pChEMBL = 8.40`)
- **Off-target counter-screen (`AC50 > 30 uM` / `> 30000 nM`):** Inactive against D1A dopamine receptor (`CHEMBL2056`), dopamine transporter (`CHEMBL238`), estrogen receptor (`CHEMBL206`), acetylcholinesterase (`CHEMBL220`), noradrenaline transporter (`CHEMBL222`), serotonin transporter (`CHEMBL228`), and alpha-2A adrenergic receptor (`CHEMBL1867`).

**On-Target Repurposing Liability:** Nanomolar AT1R antagonism (`IC50 = 1.2–5.2 nM`) creates a severe hemodynamic ceiling (hypotension) against any unverified micromolar/sub-micromolar kinase engagement.

---

## 4. Human Pharmacokinetics, Oral Bioavailability & Unbound Exposure
- **Oral Bioavailability (%F) & Prodrug-like Metabolism:** Parent tasosartan exhibits **low direct human oral bioavailability (~3–7%)** due to rapid, extensive first-pass/hepatic conversion into its long-acting active metabolite **enoltasosartan** (`PMID:11046101`, `PMID:11683476`).
- **Clinical Dosing & Protein Binding:** Evaluated at `50–200 mg/day` oral once-daily doses in hypertension trials (`PMID:9878944`, `PMID:10709151`). Both tasosartan and enoltasosartan display **very high plasma protein binding (>98–99% bound to albumin)**, a known confounding factor in systemic free-drug exposure (`PMID:11046101`).
- **Unbound $C_{\text{max}}$ vs. ROCK2:** Because parent tasosartan undergoes rapid conversion to enoltasosartan and is >98–99% protein-bound, unbound parent $C_{\text{max}}$ in plasma is severely restricted while AT1R (`1.2–5.2 nM`) is saturated at low clinical exposure. Furthermore, the docked ligand (`CHEMBL432162`) is the parent molecule rather than the predominant circulating metabolite enoltasosartan.

---

## 5. Clinical Safety & Discontinuation Summary
- **Hepatotoxicity / DILI (Disqualifying):** Tasosartan was **withdrawn from FDA NDA review and discontinued in late-stage clinical development** following a high incidence of **liver transaminase elevations (ALT/AST > 3× ULN)** and **drug-induced liver injury (DILI) cases meeting Hy's Law criteria** in Phase 3 trials.
- **ClinicalTrials.gov:** `0` registered trials (`clinical_trials_count: 0`), reflecting pre-registry discontinuation.
- **Conclusion:** Despite strong in silico docking (`-10.07 kcal/mol`) and novelty against ROCK2 (`UniProt: O75116`), clinical DILI withdrawal, low parent %F (~3–7%), >98–99% protein binding, and `1.2–5.2 nM` AT1R potency preclude further advancement.