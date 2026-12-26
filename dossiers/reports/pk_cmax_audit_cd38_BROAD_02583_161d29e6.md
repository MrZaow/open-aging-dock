<!-- task_key=pk_cmax_audit:cd38_BROAD_02583 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

# Clinical PK & Cmax Audit: Lumacaftor (`cd38_BROAD_02583`)

**Candidate:** Lumacaftor (`BROAD_02583`; PubChem CID `16678941`; CAS `936727-05-8`; MW `452.4 g/mol`; XLogP `4.4`)  
**Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`CD38`)  
**Computational Profile:** Consensus docking `-11.331 kcal/mol`, MD verdict `STABLE_BINDER`  
**Verdict:** `PK_REACHABLE_CHRONIC` (peripheral compartment conditional on sub-micromolar CD38 potency; negligible CNS exposure)

---

## 1. Human Dosing & Oral Bioavailability (`%F`)

* **Approved Regimen:** FDA/EMA-approved only as a fixed-dose oral combination with ivacaftor (**Orkambi**). Standard adult/adolescent (≥12 years) clinical dose is **lumacaftor 400 mg / ivacaftor 250 mg every 12 hours (800 mg/day lumacaftor)** administered with fat-containing food.
* **Oral Bioavailability (`%F`):** **Not determined** in humans (no intravenous formulation has been studied per FDA/EMA labels). Administration with a fat-containing meal increases systemic lumacaftor exposure approximately **2-fold** compared with the fasted state.

---

## 2. Human Pharmacokinetics & BBB Penetration

Parameters from the FDA/EMA Orkambi prescribing information and regulatory reviews (EMA EPAR / TGA AUSPAR):

| PK Parameter | Value | Notes / Conversion |
| :--- | :--- | :--- |
| **Steady-State Total $C_{\max}$** | `25.0 ± 7.96 µg/mL` | **55.3 µM** (`55,261 nM` at MW `452.4 g/mol`; ±1 SD `37.7–72.9 µM`) after 400 mg q12h fed |
| **Plasma Protein Binding** | `~99%` bound (`fu ≈ 0.01`) | Bound primarily to plasma albumin |
| **Steady-State Unbound $C_{\max}$** | `~0.25 µg/mL` | **~553 nM** (`0.55 µM`; ±1 SD `~377–729 nM`) |
| **Apparent Half-Life ($t_{1/2}$)** | `~26 hours` | In cystic fibrosis patients; supports sustained steady-state exposure with q12h dosing |
| **BBB Penetration** | Very low (`~50-fold` lower brain $C_{\max}$) | Rat tissue distribution studies show minimal CNS penetration (brain-to-plasma $C_{\max}$ ratio `~0.02`) |

---

## 3. Target Potency Comparison & Clinical Trial Landscape

* **Unbound $C_{\max}$ vs. CD38 Potency:** No experimental biochemical $IC_{50}$ or $K_i$ against human CD38 is reported for lumacaftor in published literature. However, steady-state unbound plasma $C_{\max}$ reaches **~553 nM** (`0.55 µM`), which is sufficient for chronic peripheral target engagement (e.g., circulating immune cells and peripheral tissues where CD38 acts as an $\text{NAD}^+$-consuming ecto-enzyme) **provided** true biochemical inhibition occurs at $IC_{50} \le 500\text{ nM}$. Conversely, if real potency is $>1\text{–}5\ \mu\text{M}$, peripheral coverage would be minimal, and **CNS CD38 inhibition is not feasible** due to the ~50-fold brain-to-plasma drop-off.
* **ClinicalTrials.gov Audit (5 trials sampled; 0 aging/CD38 trials):**
  * No ClinicalTrials.gov or PubMed studies evaluate lumacaftor for CD38 inhibition, NAD+ restoration, cellular senescence, or aging.
  * Existing clinical studies focus on cystic fibrosis and PK/DDI characterization:
    * `NCT01768663` (Phase 1, Completed): DDI study with ciprofloxacin, itraconazole, and rifampin.
    * `NCT01888393` (Phase 1, Completed): PK in moderate hepatic impairment vs. healthy subjects.
    * `NCT02807415` (Completed): CFTR activation (ICM) by lumacaftor/ivacaftor.
    * `NCT02875366` (Phase 4, Completed): Exercise tolerance in F508del-CFTR homozygous CF patients.
    * `NCT04415268` (Withdrawn): CFTR modulator and exercise study.
  * Recent PubMed safety/PK records include 96-week pediatric open-label safety (`PMID:42935985`), pregnancy scoping review (`PMID:42778208`), and human plasma RP-UPLC bioanalysis (`PMID:42562396`).

---

## 4. Safety, DDI & Repurposing Constraints

Although `PK_REACHABLE_CHRONIC` for peripheral systemic exposure, translational geroscience use faces key practical liabilities noted on FDA/EMA labels:
1. **Strong CYP3A Induction:** Lumacaftor strongly induces CYP3A, creating major drug–drug interaction risks in older adults on polypharmacy (narrow-therapeutic-index immunosuppressants, anticoagulants, statins, etc.).
2. **Organ & Tolerability Warnings:** Warnings for hepatic decompensation/liver failure in pre-existing cirrhosis, respiratory events (dyspnea, chest discomfort, bronchospasm), elevated blood pressure, and cataracts in pediatric patients.
3. **Co-formulation:** Clinically available only combined with ivacaftor (Orkambi), not as standalone lumacaftor.

---

## 5. Conclusion

**Verdict:** `PK_REACHABLE_CHRONIC` — Chronic twice-daily oral dosing (`400 mg q12h` fed) achieves **~553 nM** unbound steady-state plasma $C_{\max}$ with a **~26 h** half-life, making peripheral CD38 pharmacologically reachable if wet-lab assays confirm sub-micromolar CD38 potency ($IC_{50} \le 500\text{ nM}$). Next step: biochemical CD38 enzymatic assay prior to any repurposing consideration, keeping strong CYP3A induction and hepatic/BP warnings in view.