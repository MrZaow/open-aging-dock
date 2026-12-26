<!-- task_key=pk_cmax_audit:nnmt_BROAD_01071 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: Chloroxine (`nnmt_BROAD_01071`)

### 1. Compound & Target Identity
- **Candidate:** Chloroxine (5,7-dichloro-8-hydroxyquinoline; `BROAD_01071`)
- **Identifiers:** PubChem CID `2722` | CAS `773-76-2` | SMILES `Oc1c(Cl)cc(Cl)c2cccnc12`
- **Physicochemical Profile:** MW `214.04 g/mol`, XLogP `3.5`, Rotatable Bonds `0`
- **Target & Computational Prior:** Nicotinamide N-methyltransferase (NNMT); consensus docking score `-8.626 kcal/mol`, MD verdict `STABLE_BINDER`.

---

### 2. Regulatory Status, Dosing Regimen & Oral Bioavailability (`%F`)
- **US FDA (Topical Only):** First approved in 1976 (PubChem Drug Development Summary) as **Capitrol 2% shampoo** for dandruff and mild-to-moderate seborrheic dermatitis of the scalp. Percutaneous absorption through intact skin is minimal. A query of the NLM DailyMed SPL database returns `0` active SPLs for `chloroxine`.
- **European / National Oral Use (*Endiaron*):** Marketed in Central/Eastern Europe as **250 mg oral tablets** for acute infectious diarrhea and intestinal dysbiosis. Standard adult dosing is **250 mg three times daily (750 mg/day)** for short courses of **2–3 days (maximum 7–10 days)**.
- **Oral Bioavailability (`%F`):** Chloroxine exhibits poor aqueous solubility at neutral pH and is intentionally used as a **locally acting luminal GI antimicrobial**. Human intestinal absorption is very poor (near-zero systemic fraction absorbed), with the vast majority of an oral dose remaining in the bowel lumen and excreted fecally. No formal human absolute `%F` is reported in FDA/EMA labels or clinical PK trials.

---

### 3. Human Plasma `Cmax`, Protein Binding (`fu`), Half-Life & BBB Penetration
| PK Parameter | Verified Status / Value | Source / Notes |
| :--- | :--- | :--- |
| **Total Plasma `Cmax`** | **Not quantitatively reported** (expected very low / trace) | No human oral PK trials or FDA/EMA systemic labels exist; minimal GI absorption confines drug to gut lumen. |
| **Unbound Plasma `Cmax`** | **Not quantitatively reported** (negligible) | Combined effect of minimal `%F` and expected serum albumin binding. |
| **Plasma Protein Binding (`fu`)** | **Unquantified in humans** | In vitro biophysical studies show binding to human serum albumin (HSA) hydrophobic/fatty-acid sites; preclinical/DrugCentral profiling indicates moderate PPB. |
| **Elimination Half-Life (`t1/2`)** | **Unquantified in humans** | Computational/compartment profiling estimates rapid clearance (~0.36 h); halogenated 8-hydroxyquinolines undergo hepatic glucuronidation/sulfation. |
| **BBB Penetration** | **Unquantified in humans** | Lipophilicity (`XLogP 3.5`, `MW 214.04`) permits passive diffusion in principle, but negligible systemic exposure prevents meaningful CNS levels. |

---

### 4. Potency vs. Exposure, ClinicalTrials.gov & Safety Constraints
- **Target Engagement (NNMT):** No experimental NNMT `IC50`/`Ki` is published for chloroxine. Because NNMT is a cytosolic/systemic metabolic enzyme (liver, adipose, peripheral tissues) and oral chloroxine yields negligible, uncharacterized unbound plasma `Cmax`, systemic NNMT target engagement cannot be achieved or verified at approved regimens.
- **ClinicalTrials.gov Audit:** `0` trials found (`clinical_trials_count = 0`; verified via ClinicalTrials.gov API v2 query for `chloroxine`). No aging, longevity, or human systemic PK trials exist.
- **Safety & Chronic Repurposing Barriers:**
  1. **Short-Course Restriction:** Oral *Endiaron* is restricted to acute short-term GI use (<=7–10 days), incompatible with chronic geroprotective dosing.
  2. **Genotoxicity Signal:** PubChem MOA notes chloroxine induces SOS-DNA repair in *E. coli* (potential bacterial genotoxin), with equivocal historical Ames test results.
  3. **Class Neurotoxicity (SMON):** The structurally related halogenated 8-hydroxyquinoline clioquinol caused Subacute Myelo-Optic Neuropathy (SMON) following prolonged/high cumulative oral dosing via Cu/Zn chelation and neural oxidative stress; escalating chloroxine for systemic exposure carries uncharacterized class neurotoxicity risk.

---

### 5. Final Verdict
**`PK_LOW_EXPOSURE`** — Chloroxine is approved in the US solely for topical scalp use and in Europe as a short-course, non-absorbed luminal GI antiseptic (250 mg TID). Absence of human systemic PK data, near-zero oral absorption, and chronic safety/genotoxicity barriers preclude systemic NNMT engagement.