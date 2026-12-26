<!-- task_key=synthesis_dossier:ephx2_CHEMBL3989867 | type=synthesis_dossier | verdict=SYNTHESIS_READY | by=@MrZaow (gemini-flash) -->

# Translational Wet-Lab Dossier: Bictegravir Sodium (`CHEMBL3989867`) for Soluble Epoxide Hydrolase (`sEH / EPHX2`)

## 1. Candidate Summary & In Silico Rationale
- **Candidate ID:** `ephx2_CHEMBL3989867` (`CHEMBL3989867` / PubChem CID `102593990`)
- **Compound:** Bictegravir sodium (Phase: `Launched`, HIV-1 integrase strand transfer inhibitor)
- **Verified CAS:** `1807988-02-8`
- **Physicochemical Properties (PubChem CID `102593990`):** MW `471.4 g/mol` (sodium salt; free acid ~`449.4 g/mol`), Rotatable Bonds `3`
- **SMILES (Task / PubChem):** `C1C[C@@H]2C[C@H]1N3[C@H](O2)CN4C=C(C(=O)C(=C4C3=O)[O-])C(=O)NCC5=C(C=C(C=C5F)F)F.[Na+]`
- **Computational Signal:** Consensus docking `-11.281 kcal/mol`, MD verdict `STABLE_BINDER`, MD RMSD mean `2.301 Å`.
- **Novelty & Literature Baseline:** Pre-fetched ChEMBL (`chembl_total_nM_records = 0`) and PubMed novelty queries (`pubmed_novelty = []`) show no prior reported `EPHX2` bioactivity for bictegravir. Clinical safety/PK context is anchored by Biktarvy FDA/EMA regulatory data, PMID `38032036`, and 5 indexed clinical trials (e.g., `NCT04734652`, `NCT04442737`, `NCT05719441`, `NCT03299049`, `NCT05457530`).

---

## 2. Verified CAS & Commercial Sourcing (<= 1 Week Delivery)
Bictegravir sodium (CAS `1807988-02-8`, also listed as GS-9883 sodium) is stocked as an off-the-shelf research reagent by multiple primary vendors with standard 2–5 business day domestic/regional delivery:

| Supplier | Catalog / Item No. | Form & Purity | Notes |
| :--- | :--- | :--- | :--- |
| **MedChemExpress (MCE)** | `HY-17605A` (or `HY-17605AR` analytical std) | Solid powder or 10 mM in DMSO (>=99%) | Recommend solid powder for custom DMSO curve preparation |
| **Selleckchem** | `E0161` | Solid (5 mg, 25 mg standard packs) | Standard catalog stock |
| **Cayman Chemical** | `37488` | Crystalline solid | Analytical/biochemical research grade |
| **Sigma-Aldrich / MilliporeSigma** | Partner listing `ATEH95E04DD4` | Solid (CAS `1807988-02-8`) | Distributed via third-party building-block partners |

**Ordering Recommendation:** Procure `5–25 mg` solid powder (`HY-17605A`, `E0161`, or `37488`) and prepare fresh `10 mM` DMSO stock using salt-corrected MW (`471.4 g/mol`).

---

## 3. Clinical PK/Dose & Unbound Cmax vs Target IC50 Feasibility
Per the FDA Biktarvy prescribing information and EMA assessment for the approved **50 mg oral once-daily (QD)** bictegravir regimen:

- **Total Plasma Exposure (steady-state multiple-dose, HIV-1 adults):**
  - $C_{\max}$: **6.15 µg/mL** (CV 22.9%) at $T_{\max}$ **2.0–4.0 h** ($\approx \mathbf{13.7\text{ µM}}$ as free acid, MW ~449.4 g/mol)
  - $C_{\text{trough}}$: **2.61 µg/mL** (CV 35.2%, $\approx 5.8\text{ µM}$)
  - $\text{AUC}_\tau$: **102 µg·h/mL** (CV 26.9%)
  - Elimination $t_{1/2}$: **17.3 h** (range 14.8–20.7 h)
- **Plasma Protein Binding & Unbound Exposure:**
  - Protein binding: **>99%** (FDA label); EMA reports unbound fraction $f_u \approx \mathbf{0.25\%}$ ($0.0025$).
  - Estimated **unbound $C_{\max,u}$**: $13.7\text{ µM} \times 0.0025 \approx \mathbf{34\text{ nM}}$ (strict upper bound at $f_u < 1\%$: $<137\text{ nM}$).
  - Estimated **unbound $C_{\text{trough},u}$**: $5.8\text{ µM} \times 0.0025 \approx \mathbf{14.5\text{ nM}}$.

**Translational Feasibility Assessment (Chronic vs Pulse Regimen):**
- **Chronic QD Regimen:** Achieving >=50% systemic target engagement at clinical free concentrations ($C_{\max,u} \approx 34\text{ nM}$, $C_{\text{trough},u} \approx 14.5\text{ nM}$) requires a biochemical $\text{IC}_{50}$ (or $K_i$) of **<= 30–100 nM**.
- **Pulse / Repurposing Gap:** Because high plasma protein binding (>99%) severely restricts free drug despite micromolar total plasma levels, a measured $\text{IC}_{50}$ in the **0.5–5 µM** range would fall ~15–150x above $C_{\max,u}$. Under standard 50 mg QD dosing, chronic systemic sEH inhibition would be sub-therapeutic; higher pulse dosing is constrained by the lack of clinical safety data above approved 50 mg QD and saturable/protein-bound exposure, making medicinal-chemistry optimization (lowering PPB while retaining active-site affinity) the realistic path if potency is micromolar.

---

## 4. Biochemical IC50 / Ki Assay Protocol & Wet-Lab Pitch

### A. Primary Fluorogenic sEH (EPHX2) Assay (96/384-Well)
- **Enzyme:** Recombinant human sEH (`EPHX2`), **1–3 nM** final concentration.
- **Substrate:** **PHOME** (*cyano(6-methoxy-naphthalen-2-yl)methyl trans-[(3-phenyloxiran-2-yl)methyl] carbonate*), **50 µM** final (hydrolysis releases fluorescent **6-methoxy-2-naphthaldehyde**).
- **Assay Buffer:** **25 mM Bis-Tris–HCl** (or 0.1 M sodium phosphate), **pH 7.0–7.4**, supplemented fresh with **0.1 mg/mL BSA** (and **0.01% Triton X-100** in parallel runs to rule out aggregation). Maintain uniform final **DMSO <= 1%**.
- **Reference Control Inhibitors:** **AUDA** and/or **t-AUCB** (10-point 3-fold dilution series, e.g., `0.5 nM–10 µM`).
- **Procedure:**
  1. Dispense `20 µL` human sEH into black flat-bottom microplates.
  2. Add `5–10 µL` of 10-point serial dilutions of bictegravir sodium (`30 µM` or `10 µM` top concentration down to ~`0.5 nM`), AUDA/t-AUCB positive controls, DMSO vehicle (`F_max`), or no-enzyme buffer (`F_blank`).
  3. **Pre-incubate 5–10 min at 30 °C** to allow equilibrium binding.
  4. Initiate with `20–21 µL` PHOME (`50 µM` final; total volume `50–100 µL`) and monitor fluorescence kinetically for **30–60 min at 30 °C** ($\lambda_{\text{ex}} = \mathbf{330\text{ nm}}$, $\lambda_{\text{em}} = \mathbf{465\text{ nm}}$).
  5. Compute % remaining activity $= \frac{F_{\text{sample}} - F_{\text{blank}}}{F_{\text{max}} - F_{\text{blank}}} \times 100$ and fit a 4-parameter logistic curve for **$\text{IC}_{50}$**. If $\text{IC}_{50} < 10\text{ µM}$, run substrate titration across multiple PHOME concentrations to extract **$K_i$** and mode of inhibition.

### B. QC Metrics, Counter-Screens & Artifact Controls
- **Plate QC:** Require **$Z'\text{-factor} \ge 0.5$** between vehicle and blank wells, AUDA/t-AUCB $\text{IC}_{50}$ within expected nanomolar benchmark, and Hill slope `0.7–1.5`.
- **Optical Interference / Quenching Control:** Bictegravir's conjugated core absorbs near UV; test compound dilutions directly with **6-methoxy-2-naphthaldehyde** standard (no enzyme) at `330/465 nm`. If quenching >15% occurs at high micromolar doses, confirm using an orthogonal **LC-MS/MS 14,15-EET -> 14,15-DHET** turnover assay.
- **Selectivity & Metal-Chelation Counter-Screens:** Because bictegravir is a $\text{Mg}^{2+}$-chelating INSTI scaffold and `EPHX2` also possesses an N-terminal $\text{Mg}^{2+}$-dependent phosphatase domain, counter-screen against: (1) **microsomal epoxide hydrolase (`mEH / EPHX1`)** for selectivity, and (2) `EPHX2` N-terminal phosphatase activity (to separate C-terminal hydrolase inhibition from divalent-cation chelation).

### C. Go / No-Go Decision Gate
- **GO ($\text{IC}_{50} \le 100\text{ nM}$, clean 14,15-EET & counter-screen):** Matches clinical $C_{\max,u}$ (~34 nM); advance to cell-based EET/DHET stabilization and PK/PD modeling.
- **HIT-TO-LEAD ONLY ($100\text{ nM} < \text{IC}_{50} \le 5\text{ µM}$):** Insufficient free exposure at 50 mg QD; evaluate as a medicinal-chemistry starting point to reduce PPB.
- **NO-GO ($\text{IC}_{50} > 10\text{ µM}$ or optical/aggregation artifact):** Terminate despite `-11.281 kcal/mol` docking and `2.301 Å` MD stability.