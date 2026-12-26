<!-- task_key=red_team_audit:15pgdh_CHEMBL14698 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

## Red-Team Audit: `CHEMBL14698` (`15pgdh_CHEMBL14698`)

### Executive Summary & Challenge to `PROMISING_NOVEL`
While `CHEMBL14698` (`3-(benzylthio)-4-hydroxy-6-(2-methylphenyl)-2H-pyran-2-one`, PubChem `CID 54681279`, InChIKey `VENKRQMGDZPEIV-UHFFFAOYSA-N`) passes basic PAINS/Ro5 filters (`MW 324.40`, `QED 0.71`, `0` Ro5 violations) and shows stable in silico binding (`-10.171 kcal/mol`, MD RMSD `1.27 Å`) at `NAD302_A`, **the `PROMISING_NOVEL` verdict is premature and should not advance to additional GPU MD compute without experimental counter-screening**. Five red-team gaps undermine confidence in translational feasibility:

1. **Unvalidated Target Novelty & Single-Assay Literature Origin**:
   - **PubMed novelty**: `0` PubMed records link `CHEMBL14698` / `CID 54681279` to 15-PGDH (`pubmed_novelty: []`). A broader PubMed query for `15-PGDH` + `pyrone`/`hydroxypyrone` returned only 1 unrelated 1989 steroid-metabolism study (`PMID 2702258`).
   - **ChEMBL provenance**: `CHEMBL14698` has only `1` ChEMBL bioactivity record (`pChEMBL 4.85`, `IC50 = 14,160 nM` / `14.16 uM` against `CHEMBL243`, HIV-1 protease; PubChem AID `162183` / `1963988`; `CHEMBL1149949`, DOI `10.1016/0960-894X(96)00185-0`, *Bioorg. Med. Chem. Lett.* 1996). Close structural analogs in ChEMBL (`CHEMBL14437` at `250.0 nM`, `CHEMBL14751` at `260.0 nM`, `CHEMBL14931` at `12,260.0 nM`) confirm this is an early 4-hydroxy-2-pyrone protease-inhibitor series rather than a selective dehydrogenase lead.

2. **`NAD302_A` Cofactor-Site Competition & SDR Promiscuity Risk**:
   - Docking onto `NAD302_A` places the ligand in the **$\text{NAD}^+$ cofactor pocket** rather than a dedicated substrate/allosteric site.
   - Intracellular $\text{NAD}^+$ operates in the **hundreds of micromolar to ~1 mM** range, imposing a severe Cheng–Prusoff shift on competitive cofactor-site binders; `-10.171 kcal/mol` docking affinity does not establish sub-100 nM $K_i$ needed to compete with endogenous $\text{NAD}^+$.
   - The Rossmann-fold $\text{NAD(P)}^+$ pocket is highly conserved across human short-chain dehydrogenases/reductases (SDRs), creating an unscreened off-target risk across essential metabolic enzymes.

3. **PK, Free-Fraction ($C_{\max,u}$), and Metabolic Liability**:
   - **Zero experimental PK/safety data** (`pubmed_pk_safety: []`, `clinical_trials_count: 0`).
   - `CHEMBL14698` is lipophilic (`XLogP 4.4`, `ALogP 4.61`, `3` aromatic rings, `TPSA 50.44 Å²`) and contains an **acidic 4-hydroxy-2-pyrone enol** (`HBD 1`, `HBA 4`) alongside a **3-benzylthio** (`-SCc2ccccc2`) linker (`RTB 4`).
   - In vivo, acidic lipophilic scaffolds typically suffer **very high plasma protein binding (>98–99% PPB)**, reducing unbound $C_{\max,u}$ well below total plasma levels, while the enolic `-OH` and thioether bridge are classic soft spots for **UGT glucuronidation** and **CYP/FMO S-oxidation / S-dealkylation**. Achieving sufficient unbound intracellular exposure at `NAD302_A` to outcompete mM $\text{NAD}^+$ is therefore doubtful without SAR optimization.

4. **Chronic vs. Pulse Regimen Safety (On-Target & Chemotype Risks)**:
   - **On-target primary pharmacology**: 15-PGDH (`HPGD`) degrades $\text{PGE}_2$ and acts as an established epithelial **tumor suppressor, particularly in the colon**. While intermittent **pulse dosing** is explored to transiently elevate $\text{PGE}_2$ for stem-cell/tissue regeneration (e.g., SW033291 / MF-300 paradigms), **chronic systemic inhibition** carries an established risk of promoting **colon tumorigenesis / pre-malignant polyp progression** via sustained $\text{PGE}_2$/EP4 signaling, plus GI/vascular prostaglandin effects.
   - **DILI, hERG, and BBB**: No experimental hERG or hepatotoxicity data exist. The combination of `XLogP 4.4`, acidic enol, and metabolically labile benzyl thioether warrants reactive-metabolite and hepatocyte DILI screening. Absence of a basic amine mitigates canonical cationic hERG liability, though lipophilic patch-clamp verification is still required. `MW 324.4` and `TPSA 50.44 Å²` permit passive CNS entry when neutral, though enol ionization at pH 7.4 may limit unbound brain partitioning (`Kp,uu` unknown; central $\text{PGE}_2$ elevation would risk fever/hyperalgesia).

5. **CAS & Vendor Access Gap**:
   - `pubchem_cas: []` — **no verified CAS Registry Number** in PubChem (synonyms: `SCHEMBL6958994`, `BDBM50287042`). PubChem PUG-View vendor lookup hit HTTP 429 rate-limiting, leaving off-the-shelf catalog availability and synthesis cost unverified despite `phase: "Catalog"`.

### Recommended Action (Before Further GPU MD)
**Halt additional MD compute** until low-cost gating checks confirm biochemical validity and selectivity:
1. Verify physical vendor stock/synthesis and purity (no CAS on record).
2. Run **15-PGDH biochemical $\text{IC}_{50}$ with $\text{NAD}^+$ concentration titration** (confirming activity in the presence of physiological mM $\text{NAD}^+$).
3. Counter-screen against a **human SDR dehydrogenase panel** (to rule out pan-Rossmann-fold $\text{NAD}^+$ pocket promiscuity) plus **PPB, microsomal/hepatocyte stability (S-oxidation/UGT), and hERG**.