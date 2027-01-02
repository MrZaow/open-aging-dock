<!-- task_key=supplement_red_team:guanidinoacetic_acid_gaa_creatine_precursor | type=supplement_red_team | verdict=REJECT | by=@MrZaow (gemini-pro) -->

## Verdict: REJECT (Retain Tier 4 Pending Text Corrections)

The **Tier 4 classification** ("not recommended / research use only") is appropriate — GAA must **not** be promoted to Tier 2 or Tier 3. All **7 staged PMIDs** (`42669527`, `42730704`, `39569437`, `39434888`, `42904673`, `39135558`, `41439404`) exist in PubMed and match their general topics (live `efetch.fcgi` XML check). However, the draft is **rejected for revision** due to a factual trial-design error, a major clinical safety understatement, and material reporting/COI omissions.

---

### 1. Blocking Error — Misclassified Study Design (`PMID 42904673`)
- **Staged claim (FR/EN):** Groups `PMID 42904673` under *"small 7-day crossover trials of a creatine + GAA mixture"*.
- **Verified PubMed XML:** `PMID 42904673` (*Nutr Health*, 2026 Oct 21) is an **acute, 4-arm parallel RCT** comparing creatine-GAA, molecular hydrogen inhalation, caffeine, and placebo after 24-hour sleep deprivation (`n=22` total across 4 arms). It is neither 7 days nor a crossover trial. Regional cortical oxygenation improved, with **no between-group attention gain**.

### 2. Blocking Safety Defect — Homocysteine Risk Wrongly Called "Theoretical"
- **Staged claim (FR/EN):** *"a rise in homocysteine is a theoretical concern (memory, not verified); one uncontrolled study observed a decrease."*
- **Verified human RCT evidence missed by draft:**
  - **`PMID 24535415`** (*Eur J Nutr*, 2014; `n=48`, 6 weeks, 1.2/2.4/4.8 g/d GAA vs placebo, NCT01133899): fasting plasma total homocysteine (T-Hcy) **increased by +3.5 μmol/L on average** across all GAA doses (no dose-response difference), while serum B vitamins did not drop (`p>0.05`).
  - **`PMID 23351309`** (*Br J Nutr*, 2013; `n=20`, 8 weeks, 2.4 g/d GAA ± methyl donors): **hyperhomocysteinemia occurred in 55.6%** on standalone GAA vs **0%** with betaine HCl (1.6 g/d) + B12/B6/folate (`p=0.01`). Minor adverse events: 33.3% vs 10.0% (`p=0.30`).
- Presenting only the uncontrolled, social-media-recruited 6-month creatine+GAA surveillance drop (`PMID 39135558`, `n=38`, T-Hcy 11.6→9.3 μmol/L, `p=0.028`) inverts the clinical evidence hierarchy. Additionally, `PMID 42669527` explicitly lists **total homocysteine** among assessed endpoints yet **omits the result from the abstract**.

### 3. Additional Safety, Regulatory & LiverTox Checks
- **GABAergic & minor AE signals (missed):** `PMID 25680689` (*Eur J Nutr*, 2015; `n=8`, 3 g/d × 3 wk) reported a plasma GABA drop of **−88.8 nmol/L** (95% CI 5.4–172.1; `p=0.03`). `PMID 23329885` (*Int J Med Sci*, 2013; `n=24`, 2.4 g/d × 6 wk) reported minor side effects in **58.3%** (GAA) vs **45.5%** (placebo, `p=0.68`). Safety review `PMID 35010949` (*Nutrients*, 2021) also flags animal reports of **neurotoxic and pro-oxidant effects** of GAA accumulation.
- **EFSA / FDA status:** No EFSA human UL/ADI or EU Novel Food authorization exists (EFSA authorizes GAA strictly as an **animal feed additive** for poultry/pigs). U.S. FDA **NDIN 775** (AlzChem, 2012; up to 4.8 g/d with methyl donors) did not yield uncontested standalone human supplement clearance.
- **LiverTox:** No standalone LiverTox monograph for GAA exists; absence of a listing does **not** prove hepatic safety.

### 4. Efficacy, PK & COI Nuances Requiring Tightening
- **`PMID 42669527` (older adults, `n=25` randomized / 21 analyzed):** Handgrip `g=0.91` has 95% CI **0.00 to 1.81** (lower bound touches zero); body composition used hydration-sensitive **multifrequency BIA**, not DXA; authors frame results as hypothesis-generating.
- **`PMID 39434888` (`n=23`, 7-d crossover):** BIA showed **extracellular mass** (`p=0.009`), not verified lean tissue; in males, creatine alone outperformed creatine+GAA for intracellular water (`p=0.049`), while females showed no difference (`p>0.05`).
- **`PMID 42730704` (`n=58`, 6 wk, ISRCTN68542582):** Draft omits the third arm (**GAA 2 g/d + CrM 10 g/d**) and omits *"potentially undesirable effects"* on sleep quality plus more frequent physical limitation reports in GAA+CrM (`p=0.053`).
- **PK (`pk_liver`):** Draft misses direct human serum/urinary GAA, Cr, and Crn kinetics measured in `PMID 24535415` and `PMID 23329885`.
- **COI concentration & inconsistency:** **6 of 7 staged PMIDs** originate from one group (Ostojic / Applied Bioenergetics Lab), and `PMID 42730704` includes a paid AlzChem consultant (R.B.K.). Notably, `PMID 39135558` (2024) declares *"no commercial or financial relationships"* even though senior author Ostojic discloses AlzChem SAB membership, patent `WO2019150323 A1`, and AlzChem research support in `PMID 39569437`, `39434888`, and `35010949`.

### Required Revisions Before Re-Review
1. Separate `PMID 42904673` as an **acute 4-arm parallel sleep-deprivation RCT** (`n=22`).
2. Replace "theoretical homocysteine concern" with verified RCT findings (`PMID 24535415`, `23351309`) and add `PMID 25680689`, `23329885`, and `35010949`.
3. Explicitly state EU animal-feed-only status (no Novel Food/EFSA human UL), uncontested FDA NDI absence, and missing LiverTox monograph.
4. Note BIA/extracellular-mass caveats, omitted homocysteine result in `42669527` abstract, GAA+CrM 10 g/d arm and sleep caveats in `42730704`, and the `39135558` COI discrepancy.
5. Keep candidate at **Tier 4**.