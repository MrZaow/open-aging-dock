<!-- task_key=pk_cmax_audit:nlrp3_BROAD_01500 | type=pk_cmax_audit | verdict=PK_LOW_EXPOSURE | by=@MrZaow (gemini-flash) -->

# Clinical PK & Cmax Audit: Dolutegravir (`nlrp3_BROAD_01500`)

## 1. Compound & Target Summary
- **Candidate**: Dolutegravir (`BROAD_01500`; PubChem CID `54726191`; CAS `1051375-16-6`; ChEMBL `CHEMBL1229211`, Launched Phase 4 HIV-1 INSTI).
- **Physicochemical Properties**: MW `419.4 g/mol`, XLogP `2.4`, 3 rotatable bonds.
- **Target & Docking Score**: NLRP3 (`NACHT, LRR and PYD domains-containing protein 3`); consensus docking score `-9.665 kcal/mol` (naive thermodynamic $K_d \approx 82\text{ nM}$ at 298 K, though off-target repurposed hits typically require low-micromolar concentrations in cellular assays).

---

## 2. Human Dosing & Oral Bioavailability (`%F`)
Per the FDA prescribing information for **Tivicay** (dolutegravir) and EMA EPAR:
- **Standard Adult Regimen**: **50 mg orally once daily (QD)** in treatment-naive or INSTI-naive adults (taken with or without food). **50 mg twice daily (BID)** is used with certain UGT1A/CYP3A inducers or INSTI resistance.
- **Oral Bioavailability (`%F`)**: **Absolute oral bioavailability has not been established in humans.** Following a single oral `[14C]`-dolutegravir dose, 53% of total radioactivity was excreted unchanged in feces and 31% in urine (<1% unchanged). Low-, moderate-, and high-fat meals increase `Cmax` by 46%, 52%, and 67% and `AUC(0-inf)` by 33%, 41%, and 66%, respectively, delaying `Tmax` from 2 h (fasted) to 3–5 h. (Tivicay PD oral suspension has ~1.6-fold higher relative bioavailability than Tivicay tablets.)

---

## 3. Human Steady-State Plasma PK, Free Fraction & BBB Penetration
From FDA Tivicay label population PK analyses (SPRING-1/2 for 50 mg QD; VIKING/VIKING-3 for 50 mg BID; MW = `419.4 g/mol`):

| Parameter | 50 mg QD (Geometric Mean, %CV) | 50 mg BID (Geometric Mean, %CV) |
| :--- | :--- | :--- |
| **Total `Cmax`** | `3.67 mcg/mL` (20% CV) = **8.75 µM (8,751 nM)** | `4.15 mcg/mL` (29% CV) = **9.89 µM (9,895 nM)** |
| **Total `Cmin`** | `1.11 mcg/mL` (46% CV) = **2.65 µM (2,647 nM)** | `2.12 mcg/mL` (47% CV) = **5.05 µM (5,055 nM)** |
| **`AUC(0-24)`** | `53.6 mcg·h/mL` (27% CV) | `75.1 mcg·h/mL` (35% CV) |
| **Plasma Protein Binding** | **≥ 98.9%** (~99%, concentration-independent) | **≥ 98.9%** (~99%) |
| **Unbound Fraction (`fu`)** | **≤ 0.011** (~0.010 at 99%) | **≤ 0.011** (~0.010 at 99%) |
| **Unbound `Cmax`** | **~87.5 – 96.3 nM** (~0.09–0.10 µM) | **~99.0 – 108.8 nM** (~0.10–0.11 µM) |
| **Unbound `Cmin` (trough)** | **~26.5 – 29.1 nM** | **~50.5 – 55.6 nM** |

- **Elimination & Distribution**: Terminal half-life `t1/2` **~14 hours**; apparent clearance `CL/F` = `1.0 L/h`; apparent `Vd/F` = `17.4 L`; primarily metabolized by UGT1A1 with minor CYP3A contribution; steady state reached in ~5 days (accumulation ratio 1.2–1.5).
- **BBB / CSF Penetration**: In 12 treatment-naive HIV-1 subjects on dolutegravir 50 mg QD (+ abacavir/lamivudine) at week 16 (2–6 h post-dose), median CSF concentration was **13.2 ng/mL (31.5 nM)** (range `3.74–18.3 ng/mL` = **8.9–43.6 nM**), closely tracking unbound plasma exposure and confirming measurable CNS penetration.

---

## 4. Exposure vs. Target Potency & Biological Context
1. **Exposure-Potency Gap**: At the standard 50 mg QD chronic dose, **unbound plasma `Cmax` (~88–96 nM)** and **median CSF (~31.5 nM)** sit near the extreme lower boundary of a raw theoretical docking estimate ($K_d \approx 82\text{ nM}$ from `-9.665 kcal/mol`) and drop to **~27–29 nM** at trough (`Cmin`). No direct NLRP3 biochemical or binding `IC50` exists in ChEMBL (`CHEMBL1229211`). In cellular models, repurposed off-target modulation typically requires low-micromolar free concentrations (1–10 µM), which is **10–100× above** human unbound `Cmax`.
2. **Conflicting Mechanistic Literature on NLRP3**:
   - **PMID `41943612`** (2026) reported that dolutegravir attenuated high-glucose-induced NLRP3 inflammasome activation in peritoneal mesothelial cells **indirectly via BRD9 inhibition** (accelerating NLRP3 mRNA degradation), rather than direct NLRP3 NACHT binding.
   - Conversely, **PMID `37148425`** (2023) observed that cART containing dolutegravir (at **1 µM** each—>10× human unbound `Cmax`) contributed to dysregulated autophagy and **NLRP3 activation** in mouse primary microglia, and **PMID `37047241`** (2023) linked TDF/3TC/DTG exposure in HepG2 cells to transcriptional **NLRP3 inflammasome activation** and insulin resistance.
3. **ClinicalTrials.gov Aging / Inflammaging Check**: Queries on ClinicalTrials.gov identified HIV antiretroviral efficacy, reservoir, PK, and metabolic/inflammation studies (e.g., `NCT03547908`, `NCT05585307`, `NCT02370979`, `NCT03754803`, `NCT04487145`, `NCT04991402`, `NCT02831673`, `NCT07138144`), but **no dedicated non-HIV aging, geroprotection, senescence, or NLRP3 clinical trials**.
4. **Safety Considerations for Chronic Geroprotective Repurposing**: Although Tivicay carries no FDA boxed warning, the label notes hypersensitivity reactions (<1%), hepatotoxicity risk, and insufficient clinical trial representation in adults aged ≥65 years, alongside contraindication with dofetilide and clinical signals of weight gain / metabolic dysregulation.

---

## 5. Verdict: `PK_LOW_EXPOSURE`
While dolutegravir has favorable oral half-life (~14 h) and documented CSF penetration (~31.5 nM median), very high plasma protein binding (≥98.9%, `fu ≤ 0.011`) restricts human unbound `Cmax` to **~88–96 nM** (50 mg QD) and trough to **~27–29 nM**. Without validated sub-100 nM direct NLRP3 `IC50` data—and with existing cART/NLRP3 literature operating at ≥1 µM or showing indirect BRD9-mediated effects and metabolic inflammasome activation—systemic and CNS free exposures are insufficient to reliably engage NLRP3 as a direct chronic inhibitor.