<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL114536 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit — `CHEMBL114536` (`15pgdh_CHEMBL114536`)

### 1. Compound Identity & Development Status
- **Identifier:** `CHEMBL114536` | PubChem CID `10736249` | BindingDB `BDBM50091640` | CAS: None assigned in PubChem
- **Chemical Name:** `5-[4-(4-benzylpiperidin-1-yl)but-1-ynyl]-1H-benzotriazole` ($\text{C}_{22}\text{H}_{24}\text{N}_4$, MW `344.5` g/mol)
- **Development Phase:** `Catalog` / Preclinical (`max_phase: null`, `pref_name: null`; no FDA/EMA drug label)
- **Origin Literature:** Synthesized by CoCensys, Inc. as a subtype-selective NMDA receptor antagonist in Wright et al., *J. Med. Chem.* 2000, 43(18), 3408–3419 (PMID `10978188`, DOI `10.1021/jm000023o`, ChEMBL document `CHEMBL1133639`).

---

### 2. Human Dosing, Oral Bioavailability (%F), Plasma Cmax & BBB Penetration
| Parameter | Verified Finding | Source / Basis |
| :--- | :--- | :--- |
| **Human Oral/Clinical Dose** | **None / N/A** (never tested in humans) | ChEMBL (`max_phase: null`), ClinicalTrials.gov (`0` trials) |
| **Oral Bioavailability (`%F`)** | **Unknown / N/A** in humans; not quantified in ChEMBL/PubMed for `CHEMBL114536` | PMID `10978188` |
| **Plasma Protein Binding (`fu`)** | **Unknown / N/A** (lipophilic base, `XLogP = 4.4`) | PubChem CID `10736249` |
| **Total & Unbound `Cmax`** | **0 nM / N/A** (no human PK data) | `pubmed_pk_safety: []` |
| **Half-Life (`t1/2`)** | **Unknown / N/A** | No PK studies indexed |
| **BBB Penetration** | **Unmeasured in humans; predicted CNS-penetrant** (`MW 344.5`, `TPSA 44.8` Å², `XLogP 4.4`, `HBD 1`, `HBA 3`, basic piperidine N) | PubChem CID `10736249` |

**Preclinical SAR Context (PMID `10978188`):**
- `CHEMBL114536` replaced a metabolically labile phenol H-bond donor (which lacked oral activity due to rapid first-pass phenol metabolism) with a `1H-benzotriazole` core on a `but-1-ynyl` linker.
- In the same Wright et al. (2000) series, benzotriazoles and butynyl linkers showed weaker NR1A/2B potency than propynyl benzimidazolone analogues (e.g., lead compound `46b`, `IC50 = 5.3 nM`, which showed oral activity at 10–30 mg/kg in 6-OHDA-lesioned rats with reduced brain penetration vs. the parent phenol). No quantitative `%F`, `Cmax`, or brain-to-plasma ratio (`Kp,uu`) is reported for `CHEMBL114536`.

---

### 3. Target Potency vs. Exposure & ClinicalTrials.gov Check
- **Predicted 15-PGDH Binding:** `consensus_kcal = -11.491` kcal/mol (`md_verdict = STABLE_BINDER`), consistent with strong theoretical binding, but **zero experimental 15-PGDH biochemical IC50 data** exist for `CHEMBL114536`.
- **Known Off-Target Potency (`CHEMBL2015`, NMDA1/NR1A in *Xenopus* oocytes):**
  - NR1A/2B (`NR1A/2AB` assay record): **`IC50 = 220.0 nM`** (`pChEMBL = 6.66`)
  - NR1A/2A: `IC50 > 100,000 nM`
  - NR1A/2C: `IC50 > 100,000 nM`
- **Exposure vs. Potency Gap:** Because human oral dosing, `%F`, and plasma `Cmax` are completely absent (`0 nM` established human exposure), `15pgdh_CHEMBL114536` cannot currently reach target exposure in humans without full de novo preclinical PK, IND-enabling toxicology, and Phase 1 clinical testing. Furthermore, given its CNS-favorable physicochemical profile (`TPSA 44.8` Å², `XLogP 4.4`) and `220 nM` NR1A/2B NMDA antagonism, achieving systemic unbound exposure near or above `~220 nM` would carry meaningful CNS/NMDA-antagonist off-target liability unless 15-PGDH potency is verified at low-nM/sub-nM levels or peripheral restriction is engineered (e.g., higher TPSA / polar functional groups).
- **ClinicalTrials.gov Check:** `0` trials (`clinical_trials_count: 0`, `clinical_trials_sample: []`) for `CHEMBL114536` in aging or any other indication.

---

### 4. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL114536` is an unapproved preclinical catalog molecule (`CID 10736249`) with **no established human oral dosing, unknown `%F`, and zero human plasma `Cmax` exposure** (nor published animal PK parameters). Before advancing as a 15-PGDH candidate, experimental 15-PGDH enzymatic IC50 validation, hepatocyte metabolic stability / rodent `%F` and `fu` profiling, and counter-screening against NR1A/2B NMDA (`IC50 = 220 nM`) are required.