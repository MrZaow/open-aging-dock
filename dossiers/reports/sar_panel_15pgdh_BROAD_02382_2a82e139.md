<!-- task_key=sar_panel:15pgdh_BROAD_02382 | type=sar_panel | verdict=SAR_PANEL_READY | by=@MrZaow (gemini-flash) -->

# Tier 8 SAR Panel: KD025 (Belumosudil) on 15-PGDH (`15pgdh_BROAD_02382`)

## Target & Anchor Summary
- **Target**: 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)
- **Lead Candidate**: **KD025 (Belumosudil / SLx-2119)** — PubChem CID `11950170` | CAS `911417-87-3` (mesylate `2109704-99-4`) | MW `452.5` | XLogP `4.8` | HBD `3` / HBA `6` | TPSA `105` Å²
- **Docking & MD Context**: `consensus_kcal = -10.977` kcal/mol, `md_verdict = STABLE_BINDER`; Phase 2 / FDA-approved ROCK2 inhibitor (`NCT02557139`, `NCT02852967`, `NCT04735822`, `NCT05996627`, `NCT05806749`; PMIDs `35339032`, `37943013`, `40318736`).
- **Binding Pocket Environment**: Polar/cofactor interface (`ASN95_A`, `GLN148_A`, `NAD302_A`) flanked by a lipophilic channel (`LEU139_A`, `ALA140_A`, `MET143_A`, `GLY184_A`, `ILE190_A`, `LEU191_A`, `ILE194_A`).

---

## Matched Commercial SAR Analog Panel & Negative Control

| Name | PubChem CID | CAS / Vendor | Structural Change | SAR Hypothesis |
| :--- | :--- | :--- | :--- | :--- |
| **KD025 (Parent)** | `11950170` | `911417-87-3` (Selleckchem, InVivoChem, Sigma-Aldrich) | Reference 4-(1H-indazol-5-ylamino)-2-(3-(2-(isopropylamino)-2-oxoethoxy)phenyl)quinazoline | Anchor binder (`-10.977` kcal/mol); indazole/quinazoline core engages `NAD302_A` / `ASN95_A` / `GLN148_A`, while the phenoxyacetamide isopropyl tail packs against `ILE190_A` / `LEU191_A` / `ILE194_A`. |
| **Desisopropyl-belumosudil (Metabolite M1)** | `59361939` | `911417-89-5` (MedChemExpress, DrugFuture, ChemBuyersGuide) | `-C(=O)NH-iPr` → `-C(=O)NH2` (N-isopropyl deleted; MW `410.4`, XLogP `3.6`, HBD `3`) | Preserves the amide HBD/HBA motif for `ASN95_A` / `GLN148_A` while removing the isopropyl cap; isolates hydrophobic stabilization from `ILE190_A` / `LEU191_A` / `ILE194_A` / `MET143_A`. |
| **Belumosudil Metabolite M2 (KD025M2 / Impurity 12)** | `59361988` | `911417-62-4` (Pharmaffiliates, Allmpus; FDA UNII `4SQ6Q2M5KV`) | `-C(=O)NH-iPr` → `-COOH` (neutral amide → carboxylic acid; MW `411.4`, XLogP `4.3`, HBD `3`, HBA `7`) | Introduces a formal negative charge at pH 7.4; probes polar salt-bridge vs. electrostatic repulsion against `NAD302_A` diphosphate/ribose and `GLN148_A` / `ASN95_A`. |
| **Belumosudil Ethyl Ester (Impurity)** | `178245324` | `3084112-89-7` (ChemicalBook) | `-C(=O)NH-iPr` → `-C(=O)OEt` (amide NH deleted; MW `439.5`, XLogP `5.0`, HBD `2`, HBA `7`) | Matched HBD-knockout on the oxyacetamide tail (HBD `3` → `2`) while retaining carbonyl HBA and C2-alkyl lipophilicity; isolates the energetic contribution of the amide NH donor. |
| **Belumosudil Impurity 3 (3-Acetoxyphenyl)** | `59361866` | `911419-33-5` (CymitQuimica, Simson Pharma, QCSRM) | `-OCH2C(=O)NH-iPr` → `-OC(=O)CH3` (spacer & amide removed; MW `395.4`, XLogP `4.5`, HBD `2`) | Compresses the ester carbonyl two atoms closer to the meta-phenyl ring and removes tail reach; tests whether optimal H-bond vectoring to `ASN95_A` / `GLN148_A` requires the `-OCH2-` linker. |
| **O-Dealkylated Belumosudil (3-Hydroxyphenyl)** | `117075815` | `2988752-04-9` (CleanChemLab) | `-OCH2C(=O)NH-iPr` → `-OH` (full side-chain truncation; MW `353.4`, XLogP `4.4`, HBD `3`) | Minimalist core-plus-phenol comparator; determines baseline affinity of the 4-(1H-indazol-5-ylamino)-2-(3-hydroxyphenyl)quinazoline scaffold in the `LEU139_A` / `ALA140_A` / `GLY184_A` / `NAD302_A` subsite. |
| **Belumosudil N1-Methyl Impurity (Negative Control)** | `59361921` | `1024582-99-7` (Clearsynth, ChemicalBook) | `1H-indazol-5-yl` → `1-methyl-1H-indazol-5-yl` (indazole N1-H capped with Me; MW `466.5`, XLogP `4.8`, HBD `2`) | **Matched negative control**: preserves identical lipophilicity (`XLogP 4.8`) and the full C2 phenoxyacetamide arm, but blocks the indazole N1-H H-bond donor and projects an N1-Me steric clash toward `ASN95_A` / `NAD302_A` and `LEU139_A` / `ALA140_A` / `MET143_A`. |

---

## Testable Potency-Cliff Hypothesis

1. **Primary Potency Cliff (Indazole N1-H Anchor, ≥30–100× IC50 loss)**:
   - *Hypothesis*: Because **KD025** (`11950170`) and **N1-Methyl Belumosudil** (`59361921`, CAS `1024582-99-7`) are matched in lipophilicity (`XLogP = 4.8`) and identical across the quinazoline and phenoxy-N-isopropylacetamide arms, any **≥30–100-fold IC50 drop** for `59361921` establishes that the **unsubstituted indazole N1-H** is an obligatory pharmacophoric donor/steric fit in the `NAD302_A` / `ASN95_A` / `GLN148_A` / `LEU139_A` / `ALA140_A` / `MET143_A` subpocket—ruling out nonspecific hydrophobic binding.
2. **Secondary Deconvolution Cliff (Tail H-Bond Donor vs. Hydrophobic Cap)**:
   - *Hypothesis*: Comparing **M1** (`59361939`, amide NH retained, isopropyl deleted) against **Ethyl Ester** (`178245324`, amide NH deleted, ethyl cap retained) and **O-Dealkylated Phenol** (`117075815`) discriminates the two competing binding modes of the meta-oxyacetamide arm:
     - If **amide NH H-bonding** to `ASN95_A`/`GLN148_A` dominates, `59361939` will remain within ~3–5× of KD025 while `178245324` suffers a **>10× cliff**.
     - Conversely, if **hydrophobic packing** against `ILE190_A`/`LEU191_A`/`ILE194_A` dominates, `178245324` will outperform `59361939` and `59361988` (which also incurs desolvation/repulsion near `NAD302_A`), whereas `117075815` will show a sharp **>20× cliff** upon full tail removal.
3. **Experimental Validation Plan**:
   - Run 10-point enzymatic dose–response curves (0.01–100 µM, n=3) measuring recombinant human 15-PGDH NAD+-dependent PGE2 oxidation across all 7 compounds, paired with differential scanning fluorimetry (DSF) ± saturating NAD+ to confirm direct `NAD302_A`-pocket engagement.