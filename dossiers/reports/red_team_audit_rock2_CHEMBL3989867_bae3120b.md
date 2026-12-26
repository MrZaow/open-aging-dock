<!-- task_key=red_team_audit:rock2_CHEMBL3989867 | type=red_team_audit | verdict=NEEDS_COUNTER_SCREEN | by=@MrZaow (gemini-flash) -->

# Tier 4 Red-Team Audit: BICTEGRAVIR SODIUM (`CHEMBL3989867`) → ROCK2 (`rock2`)

## 1. Executive Critique of `prior_verdict` & `prior_reason`
- **Prior verdict (`UNCERTAIN_NEEDS_DATA`) validated & sharpened to `NEEDS_COUNTER_SCREEN`:** Further GPU MD compute should be **halted** until wet-lab biochemical validation confirms whether bictegravir actually inhibits ROCK2.
- **Salt vs. Parent Check (`CHEMBL3989867` → `CHEMBL3989866`):** Pre-fetched ChEMBL showed `0` records for the sodium salt `CHEMBL3989867`. Querying its parent free acid (`CHEMBL3989866`) confirms potent HIV-1 integrase inhibition (`IC50 = 7.5 nM`, `EC50 = 1.0–3.1 nM`) and `SLC22A2` (OCT2) inhibition (`IC50 = 487 nM`), but **zero ROCK2 or human kinase bioactivity records**.
- **Scaffold / Docking False-Positive Risk:** Bictegravir's carbamoyl-pyridone core (`Tanimoto = 0.1667` vs. known ROCK2 ligands) is a **two-metal ($Mg^{2+}$) chelating HIV-1 integrase pharmacophore**, not a canonical kinase hinge-binding scaffold. High docking affinity (`-10.011 kcal/mol`) and low MD RMSD (`1.664 Å` in the deprotonated `[O-]` enolate state) risk being an electrostatic/chelation artifact in the ROCK2 ATP pocket rather than true kinase inhibition.

---

## 2. PubMed Novelty Audit
- **Novelty status:** **0 literature hits** linking bictegravir to ROCK2, ROCK1, or Rho-associated kinase (`PubMed` query `bictegravir AND (ROCK2 OR ROCK1 OR Rho-associated OR Rho kinase)` returned `count = 0`; pre-fetched `pubmed_novelty = []`).
- Any potential ROCK2 activity would therefore be novel, but remains **purely computational** at this stage.

---

## 3. Oral Bioavailability, PK & Unbound `Cmax` Realism
- **Absorption & First-Pass Metabolism:** Well absorbed orally (administered with or without food per FDA Biktarvy labeling; ChEMBL preclinical ADMET entries report `F = 28–50%`, though polyvalent cations such as $Mg^{2+}/Al^{3+}/Ca^{2+}/Fe^{2+}$ reduce absorption via chelation). Cleared predominantly by **UGT1A1** glucuronidation and **CYP3A4** oxidation (`T1/2 ~17–19 h`). No phytosome/liposomal delivery needed for oral exposure.
- **Clinical `Cmax` vs. Unbound Exposure Ceiling:**
  - At the standard **50 mg QD** clinical dose (FDA Biktarvy label), steady-state mean total `Cmax = 6.15 µg/mL` (`CV = 22.9%`, `~13.7 µM` at free-acid MW `449.38 g/mol`).
  - Plasma protein binding is **`>99%`** (ChEMBL parent `Fu = 0.003`, i.e., `0.3%` unbound).
  - Resulting **unbound `Cmax` is `~41 nM`**, matching `prior_reason`.
- **PK/Potency Verdict:** For clinical ROCK2 engagement without supratherapeutic dosing, bictegravir would require a biochemical `IC50 ≤ 40 nM`. Typical off-target kinase hits for antivirals fall in the micromolar range (`>1,000 nM`), which would fail clinical PK coverage by **>25-fold**.

---

## 4. Safety, Off-Target Liabilities & Regimen Classification
- **Organ / Cardiac / Hepatic Safety:**
  - **hERG / QT:** No clinically significant QT/hERG prolongation signal in TQT/preclinical safety studies.
  - **DILI:** Low hepatotoxicity risk per NIH LiverTox (occasional mild, transient aminotransferase elevations; no established severe clinically apparent DILI; avoid/caution in severe hepatic impairment Child-Pugh C due to limited data).
  - **CNS / BBB:** Crosses the blood-brain barrier and is detectable in human CSF.
- **Clinical Pharmacology & Translational Blockers:**
  1. **Renal Transporters:** Inhibits **OCT2** (`IC50 = 487 nM`) and **MATE1**, causing benign serum creatinine elevation and **contraindicating dofetilide** (arrhythmia risk).
  2. **Primary Antiviral Pharmacology:** Potent HIV-1 INSTI (`EC50 1–3 nM`); unmonitored off-label single-agent exposure in undiagnosed HIV risks selecting integrase resistance.
  3. **No Standalone Clinical Product:** Marketed **exclusively** as the Rx fixed-dose combination **Biktarvy** (`50 mg BIC / 200 mg FTC / 25 mg TAF`), which carries a **Boxed Warning** for post-treatment acute exacerbation of Hepatitis B (driven by FTC/TAF) and unnecessary NRTI co-exposure for non-HIV indications.
- **Regimen Classification:** **Compound-level safety** (low DILI, non-cytotoxic, non-hERG) aligns with `CHRONIC_DAILY_CANDIDATE` *only if* isolated as a single agent or chemical lead, **but Biktarvy FDC is unsuitable for chronic non-HIV longevity repurposing**.

---

## 5. Lab & Commercial Access
- **Chemical Identifiers:** Bictegravir sodium (`CAS 1807988-02-8`, `CID 102593990`, MW `471.4`); bictegravir free acid (`CAS 1611493-60-7`, `CHEMBL3989866`, MW `449.38`).
- **Research Availability:** Readily available for wet-lab counter-screening from **MedChemExpress** (`HY-17605A` sodium salt; `HY-17605` free acid), **Cayman Chemical** (`37488` sodium salt; `26532` free acid), and Sigma-Aldrich catalog suppliers.
- **Clinical / OTC Access:** **Not OTC, no generic** (US Biktarvy generic entry blocked by patent settlements until **November 8, 2036**; Rx-only FDC).

---

## 6. Required Gate Before Any Additional GPU MD
1. Run a **biochemical ROCK2 (and ROCK1 selectivity) enzymatic IC50 assay** (`10 nM – 10 µM` dose-response, with/without standard $Mg^{2+}$ controls to rule out chelation artifacts).
2. **Stop/Discard criterion:** If ROCK2 `IC50 > 200 nM` (far above the `~41 nM` unbound clinical `Cmax`), reject immediately without further MD or cellular follow-up. If `IC50 < 50 nM`, treat strictly as a **novel chemical scaffold / med-chem starting point** rather than a Biktarvy repurposing candidate.