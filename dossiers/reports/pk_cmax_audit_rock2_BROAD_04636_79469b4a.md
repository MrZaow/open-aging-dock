<!-- task_key=pk_cmax_audit:rock2_BROAD_04636 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Tier 10 PK & Cmax Audit — Vorapaxar (`rock2_BROAD_04636`)

**Candidate:** Vorapaxar (SCH 530348 / MK-5348; Zontivity)  
**Identifiers:** CAS `618385-01-6` | PubChem CID `10077130` | ChEMBL `CHEMBL493982`  
**Physicochemical:** MW `492.6` g/mol | XLogP `5.3` | Rotatable bonds `6`  
**Target:** Rho-associated protein kinase 2 (`ROCK2`, `rock2`) | `consensus_kcal`: `-10.282` kcal/mol (`md_verdict`: `null`)

---

### 1. Clinical Dosing Regimen & Oral Bioavailability (`%F`)
Per the FDA-approved prescribing information for Zontivity (DailyMed SPL `f2abe3ed-ed3d-4215-a489-b18341ce85bc`):
- **Standard Chronic Oral Regimen:** **2.08 mg vorapaxar free base** (equivalent to **2.5 mg vorapaxar sulfate**) orally **once daily**, with or without food, co-administered with aspirin and/or clopidogrel (no clinical experience as monotherapy).
- **Absolute Oral Bioavailability (`%F`):** **~100%** (established via a microdosing study; FDA label Section 12.3).
- **Absorption & Food Effect:** Rapidly absorbed with $T_{\max} = 1\text{ h}$ (range 1–2 h, fasted). In a 16-subject crossover study (PMID `27121935`), a high-fat meal reduced $C_{\max}$ by 21% (GMR fed/fasted 79.1%, 90% CI 67.6–92.5%) and delayed $T_{\max}$ by 45 min without affecting total exposure ($\text{AUC}_{0\text{–}72\text{h}}$ GMR 96.9%).

---

### 2. Human Plasma $C_{\max}$, Protein Binding, Half-Life & BBB Penetration
| PK Parameter | Verified Human Value | Source |
| :--- | :--- | :--- |
| **Single-dose total $C_{\max}$** (2.5 mg sulfate / 2.08 mg base, fasted) | **23.4 ng/mL** (90% CI: 20.7–26.4 ng/mL) = **47.5 nM** (0.0475 µM) | PMID `27121935` |
| **Accumulation & Steady-State ($C_{\max,\text{ss}}$)** | **5- to 6-fold accumulation** at Day 21 steady state → estimated **~117–140 ng/mL** (**~238–285 nM** total) | FDA label §12.3; PMID `27121935` |
| **Plasma Protein Binding ($f_u$)** | **$\ge 99\%$ bound** ($f_u \le 0.01$) to human serum albumin (parent & active metabolite M20) | FDA label §12.3 |
| **Single-dose unbound $C_{\max,u}$** | **$\le 0.48\text{ nM}$** ($\le 0.00048\ \mu\text{M}$) | Derived ($f_u \le 0.01$) |
| **Steady-state unbound $C_{\max,u}$** | **$\le 2.4\text{–}2.9\text{ nM}$** ($\le 0.0024\text{–}0.0029\ \mu\text{M}$) | Derived (5–6× accum., $f_u \le 0.01$) |
| **Volume of Distribution ($V_d$)** | **424 L** (95% CI: 351–512 L) | FDA label §12.3 |
| **Half-Life ($t_{1/2}$)** | Effective $t_{1/2} = 3\text{–}4\text{ days}$; terminal $t_{1/2} \approx 8\text{ days}$ (range 5–13 days) | FDA label §12.3 |
| **Metabolism & DDI** | CYP3A4 / CYP2J2; active metabolite M20 (~20% of parent AUC). Ketoconazole increases $C_{\max,\text{ss}}$ ~1.93×; rifampin lowers $C_{\max,\text{ss}}$ ~39% | FDA label §12.3; PMID `23426761` |
| **Age Effect** | Elderly (>65 y) show **+29% $C_{\max}$** and **+41% AUC** vs. young adults (40 mg single-dose study) | PMID `27121783` |

- **BBB Penetration:** No quantitative human CSF or $K_{p,\text{uu,brain}}$ is reported on the FDA label. As a lipophilic small molecule (XLogP 5.3, MW 492.6) with a large $V_d$ (424 L), vorapaxar crosses the BBB, which has motivated medicinal chemistry efforts toward peripherally restricted analogs to mitigate CNS bleeding risk.

---

### 3. Target Potency vs. Unbound Exposure & ClinicalTrials.gov Landscape
- **Potency vs. Exposure:** `consensus_kcal = -10.282` kcal/mol corresponds thermodynamically ($\Delta G = RT \ln K_d$) to a nominal $K_d \approx 29\text{–}56\text{ nM}$ (298–310 K), though docking scores frequently overestimate potency and no experimental ROCK2 assay exists for `CHEMBL493982` (50 ChEMBL records cover PAR-1 antagonism [$K_i = 1.1\text{–}13.0\text{ nM}$], platelet inhibition, and ADME). Even against a nominal 29–56 nM threshold, steady-state unbound plasma $C_{\max,u}$ ($\le 2.4\text{–}2.9\text{ nM}$) is **$\ge 10\text{–}20$-fold too low** for meaningful ROCK2 occupancy.
- **On-Target Safety Ceiling:** At the same $\le 2.4\text{–}2.9\text{ nM}$ unbound exposure, vorapaxar already saturates its primary target PAR-1 ($K_i = 1.1\text{–}13\text{ nM}$), producing $\ge 80\%$ inhibition of TRAP-induced platelet aggregation that persists **up to 4 weeks after discontinuation** with **no reversal agent**.
- **ClinicalTrials.gov Audit:** Zero trials target ROCK2, aging, frailty, or neurodegeneration. All identified trials evaluate cardiovascular/thrombotic or vascular endpoints, including `NCT00527943` (Phase 3 TRA·CER, **TERMINATED** early due to excess major bleeding and intracranial hemorrhage), `NCT00526474` (Phase 3 TRA 2°P-TIMI 50, COMPLETED), `NCT00684203` (Phase 2, COMPLETED), `NCT00132912` (Phase 2, COMPLETED), `NCT02545933` (Phase 4, COMPLETED), and `NCT02548650` (Phase 4, COMPLETED).

---

### 4. Verdict: `PK_SAFETY_BLOCK`
Vorapaxar carries an **FDA Boxed Warning for Bleeding Risk** (increased risk of **intracranial hemorrhage [ICH]** and **fatal bleeding**) and is strictly **contraindicated** in patients with a history of stroke, TIA, ICH, or active pathological bleeding. Because oral bioavailability is already **~100%**, formulation cannot improve exposure, and dose escalation above 2.08 mg/day to reach ROCK2-relevant unbound concentrations is **prohibited by severe, irreversible-like (8-day $t_{1/2}$, 4-week PD offset) hemorrhagic toxicity**—an unacceptable liability in aging populations.