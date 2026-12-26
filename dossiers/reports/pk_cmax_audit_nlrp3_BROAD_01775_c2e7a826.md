<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01775 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: Fenoverine (`BROAD_01775`) for NLRP3

**Verdict:** `PK_SAFETY_BLOCK`  
**Candidate:** Fenoverine (PubChem `CID 72098`, CAS `37561-27-6`, ChEMBL `CHEMBL1512949`, MW `459.6 g/mol`, XLogP `4.2`)  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (`NLRP3`) — Docking `-9.731 kcal/mol` (`STABLE_BINDER`)

---

### 1. Clinical Dosing Regimen & Oral Bioavailability (`%F`)
* **Regulatory Status:** Not FDA-approved or centrally EMA-approved. Historically marketed in Europe (e.g., *Spasmopriv* in France) and Asia (e.g., *Fexadin* in South Korea) as a phenothiazine-derived musculotropic spasmolytic for irritable bowel syndrome (IBS) and visceral cramps (`CHEMBL1512949`, `max_phase = 3.0`). Withdrawn or heavily restricted in several jurisdictions (including France) following pharmacovigilance reports of severe rhabdomyolysis.
* **Standard Oral Regimen:** `100 mg` three times daily (TID) or `200 mg` twice daily (BID) (`300–400 mg/day`), restricted to short treatment courses (typically `≤ 6–8 weeks`; e.g., `NCT01507922` / `PMID 24262593` dosed `100 mg TID` for `8 weeks` in IBS).
* **Oral Bioavailability (`%F`):** Absolute `%F` is **not quantitatively reported** in FDA/EMA labels or public PK databases. Fenoverine exhibits good gastrointestinal/duodenal absorption (absorption lag-time `~20 min`) but undergoes substantial **hepatic first-pass metabolism**, evidenced by markedly elevated toxicity in hepatic impairment (`PMID 32334639`).

---

### 2. Human Plasma `Cmax` (Total & Unbound), Half-Life, and BBB Penetration
| PK Parameter | Observed / Reported Value | Notes & Source Basis |
| :--- | :--- | :--- |
| **Total `Cmax` (500 mg single oral)** | `~800 ng/mL` (`1.74 µM`, `1,741 nM`) at `Tmax ~2 h` | Single-dose human PK data |
| **Total `Cmax` (PK profiling / 100–200 mg scaled)** | `~308 ng/mL` (`670 nM`) reported; `~160–320 ng/mL` (`348–696 nM`) linear scaling | Dose-proportional scaling from `500 mg` |
| **Plasma Protein Binding (`fu`)** | `~67.9%` bound (`fu ≈ 0.321`); secondary sources note extensive plasma/tissue binding | High lipophilicity (`XLogP = 4.2`) |
| **Unbound `Cmax,u` (100–200 mg therapeutic)** | **`~112–223 nM`** (`0.11–0.22 µM`) at `fu = 0.321` (`~215 nM` at `308 ng/mL`; lower `~17–35 nM` if `fu = 0.05`) | Calculated from `MW = 459.6` |
| **Unbound `Cmax,u` (500 mg supra-therapeutic)** | **`~559 nM`** (`0.56 µM`) at `fu = 0.321` | Single high-dose upper bound |
| **Elimination Half-Life (`t1/2`)** | `~4–7 h` (typically `~5 h`) | Requires TID dosing (`PMID 20228043`) |
| **BBB Penetration (`Kp,uu`)** | **Unquantified** in human CSF/brain | Physicochemical profile (`MW 459.6`, `XLogP 4.2`) allows passive permeability, but no human CNS/BBB PK data exist |

---

### 3. Target Potency Comparison & ClinicalTrials.gov Check
* **PK vs. Potency:** No experimental biochemical or cellular `IC50` exists linking fenoverine to `NLRP3` inhibition (literature linking NSAIDs to NLRP3 involves *fenamate* NSAIDs such as mefenamic acid via VRAC blockade, not phenothiazine spasmolytics). Against an unvalidated docking estimate (`-9.731 kcal/mol`, theoretically suggestive of sub-µM `Kd`), therapeutic unbound plasma exposure (`~112–223 nM`) could sit near a hypothetical `~100–500 nM` affinity window, but `t1/2 ~5 h` yields rapid trough decline without sustained target coverage and without confirmed functional `NLRP3` potency.
* **ClinicalTrials.gov Audit:** Only **1** trial exists (`NCT01507922`, Phase 4, Completed, `100 mg TID` vs. trimebutine `150 mg TID` for 8 weeks in IBS, adults `≥18 years`; published in `PMID 24262593`). **Zero** aging, geroscience, neurodegeneration, or inflammasome trials are registered.

---

### 4. Safety Block Rationale (`PK_SAFETY_BLOCK`)
Even though nominal unbound `Cmax` reaches the low-hundreds nanomolar range, **chronic systemic administration for aging/NLRP3 indications is contraindicated by severe, unpredictable myotoxicity**:
1. **Rhabdomyolysis & Acute Renal Failure (ARF):** In a 16-year retrospective cohort of `8,257` fenoverine-prescribed patients (`PMID 32334639`), fenoverine-associated rhabdomyolysis occurred in `0.27%` (`22/8,257`) overall and surged to **`2.03%` (`19` cases) in patients with liver cirrhosis** vs. `0.04%` (`3` cases) in non-cirrhotic patients (`p < 0.001`). Seven patients developed ARF and **four died** (`oliguric ARF`, `p = 0.005`). Cases also occur in older adults without cirrhosis (`PMID 16252617`, 77-year-old after 4 days).
2. **Elderly & Chronic Dosing Liability:** Rhabdomyolysis clusters with cumulative exposure (mean `~2 weeks`, `~4,000 mg` total dose), hepatic dysfunction, and co-medications (e.g., fibrates)—making long-term daily dosing in aging populations unsafe.
3. **Regulatory Withdrawals:** Pharmacovigilance clusters (`PMID 1299995`) led to strict duration caps (`≤ 6 weeks`), warnings, and market withdrawals (e.g., France). Fenoverine is unsuitable for chronic geroprotective repurposing.