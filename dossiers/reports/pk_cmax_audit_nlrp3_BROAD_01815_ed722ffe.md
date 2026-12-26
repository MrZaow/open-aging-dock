<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01815 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics & Exposure Audit: Flibanserin (`BROAD_01815`) vs. NLRP3

### 1. Compound & Target Identity
- **Candidate:** Flibanserin (`nlrp3_BROAD_01815`, PubChem CID `6918248`, CAS `167933-07-5`)
- **Physicochemical Properties (PubChem):** MW `390.4 g/mol`, XLogP `3.3`, Rotatable Bonds `4`
- **Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`, `nlrp3`)
- **In Silico Docking Score:** Consensus `-9.507 kcal/mol` (MD verdict: `null`)
- **Clinical Status:** FDA-approved (`Addyi`), indicated exclusively for hypoactive sexual desire disorder (HSDD) in premenopausal women.

---

### 2. Human Clinical Dosing & Pharmacokinetic Parameters (FDA Label)
* **Approved Oral Regimen:** `100 mg` film-coated tablet orally once daily at bedtime (QHS).
* **Oral Bioavailability (`%F`):** **33%** (limited by extensive hepatic first-pass metabolism, predominantly via CYP3A4).
* **Absorption & Half-Life:** Median $T_{\max} \approx 0.75\text{–}1.0\text{ h}$ (fasting); mean terminal elimination $t_{1/2} \approx 10\text{–}11\text{ h}$.
* **Plasma Protein Binding:** **~98%** bound to human serum proteins (primarily albumin), yielding an unbound fraction $f_u \approx 0.02$.
* **Human Peak Plasma Concentration ($C_{\max}$)** (using MW `390.4 g/mol` and $f_u = 0.02$):
  * **Single 100 mg dose (fasting):** Mean total $C_{\max} \approx 336\text{ ng/mL}$ = **$860.7\text{ nM}$** (`0.861 µM`) $\rightarrow$ **Unbound $C_{\max,u} \approx 17.2\text{ nM}$** (`0.0172 µM`).
  * **Steady state (100 mg QHS):** Mean total $C_{\max,ss} \approx 469\text{ ng/mL}$ = **$1,201.3\text{ nM}$** (`1.201 µM`) $\rightarrow$ **Unbound $C_{\max,ss,u} \approx 24.0\text{ nM}$** (`0.0240 µM`).
* **Blood-Brain Barrier (BBB) Penetration:** Flibanserin is a centrally acting 5-HT1A agonist / 5-HT2A antagonist that crosses the BBB. Preclinical rodent PK shows rapid brain penetration peaking near plasma $T_{\max}$ (~1 h) with faster brain clearance than systemic plasma, and human CNS adverse effects (somnolence, dizziness, fatigue) confirm central exposure. Quantitative human brain $K_{p,uu}$ and CSF concentrations are not reported in the FDA prescribing information.

---

### 3. Unbound $C_{\max}$ vs. Target Potency & ClinicalTrials.gov Check
* **NLRP3 Potency Gap:** No published experimental evidence links flibanserin to NLRP3 binding or inflammasome inhibition. Converting the consensus docking score (`-9.507 kcal/mol`) via $\Delta G = RT \ln K_d$ corresponds to a theoretical binding $K_d \approx 107\text{ nM}$ (at 298 K) to $198\text{ nM}$ (at 310 K). Steady-state unbound plasma $C_{\max,ss,u}$ (`24.0 nM`) is **~4.5× to 8.3× below** even this theoretical docking $K_d$, and **~40× to 400× below** typical empirical cellular $\text{IC}_{50}$ values (`1–10 µM`) for unoptimized small-molecule NLRP3 hits.
* **ClinicalTrials.gov Aging & Inflammation Audit:** All 5 retrieved trials (`NCT01188603`, `NCT00491829`, `NCT00360555`, `NCT01134965`, `NCT04494191`) evaluated HSDD, digoxin DDI, or bioequivalence. `NCT01188603` assessed single-dose and steady-state PK in postmenopausal women with HSDD, and **no clinical trials** exist for aging, geriatric populations (>65 years), senescence, or NLRP3/inflammatory indications.
* **Dose-Escalation & Geriatric Safety Barrier:** The FDA label carries a **Boxed Warning** for **severe hypotension and syncope** (triggered by alcohol, moderate/strong CYP3A4 inhibitors, or hepatic impairment—all strict contraindications/restrictions), plus CNS depression requiring bedtime dosing. Safety and efficacy are unestablished in patients >65 years, preventing dose escalation above `100 mg` QHS to close the exposure gap.

---

### 4. Conclusion
**Verdict: `PK_LOW_EXPOSURE`**  
At the maximum approved human dose (`100 mg` QHS), extensive first-pass metabolism (`%F = 33%`) and high protein binding (`98%`, $f_u = 0.02$) cap unbound systemic exposure at **$17.2\text{–}24.0\text{ nM}$**, well below the docking-implied theoretical $K_d$ (`~107–198 nM`) and plausible cellular NLRP3 potency, while the FDA Boxed Warning for hypotension/syncope precludes dose escalation.