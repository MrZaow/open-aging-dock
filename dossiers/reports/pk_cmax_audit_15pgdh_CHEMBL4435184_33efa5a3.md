<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435184 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `15pgdh_CHEMBL4435184`

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `15pgdh`)  
**Candidate:** `CHEMBL4435184` (PubChem `CID 71725026`; synonyms: `KUC113711N`, `BDBM50528052`, `KSC-355-100-020`; CAS: none indexed)  
**Structure / Stage:** `CCc1ccc(OCCN2CCN(C(=O)c3cc4ccccc4[nH]3)CC2)cc1` (`C23H27N3O2`, MW `377.49 g/mol`) — `Catalog` (`max_phase: null`)  
**In Silico Screen:** Consensus docking `-10.745 kcal/mol`, MD verdict `STABLE_BINDER`  
**Audit Verdict:** **`PK_LOW_EXPOSURE`**

---

## 1. Human Dosing Regimen & Oral Bioavailability (`%F`)

* **Regulatory & Clinical Status:** `CHEMBL4435184` has **no FDA or EMA drug label**, no OTC/clinical approval, and `max_phase: null` in ChEMBL.
* **Human Dosing Regimen:** **None (N/A)**. Zero human clinical studies exist for `CHEMBL4435184` or its catalog synonyms.
* **Oral Bioavailability (`%F`):** **Unknown / Not Determined** in humans (0 PubMed PK/safety publications; `pubmed_pk_safety = []`).

---

## 2. Human PK Parameters & BBB Penetration

| Parameter | Value in Humans | Source / Notes |
| :--- | :--- | :--- |
| **Oral Dose** | N/A (not tested in humans) | Catalog SAR compound (`max_phase: null`) |
| **Oral Bioavailability (`%F`)** | Unknown | No human or published animal PK data |
| **Plasma Protein Binding (`fu`)** | Unknown | No experimental human `PPB` reported |
| **Total Peak Plasma `Cmax`** | N/A (unestablished) | 0 PK records in PubMed / FDA / EMA |
| **Unbound Peak Plasma `Cmax`** | **N/A (unestablished)** | Cannot support exposure-based target coverage |
| **Half-Life (`t1/2`)** | Unknown | Not characterized |
| **BBB Penetration (`Kp,uu`)** | Unknown in vivo | Physicochemical profile (MW `377.49`, XLogP `4.1`, ALogP `3.57`, TPSA `48.57 Å²`, HBD `1`, HBA `3`, RotatableBonds `6`, QED `0.71`) is consistent with passive CNS permeability, and it belongs to a D3R agonist SAR series (`PMID: 32342685`), but human BBB `Kp,uu` and efflux are unmeasured. |

---

## 3. Target Potency Comparison, Off-Target Profile & ClinicalTrials.gov

* **Experimental Bioactivity (`ChEMBL`):**
  * **15-PGDH (`15pgdh`):** **No experimental IC50/Ki reported** in ChEMBL or PubMed (`pubmed_novelty = []`). Potency relies solely on in silico docking (`-10.745 kcal/mol`) and MD (`STABLE_BINDER`).
  * **Reported Off-Target Activity:** Documented in `CHEMBL4402608` (`PMID: 32342685`, *J Med Chem* 2020, *"Discovery, Optimization, and Characterization of ML417: A Novel and Highly Selective D3 Dopamine Receptor Agonist"*) and patent `CHEMBL5729677` (2023):
    * **D(3) dopamine receptor (`CHEMBL234`):** `EC50 = 1,600.0 nM` (`Emax = 98.0%`, `pChEMBL = 5.80`).
    * **D(2) dopamine receptor (`CHEMBL217`):** `IC50 > 50,000.0 nM`.
* **Exposure vs. Potency Gap:** Because human dosing, `%F`, `fu`, and unbound `Cmax` are completely unestablished (`N/A`), **human unbound `Cmax` cannot be shown to reach any plausible 15-PGDH IC50**. Furthermore, any systemic exposure approaching micromolar concentrations would carry potential **D3 dopamine receptor agonism** (`EC50 = 1,600 nM`) as an off-target liability.
* **ClinicalTrials.gov Check:**
  * **Compound trials (`CHEMBL4435184` / `KUC113711N`):** **0 trials** (`clinical_trials_count = 0`).
  * **Target-class (`15-PGDH`) aging context:** Clinical translation of 15-PGDH inhibition in aging is currently represented by dedicated clinical candidates such as **MF-300** (`NCT07613684`, SAD/MAD in healthy participants, *Completed*; `NCT07921420`, age-related sarcopenia, *Not Yet Recruiting*), alongside older non-aging 15-PGDH expression/biomarker trials (e.g., `NCT01465113`).

---

## 4. Conclusion

**Verdict: `PK_LOW_EXPOSURE`**  
`CHEMBL4435184` is an uncharacterized preclinical/catalog SAR analog from a D3 receptor agonist series (`PMID: 32342685`) with zero human PK, dosing, `%F`, or unbound `Cmax` data and no experimental 15-PGDH potency validation. Human systemic exposure is unestablished/zero, preventing advancement without foundational 15-PGDH biochemical validation, ADME/PK profiling, and D3R selectivity counter-screening.