# Tier 1 Primary Audit: Abemaciclib (`BROAD_00147`) vs. NLRP3 (`CHEMBL1741208`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** **Rejected for chronic anti-NLRP3 repurposing** (`REJECTED_CLINICAL_SAFETY`; *not* a `CHRONIC_DAILY_CANDIDATE`, and unsuitable even as an `INTERMITTENT_PULSE_ONLY` direct NLRP3 agent given severe oncology toxicities, zero direct NLRP3 evidence, and inverted selectivity).  
**Target:** NACHT, LRR and PYD domains-containing protein 3 (NLRP3; `CHEMBL1741208`; UniProt `Q96P20`, 1,036 aa)  
**Candidate:** Abemaciclib (LY2835219; Verzenio / Verzenios, Eli Lilly; FDA approved Sept 28, 2017)  
**Audit Date:** 2026-12-26 | **Record ID:** `nlrp3_BROAD_00147`

---

## 1. Executive Summary

Abemaciclib is an orally bioavailable, brain-penetrant ATP-competitive **CDK4/6 inhibitor** approved for HR+/HER2− breast cancer. Although docking places it inside the NLRP3 NACHT allosteric MCC950 pocket (`consensus = −9.517 kcal/mol`), **it fails translational repurposing as a direct NLRP3 inhibitor on three independent grounds:**

1. **Unacceptable oncology-grade safety profile:** Continuous dosing causes severe diarrhea (81–86% all-grade; 9–13% Grade 3), myelosuppression/neutropenia (46% all-grade; 21–32% Grade 3/4), interstitial lung disease (ILD)/pneumonitis (2.9–3.4%, including fatal cases), venous thromboembolism (VTE; RR 5.14 vs. endocrine therapy alone, fatal cases), hepatotoxicity/DILI (including fatal hepatocellular-cholestatic liver failure and hepatic atrophy), embryo-fetal malformations, and rat Leydig cell adenomas.
2. **Inverted target-selectivity and free-concentration window:** At standard 150–200 mg BID steady state, unbound parent `Cmax,u` (18.2–21.8 nM) already exceeds biochemical potencies at **CDK4, CDK6, CLK1, DYRK1A, PIM1, and GSK3α/β** by **1.4× to 30×**, yet achieves only **0.09–0.11×** of the docking-implied `Kd` (197 nM at 310 K; 106 nM at 298 K). Direct NLRP3 occupancy cannot be reached without saturating anti-proliferative and multi-kinase off-targets.
3. **Novelty & mechanistic direction-of-effect caveat:** Zero direct abemaciclib–NLRP3 binding or inhibition records exist in ChEMBL (`CHEMBL1741208`) or PubMed title/abstract searches. Critically, while short-term abemaciclib suppresses NF-κB-associated SASP (NASP) in aged mice via a **CDK4/6–RARα–NF-κB** pathway (`PMID:42469443`, *Nat Aging* 2026) and attenuates neuroinflammation via **DYRK1A** (`PMID:42226198`), a *J Med Chem* 2024 screen (`PMID:39162654`) showed that fellow CDK4/6 inhibitor **ribociclib activates** (rather than inhibits) the NLRP3 inflammasome to trigger IL-1β secretion.

---

## 2. Chemical Identity, Physicochemical Profile & Commercial Access

| Parameter | Verified Value | Source / Identifier |
| :--- | :--- | :--- |
| **INN / Brand** | Abemaciclib / Verzenio (US), Verzenios (EU) | FDA NDA approved Sept 28, 2017 |
| **CAS Registry No.** | `1231929-97-7` (free base) | PubChem / vendor catalogs |
| **PubChem / DrugBank** | `CID 46220502` / `DB12001` | PubChem / DrugBank |
| **ChEMBL IDs** | `CHEMBL3301610` (free base, Phase 4); `CHEMBL4290012` (mesylate salt) | ChEMBL API |
| **InChIKey** | `UZWDCWONPYILKI-UHFFFAOYSA-N` | PubChem / Sigma-Aldrich |
| **SMILES** | `CCN1CCN(Cc2ccc(Nc3ncc(F)c(-c4cc(F)c5nc(C)n(C(C)C)c5c4)n3)nc2)CC1` | Task / ChEMBL exact match |
| **Formula / MW** | `C27H32F2N8` / `506.60–506.61 g/mol` (free base) | ChEMBL / PubChem |
| **ALogP / TPSA** | `4.94` / `75.00 Å²` | ChEMBL |
| **HBD / HBA / RTB** | `1` / `8` / `7` (4 aromatic rings; 1 Ro5 violation: MW > 500) | ChEMBL |
| **QED / NP-likeness** | `0.38` (`0.3807`) / `−1.56` (synthetic cationic amphiphile) | ChEMBL / Task |
| **OTC / Generic Status** | **Rx-only oncology drug; NO AB-rated generic** | FDA Orange Book / litigation |
| **Patent Landscape** | Primary compound `US 7,855,211` (exp. Sept 2031); secondary method-of-use `US 12,806,192` (exp. Sept 2038; portfolio to 2039) | Public patent disclosures |
| **Pricing & Lab Vendors** | US WAC ~$16,330–$17,300+/mo (`$4,082.52` / 14-tab carton); research powder via Selleckchem, MedChemExpress, Sigma-Aldrich, Cayman | Eli Lilly disclosure / vendors |

*Structural note:* Abemaciclib is an N-ethylpiperazine-pyridyl-aminopyrimidine-benzimidazole kinase scaffold lacking any diarylsulfonylurea/sulfonamide core (`max_tanimoto = 0.1923` vs. known NLRP3 ligands), consistent with poor chemical-series similarity to clinically validated NLRP3 inhibitors (CRID3/MCC950 `CHEMBL3183703`, NT-0796 `CHEMBL5409389`, dapansutrile `CHEMBL3989943`).

---

## 3. Structural Docking & NLRP3 Novelty Audit

### 3.1 Docking Pose vs. Crystallographic MCC950 Pocket
- **Scores:** `consensus = −9.517 kcal/mol` (`conf1 = −9.364`, `conf2 = −9.670`); `17` contacts, only `2` polar contacts.
- **Implied binding affinity (`ΔG = RT ln Kd`):** `105.7 nM` at 298.15 K (`RT = 0.5924 kcal/mol`) and `196.7 nM` at 310.15 K (`RT = 0.6162 kcal/mol`). *(Note: unvalidated docking ΔG carries ≥1–2 kcal/mol error, i.e., 5–30× uncertainty in `Kd`, and no MD validation is available: `md_verdict = null`.)*
- **Pocket mapping:** Contact residues (`ALA227_A, ALA228_A, ARG578_A, ASP662_A, GLU629_A, GLY229_A, ILE411_A, LEU413_A, MET408_A, MET661_A`) span the canonical **MCC950/CRID3 NACHT inhibitory cleft** observed in PDB `7ALV` (human NACHT/ADP/NP3-146), `7PZC` (human decamer/CRID3), `7VTQ` (mouse dodecamer/MCC950), and `8ZEM` (NACHT/NP3-1): `ALA227–GLY229` sit on the **Walker A motif (`226-GAAGIGKT-233`)**, `ARG578` anchors the HD2 interface, and `MET408/ILE411/LEU413/GLU629/MET661/ASP662` line the adjacent hydrophobic/polar pocket rim.
- **Pharmacophore deficit:** Canonical MCC950-class inhibitors exploit acidic **sulfonylurea/urea–anion H-bonding** to both `ALA228` backbone NH and the cationic `ARG578`/`ARG351` clamp (`7ALV`, `7PZC`). Abemaciclib lacks an acidic warhead (only 1 HBD, basic ethylpiperazine pKa, lipophilic ALogP 4.94) and forms just `2` polar contacts across 17 total interactions — characteristic of **shape-driven promiscuous hydrophobic docking** of large, planar aromatic kinase inhibitors (MW 506.6) rather than bona fide electrostatic NLRP3 anchoring.

### 3.2 PubMed / EuropePMC / ChEMBL Novelty Check
- **Direct NLRP3 activity:** `0` bioactivity entries for `CHEMBL3301610` against `CHEMBL1741208` in ChEMBL (vs. 333 potent known NLRP3 ligands with `pChEMBL ≥ 7.0`). `0` PubMed/EuropePMC hits for `TITLE_ABS:abemaciclib AND TITLE_ABS:(NLRP3 OR inflammasome OR pyroptosis)`.
- **Opposite-direction class evidence (`PMID:39162654`, DOI `10.1021/acs.jmedchem.4c00516`, *J Med Chem* 2024):** High-throughput screening identified **CDK4/6 inhibitor ribociclib** as a **small-molecule NLRP3 inflammasome *activator*** when co-administered with a TLR4 agonist, triggering NLRP3- and caspase-dependent IL-1β release and T-cell adjuvanticity (liposomal formulation). Although abemaciclib was not the featured lead, this warns that CDK4/6i cellular effects can *promote* rather than suppress NLRP3-driven IL-1β signaling.
- **Indirect aging / anti-inflammatory literature (non-NLRP3 mechanisms):**
  - `PMID:42469443` (DOI `10.1038/s43587-026-01168-1`, *Nat Aging* 2026): Short-term abemaciclib acts as a **senomorphic**, suppressing established NF-κB-associated SASP (NASP) in senescent cells and aged mice by disrupting the **CDK4/6–RARα–NF-κB** protein interaction (phenocopied by CDK4/6 knockdown and RARα antagonist AGN194310). Effect is explicitly CDK4/6-dependent, not NLRP3-mediated.
  - `PMID:42226198` (DOI `10.1186/s13041-026-01318-x`, *Mol Brain* 2026): Abemaciclib reduces microglial activation and improves memory in PS19 human tau mice via **DYRK1A**, not NLRP3.
  - Preprint DOI `10.64898/2026.11.03.764001` (2026): Abemaciclib is uniquely a potent **β-arrestin-biased ACKR3 (CXCR7) agonist** (inactive: palbociclib, ribociclib, dalpiciclib, trilaciclib), adding another chemokine/immune-modulating confound.
- **Benchmark NLRP3 inhibitors (ChEMBL `CHEMBL1741208`):** `NT-0796` (`CHEMBL5409389`, `IC50 = 0.32–7.0 nM`, `CHEMBL5370650`); `CRID3/MCC950` (`CHEMBL3183703`, `IC50 = 5.0–8.1 nM`, `CHEMBL4184214`/`4321841`/`4602705`); `dapansutrile` (`CHEMBL3989943`, `IC50 = 1,000 nM`, `CHEMBL5532640`); `CY-09` (`CHEMBL488823`, `IC50 = 2,400 nM`, `CHEMBL4627283`). Recent NLRP3 direct-inhibitor review: `PMID:42515785` (2026).

---

## 4. Human Oral Pharmacokinetics & Free-Concentration Math

Data sourced from the FDA Verzenio Prescribing Information (Section 12.3), EMA EPAR, and human CNS study `NCT02308020` (`PMID:32694159`):

| PK Parameter | Verified Clinical Value | Notes / Source |
| :--- | :--- | :--- |
| **Approved Oral Doses** | `150 mg BID` (+ endocrine) / `200 mg BID` (monotherapy) | Steady state reached in ~5 days (accum. 3.2–5.8×) |
| **Absolute Bioavailability (`%F`)** | `~45%` (CV 19%) after single 200 mg oral dose | High-fat meal: +9% AUC, +26% `Cmax` (not significant) |
| **`Tmax` (median)** | `8.0 h` (range 4.1–24.0 h) | Slow oral absorption |
| **Steady-State `Cmax` (parent)** | `249 ng/mL` (`150 mg BID`); `298 ng/mL` (`200 mg BID`) | **`491.5 nM`** / **`588.2 nM`** total (MW 506.60) |
| **Steady-State `AUC24` (parent)** | `4,280 ng·h/mL` (`150 mg`); `5,520 ng·h/mL` (`200 mg`) | `Cavg,ss` = `352.0 nM` / `454.0 nM` total |
| **Plasma Protein Binding / `fu`** | Parent `96.3%` bound (**`fu = 0.037`**) | M2: `93.4%` (`fu 0.066`); M18: `96.8%` (`0.032`); M20: `97.8%` (`0.022`) |
| **Unbound Parent `Cmax,u` / `Cavg,u`** | `150 mg BID`: **`18.2 nM`** / `13.0 nM` · `200 mg BID`: **`21.8 nM`** / `16.8 nM` | Calculated: `Cmax × 0.037` |
| **Active Metabolites (CYP3A4)** | M2 (~25% AUC), M20 (~26%), M18 (~13%); equipotent CDK4/6i | Est. upper-bound sum unbound active `Cmax,u`: ~`54–65 nM` (approx. ~2.98× parent assuming parent ≈36% of active AUC; M1 inactive) |
| **Clearance / `t1/2` / Excretion** | `CL = 26.0 L/h`; `t1/2 = 18.3 h` (CV 72%; up to 55 h in severe hepatic impairment) | `81%` feces (metabolites), `3%` urine; gut/liver CYP3A4 first-pass |
| **CNS / BBB Penetration** | Human CSF `Kp,uu ≈ 0.43–0.9` (brain metastases: `1.17–5.6`); CSF `Css ~4.4 to >100 nM` | P-gp/BCRP substrate (rodent `Kp,uu`: 0.03 mouse, 0.11 rat); `NCT02308020`, `PMID:32694159` |

### 4.1 Polypharmacology vs. Free Plasma Concentration (`Cmax,u` at 150 mg BID = `18.2 nM`)

| Target (`ChEMBL ID`) | Potency Metric | Best Verified Value | `Cmax,u (18.2 nM) / Potency` | Translational Implication |
| :--- | :--- | :--- | :--- | :--- |
| **CDK4/cyclin D1** (`CHEMBL1907601`) | `Ki` / `IC50` | `0.6 nM` / `1.07–2.0 nM` | **30.3×** (vs. `Ki`) | Full saturation → G1 arrest / myelosuppression |
| **CLK1** (`CHEMBL4224`) | `Kd` | `0.851 nM` (`7.0 nM` panel) | **21.4×** | Splicing perturbation |
| **CDK6/cyclin D1** (`CHEMBL2111455`) | `Ki` / `IC50` | `2.4 nM` / `1.26–10 nM` | **7.6×** (vs. `Ki`) | Hematopoietic / marrow toxicity |
| **DYRK1A** (`CHEMBL2292`) | `Kd` / `IC50` | `3.35 nM` / `16.3–32.9 nM` | **5.4×** (vs. `Kd`) | CNS/neuroinflammatory confound (`PMID:42226198`) |
| **PIM1** (`CHEMBL2147`) | `Kd` / `IC50` | `7.0 nM` / `50 nM` | **2.6×** (vs. `Kd`) | Survival/signaling off-target |
| **GSK3β / GSK3α** (`CHEMBL262`/`2850`) | `Kd` | `7.67–13.0 nM` / `13.0 nM` | **1.4–2.4×** | Likely contributes to intestinal/diarrhea toxicity |
| **CDK9/cyclin T1** (`CHEMBL2111389`) | `IC50` / `Ki` | `34.6–57.0 nM` | **0.53×** | Transcriptional stress / GI & marrow risk |
| **CDK2/cyclin A2** (`CHEMBL3038469`) | `IC50` | `46.0–47.6 nM` | **0.39×** | Broad cell-cycle liability |
| **Predicted NLRP3** (`CHEMBL1741208`) | Docking `Kd` | `106 nM` (298 K) / **`197 nM`** (310 K) | **0.09–0.11×** *(0.28–0.33× sum active)* | **Zero selectivity window; sub-`Kd` even at MTD** |
| **hERG / KCNH2** (`CHEMBL240`) | `IC50` / max tested | `10,900 nM` (FDA >`1,650 nM`) | Margin **91–599×** (`IC50 / Cmax,u`) | Clean hERG margin vs. ribociclib |

*(Additional high-potency off-targets in ChEMBL: `CLK4` `Kd = 13 nM`, `CaMKIIγ` `18 nM`, `CaMKIIδ` `19 nM`, `CK2α'` `19 nM`, `CDK16` `50 nM`, `ICK` `53 nM`, `CDK1/cyclin D3` `IC50 = 56 nM`.)*

---

## 5. Clinical Safety, DDI & Toxicology Matrix

*Regulatory note:* Verzenio carries **no FDA Boxed Warning**, but has **6 major Warnings & Precautions** with fatal outcomes documented for ILD/pneumonitis, VTE, and post-marketing DILI.

| Domain | Verified Risk & Quantitative Incidence | Regulatory / Literature Source |
| :--- | :--- | :--- |
| **GI Toxicity (Diarrhea)** | `81%` all-grade, `9%` Grade 3 (MONARCH 3); `86%` all-grade, `13%` Grade 3 (MONARCH 2); up to `90%` monotherapy. Requires immediate loperamide & hydration. | FDA Verzenio Label |
| **Myelosuppression** | Neutropenia `46%` all-grade (MONARCH 2); Grade 3/4 lab-defined decreased neutrophils `~21–22%` (MONARCH 3) to `27–32%` (MONARCH 2). Biweekly CBC monitoring required. | FDA Verzenio Label |
| **ILD / Pneumonitis** | `2.9–3.4%` all-grade (`0.6–0.9%` Grade 3/4); **fatal cases** in clinical trials and post-marketing. Permanent discontinuation for Grade 3/4. | FDA Label / EMA EPAR |
| **Venous Thromboembolism** | `2–6%` across trials (~2.5% Grade ≥3); **fatal events reported**. Meta-analysis: **RR 5.14** (95% CI 3.09–8.54), highest among CDK4/6i. | FDA Label; `PMID:41422771` |
| **Hepatotoxicity / DILI** | Any-grade ALT/AST ↑ `14–15%`; Grade ≥3 ALT `2–6%`, AST `2–4%` (onset 57–87 d). **Fatal liver failure** (`PMID:42833841`), **hepatic atrophy** (`PMID:41776835`), **DI-ALH** (`PMID:42067190`); `29%` (15/52) cohort DILI with AI. | FDA Label; `PMID:42833841`, `41776835`, `42067190` |
| **hERG / Cardiac / QTc** | hERG `IC50 = 10.9 µM` (`AC50 = 6.0 µM`, `CHEMBL240`; FDA max `1.65 µM` = 33.7% inh.). No clinically significant QTcF prolongation per EMA/FDA; *caveat*: sparse supraventricular arrhythmia signal (RR 3.87, 95% CI 1.19–12.53). | ChEMBL; EMA EPAR; `PMID:41422771` |
| **Embryo-Fetal Toxicity** | Rat cardiovascular & skeletal malformations at ≥4 mg/kg/day (≤ human AUC). Mandatory contraception. | FDA Label |
| **Carcinogenicity** | 2-yr rat study: **benign testicular interstitial cell adenomas** at ~1.5× clinical AUC (hyperplasia ~0.1×). Negative in mice & female rats. | EMA EPAR / FDA Label |
| **CYP3A4 / Renal DDI** | Strong CYP3A4 inhibitor (ketoconazole): **up to 16× AUC increase**; strong inducer (rifampin): loss of efficacy (`PMID:43207541`). Inhibits **OCT2/MATE1/MATE2-K** (pseudo-creatinine ↑; metformin AUC +37%). | FDA Label; `PMID:43207541` |
| **Active Clinical Trials** | Sampled trials (`NCT05774899`, `NCT04802759`, `NCT06188520`, `NCT04040205`, `NCT07340541`, `NCT03130439` terminated) are all **oncology** — zero aging/inflammatory trials. | ClinicalTrials.gov |

---

## 6. Final Audit Conclusion & Next Steps

**Verdict: `REJECTED_CLINICAL_SAFETY`** (Regimen fit: rejected for chronic daily or anti-NLRP3 repurposing).

- **Do NOT advance** abemaciclib to NLRP3 wet-lab repurposing screens for chronic anti-inflammaging use: severe dose-limiting GI/marrow/pulmonary/hepatic/thrombotic toxicity, patent-locked specialty oncology cost (~$17k/mo), zero direct NLRP3 bioactivity, negative electrostatic fit to the MCC950 pocket (`ALA228`/`ARG578`), and catastrophic CDK4/6 + multi-kinase saturation at any predicted NLRP3-engaging dose preclude a translational therapeutic index.
- **Note for geroscience team (separate non-NLRP3 track):** The *Nature Aging* 2026 finding (`PMID:42469443`) supports exploring **short-term intermittent senomorphic** modulation of the **CDK4/6–RARα–NF-κB** axis via *safer, non-cytotoxic RARα antagonists* (e.g., AGN194310 analogs) or non-myelosuppressive selective modulators — **not** chronic systemic abemaciclib.
- **Recommended NLRP3 repurposing direction:** Prioritize scaffolds retaining acidic sulfonylurea/urea/β-sulfonyl-nitrile engagement of `ALA228`/`ARG578` with clean chronic safety margins, or dedicated clinical NLRP3 inhibitors (e.g., dapansutrile, NT-0796 class).