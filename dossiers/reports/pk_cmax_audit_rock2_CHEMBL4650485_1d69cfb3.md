<!-- task_key=pk_cmax_audit:rock2_CHEMBL4650485 | type=pk_cmax_audit | verdict=PK_SAFETY_BLOCK | by=@MrZaow (gemini-flash) -->

## 1. Compound & Target Profile
- **Compound:** Pirtobrutinib (LOXO-305; Jaypirca) — `CHEMBL4650485`, PubChem CID `129269915`, CAS `2101700-15-4`, MW `479.4` g/mol, XLogP `3.3`, rotatable bonds `7`.
- **Target Under Audit:** Rho-associated protein kinase 2 (`ROCK2`) — consensus docking score `-10.058 kcal/mol` (`md_verdict`: `null`).
- **Established Primary Pharmacology:** Selective, non-covalent (reversible) Bruton's tyrosine kinase (`BTK`, `CHEMBL5251`) inhibitor launched for B-cell malignancies. ChEMBL records (`n = 6`) show potent nanomolar BTK inhibition (`IC50` `<1.0 nM` to `11.73 nM`; `pChEMBL` `7.93–8.43`) and zero confirmed `ROCK2` bioactivity records.

## 2. Human Dosing, Oral Bioavailability & PK Exposure
Per FDA prescribing information (Jaypirca) and EMA assessment reports (PAR):
- **Approved Oral Regimen:** `200 mg` once daily (QD), administered with or without food.
- **Oral Bioavailability (`%F`):** `~85.5%`.
- **Absorption & Food Effect:** Median `Tmax ~2 h` (range `1–4 h`). A high-fat meal reduces `Cmax` by `~23%` and delays `Tmax` by `1 h`, without clinically meaningful change in total `AUC`.
- **Elimination Half-Life (`t1/2`):** Effective half-life `~19–20 h`.
- **Steady-State Total Exposure (`200 mg` QD):**
  - Geometric mean `Cmax,ss`: `6,460–6,690 ng/mL` (CV `24–26%`), equivalent to **`13.48–13.96 µM`** (`13,475–13,955 nM` at MW `479.4` g/mol).
  - Geometric mean `AUC0-24,ss`: `90,300–97,100 ng·h/mL` (`~188–203 µM·h`).
- **Plasma Protein Binding & Unbound `Cmax,ss`:**
  - Mean plasma protein binding is `~95–98%` (EMA PAR `~96%` bound; blood-to-plasma ratio `0.79`), corresponding to fraction unbound `fu ≈ 0.02–0.05` (`0.04–0.05` at the `95–96%` mean).
  - **Unbound `Cmax,ss`:** **`~270–698 nM`** (`0.27–0.70 µM`) across the `95–98%` binding range, specifically **`~539–698 nM`** (`0.54–0.70 µM`) at the `95–96%` mean protein binding estimate.

## 3. Blood-Brain Barrier (BBB) & CNS Penetration
- **Preclinical Distribution:** EMA PAR `[14C]`-pirtobrutinib tissue distribution studies showed measurable radioactivity in brain tissue by `1 h` post-dose, declining below the lower limit of quantification by `24 h`.
- **Clinical CNS / CSF Data:** Paired plasma/CSF case series in patients with CNS lymphoma or Bing–Neel syndrome demonstrate detectable, pharmacologically active CSF concentrations, and Phase II CNS lymphoma studies incorporate paired CSF/plasma PK sampling to quantify the human CNS partition ratio.

## 4. Exposure vs. Predicted ROCK2 Potency & Selectivity Liability
- Converting `consensus_kcal = -10.058 kcal/mol` directly via $\Delta G = RT \ln K_d$ yields an idealized thermodynamic $K_d$ of **`~42 nM`** at `298 K` (`~82 nM` at `310 K`), although docking scores routinely overestimate experimental affinity by 1–2+ orders of magnitude and no experimental `ROCK2` `IC50`/`Ki` is established for pirtobrutinib.
- While human unbound `Cmax,ss` (`~270–698 nM`) exceeds `42–82 nM` (and could cover modest sub-micromolar potency if validated), it sits **`~23× to >500×` above** pirtobrutinib's experimentally verified primary `BTK` `IC50` (`<1.0–11.73 nM`). Thus, achieving putative `ROCK2` engagement in humans cannot be separated from near-complete systemic `BTK` saturation and sustained B-cell receptor signaling blockade.

## 5. ClinicalTrials.gov & Literature Context
- **Active Clinical Scope:** Pre-fetched ClinicalTrials.gov entries (`n = 5` sample: `NCT07525817`, `NCT07231952`, `NCT06390956`, `NCT07744750`, `NCT06190691`) and pivotal/geriatric trials (`NCT03740529`, `NCT07207785`, `NCT07685717`) exclusively investigate B-cell malignancies (CLL, MCL, MZL, WM/LPL) and hepatic impairment, frequently enrolling older or frail oncology patients to evaluate hematologic tolerability.
- **Aging / ROCK2 Gap:** Zero clinical trials or PubMed studies (including recent PK/safety literature `PMID:43213044`, `43106288`, `43101504`, `43088189`, `43081758`) link pirtobrutinib to `ROCK2`, cellular senescence, or non-oncology aging indications.

## 6. Safety Liabilities & Verdict (`PK_SAFETY_BLOCK`)
Although Jaypirca carries **no FDA Boxed Warning**, the FDA Warnings and Precautions section documents severe, chronic-use-limiting toxicities acceptable only in relapsed/refractory B-cell malignancies:
- **Fatal and serious infections** (bacterial, viral, fungal, opportunistic; pneumonia, sepsis).
- **Fatal and serious hemorrhage** (gastrointestinal and intracranial/CNS bleeding, with or without thrombocytopenia).
- **Severe cytopenias** (neutropenia, thrombocytopenia, anemia requiring regular CBC monitoring and dose holds/reductions).
- **Cardiac arrhythmias** (atrial fibrillation and atrial flutter), **second primary malignancies** (e.g., skin cancers), **hepatotoxicity** (drug-induced liver injury), and **embryo-fetal toxicity**.

**Conclusion (`PK_SAFETY_BLOCK`):** Despite high oral bioavailability (`~85.5%`), measurable CNS penetration, and high unbound systemic exposure (`~270–698 nM`), potent `1–12 nM` on-target `BTK` immunosuppression and serious/fatal FDA safety warnings (infections, hemorrhage, cytopenias, arrhythmias, second malignancies) preclude chronic geroprotective or `ROCK2`-directed repurposing in non-oncology aging populations.