<!-- task_key=red_team_audit:rock2_CHEMBL372205 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Lecozotan (`CHEMBL372205`) vs. ROCK2 (`rock2`)

**Verdict: `DOWNGRADE_RISK`** — Halt further GPU MD compute. Challenge to `prior_verdict` (`UNCERTAIN_NEEDS_DATA`): while `prior_reason` focuses on needing ROCK2 IC50, hERG, and 5-HT1A selectivity assays, clinical pharmacology and ChEMBL ADMET evidence reveal an unfavorable **unbound-exposure ceiling**, **99.1% human plasma protein binding**, **on-target CNS/serotonergic toxicity**, and a **BSEP cholestatic DILI flag** that make chronic ROCK2 repurposing clinically unviable unless Lecozotan proves to be a sub-nanomolar ROCK2 inhibitor.

---

### 1. PubMed Novelty & Target Plausibility
- **ROCK2 Literature Overlap:** **None found** (`pubmed_novelty: []`, confirmed via web/literature checks). Lecozotan (`SRA-333`, `WAY-161333`) has zero published biochemical or cellular activity against ROCK2 or any Rho-associated kinase; known ROCK inhibitors (e.g., fasudil, netarsudil) rely on distinct kinase hinge-binding chemotypes.
- **Primary Pharmacology (`CHEMBL214`):** Potent, silent human 5-HT1A receptor antagonist with **`Ki = 1.6 nM`** (`pChEMBL = 8.80`), cAMP **`IC50 = 25.0 nM`** (`Emax = 0.0%`), and `[35S]GTPγS` **`IC50 = 42.0 nM`** (`Emax = 0.0%`).
- **Computational Prior:** Docking (`consensus_kcal = -9.875 kcal/mol`, `STABLE_BINDER 1.126 Å`, `md_verdict = null`) is purely unvalidated *in silico* binding.

### 2. Oral Bioavailability, Human PPB & Clinical PK Realism
- **Absorption & Kinetics (`PMID: 19523013`, `PMC2675040`):** Orally active in humans with rapid absorption, linear dose-proportional `Cmax`/`AUC`, `t1/2 ≈ 6–8 h`, and `~35%` lower `CL/F` in elderly subjects. Exact absolute human `%F` and numeric `Cmax` (`ng/mL`) are not reported in public abstracts/OA XML, representing an unquantified PK data gap.
- **Severe Human Plasma Protein Binding (`CHEMBL612558`):** Equilibrium dialysis in whole human plasma shows **99.1% bound (`fu = 0.009`)**, markedly tighter than in rat (`82.05%`), mouse (`86.05%`), or guinea pig (`86.05%`).
- **MTD Ceiling & Unbound Exposure Mismatch:**
  - In Phase I ascending-dose studies (`PMID: 19523013`), single-dose MTD was **`10 mg`** and multiple-dose MTD was **`>10 mg` (`5 mg q12h`)**, capped by `tmax`-coincident CNS adverse events (**paraesthesia, dizziness, visual disturbances**).
  - In the `[11C]WAY-100635` brain PET study (`PMID: 17507923`), a single `5 mg` dose achieved **`44%` (young), `63%` (elderly), and `55%` (AD)** brain 5-HT1A receptor occupancy (RO), with steady-state `5 mg q12h` predicted to reach **`~70%` peak RO**.
  - **Red-Team Implication:** Because clinically tolerated doses are hard-capped at `5 mg q12h`—already saturating ~70% of central 5-HT1A receptors (`Ki = 1.6 nM`) under `99.1%` PPB—free plasma/brain concentrations at human MTD are strictly in the low single-digit nanomolar range. Off-target ROCK2 engagement without intolerable 5-HT1A blockade is implausible unless ROCK2 `IC50` were `< 1–5 nM`.

### 3. Regimen & Clinical Safety Fit
- **Classification:** **Not suitable as `CHRONIC_DAILY_CANDIDATE`** for aging repurposing; **`INTERMITTENT_PULSE_ONLY` at best (clinically non-viable for ROCK2 if `IC50 > ~5 nM`)** due to cumulative safety liabilities:
  1. **On-Target CNS & Serotonin Toxicity (`PMID: 19523013`, `PMID: 21733663`, `NCT00538889`):** Dose-limiting paraesthesia, dizziness, and visual disturbances at `tmax` above `5 mg q12h`; additionally, co-administration of lecozotan `10 mg` with citalopram `40 mg` produced **Hunter Serotonin Toxicity Criteria (HSTC)-confirmed mild serotonin toxicity** (hyperreflexia, hand tremor, palmoplantar sweating) in 1/43 healthy subjects, prompting discontinuation. This poses a major DDI contraindication in aging populations taking SSRIs.
  2. **Cholestatic DILI Alert (`CHEMBL6020`):** Inhibits human **Bile Salt Export Pump (BSEP)** with **`IC50 < 10,000 nM`** (`< 10 µM`).
  3. **QTc / Cardiac Risk (`NCT00499642`, `PMID: 19523013`):** Unlike the prior audit's emphasis on hERG as an uncharacterized blocker, Phase I studies reported no clinically relevant ECG changes and a dedicated moxifloxacin-controlled thorough QTc trial (`NCT00499642`) was completed, making hERG secondary to the 5-HT1A/PK/BSEP bottlenecks (though quantitative hERG `IC50` is absent from ChEMBL).
  4. **Program Status:** Discontinued by Wyeth/Pfizer after completing Phase 2/3 Alzheimer's trials (`NCT00151398`, `NCT00277810`) without regulatory advancement.

### 4. Lab & OTC Access
- **CAS & Availability:** Free base **CAS `434283-16-6`** (`CID: 10116877`); HCl salt **CAS `433282-68-9`**. Available strictly as a research chemical from specialty vendors (e.g., MedChemExpress, MedKoo Biosciences, Sigma-Aldrich/Merck distributors).
- **OTC / Generic Status:** **Neither OTC nor an approved generic** (discontinued Phase 3 investigational drug).

### Recommendation
Do **not** allocate GPU MD compute to `rock2_CHEMBL372205`. Only reconsider if a cheap, single-point enzymatic ROCK2 biochemical screen demonstrates `< 10 nM` inhibition—an unlikely threshold given its 5-HT1A (`1.6 nM`) CNS MTD ceiling, `99.1%` human PPB, and BSEP `< 10 µM` alert.