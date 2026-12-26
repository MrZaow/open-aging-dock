<!-- task_key=deep_red_team:ephx2_CHEMBL117669:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CHEMBL117669` × Soluble Epoxide Hydrolase (sEH / `EPHX2`, `CHEMBL2409`)

**Verdict: `DOWNGRADE_RISK`** (High-Confidence Downgrade from Round 1 `PROMISING_NOVEL`)  
**Task Key:** `deep_red_team:ephx2_CHEMBL117669:r2` | **Review Round:** 2 | **Date:** 2026-12-26

---

## 1. Executive Summary & Correction of Round-1 Errors

Round 1 rated `CHEMBL117669` (`CID 44343631`; `BindingDB: 50148364`; `InChIKey: LVOGMNHMHJMCPC-AATRIKPKSA-N`) as `PROMISING_NOVEL` based on a `-11.181 kcal/mol` consensus docking score (`QED 0.6713`), alleged *"0 PubMed hits"*, and alleged *"weak tPA 5.8 uM"* off-target activity. Deep multi-database verification refutes both Round-1 premises and uncovers **four compounding translational liabilities**:

1. **False novelty claim (`PMID: 15177456`):** `CHEMBL117669` is published in Gopalsamy *et al.* (Wyeth Research, *Bioorg. Med. Chem. Lett.* 2004, 14(13):3477–3480; DOI: `10.1016/j.bmcl.2004.04.058`; doc `CHEMBL1147467`), which defeats strict literature-novelty claims and narrows composition-of-matter (CoM) patentability.
2. **ChEMBL target mis-annotation (PAI-1, not tPA):** In `CHEMBL1147467`, ChEMBL mapped `assay CHEMBL812494` to `CHEMBL1873` (tissue-type plasminogen activator, tPA). However, Gopalsamy *et al.* optimized **plasminogen activator inhibitor-1 (PAI-1 / `SERPINE1`)** inhibitors in a coupled tPA/PAI-1 assay—confirmed by `CHEMBL116137` (compound **I-17**), recorded in `CHEMBL812494` at `IC50 = 390 nM` (`0.39 µM`), matching the published PAI-1 `IC50 = 0.39 µM`. Thus `CHEMBL117669` (`IC50 = 5,800 nM`, `pChEMBL = 5.24`) is a documented **5.8 µM PAI-1 inhibitor**, not a tPA inhibitor. Across `5,243` total `CHEMBL2409` (`EPHX2`) activity records, **`CHEMBL117669` and all four tested series analogs have 0 experimental sEH measurements**.
3. **Missing canonical sEH catalytic pharmacophore & unvalidated pose:** Human `EPHX2` (`UniProt: P34913`) utilizes `Asp335` (nucleophile), `Tyr466` (proton donor), `His524` (proton acceptor), and `Tyr383` (epoxide-polarizing/substrate-binding residue). Potent urea/amide inhibitors clamp both `Asp335` and `Tyr383`/`Tyr466`. `CHEMBL117669`'s docked contacts (`ASP335_A, GLN384_A, GLY523_A, LEU408_A, LEU499_A, MET339_A, SER412_A, THR360_A, TRP336_A, TRP525_A`) **omit `TYR383`, `TYR466`, and `HIS524`**, `md_verdict` is `null` (no OpenMM validation), and the structure contains an **unassigned chiral methine** (`CC(/C=C/c1...)n1oc(=O)[nH]c1=O`, *E*-alkene defined, *R/S* undefined).
4. **Structural instability, reactive metabolites & promiscuous neighborhood:** The acidic `1,2,4-oxadiazolidine-3,5-dione` ring contains a labile **`N–O` bond** and sits on a **secondary *p*-alkoxycinnamyl carbon** (solvolysis/alkylation & *O*-debenzylation quinone-methide risks), while its `meta-CF3-benzyloxy-phenyl` + acid-bioisostere motif recurs across nanomolar **MAO-B/A**, **FFAR1/GPR40**, and micromolar **PTP1B** hits.

---

## 2. Molecular Profile & Structural / Assay-Interference Audit

| Property (`CHEMBL117669`) | Value (Source: ChEMBL API) | Translational Assessment |
| :--- | :--- | :--- |
| Formula / Exact Parent | `C20H17F3N2O4` / `MW 406.36` | Borderline high MW; `29` heavy atoms, `NP-likeness -0.61` |
| `ALogP` / `TPSA` / `QED` | `4.00` / `77.23 Å²` / `0.67` (`0.6713`) | High neutral lipophilicity; **acidic dione (`pKa ≈ 2–5`)** is anionic at pH 7.4 |
| `HBA` / `HBD` / `RTB` / Rings | `5` / `1` / `6` / `3` aromatic | `Ro5 = 0`, `Ro3 = N`; 3 aryl rings increase PPB, hERG & aggregation risk |
| Stereochemistry | `(E)`-alkene; **unassigned `R/S` center** | Racemate likely screened; enantiomer-specific sEH/off-target binding unknown |
| Automated Alerts (ChEMBL) | `compound_structural_alerts = []` | **False negative**—misses `N–O` ring & *p*-alkoxycinnamyl leaving group |

**Manual Medicinal-Chemistry & Assay-Interference Flags:**
* **Labile `N–O` heterocycle (`1,2,4-oxadiazolidine-3,5-dione`):** Acts as a carboxylic acid bioisostere (`N4-H` deprotonated at pH 7.4). Unlike simple ureas, the cyclic `N–O` bond is susceptible to reductive/hydrolytic cleavage yielding ring-opened ureas, carbamates, or hydroxylamines. **Agrochemical precedent:** **methazole** (`CAS: 20354-26-1`; `2-(3,4-dichlorophenyl)-4-methyl-1,2,4-oxadiazolidine-3,5-dione`; rat metabolism `PMID: 4150993`) is listed under **California Proposition 65** (Dec 1, 1999) for **developmental toxicity** based on U.S. EPA hazard evaluations.
* **Secondary *para*-alkoxycinnamyl electrophile / solvolysis risk:** Placing an acidic heterocycle (`pKa ≈ 2–5`, good leaving group) at the benzylic-vinylogous `C(CH3)(CH=CH–C6H4–p-OR)` position facilitates `SN1` ionization to a resonance-stabilized *p*-alkoxycinnamyl carbocation (oxocarbenium character) → **DNA/protein alkylation (AMES mutagenicity) and covalent GSH-adduct DILI risk**. In addition, CYP *O*-debenzylation of the `3-(CF3)benzyl` ether exposes a *p*-hydroxycinnamyl phenol susceptible to **quinone-methide** oxidation.
* **Assay-interference risks:** Although not a classic PAINS scaffold, `ALogP = 4.00` with three aromatic rings and a conjugated `p-alkoxy-(E)-styryl` chromophore creates moderate **colloidal aggregation** risk at µM concentrations and **UV/fluorescence quenching or autofluorescence** liability in standard fluorogenic sEH assays (`CMNPC`/`MNPC`). Orthogonal LC-MS/MS `14,15-EET → 14,15-DHET` quantitation with `0.01%` Tween-20 detergent control is mandatory.

---

## 3. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

Direct lookup on Google Patents HTML and EBI UniChem confirms **`CHEMBL117669` has 0 SureChEMBL entries** (`chembl`, `pubchem: 44343631`, `bindingdb: 50148364` only) and **`0` exact `LVOGMNHMHJMCPC` matches** in patent search. All identified legacy oxadiazolidinedione patent families are **non-enforced**:

| Patent / Publication | Assignee | Priority / Filing / Pub | Verified Legal Status | Relevance to `CHEMBL117669` / sEH |
| :--- | :--- | :--- | :--- | :--- |
| `US7141592B2` | Wyeth LLC | `2003-09-25` / `2004-09-23` / `2006-11-28` | **Expired - Fee Related** | Substituted oxadiazolidinediones (PAI-1); exemplifies `3-(CF3)benzyloxy` indole/biphenyl analogs |
| `US7351726B2` | Wyeth LLC | `2003-09-25` / `2004-09-23` / `2008-04-01` | **Expired - Fee Related** | Substituted oxadiazolidinediones (PAI-1) |
| `EP1680107A1` / `WO2005030203A1` | Wyeth LLC | `2003-09-25` / `2004-09-24` / `2006-07-19` | **Withdrawn / Ceased** | PAI-1 oxadiazolidinediones; `3-(CF3)benzyloxy` examples |
| `AU2004275846A1` / `WO2005030204A1` | Wyeth LLC | `2003-09-25` / `2004-09-24` / `2005-04-07` | **Abandoned / Ceased** | PAI-1 oxadiazolidinediones |
| `US5480896A` | Wyeth LLC | `1994-01-27` / `1994-01-27` / `1996-01-02` | **Expired - Lifetime** | Aralkyl-1,2,4-oxadiazolidine-3,5-diones (PTP1B / antihyperglycemic) |
| `WO2007123225A1` | Astellas Pharma | `2006-04-24` / `2007-04-23` / `2007-11-01` | **Ceased** | `1,2,4-oxadiazolidine-3,5-dione` GPR40/FFAR1 agonists |
| `PMID: 15177456` (Non-patent) | Wyeth Research | Published `2004-07-05` | **Public Domain Prior Art** | Discloses `CHEMBL117669` series (`CHEMBL1147467`); **blocks broad CoM novelty** |

**FTO Conclusion (`NO PATENT_BLOCK`, narrowed IP upside):** No active composition-of-matter or sEH/aging method-of-use blocking patent was identified for `1,2,4-oxadiazolidine-3,5-dione` + `EPHX2` (`0` EuropePMC hits for `oxadiazolidinedione AND (epoxide hydrolase OR EPHX2)`). However, `PMID: 15177456` precludes broad CoM claims, restricting any future IP to narrow **method-of-use / formulation / single-enantiomer** claims. Commercial advancement still requires formal counsel Markush search of active CN/JP/EP continuations and UC Davis / EicOsis broad sEH-use portfolios.

---

## 4. ChEMBL Close-Analog Selectivity & Off-Target Clusters

At the strict **`≥ 0.70` Tanimoto** threshold, ChEMBL returns **0 non-self analogs**. The closest neighbor is `CHEMBL444795` (`68.3%`). Extending to **`0.40–0.68` Tanimoto** (`46` neighbors) exposes **four potent privileged off-target clusters** sharing the `1,2,4-oxadiazolidine-3,5-dione` warhead and/or exact `3-(CF3)benzyloxy-phenyl` pharmacophore:

| Analog ID | Tanimoto | Shared Motif | Target (ChEMBL ID) | Potency | Primary Source |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CHEMBL117669` | `100.0%` | Candidate | PAI-1* (`CHEMBL1873`†) | `IC50 = 5,800 nM` | `CHEMBL1147467` / `PMID: 15177456` |
| `CHEMBL444795` | `68.3%` | Dione + cinnamyl (`3,4-diCl-BnO`) | PAI-1* (`CHEMBL1873`†) | `IC50 = 6,100 nM` | `CHEMBL1147467` / `PMID: 15177456` |
| `CHEMBL116137` | `51.4%` | Dione + `3,5-diCF3-BnO` (**I-17**) | PAI-1* (`CHEMBL1873`†) | `IC50 = 390 nM` | `CHEMBL1147467` / `PMID: 15177456` |
| `CHEMBL266874` | `57.1%` | Dione + `CF3`-aryl-oxazole | PTP1B (`CHEMBL2371`) | `49%` inhibition | `CHEMBL1132971` / `PMID: 10715163` |
| `CHEMBL7084` | `46.7%` | Dione + `3,5-diCF3-PhO` | PTP1B / PAI-1* | `12,000 nM` / `5,290 nM` | `PMID: 10715163` / `15177456` |
| `CHEMBL7251` | `44.7%` | Dione + `3,5-diCF3-BnO` | PTP1B / PAI-1* | `4,100 nM` / `9,400 nM` | `PMID: 10715163` / `15177456` |
| `CHEMBL5220869` | `47.1%` | `3-CF3-BnO-Ph` (isatoic anh.) | MAO-B / MAO-A | `4.7 nM` / `83 nM` | `CHEMBL5214951` / `PMID: 36179486` |
| `CHEMBL143555` | `43.5%` | `3-CF3-BnO-Ph` (coumarin) | hMAO-B / MAO-A | `4.27 nM` / `1,905 nM` | `CHEMBL1137393` / `PMID: 17034132` |
| `CHEMBL3770874` | `46.0%` | `3-CF3-BnO-Ph` (acetophenone) | MAO-B (`CHEMBL2039`) | `58.2 nM` | `CHEMBL3769324` |
| `CHEMBL1773257` | `42.4%` | `3-CF3-BnO-Ph` + acid (`CO2H`) | FFAR1/GPR40 (`CHEMBL4422`) | `EC50 = 83.2 nM` | `CHEMBL1773039` / `PMID: 24900217` |
| `CHEMBL475053` | `41.1%` | **Dione Na⁺ salt** + biaryl-BnO | FFAR1/GPR40 (`CHEMBL4422`) | `EC50 = 260 nM` | `CHEMBL1141015` / `PMID: 18993064` |
| `CHEMBL485403` | `40.3%` | `3-CF3-BnO-Ph` + pyrazolidinedione | FXR (`CHEMBL2047`) | `EC50 = 6,920 nM` | `CHEMBL1142452` / `PMID: 18815030` |
| `CHEMBL5429661` | `44.4%` | `3-CF3-BnO-Ph` + `CO2H` | NR4A2 (`CHEMBL5002`) | `EC50 = 18,000 nM` | `CHEMBL5390264` / `PMID: 37918435` |

*\*Paired PAI-1 inhibition readout; †ChEMBL mis-maps `CHEMBL812494` to `tPA` (`CHEMBL1873`).*  
**Key takeaway:** Acidic GPR40/FFAR1 cross-reactivity is especially alarming—**fasiglifam (`TAK-875`)**, a lipophilic acidic FFAR1 agonist, was **terminated in Phase 3 for idiosyncratic DILI** (`PMID: 30459247`, `PMID: 30880443`) driven by BSEP/bile-acid transporter inhibition (`PMID: 28108665`), reactive metabolites/mitochondrial stress (`PMID: 28206647`), and ROS (`PMID: 29429148`). Although clinical PAI-1 inhibitor `TM5614` showed low bleeding rates, dual sEH/PAI-1 pharmacology still mandates coagulation monitoring (PT/aPTT, bleeding time).

---

## 5. Clinical sEH Benchmarks & Free-Concentration (`Cmax,u`) Math

| Agent (`ChEMBL ID`) | MW / `ALogP` | Human sEH Potency | Clinical PK & Status | Unbound `Cmax,u` Math |
| :--- | :--- | :--- | :--- | :--- |
| **EC5026** (`CHEMBL4752759`) | `405.39` / `3.88` (HPLC `LogP 5.98`, sol `11 µg/mL`) | `Ki < 0.05 nM`, RT `0.53 h` (`PMID: 33007552`) | Ph1a SAD `NCT04228302` (`PMID: 39300734`); `t1/2 41.8–59.1 h` (`59.5 h` fed / `66.9 h` fasted); Ph1/2 PD `NCT07142044` | `PPB 99.8%` (`fu = 0.002`, `CHEMBL612558`). `2/8/16/24 mg`: `Cmax = 4.69 / 82.7 / 220 / 301 ng/mL` (`11.6 / 204 / 543 / 742 nM`) → **`Cmax,u = 0.023 / 0.408 / 1.09 / 1.49 nM`** (**`>0.46× / >8.2× / >21.7× / >29.7× Ki`**) |
| **GSK2256294** (`CHEMBL3818875`) | `447.47` / `3.40` | `IC50 = 0.027 nM` rh-sEH; `0.66 nM` HEK293; `6.83 nM` whole blood | Ph1/2 `NCT01762774`, `NCT03318783`, `NCT03486223` (`PMID: 23434473`, `26620151`); `t1/2 25–43 h`; `99.8%` inhib at `20 mg` | High potency drives QD full engagement (`PPB` not disclosed in `PMID: 26620151`); no serious drug-related AEs |
| **AR9281** (`CHEMBL436774`) | `319.45` / `2.27` | `IC50 = 7–15 nM`; `Ki = 19.5 nM`; HUVEC `57 nM` | Ph2a `NCT00847899` (`PMID: 21211973`, `21422238`); `t1/2 3–5 h`; **discontinued** | Required `250–500 mg` doses for `≥90%` inhibition over `8–12 h` |
| **`CHEMBL117669`** | `406.36` / `4.00` | **Unknown (`0` records)** | Preclinical catalog (no PK, PPB, `t1/2`, tox) | See sensitivity model below |

**Free-Concentration Gap Analysis for `CHEMBL117669` (`MW = 406.36`, acidic dione → high albumin binding expected, `fu ≈ 0.002–0.01`):**
* At EC5026's top SAD exposure (`301 ng/mL = 740.7 nM` total): `Cmax,u = 1.48 nM` (`fu = 0.002`), `7.41 nM` (`fu = 0.01`), or `37.0 nM` (`fu = 0.05`). Against a hypothetical unoptimized docking-hit potency of `IC50 = 100 nM` (optimistic) or `1,000 nM` (realistic), **`Cmax,u / IC50` is only `0.0015–0.37×`**—far below the `≥1–10×` threshold for sustained sEH coverage.
* **Required total `Cmax` to achieve `Cmax,u = 1× / 10× IC50`:**
  * If `sEH IC50 = 100 nM`: **`50 / 500 µM` (`20.3 / 203 µg/mL`)** at `fu = 0.002`, or **`10 / 100 µM` (`4.1 / 40.6 µg/mL`)** at `fu = 0.01`.
  * If `sEH IC50 = 1,000 nM`: **`500 / 5,000 µM` (`203 / 2,032 µg/mL`)** at `fu = 0.002`, or **`100 / 1,000 µM` (`40.6 / 406 µg/mL`)** at `fu = 0.01`.
* **Selectivity & safety collapse:** Even at `Cmax,total = 10 µM` (`fu = 0.01`), free exposure (`100 nM`) approaches `1/58` of `PAI-1 IC50` (`5,800 nM`) and risks breaching **hERG `30×` safety margin** unless `hERG IC50 > 3 µM` (or **`>30 µM`** at `1 µM` free), while `100 µM` total (`1 µM` free) directly hits `PAI-1` (`0.17×`) and likely triggers **FFAR1/MAO-B/PTP1B/DILI**.
* **Chronic vs. pulse feasibility:** sEH biology requires sustained `≥90%` EET preservation (`t1/2 ≥ 24 h` for QD dosing, as shown by `AR9281`'s failure at `t1/2 = 3–5 h`). Pulse dosing is mechanistically mismatched, and **chronic aging/longevity dosing is unacceptable** for a labile `N–O` / allylic-alkylating acid bioisostere without sub-nM potency.

---

## 6. Consolidated FTO, Safety & Liability Gate Table

| Liability Domain | Status / Risk | Key Quantitative Evidence / Mechanism | Required De-Risking Experiment / Go-No-Go Gate |
| :--- | :--- | :--- | :--- |
| **FTO / Patents** | **Low–Mod** (No block) | `US7141592B2`, `US7351726B2` expired; `EP1680107A1` withdrawn; `WO2007123225A1` ceased; `PMID: 15177456` public prior art | Legal Markush review (CN/JP/EP + EicOsis sEH-use filings); plan scaffold hop for CoM IP |
| **Primary Target** | **High** (Unproven) | `0` `CHEMBL2409` records; misses `TYR383`/`TYR466`/`HIS524`; `md_verdict = null`; undefined `R/S` | Chiral separation + detergent LC-MS `14,15-EET` sEH assay (`Go: IC50 < 50 nM`); 100 ns OpenMM MD |
| **Selectivity Panel** | **High** | PAI-1 `5.8 µM` (`I-17 = 0.39 µM`); `0.4–0.57` neighbors hit MAO-B (`4.3 nM`), FFAR1 (`83–260 nM`), PTP1B (`4.1 µM`), FXR (`6.9 µM`) | Counter-screen PAI-1 (`SERPINE1`), tPA, MAO-A/B, FFAR1/GPR40, PTP1B, FXR (`Go: >100×` margin) |
| **AMES / Genotox** | **High** | Secondary *p*-alkoxycinnamyl `N`-dione solvolysis → oxocarbenium carbocation | Mini-AMES ± S9 + aqueous pH 2/7.4 stability LC-MS & GSH trapping |
| **hERG / QT** | **Mod–High** | `ALogP 4.00`, 3 aryl rings; clinical `Cmax,u` unclear (`0` experimental data) | Manual patch-clamp hERG (`Go: IC50/Cmax,u > 30×`, ideally `>10 µM`) |
| **DILI / Hepatic** | **High** | Labile `N–O` bond; *O*-debenzylation quinone-methide; FFAR1/TAK-875 class DILI (`PMID: 30459247`) | Human hepatocyte microsomal stability + GSH/KCN trapping + BSEP inhibition + mitochondrial tox |
| **PK / `Cmax,u`** | **High** | `ALogP 4.00` acidic ring predicts `fu ≤ 0.002–0.01` (vs EC5026 `99.8%` PPB) | Human/mouse PPB (RED), LogD7.4, kinetic solubility, mouse PO/IV PK (`Go: Cmax,u/IC50 ≥ 10×`) |
| **Hemostasis** | **Mod** | Documented `5.8 µM` PAI-1 activity (same series `0.39 µM`) | Plasma clot-lysis, PT/aPTT, tail-bleeding assay if advancing |

**Recommended Action:** **Downgrade from `PROMISING_NOVEL` to `DOWNGRADE_RISK` (do not prioritize for chronic aging translation).** Before any biological commitment, resolve both enantiomers and run a low-cost orthogonal **LC-MS `14,15-EET` human sEH assay** (`± 0.01%` Tween-20), **PAI-1/MAO-B/FFAR1/PTP1B counter-screen**, and **pH 7.4 buffer + GSH-trapping stability assay**. Even if active, medicinal chemistry must **scaffold-hop away from both the `N–O` oxadiazolidinedione ring and the secondary *p*-alkoxycinnamyl linkage** toward a stable, neutral/zwitterionic `Tyr383/Tyr466/Asp335`-engaging pharmacophore.