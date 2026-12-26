<!-- task_key=pk_cmax_audit:rock2_BROAD_02974 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: Nebivolol (`rock2_BROAD_02974`)

### 1. Compound & Target Context
* **Candidate:** Nebivolol (`BROAD_02974`, PubChem CID `71301`, ChEMBL `CHEMBL434394`, CAS `118457-14-0` / `99200-09-6`, MW `405.4` g/mol, `XLogP` `3`, 6 rotatable bonds).
* **Putative Target:** Rho-associated protein kinase 2 (`ROCK2`), consensus docking score `-9.975 kcal/mol` (`STABLE_BINDER`).
* **Regulatory Status:** FDA/EMA-approved (`Launched`, Bystolic) racemic third-generation $\beta_1$-selective adrenergic receptor antagonist with endothelial NO-mediated vasodilatory properties.

---

### 2. Human Dosing & Pharmacokinetics (FDA Label & PubMed Literature)
* **Oral Dosing Regimen:** Per the FDA Bystolic label, hypertension dosing starts at **5 mg PO once daily** (with or without food) and may be titrated at 2-week intervals up to a maximum of **40 mg/day**. Initial dose is reduced to **2.5 mg/day** in severe renal impairment ($\text{ClCr} < 30\text{ mL/min}$) or moderate hepatic impairment (contraindicated in severe hepatic impairment). In elderly patients and CYP2D6 poor metabolizers (PMs), no mandatory label dose adjustment is specified, though PMs exhibit higher systemic exposure.
* **Oral Bioavailability (`%F`):** The FDA label notes absolute oral bioavailability is not definitively determined in US labeling (tablet absorption resembles an oral solution). Clinical PK studies (Briciu et al., PMID `26528073`; Hanif et al., PMID `37849071`) report mean absolute oral bioavailability of **~12% in CYP2D6 extensive metabolizers (EMs)** due to extensive first-pass metabolism, rising to **~96% in CYP2D6 poor metabolizers (PMs)**.
* **Plasma Protein Binding (`fu`):** **~98%** bound *in vitro* (predominantly albumin), concentration-independent (`fu ≈ 0.02`, FDA label).
* **Absorption & Half-Life (`Tmax`, `t1/2`):** $T_{\max}$ occurs at **1.5–4 h** post-dose. Effective $t_{1/2}$ of the active $d$-isomer is **~12 h in EMs** and **~19 h in PMs** (FDA label; up to 30–56 h reported in PK literature for unchanged racemic nebivolol in PMs). Plasma $d$-nebivolol exposure increases proportionally up to 20 mg, with ~1.5-fold accumulation on QD dosing in EMs.
* **Peak Plasma Concentration (`Cmax`, Total & Unbound):**
  * **10 mg PO (CYP2D6 EM, unchanged nebivolol):** Total $C_{\max} \approx 3.2\text{–}3.5\text{ ng/mL}$ (**7.89–8.63 nM**). Applying `fu = 0.02`, **unbound $C_{\max,u} \approx 0.16\text{–}0.17\text{ nM}$** ($0.00016\text{–}0.00017\ \mu\text{M}$). Active $d$-nebivolol alone is ~1.2 ng/mL (**2.96 nM total**, **~0.06 nM unbound**).
  * **5 mg PO (CYP2D6 EM, linear scaling):** Total $C_{\max} \approx 1.6\text{–}1.75\text{ ng/mL}$ (**3.95–4.32 nM**), **unbound $C_{\max,u} \approx 0.08\text{–}0.09\text{ nM}$**.
  * **20 mg PO (CYP2D6 EM, linear limit):** Total $C_{\max} \approx 6.4\text{–}7.0\text{ ng/mL}$ (**15.8–17.3 nM**), **unbound $C_{\max,u} \approx 0.32\text{–}0.35\text{ nM}$**.
  * **10 mg PO (CYP2D6 PM, unchanged nebivolol):** Total $C_{\max} \approx 32.0\text{–}32.1\text{ ng/mL}$ (**78.9–79.2 nM**), **unbound $C_{\max,u} \approx 1.58\text{ nM}$** ($0.0016\ \mu\text{M}$).
* **BBB Penetration:** Nebivolol is lipophilic (`XLogP = 3`; experimental $\log P \approx 4.03\text{–}4.18$, BCS Class II) and distributes extravascularly including into brain tissue, consistent with occasional CNS adverse events in the FDA label (headache 6–9%, fatigue 2–5%, dizziness 2–4%, insomnia 1%). However, functional CNS penetration is reported as moderate/lower than propranolol, and even assuming $K_{p,uu} \le 1$, free brain levels remain $\le 0.17\text{ nM}$ in EMs ($\le 1.6\text{ nM}$ in PMs).

---

### 3. Exposure vs. Target Potency & ClinicalTrials.gov Evidence
* **Direct ROCK2 Potency Gap:** ChEMBL (`CHEMBL434394`, 114 activities) and PubMed contain **no verified direct biochemical ROCK2 inhibition ($\text{IC}_{50}$ or $K_i$)** for nebivolol; literature links nebivolol to RhoA/ROCK modulation only indirectly via $\beta$-adrenergic blockade and eNOS/NO signaling. By contrast, nebivolol potently engages its primary targets: **$\beta_1$-adrenergic receptor** ($\text{AC}_{50} = 3.0\text{ nM}$ in `CHEMBL5291740`; literature $K_i \approx 0.9\text{ nM}$) and **$\beta_2$-adrenergic receptor** ($\text{AC}_{50} = 70\text{ nM}$ in `CHEMBL5291742`).
* **Exposure Margin:** Clinical unbound plasma $C_{\max,u}$ in EMs (**0.08–0.35 nM** across 5–20 mg; **~0.16–0.17 nM** at 10 mg) is aligned with sub-nanomolar $\beta_1$-AR occupancy, but lies **orders of magnitude below typical off-target kinase $\text{IC}_{50}$ values** (typically high-nM to $\mu$M). Supratherapeutic dose escalation to reach $\ge 100\text{ nM}$ unbound exposure is pharmacologically precluded by profound $\beta_1/\beta_2$-blockade (bradycardia, hypotension, loss of cardioselectivity above 10 mg or in PMs).
* **Aging & Cardiovascular Clinical Trials:** ClinicalTrials.gov lists multiple completed and ongoing Phase 3/4 nebivolol studies in cardiovascular aging, heart failure, and endothelial function, including **NCT04767061** (completed, Phase 4, adults $\ge 65$ yr, HFpEF physical function), **NCT02619526** (nebivolol vs. carvedilol on diastolic function in elderly HF patients $>70$ yr), **NCT00517725** (completed, Phase 4, chronic HF), **NCT01248338** (completed, Phase 4, endothelial function), **NCT07513883** (recruiting, Phase 4, HF GDMT down-titration), **NCT01605370** (terminated, Phase 4, LV mass in hypertension), **NCT00999752** (completed), and **NCT01885988** (Phase 4). Published elderly/cardiovascular studies (SENIORS trial; PMIDs `42712900`, `40490940`, `38463918`, `43102540`) confirm chronic tolerability at 5–10 mg/day in older adults but reflect $\beta_1$/NO cardiovascular pharmacology rather than direct ROCK2 inhibition.

---

### 4. Verdict
**`PK_LOW_EXPOSURE`** — Although nebivolol is safely dosed chronically in elderly cardiovascular populations and crosses the BBB modestly, its clinical unbound plasma $C_{\max,u}$ (**0.16–0.17 nM** at 10 mg in CYP2D6 EMs; **~1.58 nM** in PMs) is sub-nanomolar due to ~12% EM bioavailability and 98% plasma protein binding. Without verified sub-nanomolar ROCK2 affinity, therapeutic doses cannot achieve meaningful direct ROCK2 target engagement before primary $\beta_1/\beta_2$-adrenergic blockade limits further dose escalation.