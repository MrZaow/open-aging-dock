<!-- task_key=deep_red_team:15pgdh_CHEMBL16303:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# OpenAgingLab Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL16303`

**Verdict:** `DOWNGRADE_RISK` (reversing Round 1 `PROMISING_NOVEL`)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, *HPGD*, UniProt `P15428`, `CHEMBL1293255`)  
**Candidate:** `CHEMBL16303` (`6-[4-(1H-tetrazol-5-yl)phenyl]decahydroisoquinoline-3-carboxylic acid`)  
**SMILES / InChIKey:** `O=C(O)C1CC2CC(c3ccc(-c4nn[nH]n4)cc3)CCC2CN1` / `SXLQOFYKBAOYAZ-UHFFFAOYSA-N`  
**In Silico Input:** Consensus dock `-10.122 kcal/mol`; MD `STABLE_BINDER` (`RMSD 2.803 Å`, interaction `-27.43 kcal/mol`); `max_tanimoto 0.1765` vs known 15-PGDH ligands; `QED 0.7942`; `Catalog` phase (0 clinical trials).

---

## Executive Summary: Why Round 1 `PROMISING_NOVEL` Is Overturned

Round 1 endorsed `CHEMBL16303` as a "polar, Ro5-compliant MD `STABLE_BINDER` (`ALogP 1.81`, `QED 0.79`, PAINS 0) with 0/45 active PubChem assays." Live ChEMBL, EuropePMC, ClinicalTrials.gov, RCSB PDB, and patent red-teaming uncovers **six material translational liabilities**:

1. **Unresolved stereochemical collapse (42.6-fold potency swing):** `CHEMBL16303` is a flat connectivity record with **4 chiral centers** (C3, C4a, C6, C8a; 16 stereoisomers) collapsing **three distinct Bleisch et al. (1997) entries** (`CHEMBL1129921`, DOI: `10.1016/S0960-894X(97)00185-6`): racemate `(+/-)-2`, eutomer `(-)-2` (`[3H]AMPA` `IC50 = 1,300 nM`), and distomer `(+)-2` (`IC50 = 55,400 nM`). No stereoisomer was specified for docking/MD.
2. **Primary CNS glutamate-receptor liability & blind-spot GluK1 risk:** `(-)-2` is **equipotent to clinical drug tezampanel (`CHEMBL14935`, `1,400 nM`)** at rat AMPA receptors in the identical assay (`CHEMBL644177`). Crucially, **GluK1 (GluR5) kainate activity was never measured**, yet every characterized cousin in this scaffold hits human GluK1 (`CHEMBL1918`) at `Kb/Ki = 200–1,690 nM`. Both clinical comparators caused dose-limiting CNS adverse events in humans (`PMID: 20356304`, `PMID: 24631589`).
3. **Misleading `ALogP` & poor oral/intracellular PK:** Neutral `ALogP 1.81` masks a **tri-ionizable `-1` zwitterion** at pH 7.4 (`-COOH`, `tetrazolate-`, secondary amine `-NH2+-`; `TPSA 103.79 Å²`). Clinical cousins required **IV/SC dosing** (tezampanel) or a **lipophilic ester prodrug** (`LY545694`, `CHEMBL2107328`) for oral absorption. Intracellular access to **cytosolic 15-PGDH** is also penalized.
4. **Zero wet-lab 15-PGDH evidence & unfavorable free-concentration math:** `0 / 26,086` ChEMBL `CHEMBL1293255` records involve `CHEMBL16303` or any `>= 50%` analog. Even at an optimistic hypothetical `15-PGDH IC50 = 100 nM`, achieving `90%` peak inhibition (`Cmax,u = 900 nM`) yields only a **`1.44×` margin** vs `(-)-2` AMPA binding (`1,300 nM`).
5. **Active 15-PGDH method-of-use (MoU) IP encumbrance:** While 1990s–2001 Eli Lilly **composition-of-matter (CoM)** patents are expired (no hard CoM `PATENT_BLOCK`), Stanford's aging/sarcopenia MoU portfolio (`WO2020252146A1`, `US10449205B2`, `EP3423067B1`) and Case Western's 15-PGDH patents (`WO2015065716A1`, `US9790233`) constrain commercial FTO.
6. **Complete tox/ADME blind spot + class-level on-target 15-PGDH risks:** Zero experimental AMES, hERG, QTc, DILI, CYP, or SDR-family selectivity data exist for `CHEMBL16303` (PubChem REST returned HTTP 429 during re-audit; Round 1's "0/45 active" claim could not be independently re-verified). Chronic systemic 15-PGDH inhibition further carries GI neoplasia/EMT (`PMID: 15574495`, `PMID: 36288851`) and *HPGD*-LoF periostosis/PHO (`PMID: 18500342`) risks, while clinical benchmark **MF-300** (`NCT07613684`, `NCT07921420`) sets a high oral QD bar.

---

## 1. Compound Identity, Stereochemistry Collapse & Physicochemical Audit

Live ChEMBL query (`CHEMBL16303`) confirms `pref_name = null`, `max_phase = null`, `oral = false`, `parenteral = false`, `full_molformula = C17H21N5O2`, `MW = 327.39 Da`, `ALogP = 1.81`, `TPSA = 103.79 Å²`, `HBD = 3`, `HBA = 5`, `RTB = 3`, `aromatic_rings = 2`, `QED = 0.79`, `Ro5 violations = 0`, `structural_alerts = 0`, `drug_warnings = 0`, `mechanisms = []`.

| Record ID (`CHEMBL1129921`) | Compound Key | `[3H]AMPA` Binding `IC50` (`CHEMBL644177`) | AMPA Slice Depol. `IC50` (`CHEMBL783636`) | `[3H]-CGS-19,755` NMDA `IC50` (`CHEMBL749992`) | NMDA Slice `IC50` (`CHEMBL783638`) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `18856` | `(+/-)-2` (racemate) | **3,200 nM** (`pChEMBL 5.50`) | 14,900 nM (`4.83`) | 98,000 nM (`4.01`) | `>100,000 nM` |
| `18859` | **`(-)-2` (eutomer)** | **1,300 nM** (`pChEMBL 5.89`) | **13,400 nM** (`4.87`) | `>100,000 nM` | `>100,000 nM` |
| `18874` | `(+)-2` (distomer) | 55,400 nM (`4.26`) | 58,700 nM (`4.23`) | `>100,000 nM` | `>100,000 nM` |

**Eudysmic ratio (`(+)-2 / (-)-2`):** **`42.6×`** in AMPA binding and **`4.4×`** in cortical slice depolarization. In the same report (`Bleisch et al., 1997`, DOI: `10.1016/S0960-894X(97)00185-6`), `(-)-1` (the stereoisomer matching tezampanel, `CHEMBL16315`, `record_id 18858`) gave `[3H]AMPA` `IC50 = 1,400 nM`, slice `1,800 nM`, NMDA `12,100 nM`. Thus `(-)-2` is **AMPA-equipotent to tezampanel** with `>8×` lower NMDA affinity.

**Ionization Reality Check:** At pH 7.4, the C3 `-COOH` (deprotonated, pKa ~2–3), distal `5-aryl-1H-tetrazole` (carboxylic-acid bioisostere, pKa ~4.5–4.9), and cyclic secondary amine (protonated, pKa ~8.5–10) yield a **predominant net `-1` zwitterionic species**. Effective `LogD7.4` is orders of magnitude below neutral `ALogP 1.81`, predicting **low passive GI permeability** and **high renal clearance**.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Landscape

No active CoM patent specifically blocking the flat `6-[4-(1H-tetrazol-5-yl)phenyl]decahydroisoquinoline-3-carboxylic acid` scaffold was identified; **not** a hard CoM `PATENT_BLOCK`. However, **active target/indication MoU patents** present licensing risk requiring formal patent-counsel claim review:

| Patent / Publication | Assignee | Priority / Filing | Scope & Relevance | Estimated Status | FTO Impact |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `US5446051` | Eli Lilly | Filed `1994-05-31` | Decahydroisoquinoline EAA/glutamate antagonists | **Expired** (~May 2014) | Low (public domain CoM) |
| `US5670516` | Eli Lilly | Filed `1995-06-01` | Decahydroisoquinoline EAA antagonists | **Expired** (~Jun 2015) | Low (public domain CoM) |
| `EP1368032B1` / `EP2166003A1` | Eli Lilly | Filed `2001-12-19` | Aryl/phenoxy-tetrazolyl decahydroisoquinoline EAA antagonists | **Expired** (~Dec 2021) | Low (public domain CoM) |
| `DOI: 10.1016/S0960-894X(97)00185-6` | Eli Lilly (Bleisch et al.) | Published `1997` | Exact disclosure of `(+/-)-2`, `(-)-2`, `(+)-2` (`CHEMBL16303`) | Prior-art bar (non-novel CoM) | **Blocks new CoM patent** on known isomers |
| `WO2015065716A1` / `US9790233` | Case Western / UTSW (Rodeo/Amgen) | Priority Apr 2013 | Thienopyridine/bicyclic 15-PGDH inhibitors (`SW033291`) & tissue regen | **Active** (~2033 base term)* | Moderate (different core; check MoU claims) |
| `WO2017152044A1` / `US10449205B2` / `EP3423067B1` | Stanford Univ. | ~2016–2017 | Muscle regeneration via PGE2 elevation / 15-PGDH inhibition | **Active** (~2037 est.)* | **High MoU risk** (broad target/indication) |
| `WO2020252146A1` | Stanford Univ. | Priority Jun 2019 (pub. Dec 2020) | Rejuvenating aged tissue / sarcopenia by inhibiting 15-PGDH (`SW033291`) | **Active** (~2039–2040 est.)* | **High MoU risk** (direct indication overlap) |
| `WO2022087631A1` | Stanford Univ. | ~2021–2022 | Mitochondrial biogenesis/function via 15-PGDH inhibition | **Active** (pending/granted)* | Moderate–High MoU risk |
| `WO2021151014A1` | Myoforte Therapeutics | Priority Jan 2020 | PGDH inhibitors & muscle/atrophy methods | PCT ceased on Google Patents* | Verify national-phase family |

*\*Exact real-time maintenance-fee status, terminal disclaimers, and granted independent claim breadth require verification in USPTO Patent Center / Espacenet.*

---

## 3. ChEMBL Close-Analog Selectivity & Hidden GluK1 Liability

ChEMBL similarity search found **2 molecules at `>= 70%` Tanimoto** (`CHEMBL16303` + `CHEMBL280498`), **25 at `>= 50%`**, and **74 at `>= 40%`**. Outside glutamate receptors, **only 2 weak/unquantified hits appeared** across 80 sampled `>= 40%` analogs (`CHEMBL142505` SYK `None%`; `CHEMBL4084026` amino acid transporter `>= 25%`) — meaning **selectivity outside iGluRs is untested, not proven clean**.

| ChEMBL ID | Name / Chemotype | Tanimoto | AMPA (`[3H]AMPA` / GluA2) | Kainate GluK1 (`CHEMBL1918`) | NMDA (`[3H]-CGS-19,755`) | Clinical / Key Note |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL16303`** | **`(-)-2` / `(+/-)-2` / `(+)-2`** | **100%** | **1,300 / 3,200 / 55,400 nM** | **NOT TESTED** | `98,000 to >100,000 nM` | `Catalog`; no 15-PGDH data |
| `CHEMBL280498` | `8b` (meta-phenyl-tetrazole) | `77.8%` | `66,900 nM` | NOT TESTED | `>100,000 nM` | Para > meta for AMPA |
| `CHEMBL16261` | `23` (thiophen-3-yl-tetrazole) | `68.4%` | `4,300 nM` (slice `27,300 nM`) | NOT TESTED | `>100,000 nM` (slice `75,400`) | Retains AMPA activity |
| `CHEMBL16944` | `8a` (ortho-phenyl-tetrazole) | `67.9%` | `>100,000 nM` | NOT TESTED | **`6,400 nM`** | Regioisomer flips to NMDA |
| `CHEMBL17098` | `26` (thiophen-2-yl-tetrazole) | `66.7%` | `4,300 nM` (slice `43,300 nM`) | NOT TESTED | `20,100 nM` | Dual AMPA/NMDA |
| `CHEMBL16360` | `10c` (para-COOH phenyl) | `66.0%` | `6,100 nM` (slice `15,000 nM`) | NOT TESTED | `>100,000 nM` | Tetrazole ≈ COOH for AMPA |
| `CHEMBL189985` | ortho-tetrazolyl-phenoxy | `56.5%` | GluA2 `Ki = 8,260–16,000 nM` | **`Ki = 1,200–1,690 nM`** | — | Proves GluK1 class liability |
| `CHEMBL191249` | ortho-tetrazolyl-aniline | `56.5%` | GluA2 `Ki = 5,510–6,000 nM` | **`Ki = 800–1,550 nM`** | — | Proves GluK1 class liability |
| `CHEMBL14935` | **Tezampanel** (`LY293558`, Ph2) | `50.9%` | GluA2 `Ki = 2,210–3,200 nM` (`Kb 700 nM`) | **`Kb = 200 nM`**, `IC50 500 nM` | `12,100 nM` | IV/SC; hazy vision `20%`, sedation `15%` |
| `CHEMBL3088054` / `2107328` | **Dasolampanel** / `LY545694` prodrug | `<50%` | GluA2 `Ki = 30,000 nM` | **`Ki = 200 nM`** | — | Oral prodrug Ph2; `F = 42%` rat (`PMID: 24140446`) |

**Takeaway:** The `>= 0.70` Tanimoto set has zero GluK1, hERG, CYP, or 15-PGDH coverage. Broader `50–57%` aryl-tetrazole and ethyl-tetrazole analogs confirm **sub-micromolar to low-micromolar GluK1 antagonism is a conserved class feature** — making `CHEMBL16303` **high-risk for unmeasured GluK1 antagonism** until tested.

---

## 4. Structural Alerts, Reactive Metabolites, Assay Interference & 15-PGDH Pocket Audit

- **Structural alerts:** `0` ChEMBL alerts (`compound_structural_alerts = []`), consistent with Round 1 PAINS `0`.
- **Metabolic & process-chemistry flags:** (i) **C3 carboxylic acid** carries potential for **acyl glucuronidation** (covalent protein-binding risk; assay in human hepatocytes/UGTs); (ii) **5-aryl-1H-tetrazole** avoids acyl glucuronides by undergoing chemically stable ***N*-glucuronidation**, but azide-based tetrazole synthesis carries **thermal/energetic safety risk** on scale-up; (iii) **no Michael acceptors, epoxides, nitro, aniline, or quinone-forming alerts**.
- **Assay interference:** As a polar net `-1` zwitterion (`MW 327.39`), colloidal aggregation and severe fluorescence quenching are unlikely; however, 15-PGDH biochemical assays monitor **NADH formation** (340 nm UV or diaphorase/resazurin fluorescence) — require orthogonal LC-MS/PGE2-turnover confirmation and `NAD+`/`NADP+` counter-screens.
- **Target-engagement skepticism (`PDB: 2GDZ`, `1.65 Å`):** `CHEMBL16303` contacts canonical SDR catalytic/substrate residues (`SER138_A`, `TYR151_A`, `GLN148_A`, `PHE185_A`, `LEU139_A`, `ALA140_A`, `MET143_A`, `GLY184_A`, `THR246_A`, `NAD302_A`). Validated tight-binding inhibitors like **`SW033291`** (`CHEMBL4061483`, `15-PGDH Ki = 0.1 nM`, `IC50 = 1.23–2.53 nM`) are **lipophilic/neutral** (`ALogP 6.18`, `TPSA 61.97 Å²`) engaging an **induced-fit hydrophobic closing pocket** (`PMID: 36774348`). Rigid `-1` zwitterions frequently receive inflated docking scores near `NAD+`/`TYR151`/`SER138` H-bond donors, and `MD RMSD 2.803 Å` reflects notable pocket drift. **SDR-family counter-screens** (`11β-HSD1/2`, `17β-HSD`, `CBR1`/type-II 15-PGDH) are mandatory to exclude pan-dehydrogenase inhibition.

---

## 5. Clinical PK, Unbound `Cmax,u` vs `IC50` Margin Math & Chronic Feasibility

`CHEMBL16303` has **no experimental human/rodent PK, `fu`, `Kp,uu,brain`, or 15-PGDH `IC50`**. Using verified class comparators:
- **Tezampanel (`CHEMBL14935`, `MW 279.34`):** IV `1.2 mg/kg` (`84 mg` / 70 kg; equivalent molar dose of `CHEMBL16303` `MW 327.39` = **`98.4 mg IV`**) was active in acute migraine (`69%` vs `25%` placebo, `15%` AEs; `PMID: 15196302`, `NCT00567086` SC `40–100 mg`, `NCT06538558` IV). Exhibits **short IV `t1/2` (~0.5–1 h), low PPB, and predominantly unchanged renal excretion** (requiring IV/SC or prodrug). Human CNS toxicity: **hazy vision `20%`, sedation `15%`** (`PMID: 20356304`).
- **Dasolampanel (`CHEMBL3088054`/`2103869`, `MW 377.83`) / prodrug `LY545694` (`CHEMBL2107328`):** Rat `5 mg/kg PO` gave `F = 42%` and `Cp (1 h) = 1,020 ng/mL = 2.70 µM (2,700 nM)` (`PMID: 24140446`). Modeling low zwitterionic PPB (`fu = 0.50–0.90`) yields **`Cu ≈ 1,350–2,430 nM`**, which is **`1.04–1.87×` `(-)-2`'s rat AMPA `IC50` (`1,300 nM`)** and **`6.75–12.15×` GluK1 `Ki` (`200 nM`)**. In humans, `LY545694` Phase 1 showed linear exposure at `25–75 mg` with **MTMD `25 mg BID`** (dizziness most common; `PMID: 24486883`). Phase 2 OA (`NCT00790790`, `49/105 mg BID × 5 wk`, n=147) and DPNP (`NCT00785577`, `21/49/105 mg BID`, n=273) failed to beat placebo, with **excess nausea/vomiting/dizziness (`P ≤ 0.05`) and AE discontinuations (`P < 0.001`)** at **sub-efficacious exposures** (`PMID: 24631589`).

### Free-Concentration (`Cmax,u`) Scenario Analysis vs Off-Target Occupancy

Assuming Langmuir equilibrium `Occ = C_u / (C_u + IC50)`, `Cmax,u = 9 × IC50_15PGDH` for `90%` peak target inhibition (`Cmin,u = 3 × IC50` for `75%` trough):

| Hypothetical `15-PGDH IC50` | Required `Cmax,u` (`90%` occ.) | Margin: `IC50_AMPA` (`1,300 nM`) / `Cmax,u` | AMPA Occ. (plasma `Cu`) | AMPA Occ. (if `Kp,uu,brain = 0.1`) | AMPA Slice Occ. (`13,400 nM`) | Hypoth. GluK1 Occ.* (plasma / `Kp,uu=0.1`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `10 nM` (lead-opt) | `90 nM` | **`14.44×`** (`130×` vs `IC50`) | `6.5%` | `0.7%` | `0.7%` | `31.0%` / `4.3%` |
| `100 nM` (optimistic hit) | `900 nM` | **`1.44×`** (`13×` vs `IC50`) | **`40.9%`** | `6.5%` | `6.3%` | **`81.8%`** / `31.0%` |
| `1,000 nM` (typical dock hit) | `9,000 nM` | **`0.14×`** (`1.3×` vs `IC50`) | **`87.4%`** | **`40.9%`** | **`40.2%`** | **`97.8%`** / **`81.8%`** |
| `10,000 nM` (weak hit) | `90,000 nM` | **`0.01×`** (`0.13×` vs `IC50`) | **`98.6%`** | **`87.4%`** | **`87.0%`** | **`99.8%`** / **`97.8%`** |

*\*Sensitivity benchmark using tezampanel/dasolampanel GluK1 `Kb/Ki = 200 nM` (unmeasured for `CHEMBL16303`).*

**Bottom line:** To achieve a **`>= 100×` selectivity ratio** over `(-)-2` AMPA binding (`IC50,AMPA / IC50,15-PGDH >= 100`), `CHEMBL16303` would need **`15-PGDH IC50 <= 13 nM`** — and even lower (`<= 2 nM`) if it carries tezampanel-like GluK1 potency! Moreover, even polar decahydroisoquinoline tetrazoles demonstrably enter the human CNS enough to cause dizziness, nausea, sedation, and hazy vision — unacceptable for chronic/geriatric sarcopenia dosing (fall/fracture risk).

---

## 6. Toxicology, Human Genetics (`HPGD`), On-Target Risks & Clinical Benchmark

- **Candidate-specific tox data gaps:** **AMES** (not tested), **hERG/QTc** (not tested; zwitterion reduces classic cationic hERG pharmacophore, though not excluded), **DILI/hepatotoxicity** (not tested; acyl-glucuronide risk at C3 `-COOH`), **OAT1/OAT3 renal DDIs** (not tested; classic anionic transporter liability in elderly CKD patients).
- **On-target 15-PGDH chronic safety liabilities:**
  1. **Colorectal neoplasia / EMT metastasis:** `15-PGDH` is a TGF-β-induced GI tumor suppressor opposing COX-2/PGE2 (`PMID: 15574495`). In vivo/in vitro **SW033291 enhanced colon cancer metastasis** via EMT upregulation (`PMID: 36288851`). Chronic dosing in older adults requires intermittent/pulse schedules and adenoma/CRC screening.
  2. **Human LoF genetics (`HPGD`):** Biallelic *HPGD* deficiency causes **primary hypertrophic osteoarthropathy (PHO)** — digital clubbing, pachydermia, and periostosis (`PMID: 18500342`, `PMID: 37705574`, `PMID: 37591693`); related *SLCO2A1* LoF adds chronic enteropathy (`PMID: 42996629`).
- **Clinical benchmark — `MF-300` (Epirium Bio):** `NCT07613684` (Phase 1, n=100, completed: SAD `75–800 mg`, MAD `75–200 mg QD × 5d`) showed rapid oral absorption (`Tmax 1.17–2.58 h`), **`t1/2 = 12.2–15.9 h`** (QD), dose-dependent PGE2 increase / PGE-MUM drop, mild transient diarrhea (`~30%` SAD, 1 MAD), **0 SAEs, 0 AE discontinuations, no QTc signal**, advancing to **Phase 2b sarcopenia `NCT07921420`** (`75/200 mg QD × 24 wk`, n=225, start 2027-01-01). Preclinical validation spans aged muscle (`PMID: 33303683`), cartilage (`PMID: 41308124`), hematopoiesis (`PMID: 40608981`), GLP-1RA muscle preservation (`PMID: 42228536`), and PD (`PMID: 42398271`).

---

## 7. Master FTO & Translational Liability Matrix

| Dimension | Rating | Key Quantitative / Verified Finding | Required Mitigation / Counter-Screen |
| :--- | :--- | :--- | :--- |
| **CoM Patent FTO** | Low Risk (Amber-Green) | 1997 disclosure (`CHEMBL1129921`); Lilly `US5446051`/`US5670516`/`EP1368032B1` expired | Cannot patent known CoM; would need novel analog/prodrug |
| **MoU Patent FTO** | **High Risk (Amber)** | Active Stanford `WO2020252146A1`, `US10449205B2`, `EP3423067B1`; CWRU `WO2015065716A1` | Formal claim-by-claim counsel FTO / licensing assessment |
| **Stereochemistry** | **Critical Risk (Red)** | 4 chiral centers; `42.6×` AMPA swing (`(-)-2` `1,300 nM` vs `(+)-2` `55,400 nM`) | Chiral resolution; test `(-)-2`, `(+)-2`, `(+/-)-2` separately |
| **AMPA Off-Target** | **Critical Risk (Red)** | `(-)-2` `[3H]AMPA` `IC50 = 1,300 nM` (equipotent to tezampanel `1,400 nM`) | Require `IC50_AMPA / IC50_15PGDH >= 100×` (or `(+)-2` eutomer) |
| **GluK1 Off-Target** | **High Risk (Red)** | **Untested**; cousins `CHEMBL14935`/`3088054`/`189985`/`191249` `Ki/Kb = 200–1,690 nM` | Human GluK1/GluK2/GluA2 radioligand + patch-clamp panel |
| **Oral / Cell PK** | **High Risk (Red)** | Net `-1` zwitterion at pH 7.4 (`TPSA 103.8 Å²`); cousins need IV/SC or ester prodrug | Caco-2/PAMPA, `fu`, intracellular muscle PGE2, ester prodrug |
| **Renal / DDI** | Moderate–High Risk | Tezampanel primarily renal unchanged; anionic `-COOH`+tetrazole OAT risk | OAT1/OAT3, OATP1B1/1B3, renal CL in elderly CKD modeling |
| **AMES / hERG / QTc / DILI** | Unknown (Data Gap) | `0` experimental data; C3 `-COOH` acyl-glucuronide potential; PubChem 429 | Full GLP-aligned Ames, hERG/QT, CYP, hepatocyte acyl-gluc. |
| **15-PGDH Target Validity** | **Unproven (Red)** | `0/26,086` ChEMBL records; rigid `-1` zwitterion vs lipophilic `SW033291` (`Ki 0.1 nM`) | Recombinant `P15428` IC50 + orthogonal LC-MS PGE2 + SDR panel |
| **On-Target Chronic Safety** | Moderate–High Risk | GI tumor suppressor (`PMID: 15574495`); EMT metastasis (`PMID: 36288851`); *HPGD* PHO (`18500342`) | Pulse/intermittent dosing; CRC screening; monitor periostosis/GI |
| **Synthesis / Scale-Up** | Low–Moderate Risk | Tetrazole energetic hazard during azide cycloaddition; 4 stereocenters | DSC/ARC calorimetry + asymmetric synthesis route |

---

## 8. Decisive Go/Kill Plan

Do **not** advance `CHEMBL16303` as-is. Gate any spend behind a low-cost **3-step Go/Kill cascade**:
1. **Stereodefined Biochemical Gate:** Separate/source `(+/-)-2`, `(-)-2`, and `(+)-2`; run recombinant human 15-PGDH (`P15428`) `IC50` with orthogonal PGE2 LC-MS readout plus **SDR counter-screens** (`11β-HSD1/2`, `17β-HSD`, `CBR1`). **KILL** if `IC50 > 500 nM` for all isomers or if potency resides solely in AMPA-active `(-)-2` with `<100×` selectivity.
2. **CNS Selectivity Gate (only if Step 1 passes):** Profile human `GluK1`, `GluK2`, `GluA1–4`, and `NMDA` binding/functional `IC50` (note: only `(+)-2` offers a plausible rescue path if it proves 15-PGDH-active and AMPA/GluK1-sparing).
3. **ADME/Safety Gate:** Measure `LogD7.4`, Caco-2 (with/without ester prodrug), `fu`, `Kp,uu,brain`, `OAT1/OAT3`, `Ames`, `hERG`, and hepatocyte acyl-glucuronide stability before any in vivo study.

**Verified Key Citations:** `CHEMBL16303`, `CHEMBL1293255` (`P15428`), `CHEMBL1129921` (DOI: `10.1016/S0960-894X(97)00185-6`), `CHEMBL14935`, `CHEMBL2103869`, `CHEMBL2107328`, `CHEMBL3088054`, `CHEMBL4061483`, `PDB: 2GDZ`; `PMID: 15196302`, `20356304`, `24140446`, `24486883`, `24631589`, `26068857`, `33303683`, `36774348`, `41308124`, `40608981`, `42228536`, `42398271`, `43176735`, `43017731`, `15574495`, `36288851`, `18500342`, `37705574`, `37591693`, `42996629`; `NCT00567086`, `NCT00832546`, `NCT00790790`, `NCT00785577`, `NCT06538558`, `NCT07613684`, `NCT07921420`.