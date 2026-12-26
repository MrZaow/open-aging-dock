<!-- task_key=red_team_audit:cd38_BROAD_02583 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: Lumacaftor (`cd38_BROAD_02583` / `BROAD_02583`) vs. CD38

**Verdict: `DOWNGRADE_RISK`** (Halt further GPU MD compute; if explored strictly as a chemical scaffold, run a cheap wet-lab CD38 biochemical + albumin-shift counter-screen first.)

---

### 1. Critical Challenge to `prior_verdict` & `prior_reason`
While `prior_verdict` (`UNCERTAIN_NEEDS_DATA`) rightly flags missing wet-lab CD38 $IC_{50}/K_i$, the `prior_reason` significantly **overstates clinical PK feasibility** and proposes an **internally flawed dosing workaround** (`INTERMITTENT_PULSE_ONLY`):
1. **`Cmax_u ~553 nM` is overstated by >30-fold:** Dividing steady-state total $C_{\max}$ (`25.0 µg/mL` at 400 mg q12h fed; MW `452.4 g/mol` $\rightarrow$ `55.26 µM`) by the label's rounded `~99%` protein binding gives `~553 nM`. However, the **FDA Clinical Pharmacology Review** human `[14C]-lumacaftor` ADME data measured mean plasma protein binding at **99.97% to 100.00%** (primarily human serum albumin), yielding an unbound fraction $f_u \le 0.0003$ and a true $C_{\max,u} \le 16.6\text{ nM}$.
2. **`INTERMITTENT_PULSE_ONLY` worsens safety without achieving pulse PK:** FDA/EMA labels document that **respiratory adverse events (chest discomfort, dyspnea, bronchospasm) occur predominantly at treatment initiation**. Repeated stop/start pulsing would repeatedly trigger initiation-phase bronchospasm, while lumacaftor's **~26 h half-life** (1–2 weeks to steady state) and **strong CYP3A/CYP2B6/P-gp induction** persist for weeks, creating sustained drug-drug interaction (DDI) liability rather than a clean pulse window.

---

### 2. Audit Checklist Verification

#### A. PubMed Novelty
- **0 PubMed hits** (`pubmed_novelty: []`) and no literature evidence linking lumacaftor (`VX-809`) to direct CD38 inhibition, ADP-ribosyl cyclase modulation, or direct $\text{NAD}^+$ preservation.
- Known pharmacology is exclusively as a **CFTR F508del folding/trafficking corrector** (peripherally acting in lung/GI/sweat-gland epithelia). Computational docking (`-11.331 kcal/mol`, `STABLE_BINDER`, RMSD `2.808 Å`) for a lipophilic carboxylic acid (`XLogP 4.4`) carries substantial false-positive risk without biochemical confirmation.

#### B. Oral Bioavailability (%F), Metabolism & Delivery
- **Undetermined human %F:** Poor aqueous solubility (`< 0.1 mg/mL`) prevented development of an IV formulation needed to measure absolute oral bioavailability in humans.
- **Food effect & absorption:** Caco-2 permeability is high, and **fat-containing food increases systemic bioavailability ~2-fold** (label mandates co-administration with fat-containing meals).
- **Metabolism & clearance:** Not extensively metabolized in humans; the majority of an oral dose is eliminated **unchanged in feces**, with negligible renal excretion of unchanged drug.
- **Delivery barrier:** Severe albumin sequestration (`99.97–100.00%` in ADME; `~99%` on SmPC) and low solubility severely restrict free tissue exposure; lipophilic/albumin-bound carriage would blunt target engagement in serum-containing environments.

#### C. Clinical PK / Dose Realism vs. Affinity
- **Clinical dosing:** 400 mg q12h (fed, in Orkambi) $\rightarrow$ steady-state total $C_{\max} \approx 25.0\text{ µg/mL}$ (`55.26 µM`), $V_d \approx 86.0\text{ L}$, $t_{1/2} \approx 26\text{ h}$.
- **Free drug gap:** True $C_{\max,u} \le 16.6\text{ nM}$ leaves virtually zero margin unless lumacaftor exhibits single-digit nanomolar CD38 $K_i$ **in the presence of physiological albumin (4% HSA)**—an unlikely bar for an unoptimized virtual screening hit (`0` wet-lab data).

#### D. Regimen & Safety Fit (`REJECTED_CLINICAL_SAFETY` for geroprotective repurposing)
- **DILI / Hepatotoxicity:** FDA warnings for serious transaminase (ALT/AST) and bilirubin elevations, plus post-marketing hepatic decompensation, liver failure, and death (primarily in cirrhosis/portal hypertension). Requires baseline, quarterly (Year 1), and annual LFT monitoring. Moderate hepatic impairment (Child-Pugh B) raises $AUC_{0-12h}$ by ~50% and $C_{\max}$ by ~30% (`NCT01888393`).
- **Strong CYP3A / CYP2B6 / P-gp induction:** Markedly lowers exposure of co-administered CYP3A substrates (e.g., hormonal contraceptives, statins, immunosuppressants, ivacaftor).
- **Respiratory initiation toxicity:** Bronchospasm, dyspnea, and chest discomfort peak on starting therapy.
- **CNS / BBB:** Peripheral CFTR drug; no clinical evidence supporting meaningful CNS/BBB penetration.
- **Clinical trials context:** Sampled `5` trials (`NCT01768663`, `NCT01888393`, `NCT02807415`, `NCT02875366`, `NCT04415268` withdrawn) all evaluate CFTR modulator combination therapy in cystic fibrosis, not aging or monotherapy.

#### E. Lab & OTC Access
- **Identifiers:** CAS `936727-05-8` | PubChem `CID 16678941` | MW `452.4 g/mol` | `XLogP 4.4` | Rotatable bonds `5`.
- **Clinical access:** **No OTC availability, no generic, and no approved monotherapy**—only available as high-cost prescription **Orkambi** (lumacaftor/ivacaftor).
- **Research access:** Readily available as research-grade monotherapy powder from **MedChemExpress (`HY-13262`)** and **Sigma-Aldrich** (`CAS 936727-05-8`).

---

### 3. Recommended Action
Do **not** allocate additional GPU MD compute. Downgrade translational priority due to extreme plasma protein binding ($C_{\max,u} \le 16.6\text{ nM}$), DILI/CYP3A4-induction/initiation-bronchospasm liabilities, and lack of a monotherapy clinical path. Only if CD38 scaffold novelty is pursued for SAR, run a low-cost recombinant **CD38 NADase/cyclase $IC_{50}$ assay ($\pm$ 4% HSA)** using research-grade `CAS 936727-05-8`.