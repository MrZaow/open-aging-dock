<!-- task_key=pk_cmax_audit:rock2_BROAD_04224 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: Talniflumate (`BROAD_04224`) for ROCK2

### 1. Compound Identity & Prodrug Liability
* **Candidate:** Talniflumate (`BROAD_04224`; CAS `66898-62-2`; PubChem CID `48229`; MW `414.3 g/mol`; XLogP `5.3`).
* **Critical Prodrug Behavior:** Talniflumate is a lipophilic **phthalidyl ester prodrug of niflumic acid** (MW `282.22 g/mol`), a fenamate-class NSAID (COX-1/COX-2 inhibitor and CaCC/TMEM16A blocker) engineered to reduce direct upper-GI mucosal irritation. Upon oral administration, talniflumate undergoes rapid, near-complete pre-systemic/first-pass esterase hydrolysis into **niflumic acid**. Consequently, human clinical PK studies quantify plasma **niflumic acid** rather than intact talniflumate (PMID: `27879193`, `21327911`).

---

### 2. Human Dosing, Oral Bioavailability (%F), and Plasma Cmax
* **Regulatory & Clinical Dosing:** Not FDA-approved in the US; marketed ex-US (e.g., *Somalgen* in South Korea/Argentina) as **370 mg** oral tablets for rheumatoid/inflammatory disorders and studied as a mucoregulator. Standard clinical/PK trial regimens are **370 mg** single/TID or **740 mg** (2 × 370 mg tablets) single oral doses (PMID: `27879193`, `32095470`).
* **Oral Bioavailability (`%F`):**
  * **Intact Talniflumate:** Effectively **~0% systemic `%F`** due to rapid esterase cleavage to niflumic acid during/prior to absorption.
  * **Active Metabolite (Niflumic Acid):** Direct oral niflumic acid exhibits near **~100%** systemic availability, whereas absorption from talniflumate tablets is dissolution-limited (poor, pH-dependent aqueous solubility) and **strongly increased by food or co-administered antacids** (e.g., magnesium hydroxide; PMID: `21327911`).
* **Human Peak Plasma $C_{\max}$ &PK Parameters (370 mg fasted, PMID: `27879193`):**
  * **Total $C_{\max}$ (niflumic acid):** **286.8 ± 193 to 290.7 ± 199 µg/L** (`0.287–0.291 µg/mL`), corresponding to **1.02–1.03 µM** (`1,016–1,030 nM`, using niflumic acid MW `282.22 g/mol`). Mean $\text{AUC}_{\text{last}}$ is **1,151–1,154 µg·h/L**. At 740 mg or postprandial dosing, total $C_{\max}$ scales higher (~2–3 µM).
  * **Plasma Protein Binding ($f_u$):** Niflumic acid is extensively bound to plasma albumin (**95%–98%**, $f_u \approx 0.02\text{–}0.05$).
  * **Unbound $C_{\max}$:**
    * **Intact talniflumate:** **~0 nM** (negligible/undetectable in human plasma).
    * **Niflumic acid (370 mg fasted):** **~20–52 nM** (`0.020–0.052 µM`); ~40–150 nM even under fed/740 mg conditions.
  * **Elimination Half-Life ($t_{1/2}$) & Distribution:** Short $t_{1/2}$ of **~2.0–2.5 hours**; small $V_d$ of **~0.12–0.35 L/kg** (consistent with high albumin binding).

---

### 3. BBB Penetration & Exposure vs. Predicted ROCK2 Potency
* **BBB / CNS Penetration:** Quantitative human CSF/plasma ratios or $K_{p,uu,\text{brain}}$ are not established in clinical PK labels. Preclinically, talniflumate/niflumic acid shows functional CNS engagement (e.g., astrocytic ASCT2/NLRP3 modulation in Parkinson's disease models; choroid plexus ion-transport inhibition), though ex vivo CNS channel effects typically require **10–100 µM** bath concentrations—orders of magnitude above human unbound plasma $C_{\max}$ (~20–52 nM).
* **Exposure vs. ROCK2 Target Potency (`consensus_kcal = -10.132`):**
  * A consensus docking score of `-10.132 kcal/mol` formally corresponds to an idealized $\Delta G$-derived $K_d \approx 37\text{ nM}$ ($T = 298\text{ K}$), though uncalibrated docking scores routinely overestimate biochemical potency by 10–1,000-fold (typical micromolar true hits).
  * **Critical Mismatch:** The docked ligand (`BROAD_04224`) includes the bulky, lipophilic phthalidyl ester (`MW 414.3`) that is **cleaved before entering systemic circulation**. Thus, intact talniflumate exposure at ROCK2 is **~0 nM**, while its circulating metabolite niflumic acid (`~20–52 nM` unbound $C_{\max}$, $t_{1/2} \approx 2\text{–}2.5\text{ h}$) lacks experimental ROCK2 biochemical validation and exhibits off-target pharmacology (COX, CaCC) at micromolar concentrations.
* **ClinicalTrials.gov Aging Context:** Only 2 trials were retrieved (`NCT02384928`, Phase NA, completed sciatic pain study using talniflumate as comparator; `NCT06777537`, Phase 4, not yet recruiting breast cancer neoadjuvant study). **No aging, longevity, or senescence clinical trials exist.**

---

### 4. Safety Considerations & Verdict
* **Safety Context:** As a fenamate NSAID prodrug, chronic systemic dosing in older adults carries class-related **gastrointestinal, renal, and cardiovascular** NSAID risks (despite improved upper-GI tolerance relative to parent niflumic acid), preventing high-dose escalation to reach micromolar unbound plasma levels.
* **Formulation Workarounds:** Administering with food/antacids or developing non-hydrolyzable analogs/targeted delivery would alter PK, but oral talniflumate itself cannot deliver intact ester systemically.
* **Verdict:** **`PK_LOW_EXPOSURE`** — Intact talniflumate has ~0% systemic bioavailability due to rapid esterase hydrolysis to niflumic acid, and unbound niflumic acid exposure (~20–52 nM at 370 mg fasted, $t_{1/2}$ ~2–2.5 h) with pH/food-dependent absorption is insufficient for sustained ROCK2 engagement alongside chronic NSAID dose limits.