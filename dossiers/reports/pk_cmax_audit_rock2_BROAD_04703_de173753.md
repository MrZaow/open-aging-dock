<!-- task_key=pk_cmax_audit:rock2_BROAD_04703 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics & Exposure Audit: Xaliproden (SR57746A) for ROCK2 (`rock2_BROAD_04703`)

## 1. Compound & Physicochemical Profile
* **Name / Synonyms:** Xaliproden (`SR57746`, `SR57746A` HCl, Xaprila)
* **Identifiers:** CAS `135354-02-8` | PubChem CID `128919` | ChEMBL `CHEMBL1512580` (free base), `CHEMBL3183486` (HCl salt)
* **Formula / MW:** `C24H22F3N`, `381.44 g/mol` (free base; `417.90 g/mol` HCl)
* **Physicochemical Properties (PubChem / ChEMBL):** `XLogP = 6.2` (`ALogP = 6.19`), `PSA = 3.24 Å²`, `HBD = 0`, `HBA = 1`, `Rotatable bonds = 4`, `3` aromatic rings (`1` Lipinski Ro5 violation due to lipophilicity).

---

## 2. Human Clinical Dosing & Regulatory Status
* **Regulatory Status:** **Not FDA- or EMA-approved.** Developed by Sanofi-Aventis and **discontinued in 2007–2008** after failing primary efficacy endpoints in Phase 3 trials for Alzheimer's disease and amyotrophic lateral sclerosis (ALS), with ongoing chemotherapy-induced peripheral neuropathy (CIPN) trials subsequently terminated (PMID `19814656`, `19616185`; `NCT00603577`). No FDA or EMA prescribing label exists.
* **Verified Clinical Oral Regimens:**
  * **Alzheimer's Disease (Phase 3, 18 months):** `0.25 mg/day` or `0.5 mg/day` orally after a 3-month titration phase (`NCT00103649`, `NCT00104013`).
  * **ALS (Phase 2/3, monotherapy & add-on to riluzole):** `1 mg` or `2 mg` orally once daily (PMID `15204011`, `15204012`).
  * **Oxaliplatin CIPN (Phase 3, 6 months):** `1.0 mg` oral capsule once daily (`NCT00603577`).

---

## 3. Human Pharmacokinetics (`%F`, `Cmax`, `fu`, `t1/2`, BBB)
* **Primary PK Data Availability:** Because clinical development was abandoned prior to regulatory filing and Sanofi did not publish human clinical PK datasets in indexed PubMed/EuropePMC papers, **verified human absolute oral bioavailability (`%F`), total `Cmax`, plasma protein binding (`fu`), and definitive human `t1/2` are not publicly available** in FDA/EMA labels or primary PubMed literature.
* **Preclinical & Physicochemical Exposure Inference (Explicitly Marked as Inferred):**
  * **Oral Absorption & Dose Scale:** Orally active in humans and rodents (`0.25–2 mg/day` = `0.66–5.24 µmol/day`).
  * **Protein Binding (`fu`) & Distribution:** Very high lipophilicity (`XLogP = 6.2`, tertiary amine with `PSA = 3.24 Å²`) strongly predicts **extensive plasma protein binding (`fu` likely `< 0.01–0.05`)** and a large volume of distribution (`Vd`).
  * **Estimated Unbound `Cmax`:** Even assuming favorable oral absorption (`%F ~ 30–80%`) and typical CNS basic-amine distribution (`Vd ~ 100–500 L`), a `1–2 mg` oral dose would yield low total plasma `Cmax` (single-digit to low tens of `nM`) and **sub-nanomolar to ~1 nM unbound plasma `Cmax,u`**—unverified experimentally in humans.
  * **BBB Penetration:** High passive CNS permeability is supported by low `PSA` (`3.24 Å²`, `0` HBD) and confirmed in vivo in rodents by central `5-HT1A` receptor occupancy (`ID50 = 3.3–3.5 mg/kg p.o.` in mouse cortex/hippocampus, PMID `19508400`) and CNS neuroprotection (PMID `12021588`).

---

## 4. Target Potency Comparison (ROCK2 vs. Primary Target `5-HT1A`)
* **Primary Target (`5-HT1A`):** Xaliproden is a potent selective `5-HT1A` agonist with human `pKi = 9.00` (`Ki ≈ 1.0 nM`) and recombinant human `5-HT1A` GTPγS `pEC50 = 7.24–7.39` (`EC50 ≈ 41–58 nM`; PMID `19508400`). Dose-dependent **serotonergic adverse events** already occur at `1–2 mg/day` in Phase 3 ALS patients (PMID `15204012`), imposing a strict clinical dose ceiling.
* **ROCK2 Activity:** No experimental ROCK2 `IC50`/`Ki` is recorded in ChEMBL (`CHEMBL1512580`/`CHEMBL3183486`) or PubChem BioAssays (88 assays; only weak/inactive off-target screening hits at `5.6–117 µM`). In vitro neurotrophic/non-receptor cellular effects typically require `~1 µM` (PMID `10602316`). Despite a favorable computational consensus docking score (`-10.945 kcal/mol`, `STABLE_BINDER`), **sub-nanomolar/low-nanomolar unbound human `Cmax`** at `0.25–2 mg/day` cannot achieve reliable ROCK2 target engagement (`Cmax,u / IC50 << 1`) without exceeding the `5-HT1A` tolerability ceiling, and human PK remains unverified.

---

## 5. Aging-Relevant ClinicalTrials.gov & Safety Signals
* **`NCT00103649`** (Phase 3, Completed, `n = 1,306`): 18-month Alzheimer's disease study (`hasResults = False`).
* **`NCT00104013`** (Phase 3, Completed, `n = 1,455`): 18-month Alzheimer's disease study (`hasResults = False`).
* **`NCT00305188`** (Phase 3, Completed, `n = 879`) & **`NCT00272051`** (Phase 3, Completed, `n = 620`): Oxaliplatin/5-FU/LV neurotoxicity prevention (`hasResults = False`).
* **`NCT00603577`** (Phase 3, Terminated, `n = 102`): `1.0 mg` QD for oxaliplatin neuropathy recovery; halted due to *"development of product discontinued"*.
* **Safety & Attrition Caveats:** While chronic oral tolerability in AD/ALS Phase 3 was generally manageable (PMID `15204012`, `27110092`), 18-month AD trials saw 33–46% premature discontinuations, `1–2 mg/day` produced dose-dependent serotonergic side effects (PMID `15204012`), and preclinical rat data showed **+300% circulating TGF-β1 induction** that exacerbated radiation-induced intestinal injury and myocardial fibrosis (PMID `23936211`).

---

## 6. Verdict: `PK_LOW_EXPOSURE`
Xaliproden is a discontinued Phase 3 `5-HT1A` agonist with **no published human `%F`, `Cmax`, or `fu`**, ultra-low clinical dosing (`0.25–2 mg/day`) capped by potent `5-HT1A` (`Ki ~ 1 nM`) serotonergic side effects, and high lipophilicity (`XLogP 6.2`) predicting very low unbound plasma `Cmax` (estimated sub-nM to ~1 nM). Unverified PK and insufficient free systemic exposure preclude credible ROCK2 inhibition in humans.