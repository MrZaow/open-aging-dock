<!-- task_key=synthesis_dossier:15pgdh_CHEMBL14262 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis & Wet-Lab Dossier: `15pgdh_CHEMBL14262`

## 1. Candidate Identity & Computational Rationale
- **Candidate ID:** `15pgdh_CHEMBL14262`
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, structural reference PDB `2GDZ`)
- **Molecule Identifiers:** `CHEMBL14262` | PubChem CID `54681367` | BindingDB `BDBM50287013` | SureChEMBL `SCHEMBL6964708` | InChIKey `PTTRVYOYJOLXDP-UHFFFAOYSA-N`
- **IUPAC Name:** `4-hydroxy-3-[(4-methylphenyl)methylsulfanyl]-6-phenylpyran-2-one`
- **Canonical SMILES:** `Cc1ccc(CSc2c(O)cc(-c3ccccc3)oc2=O)cc1`
- **Molecular Properties (PubChem / ChEMBL):** Formula `C19H16O3S`, MW `324.40` g/mol, XLogP `4.4` (ALogP `4.61`), TPSA `71.8` Å² (ChEMBL PSA `50.44` Å²), HBD `1`, HBA `4`, Rotatable Bonds `4`, Heavy Atoms `23`, Aromatic Rings `3`, Ro5 Violations `0`, QED `0.71`.
- **In Silico Prioritization:** Consensus docking score `-10.531 kcal/mol`; MD verdict `STABLE_BINDER` with mean ligand RMSD `1.393 Å`.

---

## 2. Deliverable 1 — CAS Verification & Commercial Sourcing
- **CAS Status:** **No verified CAS Registry Number** (`pubchem_cas: []`; absent from PubChem PUG-View Names & Identifiers).
- **Vendor Catalog Status (<= 1 week delivery):** **Not confirmed.** PubChem PUG-View `Chemical Vendors` returned `404 NotFound`, and no verified off-the-shelf <= 1-week catalog listings were identified at MedChemExpress, Selleckchem, Cayman Chemical, or Sigma-Aldrich. *(Note: external aggregator pages occasionally mis-map `CHEMBL14262`; always verify structure against CID `54681367` / InChIKey `PTTRVYOYJOLXDP-UHFFFAOYSA-N`.)*
- **Actionable Sourcing Plan:**
  1. **Screening-Library Aggregator Check (1–2 days):** Query MolPort, eMolecules, Enamine, and ChemBridge directly by InChIKey `PTTRVYOYJOLXDP-UHFFFAOYSA-N` / SMILES to check whether any of the 12 deposited PubChem Substance SIDs represent an in-stock screening sample (delivery typically 1–2 weeks if stocked).
  2. **Fallback Rapid Custom Synthesis (2–4 weeks):** The 3-(4-methylbenzylthio)-4-hydroxy-6-phenyl-2H-pyran-2-one scaffold (`CHEMBL1149949`, *Bioorg Med Chem Lett* 1996, DOI `10.1016/0960-894X(96)00185-0`) is synthetically accessible in 1–2 steps from 4-hydroxy-6-phenyl-2H-pyran-2-one via 3-position electrophilic thioether installation / S-alkylation. Order 10–25 mg at >=95% HPLC/LC-MS and 1H-NMR purity.
  3. **Positive Control Sourcing (<= 1 week):** Order **SW033291** from Cayman Chemical, MedChemExpress, or Selleckchem (standard stocked reference 15-PGDH inhibitor).

---

## 3. Deliverable 2 — Clinical PK/Dose & Unbound $C_{\max}$ vs $IC_{50}$ Feasibility
- **Clinical & Literature Footprint:** `clinical_trials_count: 0`, ChEMBL `max_phase: null`, `pubmed_novelty: []`, `pubmed_pk_safety: []`.
- **Known Bioactivity:** Only 1 ChEMBL bioactivity record (`CHEMBL763239` / `CHEMBL1149949`): weak inhibition of **HIV-1 protease (`CHEMBL243`)** with $IC_{50} = 4580\text{ nM}$ ($p\text{ChEMBL} = 5.34$). No prior experimental activity against 15-PGDH is reported.
- **Unbound $C_{\max}$ vs $IC_{50}$ Feasibility Assessment:**
  - Quantitative human or rodent PK parameters ($C_{\max}$, $t_{1/2}$, oral bioavailability $F$, plasma protein binding $f_{u,p}$) are **unknown** and cannot be extrapolated without wet-lab ADME.
  - Given **XLogP `4.4`** (ALogP `4.61`), three aromatic rings, and a lipophilic, weakly acidic 4-hydroxy-2H-pyran-2-one enol + benzylthio motif, expect **moderate-to-high plasma protein binding** (low $f_{u,p}$) and potential **microsomal S-oxidation** at the benzylthio linker.
  - For translational feasibility, target an experimental 15-PGDH biochemical $IC_{50} \le 100\text{ nM}$ (ideally $< 20\text{ nM}$ to compete with SW033291 at $IC_{50} \approx 1.5\text{ nM}$) so that nanomolar unbound plasma concentrations ($C_{\max,u} > IC_{50}$) remain achievable without requiring high total doses that risk solubility-limited absorption or HIV-1 protease / off-target overlap ($4.58\,\mu\text{M}$).
- **Regimen Recommendation (Pulse vs Chronic):** **Pulse / intermittent dosing** (aligned with SW033291 tissue-regeneration protocols, PMID `26068857`) is strongly preferred over chronic continuous blockade. Transient elevation of $\text{PGE}_2$ drives tissue repair while avoiding chronic $\text{PGE}_2$-mediated GI, vascular, and proliferative liabilities.
- **Gate Before In Vivo PK:** Measure kinetic solubility (PBS pH 7.4), mouse/human liver microsome $t_{1/2}$, and plasma protein binding ($f_{u,p}$) prior to rodent single-dose PK.

---

## 4. Deliverable 3 — Biochemical $IC_{50}$ / $K_i$ Wet-Lab Validation Protocol

### Primary Enzymatic Assay (15-PGDH Activity)
- **Enzyme:** Recombinant full-length human 15-PGDH (`HPGD`, corresponding to PDB `2GDZ` fold), ~5–20 nM final concentration (titrated to ensure linear initial velocity over 15–30 min).
- **Substrate & Cofactor:** Prostaglandin $E_2$ ($\text{PGE}_2$, near $K_m$) + $\text{NAD}^+$ cofactor (excess saturating or near $K_m$ for cofactor competition).
- **Assay Buffer:** 50 mM Tris-HCl (pH 7.5–8.0), 0.1 mM DTT (or TCEP), 0.01% BSA, and **0.01% Tween-20 or Triton X-100** (essential to suppress non-specific colloidal aggregation given XLogP `4.4`). Final DMSO <= 1% (v/v).
- **Detection Readout:** Monitor $\text{NADH}$ formation continuously at $\lambda_{\text{ex}} = 340\text{ nm}$ / $\lambda_{\text{em}} = 460\text{ nm}$ (or absorbance at $340\text{ nm}$); if compound autofluorescence interferes, use a coupled diaphorase/resazurin fluorescence readout ($\lambda_{\text{ex}} = 540\text{ nm}$ / $\lambda_{\text{em}} = 590\text{ nm}$) or direct LC-MS quantification of 15-keto-$\text{PGE}_2$.
- **Reference Control Inhibitor:** **SW033291** (literature $IC_{50} \approx 1.5\text{ nM}$, apparent $K_i \approx 0.1\text{ nM}$, non-competitive with $\text{PGE}_2$, PMID `26068857`). Run 10-point 3-fold serial dilutions in triplicate (e.g., $100\,\mu\text{M}$ down to $5\text{ nM}$ for `CHEMBL14262`; $1\,\mu\text{M}$ down to $50\text{ pM}$ for SW033291).
- **Quality Control ($Z'$-factor):** Require plate $Z' \ge 0.6$ (published 15-PGDH HTS assays achieve $Z' > 0.6$–$0.8$) with signal-to-background $\ge 3$ and DMSO vehicle controls on every plate.
- **$K_i$ & Mechanism Follow-Up:** For hits with $IC_{50} < 10\,\mu\text{M}$, run a $4 \times 6$ inhibitor-by-$\text{PGE}_2$ substrate matrix (and separately vs $\text{NAD}^+$) fitting global competitive, non-competitive, and mixed-inhibition models to extract $K_i$.

### Mandatory Counter-Screens & Orthogonal Checks
1. **Colloidal Aggregation & Detergent Sensitivity:** Compare $IC_{50}$ in presence vs absence of 0.01% Triton X-100 and check Hill slope ($n_H \approx 1.0$; reject steep $n_H > 2.0$ aggregation curves).
2. **Thiol / Redox Reactivity:** Pre-incubate `CHEMBL14262` (0 vs 30 min) and test $\pm 1\text{ mM}$ GSH to verify reversible non-covalent binding rather than benzylthio exchange or redox cycling.
3. **Optical Interference Control:** Verify `CHEMBL14262` baseline fluorescence/quenching at 340/460 nm in enzyme-free buffer + NADH standard; confirm active hits by orthogonal LC-MS (15-keto-$\text{PGE}_2$) or DSF/SPR binding.
4. **Selectivity Counter-Screen:** Profile confirmed hits against related short-chain dehydrogenases/reductases (SDR family) and re-check HIV-1 protease (`CHEMBL243`, known $IC_{50} = 4580\text{ nM}$) to establish a >50-fold selectivity window.