<!-- task_key=synthesis_dossier:15pgdh_BROAD_02382 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: KD025 (Belumosudil) on 15-PGDH

**Candidate:** `15pgdh_BROAD_02382` (**KD025 / Belumosudil / SLx-2119**) | **Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15pgdh`)  
**In Silico Gate:** Consensus `-10.977 kcal/mol` | MD Verdict: `STABLE_BINDER` (mean RMSD `1.603 Å`) | **Clinical Maturity:** Phase 2 (and FDA-approved for cGVHD as Rezurock)  
**PubChem:** `CID 11950170` | **CAS:** `911417-87-3` | **MW:** `452.5 g/mol` | **XLogP:** `4.8` | **Rot. Bonds:** `7`  
**SMILES:** `CC(C)NC(=O)COc1cccc(-c2nc(Nc3ccc4n[nH]cc4c3)c3ccccc3n2)c1`

---

## 1. Chemical Sourcing & Catalog Availability (<= 1 Week Delivery)

KD025 (Belumosudil) is a well-characterized, commercially stocked small molecule with verified CAS **`911417-87-3`**, enabling immediate procurement without custom synthesis:

| Vendor | Catalog No. | Compound Name | Typical Dispatch |
| :--- | :--- | :--- | :--- |
| **MedChemExpress (MCE)** | `HY-15307` | Belumosudil (KD025) | In-stock (<= 1 week) |
| **Selleckchem** | `S7936` | Belumosudil (KD025) | In-stock (<= 1 week) |
| **Cayman Chemical** | `17055` | Belumosudil (KD025 / SLx-2119) | In-stock (<= 1 week) |

*Stock Preparation Note:* With `XLogP = 4.8`, prepare 10 mM DMSO stock solutions, verify solubility prior to serial dilution, and maintain final assay DMSO <= 0.5–1.0% (v/v) with non-ionic detergent (`0.01% Tween-20`) to prevent colloidal aggregation artifacts.

---

## 2. Clinical PK, Unbound Cmax & Translational Feasibility

Clinical pharmacokinetics for oral **belumosudil 200 mg QD** (Rezurock FDA label; clinical studies including `NCT02557139`, `NCT02852967`, `NCT04735822`, `NCT05996627`, `NCT05806749`; `PMID: 35339032`, `PMID: 40318736`):

- **Steady-State Total Cmax:** `2,390 ng/mL` (CV 44%), corresponding to **`5.28 µM`** (`5,282 nM` at `MW = 452.5 g/mol`).
- **Plasma Protein Binding:** `99.9%` bound to human serum albumin (`fu ≈ 0.001`) and `98.6%` bound to human alpha-1-acid glycoprotein (`fu ≈ 0.014`).
- **Estimated Unbound Cmax (`Cmax,u`):** **`~5.3 nM`** (using conservative albumin-driven `fu = 0.001`).
- **Elimination Half-Life (`t1/2`):** **`~19 hours`**.
- **Known Primary Target Potency:** Selective **ROCK2** inhibitor with `IC50 ≈ 100 nM` (`ROCK1 IC50 ≈ 3 µM`).

### Feasibility Assessment (Chronic vs. Pulse Regimen)
- **Potency Go/No-Go Threshold:** To achieve systemic target engagement (`Cmax,u / IC50 >= 1`) at the standard 200 mg QD dose, KD025 must inhibit recombinant 15-PGDH with a biochemical **`IC50 <= 5–10 nM`** (or low double-digit nanomolar if tissue accumulation or 200 mg BID dosing applies). If `IC50 > 50–100 nM`, systemic unbound plasma levels (`~5.3 nM`) will be sub-efficacious and **ROCK2 pharmacology (`IC50 ≈ 100 nM`) will dominate**.
- **Regimen Strategy:** Because `t1/2 ≈ 19 h` yields sustained exposure on daily dosing (`PMID: 40318736`), chronic 200 mg QD dosing is clinically tolerated in cGVHD. However, for pro-regenerative/anti-aging 15-PGDH indications, **intermittent/pulse dosing** (e.g., 2–3x/week or short cycles) or localized delivery is recommended to pulse PGE2 signaling for tissue repair while minimizing chronic ROCK2 co-inhibition and sustained PGE2 elevation risks.

---

## 3. Biochemical IC50 / Ki Wet-Lab Validation Protocol

### Primary Assay: Kinetic NADH Fluorescence (15-PGDH Oxidation)
15-PGDH catalyzes `PGE2 + NAD+ -> 15-keto-PGE2 + NADH + H+`, allowing real-time fluorometric readout of NADH formation.

- **Enzyme:** Recombinant human 15-PGDH (e.g., GST-tagged `15-PGDH`, titrated into the linear initial-velocity window).
- **Buffer:** `50 mM Tris-HCl (pH 7.5)` containing **`0.01% Tween-20`** (essential detergent control to suppress nonspecific hydrophobic aggregation at `XLogP = 4.8`).
- **Substrates / Cofactor:** **`20–25 µM PGE2`** and **`150 µM NAD+`** (fixed near/at saturating concentrations for IC50 determination; vary `[PGE2]` and `[NAD+]` across Km multiples for `Ki` and mechanism-of-inhibition mode).
- **Test Concentrations:** 10-point, 3-fold serial dilution of KD025 from `30 µM` down to `1.5 nM` (duplicate/triplicate wells, final `<= 0.5% DMSO`).
- **Reference Control Inhibitor:** **`SW033291`** (`Ki ≈ 0.1 nM`; expected `IC50 ≈ 1.5–1.6 nM` in NADH fluorescence assay, non-competitive vs. PGE2).
- **Readout & QC:** Continuous fluorescence kinetics at **`Ex 340 nm / Em 445–485 nm`** (e.g., EnVision/microplate reader). Plate acceptance requires **`Z'-factor > 0.6–0.8`** between `DMSO` vehicle and `SW033291` positive control wells.

### Orthogonal Confirmation & Counter-Screens
- **Orthogonal 15-PGDH Confirmation:** Re-test hits (`IC50 < 1 µM`) by **LC-MS/MS** quantification of `15-keto-PGE2` formation or radiometric `15(S)-[15-3H]PGE2` tritium-transfer (`SW033291 IC50 ~0.7 nM`) to exclude NADH fluorescence quenching/autofluorescence by the quinazoline-indazole scaffold.
- **Detergent Sensitivity Check:** Repeat IC50 at `0.001%` vs. `0.05%` Triton X-100/Tween-20; `>3-fold` right-shift indicates colloidal aggregation.
- **Selectivity Counter-Screen:** Run parallel biochemical **ROCK2** (`expected IC50 ≈ 100 nM`) and **ROCK1** (`expected IC50 ≈ 3 µM`) kinase assays to establish the `ROCK2 / 15-PGDH` selectivity index (`SI`). **Advancement Pitch:** Proceed to cellular PGE2 accumulation and in vivo pulse-PK/PD studies only if 15-PGDH `IC50 <= 10 nM` (`SI` vs. ROCK2 `>= 10x`) or if structure-activity modification decouples 15-PGDH binding from ROCK2 inhibition.