<!-- task_key=synthesis_dossier:15pgdh_AI_DES_da3af841 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Tier 7 Synthesis & Translational Wet-Lab Dossier: `AI_DES_da3af841` (DESNAPHTYL-AMIDE-ACID)

**Candidate ID:** `15pgdh_AI_DES_da3af841` | **Target:** Human 15-PGDH (`HPGD`, UniProt `P15428`, ChEMBL `CHEMBL1293255`)
**SMILES:** `O=C(NC1CCN(c2cccc(C(F)(F)F)c2)C1)c1ccc(C(=O)O)cc1`
**IUPAC (derived):** 4-((1-(3-(trifluoromethyl)phenyl)pyrrolidin-3-yl)carbamoyl)benzoic acid
**Phase / Computational Status:** `AI Design` | Consensus Docking: **-9.756 kcal/mol** | MD Verdict: *Pending (`null`)*

---

## 1. CAS Verification & Commercial Sourcing (<= 1 Week Delivery Assessment)

* **Exact Molecule Registry Status:** `AI_DES_da3af841` is a *de novo* AI-designed entity with **no PubChem record** (pre-fetched PUG-REST `404 NotFound`; direct SMILES POST returned `CID: 0`), **no assigned CAS number**, and **no off-the-shelf catalog availability** at MedChemExpress, Selleckchem, Cayman, or Sigma-Aldrich. Closest indexed PubChem analogs (Tanimoto >= 85%, e.g. `CID 23660680`, `CID 23660841`, `CID 53323050`) are larger indoline-carboxamide benzoic acids (MW 468.5–486.5 Da, XLogP 5.2–5.3).
* **Sourcing Verdict (<= 1 Week):** **Direct <= 1 week delivery of the final product is NOT possible.** Obtain via **2-step on-demand synthesis** (custom CRO / Enamine-style synthesis: **2–4 weeks**, or **3–5 business days** in-house using stocked building blocks):
  1. **Amine Building Block (<= 1 week):** `1-(3-(trifluoromethyl)phenyl)pyrrolidin-3-amine` — **CAS `886506-75-8`** (PubChem `CID 23161766`, C11H13F3N2, MW 230.23 g/mol; stocked via Amfluoro, ChemPUR, CATO). *Note: contains a chiral center at C3 of pyrrolidine; prepare as racemate first, then resolve (R)/(S) enantiomers upon hit confirmation.*
  2. **Acyl Partner (<= 1 week):** `4-(methoxycarbonyl)benzoic acid` (monomethyl terephthalate) — **CAS `1679-64-7`** (PubChem `CID 15513`; broadly stocked at Sigma-Aldrich, TCI, Alfa Aesar).
  3. **2-Step Route:** Amide coupling (HATU/DIPEA, DMF, RT) followed by methyl ester saponification (LiOH, THF/H2O) and mild acidic workup to afford `AI_DES_da3af841` (C19H17F3N2O3, ~378.35 Da; target >= 95% purity by LC-MS/NMR, 10–20 mg).
* **Control Inhibitor Sourcing (<= 1 week):** **SW033291** (**CAS `459147-39-8`**, PubChem `CID 3337839`, ChEMBL `CHEMBL4061483`) is commercially stocked for <= 1 week delivery via MedChemExpress, Selleckchem, and Cayman Chemical.

---

## 2. Clinical PK/Dose & Unbound Cmax vs. IC50 Feasibility (Chronic vs. Pulse Regimen)

* **Data Gap:** Zero prior publications, PK, or clinical trials exist for `AI_DES_da3af841` (`pubmed_novelty: []`, `clinical_trials_count: 0`). Feasibility is anchored to preclinical **SW033291** and clinical **MF-300** (Epirium Bio oral 15-PGDH inhibitor).
* **Preclinical & Clinical Benchmarks:**
  * **SW033291 (`CHEMBL4061483`):** Biochemical `IC50` = **1.5–2.2 nM** (`Ki,app ~0.1 nM`; non-competitive vs. PGE2; PMID `26068857`, ChEMBL `CHEMBL4049436`), A549 cellular PGE2 elevation **1.9-fold at 20 nM**, poor aqueous solubility (`0.3 ug/mL` at pH 7, `alogp` 6.18), mouse liver S9 `t1/2` = **1.383 h**.
  * **MF-300 (Phase 1 SAD 75–800 mg / MAD 75–200 mg QD × 5d):** Rapid oral absorption (`Tmax` **1.17–2.58 h**), plasma `t1/2` **12.2–15.9 h** (QD-compatible), no DLTs/SAEs, and confirmed PD target engagement via increased urinary PGE2 and decreased urinary PGE-MUM.
* **PK & Unbound Cmax Feasibility for `AI_DES_da3af841`:**
  * *Physicochemical trade-off:* Replacing SW033291's neutral lipophilic thieno[2,3-b]pyridine (`alogp` 6.18) with a para-benzoic acid (`-COOH`) improves aqueous solubility and mitigates CYP/S9 clearance, but introduces **high plasma protein binding** (typical acidic `fu` ~`0.01–0.05`), potential **acyl-glucuronidation**, and lower passive permeability at pH 7.4.
  * *Unbound coverage target:* Assuming `fu = 0.02`, achieving `Cmax,u >= 2 × IC50` requires total plasma `Cmax >= 100 × IC50`. At a benchmark **biochemical `IC50 <= 50 nM`**, required total `Cmax` is **~5 uM (~1.9 ug/mL)**—feasible within a **50–200 mg oral dose** if `F >= 20%`. If `IC50 > 500 nM`, unbound exposure (`>50 uM` total) becomes translationally impractical.
* **Regimen Strategy (Pulse vs. Chronic):** **Pulse / intermittent regimen is strongly favored.** Preclinical regeneration studies (PMID `26068857`, PMID `33303683`) demonstrate that transient PGE2 elevation suffices to activate tissue/muscle regeneration, whereas chronic systemic 15-PGDH blockade risks sustained PGE2-driven vascular, GI, or proliferative liabilities. Target an intermittent/pulse PK profile (`t1/2` ~6–16 h) with urinary PGE2 / PGE-MUM PD monitoring.

---

## 3. Biochemical IC50 / Ki Assay Protocol & Wet-Lab Validation Pitch

### Assay Setup (384-Well Kinetic NAD+ Reduction)
* **Enzyme:** Recombinant human 15-PGDH (`P15428`, C-terminal 6xHis-tagged, *E. coli*, ChEMBL `CHEMBL4049436`; structural refs PDB `2GDZ`, `8CVN`, `8CWL`), **2–10 nM** final concentration (kept low to prevent tight-binding floor effects).
* **Assay Buffer:** 50 mM Tris-HCl (pH 7.5), 0.01% Tween-20, 1 mM DTT, 0.01% BSA, final DMSO `<= 1% v/v`.
* **Substrates:** **PGE2 (25 uM)** + **NAD+ (150 uM)**; incubate enzyme + compound for 15 min at 25 °C before substrate initiation.
* **Readout:** Kinetic NADH fluorescence (**Ex 340 nm / Em 460 nm**, 15 min linear window), or diaphorase/resazurin coupled readout (Ex 540 / Em 590 nm) if compound autofluorescence interferes.
* **Controls & QC:** Positive control **SW033291** (`CAS 459147-39-8`, 10-pt 3-fold series `10 uM -> 0.5 nM`; expected `IC50` ~1.5–2.2 nM); Vehicle (`1% DMSO`) = 100% activity; `1 uM` SW033291 / no-enzyme = 0% baseline. Plate acceptance: **Z'-factor >= 0.70** (literature qHTS benchmark `0.82–0.87`), S/B >= 5.

### Dose-Response, Ki Mode & Counter-Screens
1. **Primary IC50:** 10-point 3-fold titration of `AI_DES_da3af841` (`100 uM -> 5 nM`, n = 2–3).
2. **Ki & Modality (if IC50 < 1 uM):** 4×5 matrix varying `[PGE2]` (2.5–80 uM) and `[NAD+]` (25–400 uM) at `0, 0.5×, 1×, 2× IC50` to distinguish competitive (NAD+/PGE2 pocket) vs. non-competitive binding.
3. **Counter-Screens:** (a) Detergent-shift test (`0.01%` vs. `0.1%` Triton X-100) + NADH fluorescence quench check; (b) Selectivity against human **CBR1**, **AKR1C3**, and **LDH** (`> 20×` window); (c) Orthogonal **A549 cellular PGE2 ELISA** (IL-1beta-stimulated, 8 h, SW033291 `20 nM` control).

### Wet-Lab Go/No-Go Pitch
Synthesize 10–20 mg racemic `AI_DES_da3af841` via the 2-step route above (~$400–$800 reagent/CRO cost). **Go criteria** to advance to MD simulation, chiral separation, and Tier-8 ADME/PPB (`fu`, hepatocyte `t1/2`): biochemical `IC50 <= 500 nM` (stretch `<= 100 nM`), Hill slope `0.8–1.5`, detergent-insensitive, `> 20×` selectivity over CBR1/LDH, and `>= 1.5-fold` cellular PGE2 rescue at `<= 1 uM`.