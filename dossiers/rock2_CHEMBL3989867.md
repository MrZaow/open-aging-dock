# OpenAgingLab Tier 1 Primary Audit: Bictegravir Sodium vs. ROCK2

## 1. Candidate & Target Identity
- **Candidate:** Bictegravir sodium (`CHEMBL3989867`, PubChem CID `102593990`, CAS `1807988-02-8`, MW `471.4 g/mol`, rotatable bonds: `3`, `QED = 0.7549`). Active parent free acid: `CHEMBL3989866`.
- **Commercial / OTC Status:** **Prescription-only (not OTC).** Approved (`Launched`, ChEMBL Max Phase `4.0`) solely as a fixed-dose combination (FDC) tablet (**Biktarvy**: bictegravir `50 mg` / emtricitabine `200 mg` / tenofovir alafenamide `25 mg` once daily) for HIV-1. Single-agent bictegravir is not commercially marketed.
- **Target:** Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`), a serine/threonine kinase implicated in vascular remodeling, senescence, and tissue fibrosis (`PMID:43218748`, `PMID:43089095`, `PMID:43055920`).

## 2. Docking & Novelty Assessment
- **In Silico Affinity:** Consensus docking score `-10.011 kcal/mol` (`conf1 = -10.203 kcal/mol`, `conf2 = -9.819 kcal/mol`), corresponding nominally to $\Delta G \approx -10.01\text{ kcal/mol}$ ($K_d \approx 45\text{ nM}$ at $298\text{ K}$, subject to docking overestimation).
- **Binding Pocket Interactions:** `11` total contacts (`3` polar) engaging ATP-site/P-loop/DFG residues `ARG100_A`, `GLY101_A`, `ALA102_A`, `PHE103_A`, `LYS121_A`, `LEU123_A`, `ASP218_A`, `LEU221_A`, `ALA231_A`, and `ASP232_A`.
- **Chemical & Literature Novelty:** High scaffold novelty vs. known `CHEMBL2973` ligands (`max_tanimoto = 0.1667`). PubMed searches identify **zero** prior studies linking bictegravir to `ROCK2` (`O75116`), kinome inhibition, or geroprotection; indexed papers cover HIV integrase resistance and antiretroviral cohorts (`PMID:43210629`, `PMID:43128278`, `PMID:42125293`).

## 3. ChEMBL Pharmacology & Off-Target Profile
- **Salt (`CHEMBL3989867`):** `0` direct ChEMBL bioactivity records.
- **Parent (`CHEMBL3989866`):** `26` ChEMBL records, exclusively reflecting primary antiviral activity against HIV-1 integrase (`CHEMBL3471`: `IC50 = 7.5 nM`, `EC50 = 5.0 nM`) and HIV-1 replication (`CHEMBL378`: `EC50 = 1.0–1.9 nM`), plus ADMET plasma binding (`CHEMBL612558`: `Fu = 0.003`).
- **Mechanistic Caveat:** Bictegravir's carbamoyl-pyridone hydroxy-oxo core is a two-$\text{Mg}^{2+}$ chelator optimized for the viral integrase active site; it has no verified mammalian kinase `IC50` or `Ki` in ChEMBL, so strong docking near `LYS121_A`/`ASP218_A` requires biochemical confirmation to rule out a scoring artifact.

## 4. Human Oral PK vs. Predicted Affinity
- **Oral Bioavailability (`%F`) & Absorption:** Absolute human `%F` has not been established (no IV crossover), but mass-balance/population PK data indicate good oral absorption (`>61%`, `Tmax = 2–4 h`).
- **Clinical Plasma Exposure (`50 mg` QD):** Steady-state total $C_{\max} = 6.15\ \mu\text{g/mL}$ (`CV = 22.9%`, $\sim 13.0–13.7\ \mu\text{M}$).
- **Unbound $C_{\max,u}$:** Plasma protein binding is `>99%` (albumin); ChEMBL ADMET reports $f_u = 0.003$ (`0.3%` free), yielding $C_{\max,u} \approx 41\text{ nM}$ (upper bound $<137\text{ nM}$ at $f_u = 0.01$). While `~41 nM` is comparable to the nominal docking estimate (`~45 nM`), actual biochemical `IC50`/`Ki` against `ROCK2` is unknown.

## 5. Clinical Safety & Regimen Fit
- **DILI & Hepatic Safety:** Low clinical idiosyncratic DILI risk (transient, mild aminotransferase elevations in LiverTox; high-dose monkey biliary findings occurred only at high exposure multiples). Not recommended in severe hepatic impairment (Child-Pugh C).
- **Boxed Warning & FDC Limitation:** The FDA Boxed Warning on Biktarvy (post-treatment acute Hepatitis B exacerbation) is driven by co-formulated emtricitabine/tenofovir alafenamide, not bictegravir itself. However, because bictegravir is only marketed as this FDC, off-label use of Biktarvy for aging would introduce unnecessary NRTI risks and weight/metabolic considerations (`PMID:43128278`, `NCT05457530`).
- **hERG & DDIs:** No direct hERG/QT liability, but OCT2/MATE1 inhibition makes **dofetilide** strictly contraindicated (arrhythmia risk).
- **Regimen Fit Classification:** `CHRONIC_DAILY_CANDIDATE` (applicable **only** to reformulated/single-agent bictegravir `<=50 mg` QD with DDI screening; **not** Biktarvy FDC).

## 6. Conclusion & Recommended Next Step
Classified as **`UNCERTAIN_NEEDS_DATA`**: favorable oral PK (`Cmax,u ~41 nM`), high novelty (`max_tanimoto = 0.1667`), and acceptable single-agent chronic safety are offset by the complete absence of experimental `ROCK2` (`CHEMBL2973`) `IC50`/`Ki` data and lack of commercial single-agent availability. Priority validation: cell-free `ROCK2`/`ROCK1` kinase `IC50` assay for `CHEMBL3989867`.