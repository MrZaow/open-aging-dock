<!-- task_key=pk_cmax_audit:15pgdh_CHEMBL4435421 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

## Tier 10 Clinical Pharmacokinetics Audit: `CHEMBL4435421` (15-PGDH)

### 1. Candidate Identity & Regulatory Status
- **Candidate ID**: `15pgdh_CHEMBL4435421`
- **ChEMBL ID / PubChem CID**: `CHEMBL4435421` / CID `4440850`
- **InChIKey / Catalog Synonyms**: `ZEAZYZJHBHLZMU-UHFFFAOYSA-N`; *N*-[3-(trifluoromethyl)phenyl]benzoxazole-2-amine (`SR-01000046405`, `Z55889541`, `SCHEMBL11377043`)
- **SMILES**: `FC(F)(F)c1cccc(Nc2nc3ccccc3o2)c1`
- **Development Phase**: `Catalog` (`max_phase: null`, `first_approval: null`, `dosed_ingredient: false`, no CAS registered in PubChem CAS lookup).
- **Physicochemical Profile** (ChEMBL / PubChem): MW `278.23` g/mol (`C14H9F3N2O`), `XLogP = 4.3` (`ALogP = 4.59`), `TPSA = 38.06` Å², `HBD = 1`, `HBA = 3`, rotatable bonds `2`, Ro5 violations `0`, `QED = 0.74`.

---

### 2. Human Dosing, Bioavailability (`%F`), Plasma `Cmax`, Half-Life & BBB Penetration
A targeted audit of FDA/EMA labels, ChEMBL, PubChem, EuropePMC, and PubMed confirms **zero human clinical or preclinical pharmacokinetic data** for `CHEMBL4435421`:

| PK Parameter | Verified Value / Status | Evidence Source |
| :--- | :--- | :--- |
| **Human Oral / Clinical Regimen** | **None / Not established** (never approved or dosed in humans) | ChEMBL (`max_phase: null`, `dosed_ingredient: false`) |
| **Oral Bioavailability (`%F`)** | **Unknown / Not reported** | EuropePMC / PubMed (`0` PK hits) |
| **Plasma Protein Binding (`fu`)** | **Unknown / Not measured** | EuropePMC / PubMed (`0` PK hits) |
| **Peak Plasma `Cmax` (Total & Unbound)** | **Unknown / No human exposure data** | No FDA/EMA label or clinical PK study |
| **Elimination Half-Life (`t1/2`)** | **Unknown / Not measured** | EuropePMC / PubMed (`0` PK hits) |
| **BBB Penetration** | **Unknown (no experimental human/animal Kp,uu)** | Low TPSA (`38.06` Å²) & `XLogP 4.3` suggest passive permeability risk/potential, but high lipophilicity may drive high PPB and rapid CYP clearance; uncharacterized |

---

### 3. Target Potency vs. Human Unbound `Cmax` & Bioassay Evidence
- **15-PGDH Potency**: **No experimental biochemical or cellular IC50/Ki** against human `15-PGDH` exists in ChEMBL or PubChem. Current evidence is purely computational (`consensus_kcal = -9.95`, `md_verdict = STABLE_BINDER`).
- **Known Experimental Activity**:
  - ChEMBL records only 1 bioactivity measurement (`activity_id: 19436774`, assay `CHEMBL4430641`, target `CHEMBL612545`, document `CHEMBL4428106`, PMID `27614916`, *Bioorg. Med. Chem.* 2016): weak inhibition of baker's yeast α-glucosidase with `IC50 = 120,240.0 nM` (`120.24 µM`), flagged as `"Outside typical range"`.
  - PubChem BioAssay summary for CID `4440850` shows `Inactive` outcomes in high-throughput screens (e.g., AID `1259310` FBW7, AID `1259374` MITF, AID `1259422` TEAD-YAP).
- **Exposure-Potency Comparison**: Because human unbound `Cmax` is unestablished (`0` human PK records) and experimental `15-PGDH` IC50 is unknown, no `Cmax,u / IC50` therapeutic coverage ratio can be demonstrated.

---

### 4. ClinicalTrials.gov Check
- **Total Trials**: `0` (`clinical_trials_count: 0`; ClinicalTrials.gov v2 API query for `CHEMBL4435421` / `benzoxazol-2-amine` returned `0` studies).
- **Aging / Age-Related Trials**: None (`0` NCT IDs).

---

### 5. Conclusion & Verdict
**Verdict: `PK_LOW_EXPOSURE`**

`CHEMBL4435421` is an uncharacterized commercial screening/catalog compound (`max_phase: null`) with no FDA/EMA label, no clinical trials (`0` NCTs), no published human or animal PK (`%F`, `fu`, `t1/2`, total/unbound `Cmax`, and BBB `Kp,uu` are all unknown), and no verified experimental activity against `15-PGDH` (only `120.24 µM` off-target yeast α-glucosidase inhibition in PMID `27614916`). Without demonstrated human oral bioavailability or measurable unbound systemic plasma exposure, chronic target engagement in humans is unsubstantiated. Before further aging-program advancement, experimental `15-PGDH` IC50 determination, aqueous solubility, microsomal stability/PPB (`fu`), and rodent PK (`%F`, `Cmax,u`) profiling are required.