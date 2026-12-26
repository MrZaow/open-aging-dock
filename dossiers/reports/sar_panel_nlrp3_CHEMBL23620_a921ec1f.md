<!-- task_key=sar_panel:nlrp3_CHEMBL23620 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## SAR Panel Report: `nlrp3_CHEMBL23620` (NLRP3 NACHT Allosteric Pocket)

### 1. Parent Hit Profile & Pharmacophore Decomposition
- **Candidate**: `CHEMBL23620` (PubChem **CID `11090400`**; parent literature series `CHEMBL1135887` / PMID `11881995`)
- **SMILES**: `O=C(c1ccc2c(c1)c1c3c(cc4c1n2C(=O)CC4)CNCC3)N1CCOCC1`
- **Physicochemical Profile**: MW `389.4`, XLogP `1.7`, HBD `1`, HBA `4`, Rotatable Bonds `1`
- **In Silico Docking / MD**: Consensus `-9.915 kcal/mol` (`STABLE_BINDER`)
- **NLRP3 NACHT Pocket Contacts**: `ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLN624_A, GLU629_A, ILE411_A, ILE574_A, LEU628_A, MET661_A`

`CHEMBL23620` is a highly rigid (`1` rotatable bond) pentacyclic carbazolone integrating three distinct binding vectors within the NLRP3 NACHT cleft:
1. **Planar Carbazole Hydrophobic Core**: Packs against the aliphatic side chains of `ILE411_A`, `ILE574_A`, `LEU628_A`, and `MET661_A`.
2. **Basic Secondary Amine (`-CNCC-`, HBD = 1)**: Protonated at physiological pH to form a directional salt bridge / H-bond with acidic `GLU629_A` / `ASP662_A` and polar `GLN624_A`.
3. **Dual Carbonyl / Morpholine-Amide Acceptors (HBA = 4)**: The fused pyrrolo-carbazolone lactam `C=O` and the eastern `4-(morpholine-4-carbonyl)` amide/ether oxygens engage the Walker A P-loop backbone NHs (`ALA227_A`, `ALA228_A`) and/or `ARG578_A`.

Because `CHEMBL23620` itself has no listed commercial vendors in PubChem, the SAR panel below uses **5 vendor-verified commercially purchasable close analogs** (all confirmed in PubChem Chemical Vendors with CAS numbers) plus **1 vendor-verified matched negative control** to deconvolute each pharmacophoric module.

---

### 2. Verified Commercial SAR Panel (Matched Analogs & Negative Control)

| Role | Compound / Name | PubChem CID | CAS | MW | XLogP | HBD / HBA | Verified SMILES | Structural Relationship & SAR Probe |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Parent** | `CHEMBL23620` | `11090400` | — *(Catalog/Lit)* | `389.4` | `1.7` | `1 / 4` | `O=C(c1ccc2c(c1)c1c3c(cc4c1n2C(=O)CC4)CNCC3)N1CCOCC1` | Rigid pentacyclic lactam + `-CNCC-` + morpholine-4-carbonyl reference |
| **Analog 1** | `CHEMBL23766` | `10870057` | `754970-83-7` | `292.3` | `2.2` | `2 / 3` | `C1CC(=O)N2C3=C(C4=C(CNCC4)C=C31)C5=C2C(=CC=C5)O` | **Exact pentacyclic lactam + `-CNCC-` match**; deletes eastern morpholine-4-carbonyl (`-> C7-OH`) |
| **Analog 2** | `6-(Morpholin-4-ylcarbonyl)-2,3,4,9-tetrahydro-1H-carbazole` | `17443728` | `931666-01-2` | `284.35` | `2.4` | `1 / 2` | `C1CCC2=C(C1)C3=C(N2)C=CC(=C3)C(=O)N4CCOCC4` | **Exact eastern morpholine-4-carbonyl + carbazole match**; deletes lactam & basic `-CNCC-` |
| **Analog 3** | `CEP-6800` | `9948440` | `609848-02-4` | `305.3` | `1.9` | `3 / 3` | `C1CC2=C(C1)C3=C(C4=C(N3)C=CC(=C4)CN)C5=C2C(=O)NC5=O` | **Rigid pentacyclic carbazole-imide** + benzylic `-CH2NH2` (`XLogP 1.9` match); deletes morpholine |
| **Analog 4** | `Rucaparib` | `9931954` | `283173-50-2` | `323.4` | `2.5` | `3 / 3` | `CNCC1=CC=C(C=C1)C2=C3CCNC(=O)C4=C3C(=CC(=C4)F)N2` | **Tricyclic azepino-indol-1-one lactam** + protonatable benzylic `-CH2NHMe`; ring-opened aryl |
| **Analog 5** | `CBL0137` | `44519124` | `1197996-80-7` | `336.4` | `3.0` | `1 / 3` | `CC(C)NCCN1C2=C(C=C(C=C2)C(=O)C)C3=C1C=CC(=C3)C(=O)C` | **De-annulated planar carbazole** + dual acetyl `C=O` + flexible secondary alkylamine tail |
| **Neg. Control** | `9H-Indolo[3,2,1-de]phenanthridin-9-one` | `14356807` | `25882-13-7` | `269.3` | `4.6` | `0 / 1` | `C1=CC=C2C(=C1)C3=C4C(=CC=C3)C5=CC=CC=C5N4C2=O` | **Polar-contact knockout**: keeps fused N-acyl carbazolone core, deletes basic amine (`HBD=0`) & morpholine-amide |

---

### 3. Testable SAR & Potency-Cliff Hypotheses

1. **Electrostatic & Acceptor Knockout Cliff (`CID 14356807` vs. `CHEMBL23620`)**
   - *Hypothesis*: Retaining the fused N-acyl carbazolone aromatic core (`ILE411_A/ILE574_A/LEU628_A/MET661_A`) while simultaneously ablating both the protonatable secondary amine (`HBD: 1 -> 0`) and the morpholine-4-carbonyl (`HBA: 4 -> 1`) eliminates the salt bridge/H-bond to `GLU629_A`/`ASP662_A`/`GLN624_A` and reduces P-loop/cationic engagement (`ALA227_A`/`ALA228_A`/`ARG578_A`).
   - *Prediction*: **`CID 14356807`** will exhibit a **>30-fold potency cliff** (ΔΔG > `+2.0 kcal/mol`, loss of signal in NLRP3 NACHT ATPase / thermal-shift DSF / IL-1β release) without reactive-cysteine PAINS interference.

2. **Morpholine-4-Carbonyl vs. Pentacyclic Lactam–Amine Dissection (`CID 10870057` vs. `CID 17443728`)**
   - *Hypothesis*: Comparing **`CID 10870057`** (pentacyclic lactam + `-CNCC-` intact, morpholine-amide replaced by `C7-OH`) against **`CID 17443728`** (morpholine-4-carbonyl + tetrahydrocarbazole intact, lactam and `-CNCC-` deleted) directly partitions binding free energy between the two polar poles of the pocket.
   - *Prediction*: If **`CID 10870057`** retains measurable potency while **`CID 17443728`** drops ≥10-fold, the **`GLU629_A`/`ASP662_A` salt bridge + `ALA227_A`/`ALA228_A` lactam H-bond** is the primary anchor and the morpholine-4-carbonyl acts as a secondary `ARG578_A`/`GLN624_A` affinity/PK modulator; if both lose ≥10-fold activity, cooperative three-point binding is required.

3. **Conformational Pre-Organization & Amine Vector Geometry (`CID 9948440` & `CID 9931954` vs. `CID 44519124`)**
   - *Hypothesis*: Constrained pentacyclic/tricyclic scaffolds (`CID 9948440` with rigid imide + `-CH2NH2`; `CID 9931954` with rigid indole-lactam + `-CH2NHMe`) pay a lower entropic penalty upon binding the `ILE411_A/ILE574_A/LEU628_A/MET661_A` hydrophobic cleft than the flexible N-alkylamine carbazole **`CID 44519124`**.
   - *Prediction*: **`CID 9948440`** (`XLogP 1.9`) and **`CID 9931954`** (`XLogP 2.5`) will show superior ligand efficiency (`LE`) compared to **`CID 44519124`** (`XLogP 3.0`), and **`E629A` / `D662A`** NLRP3 mutagenesis will selectively abolish activity of amine-bearing analogs (`10870057`, `9948440`, `9931954`) while sparing any residual hydrophobic baseline of `17443728`.