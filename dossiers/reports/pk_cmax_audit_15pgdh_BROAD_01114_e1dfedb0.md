<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01114 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics & Safety Audit: Cinacalcet (`15pgdh_BROAD_01114`)

## 1. Candidate & Target Summary
- **Candidate:** Cinacalcet (`BROAD_01114`, PubChem `CID 156419`, CAS `226256-56-0`, MW `357.4 g/mol`, `XLogP 6.1`, `6` rotatable bonds)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15-PGDH`)
- **Docking Consensus:** `-9.992 kcal/mol` (`md_verdict: null`)
- **Audit Verdict:** **`PK_SAFETY_BLOCK`** (compounded by low unbound systemic exposure at tolerated doses)

---

## 2. Human Dosing & Clinical Pharmacokinetics (FDA Label & PubMed)
Per the FDA prescribing information (Sensipar / cinacalcet tablets) and healthy-subject PK studies:

| PK Parameter | Verified Value | Notes / Source |
| :--- | :--- | :--- |
| **Clinical Oral Dosing** | **30–180 mg QD** (SHPT in CKD on dialysis); **30 mg BID up to 90 mg QID** (parathyroid carcinoma / primary HPT) | Taken whole with food or shortly after a meal; titrate q2–4 weeks |
| **Oral Bioavailability (`%F`)** | **20%–25%** | Significant first-pass metabolism; high-fat meal increases `Cmax` by `+82%` and `AUC` by `+68%` (low-fat: `+65%` `Cmax`, `+50%` `AUC`) |
| **Time to Peak (`Tmax`)** | **2–6 hours** | Corresponds with iPTH nadir |
| **Volume of Distribution (`Vd`)** | **~1000 L** | Extensive extravascular distribution; blood-to-plasma ratio `0.80` at `10 ng/mL` |
| **Plasma Protein Binding (`fu`)** | **93%–97%** (`fu = 0.03–0.07`) | Heavily protein-bound; limits free fraction |
| **Elimination Half-Life (`t1/2`)** | Biphasic: **~6 h** (initial), **30–40 h** (terminal) | Steady state in `~7 days`; accumulation ratio `~2×` (QD) and `2–5×` (BID) |

### Peak Plasma `Cmax` (Total & Unbound)
Using MW `357.4 g/mol` and `fu = 0.03–0.07` (with dose-proportionality across `30–180 mg` QD):
- **Single-dose healthy subjects (PubMed PK):**
  - `25 mg`: `~7.7 ng/mL` (`21.5 nM` total → **`0.65–1.51 nM` unbound**)
  - `50 mg`: `~12–17 ng/mL` (`33.6–47.6 nM` total → **`1.01–3.33 nM` unbound**)
  - `75 mg`: `~14–28 ng/mL` (`39.2–78.3 nM` total → **`1.18–5.48 nM` unbound**)
  - `100 mg`: `~31 ng/mL` (`86.7 nM` total → **`2.60–6.07 nM` unbound**)
- **Steady-state daily dosing:**
  - `50 mg/day` steady-state: mean `Cmax,ss` `~20.6 ng/mL` (`57.6 nM` total → **`1.73–4.03 nM` unbound**)
  - `30 mg QD` (starting dose, scaled): `~12.4 ng/mL` (`~34.6 nM` total → **`~1.0–2.4 nM` unbound**)
  - `60 mg QD` (typical median dose, scaled): `~24.7 ng/mL` (`~69.2 nM` total → **`~2.1–4.8 nM` unbound**)
  - `180 mg QD` (max dialysis dose, scaled): `~74.2 ng/mL` (`~207.5 nM` total → **`~6.2–14.5 nM` unbound**)

---

## 3. Blood-Brain Barrier (BBB) Penetration
- Despite high lipophilicity (`XLogP 6.1`) and large `Vd` (`~1000 L`), quantitative human CSF/brain `Kp,uu` is not established in the FDA label.
- Regulatory/preclinical data indicate partial BBB penetration alongside access to circumventricular organs lacking a tight BBB (e.g., area postrema, mediating visceral malaise/nausea) and CNS `CaSR` sites (hypothalamus, hindbrain), with seizures linked to acute serum calcium drops.

---

## 4. Target Potency Comparison & ClinicalTrials.gov Check
- **Potency vs. Unbound Exposure:** There is no experimental biochemical or cellular `IC50`/`Ki` confirming cinacalcet inhibits `15-PGDH`. Its consensus docking score (`-9.992 kcal/mol`) represents an unvalidated computational hit (typically corresponding to high-nanomolar to micromolar affinity if active). By comparison, the dedicated `15-PGDH` inhibitor `SW033291` requires `Ki ~0.1 nM` / `IC50 ~1.5 nM` biochemically to achieve cellular `PGE2` elevation at `EC50 ~75 nM` (A549 cells). Cinacalcet's unbound plasma `Cmax` at standard `30–60 mg/day` dosing (**`1.0–4.8 nM`**) is `~15–75×` lower than `75 nM` and insufficient for typical repurposed enzyme inhibition without high-dose escalation.
- **Note on Indirect Pathway Cross-talk:** Literature (`PMID:37153788`) indicates `CaSR` signaling itself modulates `PGE2` pathways in intestinal inflammation, confounding any non-specific `PGE2` phenotype.
- **ClinicalTrials.gov Audit:** `86` total trials found for cinacalcet (`10` returned with `aging OR elderly OR frailty OR sarcopenia OR muscle`; `36` with `alzheimer OR dementia OR cognition OR bone`). None evaluate `15-PGDH` inhibition, sarcopenia, or healthy aging; studies focus on CKD-MBD, secondary/post-transplant hyperparathyroidism, and dialysis bone/mineral metabolism (e.g., `NCT00975000` Phase 3 post-transplant HPT; `NCT01447368` dialysis vs. parathyroidectomy; `NCT00656032` Phase 2 ESRD inflammation/insulin resistance; `NCT03603444` Ca/P ratio; `NCT06288451` DePTH; `NCT07049718` dialysis vibration training; `NCT01277510` terminated pediatric CKD).

---

## 5. Safety Block Assessment (`PK_SAFETY_BLOCK`)
Cinacalcet is a potent positive allosteric modulator of the parathyroid calcium-sensing receptor (`CaSR`). Per the FDA label:
1. **Severe On-Target Hypocalcemia in Non-Dialysis Patients:** Cinacalcet is **not indicated** in non-dialysis CKD; in a 32-week Phase 3 trial (`n = 404`, median `60 mg/day`), **80% of cinacalcet-treated patients developed hypocalcemia (`< 8.4 mg/dL`) vs. 5% on placebo**.
2. **Life-Threatening & Fatal Sequelae:** Hypocalcemia causes paresthesias, tetany, **seizures, QT interval prolongation, and ventricular arrhythmia** (with fatal outcomes reported), alongside risks of hypotension/worsening heart failure, upper GI bleeding, and adynamic bone disease (`iPTH < 100 pg/mL`).
3. **Conclusion:** Chronic administration or dose escalation in normocalcemic aging populations to pursue putative `15-PGDH` inhibition is clinically blocked by severe `CaSR`-mediated hypocalcemia and arrhythmia/seizure toxicity, while standard tolerated exposures (`1.0–4.8 nM` unbound) remain low.