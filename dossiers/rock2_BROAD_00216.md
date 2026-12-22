# Tier 1 Primary Audit: Adoprazine (SLV-313) × ROCK2

## 1. Candidate & Target Identity
- **Compound:** Adoprazine (`SLV-313` / `SLV313`), `CHEMBL221692`, PubChem `CID:9887537`, **CAS `222551-17-9`** (free base; `C24H24FN3O2`, MW `405.47 g/mol`, XLogP `3.7`, ALogP `3.98`, PSA `37.83 Å²`, QED `0.66`, 0 Lipinski violations).
- **Commercial / Regulatory Status:** Discontinued investigational atypical antipsychotic (Solvay Pharmaceuticals / Abbott; ChEMBL `max_phase = 2.0`). **Not FDA/EMA-approved and not OTC**; available solely as a research reagent (e.g., MedChemExpress, TargetMol).
- **Target:** Rho-associated protein kinase 2 (**ROCK2**), `CHEMBL2973`, `UniProt:O75116`.
- **In Silico Docking (BroadHub):** Consensus score **`-10.707 kcal/mol`** (`conf1 = -10.708`, `conf2 = -10.706`), `17` contacts (`3` polar) engaging `ALA102_A, ALA119_A, ARG100_A, ASP232_A, GLU105_A, GLU170_A, GLY101_A, GLY104_A, GLY99_A, ILE98_A`. `max_tanimoto = 0.2169` indicates high structural novelty vs. known ROCK2 inhibitors. Molecular dynamics (`md_verdict`) has **not** yet been run.

---

## 2. PubMed Novelty & Target Validation
- **PubMed Novelty:** `0` articles in PubMed link `adoprazine` / `SLV-313` to `ROCK2` (`UniProt:O75116`), Rho kinase, cellular senescence, aging, or longevity (15 PubMed records exist for `SLV-313` / `adoprazine`, all focused on CNS schizophrenia/antipsychotic or monoaminergic pharmacology, e.g., `PMID:24164194`, `PMID:21394633`, `PMID:17880057`, `PMID:15707540`).
- **Experimental ROCK2 Activity Gap:** There are **zero** experimental `ROCK2` (`CHEMBL2973`) `IC50` or `Ki` measurements for `CHEMBL221692` in ChEMBL or PubMed.

---

## 3. ChEMBL Polypharmacology & Off-Target Ceiling
Adoprazine is a potent, BBB-penetrant (`PSA 37.83 Å²`, `XLogP 3.7`) CNS monoaminergic ligand (`CHEMBL1148822` / `PMID:17880057`; `CHEMBL1141420` / `PMID:17300168`; `PMID:15707540`; `PMID:16710314`):
- **5-HT1A receptor (`CHEMBL214`, `CHEMBL273`):** Full/partial agonist, `Ki = 0.794 nM` (`pKi 9.10`) to `2.291 nM` (`pKi 8.64`), `EC50 = 5.888 nM`.
- **Dopamine D2 receptor (`CHEMBL217`, `CHEMBL339`):** Antagonist, `Ki = 3.981 nM` (`pKi 8.40`, `pKb = 7.81`).
- **Dopamine D3 receptor (`CHEMBL234`):** Antagonist, `Ki = 3.981 nM` (`pKi 8.40`).
- **Dopamine D4 receptor (`CHEMBL219`):** `Ki = 10.0 nM` (`pKi 8.00`).
- **5-HT2B receptor (`CHEMBL1833`):** `Ki = 12.59 nM` (`pKi 7.90`) — major cardiac valvulopathy watchpoint for chronic systemic exposure if agonistic/active in vivo.
- **Secondary monoaminergic hits:** `5-HT7` (`CHEMBL3155`, `Ki = 63.1 nM`), `5-HT2A` (`CHEMBL224`/`CHEMBL322`, `Ki = 251.2–724.4 nM`), `alpha1-adrenergic` (`CHEMBL1907610`, `Ki = 501.2 nM`).
- **Low basal cytotoxicity / unrelated screens (`CHEMBL4303101`):** Caco-2 `CC50 = 75,900 nM` (`75.9 µM`); SARS-CoV-2 `IC50 = 18,590 nM` (`18.59 µM`); HDAC6 (`CHEMBL1865`) inactive (`-30.8%` to `2.0%` inhibition).

**Selectivity Paradox:** Even if adoprazine bound ROCK2 in the sub-100 nM range, any systemic exposure capable of inhibiting ROCK2 would exceed its `0.79–3.98 nM` `5-HT1A`/`D2`/`D3` `Ki` by >10- to 100-fold, causing near-complete CNS dopamine D2/D3 blockade and 5-HT1A/5-HT2B engagement.

---

## 4. Human Oral Bioavailability (%F), PK, Clinical Dose & Unbound Cmax
- **Missing Published Human PK:** Numerical human oral bioavailability (`%F`), clinical mg doses, plasma protein binding, and unbound `Cmax` from Solvay/Abbott Phase 1/2 trials were **never published** in PubMed or ClinicalTrials.gov (`NCT00581243` and `NCT00620568`, evaluating sustained-release `SLV-313 SR` once daily for 14 days in schizophrenia/schizoaffective disorder, are both **`TERMINATED`** with `whyStopped` undisclosed).
- **Documented Human Cmax Tolerability Failure:** Patent/development disclosures report that immediate-release (IR) oral `SLV-313` produced sharp `Cmax` spikes in humans triggering acute CNS/tolerability adverse events not predicted by rat/dog toxicology, forcing reformulation to `SLV-313 SR` (active pyridine-N-oxide metabolites also contribute). Rat oral `ED50` values in ChEMBL (`0.32–1.7 mg/kg`, `CHEMBL1141420`) confirm oral absorption in rodents, but clinical development was ultimately terminated due to inadequate efficacy separation and a narrow PK therapeutic window.

---

## 5. Clinical Safety & Regimen Classification
- **Safety Assessment:** No black-box label, confirmed DILI, or hERG `IC50` is published (due to early termination), and basal Caco-2 cytotoxicity is low (`CC50 = 75.9 µM`). However, systemic geroprotective repurposing is disqualified by:
  1. Sub-nanomolar to low-nanomolar CNS neuroleptic/serotonergic pharmacology (`5-HT1A` `0.79 nM`, `D2`/`D3` `3.98 nM`, `5-HT2B` `12.59 nM`) creating severe CNS/EPS, endocrine (prolactin), autonomic, and potential `5-HT2B`-mediated cardiac valvulopathy liabilities.
  2. Documented `Cmax`-driven acute human intolerability (IR) and terminated Phase 1 SR trials (`NCT00581243`, `NCT00620568`) with unpublished human `Cmax,u` / `%F`.
  3. Availability of clinically validated, selective ROCK inhibitors (e.g., fasudil, ripasudil, belumosudil) without `D2`/`5-HT1A`/`5-HT2B` liability.
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** (unsuitable for either `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` systemic aging regimens).