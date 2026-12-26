<!-- task_key=pk_cmax_audit:cd38_BROAD_02660 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics & Safety Audit: Masitinib (`cd38_BROAD_02660`)

- **Candidate**: Masitinib (AB1010; PubChem CID `10074640`; CAS `790299-79-5`; `CHEMBL1908391`, MW `498.6` g/mol, `XLogP` `4.3`)
- **Target Under Audit**: CD38 (`ADP-ribosyl cyclase/cyclic ADP-ribose hydrolase 1`), consensus docking `-10.845 kcal/mol`, MD verdict `STABLE_BINDER`
- **Verdict**: `PK_SAFETY_BLOCK`

---

### 1. Human Dosing Regimen & Oral Bioavailability (`%F`)
- **Regulatory Status**: Approved only in veterinary medicine for canine mast cell tumors (12.5 mg/kg QD; `PMID 24405856`, `PMID 19533403`). **Not FDA- or EMA-approved for human use**; EMA CHMP issued marketing authorization refusals for GIST (*Masican*), systemic mastocytosis (*Masipro*), and ALS (*Masitinib AB Science*).
- **Human Clinical Oral Dosing**:
  - **Chronic non-oncology / neurodegenerative & inflammatory trials** (Alzheimer's disease, ALS, progressive MS, mastocytosis, severe asthma): **4.5 mg/kg/day** orally (typically ~300–350 mg/day for a 70 kg adult), often titrated to **6.0 mg/kg/day** (~400–450 mg/day).
  - **Oncology Phase 1** (`PMID 19541476`): Tested `0.7–17.2 mg/kg/day`; **12 mg/kg/day** identified as acceptable chronic oncology dose (treatment-related AEs in 38/40 patients, dose-dependent).
- **Oral Bioavailability (`%F`)**:
  - **Preclinical**: `~72%–83%` absolute oral bioavailability in rats and dogs (EMA EPAR).
  - **Human**: Exact absolute `%F` is **not formally established** (no IV human comparator), though human mass-balance (`NCT05200169`) and clinical PK demonstrate substantial oral absorption with **BCS Class IV** behavior (low, pH-dependent solubility). A high-fat meal increases `Cmax` by `~19%` and `AUC` by `~23%` (EMA EPAR).

---

### 2. Human Plasma `Cmax`, Protein Binding, Half-Life & BBB Penetration
Using MW `498.6` g/mol and EMA EPAR human PK parameters:

| Regimen | Total `Cmax` (ng/mL) | Total `Cmax` (uM / nM) | Unbound Fraction (`fu`) | Unbound `Cmax` (`Cmax,u`) |
| :--- | :--- | :--- | :--- | :--- |
| Single 200 mg PO | `264.5 ng/mL` | `0.53 uM` (`530 nM`) | `0.06` (`93–94%` bound) | `~32 nM` (`32–37 nM`) |
| Repeated 400 mg PO (~4.5–6 mg/kg/d) | `764.3 ng/mL` | `1.53 uM` (`1,533 nM`) | `0.06` (`93–94%` bound) | `~92 nM` (`92–107 nM`) |
| High-dose clinical ceiling | `~1,200 ng/mL` | `2.41 uM` (`2,407 nM`) | `0.06` (`93–94%` bound) | `~144 nM` (`144–168 nM`) |

- **Absorption & Elimination**: `Tmax` `1.5–5.0 h`; `t1/2` `~13 h` (single dose) and `~17 h` (repeated dosing), with `~29 h` terminal plasma `t1/2` for total radioactivity including the primary active N-desmethyl metabolite **AB3280** (EMA EPAR). Metabolized primarily via **CYP3A4/5**; excreted mainly via feces (`~59%` over 168 h) with `<2%` renal clearance. Plasma protein binding (`93–94%`) is mainly to albumin and alpha-1-acid glycoprotein; blood-to-plasma ratio is `~1`.
- **BBB Penetration**: EMA non-clinical distribution studies in rats confirm radiolabeled masitinib **crosses the blood-brain barrier** at concentrations capable of engaging brain kinases (e.g., c-Kit). Quantitative human CSF `Cmax,u` is not established in public EMA EPAR documentation.

---

### 3. Target Potency vs. Unbound `Cmax` & ClinicalTrials.gov Aging/Neuro Trials
- **CD38 Potency Gap**: No PubMed papers (`0` hits) or ChEMBL bioactivities (`CHEMBL1908391`) link masitinib to **CD38**. Masitinib is an ATP-competitive tyrosine kinase inhibitor (c-Kit, PDGFR, Lyn, Fyn, Lck, FGFR3; ChEMBL DDR2 `Kd = 26.0 nM`). While the repeated 400 mg `Cmax,u` of **~92 nM** sits in the range of its primary kinase targets, there is **no experimental CD38 IC50/Kd**, and an off-target ectoenzyme IC50 >100–500 nM would exceed achievable unbound human exposure.
- **ClinicalTrials.gov Age-Related / Neurodegenerative Trials**:
  - **Alzheimer's Disease**: `NCT00976118` (Phase 2, Completed), `NCT01872598` (Phase 3, Completed), `NCT05564169` (Phase 3, Active confirmatory trial in mild AD).
  - **Amyotrophic Lateral Sclerosis (ALS)**: `NCT02588677` (Phase 2/3, Completed, + riluzole), `NCT03127267` (Phase 3, Recruiting), `NCT07174492` (Phase 3, Not yet recruiting; see also `PMID 42111077`).
  - **Other Relevant Trials**: `NCT01433497` (Phase 3 progressive MS, Completed), `NCT01449162` (Phase 3 severe asthma, Completed), `NCT01266369` (Phase 2 mastocytosis, Completed; `PMID 40737063`), `NCT05200169` (Early Phase 1 `[14C]-AB1010` mass balance, Completed).

---

### 4. Verdict Rationale: `PK_SAFETY_BLOCK`
Although repeated 400 mg dosing achieves `~92 nM` unbound plasma exposure and rat BBB penetration is demonstrated, masitinib cannot be recommended for chronic CD38-targeted aging/geroprotective repurposing due to a decisive safety and regulatory block:
1. **Severe Systemic Toxicities & Narrow Safety Margins**: EMA toxicological and clinical assessments highlight **severe neutropenia (bone marrow toxicity)**, **hepatotoxicity / transaminase elevations**, **skin toxicity**, **GI toxicity**, and **preclinical cardiac and reproductive toxicity findings**, preventing dose escalation above `4.5–6.0 mg/kg/day` in chronic non-oncology settings.
2. **Repeated Regulatory Refusals**: Three EMA marketing authorization applications (*Masican*, *Masipro*, *Masitinib AB Science*) were refused due to inadequate benefit-risk, GCP inspection findings, and quality/reproducibility concerns; no human regulatory approval exists worldwide.
3. **Unvalidated Target Activity**: Zero experimental evidence supports CD38 inhibition in vitro or in vivo.