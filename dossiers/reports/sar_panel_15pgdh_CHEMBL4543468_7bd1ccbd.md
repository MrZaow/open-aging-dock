<!-- task_key=sar_panel:15pgdh_CHEMBL4543468 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: CHEMBL4543468 vs 15-PGDH (`15pgdh`)

## 1. Parent Anchor Summary
- **Candidate ID:** `15pgdh_CHEMBL4543468` (`CHEMBL4543468`, PubChem CID `155510636`)
- **Chemotype:** *N*-[2-(2-chlorophenyl)ethyl]-2-phenyl-1,3-thiazole-4-carboxamide
- **Canonical SMILES:** `C1=CC=C(C=C1)C2=NC(=CS2)C(=O)NCCC3=CC=CC=C3Cl`
- **Docking / MD:** Consensus `-10.035 kcal/mol` (`STABLE_BINDER`)
- **Binding-Site Contact Residues:** `ASN95_A`, `GLN148_A`, `GLY184_A`, `PHE185_A`, `LEU139_A`, `MET143_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `NAD302_A`
- **Physicochemical Baseline:** MW `342.8`, XLogP `4.8`, TPSA `70.2 Å²`, HBD `1`, HBA `3`, RotB `5`
- **Catalog / CAS Note:** PubChem synonym records for the parent and selected screening analogs do not carry registered CAS numbers; commercial purchasability was verified directly via PubChem `Chemical Vendors` (`Vendors=True`) with Enamine/AKos catalog identifiers below.

---

## 2. Matched Commercially Purchasable SAR Panel (5 Close Analogs + 1 Negative Control)

| Role | Label | PubChem CID | Vendor Catalog IDs (PubChem Synonyms) | SMILES | MW | XLogP | HBD / HBA | TPSA (Å²) | RotB | Structural Delta vs Parent & SAR Probe |
| :--- | :--- | :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **Parent** | `CHEMBL4543468` | `155510636` | `CHEMBL4543468` | `C1=CC=C(C=C1)C2=NC(=CS2)C(=O)NCCC3=CC=CC=C3Cl` | 342.8 | 4.8 | 1 / 3 | 70.2 | 5 | Reference *ortho*-Cl phenethyl 2-phenylthiazole-4-carboxamide |
| **Analog 1** | `des-Cl` | `17506645` | `Z90709391`, `AKOS027537479` | `C1=CC=C(C=C1)CCNC(=O)C2=CSC(=N2)C3=CC=CC=C3` | 308.4 | 4.2 | 1 / 3 | 70.2 | 5 | `-Cl → -H` on phenethyl ring; quantifies hydrophobic/steric contribution of *ortho*-Cl |
| **Analog 2** | `2-F` | `9490565` | `Z91101911`, `AKOS027537541` | `C1=CC=C(C=C1)C2=NC(=CS2)C(=O)NCCC3=CC=CC=C3F` | 326.4 | 4.3 | 1 / 4 | 70.2 | 5 | `-Cl → -F` at *ortho* position; tests smaller halogen size & removal of Cl lipophilicity/σ-hole |
| **Analog 3** | `2-Me` | `17510112` | `Z90931663`, `AKOS034687087` | `CC1=CC=CC=C1CCNC(=O)C2=CSC(=N2)C3=CC=CC=C3` | 322.4 | 4.5 | 1 / 3 | 70.2 | 5 | `-Cl → -CH3` bioisostere; isolates van der Waals / hydrophobic fill from halogen electronics |
| **Analog 4** | `2-OMe` | `17525878` | `Z90978250`, `AKOS008046622` | `COC1=CC=CC=C1CCNC(=O)C2=CSC(=N2)C3=CC=CC=C3` | 338.4 | 4.2 | 1 / 4 | 79.5 | 6 | `-Cl → -OCH3` at *ortho* position; probes steric ceiling and polar HBA tolerance near `ILE190_A`/`MET143_A` |
| **Analog 5** | `N-benzyl` (`des-CH2`) | `17502928` | `Z90708773`, `AKOS027536986`, `SR-01000651047` | `C1=CC=C(C=C1)CNC(=O)C2=CSC(=N2)C3=CC=CC=C3` | 294.4 | 3.7 | 1 / 3 | 70.2 | 4 | Ethyl → methyl linker contraction (`-CH2-` deletion); maps distance between polar anchor and aryl subpocket |
| **Negative Control** | `N-Me-2-Cl-benzyl` | `24515173` | `AKOS001189002` | `CN(CC1=CC=CC=C1Cl)C(=O)C2=CSC(=N2)C3=CC=CC=C3` | 342.8 | 4.5 | **0** / 3 | 61.4 | 4 | **Isobaric tertiary amide** (`-NH-CH2-CH2- → -N(CH3)-CH2-`); ablates amide HBD (`1 → 0`) & clashes at amide plane |

---

## 3. Testable SAR & Potency-Cliff Hypothesis

1. **Primary Polar Anchor & Negative-Control Cliff (`CID 24515173`):**
   - `CHEMBL4543468` relies on a single hydrogen-bond donor (`HBD = 1`, the secondary carboxamide `-C(=O)NH-`) adjacent to the thiazole `N3` acceptor to anchor against the polar catalytic/cofactor face (`ASN95_A`, `GLN148_A`, `NAD302_A`).
   - **Prediction:** Converting the secondary amide to the isobaric *N*-methyl tertiary amide `CID 24515173` (`HBD = 0`, MW unchanged at `342.8`) eliminates the essential amide NH H-bond donor, forces an *s-cis/s-trans* amide rotamer twist, and introduces steric repulsion against the `GLY184_A`–`PHE185_A` wall while contracting the phenethyl spacer. This should produce a **≥10–30-fold potency cliff** (loss of measurable 15-PGDH inhibition in enzymatic NAD⁺ reduction / PGE₂ substrate turnover assay).

2. **Hydrophobic *Ortho*-Pocket Packing (`CID 17506645` vs `CID 9490565`, `CID 17510112`, `CID 17525878`):**
   - The 2-chlorophenethyl ring seats inside the nonpolar channel lined by `LEU139_A`, `MET143_A`, `PHE185_A`, `ILE190_A`, `ILE194_A`, and `ILE210_A`.
   - **Prediction:**
     - **Lipophilic volume match (`2-Me`, CID `17510112`):** Retaining nearly identical *ortho* steric volume and hydrophobicity (`XLogP 4.5` vs `4.8`) should largely **preserve potency** (within ~2–3× of parent) if the `-Cl` contribution is predominantly hydrophobic/steric rather than halogen-bonding.
     - **Des-chloro (`CID 17506645`) & *ortho*-F (`CID 9490565`):** Removing the *ortho* steric bulk (`XLogP 4.2–4.3`) is predicted to cause a **moderate potency drop (~3–10×)** due to underfilling the `ILE190_A`/`ILE194_A` subpocket and loss of rotational bias around the phenethyl Cα–Cβ bond.
     - **Polar/bulky *ortho*-OMe (`CID 17525878`):** Introducing an `-OCH3` group (`+9.3 Å²` TPSA, `RotB = 6`) inside a strictly aliphatic pocket (`ILE190_A`, `ILE194_A`, `ILE210_A`, `MET143_A`) incurs a desolvation penalty and steric clash, predicting a **sharp drop in potency (>10×)** unless the methoxy oxygen can flip toward `ASN95_A`/`GLN148_A`.

3. **Linker-Length Sensitivity (`N-benzyl`, CID `17502928`):**
   - Truncating the phenethyl spacer to benzyl (`RotB 5 → 4`, `XLogP 3.7`) pulls the terminal phenyl ring ~1.5 Å back toward the amide anchor (`ASN95_A`/`GLN148_A`), decoupling optimal polar anchoring from deep `ILE190_A`/`ILE210_A` engagement and predicting a **≥5–15-fold potency loss** relative to `CID 17506645` (`des-Cl` phenethyl).

## 4. Recommended Assay Decision Tree
- **Stage 1 (Single-Concentration & IC₅₀ Screen vs `15-PGDH`):** Run parent (`CID 155510636`) + all 6 compounds (`CIDs 17506645, 9490565, 17510112, 17525878, 17502928, 24515173`) in parallel 15-PGDH biochemical IC₅₀ assays alongside a literature positive control (e.g., SW033291).
- **Go/No-Go Criterion:** Confirm `CID 155510636` activity with `CID 24515173` showing flat/inactive signal (validating specific amide-NH engagement) and `2-Me` (`17510112`) tracking `2-Cl` (`155510636`) > `2-F` (`9490565`) / `des-Cl` (`17506645`) > `N-benzyl` (`17502928`) / `2-OMe` (`17525878`), establishing a clean, tractable SAR series for `2-phenyl` ring polarity/XLogP optimization (`4.8 → ~3.5`).