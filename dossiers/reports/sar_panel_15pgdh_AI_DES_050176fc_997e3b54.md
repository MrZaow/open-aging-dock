<!-- task_key=sar_panel:15pgdh_AI_DES_050176fc | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

## Tier 8 SAR Panel — `BIARYL-CPA` (`15pgdh_AI_DES_050176fc`)

- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)
- **Lead Design:** `BIARYL-CPA` (`AI_DES_050176fc`), consensus docking score **`-10.053 kcal/mol`**
- **Lead SMILES:** `Cc1cccc(-c2ccc(CC(=O)NC3(C(=O)O)CC3)cc2)c1` (`1-[[2-[4-(3-methylphenyl)phenyl]acetyl]amino]cyclopropane-1-carboxylic acid`, novel — not indexed in PubChem: `PUGREST.NotFound`)
- **Binding-Site Context:** `ALA140_A`, `ASN95_A`, `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `NAD302_A`

---

### 1. Commercially Purchasable Matched SAR Panel

All six compounds below were verified in PubChem with active `Chemical Vendors` annotations (and CAS numbers / catalog identifiers where indexed):

| Role | PubChem CID | CAS | IUPAC Name & Vendor Hints | Canonical SMILES | MW / XLogP / HBD / HBA | Structural Delta vs. `BIARYL-CPA` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Analog 1** *(Proline cyclic amide)* | `23503453` | — | `1-[2-(4-phenylphenyl)acetyl]pyrrolidine-2-carboxylic acid` (`AKOS026953166`) | `C1CC(N(C1)C(=O)CC2=CC=C(C=C2)C3=CC=CC=C3)C(=O)O` | 309.4 / 2.7 / 1 / 3 | Keeps exact `CH2C(=O)` linker & constrained cyclic α-acid; removes 3'-Me & amide N–H (tertiary amide) |
| **Analog 2** *(α-Me / 3-F biphenyl-Ala)* | `71950947` | — | `2-[2-(3-fluoro-4-phenylphenyl)propanoylamino]propanoic acid` | `CC(C1=CC(=C(C=C1)C2=CC=CC=C2)F)C(=O)NC(C)C(=O)O` | 315.3 / 3.9 / 2 / 4 | Retains 1-C spaced biaryl-acetamido acid; swaps 3'-Me/spiro-cPr for `3-F`, α-Me, and `Ala` α-Me |
| **Analog 3** *(Link-contracted Ala)* | `3153153` | `1396964-95-6` | `2-[(4-phenylbenzoyl)amino]propanoic acid` (`AKOS000300171`, `AKOS016050985`) | `CC(C(=O)O)NC(=O)C1=CC=C(C=C1)C2=CC=CC=C2` | 269.29 / 2.8 / 2 / 3 | Contracts `-CH2C(=O)-` to direct benzamide `-C(=O)-`; swaps spiro-cPr for `Ala` & removes 3'-Me |
| **Analog 4** *(Link-contracted Gly)* | `262943` | `75446-59-2` | `2-[(4-phenylbenzoyl)amino]acetic acid` (`EN300-03948`, `MFCD00045900`, `AKOS000116727`) | `C1=CC=C(C=C1)C2=CC=C(C=C2)C(=O)NCC(=O)O` | 255.27 / 2.9 / 2 / 3 | Matched des-methyl (`Gly`) pair to CID `3153153`; removes α-branching completely |
| **Analog 5** *(Exact 3'-Me biaryl core)* | `1394176` | `296777-83-8` | `2-[4-(3-methylphenyl)phenyl]acetic acid` (`MFCD05980203`, `AKOS002678449`) | `CC1=CC(=CC=C1)C2=CC=C(C=C2)CC(=O)O` | 226.27 / 3.6 / 1 / 2 | Exact 3'-Me biphenylacetyl core of `BIARYL-CPA` without CPA headgroup (also direct synthetic precursor) |
| **Negative Control** *(Des-carboxy cPr amide)* | `4806981` | `850345-23-2` | `N-cyclopropyl-2-(4-phenylphenyl)acetamide` (`AKOS000968749`) | `C1CC1NC(=O)CC2=CC=C(C=C2)C3=CC=CC=C3` | 251.32 / 3.3 / 1 / 1 | **Deletes C1 `-C(=O)OH`** while keeping `biphenyl-CH2C(=O)NH-cyclopropyl` pharmacophore |

*(Optional secondary ester-blocked control for cell-free biochemical buffer assays without esterase activity: `methyl 2-[[2-(4-phenylphenyl)acetyl]amino]acetate`, PubChem CID `27682242`, `AKOS008597605`, SMILES `COC(=O)CNC(=O)CC1=CC=C(C=C1)C2=CC=CC=C2`, MW `283.32`.)*

---

### 2. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Expected Potency Cliff (`BIARYL-CPA` vs. Negative Control CID `4806981`):**
   - In the 15-PGDH active site, `GLN148_A`, `ASN95_A`, and the `NAD302_A` nicotinamide/ribose cofactor define the polar catalytic face, while `LEU139_A`, `ALA140_A`, `MET143_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, and `ILE194_A` form the adjacent hydrophobic substrate channel.
   - **Hypothesis:** `BIARYL-CPA` (`-10.053 kcal/mol`) anchors its 1-aminocyclopropane-1-carboxylate (`-C(=O)O⁻` / `-COOH`) and amide carbonyl onto `GLN148_A` / `ASN95_A` / `NAD302_A` while projecting the 3'-methylbiphenyl tail into the `LEU139_A`–`ILE194_A` hydrophobic tunnel. Deleting the carboxylic acid in **CID `4806981`** removes this bidentate/ionic polar anchor while preserving the amide and cyclopropyl ring, predicting a **sharp potency cliff (>10–50× IC50 loss / complete loss of inhibition up to 50–100 µM)** in a 15-PGDH enzymatic assay.
2. **Pre-Organization & Amide H-Bond Contribution (CID `23503453`, `3153153`, `262943`):**
   - **CID `23503453`** tests whether the secondary amide `N–H` (`BIARYL-CPA`: HBD=2) is required to bridge `GLY184_A` / `NAD302_A` or whether a constrained tertiary proline amide (HBD=1, identical MW `309.4`) retains potency. A >5-fold drop for `23503453` implicates the amide `N–H` donor or pyrrolidine steric clash against `ALA140_A`/`ILE190_A`.
   - **CID `3153153` vs. CID `262943`** quantifies the **α-branching / Thorp–Ingold pre-organization** term when the flexible `-CH2C(=O)-` spacer is contracted to a rigid benzamide: if `3153153` (α-Me) outperforms `262943` (des-Me Gly), conformational restriction at Cα is required to orient the carboxylate toward `GLN148_A`/`ASN95_A`.
3. **Linker Geometry & Tail Hydrophobicity (CID `71950947` & CID `1394176`):**
   - **CID `71950947`** retains the 1-carbon methylene-type spacer and tests whether α-branching + `3-F` substitution on the proximal phenyl ring is tolerated in the `MET143_A`/`LEU191_A`/`ILE194_A` subpocket.
   - **CID `1394176`** isolates the basal affinity of the `3'-methylbiphenyl-4-acetic acid` fragment (`-10.053 kcal/mol` parent vs. truncated acid); weak or absent inhibition confirms that the extended CPA amide–acid spacer is essential to span from the hydrophobic tunnel to the `GLN148_A`/`ASN95_A`/`NAD302_A` catalytic face—and provides the immediate carboxylic acid building block to couple with 1-aminocyclopropane-1-carboxylic acid esters for direct `BIARYL-CPA` resynthesis.

### 3. Recommended Assay Gate
Run a 10-point dose-response biochemical 15-PGDH NAD+-coupled fluorescence/absorbance inhibition assay (e.g., 100 µM top concentration, 1% DMSO) across all 6 commercial compounds:
- **Pass / Advance `BIARYL-CPA` resynthesis:** If acid analogs **CID `71950947` / `3153153` / `23503453`** show measurable inhibition while des-carboxy control **CID `4806981`** is inactive (≥10× potency cliff), advance **CID `1394176`** to 1-step amide coupling with 1-aminocyclopropane-1-carboxylate to confirm `BIARYL-CPA` directly.