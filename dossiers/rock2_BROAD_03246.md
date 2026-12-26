## Executive Summary & Verdict
**Verdict:** `UNCERTAIN_NEEDS_DATA`  
**Regimen Fit:** `CHRONIC_DAILY_CANDIDATE` *(provisional, gated by experimental ROCK2 biochemical/cellular validation and long-term toxicology)*

Palosuran (`ACT-058362`, `CHEMBL567303`, CAS `540769-28-6`, PubChem CID `10173280`) is a discontinued Phase 2 oral urotensin-II receptor (`UT` / `GPR14`, `CHEMBL3764`) antagonist originally developed by Actelion for diabetic nephropathy. While in silico docking against Rho-associated protein kinase 2 (`ROCK2`, `CHEMBL2973`, UniProt `O75116`) yields a strong consensus score (`-10.277 kcal/mol`; `conf1 = -10.028`, `conf2 = -10.525 kcal/mol`), stable MD binding (`STABLE_BINDER`, mean RMSD `1.323 Å`, interaction energy `-29.85 kcal/mol`), and high scaffold novelty (`max_tanimoto = 0.3014`), **there is zero experimental evidence of direct ROCK2 inhibition** in ChEMBL (`0` activity records on `CHEMBL2973`) or PubMed.

---

## 1. PubMed Novelty & Target Rationale
- **Direct ROCK2 / Aging Novelty:** Both the pre-fetched PubMed novelty query (`0` hits) and targeted PubMed searches confirm **no published evidence** linking palosuran to direct `ROCK2` inhibition, senescence, or lifespan extension.
- **Indirect Pathway Overlap Only:** In cirrhotic bile-duct-ligated rats (`PMID:18318439`), palosuran (`10 mg/kg` IV or `30 mg/kg/day` PO) lowered portal pressure via `UT` receptor blockade while RhoA/Rho-kinase signaling was measured solely as a downstream vascular effector of urotensin-II—not as a direct kinase target of palosuran.

---

## 2. ChEMBL Pharmacology & Off-Target Profile (`CHEMBL567303`)
- **Primary Target (`CHEMBL3764`, Human Urotensin-2 Receptor):**
  - Membrane binding (`[125I]-U-II` displacement, CHO): `IC50 = 5.0 nM` (`PMID:15146030` reports low-nM human UT affinity; `IC50 = 3.6 nM` also reported in supplier/assay summaries).
  - Human RMS13 cells: `Ki = 41.0 nM` (binding) and `IC50 = 320.0 nM` (functional antagonism), showing a substantial membrane-to-intact-cell potency drop.
  - Recombinant CHO functional antagonism: `IC50 = 39.0 nM`.
  - Species selectivity: >100-fold weaker at rat UT receptor (`CHEMBL4921`, `IC50 = 75,000 nM`); `ACT-058362` also showed `IC50 = 120 nM` in a comparative human GPR14 binding assay (`PMID:30608334`).
- **ROCK2 (`CHEMBL2973`, UniProt `O75116`) & Kinase Off-Targets:**
  - `0` recorded bioactivities against `ROCK2` or human kinases in ChEMBL. Structurally (`1-[2-(4-benzyl-4-hydroxy-piperidin-1-yl)-ethyl]-3-(2-methyl-quinolin-4-yl)-urea`, MW `418.5`, XLogP `3.3`, QED `0.57`, 6 rotatable bonds), palosuran lacks canonical ATP-competitive kinase hinge-binding motifs, despite docking contacts across `ALA102_A`, `ALA119_A`, `ARG100_A`, `ASP232_A`, `GLU105_A`, `GLU170_A`, `GLY101_A`, `GLY104_A`, `ILE98_A`, and `LEU122_A` (`14` contacts, `3` polar).
- **Other ChEMBL Counterscreens:**
  - Inactive on human `HDAC6` (`CHEMBL1865`; `-13.48%` to `-3.32%` inhibition) and weak/inactive against SARS-CoV-2 (`CHEMBL4303835`, `IC50 ~ 20,000 nM`; `CHEMBL4523582` 3CL-Pro `<20%` inhibition at `20 uM`).
  - Human liver microsomes (`CHEMBL613373`): `53.0%` metabolism relative to total hepatic blood flow (moderate-to-high hepatic extraction).

---

## 3. Human Pharmacokinetics, Oral Bioavailability & Unbound Exposure vs. Affinity
- **Oral Bioavailability (`%F`) & Absorption:** Absolute human `%F` is **not published** in peer-reviewed abstracts (`PMID:19625629`, `PMID:30384375`). Palosuran is rapidly absorbed orally with a characteristic **double-peak** plasma profile (~`1 h` and ~`4 h`), `<3%` unchanged urinary excretion (predominantly non-renal/hepatic clearance), and an apparent terminal `t1/2` of **`20–25 h`**.
- **Clinical Dosing & Steady State:**
  - Single ascending doses (`5–2,000 mg`, `PMID:19625629`): `Cmax` and `AUC` scaled proportionally up to `500 mg`.
  - Multiple ascending doses (up to `500 mg b.i.d.`, `PMID:30384375`): steady state reached in `4–5 days`, accumulation factor `~2.5`, more-than-dose-proportional `AUCτ` and `Cmax`.
  - Phase 2 diabetic nephropathy (`125 mg b.i.d.` for 13.5 days, `PMID:16952491`): accumulation factor `1.7`; reduced 24-h urinary albumin excretion by `24.3%` (`p = 0.014`), though broader Phase 2 development was **discontinued due to lack of efficacy**.
- **Unbound `Cmax` vs. Predicted ROCK2 Affinity:**
  - Palosuran has high human plasma protein binding (**`96%`**, `fu ≈ 0.04`). Reported clinical total `Cmax` levels (`≤260 ng/mL`, equivalent to `≤621 nM` at MW `418.5`) yield an estimated **unbound `Cmax,u ≤ 25 nM`**.
  - Even if docking (`-10.277 kcal/mol`) translated without loss to `~29 nM` biochemical `Kd`, free human plasma exposure (`≤25 nM`) barely approaches that threshold, would face severe intact-cell potency attenuation (analogous to its `5 nM` → `320 nM` UT shift), and would produce full `UT` receptor antagonism well before putative `ROCK2` engagement.

---

## 4. Clinical Safety, Commercial Status & Verification
- **Safety:** In Phase 1/2 human trials (`5–2,000 mg` single dose; up to `500 mg b.i.d.` multiple dose; `PMID:19625629`, `PMID:16952491`, `PMID:30384375`), palosuran was well tolerated with only mild-to-moderate self-limiting adverse events and **no clinically significant ECG/QT, vital sign, blood pressure, or standard laboratory abnormalities**. No black-box warning or clinical DILI signal is documented, though chronic (>6-month) human safety/carcinogenicity data are lacking due to early program termination.
- **CAS & Availability:** CAS **`540769-28-6`** verified via PubChem (`CID 10173280`). **Not FDA/EMA-approved and not OTC**; available only as a laboratory research chemical.

---

## 5. Recommended Next Experimental Gate
1. **Biochemical `ROCK2` (`O75116`) kinase assay** (`IC50`/`Ki` across `1 nM–10 uM`) plus a counterscreen against `ROCK1` and off-target `hERG`.
2. **Cellular target engagement** (p-MYPT1 / p-MLC inhibition in human cells with serum) to verify whether unbound concentrations (`≤25 nM`) can modulate `ROCK2` independently of `UT` receptor blockade.