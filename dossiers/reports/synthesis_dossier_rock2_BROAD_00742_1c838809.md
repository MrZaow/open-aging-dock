<!-- task_key=synthesis_dossier:rock2_BROAD_00742 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 7 Synthesis Dossier: BMS-626529 (`rock2_BROAD_00742`)

**Candidate:** BMS-626529 (Temsavir; `BROAD_00742`) | **Target:** Human ROCK2 (`CHEMBL2973`; UniProt `O75116`) | **Docking / MD:** `-10.004 kcal/mol` / `STABLE_BINDER` (mean RMSD `1.388 Å`) | **Verdict:** `SYNTHESIS_READY` (wet-lab biochemical validation ready; direct clinical repurposing gated on `IC50 ≤ 30–300 nM`).

> **Regulatory Note:** The task record lists `Phase 3` (reflecting the BRIGHTE trial, `NCT02362503`), and ChEMBL tags active moiety temsavir (`CHEMBL3301620`) as `max_phase: 2.0`. In reality, its oral phosphonooxymethyl prodrug **fostemsavir** (`CHEMBL3301594`) / **fostemsavir tromethamine** (`CHEMBL3301598`, **Rukobia**) is **max_phase: 4.0** — **FDA-approved (July 2, 2020)** and **EMA-approved (February 4, 2021)** for heavily treatment-experienced adults with multidrug-resistant HIV-1 (`PMID: 32212519`).

---

## 1. Chemical Identity, Physicochemical Profile & Commercial Sourcing

**Do NOT order the prodrug (fostemsavir) for cell-free enzyme assays** — fostemsavir requires intestinal alkaline phosphatase cleavage to liberate active **temsavir (BMS-626529)** and carries a polar phosphate group (`TPSA 182.21 Å²`, 2 Ro5 violations) incompatible with the docked pose. Source **free-base BMS-626529**.

| Property | Verified Value | Source / Verification |
| :--- | :--- | :--- |
| **Preferred Name / Synonyms** | Temsavir / BMS-626529 (`BROAD_00742`) | `CHEMBL3301620` |
| **CAS Number (Free Base)** | **`701213-36-7`** | Cayman `18413`; Selleckchem `S6625`; MCE `HY-15440` |
| **Salt Form** | Free base (neutral 4-methoxy-6-azaindole-3-glyoxamide) | Vendors; `CHEMBL3301620` |
| **Formula / MW** | `C24H23N7O4` / `473.49 g/mol` (vendors: `473.48`) | `CHEMBL3301620`; Selleckchem |
| **InChIKey** | `QRPZBKAMSFHVRW-UHFFFAOYSA-N` | `CHEMBL3301620` |
| **SMILES (verified match)** | `COc1cnc(-n2cnc(C)n2)c2[nH]cc(C(=O)C(=O)N3CCN(C(=O)c4ccccc4)CC3)c12` | Matches task JSON & `CHEMBL3301620` |
| **aLogP / TPSA / QED** | `1.63` / `126.31 Å²` / `0.34` | `CHEMBL3301620` |
| **HBD / HBA / RotB / Ro5** | `1` / `8` / `5` / `0` violations | `CHEMBL3301620` |
| **Aqueous Solubility** | **`22.0 µg/mL` (`46.5 µM`)** crystalline, pH 5.7 & pH 7.4; `50 µg/mL` pH 1; `70 µg/mL` pH 10; `100 µM` (5% DMSO, pH 7.4); `147 µg/mL` thermodynamic | `CHEMBL3745674` (`PMID: 26584882`); `CHEMBL4033779` (`PMID: 29271653`); `CHEMBL4130629` (`PMID: 29920093`); `CHEMBL4715822` (`PMID: 29860061`); `CHEMBL5120754` (`PMID: 35033884`) |
| **DMSO Solubility** | `≥16.67 mg/mL` (`~35.2 mM`, MCE); `~2 mg/mL` w/ warming/sonication (Sigma); practically insoluble in water/EtOH | MCE `HY-15440`; Sigma-Aldrich; Selleckchem |
| **Dry Storage** | Powder at `-20 °C` (up to 2 years); aliquot `10 mM` DMSO stock at `-80 °C` | DC Chemicals / vendor specs |

### Verified Vendor Catalog Sourcing (≤ 1 Week Delivery Target)

| Vendor | Catalog # | Form / Purity Spec | Typical Dispatch (In-Stock) | Procurement Action |
| :--- | :--- | :--- | :--- | :--- |
| **MedChemExpress (MCE)** | `HY-15440` (`HY-15440R` std.) | Free base; `≥98.70%` | Within 24 h (1–3 bus. days hubs) | **Primary pick** — order 10 mg; request live quote & CoA |
| **Selleckchem** | `S6625` | Free base; `≥99.58%` (batch) | Within 24 h (~2–3 bus. days) | **Backup pick** — order 5–10 mg if MCE backordered |
| **Cayman Chemical** | `Item No. 18413` | Free base; `≥98%` | Portal stock check | Alternate North America / EU academic vendor |
| **Sigma-Aldrich** | CAS `701213-36-7` | Free base | Variable (hub-dependent; 1–14 d) | Only if local warehouse shows immediate stock |

*Pricing note:* MCE, Selleckchem, and Cayman gate live institutional pack pricing behind portal login; confirm batch HPLC/LC-MS CoA (`≥98%`), residual water, and in-stock flag before issuing PO. For **positive controls** (order simultaneously): **Belumosudil (KD025)** free base (CAS `911417-87-3`; MCE `HY-15307`, Selleckchem `S7936`) and **Y-27632** (CAS `129830-38-2`).

---

## 2. Novelty & Prior Bioactivity Audit

- **True Repurposing Novelty:** Across **171 ChEMBL bioactivities** for `CHEMBL3301620`, **zero (`0/171`) involve ROCK2 (`CHEMBL2973`), ROCK1 (`CHEMBL3231`), or any human protein kinase**. EuropePMC returns only 2 hits for `(BMS-626529 OR temsavir) AND (ROCK2 OR ROCK1)` — notably `PMID: 33161343` (*Bioorg Med Chem* 2020), a scaffold review that discusses temsavir and azaindole ROCK inhibitors in separate sections without testing temsavir on ROCK2.
- **Structural Hypothesis:** BMS-626529 bears a **4-methoxy-6-azaindole (`1H-pyrrolo[2,3-c]pyridine`)** core linked at C3 to a ketoamide/benzoylpiperazine (`C(=O)C(=O)N3CCN(C(=O)Ph)CC3`) and at C7 to a 3-methyl-1,2,4-triazole. The azaindole `NH`/`N6` system can plausibly engage the ROCK2 ATP-binding hinge (kinase domain `92–354`, active site `Asp214`, UniProt `O75116`; reference crystal structures `7JNT` 2.21 Å, `7JOV` 2.59 Å, `6P5M` 2.65 Å, `4L6Q` 2.79 Å). However, the bulky **C7 triazole and C3 glyoxamide-benzoylpiperazine** were evolved for HIV-1 gp120's Phe43 cavity (`Kd = 0.83 nM`, `t1/2,diss = 7.63 h`, `PMID: 29271653`; HIV-1 BaL `EC50 = 1.7 nM`, `PMID: 26116177`), creating non-trivial steric risk in the narrow AGC-kinase pocket. Treat this strictly as a **high-novelty, moderate-prior** experimental test.

---

## 3. Clinical PK, Free-Concentration Math & Regimen Feasibility

**Approved Regimen:** Fostemsavir tromethamine **600 mg ER tablet PO BID** (molar equivalent `600 × 473.49 / 704.63 = 403.2 mg` free temsavir per dose; prodrug-to-drug MW ratio `0.672`). Eliminated primarily via **esterase hydrolysis (`36.1%`)** and **CYP3A4 oxidation (`21.2%`)**; no dose adjustment needed for mild–severe renal (incl. hemodialysis) or hepatic (Child-Pugh A–C) impairment (`NCT02674581`, `NCT02467335`; FDA/EMA labels).

| PK Parameter (600 mg BID Steady-State, PopPK) | Total Value (ng/mL or unit) | Total Molar (`MW 473.49`) | Unbound (`fu = 0.116`, HIV-1) | Unbound (`fu = 0.185`, ED ref.) |
| :--- | :--- | :--- | :--- | :--- |
| **`Cmax,ss`** (geom. mean; CV `39.9%`) | **`1,770 ng/mL`** | **`3.74 µM` (`3,738 nM`)** | **`0.434 µM` (`434 nM`)** | `0.692 µM` (`692 nM`) |
| **`AUCτ` (12 h)** (CV `46.4%`) / **`Cavg,ss`** | `12,900 ng·h/mL` / `1,075 ng/mL` | `27.2 µM·h` / `2.27 µM` | `3.16 µM·h` / `263 nM` | `5.04 µM·h` / `420 nM` |
| **`C12` / `Ctrough,ss`** (CV `81.5%`) | **`478 ng/mL`** | **`1.01 µM` (`1,010 nM`)** | **`0.117 µM` (`117 nM`)** | `0.187 µM` (`187 nM`) |
| **QTcF Safe Cap (`ΔΔQTcF` upper 90% CI ≤ 10 ms)** | **`7,500 ng/mL`** (`4.24× Cmax`) | **`15.84 µM`** | **`1.84 µM` (`1,837 nM`)** | `2.93 µM` |
| **Other Clinical PK** | `Tmax ~2 h`; `t1/2 ~11 h`; `Vss/F ~29.5 L`; `CL/F 66.4–66.6 L/h`; PPB `88.4%` (HSA; healthy `fu 0.12–0.18`) | — | — | `CHEMBL4007461` (`fu=0.185`); `CHEMBL4715822` (`fu=0.131`) |

*Clinical sources:* Rukobia FDA Label & EMA EPAR; `PMID: 26902761` (PopPK dose selection); `PMID: 22896665` (Phase 1/2a PD/PK); `PMID: 23681563` (ER formulation); `PMID: 32027457` (TQT exposure–response); completed Phase 1 studies `NCT02277600`, `NCT02138084`, `NCT02859259`, `NCT02164045`.

### Unbound `Cmax,u / IC50` & Fractional Target Occupancy (`Occ = [C]u / ([C]u + IC50)`)

| Hypothetical Biochemical `IC50` | `Cmax,u / IC50` (`434 nM`) | Occ. @ `Cmax,u` | `Ctrough,u / IC50` (`117 nM`) | Occ. @ `Ctrough,u` | QTc-Cap `Cu / IC50` (`1,837 nM`) | Translational Assessment |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`50 nM`** | `8.67×` | `89.7%` | `2.34×` | `70.1%` | `36.8×` | Strong chronic target coverage |
| **`100 nM`** | `4.34×` | `81.3%` | `1.17×` | `53.9%` | `18.4×` | Viable *only* if non-competitive / slow `koff` |
| **`300 nM`** | `1.45×` | `59.1%` | `0.39×` | `28.1%` | `6.12×` | Marginal peak-only (pulse) exposure |
| **`500 nM`** | `0.87×` | `46.4%` | `0.23×` | `19.0%` | `3.67×` | Sub-therapeutic at approved dose |
| **`1,000 nM`** | `0.43×` | `30.2%` | `0.12×` | `10.5%` | `1.84×` | Insufficient; medchem hit-to-lead only |
| **`3,000–10,000 nM`** | `0.04–0.14×` | `4.2–12.6%` | `0.01–0.04×` | `1.2–3.8%` | `0.18–0.61×` | Inactive in vivo (even at QTc ceiling) |

> **Critical Cheng–Prusoff Cellular ATP Shift:** If temsavir is **ATP-competitive**, intracellular `[ATP] ≈ 1 mM` right-shifts apparent cellular `IC50` relative to a biochemical assay run at `[ATP] = Km` by **`(1 + 1000/Km) / 2`**: **`50.5×`** for `Km,ATP = 10 µM` (`25.5×` at `20 µM`, `10.5×` at `50 µM`). Thus, **≥50% *cellular* ROCK2 occupancy at `Cmax,u = 434 nM` requires biochemical `Ki ≤ 8.6–17 nM` (or `IC50 ≤ 17–34 nM` at `Km`)**, unless inhibition is allosteric / ATP-non-competitive.

**Chronic vs Pulse Feasibility:** Approved `600 mg BID` ER achieves a narrow peak-to-trough ratio (`3.7×`) suitable for **chronic dosing** only if `IC50 ≤ 30 nM` (ATP-competitive) or `≤ 100 nM` (non-competitive). High-dose **pulse escalation is blocked by QTc risk**: `2,400 mg BID` pushed the upper 90% CI of `ΔΔQTcF` to **`13.2 ms`** (>10 ms ICH E14 threshold; `PMID: 32027457`), capping safe plasma levels at `7,500 ng/mL` (`4.24×` therapeutic `Cmax`). Moreover, `t1/2 ~11 h` precludes ultra-short senolytic-style pulse exposure.

---

## 4. ADME, Safety & DDI Liabilities

- **Permeability / Efflux:** Caco-2 `Papp A→B = 7.62–9.27 × 10⁻⁶ cm/s`, `B→A = 32.0–37.4 × 10⁻⁶ cm/s`, **efflux ratio `3.46–4.91`** — drops to **`1.69` with verapamil** (`CHEMBL4007461`, `PMID: 28266845`; `CHEMBL4715822`, `PMID: 29860061`). Active **P-gp efflux** may limit CNS penetration (relevant for neurodegeneration) and lower free intracellular concentration.
- **Cardiac / Cytotoxicity:** hERG (`KCNH2`, `CHEMBL240`) whole-cell patch clamp `IC50 = 21.9 µM` (`CHEMBL4715822`) → **`50.5×` margin over `Cmax,u` (`0.434 µM`)** and `5.9×` over total `Cmax` (`3.74 µM`). Broad human cytotoxicity `CC50 > 200 µM` (HEK293, HeLa, HepG2, MT2, HCT-116, MCF7, SK-N-MC, HOS, NCI-H292, HEp-2) and `192 µM` in PBMCs (`CHEMBL4033779`, `PMID: 29271653`).
- **Metabolism & DDIs (Aging Polypharmacy Risk):** Minimal direct CYP inhibition (`CYP1A2/2B6/2C8/2C9/2C19/2D6/3A4 IC50 ≥ 25 µM`, `CHEMBL4715822`), but **strong CYP3A inducers are contraindicated** (rifampin lowers temsavir `AUC` by **`82%`** / `Cmax` by `76%`). Temsavir inhibits **OATP1B1/3 & BCRP** → raises **rosuvastatin `AUC 1.69×` (`Cmax 1.78×`)**, requiring lowest starting statin doses in older patients.

---

## 5. Actionable Wet-Lab Biochemical `IC50` / `Ki` Protocol

### Primary Screening Assay (Low-Artifact Luminescent or TR-FRET)

| Parameter | Specification |
| :--- | :--- |
| **Platform** | **Primary:** Promega **ADP-Glo™** (luminescent) *or* Revvity **HTRF® KinEASE-STK** (TR-FRET; preferred if checking fluorescence). **Orthogonal gold standard:** `[γ-33P]-ATP` filter-binding (Reaction Biology) |
| **Enzyme Construct** | Active recombinant human **ROCK2** catalytic domain (`O75116`, Sf9/baculovirus, e.g. aa `5–554` / `6–553` / `18–417` covering kinase core `92–354` + AGC-tail `357–425`; Carna, SignalChem, or Thermo), `2–10 nM` titrated to `<10%` substrate conversion (linear initial velocity) |
| **Substrate & ATP** | **Long S6 / S6K peptide** (`20–30 µM`) in primary assay; **MYPT1** (Thr696/Thr853) in orthogonal assay. **ATP = `10 µM`** (within reported ROCK2 `Km,ATP ~2.75–30 µM`); pre-measure lot-specific `Km,ATP` via 6-point ATP curve (`1–200 µM`) |
| **Assay Buffer** | `50 mM Tris-HCl pH 7.5`, `10 mM MgCl2`, `1 mM EGTA`, `2 mM DTT`, **`0.01% (v/v) Triton X-100`** (anti-aggregation), `0.01% BSA` (minimal to avoid protein sequestration), `1% (v/v)` final DMSO |
| **Reaction Format** | 384-well white low-volume plate (`10 µL` reaction); `10 min` compound+enzyme pre-incubation at `25 °C` → initiate w/ ATP+substrate → `30–60 min` at `25 °C` → stop/develop per kit; read luminescence / `665/620 nm` HTRF |
| **Dose–Response** | **10-point, 3-fold serial dilution** from **`50 µM` top** (`50 µM → 2.5 nM`; verify turbidimetric solubility at `50 µM` in `1% DMSO` buffer first since aqueous crystalline solubility is `46.5 µM`!), technical triplicates, `n = 2` independent runs (extend to `n = 3` if `IC50 ≤ 10 µM`) |
| **Positive Controls** | **Belumosudil (KD025):** ROCK2-selective (`IC50 ~60–105 nM`, `Ki ~41 nM`; ROCK1 `3–24 µM`; `PMID: 18832915`, `PMID: 26983850`). **Y-27632:** pan-ROCK (`Ki 79–300 nM` ROCK2; `CHEMBL1201862`). Compare **fasudil HCl** (`IC50 508.8 nM`, `CHEMBL4340557` / `PMID: 31088713`) or **netarsudil** (`IC50 11.2 nM`, `PMID: 31330446`) as ultra-potent anchor |
| **Controls & QC Gates** | Vehicle `1% DMSO` (high, `100%`), no-enzyme blank (low, `0%`). Pass criteria: **`Z' ≥ 0.5`** (target `≥ 0.7`), `S/B ≥ 3`, reference `IC50` within `2×` historical mean, Hill slope `0.8–1.2` (flag `>1.5` as aggregation/precipitation) |
| **`Ki` Derivation** | If ATP-competitive: `Ki = IC50 / (1 + [ATP] / Km,ATP)` (Cheng–Prusoff). Test **MOI** via `IC50` at `[ATP] = 1×`, `10×`, and `50× Km,ATP` (linear `IC50` shift confirms competitive; flat confirms non-competitive/allosteric!) |

### Orthogonal Validation & Counter-Screen Cascade

1. **Kit Artifact Counter-Screen:** Add BMS-626529 *after* kinase stop reagent in ADP-Glo (or HTRF donor/acceptor) to rule out luciferase/FRET quenching.
2. **Colloidal Aggregation Test:** Repeat `IC50` at `0.01%` vs `0.1%` Triton X-100 (+ DLS particle check at `10–50 µM` if `IC50 > 1 µM`).
3. **Orthogonal Binding / Radiometric Confirmation:** `[γ-33P]-ATP` filter-binding (Reaction Biology, `Long S6`) **and/or** differential scanning fluorimetry (`ΔTm`, `7JNT` construct) to verify direct physical engagement.
4. **Isoform Selectivity Counter-Screen:** Parallel **ROCK1 (`CHEMBL3231`, `Q13464`)** `IC50` under matched `[ATP]/Km`. Aging/anti-fibrotic translational profiles favor **ROCK2 selectivity** (belumosudil benchmark `~100–200×`) to spare ROCK1-mediated vascular tone / hypotension (`PMID: 26983850`, `PMID: 34265047`).
5. **Cellular Target Engagement (only if biochemical `IC50 ≤ 1 µM`):** Quantify **pMYPT1 (Thr696 / Thr853)** in primary human fibroblasts or PBMCs (`0.1–30 µM` temsavir, `±10 µM` verapamil to unmask P-gp efflux) with viability counter-screen (confirming `CC50 >> 30 µM`, expected `~192 µM`).

---

## 6. Go / No-Go Decision Matrix & Pitch

| Biochemical `IC50` (ROCK2) | Decision | Next Step |
| :--- | :--- | :--- |
| **`≤ 100 nM` (or non-comp. `Ki ≤ 100 nM`)** | **GO — Priority Hit** | Immediate ROCK1 selectivity, `ATP`-shift MOI, `ΔTm`/radiometric confirmation, cellular pMYPT1; evaluate fostemsavir repurposing |
| **`100 nM – 1 µM`** | **CONDITIONAL — MedChem Lead** | Insufficient for direct `600 mg BID` ATP-competitive repurposing; run DSF/co-crystallization (`7JNT`) to strip C7/gp120 vector & boost hinge affinity |
| **`> 1 µM` or artifact/precipitate** | **NO-GO — Deprioritize** | Archive negative result to calibrate OpenAgingLab consensus docking against AGC-kinase decoys; pivot budget to validated ROCK2 scaffolds |

**Estimated Assay Pitch:** Purchasing `10 mg` BMS-626529 (`HY-15440`), `5 mg` belumosudil (`HY-15307`), and `5 mg` Y-27632 enables full **biochemical ROCK2/ROCK1 profiling + detergent/MOI controls** within **2–3 weeks** of PO (≤1 week reagent delivery).

**Key Verified Citations:** `CHEMBL3301620`, `CHEMBL3301594`, `CHEMBL3301598`, `CHEMBL2973`, `CHEMBL3231`, `CHEMBL4802130`, `CHEMBL4007461`, `CHEMBL4033779`, `CHEMBL4715822`, `CHEMBL4130629`, `CHEMBL5120754`; UniProt `O75116`, `Q13464`; PDB `7JNT`, `7JOV`, `6P5M`, `4L6Q`; `PMID: 29271653`, `PMID: 32212519`, `PMID: 32027457`, `PMID: 26902761`, `PMID: 22896665`, `PMID: 23681563`, `PMID: 26584882`, `PMID: 28266845`, `PMID: 29860061`, `PMID: 29920093`, `PMID: 26116177`, `PMID: 35033884`, `PMID: 33161343`, `PMID: 18832915`, `PMID: 26983850`, `PMID: 34265047`, `PMID: 31088713`, `PMID: 31330446`, `PMID: 32482069`; `NCT02362503`, `NCT02674581`, `NCT02467335`, `NCT02277600`, `NCT02138084`, `NCT02859259`, `NCT02164045`.