<!-- task_key=red_team_audit:15pgdh_BROAD_03341 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: PF-04457845 (`15pgdh_BROAD_03341`) for 15-PGDH

**Verdict:** `DOWNGRADE_RISK` (halt further GPU MD compute pending wet-lab biochemical validation; severe unbound human exposure ceiling and unavoidable irreversible CNS FAAH1 ablation).

---

### 1. Novelty & Prior Literature Audit
- **PubMed & Bioassay Novelty Confirmed:** Both the pre-fetched query and targeted re-verification returned **0 PubMed hits** linking PF-04457845 (`CHEMBL1651534`, PubChem `CID 24771824`, CAS `1020315-31-4`) to 15-PGDH (`HPGD`). Across 1,559 ChEMBL activity records and PubChem BioAssays (`CID 24771824`), there is no experimental 15-PGDH activity; qHTS screens against other dehydrogenases (`ALDH1A2`, `ALDH1A3`, `ALDH2`, `ALDH3A1`; AIDs `2202376`, `2061312`, `2061308`, `2202377`) were **Inactive**.
- **Critical Structural/Mechanistic Caveat:** PF-04457845 is **not** a standard reversible non-covalent scaffold. It is a **mechanism-based irreversible covalent inhibitor** whose pyridazinyl-piperidine-urea warhead carbamylates catalytic **Ser241** of FAAH1 ($k_{\text{inact}}/K_i = 40,300\text{ M}^{-1}\text{s}^{-1}$, $\text{IC}_{50} = 7.2\text{ nM}$; `PMID 21505060`). Standard non-covalent docking (`-10.536 kcal/mol`) and unbiased MD (`2.254 Å`, `STABLE_BINDER`) neither model covalent warhead reactivity with 15-PGDH's NAD(+)-dependent SDR catalytic triad nor prove non-covalent affinity.

---

### 2. Oral Bioavailability, Human Plasma PK & Unbound $C_{\max,u}$ Realism
- **Preclinical & Human PK (`CHEMBL1651534`, `PMID 22044402`, `NCT00836082`):**
  - **Oral %F:** High in preclinical species (rat `88%`, dog `58%`). Rapid human oral absorption ($t_{\max} = 0.5–1.2\text{ h}$, food-independent), plasma $t_{1/2} \approx 18.5–20\text{ h}$, steady-state by day 7, `<0.1%` urinary excretion.
  - **Clinical Doses & Total $C_{\max}$ (`PMID 22044402`):** Phase 2 trials in knee osteoarthritis (`NCT00981357`) and cannabis withdrawal (`NCT01618656`, `PMID 30528676`) used **4 mg QD** (Phase 1 SRD/MRD tested up to 40 mg SD / 8 mg QD × 14 days). Representative human $C_{\max}$ values (MW `455.4`):
    - **1 mg:** `6.93 ng/mL` (`15.2 nM`)
    - **2 mg:** `13.9 ng/mL` (`30.5 nM`)
    - **4 mg (Phase 2 dose):** `53.7 ng/mL` (`117.9 nM`)
    - **8 mg (max Phase 1 MRD):** `129 ng/mL` (`283.3 nM`)
- **Unbound Plasma Exposure ($C_{\max,u}$) Gap:**
  - Human plasma unbound fraction is **$f_u \approx 0.039$ (`3.9%`)** (vs. `90%` PPB / $f_u = 0.10$ in liver microsome assay, `CHEMBL613373`).
  - At the **4 mg Phase 2 dose**, unbound **$C_{\max,u} \approx 4.6\text{ nM}$** (`~11.8 nM` if $f_u = 0.10$). Even at **8 mg QD**, **$C_{\max,u} \approx 11.0\text{ nM}$** (`~28.3 nM` if $f_u = 0.10$).
  - **Repurposing Implication:** Without experimental 15-PGDH $\text{IC}_{50} \le 10\text{ nM}$ (or covalent 15-PGDH inactivation), any typical sub-micromolar/micromolar docking hit (`0.5–10 µM`) faces a **50–1,000× unbound exposure deficit** at tolerated human Phase 1/2 doses.

---

### 3. Chronic Safety, BBB Penetration & On-Target FAAH1 Liability
- **Tolerability & Selectivity vs. BIA 10-2474:** Unlike BIA 10-2474 (`PMID 31901141`), PF-04457845 showed high proteome-wide serine hydrolase selectivity by ABPP (`PMID 21505060`) and was well tolerated across 5 completed trials (`NCT00836082`, `NCT00981357`, `NCT01092845`, `NCT01618656`, `NCT01665573`) up to 40 mg SD / 8 mg QD × 14 days without cognitive deficits (`PMID 22044402`). CYP inhibition is weak (`CHEMBL340` CYP3A4 $\text{IC}_{50} = 30\text{ µM}$; `CHEMBL289` CYP2D6 $\text{IC}_{50} = 14.5\text{ µM}$), though PubChem `AID 2202728` flags HepG2 CAR agonist activity.
- **Unavoidable CNS & Peripheral FAAH1 Ablation:** PF-04457845 is highly BBB-penetrant: `[11C]CURB` PET confirms **>95% human brain FAAH inhibition at 1 mg** (`PMID 26082009`), and `PMID 22044402` shows **>97% leukocyte FAAH1 inhibition at $\ge 0.3\text{ mg}$ SD / $0.5\text{ mg}$ QD**, elevating fatty acid amides (anandamide, PEA, OEA) **3.5–10×** with a **~2-week washout** to baseline.
- **Deconvolution Impossibility in Vivo:** The prior reason notes *"pending 15-PGDH IC50 and FAAH1 (7.2 nM) deconvolution."* However, because FAAH1 is irreversibly ablated at `0.3–1 mg` (well below `4–8 mg`), **in vivo deconvolution is impossible** for PF-04457845 itself. Note also that `NCT00981357` (knee OA, 4 mg QD) failed for futility.

---

### 4. Vendor Access & Compute Recommendation
- **CAS / Availability:** CAS `1020315-31-4` is widely available off-the-shelf from major chemical vendors (Cayman, MedChemExpress, Sigma-Aldrich).
- **Actionable Recommendation:** **Do NOT allocate additional GPU MD compute** to PF-04457845 (`DOWNGRADE_RISK`). First run a low-cost **wet-lab 15-PGDH biochemical assay** (testing time-dependent $\text{IC}_{50}$ with/without pre-incubation and jump-dilution reversibility). Only if PF-04457845 demonstrates **$\le 10\text{ nM}$** potency on 15-PGDH should medicinal chemistry pursue **non-covalent, peripherally restricted analogs** removing the reactive pyridazinyl-urea warhead.