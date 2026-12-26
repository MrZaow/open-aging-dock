<!-- task_key=synthesis_dossier:15pgdh_CHEMBL4435421 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Translational Synthesis Dossier: `15pgdh_CHEMBL4435421`

## 1. Candidate Identity & Computational Summary
- **Candidate / ChEMBL ID:** `CHEMBL4435421` (Target: `15pgdh` — 15-Hydroxyprostaglandin dehydrogenase [NAD(+)], `15-PGDH`)
- **PubChem CID:** `4440850` | **InChIKey:** `ZEAZYZJHBHLZMU-UHFFFAOYSA-N`
- **IUPAC Name:** `N-[3-(trifluoromethyl)phenyl]-1,3-benzoxazol-2-amine`
- **SMILES:** `FC(F)(F)c1cccc(Nc2nc3ccccc3o2)c1`
- **Physicochemical Profile:** Formula `C14H9F3N2O`, MW `278.23 g/mol`, ChEMBL ALogP `4.59` (PubChem XLogP `4.3`), TPSA `38.06 Å²` (`38.1 Å²`), HBD `1`, HBA `3` (ChEMBL).
- **In Silico Prioritization:** Consensus docking score `-9.95 kcal/mol`, MD verdict `STABLE_BINDER`, mean MD RMSD `1.688 Å`.

---

## 2. CAS Verification & Commercial Vendor Sourcing (<= 1 Week Gate)
- **CAS Registry Number:** **No CAS number is registered or indexed** in PubChem (`CID 4440850`, PUG View `CAS` lookup returned `404 NotFound`; 0/7 synonyms match a CAS format) or ChEMBL (`CHEMBL4435421`).
- **Standard Tool-Compound Vendors (MedChemExpress, Selleckchem, Cayman, Sigma-Aldrich):** **Not listed** in PubChem vendor records or public catalogs for those four suppliers.
- **Verified Chemical Vendor & Screening Catalogs (PubChem Categories):**
  - **Enamine (Active Chemical Vendor):** Catalog ID `Z55889541` (`SID 479314200`, `https://www.enaminestore.com/catalog/Z55889541`).
  - **Legacy / Aggregator Cross-References:** `ABI Chem` (`AC1NBC00`), `Aurora Fine Chemicals LLC` (`A30.252.366`), `labseeker` (`SC-56896`), `Molecule Market` (`2002611`), `ZINC` (`ZINC5694713`), Scripps MLPCN (`SR-01000046405-1`), SureChEMBL (`SCHEMBL11377043`), Wikidata (`Q107891709`), Nikkaji (`J3.568.848J`).
- **Sourcing Recommendation:** **<= 1 week delivery is NOT automatically confirmed** via MCE/Selleck/Cayman/Sigma. Request immediate stock/lead-time confirmation from **Enamine** for `Z55889541` (in-stock building-block/screening stock vs make-on-demand). If lead time exceeds 1–2 weeks, execute a 1-step synthesis from commercially commodity precursors (`2-chlorobenzo[d]oxazole` + `3-(trifluoromethyl)aniline`) with LC-MS/NMR QC (>= 95% purity).

---

## 3. Clinical PK / Dose & Unbound $C_{\max}$ vs $\mathrm{IC}_{50}$ Feasibility
- **Clinical & Literature Status:** Preclinical screening compound (`max_phase: null`, `0` ClinicalTrials.gov entries, `0` PubMed PK/safety records).
- **Existing Bioactivity:** Only 1 ChEMBL activity record (`CHEMBL4430641`, target `CHEMBL612545`, PMID `27614916` / DOI `10.1016/j.bmc.2016.08.061`): weak inhibition of baker's yeast $\alpha$-glucosidase (`IC50 = 120,240 nM` = `120.2 µM`). **No 15-PGDH biochemical or cellular $\mathrm{IC}_{50}$ has been measured yet.**
- **Feasibility & Regimen Assessment (Pulse vs Chronic):**
  - Because `CHEMBL4435421` has high lipophilicity (`ALogP 4.59`) and low polar surface area (`TPSA 38.1 Å²`), it is expected to exhibit **high plasma protein binding** (low unbound fraction $f_{u,p}$), **moderate-to-low kinetic aqueous solubility** (precipitation risk above ~50–100 µM), and **CNS/tissue permeability** (`TPSA < 60 Å²`).
  - **Target Potency Gate:** Without a measured 15-PGDH $\mathrm{IC}_{50}$ or animal PK, $C_{\max,u} / \mathrm{IC}_{50} \ge 1$ cannot yet be established. For translational feasibility under a **pulse regimen** (preferred for 15-PGDH inhibition to transiently elevate $\mathrm{PGE}_2$ for tissue regeneration while minimizing chronic $\mathrm{PGE}_2$-associated inflammatory/pro-tumorigenic risk), the primary assay must demonstrate biochemical potency ideally **$\mathrm{IC}_{50} \le 100\text{ nM}$** (or a clear sub-micromolar SAR starting point for optimization) before advancing to mouse microsomal stability, plasma protein binding ($f_{u,p}$), and single-dose PK.

---

## 4. Wet-Lab Biochemical $\mathrm{IC}_{50}$ / $K_i$ Validation Protocol
**Pitch:** Validate whether MD-stabilized `CHEMBL4435421` (`-9.95 kcal/mol`, `1.688 Å` RMSD) functionally inhibits human 15-PGDH in a standardized kinetic NADH-fluorescence assay benchmarked head-to-head against **SW033291**.

### Assay Setup (384-Well Plate, 25 °C)
- **Enzyme:** Recombinant human 15-PGDH (`HPGD`), `5 nM` final concentration.
- **Buffer:** `50 mM Tris-HCl (pH 7.5)` + `0.01% Tween-20` (detergent required to suppress colloidal aggregation of lipophilic `ALogP 4.59` test article); final `DMSO <= 1% v/v`.
- **Cofactor & Substrate:** `150 µM NAD+` + `20–25 µM PGE2`.
- **Test Compound Titration:** `CHEMBL4435421` (Enamine `Z55889541`), 10-point 3-fold serial dilution from `100 µM` down to `5.1 nM` (in triplicate), pre-incubated with enzyme + `NAD+` for `15 min` prior to `PGE2` addition. Include visual/nephelometric check at `33 µM` and `100 µM` for precipitation.
- **Positive Control (Reference Inhibitor):** **SW033291** (10-point 3-fold curve from `1 µM` down to `0.05 nM`; literature benchmark: fluorescence $\mathrm{IC}_{50} \approx 1.6\text{ nM}$, radiometric $\mathrm{IC}_{50} \approx 0.7\text{ nM}$, $K_i \approx 0.1\text{ nM}$, non-competitive vs $\mathrm{PGE}_2$).
- **Detection & Readout:** Kinetic measurement of generated `NADH` fluorescence at **`Ex/Em = 340/485 nm`** every `30 s` for `3–5 min`; calculate initial linear velocity ($\Delta\text{RFU}/\min$) and fit 4-parameter logistic $\mathrm{IC}_{50}$.
- **Plate QC (`Z'-factor`):** High control (`1% DMSO` + enzyme + `NAD+`/`PGE2`) vs Low control (no enzyme or `1 µM` SW033291); accept plate only if **$Z' \ge 0.5$** (target $\ge 0.7$) and Signal/Background $\ge 3$.
- **$K_i$ & Mechanism Follow-Up (if $\mathrm{IC}_{50} < 10\text{ }\mu\text{M}$):** Run a 5x4 concentration matrix varying `PGE2` (`2.5–40 µM`) and `NAD+` (`25–400 µM`) across 5 inhibitor concentrations (`0.25x` to `4x IC50`) to derive $K_i$ and mode of inhibition (competitive vs non-competitive).

### Mandatory Counter-Screens & Go/No-Go Gates
1. **Optical / NADH Interference Counter-Screen:** Incubate `CHEMBL4435421` (`0.1–100 µM`) with buffer + `10 µM NADH` (no enzyme) at `340/485 nm` to rule out inner-filter quenching or compound autofluorescence.
2. **Aggregation Counter-Screen:** Compare $\mathrm{IC}_{50}$ at `0.01%` vs `0.05%` Tween-20 (or `0.1 mg/mL` BSA); a $>3$-fold potency loss indicates non-specific aggregation.
3. **Orthogonal Confirmation:** If primary $\mathrm{IC}_{50} < 10\text{ }\mu\text{M}$, confirm inhibition via LC-MS/MS direct quantification of `15-keto-PGE2` product formation.
4. **Selectivity Counter-Screen:** Test against an unrelated $\mathrm{NAD}^+$-dependent dehydrogenase (e.g., human LDH) to exclude pan-cofactor interference, and note weak known $\alpha$-glucosidase activity (`120.2 µM`, PMID `27614916`).
5. **Go/No-Go Decision:** **Advance** to cellular $\mathrm{PGE}_2$ rescue and mouse microsomal stability/PK if biochemical $\mathrm{IC}_{50} \le 1\text{ }\mu\text{M}$ (with clean counter-screens); **Deprioritize** if $\mathrm{IC}_{50} > 30\text{ }\mu\text{M}$ or aggregation-driven.