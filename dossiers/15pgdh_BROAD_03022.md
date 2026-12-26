# Tier 1 Primary Audit Dossier: Nilotinib (`BROAD_03022`) vs. 15-PGDH (`CHEMBL1293255`)

**Overall Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen & Safety Classification:** **`REJECTED_CLINICAL_SAFETY`** *(disqualified for both `CHRONIC_DAILY_CANDIDATE` and `INTERMITTENT_PULSE_ONLY` geroscience use)*  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH`, gene `HPGD`, UniProt `P15428`, 266 aa, `CHEMBL1293255`, PDB: `2GDZ`, 1.65 Å)  
**Candidate:** Nilotinib (AMN107; `CHEMBL255863`; CAS `641571-10-0` free base / `923288-95-3` HCl; InChIKey `HHZIURLSWUIHRB-UHFFFAOYSA-N`; Phase 4 Launched oncology TKI)  
**SMILES:** `Cc1cn(-c2cc(NC(=O)c3ccc(C)c(Nc4nccc(-c5cccnc5)n4)c3)cc(C(F)(F)F)c2)cn1`

---

## Executive Summary

Nilotinib is a second-generation BCR-ABL1 tyrosine kinase inhibitor (TKI) approved strictly for Philadelphia chromosome-positive chronic myeloid leukemia (`Ph+ CML`). Although docking produced a strong raw score against 15-PGDH (`consensus_kcal = -10.037 kcal/mol`, `conf1 = -9.925`, `conf2 = -10.148`; implied theoretical $K_d \approx 43.9\text{ nM}$ at 298.15 K / $84.6\text{ nM}$ at 310.15 K), **nilotinib is an unequivocal clinical-safety reject for aging/geroscience repurposing**:

1. **Unacceptable Cardiac & Vascular Toxicity:** Carries an **FDA Boxed Warning for QT prolongation and sudden deaths** (0.3% incidence across 5,661 CML patients; FDA label §5.3), inhibits hERG ($I_{Kr}$) at **125.89 nM** in manual patch-clamp (`CHEMBL3430341`; `PMID: 25087753`), leaving only a **1.5–2.2× unbound safety margin** at standard fasted oncology dosing (**0.70×** if taken with a high-fat meal), and drives **16.5%–23.5% cumulative 10-year cardiovascular/arterial occlusive events** vs. 3.6% for imatinib in ENESTnd (`PMID: 33414482`).
2. **Zero Validated 15-PGDH Activity & High Artifact Risk:** No experimental biochemical or cellular inhibition of 15-PGDH (`CHEMBL1293255`) exists in ChEMBL, PubMed, or EuropePMC. The ligand is large, rigid, and highly lipophilic (`MW = 529.53`, `aLogP = 6.36`, 5 aromatic rings, 2 Lipinski Ro5 violations, `QED = 0.2659`), consistent with scoring bias inside the hydrophobic lipid tunnel of 15-PGDH (`PMID: 34641449`, `PMID: 42654074`).
3. **Complete Loss of Selectivity / Therapeutic Window:** Even if putative ~44–85 nM 15-PGDH affinity were confirmed, clinical free exposures (`Cmax,u = 58–85 nM` fasted) saturate off-target kinases (**DDR1, ABL1, DDR2, ZAK/MAP3K20, PDGFRB, KIT, ILK, ABL2, MAPK11**) at **1.6×–78×** their $K_d$/$\text{IC}_{50}$ values and concurrently threaten hERG blockade, myelosuppression, hepatotoxicity, and pancreatitis.

---

## 1. Structural Docking, Target Biology & Literature Novelty

### 1.1 Gerozyme Rationale & Novelty Verification
15-PGDH (`P15428`) is the rate-limiting NAD(+)-dependent short-chain dehydrogenase/reductase (SDR) that catabolizes $\text{PGE}_2$ and $\text{PGD}_2$. Its expression rises with age in skeletal muscle and other tissues, depleting pro-regenerative $\text{PGE}_2$; pharmacological inhibition (prototype **SW033291**, $K_i \approx 0.1\text{ nM}$, `PMID: 26068857`, `DOI: 10.1126/science.aaa2340`) restores aged muscle mass, mitochondrial function, and strength (`PMID: 33303683`, `DOI: 10.1126/science.abc8059`). Reference inhibitors in ChEMBL against `CHEMBL1293255` reach low-nanomolar potency (e.g., `CHEMBL4070824` $\text{IC}_{50} = 1.4\text{ nM}$, `CHEMBL4091103` $\text{IC}_{50} = 1.5\text{ nM}$, `CHEMBL4087830` $\text{IC}_{50} = 2.1\text{ nM}$).

| Novelty Check | Query / Source | Findings |
| :--- | :--- | :--- |
| Direct 15-PGDH binding/inhibition | ChEMBL `CHEMBL255863` × `CHEMBL1293255` | **0 records** (untested / no reported activity) |
| PubMed / EuropePMC direct hit | `nilotinib` AND (`15-PGDH` OR `HPGD`) | **0 direct inhibition papers** (pre-fetched PubMed = 0; EuropePMC hits are incidental co-mentions in unrelated oncology reviews/abstracts) |
| Skeletal muscle / regeneration | EuropePMC (`PMID: 26053624`) | Lemos et al. (*Nat Med* 2015, `DOI: 10.1038/nm.3869`) showed nilotinib reduces muscle fibrosis in chronic injury (*mdx* mice) by inducing TNF-mediated apoptosis of **fibro/adipogenic progenitors (FAPs)** — a kinase/TGF-β-axis effect, **not** 15-PGDH inhibition. |
| Similarity to known 15-PGDH ligands | Pipeline fingerprint metric | `max_tanimoto = 0.2421` (chemically distinct scaffold; low novelty value given kinase liabilities) |
| Clinical neurodegeneration / aging | `PMID: 33315105` (NILO-PD, *JAMA Neurol* 2021) | Phase 2a PD trial failed efficacy/biomarker endpoints; minimal CNS penetration. Additional trial sample: `NCT03764215` (Huntington's, Phase 1, UNKNOWN). |

### 1.2 Docking Pose & Physicochemical Critique (`PDB: 2GDZ`)
Reported contacts (**14 total, 3 polar**) span `SER138_A, LEU139_A, ALA140_A, PRO144_A, GLN147_A, PRO183_A, GLY184_A, PHE185_A, MET213_A, NAD301_A`. Structurally, `SER138` sits in the catalytic SDR triad/tetrad region, `GLY184`/`PHE185` form the flexible lid-hinge gatekeeper flanking the hydrophobic substrate channel, and `NAD301` is the catalytic cofactor. However, nilotinib carries severe physicochemical red flags for an SDR enzyme repurposing hit (`CHEMBL255863`):
- **MW:** `529.53 Da` (>500, Ro5 violation #1) | **aLogP:** `6.36` (>5, Ro5 violation #2)
- **TPSA:** `97.62 Å²` | **HBD / HBA:** `2 / 7` | **Rotatable bonds:** `6` | **Aromatic rings:** `5` | **QED:** `0.2659`

Extended flat heteroaromatic kinase scaffolds routinely yield artificially favorable empirical docking scores (~`-10 kcal/mol`) via nonspecific hydrophobic packing and π-stacking along the lipophilic prostaglandin channel and cofactor nicotinamide ring. Crucially, no MD validation exists (`md_verdict = null`, `md_rmsd_mean_A = null`, `md_interaction_kcal = null`).

---

## 2. ChEMBL Pharmacology & Off-Target Kinase Polypharmacology

At therapeutic free plasma concentrations (`Cmax,u = 58.2–85.4 nM` fasted), nilotinib potently engages a wide spectrum of tyrosine kinases, a serine/threonine kinase (ZAK/p38β), and mammalian carbonic anhydrases — far tighter than its hypothetical 15-PGDH affinity:

| Target (`ChEMBL ID`) | Readout | Value (nM) | pChEMBL | Assay / Doc / Source | Ratio `Cmax,u / Potency` (300–400 mg BID fasted) |
| :--- | :--- | :---: | :---: | :--- | :---: |
| **BCR/ABL fusion** (`CHEMBL2096618`) | $\text{IC}_{50}$ | **0.33** | 9.48 | `CHEMBL2378944` | 176–259× |
| **ABL1** (`CHEMBL1862`) | $\text{IC}_{50}$ / $K_d$ | **0.87 / 3.6** | 9.06 / 8.44 | `CHEMBL5680953` / `CHEMBL2319227` | **16–24×** (vs. $K_d$) |
| **DDR1** (`CHEMBL5319`) | $K_d$ / $\text{IC}_{50}$ | **1.1 / 3.7** | 8.96 / 8.43 | `CHEMBL1908547` (`PMID: 22037378`) / `CHEMBL1251491` | **53–78×** (vs. $K_d$) |
| **DDR2** (`CHEMBL5122`) | $\text{IC}_{50}$ / $K_d$ | **2.0 / 6.0** | 8.70 / 8.22 | `CHEMBL3265735` / `CHEMBL3265739` | 9.7–14× (vs. $K_d$) |
| **CA2** (`CHEMBL205`) | $K_i$ | **4.1** | 8.39 | `CHEMBL1053952` (`PMID: 19527930`) | 14–21× |
| **MAP3K20 (ZAK)** (`CHEMBL3886`) | $K_d$ | **11.0** | 7.96 | `CHEMBL1908452` (`PMID: 22037378`) | 5.3–7.8× |
| **PDGFRβ** (`CHEMBL1913`) | $K_d$ / $\text{IC}_{50}$ | **16.0 / 25.0** | 7.80 / 7.60 | `CHEMBL2319221` / `CHEMBL4628024` | **3.6–5.3×** (vs. $K_d$) |
| **c-KIT** (`CHEMBL1936`) | $\text{IC}_{50}$ / $K_d$ | **14.7 / 17.0** | 7.83 / 7.77 | `CHEMBL2319493` / `CHEMBL2319223` | **3.4–5.0×** (vs. $K_d$) |
| **ILK** (`CHEMBL5247`) | $K_d$ | **20.0** | 7.70 | `CHEMBL3991737` | 2.9–4.3× |
| **ABL2** (`CHEMBL4014`) | $K_d$ | **26.0** | 7.58 | `CHEMBL1908690` (`PMID: 22037378`) | 2.2–3.3× |
| **CA1** (`CHEMBL261`) | $K_i$ | **29.3** | 7.53 | `CHEMBL1053951` (`PMID: 19527930`) | 2.0–2.9× |
| **MAPK11 (p38β)** (`CHEMBL3961`) | $K_d$ | **36.0** | 7.44 | `CHEMBL1908587` (`PMID: 22037378`) | 1.6–2.4× |
| **CSF1R** (`CHEMBL1841`) | $K_d$ | **1,600** | 5.80 | `CHEMBL1908390` (`PMID: 22037378`) | 0.04–0.05× |
| **hERG ($I_{Kr}$, manual)** (`CHEMBL240`) | $\text{IC}_{50}$ | **125.89** | 6.90 | `CHEMBL3430341` (`PMID: 25087753`) | **0.46–0.68×** *(margin 1.5–2.2×)* |
| **hERG (fluor. tracer)** (`CHEMBL240`) | $\text{IC}_{50}$ | **450.0** | 6.35 | `CHEMBL4605649` (`PMID: 32292555`) | 0.13–0.19× |
| **hERG (IonWorks Quattro)** | $\text{IC}_{50}$ | 63,096 | 4.20 | `CHEMBL3430710` *(automated assay artifact)* | High-logP compound loss/adsorption likely |
| **CYP3A4** (`CHEMBL340`) | $\text{IC}_{50}$ | **580.0** | 6.24 | ChEMBL recombinant microsome assay | DDI clinically confirmed (midazolam 2.6× AUC) |
| **15-PGDH (docking only)** | Est. $K_d$ | 43.9 / 84.6 | — | −10.037 kcal/mol (298 / 310 K); **unvalidated** | 0.69–1.94× *(no selectivity window)* |

*(Potent cell-line cytotoxicity in `EOL1` = 0.14 nM, `K562` = 1.8 nM, `KU812` = 1.8 nM, `BaF3` = 2.1 nM, `EM-2` = 4.1 nM, `LAMA-84` = 4.9 nM, `MEG-01` = 8.3 nM further underscores hematopoietic potency.)*

---

## 3. Human Oral PK, Delivery & Free-Concentration Math

From FDA Prescribing Information for **Tasigna** (`NDA022068`, label eff. `20261203`), **Danziten** (`NDA219293`, eff. `20250728`), and **NILO-PD** (`PMID: 33315105`):

- **Bioavailability & Solubility:** Absolute oral `%F` is **not determined**; relative bioavailability of Tasigna capsules is **~50%** vs. an acidic oral solution (`pH 1.2–1.3`), with strong **pH-dependent solubility** (esomeprazole 40 mg QD decreases AUC by **34%**; total gastrectomy lowers median trough `Cmin` by **53%**). `Tmax` is **~3 h** (Tasigna) / **2.7 h** (Danziten 190 mg).
- **Extreme Food Effect (Tasigna):** A high-fat meal (800–1,000 kcal, 50% fat) increases AUC by **82%** and `Cmax` by **112%**, mandating strict fasting (≥2 h before, ≥1 h after dose). Re-engineered salt/tablet products (**Danziten** nilotinib tartrate, 142 mg/190 mg BID; **Cavhanza** ODT `NDA217379`, 120 mg/160 mg BID) eliminate food restrictions but retain identical systemic exposure, protein binding, and Boxed Warnings.
- **Distribution, Binding & Clearance:** Serum protein binding = **~98%** ($f_u = 0.02$); blood-to-serum ratio = **0.68**. Steady state reached by **Day 8** (~3.8× accumulation on BID dosing). Apparent clearance `CL/F ≈ 29 L/h` (CV 61%), apparent elimination **$t_{1/2} \approx 17\text{ h}$** (CV 69%).
- **Metabolism & Excretion:** Oxidized mainly by **CYP3A4** (minor **CYP2C8**); parent drug is the main circulating species with no major active metabolites. Eliminated **93% in feces** over 7 days (**69% as unchanged parent**). Hepatic impairment (Child-Pugh A/B/C) raises AUC **1.4× / 1.4× / 1.6×**. Substrate of **P-gp**; minimal renal clearance (renal impairment effect unknown). Note: direct parent glucuronidation is minor, whereas nilotinib is a potent *inhibitor* of **UGT1A1** (`PMID: 24066723`).
- **BBB / CNS Penetration:** Extremely poor in humans. In NILO-PD (`PMID: 33315105`), mean CSF/serum ratio was **0.0020 ± 0.0007** (150 mg QD) and **0.0029 ± 0.0013** (300 mg QD), giving CSF total levels of only **1.72–3.19 nM**.

### Unbound Exposure Math ($\text{MW} = 529.53\text{ g/mol}$, $f_u = 0.02$)

$$C_{\max,\text{total}}\,(\mu\text{M}) = \frac{C_{\max}\,(\text{ng/mL})}{529.53}, \qquad C_{\max,u} = 0.02 \times C_{\max,\text{total}}$$

| Regimen & Condition | $C_{\max,\text{total}}$ (ng/mL) | $C_{\max,\text{total}}$ (µM) | $C_{\max,u}$ (nM) | Ratio vs. Dock $K_d$ (43.9 nM, 298 K) | hERG Margin ($\text{IC}_{50\text{,man}} / C_{\max,u}$)* |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Tasigna 300 mg BID (ss, fasted; FDA) | 1,540 | 2.91 | **58.2** | 1.32× | **2.16×** *(FAIL ≥30×)* |
| Tasigna 400 mg BID (ss, fasted; FDA) | 2,260 | 4.27 | **85.4** | 1.94× | **1.47×** *(FAIL ≥30×)* |
| Tasigna 400 mg BID (+112% high-fat est.) | 4,791 | 9.05 | **181.0** | 4.12× | **0.70×** *(exceeds IC50!)* |
| Danziten 142 mg BID (pred. ss; FDA) | 2,071 | 3.91 | **78.2** | 1.78× | **1.61×** *(FAIL ≥30×)* |
| Danziten 190 mg BID (pred. ss; FDA) | 2,229 | 4.21 | **84.2** | 1.92× | **1.50×** *(FAIL ≥30×)* |
| NILO-PD 150 mg QD (serum, 2 h) | 465 | 0.88 | **17.6** | 0.40× | **7.17×** *(FAIL ≥30×)* |
| NILO-PD 300 mg QD (serum, 2 h) | 569 | 1.07 | **21.5** | 0.49× | **5.86×** *(FAIL ≥30×)* |
| NILO-PD 150 mg / 300 mg QD (CSF total) | 0.91 / 1.69 | 0.0017 / 0.0032 | 1.7 / 3.2 *(total CSF)* | 0.04–0.07× | N/A (poor CNS entry) |

*\*Manual patch-clamp hERG $\text{IC}_{50} = 125.89\text{ nM}$ (`CHEMBL3430341`). Even using the 450 nM fluorescent assay yields margins of only 5.3–7.7× at Tasigna 300–400 mg BID (still far below ≥30×).*

---

## 4. Clinical Safety, DDI & Toxicology Profile

| Safety Domain | Quantitative Evidence / Regulatory Finding | Severity / Impact |
| :--- | :--- | :--- |
| **FDA Boxed Warning** | **QT prolongation & sudden deaths** on Tasigna, Danziten, & Cavhanza labels; contraindicated in hypokalemia, hypomagnesemia, or long QT syndrome; ECG required at baseline, Day 7, & periodically. | **CRITICAL / FATAL** |
| **QTc / Sudden Death** | Max mean placebo-adjusted ΔQTcF = **+10.4 ms** (90% CI 2.85–18.0) at 400 mg BID fasted; **+18.0 ms** (9.65–25.8) after single 800 mg high-fat dose (FDA §12.2). Sudden death in **0.3%** of 5,661 CML patients (§5.3). | **Disqualifying** |
| **Arterial Occlusive / CV Events** | **ENESTnd 10-yr (`PMID: 33414482`):** **16.5%** (300 mg BID) & **23.5%** (400 mg BID) vs. **3.6%** (imatinib). FDA §5.4 (60-mo median): CV/arterial events **9% / 15%** vs. 3.2% (IHD **5%/9%**, PAOD **3.6%/2.9%**, stroke **1.4%/3.2%**). | **Disqualifying** |
| **Myelosuppression** | Grade 3/4 thrombocytopenia, neutropenia, anemia; CBC mandatory q2 wk × 2 mo then monthly (FDA §5.1). | **High** |
| **Hepatotoxicity / UGT1A1** | AST/ALT/ALP/bilirubin elevations; higher Grade 3–4 rate in pediatrics (§5.6). Potent **UGT1A1 inhibitor** (`PMID: 24066723`) causing indirect hyperbilirubinemia, amplified in *UGT1A1\*28*/Gilbert's carriers. | **High** |
| **Pancreatitis / Lipase** | Serum lipase elevations & acute pancreatitis risk; monthly monitoring required (§5.5). | **Moderate–High** |
| **Electrolytes / Bleeding / Fluid** | Hypophosphatemia, hypo-/hyperkalemia, hypocalcemia, hyponatremia (§5.7); hemorrhage (§5.9); fluid retention (§5.13). | **Moderate–High** |
| **Embryo-Fetal & Fertility** | Embryo-fetal lethality & variations in rats/rabbits; pregnancy test + contraception for 14 days post-dose (§8.1, §8.3); no breastfeeding (§8.2). | **High** |
| **Carcinogenicity / Genotoxicity** | Negative in Ames, human lymphocyte aberration, comet, & rat micronucleus assays; negative 2-yr rat study (≤2–3× human AUC). **Positive** 26-wk Tg.rasH2 mouse study at 300 mg/kg/d (skin papillomas/carcinomas; NOAEL 100 mg/kg/d; §13.1). | **Moderate** |
| **CYP / Transporter DDIs** | Clinical **CYP3A4 victim**: ketoconazole ↑AUC **3×**, grapefruit juice ↑**1.3×**, rifampicin ↓**80%**. Clinical **CYP3A4 inhibitor**: midazolam ↑AUC **2.6×**. Single-dose warfarin unchanged; *in vitro* inhibitor of CYP2C8, CYP2D6, UGT1A1, P-gp; inducer of CYP2B6/2C8 (§12.3). | **High** |

**Why Intermittent Pulsing Cannot Rescue Safety:** With $t_{1/2} \approx 17\text{ h}$, any pulse achieving hypothetically relevant target occupancy (`Cmax,u ≥ 44–85 nM`) immediately collapses the hERG safety margin to **1.5–2.9×**, drives prolonged QTc risk (especially if fed or combined with CYP3A4 inhibitors/electrolyte shifts), and exposes vascular endothelium and marrow progenitors to potent DDR1/ABL1/KIT/PDGFRβ inhibition.

---

## 5. Commercial, Generic & Lab Access

| Attribute | Verified Status |
| :--- | :--- |
| **CAS Numbers** | `641571-10-0` (nilotinib free base); `923288-95-3` (nilotinib hydrochloride) |
| **Regulatory / OTC Status** | **Prescription-only (Rx) oncology agent — NOT OTC** |
| **US Branded & Novel Forms** | Tasigna (`NDA022068`, Novartis), Danziten (`NDA219293`, Azurity, approved Nov 2024), Cavhanza ODT (`NDA217379`, Cycle Pharma, approved May 29, 2026); `NDA218922` (Cipla D-tartrate, discontinued) |
| **Generic Availability** | Generic nilotinib HCl capsules approved/available in US (`ANDA203640` Apotex launched May 2025; also `ANDA209651` Hetero, `ANDA218350` Dr. Reddy's, `ANDA218532` Torrent, `ANDA218544` MSN). Danziten & Cavhanza remain brand-only. |
| **Research Chemical Vendors** | Widely available (e.g., Sigma-Aldrich `SML3799`, Cayman Chemical `10010422`, Selleckchem `S1033`) strictly as lab/control reagent. |

---

## 6. Key Verified Citations & Identifiers

- `PMID: 33303683` (`10.1126/science.abc8059`) — Palla et al., *Science* 2021 (15-PGDH rejuvenation of aged muscle)
- `PMID: 26068857` (`10.1126/science.aaa2340`) — Zhang et al., *Science* 2015 (SW033291 discovery & tissue regeneration)
- `PMID: 33414482` (`10.1038/s41375-020-01111-2`) — Kantarjian et al., *Leukemia* 2021 (ENESTnd 10-yr CV outcomes)
- `PMID: 33315105` (`10.1001/jamaneurol.2020.4725`) — Simuni et al., *JAMA Neurol* 2021 (NILO-PD trial, CSF/serum PK)
- `PMID: 26053624` (`10.1038/nm.3869`) — Lemos et al., *Nat Med* 2015 (nilotinib FAPs apoptosis in chronic muscle injury)
- `PMID: 25087753` (`10.1016/j.vascn.2014.07.002`) — hERG manual patch-clamp (`CHEMBL3430341`, 125.89 nM)
- `PMID: 32292555` (`10.1021/acsmedchemlett.9b00612`) — hERG fluorescent assay (`CHEMBL4605649`, 450 nM)
- `PMID: 22037378` (`10.1038/nbt.1990`) — Kinase selectivity panel (`CHEMBL1908390`)
- `PMID: 19527930` (`10.1016/j.bmcl.2009.06.002`) — Carbonic anhydrase CA1/CA2 inhibition (`CHEMBL1152378`)
- `PMID: 24066723` (`10.3109/00498254.2013.840750`) — Nilotinib human UGT inhibition selectivity
- `PMID: 34641449` (`10.3390/molecules26195903`) & `PMID: 42654074` (`10.3390/pharmaceutics18080957`) — 15-PGDH structural/VS context
- FDA Drugs@FDA: `NDA022068`, `NDA219293`, `NDA217379`; ClinicalTrials.gov: `NCT01744665`, `NCT07138352`, `NCT01274351`, `NCT03228303`, `NCT00769327`, `NCT03764215`.
- Target/Mol IDs: UniProt `P15428`, PDB `2GDZ`, ChEMBL `CHEMBL1293255` (15-PGDH), `CHEMBL255863` (nilotinib).

**Recommendation:** Terminate `15pgdh_BROAD_03022` immediately; do not advance to MD or wet-lab testing. Prioritize non-cytotoxic, non-kinase, hERG-clean scaffolds with low MW/logP targeting `P15428` (`CHEMBL1293255`).