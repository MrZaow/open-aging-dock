<!-- task_key=sar_panel:nnmt_BROAD_04483 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: Triflusal (`BROAD_04483`) on NNMT

## 1. Parent Anchor & Pocket Context
- **Target**: Nicotinamide N-methyltransferase (NNMT; `nnmt`)
- **Candidate**: Triflusal (`BROAD_04483`), Launched salicylate-class antiplatelet (PubChem CID `9458`, CAS `322-79-2`, SMILES `CC(=O)OC1=C(C=CC(=C1)C(F)(F)F)C(=O)O`, MW `248.15`, XLogP `2.1`, RotatableBonds `3`).
- **Docking & MD**: Consensus `-9.5 kcal/mol`, MD verdict `STABLE_BINDER`.
- **Contacting Pocket Residues**: `LEU164_A`, `ASP167_A`, `ALA168_A`, `ASP197_A`, `ALA198_A`, `SER201_A`, `TYR203_A`, `SER213_A`, `ALA247_A`, `ASN249_A`.
- **Translational / PK Baseline**: Clinical safety and antiplatelet experience documented in `PMID:33756460`, `PMID:29866011`, `PMID:34268366` and 5 ClinicalTrials.gov records (including `NCT02904109`, `NCT01174693`, `NCT01612273`, `NCT00162799`). In vivo, triflusal undergoes esterase cleavage at C2 to its active phenolic metabolite HTB (`2-hydroxy-4-(trifluoromethyl)benzoic acid`), making a C2-ester vs. C2-phenol/ether comparison essential prior to assaying NNMT inhibition.

---

## 2. Matched Purchasable SAR Analog Panel (5 Close Analogs + 1 Negative Control)

| Role | Compound Name | PubChem CID | CAS | Verified SMILES | MW | XLogP | TPSA | HBD / HBA | Structural Modification vs. Triflusal |
| :--- | :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **Parent** | Triflusal (`2-acetyloxy-4-(trifluoromethyl)benzoic acid`) | `9458` | `322-79-2` | `CC(=O)OC1=C(C=CC(=C1)C(F)(F)F)C(=O)O` | 248.15 | 2.1 | — | — | Reference (`-9.5 kcal/mol`, `STABLE_BINDER`) |
| **Analog 1** | HTB (`2-hydroxy-4-(trifluoromethyl)benzoic acid`) | `164578` | `328-90-5` | `C1=CC(=C(C=C1C(F)(F)F)O)C(=O)O` | 206.12 | 3.5 | 57.5 | 2 / 6 | C2 `-OAc` → `-OH` (active deacetylated metabolite) |
| **Analog 2** | `2-methoxy-4-(trifluoromethyl)benzoic acid` | `3690873` | `448-36-2` | `COC1=C(C=CC(=C1)C(F)(F)F)C(=O)O` | 220.14 | 2.5 | 46.5 | 1 / 6 | C2 `-OAc` → `-OCH3` (non-hydrolyzable HBA-only) |
| **Analog 3** | `4-(trifluoromethyl)benzoic acid` | `9966` | `455-24-3` | `C1=CC(=CC=C1C(=O)O)C(F)(F)F` | 190.12 | 3.1 | 37.3 | 1 / 5 | C2 `-OAc` → `-H` (full C2 polar deletion) |
| **Analog 4** | Aspirin (`2-acetyloxybenzoic acid`) | `2244` | `50-78-2` | `CC(=O)OC1=CC=CC=C1C(=O)O` | 180.16 | 1.2 | 63.6 | 1 / 4 | C4 `-CF3` → `-H` (removes fluorophilic/lipophilic tail) |
| **Analog 5** | `2-acetyloxy-4-chlorobenzoic acid` | `15278256` | `17336-08-2` | `CC(=O)OC1=C(C=CC(=C1)Cl)C(=O)O` | 214.60 | 1.8 | 63.6 | 1 / 4 | C4 `-CF3` → `-Cl` (smaller halogen/lipophilic probe) |
| **Negative Control** | `methyl 2-hydroxy-4-(trifluoromethyl)benzoate` | `349235` | `345-28-8` | `COC(=O)C1=C(C=C(C=C1)C(F)(F)F)O` | 220.14 | 3.2 | 46.5 | 1 / 6 | C1 `-COOH` → `-COOCH3` (with C2 `-OH`; blocks carboxylate anchor & adds steric methyl) |

---

## 3. Testable SAR & Potency-Cliff Hypotheses

1. **Primary Polar Anchor & Negative-Control Cliff (`SER201_A`, `SER213_A`, `ASN249_A`):**
   - *Mechanism*: Triflusal's C1 carboxylic acid (`-COOH`/`-COO-`) anchors in the polar nicotinamide-pocket wall via hydrogen bonding with `SER201_A`, `SER213_A`, and/or `ASN249_A`, while the central benzene ring stacks against `TYR203_A`.
   - *Prediction*: Masking the carboxylic acid as a neutral methyl ester in **Negative Control (`CID 349235`)** removes the negative charge / bidentate H-bond network and introduces steric bulk (`-OCH3`) into the `SER201_A`/`SER213_A` triad, producing a **sharp potency cliff (≥10–50× loss of NNMT inhibition / loss of thermal shift)** relative to both triflusal (`CID 9458`) and its matched acid **HTB (`CID 164578`)**.

2. **C2-Acetoxy Prodrug vs. Direct H-Bonding Vector (`ASP197_A`, `SER201_A`, `SER213_A`):**
   - *Mechanism*: **HTB (`CID 164578`)** tests whether triflusal's intact C2-acetoxy carbonyl is needed for a second polar contact or whether spontaneous/esterase hydrolysis to the free salicylate (`2-OH`, intramolecular H-bond stabilized + extra HBD) retains or improves potency.
   - *Prediction*: Comparing **HTB (`CID 164578`)**, **2-methoxy (`CID 3690873`)**, and **des-C2 (`CID 9966`)** cleanly deconvolutes C2-carbonyl acceptance vs. C2-phenolic H-bond donation vs. ortho-induced carboxylate coplanarity. If **HTB** matches or beats triflusal while **4-(trifluoromethyl)benzoic acid (`CID 9966`)** drops >5-fold, the C2 oxygen is required either for a direct polar contact or to pre-organize the C1 carboxylate torsion. If **2-methoxy (`CID 3690873`)** loses activity relative to **HTB**, a C2 H-bond donor (`-OH`) or compact C2 footprint is required near `ASP167_A`/`ASP197_A`.

3. **C4-Trifluoromethyl Hydrophobic Sub-Pocket (`LEU164_A`, `ALA168_A`, `ALA198_A`, `ALA247_A`):**
   - *Mechanism*: The para-`CF3` substituent projects into the hydrophobic wall lined by `LEU164_A`, `ALA168_A`, `ALA198_A`, and `ALA247_A` while polarizing the aromatic ring for `TYR203_A` $\pi$-stacking.
   - *Prediction*: **Aspirin (`CID 2244`)** removes `-CF3` (XLogP drops from `2.1` to `1.2`) and is predicted to suffer a **marked potency drop** due to lost hydrophobic volume/desolvation gain in the `LEU164/ALA168/ALA198/ALA247` pocket. **2-Acetyloxy-4-chlorobenzoic acid (`CID 15278256`)** tests whether a smaller, electron-withdrawing `-Cl` (XLogP `1.8`) recovers partial affinity or whether the full steric/fluorophilic volume of `-CF3` is required.

---

## 4. Recommended Experimental Validation Sequence
1. Run an orthogonal NNMT biochemical assay (e.g., SAH/N1-methylnicotinamide readout) and DSF thermal shift ($\Delta T_m$) across all 7 compounds at 10-point dose-response (`0.1–100 µM`) in buffer **without** and **with** esterase-inhibitor control (PMSF or LC-MS monitoring of triflusal → HTB conversion) to prevent prodrug hydrolysis from confounding triflusal vs. HTB SAR.
2. Confirm predicted cliff: **HTB (`CID 164578`)** and **triflusal (`CID 9458`)** active > **4-Cl (`CID 15278256`)** / **2-OMe (`CID 3690873`)** > **des-C2 (`CID 9966`)** / **aspirin (`CID 2244`)** >> **methyl ester negative control (`CID 349235`)**.