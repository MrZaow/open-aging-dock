<!-- task_key=red_team_audit:maob_BROAD_04102 | type=red_team_audit | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Red-Team Audit Dossier: SR-2640 (`maob_BROAD_04102`) vs. Human MAO-B (`CHEMBL2039`)

**Verdict:** `DOWNGRADE_RISK` *(prior: `UNCERTAIN_NEEDS_DATA`)*
**Audit Date:** 2026-12-26 | **Candidate:** SR-2640 (`QMPB`, `CHEMBL18132` / HCl `CHEMBL5483041`, PubChem `CID:128355`, `CAS:105350-26-3` / HCl `CAS:146662-42-2`, InChIKey `LMPZHLXYBWGGNT-UHFFFAOYSA-N`)

---

## 1. Executive Critique of Prior Verdict & Hidden Disqualifiers

The prior `UNCERTAIN_NEEDS_DATA` call correctly recognized the absence of experimental MAO-B `IC50`/`Ki` data and human unbound `Cmax` / `Kp,uu`, **but critically understated four disqualifying findings**:

1. **Clinical maturity overstatement (`"Phase 2"`):** ChEMBL lists `max_phase: null` for `CHEMBL18132`; ClinicalTrials.gov v2 returns **0 registered trials**. Human exposure comprises only two small 1991 Danish academic studies: an open-label UC cohort (**n = 8**, 250 mg t.i.d. × 6 wk; `PMID:1677467`) and an **omitted** DBPCT asthma crossover (**n = 9**, single 250 mg dose; `PMID:1928658`, `CHEMBL696014`), which concluded SR-2640 is a **"weak LTD4-antagonist in asthmatics"** (48% shift, 95% CI 11–137%, `<2-fold` shift). An **n = 8, 6-week** cohort cannot rule out idiosyncratic DILI (incidence 1:1,000–1:10,000), GI bleeding, or neuropsychiatric/cardiac toxicity.
2. **Severe missed polypharmacology & DDI burden:** `CHEMBL18132` carries **97 ChEMBL activity records across 60 distinct targets**, with **6 rows ≤ 1 µM** and **31 rows ≤ 10 µM (24 unique targets)**. Key missed flags include **direct COX inhibition (`2.0 µM`)**, **5-LOX (`10 µM`)**, **pan-CYP qHTS inhibition (`CYP1A2 1.0 µM`, `CYP3A4 1.58 µM`, `CYP2C19 5.0 µM`, `CYP2C9/2D6 7.9 µM`)**, **`TrxR1` (`67 nM` qHTS)**, **Geminin/MCF-10A DNA re-replication (`1.16 µM`)**, and **Tau fibril modulation (`8.9–20 µM`)**, atop potent **CysLT1 primary pharmacology (`3–23 nM`)**.
3. **Classic DILI & BBB-exclusion chemotype:** At physiological pH 7.4, SR-2640 is a lipophilic **anionic carboxylic acid** (`ALogP = 5.26`, `est. LogD7.4 ≈ 2.16`) dosed at **750 mg/day**, undergoing hepatic/biliary accumulation, enterohepatic recirculation, and **major O-ester β-glucuronide (acyl glucuronide)** conjugation (`PMID:2161166`).
4. **Unverified hERG/HepG2 clearance:** PubChem returned **HTTP 429** across both pre-fetch and repeat queries, preventing independent verification of `CID:128355` inside `AID:588834` (NCGC U2OS FluxOR thallium-flux hERG qHTS) and `AID:1347168`. ChEMBL contains **0 hERG (`CHEMBL240`)** records for `CHEMBL18132`.

---

## 2. Compound Identity, Physicochemical Profile & Ionization Math

`SMILES: O=C(O)c1ccccc1Nc1cccc(OCc2ccc3ccccc3n2)c1` | Formula: `C23H18N2O3` | MW: **370.41 g/mol** (HCl salt 406.87 g/mol) | `ALogP = 5.26` (**1 Ro5 violation**; literature calculated LogP up to ~6.13) | `TPSA = 71.45 Å²` | `HBD = 2`, `HBA = 4`, `RTB = 6`, `4 aromatic rings` | `QED = 0.48`.

SR-2640 is an **anthranilic acid (fenamate) + 2-quinolylmethoxy ampholyte**. Using approximate pKa values for anthranilic acid (`pKa,a ≈ 4.3`) and 2-alkoxyquinoline (`pKa,b ≈ 4.8`), the Henderson-Hasselbalch neutral fraction `f0 = 1 / [(1 + 10^(pH − pKa,a))(1 + 10^(pKa,b − pH))]` gives:

| Environment | pH | Neutral Fraction (`f0`) | Est. `LogD` (`ALogP=5.26`) | Dominant Species / Implication |
| :--- | :---: | :---: | :---: | :--- |
| Fasted stomach | 1.5 | 5.0 × 10⁻⁴ | 1.96 | Protonated quinolinium cation; poor dissolution |
| Duodenum / pI zone | 5.0 | 0.102 | 4.27 | Peak zwitterion/neutral lipophilicity; salt-limited |
| Jejunum | 6.5 | 6.1 × 10⁻³ | 3.05 | Predominantly carboxylate anion |
| Plasma / CSF | **7.4** | **7.9 × 10⁻⁴** | **2.16** | **>99.9% `-COO⁻` anion; high PPB, low passive BBB** |

Commercial suppliers confirm the neutral solid is **water- and ethanol-insoluble** (DMSO ≥50 mg/mL free acid; 81 mg/mL HCl salt).

---

## 3. Novelty, Structural Plausibility & MAO-B Comparator Benchmarks

- **Target novelty confirmed:** **0** PubMed hits linking SR-2640 to MAO-B/MAO-A; **0** ChEMBL records for `CHEMBL18132` or `CHEMBL5483041` against `CHEMBL2039` (MAO-B) or `CHEMBL1951` (MAO-A). Across the first **500** ChEMBL compounds containing the `2-quinolylmethoxy` motif (`OCc1ccc2ccccc2n1`), **0** MAO-B records exist. Close analogs (`montelukast` `CHEMBL1200681`, `zafirlukast` `CHEMBL603`, `pranlukast` `CHEMBL1085767`, `MK-571` `CHEMBL15177`, `ETH615` `CHEMBL310584`, `mefenamic acid` `CHEMBL686`, `tolfenamic acid` `CHEMBL121626`, `flufenamic acid` `CHEMBL23588`, `diclofenac` `CHEMBL139`) show **0 MAO-B records** and inactive MAO-A (`AC50 > 10–30 µM` where tested). The closest ChEMBL analog (`CHEMBL2042450`, 66.7% Tanimoto, benzyloxy vs quinolylmethoxy) reports only cysteine protease inhibition (`Cathepsin L2 IC50 = 2.1 µM`, `Procathepsin L IC50 = 7.2 µM`).
- **Docking/MD skepticism (`-12.014 kcal/mol`, `1.104 Å` RMSD, `-47.8 kcal/mol`):** Reported contacts (`PRO102`, `LEU171`, `CYS172`, `ILE198`, `ILE199`, `GLN206`, `ILE316`, `TYR326`, `PHE343`, `TYR398`) map onto the classic **bipartite entrance-to-substrate cavity** of hMAO-B (`PDB:2V5Z` safinamide; `PDB:2V61` coumarin). While the linear aromatic ether mimics the length of safinamide, the **apolar cavity lacks a basic Arg/Lys counter-ion** to offset the high desolvation penalty of burying a pH 7.4 **carboxylate anion (`>99.9%` ionized)**. Docking/MD scores of this magnitude on an acid (`max_tanimoto = 0.3143`) frequently reflect neutral-state protonation bias or overstated gas-phase electrostatics; notably, **no MAO-A counter-docking or experimental detergent-controlled assay** has been run.

| Compound (ChEMBL ID) | Status | MAO-B `IC50` (nM) | MAO-A `IC50` (nM) | Key Human PK / CNS Profile |
| :--- | :--- | :---: | :---: | :--- |
| **SR-2640** (`CHEMBL18132`) | Abandoned (n=8/9) | **Not tested** | Not tested | `ALogP 5.26`, anion pH 7.4, acyl-glucuronide, `%F/fu/Kp,uu` unpublished |
| Safinamide (`CHEMBL396778`) | Approved (`PDB:2V5Z`) | 5.2–80 *(~98 rev.)* | 45,000–365,000 | `%F ~95%`, `fu 0.11–0.12`, `Vss 165 L`, 100 mg QD, strong BBB |
| Rasagiline (`CHEMBL887`) | Approved (irrev.) | 4.4–69 | 410–16,440 | Covalent propargylamine, low mg QD, CNS-penetrant |
| Selegiline (`CHEMBL1200904`) | Approved (irrev.) | 6.6–6.8 | 1,700 | Covalent propargylamine, CNS-penetrant |
| Lazabemide (`CHEMBL279390`) | Phase 2 | 91 | >80,000 | Reversible, neutral/basic amide, CNS-penetrant |

*(ChEMBL `CHEMBL2039`/`CHEMBL1951` IC50 ranges verified directly; safinamide `%F`, `fu`, `Vss` from FDA/TGA label summaries.)*

---

## 4. Pharmacokinetics, Acyl-Glucuronide DILI & Free-Concentration Math

`PMID:2161166` (Christensen et al., *Xenobiotica* 1990, 20:417–434; `DOI:10.3109/00498259009046858`) establishes:
- **Absorption (salt-critical):** Potassium salt PO absorption = **~90% (rat)**, **~50% (dog)**, "high" indicated in man; **zwitterion solid = 7% (dog)**.
- **Distribution & Metabolism:** `³H`-QMPB localizes predominantly to **liver, bile, and intestinal lumen** (both PO & IV). Major metabolite = **`O`-ester β-glucuronide (acyl glucuronide)**. Renal excretion negligible across rat, dog, and man; **pronounced enterohepatic recirculation** in rat (and indicated in dog/man).
- **Disease PK shift:** In UC patients (`PMID:1677467`), serum and fecal SR-2640 and β-glucuronide levels were **lower** than in healthy volunteers. Exact human `Cmax`, `AUC`, `t1/2`, `%F`, `fu`, and `Kp,uu` are **not disclosed in open abstracts**.

### Theoretical Free-Concentration Sensitivity (`250 mg` single PO, `MW = 370.41 g/mol`)

Benchmarked to structural analogs: **montelukast** (`>99%` PPB, `%F=64%`, `Vss=8–11 L`, minimal BBB), **zafirlukast** (`>99%` PPB, `Vss≈70 L`, minimal BBB), and **fenamates/diclofenac** (`>99–99.7%` PPB). Upper-bound total peak `Cmax,tot ≤ Dose·F / V` *(real oral peak ~0.5–0.7× due to absorption/clearance lag)*:

| Scenario (`F`, `Vss`) | Upper `Cmax,tot` (µM) | `Cmax,u` (nM) at `fu=0.001 / 0.005 / 0.01` | Est. `Cu,brain` (nM) (`fu=0.005`, `Kp,uu=0.02–0.10`) | Est. Brain Occ. if `IC50=100 nM` |
| :--- | :---: | :---: | :---: | :---: |
| Montelukast-like (`0.5`, `10 L`) | 33.7 | 33.7 / 169 / 337 | 3.4 – 16.9 | 3% – 14% |
| Central (`0.5`, `20 L`) | 16.9 | 16.9 / 84.4 / 169 | 1.7 – 8.4 *(~4.2 at 0.05)* | 2% – 8% *(~4%)* |
| Zafirlukast-like (`0.5`, `70 L`) | 4.8 | 4.8 / 24.1 / 48.2 | 0.48 – 2.4 | <2.5% |

**Translational takeaway:** Even assuming an optimistic `IC50 = 100 nM` (already near approved safinamide), central `Cu,brain ≈ 4 nM` yields **~4% CNS MAO-B occupancy** — requiring an implausible **`IC50 ≤ 4 nM`** for 50% reversible inhibition. At the same dose, **plasma `Cmax,u` (17–169 nM) exceeds CysLT1 `IC50` (3–23 nM) by 1–50×**, leaving **zero selectivity window** over primary leukotriene antagonism. Moreover, **intestinal luminal concentration** (`[I]gut = 250 mg / 0.25 L / 370.41 ≈ 2,700 µM`) and hepatobiliary sequestration vastly exceed measured `COX` (`2.0 µM`) and `CYP` (`1.0–7.9 µM`) potencies.

---

## 5. Polypharmacology, Off-Target, DDI & Chronic Safety Profile

| Assay / Target (`ChEMBL ID`) | Readout | Source / Class | Red-Team Significance |
| :--- | :--- | :--- | :--- |
| CysLT1 / LTD₄ (`CHEMBL1798`/`5645`) | `IC50` **23 nM** (lung); **3 nM** (ileum); `pA2` **8.7** | `PMID:2854067`, `1635053`, `8709092` | Primary target; **montelukast class boxed warning** (neuropsychiatric); zafirlukast hepatotoxicity |
| Cyclooxygenase (`CHEMBL2095157`) | `IC50` **2,000 nM** (`pChEMBL 5.70`) | `CHEMBL1125472` / `PMID:1635053` | **Curated NSAID activity:** GI bleeding, renal/CV risk, fenamate DILI |
| 5-LOX (`CHEMBL312`) | `IC50` **10,000 nM** (`pChEMBL 5.00`) | `CHEMBL1125472` / `PMID:1635053` | Dual arachidonate-cascade perturbation |
| CYP1A2 / 3A4 / 2C19 / 2C9 / 2D6 | `AC50` **1.0 / 1.58 / 5.0 / 7.9 / 7.9 µM** | `CHEMBL1201862` (`AID:1851` qHTS) | **Pan-CYP DDI alert** (esp. hepatic/gut first-pass at 250 mg PO); needs HLM verification |
| TrxR1 (`CHEMBL6035`) | Potency **67 nM** *(unconfirmed qHTS)* | `CHEMBL1794424` (`AID:588453`) | Severe oxidative-stress/cytotoxicity flag if genuine; likely needs orthogonal redox assay |
| Geminin / ATAD5 (`1293278`/`1741209`) | **1.16 µM** / **20.6 µM** *(qHTS)* | `CHEMBL2114843` / `1738317` | DNA re-replication / genotoxicity reporter signals in MCF-10A / HEK293T |
| PMP22 / KAT2A / Tau (`1293298`+) | **1.35 / 1.58 / 8.9–20 µM** *(qHTS)* | `CHEMBL1201862` | Classic lipophilic-acid promiscuity (31 hits ≤10 µM / 24 targets) |
| HCV replicon (Huh7.5) | **+10-fold RNA increase** | `PMID:32179525` (2020) | Opposite of MK-571; CysLT1-mediated hepatic viral-replication enhancement |
| hERG (`CHEMBL240`) / HepG2 | **Not in ChEMBL**; PubChem 429 | Unverified `AID:588834`/`1347168` | FluxOR qHTS misses some lipophilic acids; patch-clamp absent |

**Acyl-glucuronide DILI triad:** SR-2640 combines (a) **750 mg/day dose** (far above the >100 mg/day idiosyncratic DILI threshold), (b) **major O-ester β-glucuronide** formation (analogous to mefenamic acid 1-O-acyl glucuronide, `t1/2 ≈ 16.5 h` at pH 7.4/37°C, covalent albumin adduction & potential BSEP/MRP2 disruption), and (c) **hepatic/biliary accumulation with enterohepatic recycling**. Notably, **zafirlukast** carries FDA warnings for fulminant hepatitis/liver failure.

---

## 6. Formulation, Delivery & IP/FTO Assessment

- **Formulation mitigates absorption, not liability:** Oral K⁺ salt (`PMID:2161166`) or HCl salt solves the 7% zwitterion dog absorption floor; cyclodextrin complexation (demonstrated for analog quinlukast, 10–12× solubility gain via HP-β-CD/M-β-CD; `PMID:15945461`) or lipid/ASDs could further boost dissolution. **However, no oral formulation cures carboxylate BBB exclusion, 3–23 nM CysLT1 saturation, 750 mg/day acyl-glucuronide DILI, or 2 µM COX/pan-CYP flags.**
- **IP / FTO:** Originator disclosures from Leo Pharmaceutical Products (Ballerup, Denmark) date to 1988–1991 (`PMID:2854067`, `2161166`, `1677467`), so 20-year composition-of-matter IP is presumed expired (no specific grant number retrieved via API/search; formal USPTO/EPO clearance remains required before any analog program).

---

## 7. Risk Matrix

| Dimension | Finding | Severity | Evidence |
| :--- | :--- | :---: | :--- |
| Clinical Maturity | Misclassified as Phase 2; abandoned 1991 after weak asthma result (n=9) & tiny open UC study (n=8) | **HIGH** | ChEMBL `max_phase=null`; CT.gov `0` trials; `PMID:1677467`, `1928658` |
| Target Validation | Zero experimental MAO-B/MAO-A data; carboxylate anion poses desolvation mismatch in apolar cavity | **HIGH** | 0 hits `CHEMBL2039`/`1951`; `f0=0.08%` at pH 7.4; `PDB:2V5Z` |
| Hepatotoxicity / DILI | 750 mg/day + liver/bile enrichment + enterohepatic recycling + O-ester β-glucuronide + fenamate class | **CRITICAL** | `PMID:2161166`; zafirlukast FDA warning; mefenamate acyl-gluc. |
| Off-Target / DDI | CysLT1 `3–23 nM` (neuropsych. class warning), COX `2 µM`, 5-LOX `10 µM`, pan-CYP `1–8 µM`, TrxR1 `67 nM` | **CRITICAL** | `CHEMBL18132` (31 hits ≤10 µM / 24 targets); `PMID:1635053`, `32179525` |
| PK / Free Margin / BBB | Expected `fu≤0.01`, `Kp,uu 0.02–0.10` → central `Cu,brain ~4 nM` (~4% occ. if `IC50=100 nM`); 0 margin vs CysLT1 | **HIGH** | Henderson-Hasselbalch; analog FDA labels; `PMID:2161166` |
| hERG / Cytotoxicity | `AID:588834`/`1347168` unverified (HTTP 429); 0 ChEMBL `CHEMBL240` data; Geminin/ATAD5 qHTS signals | **MEDIUM** | PubChem 429; `CHEMBL2114843`/`1738317` |
| Solubility / Salt Form | Water-insoluble; zwitterion dog `%F=7%` (requires K⁺ salt / CD / ASD) | **MEDIUM** | `PMID:2161166`, `15945461`; vendor specs |
| Repurposing Economics | Strictly dominated by approved, BBB-penetrant, selective safinamide/rasagiline/selegiline | **HIGH** | `CHEMBL396778`, `887`, `1200904` labels & IC50s |

---

## 8. Final Decision & Gated Salvage Path

**Do NOT advance SR-2640 as a repurposing candidate for MAO-B** (either CNS or chronic peripheral aging indications). Its combination of `750 mg/day` acyl-glucuronide DILI risk, curated `COX` (`2 µM`) + `CysLT1` (`3–23 nM`) + pan-CYP (`1–8 µM`) polypharmacology, minimal predicted CNS `Cu,brain`, and abandoned tiny 1991 clinical footprint makes direct repurposing strictly inferior to approved MAO-B inhibitors (`safinamide`, `rasagiline`, `selegiline`).

*Optional low-cost scaffold-triage gate (only for **de novo medicinal chemistry**, not repurposing):* (1) test SR-2640 against rhMAO-B and rhMAO-A (± 0.01% Triton X-100 to exclude aggregation) + orthogonal TrxR1 assay; (2) only if `IC50 < 50 nM` reversible and >100× selective over MAO-A, **replace the anthranilic carboxylic acid** with neutral carboxamide/heterocyclic bioisosteres to abolish acyl-glucuronide formation, COX inhibition, high albumin binding, and BBB exclusion, followed by HLM CYP DDI and manual patch-clamp hERG testing.