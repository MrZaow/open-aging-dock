<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL119639 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL119639` for 15-PGDH (`15pgdh_CHEMBL119639`)

## 1. Compound Identification & Development Status
- **Candidate / ChEMBL ID:** `CHEMBL119639`
- **IUPAC Name:** `N-(3,3-diphenylpropyl)-3a,4,5,6,7,7a-hexahydro-1H-benzimidazol-2-amine` (`(3,3-Diphenyl-propyl)-(3aS,7aS)-3a,4,5,6,7,7a-hexahydro-1H-benzoimidazol-2-yl-amine`)
- **SMILES:** `c1ccc(C(CCNC2=N[C@H]3CCCC[C@@H]3N2)c2ccccc2)cc1`
- **Standard InChIKey:** `JWACZJYBPSHELR-SFTDATJTSA-N`
- **Cross-References:** PubChem CIDs `44344896` / `136056105` (flat isomer CID `135778504`), BindingDB `BDBM50283430`, `SCHEMBL7326059`
- **Clinical Phase / Regulatory Status:** **Catalog / Preclinical only** (`max_phase = null`, `first_approval = null`, `oral = false`, `parenteral = false`, `therapeutic_flag = false`, `black_box_warning = 0` per ChEMBL). No FDA/EMA drug label exists.
- **Origin Literature:** Synthesized and evaluated as a calcium antagonist in Kane et al. (1994), *"Heterocyclic guanidines as calcium antagonists"*, *Bioorg. Med. Chem. Lett.* 4(2):351–354 (ChEMBL document `CHEMBL1159134`, DOI: `10.1016/S0960-894X(01)80143-8`).

---

## 2. Human Clinical Dosing & Pharmacokinetic Parameters
Searches across ChEMBL, PubChem, EuropePMC (`0` hits), and ClinicalTrials.gov (`0` trials) confirm that `CHEMBL119639` has **never entered human clinical testing** and has **no published human or animal PK dataset**:

| PK Parameter | Verified Value | Source / Status |
| :--- | :--- | :--- |
| **Human Oral / Clinical Dose** | None (not dosed in humans) | ChEMBL (`dosed_ingredient: false`, `max_phase: null`) |
| **Oral Bioavailability (`%F`)** | Not reported / Unknown | No FDA/EMA label or PK literature |
| **Plasma Protein Binding (`fu`)** | Not reported / Unknown | No ADME dataset available |
| **Total Human `Cmax`** | Not reported / Unestablished (`0 nM`) | No human PK studies |
| **Unbound Human `Cmax`** | Not reported / Unestablished (`0 nM`) | Cannot be computed without dose, `%F`, and `fu` |
| **Elimination Half-Life (`t1/2`)** | Not reported / Unknown | No human or preclinical PK studies |
| **BBB Penetration** | Unmeasured (predicted moderate/high passive permeability from Ro5/TPSA, uncertain efflux) | ChEMBL properties: MW `333.48`, ALogP `4.07`, TPSA `36.42 Å²`, HBD `2`, HBA `3`, Ro5 violations `0`, QED `0.87` |

---

## 3. Potency vs. Exposure & Off-Target Liability Comparison
- **Predicted 15-PGDH Affinity:** `consensus_kcal = -11.29 kcal/mol` (`md_verdict = STABLE_BINDER`). Thermodynamically ($\Delta G = RT \ln K_d$ at 298 K), `-11.29 kcal/mol` maps to a theoretical low-nanomolar affinity (~`5.2 nM`), though docking/MM-PBSA/MD consensus scores commonly overpredict biochemical $IC_{50}$ values by 10–1,000-fold and require direct enzymatic confirmation against recombinant 15-PGDH.
- **Exposure Gap:** Because `CHEMBL119639` is an unapproved catalog research compound with zero human dosing, `%F`, or `Cmax` measurements, **established unbound human `Cmax` is 0 nM** (`unbound Cmax / predicted IC50` cannot reach therapeutic target engagement without full preclinical ADME/PK and IND development).
- **Preclinical Off-Target Activity (ChEMBL Bioassays):**
  - `CHEMBL612545` (potassium-depolarized guinea pig ileum strip functional assay): **Calcium channel-blocking `pA2 = 6.88` (`Kd = 131.83 nM`)**.
  - `CHEMBL3762` (rat heart membrane `[3H]nitrendipine` binding): **L-type voltage-dependent calcium channel `IC50 > 1000 nM`** (`> 1.0 µM`).
  - **Translational Risk Note:** Even if oral exposure were achieved, the strongly basic heterocyclic guanidine scaffold with `ALogP = 4.07` and documented sub-micromolar functional calcium-channel antagonism (`131.83 nM`) warrants early counter-screening for L-type Ca²⁺ channel blockade (hypotension/negative inotropy), hERG inhibition, and high nonspecific plasma/tissue binding.
- **ClinicalTrials.gov Aging / Age-Related Trials:** `0` trials (`clinical_trials_count = 0`; no NCT IDs found).

---

## 4. Verdict & Next Steps
**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL119639` cannot support drug repurposing at this stage because it is a non-clinical `Catalog` compound (`max_phase = null`) with **no human dosing regimen, no measured `%F`, and unestablished (`0 nM`) total/unbound human `Cmax`**. Before advancing as a 15-PGDH inhibitor candidate:
1. Confirm biochemical 15-PGDH enzymatic $IC_{50}$ and selectivity over L-type calcium channels (`Kd = 131.83 nM` in `CHEMBL612545`) and hERG.
2. Run foundational in vitro ADME (microsomal stability, Caco-2/MDCK-MDR1 permeability/efflux, plasma protein binding `fu`) and rodent PK (`%F`, total/unbound `Cmax`, brain-to-plasma `Kp,uu`), with salt/formulation optimization if oral absorption or solubility is limiting.