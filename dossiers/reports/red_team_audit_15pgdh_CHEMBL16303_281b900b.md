<!-- task_key=red_team_audit:15pgdh_CHEMBL16303 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `CHEMBL16303` (`15pgdh_CHEMBL16303`)

**Verdict: `DOWNGRADE_RISK`**  
Recommend halting additional GPU MD spend on `CHEMBL16303` until stereochemistry, commercial availability, and AMPA off-target liability are addressed.

---

### 1. Critical Challenge to `prior_verdict` & `prior_reason`

- **Factual error in `prior_reason` (`0/45 active PubChem assays`)**: Direct inspection of PubChem `assaysummary` for `CID 44270821` (`CHEMBL16303`) shows **8/45 `Active` assay rows** (all in `AID 31581`, `[3H]AMPA` binding to rat brain membranes across subunits `P19490`–`P19493`, with **IC50 = 1.3 µM and 3.2 µM**), while the remaining 37/45 rows are `Unspecified`—not confirmed inactive.
- **Confirmed primary pharmacology (`AMPA receptor antagonist`)**: All 12 ChEMBL activity records originate from a 1997 Eli Lilly medicinal chemistry paper (Bleisch et al., *Bioorg. Med. Chem. Lett.* 1997, 7(9), 1161–1166; DOI `10.1016/S0960-894X(97)00185-6`, ChEMBL document `CHEMBL1129921`): *"Structure-activity studies of aryl-spaced decahydroisoquinoline-3-carboxylic acid ampa receptor antagonists"*.
  - **AMPA (`CHEMBL2093871`) binding (`CHEMBL644177`)**: IC50 = `1300 nM` (`pChEMBL 5.89`), `3200 nM` (`pChEMBL 5.50`), and `55400 nM` (`pChEMBL 4.26`).
  - **AMPA functional cortical slice depolarization (`CHEMBL783636`)**: IC50 = `13400 nM` (`pChEMBL 4.87`), `14900 nM` (`pChEMBL 4.83`), and `58700 nM` (`pChEMBL 4.23`).
  - **NMDA (`CHEMBL1907608`)**: Weak/inactive (`98000 nM` in `CHEMBL749992`; `>100000 nM` in `CHEMBL749992` and `CHEMBL783638`).
- **Undefined 4-center stereochemistry (`chirality: -1`)**: The task SMILES (`O=C(O)C1CC2CC(c3ccc(-c4nn[nH]n4)cc3)CCC2CN1`) and `CID 44270821` lack stereochemical assignments across 4 chiral centers on the decahydroisoquinoline core. PubChem lists defined diastereomers under the same connectivity (`CID 10314368` and `CID 9905454`), and ChEMBL's >40-fold span of AMPA IC50s (1.3 vs 55.4 µM) on `CHEMBL16303` reflects collapsed stereoisomer data. Docking/MD (`consensus_kcal = -10.122`, `md_rmsd_mean_A = 2.803`) on an unspecified stereoisomer is methodologically unreliable.

---

### 2. PubMed Novelty & Target Validation

- **Novelty**: `pubmed_novelty: []` and targeted literature queries show **zero published links** between `CHEMBL16303` / aryl-spaced decahydroisoquinoline-3-carboxylic acids and **15-PGDH**.
- **Gap**: Despite computational engagement of catalytic `TYR151_A` and `NAD302_A`, there is no experimental 15-PGDH biochemical IC50, Ki, or cocrystal precedent for this scaffold.

---

### 3. Oral `%F`, Plasma `Cmax` vs `IC50` Realism & PK Class Precedent

- **Physicochemical reality check**: `C17H21N5O2` (`MW 327.39`, `TPSA 103.8–104 Å²`, `HBD 3`, `HBA 5–6`, PubChem `XLogP = 0`, ChEMBL `ALogP = 1.81`). Although Ro5-compliant, the molecule combines a basic secondary amine, a carboxylic acid, and an acidic `2H-tetrazole`—forming a **net-anionic (-1) tri-ionic zwitterion** at physiological pH 7.4.
- **Clinical class comparator (`LY293558` / tezampanel / `NGX424`)**: Eli Lilly's closely related decahydroisoquinoline-3-carboxylic acid tetrazole AMPA/kainate antagonists are poorly absorbed orally due to polarity/ionization and require **parenteral (IV) administration** (or prodrug strategies) to achieve systemic/target exposure. Oral `%F` for `CHEMBL16303` is therefore likely very low, making unbound plasma `Cmax` sufficient to inhibit 15-PGDH unrealistic via standard oral dosing.

---

### 4. Chronic vs Pulse Regimen Safety (CNS/BBB, On-Target, hERG, DILI)

- **Off-target AMPA CNS toxicity**: With `1.3 µM` AMPA binding and `13.4 µM` functional cortical inhibition, pushing systemic doses to compensate for poor oral PK or high plasma protein/renal clearance risks AMPA-mediated CNS adverse events. In human trials of IV `LY293558` (tezampanel), dose-limiting effects included **hazy/blurred vision and sedation/somnolence**.
- **BBB penetration**: High `TPSA (104 Å²)` and net negative/zwitterionic charge restrict passive BBB permeability, though active transport or high-dose spillover remains a risk.
- **hERG / DILI**: No experimental safety/ADME data exist (`pubmed_pk_safety: []`, `clinical_trials_count: 0`). Zwitterionic/anionic chemotypes typically show lower hERG liability than basic lipophilic amines, but hepatotoxicity/DILI and renal elimination remain uncharacterized.
- **On-target 15-PGDH regimen**: Sustained systemic 15-PGDH blockade elevates PGE2 chronically (carrying proliferative/tumorigenic risk in gastrointestinal epithelia), favoring pulse dosing—which is difficult to titrate with a poorly oral, polar amino acid scaffold.

---

### 5. CAS & Commercial Vendor Access

- **Procurement block**: `pubchem_cas: []` and PubChem `Chemical Vendors` returns `404 NotFound` for `CID 44270821`, `CID 10314368`, and `CID 9905454`. Despite `"phase": "Catalog"`, no verified CAS number or commercial supplier was confirmed; acquiring pure stereoisomers for wet-lab validation would likely require **custom synthesis and chiral separation**.

---

### Recommended Action

1. **Do not allocate further GPU MD compute** to flat `CHEMBL16303`.
2. **If retained as a low-priority backup**, resolve exact bioactive stereochemistry (`CID 10314368` / `CID 9905454` vs other diastereomers from `10.1016/S0960-894X(97)00185-6`), verify vendor/custom-synthesis feasibility, and prioritize **15-PGDH enzymatic IC50 + AMPA counter-screen** before any further modeling.