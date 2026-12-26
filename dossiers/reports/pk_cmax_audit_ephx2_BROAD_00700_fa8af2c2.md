<!-- task_key=pk_cmax_audit:ephx2_BROAD_00700 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: Bifendate (`ephx2_BROAD_00700`)

**Verdict:** `PK_LOW_EXPOSURE`

### 1. Compound & Regulatory Identity
- **Candidate:** Bifendate (biphenyl dimethyl dicarboxylate, DDB, BDD; PubChem CID `108213`; ChEMBL `CHEMBL105184`; CAS `73536-69-3`, `111897-25-7`, `111897-26-8`).
- **Physicochemical Profile:** MW `418.3` g/mol, `XLogP = 2.8`, 7 rotatable bonds; practically insoluble in water (`PMID: 10596357`, `PMID: 18673260`).
- **Regulatory Status:** `Launched` regionally in East Asia (China/Korea, e.g., DDB dropping pills, Pennel, Godex) as a hepatoprotective ALT-lowering agent. **No FDA or EMA label exists.**

---

### 2. Oral Dosing Regimen & Bioavailability (`%F`)
- **Clinical Dosing:** Standard clinical oral regimens use **three-times-daily (TID)** administration (`PMID: 19343062`, `PMID: 19845435`), typically **25 mg TID** or **45–67.5 mg/day** in adults (`30–45 mg/day` in patients ≤12 years) for chronic hepatitis B for up to 12 months (`PMID: 12133500`), or in combination with ursodeoxycholic acid (`PMID: 33824248`).
- **Oral Bioavailability (`%F`):** Conventional oral tablets and suspensions exhibit **low absolute bioavailability of 20–30%** (`PMID: 2239337`), with poor aqueous dissolution and high fecal excretion (~70% unchanged). Clinical formulations use PEG 6000 solid-dispersion **dropping pills** (1.5 mg/pill) or experimental SNEDDS/silica solid dispersions to accelerate dissolution and boost relative oral exposure (`PMID: 2239337`, `PMID: 26219343`).

---

### 3. Human PK Parameters (`Cmax`, `fu`, `t1/2`, BBB)
| Parameter | Observed / Verified Evidence | Notes / Source |
| :--- | :--- | :--- |
| **Total Plasma `Cmax`** | Analytical human plasma range **2–200 ng/mL** (`4.8–478 nM`) | Validated human HPLC-MS bioequivalence assay (`PMID: 16242290`); exact human `Cmax` not exposed in abstract. Preclinical beagle silica-SD `Cmax = 153.1 ng/mL` (`~366 nM`), `AUC0-t = 979.8 ng·h/mL` (~1.6× commercial dropping pills, `PMID: 26219343`). |
| **Protein Binding (`fu`)** | **Not reported in humans** (data gap) | Neutral lipophilic diester (`XLogP = 2.8`) expected to show moderate-to-high plasma protein binding; **unbound `Cmax`** is plausibly **low-to-mid nanomolar (`<< 100 nM`)**. |
| **Elimination Half-Life (`t1/2`)** | **Short** (requires TID dosing; exact human `t1/2` not in indexed abstracts) | Extensively metabolized in liver; induces human CYP3A4 (`PMID: 19343062`) and alters talinolol clearance (`PMID: 19845435`). |
| **BBB Penetration** | **Low** | Predominant hepatic/RES distribution (`PMID: 22172025`); low-dose co-administration failed to rescue cognitive/memory deficits in T2DM mice despite metabolic improvement (`PMID: 33537476`). |

---

### 4. Target Potency (`EPHX2` / sEH) & ClinicalTrials.gov Comparison
- **Target Engagement (`CHEMBL2409`, human EPHX2):** No experimental `IC50` or `Ki` for bifendate against human sEH/EPHX2 exists in ChEMBL (`CHEMBL105184`) or EuropePMC. ChEMBL records only weak non-target cellular/ADMET activities (`IC50 = 100 µM` in K562/ADMET; `EC50 = 5.0 µg/mL` [`~12 µM`]; `ABCB1 FC = 1.2`), and recent oncology assays report `IC50 = 105.00 µg/mL` (`~251 µM`) for DDB in MDA-MB-468 cells (`PMID: 42286551`).
- **Exposure vs. Potency Gap:** Consensus docking (`-6.132 kcal/mol`, `md_verdict: null`) implies weak micromolar affinity (`~10–100 µM`), orders of magnitude weaker than benchmark human `EPHX2` inhibitors (`CHEMBL2409` `IC50/Ki = 0.02–0.05 nM`) and **100- to 1,000-fold above** estimated unbound human plasma `Cmax` (`<< 100 nM` within a `4.8–478 nM` total analytical range).
- **ClinicalTrials.gov:** `0` trials for `"bifendate"` and `0` aging/EPHX2 trials. Six trials under `"biphenyl dimethyl dicarboxylate"` (`NCT03578055`, `NCT06078722`, `NCT02347319`, `NCT06152991`, `NCT06068140`, `NCT01393678`) all target hepatobiliary/liver disorders (MAFLD/NAFLD, chronic hepatitis, cholecystitis).
- **Safety / DDI Caveat:** Generally tolerated clinically for liver disease, but CYP3A4 induction (`PMID: 19343062`: 10.5–37.5% cyclosporine `AUC0-∞` drop) and P-gp interaction (`PMID: 19845435`) pose polypharmacy DDI risks in older adults, and supratherapeutic doses (`0.25–1 g/kg`) induce hypertriglyceridemia in rodents/rabbits (`PMID: 16723084`).

### 5. Conclusion
Bifendate fails PK feasibility for systemic or CNS `EPHX2` inhibition due to low oral bioavailability (`20–30%` for tablets), unverified `fu`, sub-micromolar total/unbound plasma exposure (`2–200 ng/mL` assay range; `<< 100 nM` estimated unbound `Cmax`), poor BBB penetration, and absent experimental `EPHX2` potency (`-6.132 kcal/mol` docking only). **Verdict: `PK_LOW_EXPOSURE`.**