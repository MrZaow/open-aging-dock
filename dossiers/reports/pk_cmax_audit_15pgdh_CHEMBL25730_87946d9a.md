<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL25730 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Clinical Pharmacokinetics Audit: `CHEMBL25730` vs. 15-PGDH

### 1. Compound Identity & Regulatory Status
- **Identifiers:** `CHEMBL25730` | PubChem CID `10021240` | InChIKey `HADQVLLXWGMTEP-UHFFFAOYSA-N` | Nikkaji `J578.060H`
- **IUPAC Name:** `4-(benzylamino)-N-(3,4-dimethyl-1,2-oxazol-5-yl)benzenesulfonamide`
- **SMILES:** `Cc1noc(NS(=O)(=O)c2ccc(NCc3ccccc3)cc2)c1C`
- **Physicochemical Properties:** MW `357.44 g/mol`, XLogP3 `3.2` (ALogP `3.70`), TPSA `92.6 Å²` (PubChem Cactvs; ChEMBL PSA `84.23 Å²`), HBD `2`, HBA `5`, rotatable bonds `6`, `0` Lipinski Ro5 violations.
- **Clinical / Regulatory Status:** Preclinical catalog/SAR compound (`max_phase: null`, `oral: false`, `therapeutic_flag: false` in ChEMBL; no CAS entry in PubChem; no USAN/INN; no FDA or EMA drug label).

### 2. Human Dosing, Bioavailability (`%F`), `Cmax`, and BBB Penetration
- **Human Oral/Clinical Dosing Regimen:** **None** (never dosed in humans; 0 ClinicalTrials.gov studies, 0 PubMed PK/safety records).
- **Oral Bioavailability (`%F`):** **Unknown / Not established** in humans or reported in ChEMBL/PubMed.
- **Peak Plasma `Cmax` (Total & Unbound) & `fu`:** **Unknown / Not established (0 nM clinically verified)**. No human plasma concentration-time profile, `fu`, or elimination half-life (`t1/2`) exists.
- **BBB Penetration:** **Unknown / Unmeasured.** Structurally, `CHEMBL25730` is an acidic sulfonamide (`pKa < 7` noted for this scaffold in `PMID: 7731020`) with TPSA `92.6 Å²` and `2` H-bond donors, suggesting predominantly anionic speciation at physiological pH `7.4` and likely limited passive CNS permeability unless actively transported, though no experimental `Kp,uu` data exist.

### 3. Preclinical Pharmacology & Exposure vs. Target Potency
- **Known Experimental Bioactivity (ChEMBL):** `CHEMBL25730` originates from Bristol-Myers Squibb endothelin ($\text{ET}_\text{A}$) antagonist SAR papers (`PMID: 8308857`, *J. Med. Chem.* 1994; `PMID: 7731020`, *J. Med. Chem.* 1995), where it was a weak early hit (`IC50 = 9800.0 nM` / `9.8 µM`, `pChEMBL = 5.01` in rat VSM-A10 cells against `[125I]ET-1` binding, `CHEMBL4566` / `CHEMBL252`; functional `Kb = 100000.0 nM` / `100.0 µM` in rabbit carotid artery rings, `CHEMBL374`) before optimization shifted to naphthalenesulfonamides (`5-(dimethylamino)-N-(3,4-dimethyl-5-isoxazolyl)-1-naphthalenesulfonamide`).
- **15-PGDH Potency Comparison:** Computational docking gave consensus `-9.782 kcal/mol` (`STABLE_BINDER`), but **zero experimental 15-PGDH (`HPGD`) `IC50`/`Ki` data** exist for `CHEMBL25730`. Even if biochemical potency were assumed in the `10–100 nM` range, **no human PK exists to support any unbound plasma exposure** (`unbound Cmax / IC50` is indeterminate / `0`). Off-target $\text{ET}_\text{A}$ antagonism (`9.8 µM`) would also require selectivity profiling.

### 4. ClinicalTrials.gov Context (`CHEMBL25730` & 15-PGDH / Aging)
- **`CHEMBL25730` Trials:** `0` studies found.
- **Target (`15-PGDH`) & Aging/Sarcopenia Trials:**
  - `NCT07613684` (`COMPLETED`, Phase 1): *Single and Multiple Ascending Dosing Administration of MF-300 in Healthy Participants* (dedicated clinical 15-PGDH inhibitor).
  - `NCT07921420` (`NOT_YET_RECRUITING`, Phase 2): *MF-300 for Treatment of Age-Related Sarcopenia* (Elderly Sarcopenia).
  - Other `15-PGDH` studies on ClinicalTrials.gov (e.g., `NCT07751263` osteoarthritis/ankylosing spondylitis; `NCT01465113` Vitamin D in Barrett's esophagus; `NCT01403103` withdrawn colorectal cancer study) do not test `CHEMBL25730`.

### 5. Verdict: `PK_LOW_EXPOSURE`
`CHEMBL25730` is an unadvanced 1994/1995 preclinical benzenesulfonamide SAR analog with **no FDA/EMA label, no human dosing, no `%F`, and no measured human total or unbound `Cmax`**, yielding zero verified clinical exposure against 15-PGDH. Advancing this scaffold would require de novo 15-PGDH biochemical validation, full ADME/PK (`%F`, `fu`, microsomal stability, `Kp,uu`), and IND-enabling toxicology.