<!-- task_key=sar_panel:ephx2_CHEMBL2107826 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — Vibegron (`CHEMBL2107826`) on Soluble Epoxide Hydrolase (`EPHX2`)

### 1. Structural & Pocket Context
- **Parent Candidate**: **Vibegron** (`CID 44472635`, `CAS 1190389-15-1`, MW `444.5`, XLogP `1.8`, HBD `3`, HBA `5`, launched selective β3-adrenergic agonist: `CHEMBL246` EC50 = `1.1–1.6 nM`; >100 μM vs. CYP2C9/2D6/3A4 and >30 μM vs. KCNH2/Cav1.2/Nav1.5).
- **EPHX2 Docking & MD Profile**: Consensus score **`-11.621 kcal/mol`** (`STABLE_EXPLICIT`) within the catalytic/tunnel pocket defined by **`ASP335_A`, `TYR383_A`, `SER412_A`, `TRP336_A`, `MET339_A`, `LEU408_A`, `MET419_A`, `PHE497_A`, `LEU499_A`, `TRP525_A`**.
- **Pharmacophore Mapping**: Vibegron presents (i) a central **anilide carboxamide** (`-NH-C(=O)-`) poised to mimic sEH amide/urea H-bonding to catalytic `ASP335_A`/`TYR383_A`, (ii) a chiral **2,5-disubstituted pyrrolidine + `(R)`-hydroxy(phenyl)methyl** core engaging `ASP335_A`/`SER412_A` while projecting the phenyl ring toward `TRP336_A`/`MET339_A`/`TRP525_A`, and (iii) a **`(6S)`-4-oxo-tetrahydropyrrolo[1,2-a]pyrimidine** headgroup occupying the `LEU408_A`/`MET419_A`/`PHE497_A`/`LEU499_A` hydrophobic lobe.

---

### 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

| Name | PubChem CID | CAS / Vendor | Structural Change (vs. Vibegron) | SAR Hypothesis (EPHX2 Pocket) |
| :--- | :--- | :--- | :--- | :--- |
| **3-Deaza-vibegron** (`CHEMBL3763934`) | `44472633` | `1190389-13-9` / PubChem Vendors, LookChem | Pyrimidinone `N1 → CH` (5-oxo-1,2,3,5-tetrahydroindolizine-3-carboxamide; all 4 stereocenters retained; MW `443.5`, XLogP `3.0`, HBA `4`) | Removes pyrimidinone N1 H-bond acceptor while raising XLogP (`+1.2`). Distinguishes whether lactam N1 accepts a polar H-bond from `SER412_A`/`TYR383_A` (potency loss) vs. hydrophobic desolvation gain against `LEU408_A`/`MET419_A`. |
| **(3R)-3-Deaza-vibegron** | `44472634` | `1190389-14-0` / PubChem Vendors | Matched C3 epimer (`3S → 3R`) of 5-oxo-tetrahydroindolizine lactam (MW `443.5`, XLogP `3.0`) | Inverts the anilide exit vector relative to the bicyclic lactam; tests chiral steric fit in `LEU408_A`/`MET419_A`/`PHE497_A` and optimal `C=O`/`NH` alignment to `ASP335_A`/`TYR383_A`. |
| **(6S)-3-Bromo-vibegron** | `172970337` | `3043790-55-9` / PubChem Vendors | `3-H → 3-Br` on the pyrrolo[1,2-a]pyrimidin-4-one ring (MW `523.4`, XLogP `2.7`) | Probes steric tolerance and halogen/hydrophobic packing against `LEU408_A`, `MET419_A`, `PHE497_A`, and `LEU499_A`, while inductively reducing C4-lactam carbonyl H-bond basicity. |
| **Vibegron C5-Diastereomer** | `129164493` | `2750646-49-0` / ChemicalBook, Altox, PubChem Vendors | Stereochemical perturbation at pyrrolidine C5 (`2S,5R → 2S,5R/S`; MW `444.5`, XLogP `1.8`) | Reorients the `(R)`-hydroxy(phenyl)methyl vector relative to the pyrrolidine `NH`; probes whether the benzylic `OH` and phenyl ring require strict cis/trans geometry to bridge `SER412_A`/`TYR383_A` and `TRP336_A`/`TRP525_A`. |
| **Vibegron Impurity 5** *(De-acylated aniline)* | `53319640` | `1295539-30-8` / Pharmaffiliates, Clearsynth, Simson Pharma, ChemicalBook | Truncation of `(6S)`-4-oxo-tetrahydropyrrolo[1,2-a]pyrimidine-6-carbonyl headgroup to free `4-NH2` (MW `282.4`, XLogP `2.5`) | Fragment-level test of pharmacophore necessity: loss of the anilide carbonyl eliminates the primary `TYR383_A`/`ASP335_A` H-bond mimic and `LEU408_A`/`MET419_A` occupancy, predicting steep potency drop. |
| **N-Boc-Vibegron** *(Negative Control)* | `57907434` | `1190393-25-9` / LookChem, ChemicalBook, PubChem Vendors | Caps pyrrolidine secondary amine `NH` as bulky neutral *tert*-butyl carbamate (`N-H → N-Boc`; MW `544.6`, XLogP `3.1`, HBD `2`) | **Negative Control**: Abolishes pyrrolidine `NH` H-bonding/electrostatic complementarity with `ASP335_A`/`SER412_A` and introduces a bulky *tert*-butyl steric clash inside the narrow `TRP336_A`/`MET339_A`/`LEU408_A`/`PHE497_A` tunnel. |

---

### 3. Testable Potency-Cliff Hypothesis
- **Primary Hypothesis (Dual Polar-Lock + Tunnel-Steric Cliff)**: Vibegron's `-11.621 kcal/mol` stability in EPHX2 depends on a **bipartite anchor**: (1) the central **anilide carboxamide + bicyclic lactam** (`CID 53319640` truncation tests its necessity) and (2) an **unencumbered pyrrolidine `NH`** cooperating with the adjacent `(R)`-benzylic alcohol to satisfy `ASP335_A`/`TYR383_A`/`SER412_A` without exceeding the narrow width of the `TRP336_A`/`MET339_A`/`PHE497_A` constriction.
- **Experimental Readout & Falsification Criteria** (human recombinant sEH hydrolase assay, e.g., PHOME/EET substrate IC50, plus DSF ΔTm):
  1. **Negative-Control Cliff**: **`N-Boc-Vibegron` (`CID 57907434`)** should exhibit a **≥30–100× potency loss** (or complete inactivity up to `10–30 μM`) relative to Vibegron (`CID 44472635`), confirming that blocking the pyrrolidine `NH` and expanding the central steric envelope clashes with the EPHX2 catalytic tunnel.
  2. **Headgroup Pharmacophore Test**: **`Vibegron Impurity 5` (`CID 53319640`)** should lose most/all potency (`>10–50×` shift), proving the bicyclic carboxamide is required rather than non-specific amine binding.
  3. **Stereochemical & HBA Tuning**: Comparing **`3-Deaza-vibegron` (`CID 44472633`)** vs. its **`(3R)` epimer (`CID 44472634`)** and **`3-Bromo-vibegron` (`CID 172970337`)** isolates whether pyrimidinone N1 H-bonding (`SER412_A`) or lactam vector/lipophilicity (`LEU408_A`/`MET419_A`/`LEU499_A`) governs affinity, providing immediate optimization direction for repurposing or de novo sEH lead expansion.