<!-- task_key=deep_red_team:15pgdh_AI_PERI_07:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier — `AI_PERI_07` vs. 15-PGDH (`CHEMBL1293255`)

**Verdict: `DOWNGRADE_RISK`** *(Downgraded from Round 1 `PROMISING_NOVEL` — FTO AMBER/CAUTION, NOT cleared for priority synthesis without claim-charting & ATX/15-PGDH biochemical gating)*

---

## 1. Executive Summary & Chemical Identity

| Property | `AI_PERI_07` (Candidate) | `MF-PGDH-011` (`CHEMBL5783385`) | `CHEMBL5915247` | `SW222746` (`CHEMBL5220884`) |
| :--- | :--- | :--- | :--- | :--- |
| **Chemical / Series** | `4-((1-(1H-benzo[d][1,2,3]triazole-5-carbonyl)piperidin-4-yl)methyl)benzamide` | `(1-(3-Cl-Ph)-1H-BTZ-5-yl)(pip-1-yl)methanone` (`US-11345702-B1`) | N1-(3-Cl-Ph)-indole-5-CO-pip (`US-11345702-B1`) | Quinoxaline amide (`PMID:36322935`, `PDB:8CWL`) |
| **SMILES / CAS** | `NC(=O)c1ccc(CC2CCN(C(=O)c3ccc4[nH]nnc4c3)CC2)cc1` | `O=C(c1ccc2c(c1)nnn2-c1cccc(Cl)c1)N1CCCCC1` | `O=C(c1ccc2c(ccn2-c2cccc(Cl)c2)c1)N1CCCCC1` | CAS `2241676-74-2` |
| **Formula / MW** | `C20H21N5O2` / **363.42 Da** | 340.81 Da | 338.84 Da | 398.47 Da |
| **cLogP / ALogP** | 2.15 *(Round 1 RDKit)* | 3.70 | 4.91 | — |
| **TPSA (Ertl, Å²)** | **104.97 Å²** *(43.09 + 20.31 + 41.57)* | **51.02 Å²** | **25.24 Å²** | Low-mod |
| **HBD / HBA (N+O)** | 2 *(3 NH donors)* / 4 *(N+O = 7)* | 0 / 4 | 0 / 2 | — |
| **Fsp³ / RotB / QED** | 0.300 (6/20 C) / 3 / 0.7408 | — | — | — |
| **Ionization (pH 7.4)** | **Weak acid**: `1H-BTZ-5-CONR2` NH `pKa ~7.2–8.2` (**14–61% anionic**) | Neutral | Neutral | Neutral |
| **15-PGDH Potency** | **Unmeasured** *(consensus −10.641 kcal/mol; MD RMSD 1.984 Å; `md_interaction_kcal = null`)* | **`IC50 = 3.1 nM`** (`pChEMBL 8.51`, `CHEMBL5738135`) | **`IC50 = 0.5 nM`** (`pChEMBL 9.30`, `CHEMBL5738135`) | **`IC50 = 3.0 nM`** (`ΔTm = 19.5 °C`) |

*Data hygiene:* Pre-fetched `PMID:26080731` (BRAF inhibitor metastasectomy) is an irrelevant query artifact and excluded. PubChem returned `HTTP 429` both in pre-fetch and re-query; `XLogP`/CID lookup and local RDKit PAINS/Brenk re-verification remain open bench checks. `AI_PERI_07` is a trivial 1-step amide coupling of two commercial building blocks: **`1H-benzotriazole-5-carboxylic acid`** (CAS `23814-12-2`) + **`4-(piperidin-4-ylmethyl)benzamide`** (HCl salt CAS `333795-11-2`; 114 ChEMBL analogs, e.g., `CHEMBL4558800`, `CHEMBL4979500`).

---

## 2. Why Round 1 `PROMISING_NOVEL` Fails Red-Team Scrutiny

Round 1 correctly noted that *N*-acylating the piperidine removes the basic-amine NMDA NR2B pharmacophore. However, it **traded NR2B liability for three deeper flaws**:

1. **Unrecognized 15-PGDH prior-art & inverted SAR:** A `benzotriazole-5-carbonyl-piperidine` is *already* a **3.1 nM** human 15-PGDH inhibitor (`MF-PGDH-011` / `CHEMBL5783385` in `US-11345702-B1` / `WO2021151014A1` / `CN115335043B`), alongside clinical candidate **`MF-300`** (CAS `2673403-86-4`, `~1.6 nM`, `NCT07613684`/`NCT07921420`). Yet **0/13** piperidine amides in `US-11345702-B1` (`CHEMBL5729136`, 43 unique `IC50` rows) bear a C3/C4 substituent, and **all** top actives (`CHEMBL5915247` `0.5 nM`, `CHEMBL5856725` `0.6 nM`, `CHEMBL5783385` `3.1 nM`) are **neutral, `HBD = 0`, low-TPSA (`25–51 Å²`)** molecules bearing a large **N1-aryl** hydrophobic anchor. `AI_PERI_07` **flips the scaffold 180°**: it strips the N1-aryl group (`N1-H`), introduces an acidic/anionic `1H-BTZ` (`TPSA 104.97 Å²`, **2–4× higher** than potent congeners), and appends `para-carbamoylbenzyl` at piperidine C4. In the induced-fit closed pocket of 15-PGDH (`PDB:8CVN`/`8CWL`/`8FD8`, `PMID:36774348`; `9PFL`/`9PFM`, `PMID:40864846`; `12YV`, `PMID:43097690`; UniProt `P15428` binding sites `138, 148, 151, 186`), docking (`-10.641 kcal/mol`, no `Tyr151`/`Ser138` anchor listed in contact set) risks **over-rewarding unpenalized polar H-bonds** while under-penalizing desolvation of a partially anionic `1H-BTZ` + primary benzamide.
2. **Tanimoto blind spot at `≥ 0.70`:** While ChEMBL truly returns **0 hits at `≥ 0.70` and `≥ 0.60`** (consistent with Round-1 `max_tanimoto = 0.3108` vs. `CHEMBL1293255` actives), **50–60% similarity reveals potent nanomolar Autotaxin (ATX/`ENPP2`) inhibitors** utilizing the exact **free `1H-benzotriazole-5-carbonyl` zinc-binding group (ZBG)** proven in **`BI-2545`** (`PDB:5OHI`, `IC50 = 2.2 nM`, `PMID:29259743`).
3. **Chronic geroscience class risk:** 15-PGDH is a canonical **tumor suppressor**; chronic inhibition promotes EMT/liver metastasis (`PMID:36288851`) and mimics germline `HPGD` loss-of-function (pachydermoperiostosis/PHO).

---

## 3. Patent / FTO & Prior-Art Audit

| Patent / Publication | Assignee / Year | Scope & Overlap with `AI_PERI_07` | FTO Risk Rating |
| :--- | :--- | :--- | :--- |
| **`US-11345702-B1`** (`WO2021151014A1`, `CN115335043B`) | Myoforte Therapeutics / Epirium Bio (2021–2022) | "PGDH inhibitors and methods of making and using." Discloses **`MF-PGDH-011` (`CHEMBL5783385`, `3.1 nM`)**, a `BTZ-5-carbonyl-piperidine` 15-PGDH inhibitor. All 43 ChEMBL-indexed `IC50` rows are N1-aryl, unsubstituted piperidines — **distinguishes** `AI_PERI_07`, but exact Claim 1 Markush limits require attorney verification. | **AMBER–HIGH** *(Obviousness / Markush check)* |
| **`WO2024158931A1` / `WO2025042785A1` / `WO2026024888A1`** | Epirium Bio Inc. (2024–2026) | Follow-on PGDH inhibitor filings; specifications explicitly enumerate **`benzotriazole`** among optional 5- to 10-membered heteroaryl cores ("ring Q"). Verbatim independent claims were not retrieved in full; must be claim-charted. | **AMBER–HIGH** *(Active live prosecution)* |
| **`US-9789116-B2` / `US-9790233-B2` / `US-10301320-B2` / `US-10869871-B2`** | Case Western / SW033291 series (2017–2020) | Thieno[2,3-*b*]pyridine/sulfoxide scaffolds (`SW033291`/`SW209415`); **chemically orthogonal** to `AI_PERI_07`, though method-of-use claims for regenerative indications warrant review. | **LOW–MOD** *(Use-claim check)* |
| **`US-10669268-B2` / `US-10849881-B2`** | Hoffmann-La Roche Inc. (2020) | ATX (`ENPP2`) inhibitors bearing **`1H-BTZ-5-carbonyl`** coupled to bicyclic/bridged dipyrrole diamines (`CHEMBL5968286`, `CHEMBL6043408`, `CHEMBL5904697`). Monocyclic 4-benzylpiperidine is structurally outside bridged core, but flags **ATX patent crowding**. | **LOW (FTO) / HIGH (Biology)** |
| **`US-8993586-B2` / `US-8497281-B2` / `US-9663470-B2`** | ACC1/2 & 11β-HSD1 assignees (2013–2017) | `1H-BTZ-5-carbonyl-piperidine` scaffolds active on ACC1/2 (`CHEMBL3699912`) and 11β-HSD1 (`CHEMBL3669383`); orthogonal target indications. | **LOW (FTO) / MOD (Off-target)** |

*Assessment:* Not a confirmed `PATENT_BLOCK` (no verified literal claim-element hit on the exact `N1-H` + `4-(4-carbamoylbenzyl)piperidine` combination), **but FTO is NOT clear**: active Epirium/Myoforte filings (`WO2021151014A1` → `WO2026024888A1`) create high **claim-chart & obviousness** exposure (risk over `MF-PGDH-011` + CAS `333795-11-2`).

---

## 4. ChEMBL Close-Analog Selectivity & Off-Target Audit

ChEMBL REST similarity search returned **0 hits at `≥70%` and `≥60%`**, and **24 hits at `≥50%`**, plus **68** `1H-BTZ-5-carbonyl-piperidine` substructure records:

| ChEMBL ID | Similarity / Relation | Target (`ChEMBL ID`) | Measured Potency | Source Patent / PMID | Liability Signal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`CHEMBL4895916`** | **59.6%** *(nearest)* | *P. falciparum* (`CHEMBL364`) | −16% inhib. (inactive) | `CHEMBL4888484` | Screening decoy |
| **`CHEMBL4558800`** | **55.8%** *(4-CONH2-benzylpip)* | *P. aeruginosa* (`CHEMBL348`) | 9–31% inhib. | `CHEMBL4513160` | Building-block analog |
| **`CHEMBL6043408`** | **51.5%** *(`1H-BTZ-5-CO`)* | **Human ATX / `ENPP2`** (`CHEMBL5735288`) | **`IC50 = 4.0 nM`** (`pChEMBL 8.40`) | `US-10669268-B2` | **CRITICAL Zn²⁺-ZBG off-target** |
| **`CHEMBL5968286`** | **53.7%** *(`1H-BTZ-5-CO`)* | **Human ATX / `ENPP2`** (`CHEMBL5735288`) | **`IC50 = 7.0 nM`** (`pChEMBL 8.15`) | `US-10669268-B2` | **CRITICAL Zn²⁺-ZBG off-target** |
| **`CHEMBL5904697`** | **50.8%** *(`1H-BTZ-5-CO`)* | **ATX / `ENPP2`** (`CHEMBL5736202`) | **`IC50 = 59.2 nM`** (`pChEMBL 7.23`) | `US-10849881-B2` | **HIGH off-target risk** |
| **`CHEMBL3699912`** | Substruct. *(`BTZ-5-CO-pip`)* | **ACC2 (`CHEMBL4829`) / ACC1 (`CHEMBL3351`)** | **`IC50 = 45.0 / 219.0 nM`** | `US-8993586-B2` | **HIGH metabolic off-target** |
| **`CHEMBL1089206`** | Substruct. *(`BTZ-5-CO-pip`)* | **ACC2 (`CHEMBL4829`)** | **`IC50 = 505.0 nM`** | `PMID:20219367` | Moderate off-target |
| **`CHEMBL3669383`** | Substruct. *(`BTZ-5-CO-pip`)* | **11β-HSD1 (`CHEMBL4235`)** | **`IC50 = 656.0 nM`** | `US-8497281-B2` | Moderate off-target |
| **`CHEMBL1259073`** | Substruct. *(`BTZ-5-CO-pip`)* | 5-HT1A series (`CHEMBL1255227`) | `Ki = 910.0 nM` | `PMID:20860381` | Minor CNS check |
| **`CHEMBL5783385`** | `MF-PGDH-011` *(N1-3-Cl-Ph)* | **15-PGDH (`CHEMBL1293255`)** | **`IC50 = 3.1 nM`** | `US-11345702-B1` | Benchmark / SAR flip |

**Precedent note:** `BI-2545` (`PDB:5OHI`, `IC50 = 2.2 nM` hATX, `hERG > 10 μM`, `PMID:29259743`) proves `1H-BTZ-5-CONR` engages ATX's catalytic `Zn2+` site. Note Phase 3 ATX inhibitor **ziritaxestat** (`CHEMBL3828074`, `IC50 = 131 nM`, `CHEMBL3691`) failed ISABELA IPF trials (`PMID:38071462`), highlighting systemic lipid-axis risks from dual 15-PGDH/ATX modulation (opposing/confounded `PGE2` vs. `LPA` biology). By contrast, **alizapride** (`CHEMBL290194`, `max_phase 3`, D2 antagonist `CHEMBL217`, 0 ChEMBL `drug_warnings`) shows the `BTZ-5-CONR` motif itself is clinically tolerated when selectivity is controlled.

---

## 5. ADME, Structural Alerts, Toxicity & Assay-Interference Risks

- **PAINS / Brenk / Ames:** Unsubstituted non-nitro `1H-BTZ-5-carboxamides` lack classic DNA-reactive nitro/aniline Ames alerts (0 PAINS/Brenk in Round 1), **but** mandatory GLP **Ames (±S9)** + **micronucleus** + **nitrosamine/acid-stability check** (pH 1–2, potential triazole ring stress) remain required prior to FIH.
- **hERG / QT:** Removing the basic piperidine lowers classic hERG risk (cf. `BI-2545` `hERG IC50 > 10 μM`, `PMID:29259743`). Still **unmeasured**; chronic geroscience requires manual patch-clamp **`hERG IC50 / Cmax,u ≥ 100×`** (regulatory floor `≥ 30×`).
- **Metabolism & DILI:** Three soft spots: (1) **UGT *N*-glucuronidation** of `1H-BTZ` `N–H` (rapid Phase II clearance, enterohepatic recycling); (2) **amidase hydrolysis** of `para-CONH2` → `para-COOH` (creates a zwitterion/dianion, potential **OAT/OATP** substrate/DDI & BSEP/DILI flag); (3) **CYP-mediated oxidation / triazole *N*-oxidation**. Also evaluate **DILI** (`hepatocyte ATP/BSEP`, `GSH` trapping) and **CYP1A2/2C9/2C19/2D6/3A4** inhibition + TDI.
- **Permeability / Tautomerism:** Rapid **`1H` ↔ `2H` tautomerism** + partial ionization (**14–61% anionic** at pH 7.4) + **`TPSA = 104.97 Å²`** risks low passive permeability and **P-gp/BCRP efflux** — contrasting sharply with oral quinoxaline lead cpd 49 (`F = 63%`, `Papp = 45×10⁻⁶ cm/s`, `PMID:36322935`).
- **Assay interference:** `1H-BTZ` is UV-active, weakly fluorescence-quenching, and a **metal chelator (`Zn²⁺/Cu²⁺/Fe²⁺`)**. Primary 15-PGDH screening **must** pair NADH/optical assays with an **orthogonal LC-MS `PGE2` → `15-keto-PGE2`** readout, `0.01% Triton X-100` detergent test, and **DLS aggregation** control.

---

## 6. Quantitative Free-Concentration (`Cmax,u`) & Safety-Margin Matrix

Because `AI_PERI_07` has **no experimental `IC50`, `fu`, or PK**, the table models **illustrative oral human exposure boundaries** (`MW = 363.42 Da`; benchmarked against `MF-300` Phase 2 doses of **75 mg & 200 mg QD**, `NCT07921420`; `NCT07613684` Phase 1 SAD 75–800 mg / MAD 75–200 mg QD × 5d, completed 2025-10-09, n=100, urinary `PGE2`/`PGE-MUM` engagement, no SAEs):

| Scenario (`Cmax,tot`, `fu`) | `Cmax,tot` (nM) | **`Cmax,u` (nM)** | 15-PGDH Cov. if `IC50 = 3 nM` | 15-PGDH Cov. if `IC50 = 50 nM` | Margin vs. ATX (`50 nM`)* | Margin vs. ACC2 (`45 nM`)* | Margin vs. 11β-HSD1 (`656 nM`)* | Redfern Ratio vs. hERG (`10 μM`)* |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **200 ng/mL, `fu = 0.10`** | 550 | **55.0** | 18.3× | **1.1×** *(fail)* | **0.9×** *(hits!)* | **0.8×** *(hits!)* | 11.9× | 182× *(pass)* |
| **500 ng/mL, `fu = 0.15`** | 1,376 | **206.4** | 68.8× | **4.1×** *(marginal)* | **0.2×** *(4× over!)* | **0.2×** *(4.6× over!)* | 3.2× | **48×** *(<100×)* |
| **1,500 ng/mL, `fu = 0.15`** | 4,127 | **619.1** | 206.4× | 12.4× | **0.1×** *(severe)* | **0.1×** *(severe)* | **1.1×** | **16×** *(FAIL <30×)* |
| **1,500 ng/mL, `fu = 0.25`** | 4,127 | **1,031.9** | 344.0× | 20.6× | **0.05×** *(severe)* | **0.04×** *(severe)* | **0.6×** | **10×** *(FAIL <30×)* |

*\*Benchmark surrogate `IC50` values anchored to `CHEMBL5904697` (`59.2 nM`), `CHEMBL3699912` (`45.0 nM`), `CHEMBL3669383` (`656 nM`), and `BI-2545` (`hERG > 10 μM`).* **Key finding:** At `Cmax,u ≥ 55 nM`, **any ATX/ACC2 potency ≤ 500 nM collapses selectivity below 10×**; if 15-PGDH potency drops to `≥ 50 nM` (SAR flip), the therapeutic window is **≤ 0**.

---

## 7. On-Target Translational Safety & Chronic vs. Pulse Feasibility

- **Oncology red flag (`15-PGDH` tumor suppressor):** Chronic `PGE2` elevation drives colonic adenoma/tumorigenesis in `Hpgd`-null mice and **enhances colon cancer liver metastasis via EMT** (`SW033291`, `PMID:36288851`, *Anticancer Res* 2022). In elderly (`≥ 65 yr`) sarcopenia patients with high occult polyp prevalence, **continuous chronic inhibition is unacceptable** without oncology/colonoscopy gating and **intermittent/pulse dosing** (mirroring exercise-like transient `PGE2` spikes; cf. `PMID:33303683`, `PMID:43176735`, `PMID:43017731`).
- **Human genetics (`HPGD` LOF):** Biallelic deficiency causes **pachydermoperiostosis (PHO / Touraine-Solente-Golé syndrome)** — digital clubbing, periostosis, pachydermia, and endocrine alterations (`PMID:39878145`, `PMID:42332506`). Monitor bone/skin thickening, GI bleeding/mucosal ulceration, and NSAID/COX-2 pharmacodynamic antagonism.

---

## 8. Master FTO & Liability Summary Table + Go/No-Go Gates

| Domain | Status | Core Evidence | Required Mitigation / Go-No-Go Gate |
| :--- | :---: | :--- | :--- |
| **Patent / FTO** | **AMBER–HIGH** | `MF-PGDH-011` (`3.1 nM`) in `US-11345702-B1`; `BTZ` in `WO2024158931A1`/`WO2026024888A1` | Formal claim-chart vs. Epirium/Myoforte PCT families **before synthesis investment** |
| **On-Target SAR** | **HIGH RISK** | Inverted vs. `HBD=0`, `TPSA 25–51 Å²` N1-aryl series; no `Tyr151`/`Ser138` anchor | Biochemical **15-PGDH `IC50 ≤ 10 nM`** + orthogonal **LC-MS `PGE2`** + **co-crystal/SPR** |
| **Off-Target Selectivity** | **CRITICAL** | `1H-BTZ-5-CO` hits **ATX (`4–59 nM`)**, **ACC2 (`45 nM`)**, **11β-HSD1 (`656 nM`)** | **Gate:** ATX/ACC1/ACC2/11β-HSD1 **`IC50 > 1 μM` (≥ 100×)** + **Eurofins/Safety44** |
| **ADME / PK** | **MOD–HIGH** | `TPSA 104.97 Å²`, `pKa ~7.2–8.2`, UGT *N*-glucuronidation, amidase hydrolysis | Measured `pKa`, `LogD7.4`, MDCK-MDR1 efflux `< 3`, HLM/hepatocyte `t1/2`, `fu,p` |
| **AMES / hERG / DILI** | **OPEN / MOD** | Non-nitro BTZ Ames-clean class; hERG lower than basic amines but unmeasured | GLP Ames (±S9), manual hERG (**`≥ 100× Cmax,u`**), BSEP/DILI, CYP panel + TDI |
| **Chronic Aging Safety** | **HIGH RISK** | Tumor suppressor (`PMID:36288851`); `HPGD` LOF PHO (`PMID:42332506`) | **Pulse/intermittent PK** (`PGE-MUM` guided), exclude CRC/polyp history |
| **Local RDKit / PubChem** | **OPEN CHECK** | PubChem HTTP 429 prevented CID/`XLogP` re-check | Verify exact `XLogP`/PAINS/Brenk/SureChEMBL match locally before ordering |

**Final Recommendation — `DOWNGRADE_RISK`:** Do **not** fast-track `AI_PERI_07` as a priority lead. First clear the Epirium patent claim chart; if proceeding to minimal probe testing (low cost via 1-step amide coupling), gate on **dual biochemical titration of 15-PGDH (LC-MS orthogonal) vs. ATX (`ENPP2`), ACC2, and 11β-HSD1** — and consider **replacing the free `1H-BTZ-5-CO` ZBG** with a neutral, non-zinc-chelating `HBD = 0` bioisostere to restore 15-PGDH SAR parity, oral permeability, and selectivity.