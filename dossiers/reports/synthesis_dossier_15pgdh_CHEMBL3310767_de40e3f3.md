<!-- task_key=synthesis_dossier:15pgdh_CHEMBL3310767 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: `15pgdh_CHEMBL3310767`

## 1. Candidate Identity & Computational Rationale
- **Candidate ID / Mol ID:** `CHEMBL3310767` (PubChem CID: `118706786`; BindingDB: `BDBM50047377`; compound **`15n`** in Turlington et al., *Bioorg. Med. Chem. Lett.* 2014, 24(15), 3641–3646, `PMID: 24961642`, DOI: `10.1016/j.bmcl.2014.04.087`, ChEMBL doc `CHEMBL3351812`)
- **IUPAC Name:** `2-(phenoxymethyl)-N-(pyridin-4-ylmethyl)-4,5,6,7-tetrahydropyrazolo[1,5-a]pyridin-4-amine`
- **Canonical SMILES:** `c1ccc(OCc2cc3n(n2)CCCC3NCc2ccncc2)cc1`
- **InChIKey:** `YIQPFUPYLOVAHI-UHFFFAOYSA-N` (unspecified stereocenter at C4; racemate as cataloged)
- **Physicochemical Profile:** Formula `C20H22N4O`, MW `334.42` (`334.4` in PubChem), XLogP `2` (ChEMBL ALogP `3.48`), TPSA `51.97` Å², HBD `1`, HBA `5` (ChEMBL) / `4` (PubChem), Rotatable Bonds `6`, Lipinski Ro5 violations `0`, QED `0.75`.
- **15-PGDH Computational Fit (`CHEMBL1293255`):** Consensus docking score `-10.024 kcal/mol`, MD verdict `STABLE_BINDER` (mean RMSD `2.524 Å`). No prior 15-PGDH bioactivity, PubMed links (`pubmed_novelty: []`), or clinical trials (`clinical_trials_count: 0`).

---

## 2. CAS Number & Commercial Vendor Sourcing Gap (`<= 1 week`)
- **CAS Registry Number:** **Not assigned / unavailable** (`pubchem_cas: []`; PubChem CID `118706786` lists only `CHEMBL3310767` and `BDBM50047377` as synonyms).
- **Off-the-Shelf Catalog Availability (`<= 1 week`):** **Not verified in stock (Sourcing Gap).** Although queued with `phase: "Catalog"`, PubChem PUG-View has **no** `Chemical Vendors` section (404), UniChem has **no** cross-references to vendor screening libraries (404), and searches across MedChemExpress, Selleckchem, Cayman Chemical, and Sigma-Aldrich by ID, SMILES, and InChIKey (`YIQPFUPYLOVAHI-UHFFFAOYSA-N`) yielded no off-the-shelf listings.
- **Recommended Sourcing Path:**
  1. **Custom Synthesis (CRO / On-Demand):** Commission synthesis (e.g., Enamine, WuXi AppTec, or local med-chem CRO) via reductive amination of the parent ketone `2-(phenoxymethyl)-6,7-dihydropyrazolo[1,5-a]pyridin-4(5H)-one` (`VU0462054`, compound `11` in `PMID: 24961642`) with `4-(aminomethyl)pyridine`. Expect **3–6 weeks** lead time (does **not** meet `<= 1 week` delivery), initially as the racemate with chiral SFC separation reserved only for confirmed hits.
  2. **Reference Control (`<= 1 week`):** **`SW033291`** (`CHEMBL4061483`, PubChem CID `3337839`, **CAS `459147-39-8`**) is readily available off-the-shelf from Cayman Chemical, MedChemExpress, and standard reagent vendors for immediate assay setup.

---

## 3. Clinical PK/Dose & Unbound Cmax vs IC50 Feasibility
- **Clinical & PK Status:** `CHEMBL3310767` has **no clinical trials** (`clinical_trials_count: 0`, `max_phase: null`) and **no published PK or safety data** (`pubmed_pk_safety: []`).
- **Known Bioactivity & Scaffold PK Liabilities (`PMID: 24961642`):**
  - ChEMBL contains two records on rat **mGlu5** (`CHEMBL2564`) in HEK293 cells (`CHEMBL3374988`/`CHEMBL3374989`), showing weak-to-moderate positive allosteric modulation: **`EC50 = 2570.4 nM` (`2.57 µM`, `pEC50 = 5.59`)**.
  - The source publication explicitly reports that across this 2-(phenoxymethyl)-dihydro/tetrahydropyrazolo[1,5-a]pyridine series, **"oxidative metabolism and in vivo clearance remained problematic"** (consistent with metabolically labile benzylic/heterobenzylic `C-H` positions at the phenoxymethyl ether and secondary 4-picolylamine).
- **Unbound $C_{\text{max}}$ vs $\text{IC}_{50}$ Feasibility (Chronic vs Pulse Regimen):**
  - Quantitative $C_{\text{max,u}} / \text{IC}_{50}$ coverage cannot yet be computed without experimental 15-PGDH $\text{IC}_{50}$, plasma protein binding ($f_{u,p}$), and systemic PK ($C_{\text{max}}$, $CL$).
  - **Chronic Regimen (Low Feasibility):** Unfavorable without med-chem optimization; high predicted oxidative clearance makes maintaining sustained unbound exposure above target $\text{IC}_{50}$ unlikely, and BBB-permeant properties (MW `334.4`, TPSA `52 Å²`, ALogP `3.48`) risk chronic **mGlu5** CNS off-target engagement if $\text{IC}_{50}$ approaches the low-µM range (`~2.57 µM`).
  - **Pulse Regimen (Conditional Feasibility):** Biologically aligned with 15-PGDH inhibition (where transient target engagement raises tissue $\text{PGE}_2$, analogous to `SW033291`, which has mouse liver $t_{1/2} = 1.383\text{ h}$ and `IC50 = 2.2 nM` in `CHEMBL4049436`). Pulse dosing of `CHEMBL3310767` is viable **only if** biochemical 15-PGDH $\text{IC}_{50} \le 50\text{–}100\text{ nM}$ ($\ge 25\times$ margin over rat mGlu5 `EC50`) and mouse/human hepatocyte $CL_{\text{int}}$ supports a transient $C_{\text{max,u}} > 3\times \text{IC}_{50}$.

---

## 4. Biochemical IC50/Ki Wet-Lab Validation Protocol & Pitch
### A. Primary Enzymatic Assay (`HPGD` / 15-PGDH)
- **Enzyme:** Recombinant human 15-PGDH (`CHEMBL1293255`), `3–10 nM` final concentration.
- **Buffer:** `50 mM Tris-HCl (pH 7.5)`, `0.01% Tween-20` (pre-incubated at `25 °C`, final `DMSO <= 1%`).
- **Substrates / Cofactor:** `150 µM NAD+` + `25 µM PGE2` (for $\text{IC}_{50}$). For $K_i$ and mode-of-inhibition determination, run a substrate-matrix titration varying `PGE2` (`5–40 µM`) and `NAD+` (`25–300 µM`) across 5–6 fixed inhibitor concentrations.
- **Detection & Readout:** Real-time kinetic fluorescence of **NADH** formation at **$\text{Ex}/\text{Em} = 340\text{ nm} / 485\text{ nm}$**, reading every `15–30 s` for `3 min` immediately upon `PGE2` addition to extract linear initial velocity ($v_0$).
- **Reference Control Inhibitor:** **`SW033291`** (`CAS 459147-39-8`, `CHEMBL4061483`; benchmark $\text{IC}_{50} \approx 0.7\text{–}2.2\text{ nM}$, $K_i \approx 0.1\text{ nM}$). Run 10-point 3-fold serial dilutions (`100 nM` down to `5 pM` for `SW033291`; `30 µM` or `10 µM` down to `0.5 nM` for `CHEMBL3310767`).
- **Plate QC (`Z'-factor`):** Target **$Z' \ge 0.5$** (published qHTS 15-PGDH assay achieved **$Z' = 0.86$**) using DMSO vehicle (max signal) vs `1 µM SW033291` (min/background control).

### B. Counter-Screens & Go/No-Go Wet-Lab Pitch
1. **Optical / Fluorescence Interference Check:** Measure compound absorbance/fluorescence quenching with exogenous `10–25 µM NADH` in enzyme-free buffer (`340/485 nm`).
2. **Detergent Aggregation Control:** Re-test active concentrations at `0.1%` vs `0.01% Tween-20` to exclude colloidal aggregation.
3. **Selectivity Counter-Screens:** Screen against human **mGlu5** (PAM/binding, given `2.57 µM` rat mGlu5 EC50) and an orthogonal NAD(P)+ oxidoreductase such as human **CBR1** (`CHEMBL5586`).
4. **Decision Gate:** Because `CHEMBL3310767` requires custom synthesis (`> 1 week`), **deprioritize synthesis unless alternative catalog analogs fail first**; if synthesized, advance to microsomal stability ($t_{1/2}$), $f_{u,p}$, and chiral separation **only if** 15-PGDH $\text{IC}_{50} \le 100\text{ nM}$ with $\ge 25\times$ selectivity over mGlu5.