<!-- task_key=pk_cmax_audit:cd38_BROAD_03240 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical PK & Exposure Audit: Palbociclib (`BROAD_03240`) for CD38 (`cd38`)

**Candidate:** `cd38_BROAD_03240` | **Compound:** Palbociclib (PubChem CID `5330286`, CAS `571190-30-2`, MW `447.5` g/mol, XLogP `1.8`, Phase: `Launched`)  
**Target:** ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1 (`cd38`)  
**Computational Profile:** Consensus docking `-11.197 kcal/mol` (`STABLE_BINDER`)  
**Verdict:** `PK_SAFETY_BLOCK`

---

### 1. Clinical Dosing Regimen & Oral Bioavailability (`%F`)
Per the FDA prescribing information for Ibrance (palbociclib):
- **Standard Oral Regimen:** **125 mg once daily** for **21 consecutive days** followed by **7 days off treatment** (28-day cycle), with step-down dose reductions to **100 mg** or **75 mg** daily for toxicity management.
- **Oral Bioavailability (`%F`):** Mean absolute oral bioavailability after a 125 mg dose is **46%**.
- **Absorption & Elimination:** Time to peak concentration ($T_{\max}$) for tablets is **4–12 hours**; dose-proportional exposure occurs across 25–225 mg. Mean plasma elimination half-life ($t_{1/2}$) is **29 ± 5 hours** in patients with advanced breast cancer.

---

### 2. Human Peak Plasma $C_{\max}$ (Total & Unbound) & BBB Penetration
| PK Parameter | Value (Verified FDA Label / Literature) | Notes |
| :--- | :--- | :--- |
| **Steady-State Total $C_{\max}$** | **116 ng/mL** (range **97–115.8 ng/mL**) | **~217–259 nM** (MW 447.5 g/mol) at 125 mg QD |
| **Plasma Protein Binding ($f_u$)** | **~85%** bound ($f_u \approx \mathbf{0.15}$) | Concentration-independent (500–5,000 ng/mL) |
| **Unbound Plasma $C_{\max}$** | **~15–17.4 ng/mL** (**~34–39 nM**) | Calculated $116 \times 0.15 = 17.4\text{ ng/mL}$ (**38.9 nM**) |
| **BBB Penetration ($K_{p,uu}$)** | **0.01–0.1** (Poor CNS entry) | Active efflux by **P-gp (`ABCB1`)** & **BCRP (`ABCG2`)** |

Because palbociclib is a dual P-gp/BCRP efflux substrate, unbound CNS/CSF concentrations at 125 mg QD remain in the sub-nanomolar to low single-digit nanomolar range (~0.3–3.9 nM), insufficient for central CD38 engagement without delivery workarounds.

---

### 3. Target Potency Comparison & Clinical Trial Landscape
- **Exposure vs. Target Potency:** While the consensus docking score (`-11.197 kcal/mol`, `STABLE_BINDER`) suggests hypothetical low-nanomolar affinity, palbociclib has no established experimental human CD38 $IC_{50}$ and is clinically active as a selective **CDK4/6 inhibitor**. Systemic unbound $C_{\max}$ (**~34–39 nM**) already saturates on-target CDK4/6 inhibition, leaving virtually no safety margin for off-target CD38 repurposing—particularly if CD38 $IC_{50}$ lies above ~40 nM or within CNS tissues ($<4\text{ nM}$ unbound).
- **ClinicalTrials.gov Check:** None of the indexed trials (5 trials sampled) or broader registry searches evaluate palbociclib for CD38 inhibition, senolysis, or systemic anti-aging. Sampled trials are exclusively oncological or registry-based, including **`NCT03609047`** (*Adjuvant Palbociclib in Elderly Patients With Breast Cancer*, Phase 2, `COMPLETED`), **`NCT04654208`** (*Swedish Ibrance Registries Insights (SIRI)*, `COMPLETED`), **`NCT04553133`** (Phase 2), **`NCT05067530`** (Phase 2), and **`NCT06997029`** (Phase 1). Recent PubMed literature similarly focuses on oncology outcomes, bioequivalence, and treatment interruption dynamics (`PMID: 41325133`, `43238716`, `43222186`, `43218051`, `43189143`, `43178188`).

---

### 4. Safety & Repurposing Verdict (`PK_SAFETY_BLOCK`)
1. **Dose-Limiting Cytostatic Myelosuppression:** Neutropenia is the primary dose-limiting toxicity, requiring mandatory CBC monitoring (baseline, start of each cycle, Day 15 of Cycles 1–2) and an intermittent 21-days-on / 7-days-off schedule. Chronic continuous dosing in non-oncology aging cohorts is clinically unacceptable at 125 mg QD.
2. **Mechanistic Senescence Paradox:** Pharmacological CDK4/6 inhibition enforces G0/G1 arrest and is widely documented to *induce* cellular senescence in proliferating cells rather than acting as a senolytic or senomorphic.
3. **Conclusion:** **`PK_SAFETY_BLOCK`** — Even though unbound plasma $C_{\max}$ (~34–39 nM) is within reach of theoretical single-digit nanomolar docking predictions in peripheral tissues (though blocked in CNS, $K_{p,uu}$ 0.01–0.1), on-target CDK4/6 myelosuppression and senescence-inducing pharmacology prevent safe chronic repurposing of palbociclib against CD38.