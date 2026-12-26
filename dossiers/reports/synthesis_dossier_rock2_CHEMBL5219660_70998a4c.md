<!-- task_key=synthesis_dossier:rock2_CHEMBL5219660 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Synthesis Dossier: JT-001 (`CHEMBL5219660`) for ROCK2

**Candidate:** `rock2_CHEMBL5219660` | **Target:** Rho-associated protein kinase 2 (`ROCK2`)  
**In Silico Profile:** Consensus `-10.389 kcal/mol` | MD Verdict: `STABLE_BINDER` | Mean MD RMSD: `1.802 Å`  
**Chemical Identity:** `JT001` / `NLRP3-IN-19` | **CAS:** `2238819-65-1` | **PubChem CID:** `135240787` | **MW:** `402.47 g/mol` (`XLogP = 3`, `3` rotatable bonds)  
**SMILES:** `O=C(Nc1c2c(cc3c1CCC3)CCC2)NS(=O)(=O)c1cnn2c1OCCC2`

---

## 1. Critical Registry & Code-Name Collision Alert

> **IMPORTANT:** The `"Phase 3"` tag and all 5 pre-fetched ClinicalTrials.gov records for `"JT-001"` are **code-name collisions** and do **not** represent `CHEMBL5219660` (CAS `2238819-65-1`):
> - `NCT05355077`, `NCT06093230`, `NCT05279235` (Phase 3), and `NCT06093308` (Shanghai Vinnerna Biosciences) evaluate **Deuremidevir / VV116** (`JT001`), an oral deuterated remdesivir-lineage nucleoside analog for COVID-19.
> - `NCT06165965` (Jeil Pharmaceutical) evaluates an unrelated **SGLT2 dual inhibitor** (`JT-001`).
>
> **Actual Lineage:** `CHEMBL5219660` (CAS `2238819-65-1`, `NLRP3-IN-19`) is a pyrazolo[5,1-b][1,3]oxazine-3-sulfonylurea **NLRP3 inflammasome inhibitor** from the Jecure Therapeutics / Genentech discovery lineage. **Do not use VV116 human PK or Phase 3 safety assumptions for this chemotype.**

---

## 2. Verified CAS & Commercial Vendor Sourcing (<= 1 Week Delivery)

No custom synthesis is required; `CAS 2238819-65-1` is stocked off-the-shelf by major screening vendors (typical US/EU dispatch in 1–5 business days when in regional stock):

| Vendor | Catalog ID | Synonym Listed | Sourcing Notes |
| :--- | :--- | :--- | :--- |
| **MedChemExpress (MCE)** | `HY-156034` | JT001; NLRP3-IN-19 | Primary recommended source (1–50 mg packs; typical <= 1 wk delivery) |
| **TargetMol** | `T79695` | JT001 | Secondary US/global catalog source |
| **ChemScene** | `CS-0891213` | JT001 (PubChem SID syn.) | Alternate reagent supplier |
| **AdooQ BioScience / Ambeed** | `DA-56204` / `A35579` | NLRP3-IN-19 | Backup building-block/reagent suppliers |

**Procurement QC Gate:** Because some catalogs also list VV116 under `"JT001"`, purchase orders **must specify `CAS 2238819-65-1` and `MW 402.47`** and require vendor COA confirming **>= 98% HPLC purity** and **1H-NMR / LC-MS** matching `C19H22N4O4S`. Confirm DMSO stock solubility (`10 mM` target; aqueous kinetic solubility in ChEMBL `CHEMBL2362975` is `102,000 nM` = `102 µM`).

---

## 3. Clinical PK/Dose & Unbound Cmax vs. IC50 Feasibility (Chronic vs. Pulse)

- **Experimental ChEMBL Bioactivity (`CHEMBL5219660`):**
  - Primary target **NLRP3** (`CHEMBL1741208`): `IC50 = 63.0 nM` (`pChEMBL = 7.20`) and `1,210.0 nM` (`pChEMBL = 5.92`); `IC90 = 6,490.0 nM`.
  - Acute hepatocyte cytotoxicity (`CHEMBL613690`): `IC50 > 100,000 nM`.
  - **ROCK2:** No prior experimental biochemical `IC50`/`Ki` in ChEMBL (repurposing hypothesis driven by `-10.389 kcal/mol` consensus docking and `1.802 Å` MD stability).
- **Translational PK & DILI Feasibility:**
  - Human PK for CAS `2238819-65-1` itself is absent from public ClinicalTrials.gov records. In the related Jecure/Genentech NLRP3 sulfonylurea clinical asset (**GDC-2394**), Phase 1 SAD/MAD dosing achieved rapid oral absorption and `t1/2 = 4.1–8.6 h` with near-complete IL-1β/IL-18 PD suppression, **but clinical development was halted due to Grade 4 drug-induced liver injury (DILI)** in healthy volunteers.
  - Furthermore, aryl sulfonylureas (`XLogP = 3`) commonly exhibit high plasma protein binding (`f_u` typically low), constraining achievable unbound plasma `Cmax,u`.
- **Regimen Implication (Pulse vs. Chronic):**
  - **Chronic systemic dosing** is **high-risk** unless biochemical `ROCK2 IC50` is **<= 100–300 nM** (competitive with `NLRP3 IC50 = 63 nM`) *and* DILI/reactive-metabolite flags are cleared.
  - **Pulse / intermittent or localized delivery** is strongly preferred if `ROCK2 IC50` falls in the `0.1–1.0 µM` window, minimizing cumulative hepatic exposure while testing transient ROCK2/NLRP3 dual pharmacology.

---

## 4. Biochemical IC50 / Ki Assay Protocol & Wet-Lab Validation Pitch

### A. Primary ROCK2 Biochemical Assay (384-Well ADP-Glo or TR-FRET)
- **Enzyme:** Recombinant active human **ROCK2** catalytic domain (e.g., residues 1–552), `1–5 nM` final.
- **Substrate & ATP:** Myosin Light Chain (MLC) or S6 peptide substrate (`20–50 µM`) + ATP at apparent `Km` (`10 µM` standard; ROCK2 `Km,ATP` range `10–50 µM`).
- **Assay Buffer:** `25–40 mM` Tris-HCl or MOPS (`pH 7.5`), `10–20 mM MgCl2`, `1–2 mM DTT`, `0.1 mg/mL BSA` (or `0.01% Triton X-100`), final `<= 1%` DMSO, `10 µL` total volume.
- **Dose-Response & Incubation:** 10-point, 3-fold serial dilution from **`30 µM` down to `1.5 nM`** (or `10 µM` top; stays well below the `102 µM` ChEMBL solubility ceiling). Pre-incubate enzyme + compound **15–30 min at 22–25 °C**, initiate with ATP/substrate, react **45–60 min**, detect via ADP-Glo luminescence or Lance/TR-FRET phospho-antibody.
- **Reference Positive Controls (ROCK2 Benchmarks):**
  1. **Belumosudil (KD025)** — ROCK2-selective ATP-competitive benchmark (`IC50 ~60–105 nM`, `Ki ~41 nM`).
  2. **Y-27632** — Pan-ROCK benchmark (`ROCK2 IC50 ~140–300 nM`, `Ki ~300 nM`).
- **Ki & Mechanism Follow-Up:** Fit 4-parameter logistic `IC50`; calculate apparent `Ki = IC50 / (1 + [ATP]/Km)`. If `JT001` (`2238819-65-1`) yields `IC50 <= 1 µM`, repeat at `0.5×`, `1×`, and `10× Km,ATP` (`5, 10, 100 µM` ATP) to confirm ATP-competitive vs. allosteric binding.
- **Plate QC & Acceptance:** `Z'-factor >= 0.5` (target `>= 0.7`), `S/B >= 5`, reference `IC50` within 2-fold of benchmark (`KD025 ~60–105 nM`), Hill slope `0.8–1.5`, replicate `CV < 10%`.

### B. Required Counter-Screens & Translational Go/No-Go Gate
1. **ROCK1 Isoform Selectivity:** Parallel **ROCK1** kinase `IC50` under identical `Km,ATP` conditions (`KD025` benchmark is ROCK2-selective; pan-ROCK inhibition carries systemic hypotension/vasodilation liability).
2. **Primary-Target Counter-Screen (NLRP3):** Benchmark **NLRP3 inflammasome inhibition** (`CHEMBL1741208`, `IC50 = 63 nM`) in LPS + nigericin-stimulated THP-1/PBMC IL-1β release (`10 µM` down to `0.5 nM`) alongside cellular ROCK2 `p-MYPT1 (Thr696/Thr853)` Western/HTRF.
3. **DILI & Exposure Triage (only if `ROCK2 IC50 <= 500 nM`):** Human hepatocyte 72 h viability + GSH reactive-metabolite trapping (addressing the Jecure/Genentech sulfonylurea Grade 4 DILI risk) and human plasma `f_u` (rapid equilibrium dialysis).

**Wet-Lab Pitch:** Order `5–10 mg` of `HY-156034` (`CAS 2238819-65-1`, verify `MW 402.47`) to run a low-cost **tier-1 10-point ROCK2 vs. ROCK1 ADP-Glo screen** head-to-head against **Belumosudil (KD025)** and **Y-27632**. **Go criterion:** `ROCK2 IC50 <= 500 nM` with clean Hill slope (`0.8–1.5`) and `>= 5-fold` ROCK2/ROCK1 selectivity, justifying NLRP3 counter-screening (`p-MYPT1` vs. `IL-1β`) and reactive-metabolite/DILI profiling for a pulse dual-target hypothesis; **No-Go criterion:** `ROCK2 IC50 > 5 µM`.