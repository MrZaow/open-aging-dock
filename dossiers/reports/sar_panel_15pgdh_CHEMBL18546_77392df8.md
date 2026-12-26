<!-- task_key=sar_panel:15pgdh_CHEMBL18546 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: `15pgdh_CHEMBL18546` (15-PGDH)

## 1. Lead Reference Summary
- **Candidate ID:** `15pgdh_CHEMBL18546` (`CHEMBL18546` / PubChem CID `13163170`, 2-keto-N-phenyl-1H-quinoline-3-carboxamide)
- **Target:** 15-Hydroxyprostaglandin dehydrogenase `[NAD(+)]` (`15pgdh`)
- **Docking & MD:** Consensus score `-9.872 kcal/mol`; MD verdict `STABLE_BINDER`
- **Key Pocket Environment:** Polar/cofactor interface (`ASN95_A`, `GLN148_A`, `GLY184_A`, `NAD302_A`) and flanking hydrophobic subpocket (`LEU139_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`)
- **Pre-fetched Experimental Context:** `CHEMBL18546` has 2 ChEMBL cellular records (`CHEMBL613979` HUVEC IC50 = `22,260.0 nM`, `pChEMBL = 4.65`; `CHEMBL390` PC-3 IC50 > `100,000.0 nM`), `0` clinical trials, and `0` PubMed novelty/PK-safety records.

---

## 2. Matched Commercial SAR Panel (5 Close Analogs + 1 Negative Control)

All compounds below were verified via PubChem PUG-REST / PUG-View with catalog identifiers (`AKOS`, `Chemical Vendors` records) and/or CAS registry numbers.

| Role | Name / Structural Modification | PubChem CID | CAS / Catalog Ref | MW | XLogP | HBD / HBA | TPSA | Canonical / PubChem SMILES |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Lead** | `CHEMBL18546` (2-oxo-N-phenyl-1,2-dihydroquinoline-3-carboxamide) | `13163170` | `CHEMBL18546` | 264.28 | 2.4 | 2 / 2 | 58.2 | `C1=CC=C(C=C1)NC(=O)C2=CC3=CC=CC=C3NC2=O` |
| **Analog 1** | **4'-Fluoro** (`p-F` on N-phenyl ring) | `16590042` | `AKOS002563748` | 282.27 | 2.5 | 2 / 3 | 58.2 | `C1=CC=C2C(=C1)C=C(C(=O)N2)C(=O)NC3=CC=C(C=C3)F` |
| **Analog 2** | **4'-Chloro** (`p-Cl` on N-phenyl ring) | `45863542` | `AKOS033892586` | 298.72 | 3.0 | 2 / 2 | 58.2 | `C1=CC=C2C(=C1)C=C(C(=O)N2)C(=O)NC3=CC=C(C=C3)Cl` |
| **Analog 3** | **4'-Methoxy** (`p-OMe` on N-phenyl ring) | `12324966` | CAS `62033-70-9` / `AKOS002564097` | 294.30 | 2.3 | 2 / 3 | 67.4 | `COC1=CC=C(C=C1)NC(=O)C2=CC3=CC=CC=C3NC2=O` |
| **Analog 4** | **N-Benzyl** (`-CH2-` spacer breaking anilide conjugation) | `16589975` | `AKOS002563757` / `CHEMBL2208239` | 278.30 | 2.9 | 2 / 2 | 58.2 | `C1=CC=C(C=C1)CNC(=O)C2=CC3=CC=CC=C3NC2=O` |
| **Analog 5** | **4-Hydroxy** quinolone core (`4-OH` on C4) | `54685832` | CAS `16798-54-2` | 280.28 | 2.3 | 3 / 3 | 78.4 | `C1=CC=C(C=C1)NC(=O)C2=C(C3=CC=CC=C3NC2=O)O` |
| **Neg. Control** | **N1-Methyl** quinolone (`N1-Me` blocks N1-H donor & tautomerism) | `850940` | CAS `667897-40-7` | 278.30 | 2.6 | 1 / 2 | 49.4 | `CN1C2=CC=CC=C2C=C(C1=O)C(=O)NC3=CC=CC=C3` |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

### Structural Binding Model
`CHEMBL18546` adopts a near-planar, internally H-bonded 2-oxo-1,2-dihydroquinoline-3-carboxanilide conformation (capable of lactam–lactim tautomerism, `2-oxo-1H` ↔ `2-OH` quinoline):
1. **Polar Anchor (`ASN95_A`, `GLN148_A`, `GLY184_A`, `NAD302_A`):** The quinolone `N1-H` / `C2=O` lactam motif and C3-carboxamide carbonyl anchor the core via directed H-bonding and π-stacking against the nicotinamide cofactor (`NAD302_A`) and polar pocket floor.
2. **Hydrophobic Subpocket (`LEU139_A`, `MET143_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`, `MET213_A`):** The N-phenyl ring projects into this methionine/leucine/isoleucine-rich cleft.

### Predicted SAR & Potency Cliffs
1. **Sharp Negative Potency Cliff (`CID 850940`, N1-Me Negative Control):**
   - *Hypothesis:* N1-methylation ablates the quinolone `N1-H` donor (`HBD` 2 → 1), locks out the `2-hydroxyquinoline` tautomer, and introduces steric bulk directly at the `ASN95_A` / `GLN148_A` / `NAD302_A` interface. We predict a **>10-fold potency drop** (loss of 15-PGDH inhibition / ΔΔG_bind ≥ +2.0 kcal/mol) relative to `CHEMBL18546`, validating that N1-H polar engagement is essential rather than nonspecific lipophilic binding.
2. **Coplanarity & Conjugation Cliff (`CID 16589975`, N-Benzyl):**
   - *Hypothesis:* Inserting a methylene spacer breaks resonance conjugation between the amide and phenyl ring and increases conformational entropy (`+1` rotatable bond), allowing out-of-plane torsion in the `LEU139_A/ILE190_A/MET213_A` cleft. If planar π-stacking is required, `CID 16589975` will lose ≥5-fold potency; if the pocket prefers a bent vector, activity will be maintained or slightly improved.
3. **Hydrophobic Subpocket Fill (`CID 16590042` p-F vs `CID 45863542` p-Cl vs `CID 12324966` p-OMe):**
   - *Hypothesis:* `p-F` (`16590042`) and `p-Cl` (`45863542`, `XLogP 3.0`) probe lipophilic complementarity and steric depth near `MET143_A`/`ILE194_A`/`MET213_A`, whereas `p-OMe` (`12324966`, `XLogP 2.3`, `TPSA 67.4`) tests steric and desolvation penalties at the 4'-position. A gain for `p-F`/`p-Cl` paired with loss for `p-OMe` confirms a tightly enclosed hydrophobic wall at the para vector.
4. **Core H-Bond Reinforcement (`CID 54685832`, 4-OH Quinolone):**
   - *Hypothesis:* Adding `4-OH` (`HBD 3`, `TPSA 78.4`) establishes an intramolecular 6-membered H-bond to the 3-carboxamide oxygen, rigidifying the planar pharmacophore and providing an extra polar contact toward `GLY184_A`/`NAD302_A`, testing whether enhanced core polarity improves biochemical 15-PGDH potency without compromising cell permeability.

### Recommended Assay Readout
Profile all 7 compounds (lead + 5 close analogs + `CID 850940`) in a single concentration-response 15-PGDH enzymatic NAD+-reduction assay (e.g., 8-point IC50 from 50 µM) alongside thermal shift (DSF ΔTm) in the presence of NAD+ to confirm direct target engagement and the predicted N1-Me potency cliff.