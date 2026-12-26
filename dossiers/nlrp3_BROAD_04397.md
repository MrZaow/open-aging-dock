# OpenAgingLab Tier 1 Primary Audit: Tivozanib vs. NLRP3 (`nlrp3_BROAD_04397`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` *(unsuitable for chronic daily or intermittent/pulsed aging/inflammasome repurposing)*

---

## 1. Executive Summary

Tivozanib (**AV-951 / KRN-951**; brand name **Fotivda®**; `CHEMBL1289494`, PubChem CID `9911830`, ATC `L01EK03`) is a launched, prescription-only, oral **VEGFR-1/2/3 tyrosine kinase inhibitor** approved for advanced renal cell carcinoma (RCC; EMA August 2017, FDA NDA `212904` March 10, 2021). Despite a favorable rigid-docking score (`-9.399 kcal/mol`) into the canonical MCC950/CRID3 allosteric NACHT pocket of NLRP3 (`CHEMBL1741208`), tivozanib **must be rejected** on translational pharmacology and clinical safety grounds:

1. **Zero NLRP3 Evidence & Critical Name-Confusion Trap:** Neither PubMed/EuropePMC nor ChEMBL (`0/993` records) supports NLRP3 inhibition by tivozanib. Published NLRP3 activity belongs to the structurally unrelated drug **tivantinib** (ARQ-197; `PMID:36843841`), not tivozanib.
2. **Severe Inverted Selectivity & Unbound Exposure Failure:** At the approved oncology dose (`1.34 mg` QD, 21 days on / 7 days off), total `Cmax,ss` is `86.9 ng/mL` (`191.0 nM`), with **>99% plasma protein binding (`fu < 0.01`)**, yielding unbound `Cmax,u < 1.91 nM`. This already exceeds cellular **VEGFR-1/2/3 IC50** (`0.16–0.24 nM`) by **8–12×** and approaches **c-Kit/PDGFRβ IC50** (`1.63–1.72 nM`), while reaching only **0.008×** of the theoretical `Kd` (`238.3 nM` at 310 K) implied by `-9.399 kcal/mol` (or **0.0019–0.019×** vs. 1 µM–100 nM target potency).
3. **Unacceptable Anti-Angiogenic & Cardiovascular Toxicity:** Although Fotivda® carries **no FDA Boxed Warning**, its Warnings & Precautions encompass hypertensive crisis, cardiac failure, arterial/venous thromboembolism, hemorrhage, GI perforation, RPLS, proteinuria, thyroid dysfunction, wound-healing impairment, and embryo-fetal teratogenicity (`8%` fatal adverse reactions overall). A 2024 network meta-analysis of 69 RCTs (`30,180` patients; `PMID:37991373`) ranked **tivozanib #1 for MACE risk** among 11 VEGF-TKIs (**OR = 3.34**).
4. **Prolonged Accumulation & Access Barriers:** A terminal `t1/2` of `111 h` (`~4.6 days`; `~23 days` for 5× `t1/2` washout) precludes safe pulse dosing. It has **no generic**, **no OTC access**, and costs ~\$31,066 (US cash) per 21-capsule cycle.

---

## 2. Compound Identity, Physicochemistry & Commercial Access

| Property | Value | Source / Verification |
| :--- | :--- | :--- |
| **Generic / Dev. Names** | Tivozanib (free base); AV-951, KRN-951; Fotivda® | ChEMBL / FDA NDA `212904` |
| **CAS Numbers** | `475108-18-0` (free base); `682745-41-1` (HCl·H₂O) | Chemical suppliers / PubChem *(note: `918504-65-1` is vemurafenib, not tivozanib)* |
| **ChEMBL / PubChem IDs** | `CHEMBL1289494` (free base); `CHEMBL2105756` (HCl·H₂O); CID `9911830` | ChEMBL / PubChem |
| **InChIKey (free base)** | `SPMVMDHWKHCIDT-UHFFFAOYSA-N` | ChEMBL |
| **Formula / MW** | `C22H19ClN4O5`; `454.87 g/mol` (free base), `509.3 g/mol` (HCl·H₂O) | ChEMBL / FDA label (`1.34 mg` = `1.50 mg` salt) |
| **SMILES** | `COc1cc2nccc(Oc3ccc(NC(=O)Nc4cc(C)on4)c(Cl)c3)c2cc1OC` | Verified exact match |
| **Lipophilicity / TPSA** | `ALogP = 5.64` (1 Ro5 violation); `TPSA = 107.74 Å²`; HBD `2`, HBA `7`, RB `6` | ChEMBL |
| **QED / Tanimoto** | `QED = 0.3879` (weighted `0.39`); `max_tanimoto = 0.2059` vs. NLRP3 actives | Task JSON / ChEMBL |
| **Regulatory Status** | **Rx only**, oncology. EMA approved Aug 2017; FDA approved Mar 10, 2021 (after 2013 CRL on TIVO-1, `HR = 1.245`, `PMID:24019545`). `45` CT.gov trials total. | FDA NDA `212904`, EMA EPAR, CT.gov |
| **OTC / Generic / Cost** | **No OTC; no generic.** Brand Fotivda® ~\$31,066 US cash / 21 × `1.34 mg` caps (AWP ~\$1,817/cap). Research APIs via Sigma-Aldrich, Selleckchem, MedChemExpress, Cayman. | Drugs.com / Vendor catalogs |

---

## 3. Target Novelty, Disambiguation & Structural Assessment (NLRP3)

### 3.1 Literature & Database Novelty Audit
- **ChEMBL (`CHEMBL1741208`):** `0` NLRP3 bioactivity records out of `993` total entries for `CHEMBL1289494`.
- **EuropePMC / PubMed:** Exact title/abstract search `(tivozanib) AND (NLRP3 OR inflammasome OR pyroptosis OR IL-1beta OR IL-18)` yields only `2` non-mechanistic hits:
  - `PMID:42026237` (2026, *Acta Pharmacol Sin*, pre-fetched) studies **MDR1 efflux inhibition** to sensitize hepatoblastoma to doxorubicin—not NLRP3 inhibition.
  - `PMID:34921994` (2022, *Pharmacol Res*) is a broad review of FDA-approved protein kinase inhibitors.
- **Tivantinib vs. Tivozanib Disambiguation:** **Tivantinib** (a staurosporine-like c-Met/microtubule agent) directly inhibits NLRP3 ATPase activity and pyroptosis *in vivo* (`PMID:36843841`, *iScience* 2023). Automated queries often conflate the two names; **tivozanib has zero experimental evidence** of NLRP3 modulation.

### 3.2 Docking Pose & Medicinal Chemistry Critique
- **Pocket Mapping:** Docked contacts (`ALA227_A, ALA228_A, ARG578_A, GLN624_A, GLU629_A, ILE411_A, LEU628_A, PHE575_A, PHE579_A, PRO352_A`; `14` contacts, `3` polar) occupy the canonical **MCC950/CRID3 allosteric NACHT cleft** resolved in `PDB:7ALV` (X-ray, `2.835 Å`) and `PDB:7PZC` (cryo-EM, `3.9 Å`; reviewed in `PMID:42515785`).
- **Pharmacophore Analysis:** Tivozanib's **diarylurea** (`-NH-C(=O)-NH-`) can mimic the central H-bond array of MCC950 (`CHEMBL4288808`; `IC50 = 7.5 nM` mBMDM / `~8 nM` hHMDM, `PMID:25686105`) near `ARG578` and the Walker A `ALA227/228` motif, explaining the low-Tanimoto (`0.2059`) scaffold-hop score (`-9.516 / -9.283`, consensus `-9.399 kcal/mol`). However, tivozanib **lacks MCC950's acidic sulfonylurea anion** (`pKa ~4.5–5`) required for strong electrostatic clamping to `ARG578`/Walker A, and its neutral `6,7-dimethoxyquinoline-4-oxy` core (`ALogP = 5.64`) favors nonspecific hydrophobic packing (`11/14` apolar contacts). Docking enthalpy without solvation/strain correction dramatically overestimates affinity for lipophilic diarylureas.

---

## 4. ChEMBL Pharmacology & Off-Target Potency Profile

| Target (Human unless noted) | ChEMBL Target | Assay / Type | Potency | Ref. (ChEMBL / PMID) |
| :--- | :--- | :--- | :--- | :--- |
| **VEGFR-2 (KDR)** | `CHEMBL279` | Cell/FP `IC50`; biochem `Ki` | **`0.16 nM`** (`pChEMBL 9.80`); `Ki = 6.5 nM` | `CHEMBL5661970` / `PMID:16982756`; `CHEMBL5727387` |
| **VEGFR-1 (FLT1)** | `CHEMBL1868` | Cellular `IC50` | **`0.21 nM`** (`pChEMBL 9.68`) | `CHEMBL2177017` / `PMID:16982756` |
| **VEGFR-3 (FLT4)** | `CHEMBL1955` | Cellular `IC50` | **`0.24 nM`** (`pChEMBL 9.62`) | `CHEMBL2177017` / `PMID:16982756` |
| **ERK1 / ERK2** *(downstream)* | `CHEMBL3385`/`4040` | HUVEC pERK `IC50` | `0.13 / 0.18 nM` *(pathway readout)* | `CHEMBL5661970` / `PMID:16982756` |
| **HUVEC proliferation** | `CHEMBL613979` | 72 h WST `IC50` | `0.67 nM` | `CHEMBL5661970` / `PMID:16982756` |
| **c-Kit** | `CHEMBL1936` | KU812 cell `IC50` | **`1.63 nM`** (`pChEMBL 8.79`) | `CHEMBL5661970` / `PMID:16982756` |
| **PDGFRβ / PDGFRα** | `CHEMBL1913`/`2007` | NHDF cell / rec. `IC50` | **`1.72 / 2.26 nM`** | `PMID:16982756` / `CHEMBL3425418` |
| **RET** | `CHEMBL2041` | Kinobeads `Kd` | `12.0 nM` (`pChEMBL 7.92`) | `CHEMBL3991601` / `PMID:29191878` |
| **PEBP1** *(lysate screen)* | `CHEMBL4105856` | Kinobeads `Kd` | `3.0 nM` *(unconfirmed direct)* | `CHEMBL3991601` / `PMID:29191878` |
| **EphB2 / Tie2** | `CHEMBL3290`/`4128` | Biochem `IC50` | `17.5 / 78.0 nM` | `CHEMBL3425418` / `PMID:16982756` |
| **ABCG2 (BCRP)** | `CHEMBL5393` | MCF7 photolabel `IC50` | `70.0 nM` | `CHEMBL5126555` / `PMID:35483322` |
| **ABL1 / FGFR1 / c-Met / Src** | `CHEMBL1862`/`3650`/`3717`/`267` | `Kd` or `IC50` | `195 / 299 / 550 / 960 nM` | `PMID:29191878` / `PMID:16982756` |
| **hERG (KCNH2)** | `CHEMBL240` | Secondary screen `AC50` | **`>1,000 nM`** *(regulatory IC50 unestablished)* | `CHEMBL5291721` / `PMID:37468498` |
| **NLRP3** | `CHEMBL1741208` | **No data** | **N/D (`0/993` records)** | ChEMBL query |

---

## 5. Human Clinical PK, Metabolism, BBB & Free-Concentration Math

| PK / ADME Parameter | Quantitative Value | Source |
| :--- | :--- | :--- |
| **Approved Regimen** | `1.34 mg` free base PO QD × 21 d, 7 d off (`0.89 mg` for mod. hepatic impairment) | FDA NDA `212904` / EMA EPAR |
| **Oral Bioavailability (`%F`)** | **Not determined in humans**; good oral absorption, low aqueous solubility; no clinically relevant food effect | FDA NDA `212904` |
| **`Tmax` / Steady-State / Accum.** | Median `Tmax` `3–24 h`; steady state by Day `14`; **`6–7×` accumulation** | FDA label §12.3 |
| **`Cmax,ss` (total) at `1.34 mg` QD** | **`86.9 ng/mL`** (CV ~`44.7–66%`) = **`191.0 nM`** | FDA NDA `212904` |
| **Plasma Protein Binding (`fu`)** | **`>99%` bound** (mostly albumin; independent 0.1–5 µM) → **`fu < 0.01`** | FDA label / EMA EPAR |
| **`Cmax,u` (unbound) at `1.34 mg` QD** | **`< 1.91 nM`** at `fu = 0.01` (`0.96 nM` if `fu = 0.005`; `0.19 nM` if `fu = 0.001`) | Calculated (`MW 454.87`) |
| **`t1/2` / `Vd/F` / `CL/F`** | **`111 h`** (`4.6 d`; `~23 d` for 5× `t1/2`); `V/F = 123 L`; `CL/F = 0.75 L/h` (`0.693×123/0.75 = 113.7 h`) | FDA label §12.3; `PMID:21976547` |
| **Metabolism & Excretion** | Hepatic **CYP3A4** primary (minor CYP1A1); unchanged drug ~`90%` circulating; **no direct UGT clearance** (oxidative step precedes conjugation). `79.3%` feces, `11.8%` urine (metabolites only, `0%` parent). | FDA NDA `212904` / EMA EPAR |
| **Clinical DDIs** | **Rifampin** (CYP3A inducer, `NCT01363804`): `AUC0–∞ ↓ 52%` (FDA) / `48%` (EMA) → avoid. **Ketoconazole** (`NCT01363778`): no meaningful PK shift (`PMID:27128217`). **BCRP inhibitor** *in vitro* (rosuvastatin/sulfasalazine caution). | FDA label / `PMID:27128217` |
| **CNS / BBB Penetration** | Substrate for hABCB1/mAbcg2; mouse brain:plasma rises **`2.2×`** (`Abcb1a/1b-/-`) and **`2.6×`** (`Abcb1a/1b;Abcg2-/-`). Modest efflux limits CNS free exposure; GBM Phase II (`PMID:27853960`) showed anti-angiogenic effect but limited single-agent efficacy. | `PMID:32234426` / `PMID:27853960` |

### Explicit Free-Concentration (`Cmax,u` / Target Potency) Analysis
Using the **upper-bound** unbound fraction `fu = 0.01` at steady state (`1.34 mg` QD, `Cmax,u ≤ 1.91 nM`):

| Target / Benchmark | Potency (`IC50`/`Kd`) | `Cmax,u / Potency` (`fu = 0.01`) | Interpretation |
| :--- | :--- | :--- | :--- |
| VEGFR-2 (cellular) | `0.16 nM` | **`11.9×`** | Full target engagement → severe vascular toxicity |
| VEGFR-1 / VEGFR-3 (cellular) | `0.21 / 0.24 nM` | **`9.1× / 8.0×`** | Sustained pan-VEGFR blockade |
| c-Kit / PDGFRβ (cellular) | `1.63 / 1.72 nM` | **`1.17× / 1.11×`** | Borderline off-target engagement |
| Hypothetical NLRP3 (`ΔG = -9.40 kcal/mol`, 310 K)* | `238.3 nM` *(theoretical)* | **`0.0080×`** | **125× below** hypothetical `Kd` (needs >`167 mg/d`) |
| Hypothetical NLRP3 (`IC50 = 100 nM` / `1,000 nM`) | `100 / 1,000 nM` | **`0.019× / 0.0019×`** | **52–524× underexposed**; **≥625× inverted** vs. VEGFR-2 |
| hERG (`KCNH2`) | `>1,000 nM` | `<0.0019×` | Margin `>524×` *(single-conc. assay caveat below)* |

*\*Rigid-docking score converted via `Kd = exp(ΔG/RT)` at `310.15 K` purely as an order-of-magnitude benchmark; docking energies do not reliably predict experimental `Ki`.* Even at the reduced `0.89 mg` dose (est. `Cmax,u ≤ 1.27 nM`), VEGFR-2 remains engaged **~7.9×** above IC50 while any plausible NLRP3 site stays essentially unoccupied.

---

## 6. Clinical & Nonclinical Safety Evaluation

| Safety Domain | Finding & Incidence (TIVO-3 / Safety DB `n = 1,008`) | Severity / Regulatory Note |
| :--- | :--- | :--- |
| **Boxed Warning** | None (`black_box_warning = 0`) | Warnings & Precautions only |
| **Hypertension / Crisis** | **44–48%** all-grade; **20–22%** Grade 3–4 | Most common DLT (`PMID:21976547`) |
| **MACE (Meta-Analysis)** | **OR = 3.34** vs. non-users (69 RCTs, `30,180` pts) | **#1 highest** among 11 VEGF-TKIs (`PMID:37991373`) |
| **Cardiac Failure / Ischemia** | Failure: **1.6%** all-grade, `1.0%` Gr 3–4, **`0.6%` fatal**; serious ATE **2.9%** | Permanently discontinue on MI/severe ischemia |
| **VTE / Hemorrhage** | Serious VTE **3.5%**; serious bleeding **3.5%** (`0.6%` fatal subdural hematoma) | Fatal AEs overall: **`8%`** (pneumonia `1.7%`, hepatobiliary `1.2%`) |
| **hERG / QTc Prolongation** | Clinical QTc prolongation noted in EMA EPAR; nonclinical single-conc. hERG assay **failed to define `IC50`** per ICH S7B (FDA NDA `212904`) | Monitor ECG/electrolytes in at-risk patients |
| **Hepatotoxicity / DILI** | ALT/AST/bilirubin elevations; Phase I `1.5 mg`: Gr 3–4 transaminitis (`2/11`, `PMID:21976547`); fatal hepatobiliary `1.2%` | Reduce to `0.89 mg` in mod. hepatic; avoid in severe |
| **Renal / Endocrine / Other** | Proteinuria **8%** (`2%` Gr 3); thyroid dysfunction **11%** (`8%` hypothyroidism); GI perforation/fistula; RPLS; impaired wound healing | Mandatory BP, urine protein, TSH, and LFT monitoring |
| **Genotox / Carcinog. / Repro** | **Ames/CHO/mouse micronucleus negative.** **No carcinogenicity studies.** Rat infertility `≥0.3 mg/kg/d` (`~2×` human); **embryo-fetal lethality & malformations** | Contraindicated in pregnancy; teratogenic |

**Trial & Discontinuation Context:** `NCT01673386` (RCC preference) and `NCT01807156` (HCC) were terminated; TIVO-1 (`PMID:24019545`) received a 2013 FDA CRL (`OS HR = 1.245`, confounded by crossover); TIVO-3 (`NCT02627963`, `PMID:31810797`) achieved approval solely in heavily pretreated **≥2 prior therapies** RCC where fatal/cardiovascular risk is balanced against terminal cancer progression.

---

## 7. Translational Conclusion & Recommendations

- **Final Verdict:** `REJECTED_CLINICAL_SAFETY`.
- **No Repurposing Path:** Tivozanib cannot be dosed safely in healthy aging or chronic inflammatory populations—neither daily nor pulsed—due to `t1/2 = 111 h`, `>99%` protein binding, extreme cardiovascular/MACE liability (`OR 3.34`), embryo-fetal teratogenicity, and an insurmountable **~600–6,000× inverted selectivity window** favoring VEGFR-1/2/3 over hypothetical NLRP3 binding.
- **No Delivery Fix:** Solubility/bioavailability is *not* the bottleneck (already `Cmax,ss = 191 nM` at `1.34 mg`); liposomal/phytosomal enhancement would merely worsen on-target VEGF toxicity.
- ** Medicinal Chemistry Follow-Up (If Any):** Do **not** test tivozanib in humans or animals for aging/NLRP3. Only consider **novel diarylurea/sulfonylurea NLRP3 scaffolds** lacking the VEGFR-binding 6,7-dimethoxyquinoline-4-oxy hinge motif (e.g., MCC950 analogs or non-kinase chemotypes reviewed in `PMID:42515785`).