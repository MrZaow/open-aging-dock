<!-- task_key=pk_cmax_audit:ephx2_CHEMBL3934885 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical PK Audit — Friluglanstat (`CHEMBL3934885` / NS-580) for `EPHX2`

**Verdict:** `PK_LOW_EXPOSURE` *(unverified/insufficiently established human unbound exposure for sEH/EPHX2 target engagement)*

---

### 1. Compound Identity & Physicochemical Profile
* **Name / Codes:** Friluglanstat (INN), **NS-580**, CAS `1422203-86-8`, PubChem CID `71267445`, `CHEMBL3934885` (patent `US9216968B2`, Example 11). Developed by Nippon Shinyaku Co., Ltd. *(Note: distinct from Gesynta Pharma's mPGES-1 inhibitor GS-248 / vipoglanstat.)*
* **Primary Known Pharmacology:** Selective, orally active **microsomal prostaglandin E synthase-1 (mPGES-1; `CHEMBL5658`)** inhibitor with verified ChEMBL biochemical potency `IC50 = 6.6 nM` (`pChEMBL = 8.18`; assays in `CHEMBL3886430`, `CHEMBL5726328`).
* **Target Under Audit (`EPHX2`):** Computational docking consensus `-11.921 kcal/mol` (`STABLE_BINDER`), but **zero experimental `EPHX2` bioactivity records** exist in ChEMBL (`chembl_total_nM_records = 2`, both for `CHEMBL5658`).
* **Physicochemical Properties (PubChem):** MW `516.9 g/mol`, `XLogP = 4.7`, `RotatableBondCount = 6`. High lipophilicity (`XLogP 4.7`) and MW `>500 Da` favor high plasma protein binding (low unbound fraction `fu`) and generally restrict passive CNS/BBB distribution.

---

### 2. Human Dosing, Oral Bioavailability (`%F`), Plasma `Cmax`, and BBB Penetration
* **Regulatory Labels & Literature:** Friluglanstat is an investigational Phase 2 candidate with **no FDA/EMA/PMDA approval label** and **0 PubMed records** (`friluglanstat`, `NS-580`, and `1422203-86-8` all return 0 PMIDs).
* **Clinical Dosing Regimen:** Oral administration. In the Japanese Phase 2 dose-determination trial (`jRCT2031210685`, endometriosis, 24 weeks), oral regimens of **50 mg, 100 mg, and 150 mg twice daily (BID)** were evaluated.
* **Oral Bioavailability (`%F`):** **Not publicly disclosed.**
* **Human Peak Plasma `Cmax` (Total & Unbound), `fu`, and `t1/2`:** **Not publicly disclosed.** While Phase 1 ADME (`NCT06670898`, `[14C]-NS-580` oral suspension in healthy male subjects, completed 2024-01-18) measured plasma `Cmax`, `Tmax`, `AUC0-inf`, and `t1/2` over 28 days, `HasResults` is `False` on ClinicalTrials.gov and no numerical PK parameters have been published.
* **BBB Penetration:** **Undisclosed / unverified.** No human CSF or preclinical brain-to-plasma partitioning data are available; with MW `516.9` and `XLogP 4.7` and peripheral pain indications, significant unbound CNS exposure cannot be assumed.

---

### 3. Unbound `Cmax` vs. Target Potency & ClinicalTrials.gov Audit
* **PK/PD Exposure Gap:** Without disclosed human `Cmax`, `%F`, or `fu`, unbound plasma `Cmax` (`Cmax,u = Cmax × fu`) cannot be quantified. Given `XLogP = 4.7`, high plasma protein binding is expected, which further compresses free systemic concentration. Moreover, friluglanstat lacks any experimentally confirmed `EPHX2` IC50/Ki (its known `6.6 nM` IC50 is on `mPGES-1`). Thus, chronic unbound systemic exposure sufficient to engage `EPHX2` is **unproven and cannot be assumed**.
* **ClinicalTrials.gov & Registry Aging Search:**
  * `NCT06670898` (Phase 1, `[14C]-NS-580` mass balance/PK in healthy adult males, Nippon Shinyaku, **COMPLETED**, no results posted) — not an aging trial.
  * `jRCT2031210685` (Phase 2, endometriosis, 50/100/150 mg BID) and `jRCT2031230134` (Phase 2, chronic prostatitis/chronic pelvic pain syndrome) — peripheral inflammatory pain trials, **not aging or geroscience trials**.

---

### 4. Audit Summary Table
| Parameter | Verified Finding | Source |
| :--- | :--- | :--- |
| Oral clinical dose | 50, 100, 150 mg PO BID (Phase 2) | `jRCT2031210685` |
| Oral bioavailability (`%F`) | Undisclosed (no label / 0 PubMed) | ClinicalTrials.gov / PubMed |
| Total & unbound `Cmax` | Undisclosed (`HasResults: False`) | `NCT06670898` |
| Protein binding (`fu`) & `t1/2` | Undisclosed (BID dosing suggests moderate `t1/2`) | `jRCT2031210685` |
| BBB penetration | Undisclosed; MW 516.9, XLogP 4.7 | PubChem CID `71267445` |
| Experimental potency | `mPGES-1` IC50 = 6.6 nM; `EPHX2` = untested | `CHEMBL3934885` |

**Conclusion:** Classified as **`PK_LOW_EXPOSURE`** due to the complete absence of disclosed human `Cmax`, `%F`, and `fu` data, expected low free fraction (`XLogP 4.7`, MW `516.9`), unverified BBB penetration, and lack of experimental `EPHX2` potency validation.