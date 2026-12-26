# Tier 1 Primary Audit — Ostarine (`CHEMBL1738889`) vs. 15-PGDH (`CHEMBL1293255`)

**Task Key:** `primary_audit:15pgdh_BROAD_03191` | **ID:** `15pgdh_BROAD_03191` | **Date:** 2026-12-26  
**Verdict:** **`REJECTED_CLINICAL_SAFETY`** | **Regimen Fit:** **`REJECTED_CLINICAL_SAFETY`** *(neither `CHRONIC_DAILY_CANDIDATE` nor `INTERMITTENT_PULSE_ONLY`)*

## 1. Executive Summary

Ostarine (enobosarm, GTx-024, MK-2866, S-22; `CHEMBL1738889`, CAS `841205-47-8`) is an **unapproved, orally active nonsteroidal SARM** (Phase 3 NSCLC cachexia & breast cancer). Although docking places it inside the Cryo-EM inhibitor pocket of human 15-PGDH (PDB `8CVN`; 9/10 contact residues overlap SW209415, consensus `-9.755 kcal/mol`, theoretical `Kd = 70.7–133.7 nM`) with zero prior literature linking it to 15-PGDH inhibition, **it fails translation across four independent gates**:

1. **Severe human hepatotoxicity (DILI) & cardiometabolic harm:** Grade 3–4 drug-related transaminitis occurred in **3–4%** of patients at 9–18 mg QD (`PMID:38342115`), mean ALT elevation was **7.1%** across 18 SARM trials (`PMID:37218811`), and ostarine cases exhibit **life-threatening bland cholestasis** (bilirubin **>30 mg/dL**, 5× MARS albumin dialysis, 6-month recovery; `PMID:37871633`), linked to **cyanophenol-sulfate** formation (`PMID:39063049`). Dose-dependent **HDL suppression (−17% at 1 mg; −27% at 3 mg QD)** precludes chronic aging use (`PMID:22031847`).
2. **19- to 243-fold AR selectivity deficit:** Human AR (`CHEMBL1871`) `Ki = 0.55–3.8 nM`, saturating systemic androgen receptors well below any plausible 15-PGDH inhibition window.
3. **Counter-directional pathway conflict:** DHT *induces* 15-PGDH protein and activity via AR (blocked by bicalutamide; `PMID:14749354`), opposing catalytic inhibition in AR-responsive tissues and confounding muscle phenotypes.
4. **Promiscuous docking & free-concentration gap:** AutoDock 4.2 showed ostarine binds five steroid receptors promiscuously (`-10.42 to -12.05 kcal/mol`; `PMID:42450037`). Modeled unbound `Cmax,u` at 3 mg QD falls **~12- to 183-fold below** predicted `Kd(310K) = 133.7 nM`.

## 2. Identity, Regulatory Status & Access

| Attribute | Verified Value | Source |
| :--- | :--- | :--- |
| Synonyms | Enobosarm, Ostarine, GTx-024, MK-2866, S-22 | `CHEMBL1738889`, CT.gov |
| CAS / PubChem / DrugBank | `841205-47-8` / CID `11326715` / `DB12078` | Wikidata `Q5379258` |
| InChIKey / Formula / MW | `JNGVJMBLXIUVRD-SFHVURJKSA-N` / `C19H14F3N3O3` / `389.33 Da` | `CHEMBL1738889` |
| SMILES | `C[C@](O)(COc1ccc(C#N)cc1)C(=O)Nc1ccc(C#N)c(C(F)(F)F)c1` | Task JSON / ChEMBL |
| Physchem | `ALogP 3.22`, `TPSA 106.14 Å²`, `HBD 2`, `HBA 5`, `RotB 5`, `Ro5 0`, `QED 0.8168` | ChEMBL / Task JSON |
| Approval / Legal | Phase 3, **unapproved** (OpenFDA `drugsfda` HTTP 404; not EMA-approved). **WADA S1.2 banned** (25% of S1.2 AAFs in 2021) | OpenFDA, `PMID:38059982`, `38467244` |
| Lab / OTC / Generic | Not OTC, no generic; research vendors only (high grey-market adulteration risk) | `PMID:40585415`, `37218811` |

*(PubChem REST returned HTTP 429; CAS/CID/DrugBank cross-verified via Wikidata `Q5379258` and structure/physchem via ChEMBL.)*

## 3. Novelty, Target Biology & Structural Audit

- **Direct novelty:** **0** PubMed hits, **0** ChEMBL activities on `CHEMBL1293255` (UniProt `P15428`, 266 aa; 63 total records for `CHEMBL1738889`), and **0** EuropePMC experimental links. Two full-text co-occurrences (`PMID:42939781`/`PMC13702484`, `PMID:38372868`/`PMC10876515`) discuss enobosarm and 15-PGDH/`HPGD` in unrelated sections.
- **Scaffold novelty & benchmark:** `max_tanimoto = 0.2024` vs. 475 `CHEMBL1293255` entries (`IC50 pChEMBL ≥ 7.0`), e.g. `CHEMBL1800139` (`8.0 nM`), `CHEMBL2414148` (`9.0 nM`), `CHEMBL3103033` (`12.0 nM`), and competitive benchmark **SW033291** (`412.59 Da`, **`Ki,app = 0.1 nM`**; `PMID:26068857`, `43176735`).
- **Docking thermodynamics (`28 HA`, `ALogP 3.22`):** Consensus `-9.755 kcal/mol` → `Kd = 70.7 nM` (298 K) / `133.7 nM` (310 K), `LE = 0.348 kcal/mol/HA`, `LLE = 3.93`; conf1 `-10.405` (`23.6/46.6 nM`, `LE 0.372`); conf2 `-9.105` (`211.8/383.9 nM`, `LE 0.325`).
- **Pocket alignment (PDB `8CVN`, 2.4 Å Cryo-EM):** **9/10 docked residues** (`ALA140, GLN148, GLY184, ILE190, ILE210, LEU139, LEU191, MET143, MET213`; 15 contacts, 2 polar) fall within 4.5 Å of inhibitor SW209415 (`SWL`); `GLY184, ILE190, LEU191` also border NAD⁺ (PDB `2GDZ`, 1.65 Å). Catalytic triad (`SER138, TYR151, LYS155`) is **absent** from listed contacts, and only 2 polar interactions occur.
- **Docking artifact warning:** `PMID:42450037` (*IJMS* 2026) showed ostarine scores `-10.42 to -12.05 kcal/mol` non-selectively across AR/ER/PR/GR/MR in AutoDock 4.2, confirming this rigid CF₃/dicyano scaffold inflates hydrophobic docking scores.
- **On-target & off-target ChEMBL (`CHEMBL1738889`):** Human **AR (`CHEMBL1871`) `Ki = 0.55 nM` (`pChEMBL 9.26`), `Ki = 3.8 nM` (`8.42`), HEK293 `IC50 = 3.0–3.8 nM`**, GST-AR-LBD `Ki = 20.2–38.0 nM`; rat AR (`CHEMBL3072`) `IC50 = 36.4 nM`; HDAC6 (`CHEMBL1865`) inactive (`1.45–18.84%`).
- **Counter-directional biology:** DHT induces 15-PGDH protein/activity in human LNCaP cells (synergistic with IL-6/forskolin; blocked by bicalutamide; `PMID:14749354`). While tissue-dependent (`PMID:41349370`, `16023321`), systemic AR activation risks counteracting catalytic 15-PGDH inhibition.

## 4. Quantitative Human PK, Metabolism & Free-Concentration Math

| Parameter | Verified Evidence | Source / Caveat |
| :--- | :--- | :--- |
| Oral Regimens | Softgel capsules `1, 3, 6, 9, 18 mg QD` | CT.gov (`NCT00467844`–`07446998`) |
| Absorption / Rat ADME | Rapid, complete absorption, high `%F` in rats; `~70%` fecal (`49.3–64.6%` unchanged), `21–25%` urinary (48 h); rat CL `117.7` (M) / `74.5` (F) `mL/h/kg`, `t1/2` `0.6 h` (M) / `16.4 h` (F) | `PMID:24074268` (*Xenobiotica* 2013); **human `%F` undisclosed** |
| Human Metabolism | **10 metabolites** (hepatocytes + urine): *O*-glucuronidation, ether cleavage, hydroxylation, dealkylation, sulfation. **Cyanophenol-sulfate** flagged as potential hepatotoxin | `PMID:39063049` (`PMC11277069`); MLM `T1/2 = 6.0 h` |
| Phase 1 DDIs | Itraconazole (CYP3A4i): no effect. Rifampin: `Cmax -23%`, `AUC∞ -43%`. **Probenecid (pan-UGTi): GTx-024 `AUC∞ +50%`, glucuronide `+112%`**. Celecoxib/rosuvastatin: no significant effect | `PMID:27105861` (*Invest New Drugs* 2016) |
| Human `Cmax`, `t1/2`, `fu`, BBB | **Exact numeric values absent** in accessible open-access primary abstracts; QD dosing implies ~24 h effective `t1/2`; `TPSA 106.1 Å²` suggests limited BBB penetration (unverified) | Data gap — sensitivity grid below |

**One-compartment steady-state envelope** (`MW = 389.33 Da` ⇒ **`1 ng/mL = 2.569 nM`**; assumed QD `t1/2 = 24 h`, `Rac = 2.0`, `Vd/F = 70–210 L`):

| Dose QD (`µmol`) | Modeled `Cmax,ss,total` | `Cmax,u` (`fu=0.01`) | `Cmax,u` (`fu=0.05`) | `Cmax,u / Kd(310K=133.7 nM)` | `Cmax,u / AR Ki(3.8 nM)` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 mg (`2.57`) | `24–73 nM` (`10–29 ng/mL`) | `0.24–0.73 nM` | `1.2–3.7 nM` | `0.002–0.028×` | `0.06–0.97×` |
| 3 mg (`7.71`) | `73–220 nM` (`29–86 ng/mL`) | `0.73–2.20 nM` | `3.7–11.0 nM` | `0.005–0.082×` *(12–183× short)* | `0.19–2.9×` |
| 9 mg (`23.1`) | `220–660 nM` (`86–257 ng/mL`) | `2.20–6.60 nM` | `11.0–33.0 nM` | `0.016–0.247×` *(4–61× short)* | `0.58–8.7×` |
| 18 mg (`46.2`) | `440–1,321 nM` (`171–514 ng/mL`) | `4.40–13.2 nM` | `22.0–66.0 nM` | `0.033–0.494×` *(2–30× short)* | `1.2–17.4×` |

Even at optimistic `Kd = 133.7 nM` and `fu = 0.05`, 3–18 mg QD fails to reach `1× Kd` (only an extreme `18 mg`, `Vd/F=70 L`, `fu=0.10` corner hits `132 nM`), while AR (`0.55–3.8 nM`) is saturated across all doses. Relative to **SW033291 (`Ki,app = 0.1 nM`)**, ostarine is **≥700–1,300× weaker** even by optimistic docking.

## 5. Clinical Safety, Efficacy & Toxicology Table

| Source / Cohort | Key Quantitative Findings | Safety Signal |
| :--- | :--- | :--- |
| **`NCT02463032` G200802** (Ph2 BC, 9/18 mg QD, `n=136`, `PMID:38342115`) | G3–4 drug-related AEs: **6/75 (8%)** at 9 mg, **10/61 (16%)** at 18 mg — **transaminases 3/75 (4%) & 2/61 (3%)**, hypercalcaemia `2/75` & `2/61`. CT.gov SAEs: hypercalcemia `1/72` vs `4/64`, AST inc `1/72`, cardiac failure `2/64` | **HIGH — Dose-limiting hepatic/metabolic toxicity** |
| **Ph2 Elderly** (`n=120`, 12 wk, `PMID:22031847`) | **HDL −17% (1 mg) & −27% (3 mg)** vs placebo; **SHBG −15.8 ± 7.9 nmol/L** (`p=0.048`) | **HIGH — Atherogenic lipid/endocrine harm** |
| **`NCT00467844` / POWER1–2** (`NCT01355497`/`5484`, `n=651`) | Ph2 LBM +1.5/+1.0 kg (`PMID:23499390`). **POWER1/2 failed co-primary endpoints** (`PMID:28807233`). `NCT01355497` SAEs: hepatic enzyme inc `1/165`, PE `2/165`, sudden death `2/165` vs `0/165` (oncology-confounded) | **MOD–HIGH — Failed Ph3 + hepatic/VTE events** |
| **`NCT03241342` SUI** (Ph2, `n=491`, 1/3 mg vs PBO) | ALT inc `1/163` each vs `0/165`; AST inc `1/163` each vs `0/165`; acute MI SAE `1/163` (1 mg) | **LOW–MOD — Transaminitis in non-oncology** |
| **GLP-1 Combos** (`NCT06282458`, `NCT07446998`) | 3–6 mg QD + semaglutide (`n=168` done, no results; `n=239` active) — *on-target AR* muscle sparing only | **Unrelated to 15-PGDH** |
| **DILI Reviews & Cases** (`PMID:37871633`, `34368386`, `35655632`, `37218811`, `38059982`, `36479151`) | 18 SARM trials (`N=2,136`, `1,447` exposed): **mean 7.1% ALT elevation**, 15 DILI cases (`3` enobosarm, `21.4%`). **Bland cholestasis (bilirubin >30 mg/dL, 5× MARS dialysis, 6-mo recovery)** & hepatocellular DILI. LiverTox `NBK619971` indexed; FAERS (`n=4`) lists acute hepatic failure, jaundice, liver injury, encephalopathy | **CRITICAL — Severe cholestatic/hepatocellular DILI** |
| **Cytotoxicity & Genotox/hERG** | HepG2 MTT `AC50 = 32.8 µM`; prostate lines `20.9–44.6 µM` (`CHEMBL1738889`). **No verified public hERG/QT, Ames, or carcinogenicity data** | **Low cytotox; hERG/genotox = data gap** |

## 6. Regimen Fit, Recommendation & Verified Citations

**Final Classification:** **`REJECTED_CLINICAL_SAFETY`**. Neither chronic daily nor intermittent pulse dosing is viable given prolonged cholestatic recovery (up to 6 months; `PMID:37871633`), cyanophenol-sulfate hepatotoxic liability (`PMID:39063049`), −17% to −27% HDL suppression (`PMID:22031847`), 3–4% Grade 3–4 transaminitis at 9–18 mg QD (`PMID:38342115`), systemic AR saturation (`Ki 0.55–3.8 nM`), and counter-directional DHT→15-PGDH induction (`PMID:14749354`). **Do not advance to in vivo repurposing.** Optionally test solely in a cheap cell-free human 15-PGDH assay (`1–50 µM`) to exclude docking false positivity; prioritize non-hormonal, non-hepatotoxic 15-PGDH scaffolds (e.g. SW033291/SW209415 analogs).

**Key Citations:** `CHEMBL1738889`, `CHEMBL1293255`, `CHEMBL1871`, UniProt `P15428`, PDB `8CVN`/`2GDZ`, Wikidata `Q5379258` (`841205-47-8`, CID `11326715`, `DB12078`), LiverTox `NBK619971`; `NCT00467844`, `NCT01355497`, `NCT01355484`, `NCT02463032`, `NCT03241342`, `NCT02368691`, `NCT02971761`, `NCT04869943`, `NCT05065411`, `NCT06282458`, `NCT07446998`; `PMID:14749354`, `22031847`, `23499390`, `24074268`, `26068857`, `27105861`, `28807233`, `34368386`, `35655632`, `37218811`, `37871633`, `38059982`, `38342115`, `38372868`, `38467244`, `39063049`, `41349370`, `16023321`, `40585415`, `42450037`, `42939781`, `43176735`.