<!-- task_key=red_team_audit:nnmt_GRAS_14338815 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: `nnmt_GRAS_14338815` (`FEMA 4669` / `SE-2`) vs. Human NNMT (`CHEMBL2346486`)

**Verdict:** `DOWNGRADE_RISK` (reclassified from `UNCERTAIN_NEEDS_DATA` for `OTC/Nutra` repurposing; conditional rescue path restricted to a synthetic medicinal-chemistry fragment screen)

---

## 1. Executive Critique of `prior_verdict` & `prior_reason`

The prior assessment (`UNCERTAIN_NEEDS_DATA`) correctly identified two real blockers—**zero experimental NNMT bioactivity** and **non-OTC status**—but made **one factual omission** and **missed four critical translational disqualifiers**:

1. **Correction — Systemic NOAEL *Does* Exist (With a Regulatory Caveat):** Contrary to `prior_reason` (*"no ... systemic NOAEL"*), the Joint FAO/WHO Expert Committee on Food Additives (**JECFA No. 2117**, 76th meeting, June 2012; *WHO TRS 974* / *WHO Food Additives Series No. 67*) reports a **90-day rat NOAEL of 60 mg/kg bw/day** (Structural Class III). However, secondary indexing of **EFSA FGE.301** (*EFSA Journal* `2011;9(6):1994`, `DOI:10.2903/j.efsa.2011.1994`) flags ambiguity around interpreting legacy subchronic data where effects were noted at tested doses; full primary PDF tables were not retrievable via public API in this audit and require direct verification before any systemic dose escalation.
2. **Identity Disambiguation (Preventing Literature Conflation):** `GRAS_14338815` (`4-amino-5,6-dimethylthieno[2,3-d]pyrimidin-2(1H)-one`, PubChem CID `14338815`, free base CAS `121746-18-7`, HCl salt CAS `1033366-59-4`, FDA UNII `2VLS8HFV5E`, EPA CompTox `DTXSID401019838`) is **ADTP / `SE-2`** (**FEMA 4669**, **EU FL-no 16.116 / 16.120**). It must **not** be conflated with Senomyx **`S2383`** (`FEMA 4701` / `JECFA 2082` / CAS `1093200-92-0`, a benzothiadiazine carboxamide).
3. **Missed Known Pharmacology (`hTAS1R2/TAS1R3` PAM):** This is not a pharmacologically inert flavor scaffold. `SE-2` is a characterized positive allosteric modulator (PAM) of the human sweet taste receptor **hTAS1R2/TAS1R3** Venus flytrap domain (Servant et al., *PNAS* 2010, `PMID:20173092`, `PMC2842059`; Zhang et al., *PNAS* 2010, `PMID:20173095`), shifting sucralose potency **24-fold** at `50 uM` (reported `EC50 = 22 ± 4.5 uM`).
4. **Missed Pre-Fetch False Positive:** The sole pre-fetched `pubmed_pk_safety` hit (`PMID:37100472`, *Anal Chim Acta* 2023, `DOI:10.1016/j.aca.2023.341159`) describes a **SERS analytical nanosubstrate** for food-residue detection—**not** ADME, PK, or toxicology.
5. **Missed Near-Neighbor Off-Target & Bioactivation Alerts:** ChEMBL tautomer-aware similarity reveals **sub-micromolar to low-micromolar** activities at **Adenosine A3**, **ABCB1 (P-gp)**, and **LIMK1** (kinase hinge motif), alongside a **thiophene S-oxidation/epoxidation reactive-metabolite alert** incompatible with chronic high-dose repurposing.

---

## 2. Multi-Source Novelty, Target & Chemical Verification

| Source | Query / ID Checked | Key Verified Finding |
| :--- | :--- | :--- |
| **PubMed / EuropePMC** | `4-amino-5,6-dimethylthieno`, `FEMA 4669`, `121746-18-7`, `1033366-59-4` | **0** hits linking compound to NNMT (`CHEMBL2346486`, UniProt `P40261`). `5` EuropePMC exact-name hits relate to food/SERS/sweetener literature (`PMID:37100472`, `40558445`, `41857668`, `32517354`, `24219506`). |
| **ChEMBL (`CHEMBL2346486`)** | Exact SMILES, 70%/55%/40% sim (keto & enol tautomers) | **0** exact or `>=55%` keto matches. **283** NNMT `IC50` and **99** `Ki` records exist, none structurally close to `GRAS_14338815` (`max_tanimoto = 0.1538`). |
| **PubChem** | CID `14338815` | Direct REST returned **HTTP 429**; CID `14338815`, formula `C8H9N3OS`, and `DTXSID401019838` independently cross-verified via regulatory/CompTox indexing. |
| **ClinicalTrials.gov v2** | `4-amino-5,6-dimethylthieno`, `FEMA 4669`, `S2383`, `NNMT` | **0** clinical trials for `GRAS_14338815`. Only `2` unrelated NNMT observational/oncology studies (`NCT04052464`, `NCT01144169`). |
| **Regulatory / Food Safety** | FEMA, JECFA, EU FLAVIS, EFSA | **FEMA 4669** (GRAS List 25; baked goods 5–10 ppm, beverages 7.5–15 ppm); **JECFA 2117** (2012, Class III); **EU Reg. 872/2012** `FL 16.120` (food flavoring GMP only); **EFSA FGE.301** (`2011;9(6):1994`). |
| **Patents / FTO** | Senomyx filings | Disclosed in **`WO2009100333`** / **`US20170119032`** (sweetness-enhancing compositions, Senomyx/Firmenich ecosystem). Formal legal expiry/continuation review required before any commercial use. |

---

## 3. Structural Biology, SAR & Docking-Score Skepticism

- **Pocket Engagement:** Docked contacts (`ALA168_A`, `ALA198_A`, `ALA247_A`, `ASP167_A`, `LEU164_A`, `SER201_A`, `SER213_A`, `TYR203_A`, `TYR204_A`, `TYR20_A`) map to the canonical **nicotinamide (NAM) binding site** observed in human NNMT co-crystals (**`PDB:5YJF`** with nicotinamide analog; **`PDB:6CHH`** with bisubstrate inhibitor `MS2756`; **`PDB:3ROD`** methyltransferase fold—*note: verified directly via RCSB REST API*). Specifically, `LEU164`/`TYR204` clamp planar aromatic rings while `SER201`/`SER213`/`TYR20` form the polar H-bond network.
- **Physicochemical & Ligand-Efficiency Audit (Base `C8H9N3OS`, `Cc1sc2nc(=O)[nH]c(N)c2c1C`):**
  - `MW_base = 195.24 Da` (`MW_HCl = 231.70 Da`), **Heavy Atoms = 13**, **RotB = 0**, `QED = 0.6627`.
  - Ertl fragment-sum `TPSA` estimate (keto tautomer): **`71.77 Å²`** (aromatic `NH`, excl. S) or **`68.01 Å²`** (amide `NH`, excl. S); **`100.01 Å²`** if thiophene S (`+28.24`) is included. *(Note: RDKit unavailable in sandbox; values computed analytically.)*
  - **Inflated Docking Efficiency Red Flag:** `consensus_kcal = -8.641 kcal/mol` implies `ΔG -> Kd ≈ 0.46–0.51 uM` (`RT = 0.5925–0.5961 kcal/mol`) and an extraordinarily high **`LE = 0.665 kcal/mol/HA`**. Validated neutral-pocket fragments typically score `LE = 0.30–0.45 kcal/mol/HA`. Combined with rigid planarity (`MD RMSD = 1.186 Å`, `E_int = -24.12 kcal/mol`), the docking score is **likely inflated** by π-stacking/desolvation underestimation and unmodeled **keto–enol/amino–imino tautomerism** (`N1-H` vs `2-OH`).
- **Benchmark Comparison vs. Validated NNMT Inhibitors:**

| Compound (ChEMBL / Ref) | MW (Da) | PSA (Å²) | Human NNMT Potency | Translational Note |
| :--- | :--- | :--- | :--- | :--- |
| **`GRAS_14338815` (`SE-2`)** | `195.24` | `~68–72` (excl. S) | **None measured** (docked `~0.47 uM` est.) | Fragment-sized; unvalidated `LE = 0.665` |
| `5-amino-1MQ` (`CHEMBL4088008`, `PMID:29155147`) | `~159` (cation) | — | **`IC50 = 1,200 nM` (`1.2 uM`)** | Membrane-permeable; mouse DIO active (`20 mg/kg SC`) |
| `JBSNF-000088` (`CHEMBL4206972`, `PMID:29483571`) | `~152` | — | **`IC50 = 1,388–2,365 nM`** | Slow-turnover substrate analog (metabolized by NNMT) |
| `CHEMBL5408922` (bisubstrate) | `516.39` | `134.57` | **`Ki = 1.2 nM`** | Potent dual-pocket anchor; poor oral drug-likeness |
| `CHEMBL4553052` (bisubstrate) | `543.97` | `225.72` | **`Ki = 0.19 nM`** | Polar SAH-mimetic; low passive permeability |
| `CHEMBL4867273` (macrocycle) | `1,168.43` | N/A | **`IC50 = 0.15 nM`** | Biochemical tool; non-oral peptide |

*Critical mechanistic note:* Even if `GRAS_14338815` binds Pocket C, its **primary aromatic amine (`C4-NH2`) / pyrimidinone `N`** risks acting as a **weak competitive substrate or rapid-turnover decoy** (analogous to `JBSNF-000088`), rather than a durable inhibitor, and its bicyclic core is **not proven** to tolerate SAM cofactor binding simultaneously without steric clash.

---

## 4. Quantitative PK, Free-Concentration Math (`Cmax,u` vs. Target Potency)

**Experimental Human/Animal PK:** **Absent** (no published `%F`, `fu`, `Vd`, `CL`, `t1/2`, or plasma `Cmax`). Because `GRAS_14338815` is evaluated strictly as a flavor ingredient, JECFA relies on exposure margins rather than systemic PK.

Using a one-compartment steady-state upper-bound sensitivity model (`Cmax,u = [F × Dose(mg/kg) × fu] / [Vd(L/kg) × MW(g/mol)] × 1000 uM`, `MW = 195.24 Da`), comparing **Best-case** (`F=1.0, fu=1.0, Vd=1.0 L/kg`), **Realistic** (`F=0.30, fu=0.20, Vd=1.5 L/kg`), and **Poor** (`F=0.05, fu=0.05, Vd=3.0 L/kg`):

| Dosing Scenario | Dose (mg/kg) | `Cmax,u` Best (`uM`) | `Cmax,u` Realistic (`uM`) | `Cmax,u` Poor (`uM`) | Fold-Coverage vs. `1.2 uM` Benchmark (Real.) | Ratio to Rat NOAEL HED (`677 mg/70 kg`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **JECFA MSDI** (`110 ug/day`, 60 kg) | `0.00183` | `0.0094` | `0.00038` | `0.000008` | **0.0003×** (`3,160×` below) | `0.00019×` |
| **JECFA SPET** (`4,500 ug/day`, 60 kg)* | `0.0750` | `0.384` | `0.0154` | `0.00032` | **0.013×** (`78×` below) | `0.0078×` |
| **Hypothetical `100 mg QD`** (70 kg) | `1.43` | `7.32` | `0.293` | `0.0061` | **0.24×** (`4.1×` below) | `0.15×` |
| **Hypothetical `500 mg QD`** (70 kg) | `7.14` | `36.6` | `1.46` | `0.0305` | **1.22×** (borderline) | **`0.74×` (margin `1.35×`!)** |
| **Rat NOAEL HED** (`60 / 6.2`) | `9.68` | `49.6` | `1.98` | `0.0413` | **1.65×** | **`1.00×` (0 margin)** |

*\*Matches FEMA 4669 max beverage use (`15 ppm × 0.30 L = 4.5 mg/serving`).*

**Key Quantitative Takeaway:** At **dietary/GRAS flavor intake**, realistic unbound exposure (`0.0004–0.015 uM`) sits **78× to >3,100× below** typical fragment-scale NNMT `IC50` (`1.2–2.4 uM`). Reaching **`Cmax,u ≥ 1.2 uM`** orally demands **`~400–500 mg/day`** (`~90–110×` SPET; `~3,600–4,500×` MSDI), collapsing the safety margin to **`~1.35×` vs. the rat 90-day NOAEL HED**—**untenable** for chronic aging/metabolic prophylaxis.

---

## 5. Off-Target Selectivity (ChEMBL Near-Neighbors) & Safety Profile

Tautomer-aware ChEMBL similarity (44–59% Tanimoto to keto `Cc1sc2nc(=O)[nH]c(N)c2c1C` or enol `Cc1sc2nc(O)nc(N)c2c1C` forms) exposes **three concrete off-target pharmacological alerts**:

- **`CHEMBL4548341`** (2-acetamido analog, `44.2%` sim to keto): **Adenosine A3 receptor (`CHEMBL256`) `Ki = 524 nM`** (selective vs. A1/A2a `>30,000 nM`).
- **`CHEMBL573373` / `CHEMBL573419`** (2-SMe/SEt analogs, `58.8%`/`54.1%` sim to enol): **ABCB1 / P-gp (`CHEMBL4302`) `EC50 = 1,310 nM` / `4,590 nM`** — efflux & DDI risk.
- **`CHEMBL1488435`** (des-oxo `4-amino-5,6-dimethylthieno[2,3-d]pyrimidine`, `50.0%` sim to enol): **LIMK1 (`CHEMBL3836`) `IC50 = 4,400 nM`** — canonical **ATP-hinge kinase alert** of 4-aminothienopyrimidines.
- **Extra-Oral `hTAS1R2/TAS1R3` PAM Pharmacology:** `SE-2` (`EC50 = 22 ± 4.5 uM`) would directly modulate **extra-oral sweet taste receptors** expressed in gut enteroendocrine L-cells (GLP-1/GIP), pancreas, adipose, airway, and hypothalamus (`PMID:41857668`, *Chem Senses* 2026) at high-dose systemic exposure, confounding metabolic readouts.
- **Chronic vs. Pulse Safety & ADME Liabilities:**
  - **DILI / Reactive Metabolites:** Fused **5,6-dimethylthiophene** bears a classic medicinal-chemistry **CYP-mediated S-oxidation (thiophene S-oxide) and epoxidation alert**, forming electrophilic intermediates trapped by GSH. Tolerated at `110 ug/day` flavor levels, but poses **idiosyncratic DILI risk** at `100–500 mg/day` chronic dosing.
  - **Genotoxicity:** **Favorable** — EFSA FGE.301 (`2011;9(6):1994`) concluded **no genotoxic potential**.
  - **hERG / QT & CYP Inhibition:** **Untested** (zero public IC50/Ki data). Low `MW` (`195 Da`) reduces hERG pharmacophore likelihood, though basic amine + planar heteroaromatic warrants screening.
  - **BBB Penetration:** `MW 195 Da`, `TPSA ~68–72 Å²` (excl. S), `HBD = 2`–`3` (keto: `NH` + `NH2` = 3 H-bond donors) sits **borderline for CNS entry**; `ABCB1` efflux liability (analog alert) could limit brain exposure.
  - **On-Target NNMT Biology (Chronic vs. Pulse):** NNMT inhibition spares `NAM`/`NAD+` and lowers `1-MNA` (beneficial in mouse DIO, `PMID:29483571`/`29155147`, and CAF antitumour immunity, `PMID:40702186`, *Nature* 2025), with theoretical long-term considerations around **SAM/SAH methylation flux and homocysteine**, favoring **validated, selective, non-reactive** chemotypes over bioactivatable thiophenes.
- **Formulation / Delivery Note:** Poor oral `%F` is **not** solved simply by salt forms (the HCl salt `FL 16.120` is already standard for aqueous solubility). Even with idealized `F = 1.0`, `100–500 mg/day` systemic exposure still faces **NOAEL margin compression, thiophene bioactivation, and `TAS1R2/TAS1R3` off-target pharmacology**.

---

## 6. Red-Team Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :--- | :--- |
| **Target Validation (NNMT)** | Zero biochemical/cellular IC50, Kd, or Ki data; `LE = 0.665` signals likely docking inflation & tautomer artifact | **CRITICAL** | 0 PubMed/ChEMBL links to `CHEMBL2346486`; `consensus -8.641 kcal/mol`, `HA=13` |
| **PK & Free-Exposure Math** | Zero human/rodent `%F`, `fu`, `Cmax`; GRAS flavor intake yields `Cmax,u` `78×–3,160×` below `1.2 uM` benchmark | **CRITICAL** | JECFA `2117` (`MSDI 110 ug/d`, `SPET 4,500 ug/d`); 1-comp model |
| **DILI / Reactive Metabolite** | Unsubstituted sulfur in fused thiophene carries CYP S-oxide/epoxide GSH-trapping risk at `100–500 mg/d` | **HIGH** | Structural alert (`thieno[2,3-d]pyrimidin-2(1H)-one`); no HLM/GSH data |
| **Systemic NOAEL / Safety Margin** | JECFA 90-day rat NOAEL `60 mg/kg/d` (`HED ~677 mg/70 kg`) gives only `~1.35×` margin at `500 mg/d`; EFSA legacy-study caveat | **HIGH** | JECFA `2117` (*WHO TRS 974 / FAS 67*); EFSA `2011;9(6):1994` |
| **Known Off-Target (`TAS1R`)** | Confirmed `hTAS1R2/TAS1R3` PAM (`SE-2`, `EC50 ~22 uM`); extra-oral GPCR signaling at systemic uM levels | **HIGH** | `PMID:20173092`, `20173095`, `41857668` |
| **Analog Off-Targets (ChEMBL)** | Close analogs hit `A3` (`524 nM`), `ABCB1` (`1.31–4.59 uM`), and `LIMK1` (`4.4 uM`, kinase hinge) | **MEDIUM–HIGH** | `CHEMBL4548341`, `573373`, `573419`, `1488435` |
| **Access / Phase Mismatch & FTO** | Not an OTC supplement; B2B synthetic flavor modifier under EU `FL 16.120`; Senomyx patent portfolio (`WO2009100333`) | **HIGH** | EU Reg. `872/2012`; FEMA `4669`; `US20170119032` |
| **hERG / CYP / Cardiotoxicity** | Completely untested; no clinical trials (`NCT = 0`) | **MEDIUM** | ClinicalTrials.gov v2 = 0; ChEMBL = 0 |
| **Genotoxicity** | Negative genotoxic potential concluded by EFSA | **LOW** | EFSA FGE.301 (`DOI:10.2903/j.efsa.2011.1994`) |

---

## 7. Actionable Gating Recommendation

1. **Reject as an `OTC/Nutra` repurposing candidate (`DOWNGRADE_RISK`).** Reclassify out of translational/nutraceutical queues immediately.
2. **Optional Fragment-Only Rescue Gate (only if seeking novel non-cationic NNMT starting points):**
   - Run **human recombinant NNMT (`UniProt P40261`) enzymatic IC50** ± SAM/NAM competition (verify it is not a substrate via LC-MS for N-methylated product) and **SPR/ITC `Kd`** up to `100 uM`.
   - If `IC50 < 20 uM`, execute mandatory counter-screens: **HLM ± GSH trapping** (S-oxide adduct check), **`hTAS1R2/TAS1R3` PAM assay**, **kinase panel (incl. `LIMK1`)**, **Adenosine `A3`**, **ABCB1 efflux**, **hERG**, and **direct PDF retrieval of WHO FAS 67 & EFSA FGE.301** 90-day rat tables.
   - Unless `IC50` validates in the low-µM range *without* GSH adducts, replace the thiophene sulfur with a metabolically stable bioisostere (e.g., `pyrrolo[2,3-d]pyrimidin-2-one` / `quinazolin-2-one`) rather than advancing `GRAS_14338815` itself.