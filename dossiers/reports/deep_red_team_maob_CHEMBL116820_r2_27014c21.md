<!-- task_key=deep_red_team:maob_CHEMBL116820:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Deep Red-Team Dossier: `maob_CHEMBL116820` (`CHEMBL116820` / MAO-B)

**Verdict: `DOWNGRADE_RISK`** | **Target:** Human Monoamine Oxidase B (`MAOB`, `CHEMBL2039`, `UniProt:P27338`) | **Review Round:** 2 (`tier_c_promising_followup`) | **Prior Rating:** `PROMISING_NOVEL` (rebutted)

---

## Executive Summary

The prior `PROMISING_NOVEL` rating for **`CHEMBL116820`** (`Cc1ccccc1C(=O)Nc1ccc(C(=O)N2CCOc3ccccc32)cc1`; InChIKey `OLQZWHBUNRDXBR-UHFFFAOYSA-N`; `C23H20N2O3`, MW `372.42`, ALogP `4.29`, PSA `58.64` Å², HBD `1`, HBA `3`, RotB `3`, Ar `3`, `Fsp3 = 0.130`, QED `0.75` [`0.7462`]) relied on three fragile assumptions: (i) low Tanimoto (`0.3175`) implies scaffold novelty, (ii) weak rat V2 `IC50` (`4.1 µM`) excludes vasopressin liability, and (iii) `-12.178 kcal/mol` docking predicts potent reversible MAO-B inhibition.

Live multi-source verification across ChEMBL, EuropePMC, UniProt, openFDA, RCSB PDB, ClinicalTrials.gov, and Google Patents overturns that framing:
1. **Not globally novel — Otsuka vaptan lineage:** `CHEMBL116820` was disclosed in **1996** (`PMID:8784453`, *J. Med. Chem.* 39, 3547, `CHEMBL1129629`), the landmark paper yielding **mozavaptan** (`CHEMBL420762`, Phase 4) and the *o*-toluamide-*p*-aminobenzoyl-benzoheterocycle series leading to **tolvaptan** (`CHEMBL344159`, Phase 4). `max_tanimoto = 0.3175` reflects distance from *MAO-B actives only*, not global novelty (83 ChEMBL analogs `>= 50%` similarity).
2. **Clear FTO, exhausted COM IP:** Core 1990s Otsuka patents (`US5753677`, `US5985869`) are **expired** and the 1996 paper is anticipating prior art — no active COM patent block was identified, so **FTO is clear**, but **composition-of-matter patentability is exhausted** (only narrow method-of-use/formulation or novel-analog IP remains).
3. **Zero experimental MAO-B / MD validation:** No MAO-B bioactivity (`CHEMBL2039`), no MD (`md_verdict: null`), and **0 MAO-B hits** across 383 `o-toluamide-p-aminobenzoyl`, 400 `4-acyl-1,4-benzoxazine`, and 400 `3,4-dihydro-2H-1,4-benzoxazine` ChEMBL records. The docking score (`-12.178 kcal/mol`, equivalent to `Kd ≈ 1.18 nM`, pseudo-LE `0.435 kcal/mol/HA`) is likely inflated by lipophilic/aromatic contact area.
4. **Major translational safety liabilities:** Class neighbors show a **6.9–88.6× rat→human V1a** and **1.2–6.7× V2** potency shift (projecting `CHEMBL116820` human V1a `Ki ≈ 87–1,114 nM`), while **tolvaptan** carries an **FDA Boxed Warning for serious/fatal idiosyncratic DILI (IDILI)** driven by metabolite **DM-4103** inhibiting **BSEP (`UniProt:O95342`, `IC50 = 4.15 µM`)** and **MRP4 (`UniProt:O15439`, `IC50 = 4.26 µM`)**.

*(Data-gap note: PubChem PUG REST returned HTTP 429; CID `10595449` from the prior dossier could not be re-queried for PubChem patent/BioAssay counts. UniChem v1 timed out; SureChEMBL REST endpoints returned HTTP 404. ClinicalTrials.gov v2 returned `0` trials for `CHEMBL116820` and `0` for `mozavaptan`, vs `4` matching tolvaptan + hepatotoxicity/DILI.)*

---

## 1. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

| Patent / Prior Art | Assignee / Authors | Priority / Filing / Date | Scope & Relevance to `CHEMBL116820` | Legal Status / Impact |
| :--- | :--- | :--- | :--- | :--- |
| `PMID:8784453` (`DOI:10.1021/jm960133o`, `CHEMBL1129629`) | Otsuka (Ogawa, Kondo, Yamamura et al.) | Published **1996** (*J. Med. Chem.* 39, 3547) | Exact disclosure of `CHEMBL116820` (rat V1a `7,700 nM`, V2 `4,100 nM`) in benzazepine/related-heterocycle V2 series | **Anticipating prior art** — destroys COM novelty for `CHEMBL116820` |
| `US5753677` (*Benzoheterocyclic compounds*) | Otsuka Pharmaceutical Co., Ltd. | Filed **Jun 7, 1995** (App. `08/474,544`; early-1990s chain) | Broad Markush covering benzoxazine/benzazepine vasopressin antagonists incl. 1,4-benzoxazine aminobenzoyl intermediates | **Expired** — public domain; no active COM block |
| `US5985869` (*Benzoheterocyclic compounds*) | Otsuka Pharmaceutical Co., Ltd. | Priority **Apr 19, 1991**; filed Jul 1997; issued Nov 1999 | Benzoheterocyclic scaffolds explicitly including *3,4-dihydro-2H-1,4-benzoxazine* and *4,1-benzoxazepine* motifs | **Expired** — public domain; no active COM block |
| `WO2020010252A1` (fused ring ureas) | Post-2010 filing | Published **2020** | Lists MAO-B inhibitors generically as *combination partners* for neurodegeneration; does not claim `CHEMBL116820` | Active; **low FTO risk** unless combined with claimed fused-ring ureas |
| Exact InChIKey / IUPAC web-patent search | Google Patents | Checked through 2026 | Zero indexed active composition claims found for `OLQZWHBUNRDXBR-UHFFFAOYSA-N` or `1,4-benzoxazine` MAO-B inhibitors | **No active `PATENT_BLOCK` identified** (confirm via commercial SureChEMBL/CAS/SciFinder Markush search) |

**IP Strategy Conclusion:** Naked repurposing of `CHEMBL116820` has **no defensible COM moat**. Value creation requires either (a) **novel analoging** escaping the *o*-toluamide-*p*-aminobenzoyl vaptan pharmacophore (and addressing axial chirality per `PMID:28475329`) or (b) narrow **MAO-B/aging method-of-use** claims with confirmed target engagement, human selectivity, and freedom from DILI.

---

## 2. ChEMBL Close-Analog Selectivity & Species-Shift Audit

Searching ChEMBL against `CHEMBL116820` returns **3 compounds at `>= 70%` similarity** (including self) and **83 compounds at `>= 50%`**, overwhelmingly belonging to the Otsuka vasopressin antagonist series (`CHEMBL1129629`, `CHEMBL1134932`, `CHEMBL1136085`, `CHEMBL2169837`, `CHEMBL3414468`, `CHEMBL4014319`, `CHEMBL6074677`).

| ChEMBL ID | Sim (%) | Scaffold Variation | MW / ALogP | Rat V1a `IC50` (`CHEMBL2868`) | Rat V2 `IC50` (`CHEMBL3766`) | Human V1a `Ki` (`CHEMBL1889`, `P37288`) | Human V2 `Ki` (`CHEMBL1790`, `P30518`) | Other Verified Data / Source |
| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`CHEMBL116820`** | **100.0** | 6-mem 1,4-benzoxazine | 372.42 / 4.29 | **7,700 nM** | **4,100 nM** | *NT* (proj. **87–1,114 nM**) | *NT* (proj. **610–3,314 nM**) | `CHEMBL1129629` (`PMID:8784453`) |
| `CHEMBL332060` | **88.0** | 7-mem 1,5-benzoxazepine | 386.45 / 4.68 | 1,200 nM | **110 nM** | *NT* | *NT* | 37× more potent rV2 (`CHEMBL1129629`) |
| `CHEMBL333135` | **70.9** | 7-mem 4,1-benzoxazepine | 386.45 / 4.42 | **630 nM** | **300 nM** | *NT* | *NT* | 13.7× more potent rV2 (`CHEMBL1129629`) |
| `CHEMBL118829` | 67.9 | 1,4-benzodiazepine (N-Me) | 385.47 / 4.34 | 5,100 nM | 400 nM | *NT* | *NT* | `CHEMBL1129629` |
| `CHEMBL332685` | 65.5 | 1,5-benzodiazepine (N-Me) | 399.49 / 4.73 | 380 nM | **14 nM** | *NT* | *NT* | `CHEMBL1129629` |
| `CHEMBL331164` | 65.5 | tetrahydroquinoline | 370.45 / 4.84 | 1,400 nM | 200 nM | *NT* | *NT* | `CHEMBL1129629` |
| `CHEMBL119793` | 64.3 | tetrahydro-1H-benzazepine | 384.48 / 5.23 | 56 nM | 18 nM | **8.10 nM** *(6.9× shift)* | **2.68–7.20 nM** *(2.5–6.7×)* | **OXTR (`CHEMBL2049`) `Ki = 30.0 nM`** (`PMID:22984902`) |
| `CHEMBL118271` | 61.0 | 5-OH benzazepine | 400.48 / 4.72 | 140 nM | 29 nM | **1.58 nM** *(88.6× shift)* | **7.56 nM** *(3.8×)* | `CHEMBL4014319` (`PMID:28475329`) |
| `CHEMBL420762` (Mozavaptan, Ph4) | 58.1 | 5-NMe₂ benzazepine | 427.55 / 5.29 | 1,400 nM | 12 nM | **195 nM** *(7.2× shift)* | **9.42–9.70 nM** *(1.2–1.3×)* | OXTR `Ki = 660 nM`; hERG/MAO-A `AC50 > 30 µM` (`PMID:37468498`) |
| `CHEMBL344159` (Tolvaptan, Ph4) | <50* | 7-Cl-5-OH, *m*-Me-benzoyl | 448.95 / 5.68 | — | — | **32–296 nM** | **0.43–2.4 nM** | hERG/MAO-A `AC50 > 30 µM`; **FDA Black Box DILI** |

*\*Tolvaptan is below 50% similarity by ChEMBL fingerprint due to Cl/2-Me substitution, yet shares the exact pharmacophore. Also note `CHEMBL4075127` / `CHEMBL4104877` (61.0% sim, enantiomers of `CHEMBL118271`): hV1a `Ki = 1.03–1.85 nM`, hV2 `Ki = 4.87–8.3 nM` (`PMID:28475329`).*

**Key SAR & Stereochemical Insights:**
- **Species-shift blind spot:** Across matched pairs, human V1a affinity is **6.9× to 88.6× stronger than rat**, and human V2 is **1.2× to 6.7× stronger**. Dismissing `CHEMBL116820` as "weak rat V2 (`4.1 µM`)" ignores **projected human V1a `Ki ≈ 87–1,114 nM`** and **hV2 `Ki ≈ 610–3,314 nM`**, plus unmeasured **OXTR (`CHEMBL2049`)** risk (`30 nM` on `CHEMBL119793`).
- **Conformational / docking plausibility check:** `PMID:28475329` (*J. Med. Chem.* 2017) and `PMID:25774991` (*J. Med. Chem.* 2015) prove this *N*-benzoyl-*o*-toluamide scaffold exhibits **axial chirality (`aS`)** governing receptor recognition. Meanwhile, the crystal structure of human MAO-B with reversible benchmark **safinamide** (PDB `2V5Z`, **1.6 Å**, `PMID:17915852`) favors linear, lower-lipophilicity ligands (`SAFINAMIDE`: MW `302.35`, ALogP `2.37`, Ar `2`, QED `0.83`; `SEMBRAGILINE`: MW `342.37`, ALogP `2.65`, Ar `2`, QED `0.91`) threading past the **ILE199** gate toward **TYR398/TYR435/FAD**. A bulky, bent, 3-aromatic-ring bis-amide (`Fsp3 = 0.130`, `ALogP = 4.29`, Wager 2010 CNS MPO ≈ **`4.02/6.00`** — penalized on cLogD `0.00/1.00` and cLogP `0.36/1.00`) lacks a validated reversible MAO-B anchor and warrants urgent physics-based MD / MM-PBSA before trusting `-12.178 kcal/mol`.
- **MAO-B / MAO-A / hERG substructure check:** Querying ChEMBL returned **0 MAO-B hits** among 383 `o-toluamide-p-aminobenzoyl` analogs, 400 `4-acyl-1,4-benzoxazine` analogs, and 400 `3,4-dihydro-2H-1,4-benzoxazine` analogs. One `4-acyl-1,4-benzoxazine` hit (`CHEMBL272702`, `PMID:18248991`) showed **`KCNH2`/hERG `IC50 = 10,000 nM`** — modest baseline alert.

---

## 3. Structural Alerts, Reactive Metabolites & Assay Interference

- **ChEMBL automated alerts (`compound_structural_alert`):** **`0` alerts** for *both* `CHEMBL116820` **and** `TOLVAPTAN` (`CHEMBL344159`) — demonstrating that SMARTS filters miss **non-obvious hepatic transporter and metabolic DILI**! (Tolvaptan is negative in Ames, CHO/CHL chromosomal aberration, and rat micronucleus assays per FDA Jynarque label, yet still carries an **FDA Boxed Warning** for fatal acute liver failure.)
- **Manual medicinal-chemistry metabolic liabilities:**
  1. **Internal *p*-aminobenzoyl anilide cleavage** → could release a **primary aromatic amine** (`4-amino-N-benzoxazine-benzamide` / *p*-aminobenzoic motif) → classic **Ames / CYP1A2 *N*-hydroxylation** alert requiring S9-activated Ames verification.
  2. **3,4-Dihydro-2H-1,4-benzoxazine ring oxidation** → secondary aniline/aryl-ether system analogous to *o*-aminophenols; oxidative ring-opening can generate electrophilic ***o*-quinone imine** intermediates capable of GSH depletion, covalent protein adduct formation, and **idiosyncratic DILI**.
  3. **CYP3A4 (`UniProt:P08684`) liability** → tolvaptan is metabolized almost exclusively by CYP3A4 (ketoconazole 200 mg ↑ `AUC` **5.4×**, ↑ `Cmax` **3.5×**, FDA label); *o*-methyl benzoyl/benzoxazine oxidation risks major DDI liability and long-lived carboxylic-acid metabolites analogous to **DM-4103** (oxobutyric acid metabolite, `t1/2 > 150 h`).
- **Physicochemical & assay-interference risks:** Neutral, rigid, flat (`Fsp3 = 0.130`, 3 Ar rings, `ALogP = 4.29`, 2 amides) → high **crystal-lattice energy**, **poor kinetic solubility (<10 µM likely)**, and **colloidal aggregation** risk in biochemical MAO-B fluorescence (Amplex Red / HRP-coupled) assays. Requires non-ionic detergent (0.01% Triton X-100) control, orthogonal LC-MS/HPLC kynuramine readout, and UV/fluorescence quenching control.

---

## 4. Clinical PK Benchmark & Free-Concentration (`Cmax,u`) Liability Math

No human PK, `fu`, or MAO-B `IC50` exists for `CHEMBL116820`. We benchmark against **safinamide** (reversible MAO-B clinical standard, FDA Xadago label) and **tolvaptan** (vaptan class PK/DILI standard, FDA Jynarque label; `PMID:26507107`, `PMID:27655350`, `PMID:32748396`, `PMID:39495155`):

- **Safinamide (`CHEMBL396778`, 100 mg PO):** `Cmax,tot ≈ 646 ng/mL` (`2.14 µM` SD; `3.20–4.27 µM` SS at 1.5–2× accum.), `fu = 0.11–0.12` → `Cmax,u = 235–256 nM` (SD) / **`353–513 nM` (SS)**. Against hMAO-B `IC50 = 80 nM` (`CHEMBL1153579`; range `7.67–450 nM`), `Cmax,u/IC50 ≈ 3.1×` (SD) to **`5.4×` (SS)** → **76–84% reversible occupancy**; `>1,000×` MAO-A selectivity (`Ki = 365 µM`); QTc negative at 350 mg; Ames/micronucleus negative.
- **Tolvaptan (`CHEMBL344159`, 90/30 mg split-dose ADPKD):** `Cmax,tot ≈ 400–700 ng/mL` (`0.89–1.56 µM`, class `1–2 µM`), `fu < 0.02` (`>98%` bound, ~99%) → **`Cmax,u ≈ 10–40 nM`**, driving `4.2–93×` over hV2 `Ki` (`0.43–2.4 nM`; +4 L/day urine output, ~7 L/day total). **QTc negative** up to 300 mg/day × 5 days; **P-gp substrate/inhibitor** and BCRP inhibitor. Critically, **DM-4103** accumulates to **`>10 µM`** plasma, inhibiting **BSEP `IC50 = 4.15 µM` (`Cmax/IC50 > 2.4×`)**, **MRP4 `IC50 = 4.26 µM`**, and **NTCP `IC50 = 16.3 µM`** (parent tolvaptan: BSEP `31.6 µM`, NTCP `~41.5 µM`).

**`CHEMBL116820` Unbound-Exposure Matrix (80% MAO-B occupancy target: `Cmax,u = 4 × Ki,MAOB`, assuming `K_p,uu = 1`):**

| Assumed `Ki,MAOB` | Required `Cmax,u` | Assumed `fu` *(analog range)* | Required `Cmax,tot` (`µM` / `ng/mL`) | Proj. hV1a Occ. *(`87–1,114 nM`)* | Proj. hV2 Occ. *(`610 nM`)* | Ratio vs Tolvaptan BSEP `IC50` (`31.6 µM`) | Feasibility |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **10 nM** *(optimistic)* | 40 nM | `0.02` (`0.01–0.05`) | **2.00 µM** (`745`) [`0.8–4.0 µM`] | 3.5–31.5% | 6.2% | `0.06×` [`0.03–0.13×`] | Marginal *only if* `Ki ≤ 10 nM` **and** no DM-4103-like metabolite forms |
| **100 nM** *(~safinamide)* | 400 nM | `0.02` (`0.01–0.05`) | **20.0 µM** (`7,448`) [`8.0–40.0 µM`] | **26.4–82.1%** | **39.6%** | **`0.63×`** [`0.25–1.27×`] | **FAIL** — breaches `0.1×` BSEP DILI flag; overt V1a/V2 aquaresis risk |
| **1,000 nM** *(weak hit)* | 4,000 nM | `0.02` (`0.01–0.05`) | **200 µM** (`74,484`) [`80–400 µM`] | **78.2–97.9%** | **86.8%** | **`6.33×`** [`2.53–12.7×`] | **UNVIABLE** — solubility, DILI, and V1a/V2 collapse |

*If `CHEMBL116820` is a **P-gp substrate** like tolvaptan (`K_p,uu < 1`, e.g., `0.2–0.5`), required systemic `Cmax,tot` increases **2–5×**, pushing even the `10 nM` scenario into tolvaptan's hepatotoxicity band (`4–20 µM`).* **Chronic vs. pulse dosing:** Reversibility permits lower steady-state peak-to-trough swings than irreversible propargylamines only if `t1/2 ≈ 12–24 h` and *no* long-lived accumulating acid metabolite (`t1/2 > 150 h` like DM-4103) forms; pulse dosing is incompatible with sustained CNS MAO-B inhibition (`>80%` required pharmacodynamically).

---

## 5. Structured FTO & Translational Liability Matrix

| Liability Domain | Risk Level | Key Evidence / Quantitative Benchmark | Required Gate / Counter-Screen |
| :--- | :---: | :--- | :--- |
| **Patent FTO / Active Block** | **LOW** | 1996 prior art (`PMID:8784453`); `US5753677`/`US5985869` expired; no active MAO-B COM patent found | Full CAS/SciFinder + SureChEMBL Markush FTO check prior to hit-to-lead |
| **COM Patentability / IP Moat** | **HIGH** | Directly disclosed in 1996 *J. Med. Chem.* (`CHEMBL1129629`) | Design novel non-vaptan analogs; avoid *o*-toluamide-*p*-aminobenzoyl core |
| **Primary Target (MAO-B) Validity** | **HIGH** | `0` wet-lab assays; `0` MD; `0/1,183` related analogs active; extreme `-12.18 kcal/mol` pseudo-LE `0.435` | Recombinant hMAO-B (`P27338`) `IC50`/`Ki` ± detergent, dilution reversibility, & 100 ns MD vs `2V5Z` |
| **Selectivity: MAO-A / V1a / V2 / OXTR** | **HIGH** | Species shift projects hV1a `87–1,114 nM`, hV2 `610–3,314 nM`; analog `CHEMBL119793` OXTR `30 nM` | Human recombinant **V1a, V2, OXTR, MAO-A** `IC50`/`Ki` panel (require `>= 100×` selectivity) |
| **DILI / Bile Acid Transporters** | **HIGH** | Tolvaptan FDA **Boxed Warning**; DM-4103 BSEP `4.15 µM`, MRP4 `4.26 µM`, NTCP `16.3 µM` (`PMID:26507107`) | **BSEP/MRP4/NTCP** vesicle `IC50` for parent **and** human hepatocyte MetID + GSH/Cys trapping |
| **Mutagenicity (AMES) / Genotox** | **MED-HIGH** | Tolvaptan Ames/clastogenicity negative, *but* anilide cleavage & benzoxazine *o*-quinone imine alerts unprobed | Mini-Ames (`±S9`) + in vitro micronucleus; monitor hydrolyzed primary aniline metabolite |
| **hERG / QT Prolongation** | **LOW-MED** | Tolvaptan/mozavaptan hERG `AC50 > 30 µM` & QTc negative (300 mg), but `CHEMBL272702` hERG `10 µM` | Manual patch-clamp `KCNH2` (`Q12809`) `IC50` (require `IC50 / Cmax,u >= 30×`) |
| **CYP3A4 DDI / Brain Penetration** | **HIGH** | Tolvaptan CYP3A4 (5.4× AUC w/ ketoconazole), P-gp substrate, `fu < 0.02`; CNS MPO ≈ `4.02` | Human/rat microsome Cl_int, CYP3A4/TDI, MDCK-MDR1 `ER`/`K_p,uu`, equilibrium dialysis `fu` |

---

## 6. Recommended Action & Kill Criteria

**Downgrade `CHEMBL116820` from `PROMISING_NOVEL` lead to `DOWNGRADE_RISK` (deprioritized scaffold-repurposing probe).** Only advance to hit-to-lead if all **Phase-0 Go/No-Go gates** pass at `<$10k` external assay cost: (1) orthogonal (detergent-controlled) hMAO-B **`Ki <= 30 nM`** with demonstrated reversibility and `>100×` hMAO-A selectivity; (2) human **`V1a / V2 / OXTR Ki > 3 µM`** (`>= 100×` margin over MAO-B); (3) **`BSEP IC50 > 30 µM`**, no accumulating acid metabolite in human hepatocytes, and clean **GSH/Cys trapping**; (4) `MDCK-MDR1 ER < 2.5` and `fu >= 0.05`. Failure on **V1a/V2 (<1 µM)** or **hMAO-B (>100 nM)** is an **immediate kill** — pivot to lower-logP, linear, non-vaptan reversible MAO-B scaffolds modeled on safinamide/sembragiline (`2V5Z`).