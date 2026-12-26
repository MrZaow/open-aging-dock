<!-- task_key=pk_cmax_audit:15pgdh_BROAD_01049 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

# Clinical Pharmacokinetics Audit: Chidamide (Tucidinostat) for 15-PGDH

## Executive Verdict: `PK_SAFETY_BLOCK`

Chidamide (tucidinostat, HBI-8000, CS055; PubChem CID `9800555`, CAS `743420-02-2`, ChEMBL `CHEMBL3621988`; MW `390.4 g/mol`) is an approved oral benzamide-class subtype-selective histone deacetylase (HDAC1/2/3/10) inhibitor marketed in China (Epidaza) and Japan (Hiyasta) for peripheral T-cell lymphoma (PTCL), adult T-cell leukemia-lymphoma (ATLL), and HR+/HER2- advanced breast cancer. Although systemic unbound `Cmax` reaches the mid-nanomolar range (`54–68 nM` at 30 mg BIW), **chidamide is blocked on safety grounds (`PK_SAFETY_BLOCK`)** for 15-PGDH geroprotective repurposing: clinical exposure coincides with potent Class I HDAC inhibition (`IC50 = 110–112 nM`) and frequent Grade 3/4 hematologic toxicities (neutropenia, thrombocytopenia, leukopenia), with zero aging or non-oncology degenerative disease trials registered.

---

## 1. Human Oral Dosing & Bioavailability (`%F`)

* **Standard Clinical Regimen:** **30 mg orally twice weekly (BIW)** (monotherapy in PTCL or combined with exemestane 25 mg QD in HR+/HER2- breast cancer; PMIDs `35649345`, `30700929`, `28447074`). Dose-escalation regimens span `20–50 mg BIW` (PMIDs `22362161`, `34815635`, `27647973`), with `40 mg BIW` also evaluated in Japanese NHL/ATLL cohorts (PMID `35649345`).
* **Oral Bioavailability (`%F`):** Absolute human `%F` has **not been formally established** (no human IV crossover study published in PMDA or clinical PK reports). However, in Japanese Phase I PK data (`PMC9486889` / PMID `35649345`), **25.3%** (30 mg cohort) and **21.9%** (40 mg cohort) of the administered oral dose was excreted unchanged in urine (`CLr = 1.69–1.88 L/h`), establishing a human oral absorption floor of **`F_abs >= 25%`** before accounting for non-renal clearance.

---

## 2. Human Plasma `Cmax` (Total & Unbound), `t1/2`, and BBB Penetration

| Parameter | 30 mg BIW (Day 1) | 30 mg BIW (Day 25 SS) | 40 mg BIW (Day 1 / Day 25) | Source |
| :--- | :--- | :--- | :--- | :--- |
| **Total `Cmax`** | `199 ng/mL` (`510 nM`) | `240 ng/mL` (`615 nM`) | `590 / 385 ng/mL` (`1,511 / 986 nM`) | PMID `35649345` (`PMC9486889`) |
| **Plasma Protein Binding (`fu`)** | `88.9%–89.4%` (`fu = 0.106–0.111`) | `88.9%–89.4%` (`fu = 0.106–0.111`) | `88.9%–89.4%` (`fu = 0.106–0.111`) | PMDA clinical pharmacology data |
| **Unbound `Cmax`** | **`54.0–56.6 nM`** (`0.054–0.057 uM`) | **`65.2–68.2 nM`** (`0.065–0.068 uM`) | **`104.5–167.7 nM`** | Calculated (`MW = 390.4`) |
| **`Tmax` (median)** | `3.98 h` | `5.00 h` | `2.42 / 4.19 h` | PMID `35649345` |
| **Terminal `t1/2`** | `17.1 h` | `21.6 h` | `19.4 / 18.7 h` | PMID `35649345` (cf. `16.8–18.3 h`, PMID `22362161`) |

*Note on `fu` sensitivity:* One published binding estimate reports up to `99.3%` binding at low concentrations (`fu ~ 0.007`), which would reduce unbound `Cmax` at 30 mg steady state to `~4.3 nM`.
* **BBB Penetration:** In rats administered `1 mg/kg` IV chidamide (PMID `30008379`), the CSF-to-plasma BBB penetration ratio was **0.19% to 0.67%**, indicating very low passive penetration across an intact BBB. Although intracranial complete remissions were noted in 2 of 5 NSCLC patients with brain metastases receiving chidamide plus paclitaxel/carboplatin (PMID `27647973`), compromised tumor BBB and concomitant chemotherapy confound intact-brain exposure estimates.

---

## 3. Target Potency Comparison vs. Unbound Exposure & Off-Target Liability

* **15-PGDH (`HPGD`) Potency:** No experimental biochemical `IC50` or `Ki` for chidamide against 15-PGDH is reported in ChEMBL (`CHEMBL3621988`: 0 `15-PGDH` bioactivities) or PubMed. The computational docking consensus score (`-9.948 kcal/mol`) remains unvalidated experimentally.
* **Primary On-Target Potency (ChEMBL `CHEMBL3621988`):**
  * **HDAC1:** `IC50 = 112–296 nM`
  * **HDAC2:** `IC50 = 110–450 nM`
  * **HDAC3/NCoR2:** `IC50 = 265–330 nM`
  * **HDAC8 / HDAC11:** `IC50 = 833 nM / 760 nM`
  * **hERG (`KCNH2`, `CHEMBL4087968`):** `IC50 = 32,000 nM`
* **Exposure vs. Potency & Safety Margin:** At the standard 30 mg BIW dose, systemic unbound `Cmax` (`65.2–68.2 nM` at steady state) already reaches ~60% of the biochemical `IC50` for HDAC1/2 (`110–112 nM`) and produces measurable histone H3 acetylation in peripheral leukocytes (PMID `22362161`). Even if 15-PGDH inhibition were confirmed around `50–200 nM`, peripheral target engagement could not be decoupled from Class I HDAC chromatin remodeling and hematologic toxicity.
* **Clinical Safety Liabilities:** Across trials, chidamide induces dose-limiting myelosuppression: Grade 3/4 neutropenia (`35%` with exemestane in PMID `30700929`; `83.3%` with CHOP in PMID `34815635`), thrombocytopenia (`10%–30%`), and leukopenia (`20%–90%`), plus Grade 3 GI DLTs (diarrhea/vomiting) at 50 mg TIW (PMID `22362161`) and asymptomatic DLTs at 40 mg BIW (PMID `35649345`).

---

## 4. ClinicalTrials.gov Aging & Repurposing Landscape

* **Total Registered Studies:** `283` trials on ClinicalTrials.gov for `chidamide OR tucidinostat`.
* **Indication Profile:** Overwhelmingly oncology — e.g., PTCL (`NCT05572983`, `NCT02944812`, `NCT05833724`), DLBCL (`NCT02733380`, `NCT07601607`), NHL (`NCT02697552`), breast cancer (`NCT05438706`, `NCT05586841`, `NCT05747313`), solid tumors/NSCLC/melanoma (`NCT02718066`, `NCT06739395`), and 1 HIV latency study (`NCT05129189`).
* **Aging / Geroscience Trials:** **0 trials** for aging, sarcopenia, osteoarthritis, frailty, or non-oncology tissue fibrosis.

## Conclusion

Chidamide achieves `54–68 nM` unbound plasma `Cmax` on a 30 mg BIW schedule (`t1/2 ~ 17–22 h`, low BBB penetration `0.19%–0.67%`), but its cytotoxic myelosuppression profile and potent Class I HDAC inhibition (`IC50 = 110–112 nM`) at clinical concentrations preclude safe chronic or geroprotective 15-PGDH repurposing (**`PK_SAFETY_BLOCK`**).