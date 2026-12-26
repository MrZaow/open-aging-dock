<!-- task_key=deep_red_team:cd38_AI_DES_a1b5f4dd:r3 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `CD38-MORPH-QONE-03` (`cd38_AI_DES_a1b5f4dd`)

**Target:** Human CD38 / ADP-ribosyl cyclase 1 (`CHEMBL4660`, UniProt `P28907`)  
**Candidate:** `CD38-MORPH-QONE-03` (`AI_DES_a1b5f4dd`, Round 3, `tier_c_promising_followup`, prior: `PROMISING_NOVEL`)  
**SMILES:** `O=C1c2ccc(O)cc2[C@@]23CCCC[C@H]2[C@@H]1N(C(=O)c1ccc2[nH]c(=O)ccc2c1)CC3`  
**Red-Team Verdict:** **`DOWNGRADE_RISK`** *(No confirmed exact patent block, but severe metabolic/impurity opioid liability, uncompetitive `NA7` docking caveat, zero wet-lab data, and unverified `WO2026075985` genus FTO risk)*

---

## 1. Executive Assessment & Structural Identity Audit

`CD38-MORPH-QONE-03` (`C26H24N2O4`, MW **428.49 Da**, exact mass `428.1736 Da`, 32 heavy atoms, 6 rings / 3 aromatic, HBD = 2, HBA = 6, `Fsp3 = 0.346`, Ertl **TPSA = 90.47 Å²**, task QED = `0.6173`) is a tertiary **N17-(2-oxo-1,2-dihydroquinoline-6-carbonyl)-3-hydroxy-10-ketomorphinan**. Graph audit confirms the carbostyril carbonyl attaches at **C6** (not C4/C7/C8), and N17 is converted from a basic tertiary amine to a **neutral tertiary arylamide** (removing the cationic opioid salt-bridge donor).

Three Round-3 findings materially downgrade the prior `PROMISING_NOVEL` thesis:
1. **110× More Potent Opioid Cleavage Metabolite / Synthetic Impurity (`CHEMBL48936`):** While `prior_reason` evaluated the bulky N-naphthylmethyl parent `CHEMBL47488` (MOR `Ki = 2,200 nM`, KOR `Ki = 780 nM`), it missed that **N-deacylation—or residual starting material from amide coupling—yields `CHEMBL48936`** (nor-10-ketomorphinan, MW `257.33 Da`, alogP `2.38`, TPSA `49.33 Å²`, QED `0.75`), which is a **20.0 nM MOR / 25.0 nM KOR** CNS-penetrant opioid (`PMID:14695830`, `CHEMBL1148293`)—**110× more potent at MOR** and **31× more potent at KOR** than `CHEMBL47488`.
2. **Ternary-Complex Docking Artifact (`PDB:4XJT` / `NA7402_A`):** The reported contacting residue **`NA7402_A`** is not a protein residue or `Na+` ion. Direct inspection of `PDB:4XJT` (`PMID:26267483`, Becherer et al. 2015) confirms `NA7` (chain A, residue 402) is a co-crystallized **2'-phospho-ADP-ribose dinucleotide adduct**, whereas `41Z` (401 A) is the 4-amino-8-quinoline carboxamide inhibitor. Docking therefore assumes an **uncompetitive ternary complex**, omits direct contact with catalytic nucleophile **`GLU226`**, and exhibits a modest MD interaction energy (`-20.95 kcal/mol`, protocol-dependent; `RMSD = 1.718 Å`).
3. **Zero Experimental Data & Unverified Quinolone-Carboxamide FTO:** There are **0** ChEMBL bioactivities for this compound, **0** clinical trials for small-molecule CD38 inhibitors (ClinicalTrials.gov API v2), and an active **2026 PCT filing (`WO2026075985`, Neolaia Inc.)** covering quinoline-/quinazoline-carboxamide CD38 inhibitors whose full Markush claims require legal clearance before nomination.

*Verification caveat:* Both pre-fetch and live retries to PubChem returned `HTTP 429`; thus `CID=0` from `prior_reason` could not be independently re-verified via PubChem in this session. ChEMBL, EuropePMC, RCSB PDB, and ClinicalTrials.gov v2 were queried live.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Analysis

No published patent or literature record discloses an **N-acyl-10-ketomorphinan** CD38 inhibitor (`0` morphinan hits across all `1,284` `CHEMBL4660` activities). Therefore, **`PATENT_BLOCK` is NOT supported** on literal identity. However, the **2-oxo-1,2-dihydroquinoline-6-carbonyl** warhead creates **moderate, unverified genus FTO exposure** against three CD38 patent families and one recent PCT:

| Patent / Publication | Assignee & Date | Covered Chemotypes / Scope | Comparison vs `CD38-MORPH-QONE-03` | FTO Risk |
| :--- | :--- | :--- | :--- | :--- |
| **`WO2026075985`** (`PCT/US2025/048725`) | Neolaia Inc. (filed 2025-09-30; pub. 2026-04-09) | Quinoline- and quinazoline-carboxamide derivatives as CD38 inhibitors (metabolic/age-related diseases) | Full Markush Formula (I) not text-mined; must check if 2-oxo-1,2-dihydroquinoline-6-carboxamides with tertiary cyclic N-substituents fall in claims | **Moderate–High (Watch)** |
| **`WO2016087975A1`** (`PCT/IB2015/058965`) | GlaxoSmithKline (priority 2014; Haffner, `PMID:25828863`) | Thiazoloquin(az)olin(on)es, 6-thiazolyl-quinolin-2(1H)-ones (incl. **78c**, `CAS:1700637-55-3`), indole-7-carboxamides | Shared `quinolin-2(1H)-one` core, but 78c is C4-NH-cyclohexyl + C6-thiazol-5-yl vs C6-carbonyl tertiary morphinan amide | **Moderate (Genus)** |
| **`US11535621B2`** (`CHEMBL5729506`; `WO2021021986`, `WO2021207186`) | Ribon Therapeutics / Boehringer Ingelheim (issued 2022-12-27) | Heterobicyclic amides as CD38 inhibitors (e.g., `CHEMBL5741743` IC50 `55 nM`; `CHEMBL5939054` `550 nM`) | Exemplified hits are *secondary* carboxamides on indole/benzimidazole/azaindole cores; distinct from morphinan tertiary amide | **Low–Moderate** |
| **`WO2013002879A1` / `US20180085383A1`** | Harvard College / MGH | Broad small-molecule CD38 inhibitors (quinolines, isoquinolines, quinazolines, phthalazines) & methods of use | Method-of-use exposure for NAD+ elevation / metabolic indications if valid claims remain in force | **Moderate (Method)** |
| **Recent Prior Art** (`PMID:42866454`, `PMID:42033923`) | *ACS Med. Chem. Lett.* / *Bioorg. Med. Chem.* (2026) | Tricyclic CNS-penetrant ADPR-adduct uncompetitive CD38 inhibitors; comprehensive SAR review | Confirms intense competitive activity on uncompetitive ternary-complex CD38 chemotypes | **Competitive Flag** |

**Actionable FTO step:** External patent counsel must construct claim charts against **`WO2026075985`**, **`WO2016087975A1`**, and **`US11535621B2`** specifically checking whether *tautomerized 2-hydroxyquinoline-6-carboxamides* and *bridged tetracyclic tertiary amines* are encompassed.

---

## 3. ChEMBL Novelty, Close-Analog SAR & Selectivity Audit

Note a critical denominator discrepancy: `max_tanimoto = 0.1771` reflects similarity to known **CD38 actives** (consistent with `0` morphinans in `CHEMBL4660`), **not** all of ChEMBL. Live ChEMBL similarity queries return **`0` compounds ≥70%**, **`11` compounds ≥50%**, and **`21` compounds ≥40%** Tanimoto—all **10-ketomorphinan opioids** from `CHEMBL1148293` (`PMID:14695830`, Zhang et al. 2004, `DOI:10.1021/jm0304156`). Fragment counts: **`28`** `3-OH-10-ketomorphinans` and **`238`** `2-oxo-1,2-dihydroquinoline-6-carboxamides` in ChEMBL (0 overlapping CD38).

| ChEMBL ID | Relationship / Tanimoto | Structure Class | Key Bioactivity (`Ki` / `IC50`) | Liability Relevance |
| :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL432120`** | Nearest ChEMBL (`55.4%`) | N-Me-10-ketomorphinan | MOR `21 nM`, KOR `47 nM`, DOR `1,200 nM` | Reference opioid pharmacophore |
| **`CHEMBL298027`** | Analog (`52.9%`) | N-CPM-10-ketomorphinan | MOR `240 nM`, KOR `24 nM`, DOR `150 nM` | High KOR affinity |
| **`CHEMBL48241`** | Analog (`52.2%`) | N-CBM-10-ketomorphinan | MOR `3.3 nM`, KOR `0.48 nM`, DOR `260 nM` | Sub-nM KOR risk if N-alkylated |
| **`CHEMBL47488`** | Prior-cited parent (`51.4%`) | N-naphthylmethyl-10-keto | MOR `2,200 nM`, KOR `780 nM`, DOR `>10 µM` | Bulky aryl lowers opioid affinity |
| **`CHEMBL48936`** | **Deacylation / Synth. Precursor** | **Nor-10-ketomorphinan (NH)** | **MOR `20.0 nM`, KOR `25.0 nM`, DOR `>10 µM`** | **CRITICAL metabolite/impurity (`110×`/`31×` vs `CHEMBL47488`)** |
| **`CHEMBL48390`** | Analog (`50.0%`) | N-phenethyl-10-keto | MOR `0.63 nM`, KOR `7.7 nM`, DOR `9.7 nM` | Sub-nM pan-opioid scaffold |
| **`CHEMBL301804`** | Analog (`48.6%`) | N-(S)-THFF-10-keto | MOR `0.38 nM`, KOR `0.18 nM`, DOR `1.0 nM` | Picomolar MOR/KOR/DOR |
| **`CHEMBL3426034`** (**78c**) | CD38 benchmark (`PMID:25828863`) | 4-NH-cyc-6-thiazolyl-2-quinolone | hCD38 `IC50 7.3 nM` (`Ki 0.3 nM`), mCD38 `1.9 nM` | Validated `quinolin-2-one` core |
| **`CHEMBL3426065`** | CD38 analog (`PMID:25828863`) | NH-Me-amide-cyc-2-quinolone | hCD38 `IC50 1.4 nM`, mCD38 `<0.18 nM` | Sub-nM `quinolin-2-one` |
| **`CHEMBL5172896`** (**MK-0159**) | CD38 benchmark (`PMID:35762533`) | Pyrrolopyridine-4-carboxamide | hCD38 `IC50 22 nM`, mCD38 `3 nM`, rCD38 `70 nM` | Uses `trans`-4-(2-methoxyethoxy)cyclohexyl tail |
| **`CHEMBL5403262`** (cpd **1**) | CD38 benchmark (`PMID:37696000`) | Pyrimidine-4-carboxamide | hCD38 `IC50 11 nM`, mCD38 `9.7 nM` | Clean hERG (`>30 µM`) & Ames |
| **`CHEMBL3604735` / `3604734`** | CD38 analog (`PMID:26267483`) | 4-NH-8-quinoline-carboxamide | hCD38 `150` / `510 nM`; **hERG `501` / `398 nM`** | **Class hERG red flag (`~1×` CD38 IC50!)** |

*SAR/Docking concern:* Every validated sub-25 nM synthetic CD38 series (`78c`, `MK-0159`, `CHEMBL5403262`, `US11535621B2`) converges on a **basic/polar `trans`-cyclohexyl-ether or small-aryl carboxamide** flanking a **thiazolyl/imidazolyl nicotinamide-mimic**; `CD38-MORPH-QONE-03` lacks the critical `4-amino` H-bond donor and `C6-heteroaryl` anchor. Moreover, `CHEMBL48936`'s functional mode (agonist vs antagonist) is unannotated in ChEMBL/`PMID:14695830` abstract and must be assayed via `[35S]GTPγS`/cAMP.

---

## 4. Structural Alerts, Reactive Metabolites & Assay Interference

- **PAINS / Classical Reactivity:** No Michael acceptor, aldehyde, nitro, aniline, or rhodanine alert is present. However, four **medicinal-chemistry & DMPK liabilities** require immediate experimental triage:
  1. **C3-Phenol Glucuronidation & Bioactivation:** Classic phenolic morphinan liability driving rapid **UGT/SULT Phase II first-pass clearance** (reducing oral *F%* and *t1/2*) plus potential CYP-mediated *ortho*-catechol -> *ortho*-quinone formation (run GSH/KCN trapping in HLM).
  2. **Benzylic C10 α-Amidoketone (`Ar-C(=O)-CH(N-Ac)-`):** Electron-withdrawing C10 carbonyl increases C9-H acidity (**epimerization/enolization risk** under acidic/basic formulation or synthesis) and introduces an **AKR/CBR1 carbonyl reductase hotspot** generating diastereomeric C10-OH metabolites.
  3. **Tertiary N17-Arylamide Rotamers & Deacylation:** Hindered rotation around the rigid morphinan-to-`2-oxo-1,2-dihydroquinoline-6-carbonyl` amide bond induces **slow *E/Z* rotamer exchange** (broadened NMR/LC-MS peaks, active vs inactive conformers). Any enzymatic N-deacylation liberates `CHEMBL48936` (`20 nM` MOR / `25 nM` KOR).
  4. **Flatness / Aggregation / Optical Assay Interference:** With 6 rings (`3` aromatic, `Fsp3 = 0.346`) and lactam-lactim tautomerism, aqueous solubility and **colloidal aggregation** (test ±0.01% Triton X-100) are risks. Critically, standard CD38 fluorescence assays use **`N6-etheno-NAD+` (ε-NAD, `λex ~300 nm`, `λem ~410 nm`; `PMID:25598664`, `PMID:42996606`)**—a spectral window overlapping bicyclic **quinolin-2(1H)-one absorption/blue fluorescence**. Orthogonal **LC-MS/HPLC NAD+ consumption** confirmation is mandatory to rule out fluorescence quenching or inner-filter artifacts.

---

## 5. Quantitative PK, Free-Concentration Math & Safety Margin Analysis

ClinicalTrials.gov v2 confirms **0** registered clinical trials for small-molecule CD38 inhibitors (active CD38 trials use biologics or adjacent targets, e.g., `NCT04280328` ciforadenant+daratumumab, `NCT05227144` ORIC-533). Approved carbostyril drugs—**aripiprazole** (`CHEMBL1112`, MW `448.39`, CYP3A4/2D6), **cilostazol** (`CHEMBL799`, MW `369.47`, CYP3A4/2C19; PDE3 cardiac contraindication), and **rebamipide** (`CHEMBL1697771`, MW `370.79`, minimal CYP)—indicate the dihydro-carbostyril/2-quinolinone motif itself carries **low intrinsic Ames/DILI/QT liability**, but CYP/TDI and hERG remain chemotype-dependent (note `CHEMBL3604734` hERG `IC50 = 398 nM` vs `CHEMBL5403262` `>30 µM`!).

### A. Preclinical CD38 Benchmark Free-Concentration (`Cmax,u`) Comparison

| Compound (`MW`) | Species / Dose | `Cmax,tot` (`nM`) | `fu` (Source) | `Cmax,u` (`nM`) | Ratio vs `IC50` / `Ki` | Safety Data (ChEMBL) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **78c** `CHEMBL3426034` (`413.54`) | Mouse `30 mg/kg` PO (`F=87%`, `T1/2=3.5h`, `CL=21`) | `26,116` | *NR* (sens.: `0.01–0.20`) | `261–5,223` | `36–716×` hIC50 (`7.3 nM`); `871–17,411×` Ki (`0.3`) | Sol `≥364 µM`, MDCK `162 nm/s`; no hERG/Ames in ChEMBL |
| **MK-0159** `CHEMBL5172896` (`400.50`) | Mouse `3 mg/kg` PO (`T1/2=1.2h`, `CL=0.8`) | `10,562` | `0.206` (meas.) | **`2,176`** | `725×` mIC50 (`3 nM`); `99×` hIC50 (`22 nM`) | hERG `<10% @10 µM`; CYPs `<15% @10 µM`; CD157 `<10%` |
| **MK-0159** (`400.50`) | NHP `1 mg/kg` PO (`T1/2=3.0h`, `CL=10`) | `1,773` | `0.209` *(hu proxy)* | **`371`** | `16.8×` hIC50 (`22 nM`) | `10 µM` hERG / NHP `Cmax,u` = **`27×`** |
| **`CHEMBL5403262`** (`409.33`) | Mouse `10 mg/kg` PO (`AUC=167,761`, `CL=0.5`) | `Cavg 17,077` | `0.078` (meas.; hu `0.052`) | `Cavg,u 1,332` | `137×` mIC50 (`9.7 nM`) | **hERG `>30 µM`** (`>22.5×` Cavg,u); **5-strain Ames neg.**; hep `>150 µM` |

### B. Required Exposure & Deacylation Opioid Breach Table for `CD38-MORPH-QONE-03` (`MW 428.49`, Unmeasured)

Assuming single-site 90% CD38 engagement (`Cu,90% = 9 × IC50`, Hill = 1) and illustrative `fu = 0.05` (neutral phenol-lactam, MW `428.5`):

| Hypothetical hCD38 `IC50` | Required `Cu,90%` (`nM`) | Req. `Cmax,tot` @ `fu=0.05` (`nM` / `ng/mL`) | `1%` Cleavage → `CHEMBL48936` (`nM`) | Ratio vs MOR `Ki=20 nM` / KOR `25 nM` | Req. hERG `IC50` for `30×` Red-Flag Margin |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`10 nM`** | `90 nM` | `1,800 nM` (`771`) | `18.0 nM` | `0.90×` / `0.72×` *(borderline)* | `≥ 2.7 µM` |
| **`50 nM`** | `450 nM` | `9,000 nM` (`3,856`) | **`90.0 nM`** | **`4.50×` / `3.60×` (BREACH)** | `≥ 13.5 µM` |
| **`200 nM`** | `1,800 nM` | `36,000 nM` (`15,426`) | **`360.0 nM`** | **`18.0×` / `14.4×` (SEVERE)** | `≥ 54.0 µM` |
| **`1,000 nM`** | `9,000 nM` | `180,000 nM` (`77,128`) | **`1,800 nM`** | **`90.0×` / `72.0×` (FAIL)** | `≥ 270 µM` |

*Key insight:* Unless `CD38-MORPH-QONE-03` achieves **≤10 nM human CD38 potency** *and* **<0.2% N-deacylation / residual `CHEMBL48936` impurity**, systemic exposure needed for 90% target engagement risks **pharmacologically active dual MOR/KOR occupancy**—unacceptable for chronic geroprotection. Even at `IC50 = 50 nM` and `fu = 0.02`, `Cmax,tot` hits `22,500 nM` (`225 nM` at 1% cleavage, `11.3×` MOR `Ki`).

### C. Consolidated FTO & Liability Summary Matrix

| Domain | Status / Finding | Severity | Required Mitigation / Go-No-Go Gate |
| :--- | :--- | :--- | :--- |
| **FTO / Patents** | `WO2026075985` (Neolaia), `WO2016087975A1` (GSK) genus overlap | **Medium–High** | Claim-chart counsel review prior to med-chem spend |
| **Opioid Metabolite/Impurity** | `CHEMBL48936` (`20 nM` MOR / `25 nM` KOR) | **Critical** | LC-MS impurity `<0.1%`; HLM/hepatocyte cleavage `<0.2%`; `[35S]GTPγS` |
| **Docking / Mode of Action** | `PDB:4XJT` **`NA7402_A`** adduct; no `GLU226` contact | **High** | Test ±`NAD+` and ±`NADP+` / `ADPR` substrate kinetics (orthogonal LC-MS) |
| **Assay Interference** | Carbostyril UV/fluorescence vs `ε-NAD` (`300/410 nm`) | **Medium** | Mandatory LC-MS NAD+ depletion + `0.01%` Triton X-100 control |
| **Phase I/II Metabolism** | C3-OH UGT/SULT + catechol; C10-ketone AKR/epimerization | **High** | HLM/heps `CLint`, UGT cofactor assay, GSH trapping, chiral stability |
| **Cardiotoxicity / QT** | Unmeasured; quinoline CD38 analogs hit hERG `398–501 nM` | **High** | Manual patch-clamp hERG (`IC50 > 30× Cmax,u`), Nav1.5/Cav1.2 |
| **AMES / DILI** | Unmeasured; carbostyril drugs generally clean | **Low–Medium** | 5-strain Ames (±S9), micronucleus, HepG2/primary hep + BSEP |
| **On-Target Chronic Safety** | CD38 regulates innate immunity & vesicular oxytocin (`PMID:42001898`) | **Medium** | Favor **intermittent/pulse** dosing or tissue-targeted PD; monitor infections |
| **Primary Counter-Screens** | CD157 (`BST1`), **SARM1** (`PMID:40100796`), PARPs, SIRTs, **MOR/KOR/DOR/σ1/σ2** | **High** | Full selectivity panel (`>100×` vs CD157/SARM1/opioids/σ) |

**Chronic vs Pulse Feasibility:** Unsuitable for chronic daily dosing as designed due to cumulative MOR/KOR metabolite exposure, C3-OH metabolic instability, and immune/oxytocin CD38 biology (`PMID:42001898`). Even if validated biochemically, only **low-dose intermittent/pulse** schedules with confirmed **non-opioid** intact-drug clearance would be translatable—and **simpler, patent-clean `MK-0159` / `CHEMBL5403262`-inspired scaffolds** carrying zero morphinan opioid liability offer vastly superior risk-reward.