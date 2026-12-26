<!-- task_key=synthesis_dossier:15pgdh_CHEMBL18864 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Synthesis & Wet-Lab Dossier: `15pgdh_CHEMBL18864`

## 1. Candidate Identity & Computational Rationale
- **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`)
- **Candidate ID:** `CHEMBL18864` | **PubChem CID:** `9948371`
- **IUPAC Name:** `2-[[3-(2H-tetrazol-5-yl)phenoxy]methyl]quinoline`
- **Synonyms / Cross-Refs:** `5-[3-(2-quinolylmethyloxy)phenyl]tetrazole`, `2-[3-(1H-tetrazol-5-yl)-phenoxymethyl]-quinoline`, `SCHEMBL9212940`, `BDBM50013523`
- **InChIKey:** `ASTFJODCVHJWJI-UHFFFAOYSA-N`
- **Canonical SMILES:** `c1cc(OCc2ccc3ccccc3n2)cc(-c2nn[nH]n2)c1` (`C1=CC=C2C(=C1)C=CC(=N2)COC3=CC=CC(=C3)C4=NNN=N4`)
- **Physicochemical Profile (PubChem / ChEMBL):** Formula `C17H13N5O`, MW `303.32 g/mol`, XLogP `2.9` (ALogP `2.99`), TPSA `76.6 Å²`, HBD `1`, HBA `5`, Rotatable Bonds `4`, QED `0.63`, Lipinski Ro5 violations `0`.
- **In Silico Docking & MD:** Consensus score `-10.027 kcal/mol`; MD verdict `STABLE_BINDER` with low backbone/ligand fluctuation (`md_rmsd_mean_A = 1.23 Å`).

---

## 2. CAS Verification & Commercial Sourcing Feasibility
- **CAS Status:** **No CAS Registry Number** is assigned or indexed in PubChem (`pubchem_cas: []`, PubChem PUG-View CAS heading returns 404) or UniChem for `ASTFJODCVHJWJI-UHFFFAOYSA-N`.
- **<= 1-Week Off-the-Shelf Catalog Check:** **Gap identified — not stocked off-the-shelf.** Queries across PubChem Chemical Vendors (404 NotFound), UniChem (maps only to ChEMBL `CHEMBL18864`, SureChEMBL `SCHEMBL9212940`, PubChem `9948371`, and BindingDB `50013523`), and major catalog suppliers (MedChemExpress, Selleckchem, Cayman Chemical, Sigma-Aldrich) show no ready-to-ship SKU with <= 1-week delivery.
- **Actionable Sourcing Path (Custom / Make-on-Demand Synthesis):**
  1. **RFQ via Aggregators:** Submit InChIKey `ASTFJODCVHJWJI-UHFFFAOYSA-N` and SMILES to **Enamine (REAL/custom)**, **MolPort**, **Chemspace**, or **Biosynth** for a 10–50 mg synthesis quote (typical lead time: ~2–4 weeks).
  2. **Precedented 1-Step Endgame Route (Patent ref: `US04874769` / `US06635655`):** `[3+2]` cycloaddition of `3-(2-quinolylmethyloxy)benzonitrile` with $\text{NaN}_3$ and $\text{NH}_4\text{Cl}$ in DMF (~140 °C), followed by ice-water quench, HCl acidification, and MeOH/water recrystallization. Request >= 95% LC-MS/1H-NMR purity QC.

---

## 3. Clinical PK / Dose & Unbound $C_{\max}$ vs $\text{IC}_{50}$ Feasibility
- **Human Clinical & PK Data:** **None available.** `clinical_trials_count = 0`, ChEMBL `max_phase = null`, and `pubmed_pk_safety = []`. No human PK, $C_{\max}$, half-life, or plasma protein binding ($f_u$) parameters exist.
- **Legacy Preclinical Pharmacology (Off-Target Benchmark):**
  - `CHEMBL18864` originates from 1990 leukotriene $\text{D}_4$ ($\text{LTD}_4$) antagonist SAR series (`CHEMBL1124743`, PMID `2157009`; `CHEMBL1124940`, PMID `2104935`).
  - **Primary reported targets:** Guinea pig lung Cysteinyl leukotriene receptor 1 (`CHEMBL5645`) $K_i = 115.0\text{ nM}$ (`pChEMBL = 6.94`) and guinea pig parenchymal strip CysLT receptor (`CHEMBL2094254`) $\text{IC}_{50} = 200.0\text{ nM}$ (`pChEMBL = 6.70`).
  - **In vivo oral activity (guinea pig):** Intragastric administration inhibited $\text{LTD}_4$-induced bronchoconstriction by `89%` at `25 mg/kg` (`13%` at `3 mg/kg`), while oral $\text{ED}_{50}$ in leukotriene-mediated anaphylaxis was `145.0 mg/kg` — confirming measurable oral absorption in rodents/guinea pigs, though requiring high mg/kg doses.
- **Translational Feasibility & Regimen Recommendation:**
  - **Unbound $C_{\max}/\text{IC}_{50}$ Outlook:** Because `15-PGDH` $\text{IC}_{50}$ is unmeasured and the acidic tetrazole (`XLogP 2.9`) typically drives significant albumin binding (low $f_u$), achieving unbound $C_{\max} \ge \text{IC}_{50}$ at tolerable oral doses requires potent biochemical activity on `15-PGDH` (target $\text{IC}_{50} < 50\text{ nM}$), especially to outcompete the `115 nM` CysLT1 off-target liability.
  - **Pulse vs. Chronic Regimen:** **Pulse (intermittent) dosing is strongly preferred** over chronic continuous administration. Transient 15-PGDH inhibition boosts tissue $\text{PGE}_2$ to support repair/regeneration while minimizing theoretical risks of sustained systemic $\text{PGE}_2$ elevation (GI mucosal hyperplasia, chronic inflammation, or pro-tumorigenic signaling) and CysLT1 cross-reactivity.
  - **Required ADME Gate (Post-Hit):** Before in vivo testing, measure mouse/human plasma protein binding ($f_u$), hepatocyte/microsomal intrinsic clearance, and single-dose oral PK to establish the unbound $C_{\max} / \text{IC}_{50}$ margin.

---

## 4. Biochemical $\text{IC}_{50}/K_i$ Wet-Lab Assay Protocol & Pitch
### Wet-Lab Pitch
`CHEMBL18864` exhibits a strong consensus docking energy (`-10.027 kcal/mol`) and tight MD stability (`1.23 Å` RMSD), making its quinoline-phenoxymethyl-tetrazole scaffold an attractive acidic-headgroup chemotype to test against `15-PGDH`. A single 384-well biochemical $\text{IC}_{50}$ titration against the tight-binding clinical/preclinical benchmark **SW033291** will immediately establish whether `15-PGDH` potency clears the `115 nM` CysLT1 off-target floor.

### Assay Setup (384-Well Kinetic Fluorescence)
- **Enzyme:** Recombinant human `15-PGDH` (final concentration `1–5 nM` to avoid tight-binding titration artifacts while preserving signal window).
- **Substrates / Cofactors:** Prostaglandin $\text{E}_2$ ($\text{PGE}_2$, `25 µM`) + $\beta$-$\text{NAD}^+$ (`150 µM`).
- **Assay Buffer:** `50 mM` Tris-HCl (pH 7.5), `0.01%` Tween-20 (optional `1 mM` DTT); final DMSO `<= 1% v/v`.
- **Reference Positive Control:** **SW033291** (literature $K_i \approx 0.1\text{ nM}$, apparent $\text{IC}_{50} \approx 1.5\text{ nM}$), 10-point 3-fold serial dilution from `1 µM` down to `0.05 nM` in triplicate.
- **Test Compound (`CHEMBL18864`):** 10-point 3-fold serial dilution from `100 µM` down to `5 nM` in triplicate (15 min enzyme pre-incubation at 25 °C before adding $\text{PGE}_2/\text{NAD}^+$).
- **Detection:** Kinetic fluorometric readout of $\text{NADH}$ generation at $\lambda_{\text{ex}} = 340\text{ nm}$ / $\lambda_{\text{em}} = 445\text{ nm}$ over 15–30 min in black 384-well plates; fit initial velocities ($v_0$) with 4PL for $\text{IC}_{50}$ (and Morrison equation if $\text{IC}_{50} < 10\times [E]$ to derive $K_i^{\text{app}}$).
- **Assay QC ($Z'$-Factor):** Calculate $Z'$ from DMSO vehicle (`0%` inhibition, $n=16$) vs. `1 µM` SW033291 or no-enzyme (`100%` inhibition, $n=16$); require **$Z' \ge 0.5$** (target $\ge 0.7$).

### Counter-Screens & Go/No-Go Criteria
1. **Optical & Aggregation Artifacts:** Run a compound-only fluorescence blank at `340/445 nm` (quinolines can autofluoresce/quench) and re-test hits at `0.1%` Tween-20 to exclude colloidal aggregators.
2. **Orthogonal Confirmation:** LC-MS/MS quantification of `15-keto-PGE2` production if $\text{IC}_{50} \le 5\ \mu\text{M}$.
3. **Selectivity & Cellular Target Engagement:** Counter-screen active hits against human **CysLT1** (to ensure $>10\times$ selectivity over the legacy `115 nM` guinea pig $K_i$) and verify cellular $\text{PGE}_2$ stabilization in A549 or primary myoblasts.
4. **Go/No-Go Gate:** **Advance** to SAR optimization / ADME-PK if `15-PGDH` $\text{IC}_{50} < 1\ \mu\text{M}$ (priority if $< 100\text{ nM}$) with clean LC-MS/MS confirmation and no detergent-sensitive drop in potency.