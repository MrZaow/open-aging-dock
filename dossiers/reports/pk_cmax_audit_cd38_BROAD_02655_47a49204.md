<!-- task_key=pk_cmax_audit:cd38_BROAD_02655 | type=pk_cmax_audit | verdict=PK_REACHABLE_CHRONIC | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: Maraviroc (`cd38_BROAD_02655`)

**Candidate:** Maraviroc (`BROAD_02655`, MW 513.67 g/mol, $\text{C}_{29}\text{H}_{41}\text{F}_2\text{N}_5\text{O}$, Launched — Selzentry / Celsentri)  
**Target:** CD38 (`consensus_kcal = -10.764 kcal/mol`, `STABLE_BINDER`)  
**Verdict:** `PK_REACHABLE_CHRONIC`

---

### 1. Clinical Dosing, Bioavailability (%F), and Systemic PK (FDA Label)

Per the FDA prescribing information for **Selzentry (maraviroc)**:

| Parameter | Value / Details | Source |
| :--- | :--- | :--- |
| **Standard Adult Oral Regimen** | **300 mg twice daily (BID)** *(150 mg BID with strong CYP3A inhibitors; 600 mg BID with strong CYP3A inducers)* | FDA Selzentry Label |
| **Oral Bioavailability (%F)** | **23%** (100 mg dose); **33%** predicted (300 mg dose); non-dose-proportional PK | FDA Selzentry Label |
| **Food Effect** | High-fat meal reduces $C_{\max}$ and AUC by ~33%; approved with or without food | FDA Selzentry Label |
| **$T_{\max}$** | **0.5–4 hours** | FDA Selzentry Label |
| **Plasma Protein Binding ($f_u$)** | **~76% bound** ($f_u \approx \mathbf{0.24}$) to albumin and $\alpha_1$-acid glycoprotein | FDA Selzentry Label |
| **Volume of Distribution ($V_d$)** | **~194 L** | FDA Selzentry Label |
| **Clearance / Metabolism** | Predominantly **CYP3A**-mediated hepatic metabolism to inactive metabolites | FDA Selzentry Label |
| **Terminal Half-Life ($t_{1/2}$)** | **14–18 hours** (mean ~16 h) at steady state in healthy subjects | FDA Selzentry Label |

---

### 2. Human Peak Plasma $C_{\max}$ (Total & Unbound) and BBB Penetration

Using molecular weight **513.67 g/mol** and unbound fraction $f_u = 0.24$:

* **Healthy Volunteers (300 mg BID):**
  * **Total $C_{\max}$:** **888 ng/mL** = **1,729 nM** (**1.73 µM**)
  * **Unbound $C_{\max,u}$:** **213 ng/mL** = **415 nM** (**0.415 µM**)
* **Asymptomatic HIV-1 Patients (300 mg BID):**
  * **Total $C_{\max}$:** **618 ng/mL** = **1,203 nM** (**1.20 µM**)
  * **Unbound $C_{\max,u}$:** **148 ng/mL** = **289 nM** (**0.289 µM**)
* **Blood-Brain Barrier (BBB) / CSF Penetration:**
  * In HIV-1 clinical CSF PK studies (Croteau et al., *AIDS* 2012, **PMID: 22313954**), maraviroc shows modest passive CNS penetration with a median **total CSF-to-plasma ratio of ~2%–3%** (~0.02–0.022), or **~9%–10% relative to unbound plasma concentration** (~25–42 nM estimated CSF peak). Despite low fractional transfer, CSF concentrations still exceed the wild-type CCR5-tropic HIV-1 $\text{IC}_{50}/\text{EC}_{90}$.

---

### 3. Target Potency Comparison & Aging / Neuro-Inflammation Trials

* **Exposure vs. Target Potency:** A consensus docking score of `-10.764 kcal/mol` formally corresponds to a theoretical $K_d \approx 13\text{ nM}$ ($\Delta G = RT \ln K_d$ at 298 K), though docking typically overestimates empirical off-target enzymatic $\text{IC}_{50}$ by 10–100× (and maraviroc's established nanomolar pharmacology is selective CCR5 antagonism rather than confirmed CD38 inhibition). At standard **300 mg BID** oral dosing, human **unbound plasma $C_{\max}$ (289–415 nM)** with a **14–18 h $t_{1/2}$** sustains peripheral systemic exposure in the ~100–400 nM range. Thus, **peripheral CD38 engagement is PK-reachable under chronic oral dosing** if empirical $\text{IC}_{50} \lesssim 300\text{--}400\text{ nM}$, whereas low-micromolar off-target potency (>1 µM) or CNS CD38 targeting (~25–42 nM CSF) would face an exposure gap.
* **ClinicalTrials.gov Aging / Neurocognitive & Immune Trials:** While no trials directly target cellular senescence or primary Alzheimer's disease, maraviroc has been evaluated in older-adult neurological/rehabilitation and chronic immune-activation studies:
  * **Post-stroke motor/cognitive rehabilitation (non-HIV):** `NCT04789616` (CAMAROS, Phase 2, **300 mg BID for 8 weeks**) and `NCT03172026` (MAROS, **300 mg daily for 60 days**).
  * **HIV-associated neurocognitive disorders (HAND) & immune modulation:** `NCT01449006` (HANDmac), `NCT01367236`, `NCT00703586` (Phase 1, completed), `NCT03969550` (completed), `NCT00988780`, `NCT01348763` (Phase 1 PK, completed), and `NCT06853223` (Phase 2 immune inhibition in primary graft dysfunction, recruiting).
  * Related PubMed clinical/immunological studies: **PMID: 36416229** (PEP PK/immunology), **PMID: 31468473** (neurocognitive performance/biomarkers), **PMID: 28736763** (immunologic effects in severe CD4 lymphopenia).

---

### 4. Safety & Repurposing Caveats

* **FDA Boxed Warning (Hepatotoxicity):** Severe, potentially fatal hepatotoxicity—sometimes preceded by systemic allergic features (pruritic rash, eosinophilia, elevated IgE)—is listed on the Selzentry label, alongside postural hypotension risk and strong CYP3A drug-drug interactions.
* **Justification for `PK_REACHABLE_CHRONIC`:** Unlike oncology agents restricted to pulsed schedules, maraviroc is an FDA-approved chronic oral BID therapy with multi-month non-HIV older-adult safety clearance (`NCT04789616`, `NCT03172026`) and 289–415 nM unbound plasma $C_{\max}$. Prior to advancing as a CD38 inhibitor, empirical biochemical $\text{IC}_{50}$ against CD38 enzymatic activity (NADase/cyclase) and baseline/serial LFT monitoring plans should be confirmed.