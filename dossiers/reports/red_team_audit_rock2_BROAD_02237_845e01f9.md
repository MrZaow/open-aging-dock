<!-- task_key=red_team_audit:rock2_BROAD_02237 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Indacaterol (`BROAD_02237`) vs. ROCK2 (`CHEMBL2973`)

### 1. Executive Critique of Prior Verdict & Reason
- **Prior verdict (`UNCERTAIN_NEEDS_DATA`) vs. current state:** The prior reason cited *"zero biochemical/MD data"*, which is now partially superseded because MD has completed with `STABLE_BINDER` (`md_rmsd_mean_A` = 2.015 Å; consensus docking = `-10.006 kcal/mol`). However, **no further GPU MD compute should be spent** on this candidate for systemic aging repurposing.
- **Challenge on oral bioavailability claim:** `prior_reason` characterizes oral bioavailability as *"negligible oral %F"*. Regulatory labels (Arcapta Neohaler / Onbrez Breezhaler) actually indicate an absolute inhaled bioavailability of **43–45%** (~75% pulmonary, ~25% GI absorption) and pure oral bioavailability of ~46% *relative* to inhalation (~20% absolute oral %F). Thus, GI absorption is modest rather than strictly zero—but this distinction does **not** rescue systemic repurposing because indacaterol is formulated solely for microgram-scale inhalation (75–300 µg/day) and systemic dose escalation is blocked by on-target $\beta_2$-adrenergic toxicity.

---

### 2. PubMed Novelty & Target Evidence
- **PubMed novelty verified:** `pubmed_novelty` is empty (`[]`), and a direct PubMed E-utilities query for `indacaterol AND (ROCK2 OR ROCK1 OR Rho-associated)` returned **0** publications.
- **ChEMBL / bioactivity context:** Indacaterol is a selective ultra-long-acting $\beta_2$-adrenergic receptor ($\text{ADRB2}$) agonist with no established kinase/ROCK2 inhibitory activity in ChEMBL. While structurally novel as a putative ROCK2 binder (`-10.006 kcal/mol`, MD RMSD `2.015 Å`), **zero biochemical ROCK2 $\text{IC}_{50}/K_d$ data** exist.

---

### 3. Clinical PK, Exposure Realism & Bioavailability
- **Physicochemical profile:** PubChem CID `6918554`, MW `392.5 g/mol`, XLogP `3.3`, 6 rotatable bonds.
- **Metabolism & clearance:** Metabolized via **UGT1A1** (phenolic O-glucuronidation) and **CYP3A4** (oxidative hydroxylation). Low-activity UGT1A1 `(TA)7/(TA)7` (Gilbert's) increases steady-state AUC/$C_{\text{max}}$ by only ~1.2-fold (no dose adjustment required).
- **Human $C_{\text{max}}$ vs. putative ROCK2 affinity:**
  - Inhaled steady-state (achieved in 12–15 days; accumulation ~1.7–1.9× for $C_{\text{max}}$, 2.9–3.8× for AUC) yields total $C_{\text{max,ss}}$ of **~300–600 pg/mL** (`0.76–1.53 nM`) at 150 µg/day and up to **~850 pg/mL** (`2.17 nM`) at 300 µg/day (and lower at 75 µg/day).
  - With **~95% plasma protein binding** (94.1–95.3% serum; 95.1–96.2% plasma; $f_u \approx 0.05$), clinical **unbound $C_{\text{max,ss}}$ is ~0.011–0.11 nM** across 75–300 µg/day.
  - Even using an optimistic docking-derived nominal $K_d \approx 45\text{ nM}$ (`-10.006 kcal/mol` at 298 K), clinical unbound $C_{\text{max}}$ is **~400× to >4,000× below** the putative ROCK2 threshold (and true biochemical $\text{IC}_{50}$ is typically even higher than docking estimates).
- **Delivery check:** Liposomal/inhalation formulations (e.g., PMID `42486206`) target pulmonary retention rather than safe systemic exposure; systemic liposomal/sublingual delivery would worsen $\beta_2$-AR systemic spill-over.

---

### 4. Regimen & Safety Fit (`REJECTED_CLINICAL_SAFETY` for Systemic Repurposing)
- **Primary on-target pharmacology liability:** Indacaterol is a potent, selective $\text{ADRB2}$ agonist ($K_i \approx 15\text{–}20.6\text{ nM}$) with 24-hour pharmacodynamic duration. Escalating systemic dosing by 400–4,000× to engage ROCK2 would produce severe, dose-limiting $\beta_2$-adrenergic toxicity (tachycardia, ventricular arrhythmias, hypokalemia, tremor, hyperglycemia).
- **Cardiac / hERG / Regulatory warnings:** Preclinical hERG $\text{IC}_{50}$ is **~3.1 µM** (safe at inhaled pg/mL exposures, but approached under massive systemic escalation). While the FDA removed the LABA asthma-related death Boxed Warning from single-ingredient COPD LABAs (Arcapta Neohaler) in May 2019, labels retain strict warnings for asthma-related events and **QTc prolongation** (especially with MAOIs/TCAs).
- **Classification:** **`REJECTED_CLINICAL_SAFETY`** for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` systemic ROCK2 repurposing. (Only non-systemic pulmonary target engagement or chemical scaffold redesign removing the $\beta_2$-AR ethanolamine-quinolone pharmacophore could ever be considered, neither of which justifies further MD on indacaterol itself.)

---

### 5. Lab & OTC Access
- **CAS & identifiers:** Verified CAS **`312753-06-3`** (PubChem CID `6918554`).
- **Clinical vs. research access:** **Not OTC** and **not a cheap oral generic**. Clinically Rx-only as an inhaled dry powder (e.g., `NCT00396604`, `NCT00624286`, `NCT01682863`, `NCT02634983`, `NCT02552160`); single-ingredient Arcapta Neohaler has been discontinued in the U.S., with sparse generic availability. Available for *in vitro* research from standard chemical vendors (e.g., MedChemExpress, Cayman Chemical) as indacaterol / indacaterol maleate.

---

### 6. Final Red-Team Verdict
**`DOWNGRADE_RISK`** — Halt additional GPU MD compute. Although `BROAD_02237` is a novel ROCK2 docking/MD hit (`-10.006 kcal/mol`, `2.015 Å` RMSD), systemic repurposing is clinically unviable due to a **400–>4,000× unbound $C_{\text{max}}$ deficit** (`0.011–0.11 nM`) and insurmountable **on-target $\beta_2$-AR cardiovascular toxicity** (`Ki ~15–20.6 nM`) upon dose escalation.