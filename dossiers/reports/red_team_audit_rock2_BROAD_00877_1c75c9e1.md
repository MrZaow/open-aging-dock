<!-- task_key=red_team_audit:rock2_BROAD_00877 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: Cabotegravir (`BROAD_00877` / `CHEMBL2403238`) → ROCK2 (`CHEMBL2973`)

**Audit Verdict: `DOWNGRADE_RISK`** *(replaces `prior_verdict: UNCERTAIN_NEEDS_DATA`, queue `tier_d_uncertain_resolution`)*
**Metadata Correction:** Task JSON lists `phase: "Phase 3"`, whereas cabotegravir is **FDA/EMA-approved (Max Phase 4, 2021)** as oral tablets (**Vocabria**, `NDA212887`, label eff. `2026-11-16`), LA-IM PrEP (**Apretude**, `NDA215499`, eff. `2026-11-16`), and LA-IM co-package with rilpivirine (**Cabenuva**, `NDA212888`). Sodium salt: `CHEMBL3137330`. InChIKey: `WCWSTNLSLKSJPK-LKFCYVNXSA-N`.

---

## 1. Executive Critique of `prior_verdict`

The prior assessment (`UNCERTAIN_NEEDS_DATA`) accurately flagged the lack of ROCK2 `IC50` data, `>99.8%` plasma protein binding (PPB), and HIV-resistance/hepatotoxicity warnings, while crediting benign QT/carcinogenicity safety and a `-10.032 kcal/mol` docking score (`MD RMSD 0.84 Å`, `−38.68 kcal/mol`, `Tanimoto 0.1923`). Multi-source deep auditing **decisively tilts this candidate from uncertain to `DOWNGRADE_RISK`** due to five under-appreciated disqualifiers:

1. **Structural Docking-Artifact Mechanism:** Cabotegravir's carbamoylpyridone tridentate `O,O,O` metal-chelating triad contacts ROCK2's catalytic/DFG acidic cluster (`ASP232`, `ASP218`, `GLU140`) while **omitting canonical hinge anchor `MET172`** (`O75116`), matching its known divalent-cation chelation liability (antacids; broad-spectrum `Zn²⁺`-MMP inhibition, `PMID: 36896351`).
2. **Negative Empirical Kinase Precedent:** Zero ROCK1/ROCK2 bioactivities exist across all five approved HIV-1 INSTIs in ChEMBL, and EUbOPEN DSF thermal-shift screening (`CHEMBL5724796`) across 7 human kinases shows **zero stabilization** (`ΔTm = −0.95 to +0.45 °C`).
3. **Newly Escalated FDA Label Safety Flags:** Updated **Vocabria `NDA212887` (Nov 2026)** warns of **Stevens-Johnson syndrome (SJS) / toxic epidermal necrolysis (TEN)** (Section 5.2), hepatotoxicity (5.3), and depressive disorders (5.4). **Apretude `NDA215499`** carries a **Boxed Warning** for HIV-1 INSTI resistance in undiagnosed HIV-1, compounded by a **43.7–67.3 week sub-therapeutic tail** (`PMID: 32497491`) and significant PrEP weight gain (`+2.1` to `+4.0 kg` at wk 97).
4. **Unfavorable Free-Drug PK/PD Window:** `Cmax,u` at 30 mg QD is **19.7–39.5 nM** (`fu = 0.001–0.002`; `Cavg,u = 14.9–29.8 nM`) inside a **tiny extracellular `Vd/F` (12.3 L)**, requiring `≤20–40 nM` biochemical ROCK2 `IC50` (2.5–5× more potent than approved **belumosudil**) just to reach `Cmax,u/IC50 ≥ 1`.
5. **Hard IP/FTO Barrier Through 2031–2040:** Core US compound patent `US8410103` runs to Feb 2031; LA formulation patents `US11224597`/`US12138264` to Sep 2031; Cabenuva kit patents to Oct 2040 (`NDA212888`).

---

## 2. Multi-Source Novelty & Off-Target Audit

- **ChEMBL (`CHEMBL2403238`, 58 activities; `CHEMBL3137330`, 0):** Direct ROCK2 (`CHEMBL2973`) = **0**; ROCK1 (`CHEMBL3231`) = **0**. Class check: dolutegravir (`CHEMBL4303416`, 4 acts), bictegravir (`CHEMBL3989867`, 0), raltegravir (`CHEMBL254316`, 764 acts), elvitegravir (`CHEMBL566472`, 1) — **0 ROCK1/ROCK2 hits** across the entire INSTI class.
- **Primary Pharmacology (`CHEMBL3471`, HIV-1 integrase):** Strand-transfer `IC50 = 0.22–3.0 nM` (`3.0 nM` in `PMID: 23845180` / `CHEMBL2401737`); PBMC HIV-1 `IC50 = 0.2 nM`; MT4 `IC50 = 1.3 nM`; HEK293T pseudovirus `IC50 = 0.5 nM` (serum-free) → `30.0 nM` (+human serum, **60× shift**); clinical `PA-IC90 = 0.166 µg/mL` (**409.5 nM** total).
- **EUbOPEN Kinase DSF Panel (`CHEMBL5724796`, 2024):** No binding stabilization across CSNK1D (`CHEMBL2828`, `−0.04 °C`), CDK2 (`CHEMBL301`, `+0.09 °C`), GSK3B (`CHEMBL262`, `−0.88 °C`), MAPK1 (`CHEMBL4040`, `+0.40 °C`), AURKA (`CHEMBL4722`, `−0.95 °C`), ABL1 (`CHEMBL1862`, `+0.13 °C`), or FGFR2 (`CHEMBL4142`, `+0.45 °C`). Ancillary non-kinase DSF hits include BRPF1/Peregrin (`CHEMBL3132741`, `+2.22 °C`), BRD4 (`CHEMBL1163125`, `−2.15 °C`); HDAC6 (`CHEMBL1865`, `CHEMBL4808148`: `26.0%` / `−4.95%` inh.); SARS-CoV-2 3CL-Pro (`CHEMBL4523582`: `9.95–13.3%` at 20 µM).
- **EuropePMC / PubMed:** `cabotegravir AND (ROCK2 OR ROCK1)` returned **7 text co-mentions** (all broad review tables, e.g. `PMID: 34675489`, `PMID: 39685490`), **0 mechanistic or assay papers**. Aging/fibrosis/longevity: **0** geroprotection studies. One non-HIV paper (`PMID: 38338893`, *Int J Mol Sci* 2024) reported cabotegravir downregulates HERV-K Pol/Env and reduces melanoma growth/invasion (A375, FO-1, SK-Mel-28, MeWo), attributed to HERV suppression rather than ROCK2.
- **ClinicalTrials.gov:** Only HIV/healthy PK studies (`NCT05660980`, `NCT00920296`, `NCT05112939`, `NCT06411223`, `NCT01593046`, `NCT05514509`); `cabotegravir AND NOT HIV` returns solely healthy-volunteer PK (`NCT05112939`). **Zero** fibrosis, autoimmune, or aging trials.

---

## 3. Structural Pharmacology & Metal-Chelation Artifact Critique (UniProt `O75116`)

Human ROCK2 (`O75116`, 1,388 aa; kinase domain `92–354`) residue mapping of the docking contact list exposes a non-canonical binding mode:

| Reported Contact | ROCK2 Motif / Function (`O75116`) | Structural Red-Team Interpretation |
| :--- | :--- | :--- |
| `ILE98`, `ARG100`, `GLY101`, `ALA102` | P-loop (`98–106`, `IGRGAFGEV`) | Glycine-rich phosphate-binding flap; electrostatic/polar contact |
| `ALA119` | β3 strand adjacent to catalytic `LYS121` | Hydrophobic wall; note `LYS121` itself is absent from contact list |
| `GLU140` | αC-helix (`AFFWEERDIMAF`) | Conserved acidic residue of αC-helix ion-pair network |
| `GLU170` | Hinge N-terminus (`169–172`, `MEYM`) | Partial edge contact only; **canonical adenine-pocket anchor `MET172` and `TYR171` are absent** |
| `ASP218` | Catalytic loop (`LIHRDVKPDNMLLD`; `ASP214` = proton acceptor) | Polar/acidic coordination zone near catalytic `Mg²⁺` |
| `ALA231`, `ASP232` | DFG−1 and **DFG motif Asp** (`LKLADFGTCMK`) | **`ASP232` chelates catalytic `Mg²⁺`**; primary driver of artificial docking score |

**SAR & PAINS Warning:** Although classical PAINS filters rarely flag carbamoylpyridones, the enolic `6-OH / 5,7-dioxo` triad (`pKa1 ≈ 7.7` enol OH; `pKa2 ≈ 11.1`) is a **hard-base tridentate `O,O,O` metal chelator**. This is functionally proven by (a) the FDA oral **polyvalent-cation warning** (`Mg²⁺, Al³⁺, Ca²⁺, Fe²⁺` antacids require separation `2 h` pre- or `4 h` post-dose) and (b) **broad-spectrum inhibition of 23 human MMPs via active-site `Zn²⁺` chelation** (`PMID: 36896351`; mirroring dolutegravir `Zn²⁺`-MMP neurodevelopmental injury in mice, `PMID: 34390469`). Rigid low-RMSD MD (`0.84 Å`) frequently reflects a **kinetically trapped ionic bridge** onto `ASP232`/`ASP218` rather than true ATP-competitive hinge binding. Note also the physicochemical discrepancy: `ALogP = 0.96` vs **experimental `LogD7.4 = 3.49`** (`CHEMBL2401737`), `TPSA = 100.87 Å²`, `MW = 405.36 Da`, `QED = 0.79` — high experimental lipophilicity drives extreme albumin binding rather than cytosolic accumulation.

---

## 4. Quantitative PK, Free-Concentration Math & ROCK2 Benchmark

**Key Human PK (`Vocabria NDA212887` Tables 2–3; `Apretude NDA215499`; `PMID: 23845180`):**
- **ADME / Oral `%F`:** BCS Class II (SGF solubility `42 µg/mL`, MDCK `Papp = 425 nm/s`). Preclinical capsule `%F`: **6.2%** (cynomolgus monkey, `Vdss = 0.09 L/kg`, `CL = 0.32 mL/min/kg`, `t1/2 = 4.0 h`, `fu = 0.003`), **8.0%** (dog, `Vdss = 0.14 L/kg`, `CL = 0.34 mL/min/kg`, `t1/2 = 5.7 h`, `fu = 0.007`), rat (`fu < 0.001`, `t1/2 > 18 h`). Human absolute `%F` is **not established**; mass balance shows **27%** of `[¹⁴C]` in urine (`0%` unchanged) and **59%** in feces (**47% unchanged**), implying oral absorption is capped near `≤53%` unless biliary deconjugation of UGT1A1 glucuronide occurs. High-fat meal effect: `AUC` ratio `1.14` (`90% CI 1.02–1.28`). `Tmax = 3 h`; `t1/2 = 41 h`; `Vd/F = 12.3 L`; `CL/F = 0.21 L/h`; blood-to-plasma ratio = **`0.52`** (minimal tissue/RBC partitioning).
- **PPB & `fu`:** FDA label `>99.8%` (`fu < 0.002`); `PMID: 23845180` reported human `fu = 0.004`.

| Compound / Regimen | `Cmax,tot` (µM) | `Cavg,tot` / `Ctau,tot` (µM) | `fu` Used | `Cmax,u` (nM) | `Cavg,u` / `Ctau,u` (nM) | `Vd` | ROCK2 `IC50`/`Ki` (nM) | `Cmax,u / IC50` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **CAB oral 30 mg QD** (`NDA212887` T3) | 19.74 *(8.0 µg/mL; 5–95%: 13.1–29.4)* | 14.90 / 11.35 | 0.001–0.002 *(label)* | **19.7–39.5** | 14.9–29.8 / 11.3–22.7 | 12.3 L | *Unknown* | **≥1 requires `IC50 ≤ 20–40 nM`** |
| **CAB oral 30 mg QD** (`fu` sensitivity) | 19.74 | 14.90 / 11.35 | 0.004 *(`PMID:23845180`)* | 78.9 | 59.6 / 45.4 | 12.3 L | *Unknown* | ≥1 requires `IC50 ≤ 79 nM` |
| **CAB oral 150 mg BID** (QTc, 2.8× `Cmax`) | ~55.3 | — | 0.001–0.002 | 55.3–110.6 | — | 12.3 L | *Unknown* | Supratherapeutic ceiling |
| **CAB LA-IM 600 mg Q8W** (`NDA215499`) | 9.87 *(4.0 µg/mL)* | 6.45 / 3.95 | 0.001–0.002 | **9.9–19.7** | 6.4–12.9 / 3.9–7.9 | — | *Unknown* | ≥1 requires `IC50 ≤ 10–20 nM` |
| **CAB CSF** (`PMID: 31873746`, LATTE-2) | 0.027–0.032 *(Q4W/Q8W)* | Ratio 0.003 (0.002–0.004) | Total CSF | **27.1–32.1** | — | CNS | *Unknown* | Matches ~1.5–3× `fu` |
| **Belumosudil 200 mg QD** (`CHEMBL2005186`, `NDA214783`) | 2.96 *(1,340 ng/mL, MW 452.52)* | 1.05 / — | 0.001 *(HSA 99.9%)* / 0.014 *(AGP 98.6%)* | **3.0** *(HSA)* / 41.5 *(AGP)* | 1.1 *(HSA)* | **184 L** *(F=64%)* | **60–105** (`Ki 41–105`) | 0.030 *(HSA)* / 0.42 *(AGP)* |
| **Netarsudil** (`CHEMBL4594250`, topical) | — | Local ocular | — | — | — | — | **11.2** (`Ki 1.0–4.2`) | ROCK1 `32.6 nM` |
| **Ripasudil** (`CHEMBL3426621`, topical) | — | Local ocular | — | — | — | — | **3.8–197** (typ. 19) | ROCK1 `50–51 nM` |
| **Fasudil** (`CHEMBL541388`, IV/PO) | — | — | — | — | — | — | **508.8** | Benchmark pan-ROCK |

*Nuance:* Belumosudil succeeds clinically despite 99.9% HSA binding partly via **15-fold larger `Vd` (184 L vs 12.3 L)** driving extensive tissue accumulation in fibrotic organs, plus validated `IC50 = 60–105 nM`. Cabotegravir's `Vd/F = 12.3 L` and `B/P = 0.52` trap drug in plasma; if its true ROCK2 `IC50` were `100 / 500 / 1,000 nM`, oral 30 mg QD `Cmax,u/IC50` would be only **0.20–0.40 / 0.04–0.08 / 0.02–0.04** — pharmacologically sub-therapeutic.

**Formulation Workarounds:** LA-IM lowers `Cmax,u` (to `9.9–19.7 nM`) and locks in systemic exposure for **≥12 months** (median decline `<0.025 µg/mL`: **67.3 wks women / 43.7 wks men**, `PMID: 32497491`), **worsening** reversibility and chronic toxicity risk. Oral dose escalation above 30 mg QD fails to solve `fu` cleanly while increasing SJS/TEN, DILI, and neuropsychiatric exposure; topical/ocular delivery would be uncompetitive against approved netarsudil/ripasudil.

---

## 5. Chronic Safety, DDI & Translational Suitability

- **Serious Hypersensitivity (NEW flag):** Vocabria `5.2` (`NDA212887`, Nov 2026) warns of **SJS/TEN** requiring immediate discontinuation — unacceptable idiosyncratic risk for asymptomatic geroprotection.
- **Hepatotoxicity / DILI:** Vocabria `5.3` warns of hepatotoxicity (liver chemistry monitoring recommended; severe events `<1%` in HPTN 083/084, ATLAS/FLAIR; mild bilirubin rise reflects UGT1A1 competition).
- **Neuropsychiatric & BBB:** CSF/plasma ratio `0.003` (`27–32 nM` total CSF) reflects active CNS penetration alongside P-gp/BCRP efflux. Depressive disorders warning (`5.4`); suicidal ideation rare (`<1–2%`, mainly pre-existing psychiatric history).
- **Metabolic & Weight Gain:** HPTN 083 wk 41/97 median `+1.2/+2.1 kg` (vs `0.0/+1.0 kg` TDF/FTC, `PMID: 34379922`); HPTN 084 `+2.0/+4.0 kg` (vs `+1.0/+3.0 kg`, `PMID: 35378077`); ATLAS/FLAIR pooled 48-wk `+1.5 kg` (`PMID: 33136751`). Counter-productive for cardiometabolic healthspan.
- **HIV-1 Resistance Boxed Warning (`NDA215499`):** Monotherapy in undiagnosed HIV-1 drives INSTI-resistant variants; mandates repeated FDA-cleared acute HIV RNA/antigen testing.
- **Benign Domains (confirmed):** QTc negative at 150 mg BID × 3 doses (`2.8×` oral `Cmax`, `Cmax,u ≈ 55–111 nM`); hERG `IC50` not reached in FDA review; Ames, mouse lymphoma, and *in vivo* micronucleus negative; 2-yr carcinogenicity negative (up to `8×` M / `7×` F mouse AUC, `26×` rat AUC). Rat EFD NOAEL `5 mg/kg/d` (no malformations up to `1,000 mg/kg/d`), rabbit NOAEL `2,000 mg/kg/d` (`AUC 96.1 µg·h/mL`), though class `Zn²⁺`-MMP inhibition warrants fetal neurodevelopmental caution (`PMID: 36896351`, `36558984`).
- **DDIs & Pharmacogenetics:** Cleared via `UGT1A1` (major) / `UGT1A9` (minor); `UGT1A1*28` elevates AUC `20–50%` (not dose-adjusted). No CYP inhibition/induction; P-gp/BCRP substrate (non-inhibitor). Renal **`OAT1` `IC50 = 0.81 µM`** (`Cmax,u/IC50 = 0.024–0.049`, `0.097` at `fu=0.004`) and **`OAT3` `IC50 = 0.41 µM`** (`Cmax,u/IC50 = 0.048–0.096`, **`0.193`** at `fu=0.004`) — borders FDA's `0.1` DDI threshold; caution with narrow-TI substrates (e.g., methotrexate).
- **On-Target ROCK Safety:** Systemic pan-ROCK inhibition risks hypotension/vasodilation and cytoskeletal barrier disruption; selectivity over ROCK1 is uncharacterized.

---

## 6. IP / Freedom-to-Operate (FTO) Landscape

Joint Shionogi/ViiV portfolio (originating from `WO2006116764`) heavily restricts US/EU repurposing: **`US8410103`** (compound, exp. **Feb 2031**), **`US11224597` / `US12138264`** (LA compositions, exp. **Sep 15, 2031**), and **Cabenuva `NDA212888`** patents (**Oct 1, 2040**, e.g. `US12636285`/`US12636286`). MPP voluntary licenses (`132–133` LMICs) are strictly restricted to HIV.

---

## 7. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| **Target Validation** | Zero biochemical/cellular ROCK2 or ROCK1 data for cabotegravir or any INSTI | **Critical** | ChEMBL `CHEMBL2403238`/`CHEMBL2973` (`0` hits) |
| **Docking Artifact Risk** | Tridentate `O,O,O` chelator hits DFG `ASP232`/`ASP218`; **misses hinge `MET172`**; DSF kinase panel flat | **High** | UniProt `O75116`; `CHEMBL5724796`; `PMID: 36896351` |
| **PK / Free Exposure** | `fu < 0.002` caps `Cmax,u` at `19.7–39.5 nM` (oral) / `9.9–19.7 nM` (IM); tiny `Vd/F = 12.3 L` | **High** | `NDA212887` T2–T3; `NDA215499`; `PMID: 23845180` |
| **Oral Absorption** | Monkey `F=6.2%`, dog `F=8.0%`, BCS II; human `47%` unchanged fecal `[¹⁴C]` | **Moderate** | `PMID: 23845180`; `NDA212887` mass balance |
| **Severe Hypersensitivity** | SJS/TEN serious hypersensitivity warning on current label (immediate stop) | **High** | `Vocabria NDA212887` §5.2 (`2026-11-16`) |
| **HIV Resistance & Tail** | Boxed Warning for INSTI resistance in undiagnosed HIV; **43.7–67.3 wk** LA tail | **Critical** | `Apretude NDA215499`; `PMID: 32497491` |
| **Hepatotoxicity / DILI** | Label liver-chemistry warning; severe events `<1%`, UGT1A1 bilirubin shifts | **Moderate** | `NDA212887` §5.3; HPTN 083/084, ATLAS/FLAIR |
| **CNS / Weight Gain** | CSF `27–32 nM` (ratio `0.003`); depression warning; `+2.1–4.0 kg` PrEP weight gain (wk 97) | **Moderate** | `PMID: 31873746`, `34379922`, `35378077`; §5.4 |
| **Off-Target Metalloenzyme** | Class `Zn²⁺` chelation inhibits 23 MMPs; developmental neurotoxicity concern | **Moderate** | `PMID: 36896351`, `34390469`, `36558984` |
| **DDI / OAT1/OAT3** | `OAT3 IC50 = 0.41 µM` (`Cmax,u/IC50` up to `0.096–0.193`); `UGT1A1*28` `+20–50%` AUC | **Low–Mod** | `NDA212887`; FDA/EMA clinical pharmacology |
| **QT / Genotox / Carc.** | QTc negative (150 mg BID); hERG NR; Ames/MLA/MN & 2-yr rodent carc. negative | **Low (Benign)** | `NDA212887` §12.2, §13.1; FDA pharm/tox review |
| **IP / FTO (US/EU)** | Compound & LA patents block commercial repurposing until Feb–Sep 2031 (kit 2040) | **High** | `US8410103`, `US11224597`, `US12138264`, `NDA212888` |

---

## 8. Decision & Contingency Counter-Screen Protocol

**Recommendation:** **Deprioritize (`DOWNGRADE_RISK`)** cabotegravir as a ROCK2 geroprotective repurposing candidate; dedicated non-antiviral, non-chelating ROCK2 inhibitors (e.g., belumosudil `CHEMBL2005186` analogs) dominate on potency validation, tissue distribution, safety, and non-HIV risk-benefit.

**Optional Low-Cost Falsification Gate** *(only if portfolio rules require experimental closure):*
1. **Biochemical ROCK2/ROCK1 (`Km` ATP, ±EDTA / `Mg²⁺` titration):** Stop immediately unless `ROCK2 IC50 ≤ 40 nM`, `>10×` selectivity over ROCK1, and no excess potency loss upon `Mg²⁺` buffering (rules out metal-chelation artifact).
2. **Orthogonal Biophysical Binding:** SPR or DSF (`ΔTm ≥ +2 °C`) directly confirming hinge engagement (and ATP competition).
3. **Counter-Screens:** 20-kinase selectivity panel + MMP-2/MMP-9/MMP-14 enzymatic `IC50` (quantify `Zn²⁺`-chelation liability) + HERV-independent cellular p-MYPT1/p-MLC assay in human serum (`fu`-corrected shift `<20×`).