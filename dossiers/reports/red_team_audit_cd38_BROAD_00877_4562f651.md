<!-- task_key=red_team_audit:cd38_BROAD_00877 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit Summary: `cd38_BROAD_00877` (Cabotegravir)

**Prior Verdict Challenged:** `PROMISING_NOVEL` (consensus `-10.636 kcal/mol`, MD `STABLE_BINDER`, mean RMSD `1.722 Å`)
**Red-Team Verdict:** `DOWNGRADE_RISK` — **Do not allocate additional GPU MD compute** prior to low-cost wet-lab validation, and downgrade expectation of clinical repurposing viability.

---

### 1. Compound Identity & PubMed Novelty
- **Verified Identity:** Cabotegravir (`CHEMBL2403238`, PubChem CID `54713659`, CAS `1051375-10-0` / `1264720-72-0`, InChIKey `WCWSTNLSLKSJPK-LKFCYVNXSA-N`, MW `405.36–405.4 g/mol`, PSA `100.87 Å²`). Note that the task JSON lists `"phase": "Phase 3"`, whereas `CHEMBL2403238` and FDA/EMA records confirm **Phase 4** approval (2021, ATC `J05AJ04`; Vocabria, Cabenuva, Apretude). The task SMILES (`C[C@H]1CO[C@@H]2Cn3cc(C(=O)NCc4ccc(F)cc4F)c(=O)c(O)c3C(=O)N12`) matches `CHEMBL2403238` canonical SMILES and is the same `(3S,11aR)` stereoisomer as PubChem CID `54713659`.
- **PubMed / ChEMBL Novelty:** There are **0 experimental CD38 enzymatic assays** for cabotegravir across `CHEMBL2403238` (58 recorded bioactivities, none on CD38) and PubMed/EuropePMC. The pre-fetched citation **PMID `42300985`** (Immunology, 2026) tracks `CD38+ HLA-DR+` T-cell activation as a clinical immunophenotyping marker in people with HIV switching to long-acting cabotegravir/rilpivirine—this reflects downstream immune-activation reduction from viral/ART dynamics, **not** direct inhibition of CD38 NADase or ADP-ribosyl cyclase catalysis. Direct CD38 target engagement is therefore novel but completely unvalidated.

---

### 2. PK Realism: Oral %F, Unbound Cmax (<40 nM), and Potency Gap
The `prior_reason` overstates systemic free drug exposure and underestimates the potency hurdle:
- **Unbound Oral Cmax Overestimated:** At the FDA-approved oral regimen (Vocabria 30 mg once daily), steady-state geometric mean total `Cmax` is `8.0 µg/mL` (5th–95th percentiles: `5.3–11.9 µg/mL`, or `~19.7 µM` total; range `13.1–29.4 µM`; `Tmax ≈ 3 h`). Because cabotegravir is **`>99.8%` plasma-protein bound** (`fu < 0.002`) per FDA labeling, the true **unbound oral Cmax is `< 39.5 nM`** (5th–95th range `< 26.2–58.7 nM`), contradicting the `59–197 nM` claim in `prior_reason` (which implicitly assumed `fu = 0.003–0.01`).
- **Oral %F and Distribution:** Absolute human oral `%F` is not established on the FDA label; preclinical ChEMBL data show low oral `%F` (`6.2%` in cynomolgus monkey, `8.0%` in dog) and ultra-low `Vdss` (`0.09–0.14 L/kg`), consistent with extreme albumin sequestration. Aqueous solubility is modest (`42.0 µg/mL`).
- **BBB / CSF Penetration:** Clinical CSF measurements on long-acting cabotegravir range from `11–13 ng/mL` (`~27–32 nM`), representing `0.30%–0.34%` of total plasma levels—confirming that unbound drug crosses the blood–brain barrier, but plateauing around `~30 nM`.
- **Target Potency & Pharmacophore Mismatch:** Unoptimized docking hits (`-10.636 kcal/mol`) rarely achieve sub-40 nM biochemical potency. Moreover, cabotegravir's carbamoyl-pyridone scaffold is engineered to chelate catalytic `Mg²⁺` in HIV-1 integrase (`CHEMBL3471`, cell-free `IC50 ≈ 0.22–3.0 nM`; cellular `0.2–1.3 nM`), whereas **CD38 is a metal-independent enzyme** (Glu226 nucleophile). Achieving `< 40 nM` CD38 inhibition without metal coordination is low-probability without empirical confirmation.

---

### 3. Chronic vs. Pulse Regimen Safety & Factual Errors in `prior_reason`
- **Boxed Warning Claim Is Incomplete/Inaccurate:** `prior_reason` claims *"no boxed warning"*. While **Vocabria** (oral) has no boxed warning, **Apretude** (cabotegravir LA injectable) carries an FDA **Boxed Warning** for *Risk of Drug Resistance with Use of Apretude for HIV-1 PrEP in Undiagnosed HIV-1 Infection*.
- **Primary Pharmacology Stewardship Hazard:** Deploying an HIV-1 integrase strand transfer inhibitor (INSTI) for chronic or pulsed geroprotection in HIV-untested or at-risk populations creates severe public-health risk of selecting INSTI-resistant HIV-1 variants if undiagnosed infection occurs.
- **Label Warnings (DILI, Hypersensitivity, CNS):** Both Vocabria and Apretude carry FDA *Warnings and Precautions* for:
  1. **Hepatotoxicity (DILI):** Requires liver chemistry monitoring and immediate discontinuation if suspected.
  2. **Severe Hypersensitivity Reactions:** Including Stevens–Johnson syndrome (SJS) and toxic epidermal necrolysis (TEN).
  3. **Depressive Disorders:** Depression and suicidality reported (relevant given `~27–32 nM` CNS/CSF exposure).
- **Cardiac / Off-Target Profile:** hERG/QT risk is low (no clinically significant QTc prolongation at therapeutic exposures). Known off-target liabilities include human renal transporters **OAT3 (`IC50 = 0.41 µM`)** and **OAT1 (`IC50 = 0.81 µM`)**, which sit `>10×` above unbound plasma `Cmax` but must be considered if supratherapeutic dosing were ever contemplated.

---

### 4. Vendor Access & Recommended Gate
- **CAS / Availability:** Cabotegravir (`CAS 1051375-10-0`) is commercially available off-the-shelf from major research suppliers (e.g., MedChemExpress, Cayman Chemical, Selleckchem).
- **Actionable Gate:** Halt further GPU MD compute on `cd38_BROAD_00877`. If still prioritized solely for tool-compound interest, run a single cheap recombinant human CD38 NADase/cyclase `IC50` assay (up to `10 µM` with a `≤ 40 nM` physiological-relevance cutoff and detergent/fluorescence-quenching control) before any additional in silico work.