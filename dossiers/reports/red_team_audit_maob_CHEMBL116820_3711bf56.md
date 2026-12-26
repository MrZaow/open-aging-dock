<!-- task_key=red_team_audit:maob_CHEMBL116820 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `CHEMBL116820` (`CID 10595449`) for MAO-B

### 1. Verdict & Executive Challenge
**Verdict:** `NEEDS_COUNTER_SCREEN`

`CHEMBL116820` (*N*-[4-(2,3-dihydro-4*H*-1,4-benzoxazine-4-carbonyl)phenyl]-2-methylbenzamide; InChIKey `OLQZWHBUNRDXBR-UHFFFAOYSA-N`) should **not** advance to heavy GPU MD or be treated as a validated `"top MAO-B lead"` (`PROMISING_NOVEL`) until experimental MAO-B potency and critical counter-screens are resolved. While literature novelty for MAO-B is confirmed, the molecule carries a classic non-peptide **vaptan** (*o*-methylbenzamide–*p*-aminobenzoyl–azaheterocycle) pharmacophore, lacks verified off-the-shelf vendor/CAS access despite being tagged `phase: "Catalog"`, and has zero experimental MAO-B or human selectivity data.

---

### 2. Identity, CAS & Vendor Access Check
- **Verified Identifiers (PubChem & UniChem):**
  - **PubChem CID:** `10595449`
  - **ChEMBL ID:** `CHEMBL116820` (`src_id: 1` in UniChem)
  - **BindingDB ID:** `BDBM50052923` (`src_id: 31` in UniChem)
  - **InChIKey:** `OLQZWHBUNRDXBR-UHFFFAOYSA-N`
  - **SMILES:** `Cc1ccccc1C(=O)Nc1ccc(C(=O)N2CCOc3ccccc32)cc1`
- **Catalog / CAS Gap:** PubChem PUG-View returned **no CAS Registry Number** and **no `Chemical Vendors` section** for `CID 10595449`, and UniChem lists only ChEMBL, PubChem, and BindingDB (no ZINC, eMolecules, or Enamine catalog links). This contradicts `phase: "Catalog"` and indicates the compound is likely a legacy literature/SAR entry requiring custom synthesis or reseller verification before wet-lab sourcing.
- **Database Verification Caveat:** ChEMBL REST queries timed out / returned HTTP 500 and PubChem `assaysummary` returned HTTP 429 during audit checks; therefore, the exact primary assay entry underlying the claimed `weak rat V2 (4.1 uM)` activity could not be directly inspected from ChEMBL.

---

### 3. PubMed Novelty vs. Target Validation Risk
- **PubMed Searches (NCBI E-utilities):**
  - `"OLQZWHBUNRDXBR"`, `"CHEMBL116820"`, `"BDBM50052923"`: **0 hits** each.
  - `vaptan AND "MAO-B"` and `tolvaptan AND "monoamine oxidase"`: **0 hits**.
  - `benzoxazine AND "MAO-B"`: **4 hits** (`PMID 32924264`, `32757167`, `28377303`, `20401651`), covering 1,3-benzodioxine chalcones, WIN55,212-2, methylene blue analogues, and cannabinoids—none involving `2,3-dihydro-1,4-benzoxazine` bis-amides.
- **Red-Team Challenge:** Zero PubMed hits confirms novelty, **not** activity. A consensus docking score of `-12.178 kcal/mol` in the `TYR398/TYR435/CYS172` aromatic cage (`md_verdict: null`) is purely computational. MAO-B's bipartite hydrophobic cavity frequently rewards rigid, elongated tri-aryl bis-amides with favorable shape/hydrophobic packing (`-11` to `-12 kcal/mol`) that show weak (>10 µM) or no biochemical inhibition *in vitro*.

---

### 4. Oral %F, Unbound Plasma/Brain Cmax vs. IC50 Realism & BBB
- **Verified PubChem Properties (`CID 10595449`):** `MW = 372.4 Da`, `XLogP = 3.9`, `TPSA = 58.6 Å²`, `HBD = 1`, `HBA = 3`, `Rotatable Bonds = 3`.
- **BBB & Exposure Realism:**
  - `TPSA 58.6 Å²` and `HBD = 1` are permissive for passive BBB permeation.
  - However, high lipophilicity (`XLogP 3.9`) combined with a rigid, planar tri-aryl bis-amide (`RotBonds = 3`) poses **poor aqueous solubility** (crystal-packing / dissolution-limited oral `%F` risk) and **high plasma protein / brain tissue binding** (expected `fu,p` ~0.01–0.05).
  - Under realistic oral dosing, unbound plasma/brain concentrations (`Cu,max`, `Cu,brain`) will likely sit in the **tens of nanomolar** range. Unless biochemical MAO-B `IC50` is **< 100–200 nM**, free brain exposure will be insufficient for meaningful (>70–80%) MAO-B occupancy.
  - **Metabolic Liability:** The *o*-methylbenzamide methyl group is prone to CYP benzylic hydroxylation, and the internal anilide (`-NH-C(=O)-`) risks amidase/CYP cleavage to a free aromatic amine (`4-(2,3-dihydro-1,4-benzoxazine-4-carbonyl)aniline`).

---

### 5. Chronic vs. Pulse Regimen Safety (DILI, hERG, Off-Target Pharmacology)
- **Vaptan Off-Target Risk (Human V2 / V1a):** Even if rat V2 potency is weak (`4.1 uM`), non-peptide vaptans frequently show **10- to 100-fold rat-to-human receptor potency shifts**. Sub-micromolar human V2 antagonism during chronic dosing causes aquaresis, polyuria, hypernatremia, and osmotic stress; V1a antagonism perturbs vascular tone.
- **DILI Risk:** The *2-methylbenzamide–aminobenzoyl* core mirrors **tolvaptan** (which carries an FDA boxed warning for idiosyncratic hepatotoxicity/DILI), compounded by anilide cleavage risk releasing a primary aniline alert. Chronic dosing amplifies DILI exposure risk compared to pulse regimens, though MAO-B modulation typically requires sustained coverage.
- **hERG & MAO-A/B Selectivity:** Neutral charge (0 basic amines) reduces classic hERG blockade risk, though `XLogP 3.9` still warrants hERG check. Reversible MAO-B inhibition avoids irreversible tyramine "cheese effect" **only if** selectivity over MAO-A is >100-fold.

---

### 6. Required Gating Actions Before GPU MD / Advancement
1. **Verify synthesis/sourcing** (confirm CAS/vendor stock or custom synthesis cost; `Catalog` status is unverified).
2. **Biochemical MAO-B & MAO-A counter-screen:** Measure human MAO-B `IC50`, reversibility, and human **MAO-A** selectivity (>100-fold required).
3. **Human Vasopressin counter-screen:** Profile human **V2** and **V1a** antagonism (`IC50/Ki`) to rule out species-divergent vaptan pharmacology.
4. **ADME/Safety triage:** Kinetic solubility, plasma protein binding (`fu,p`), hepatocyte stability (anilide cleavage / GSH trapping for DILI), and hERG at 10 µM.