<!-- task_key=deep_red_team:15pgdh_BROAD_01797:r2 | type=deep_red_team | verdict=PATENT_BLOCK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: Filgotinib (`BROAD_01797`) vs 15-PGDH (`CHEMBL1293255`)

**Verdict:** `PATENT_BLOCK` *(dual-layer FTO blockade + severe translational/geriatric `DOWNGRADE_RISK`)*
**Target:** Human 15-Hydroxyprostaglandin dehydrogenase [NAD+] (`15-PGDH` / `HPGD`; UniProt `P15428`, `CHEMBL1293255`)
**Candidate:** Filgotinib (`GLPG0634` / `GS-6034`, Jyseleca®; free base `CHEMBL3301607`, maleate `CHEMBL4298167`; InChIKey `RIJLVEAXPNLDTC-UHFFFAOYSA-N`)
**Docking / MD Inputs:** Consensus `-9.898 kcal/mol`; `STABLE_BINDER`, MD RMSD `1.305 Å`, interaction energy `-34.97 kcal/mol`; max Tanimoto `0.2169`; QED `0.6714`

---

## Executive Summary & Metadata Audit

Direct repurposing of **filgotinib** as a 15-PGDH inhibitor for sarcopenia/aging faces **both an active dual-layer patent/FTO block and prohibitive pharmacological liabilities**:

1. **Dual-layer FTO block (no direct filgotinib–15-PGDH claim, but commercial path blocked):** Filgotinib remains protected by granted composition-of-matter (CoM) patents (`US8853240B2` to **2029-11-08**; `EP2445911B1` to **2030-06-25**, extended by **EU SPC to 2035-06-25**; Alfasigma/Galapagos), secondary salt/formulation filings toward ~2035, **and** third-party 15-PGDH aging/muscle-regeneration method-of-use (MoU) patents (`EP3423067B1`, `WO2020252146A1`, `WO2021252936A1`, `US20240100027A1`). Novelty of the filgotinib–15-PGDH pairing itself appears intact (`0` mechanistic EuropePMC hits; only `2` broad enzyme-guide listings, `PMID:26650445`, `PMID:29055034`).
2. **Zero target validation & structural red flags:** Across **993 ChEMBL activities (418 unique targets)** for `CHEMBL3301607` and **32 analogs ≥0.70 Tanimoto**, **zero** 15-PGDH (`CHEMBL1293255`) bioactivities exist. All 8 kinobeads-profiled dehydrogenases/reductases (`CHEMBL3991601`) show `Kd > 30,000 nM`. Docked `9PFM` contacts (`GLN147_A, GLN148_A, GLY184_A, ILE190_A, LEU139_A, LEU191_A, MET213_A, NAD301_A, PHE185_A, PRO144_A`) omit catalytic residues `Tyr151`/`Ser138`.
3. **Insurmountable JAK1 immunosuppression & geriatric label restriction:** At 200 mg QD, unbound `Cmax,u` (`2.07–2.27 µM`) exceeds biochemical **JAK1 `IC50` (10 nM)** by **207–227×**, while metabolite **GS-829845** (`CHEMBL3360840`) circulates at `Cmax,u = 6.94–7.56 µM` (`t1/2 = 19.6–27.3 h`). EMA PRAC Article 20 (2023) restricts Jyseleca in adults **≥65 years**—the exact target sarcopenia population (`NCT07921420`)—due to MACE, VTE, malignancy, and serious infection risks.

### Pipeline Metadata Discrepancies Flagged
- **Regulatory phase:** Task JSON lists `"Phase 3"`; filgotinib is **Phase 4 / approved (2020)** in EU (`EU/1/20/1480`), UK, and Japan, but **not FDA-approved** (Aug 2020 US CRL citing testicular toxicity and 200 mg benefit–risk).
- **MD RMSD mismatch:** Task JSON reports `md_rmsd_mean_A = 1.305 Å`, whereas prior rationale cites `0.868 Å` on `9PFM` (likely complex vs ligand RMSD or distinct trajectory; requires reconciliation).
- **PDB `9PFM` reference:** X-ray crystal structure (1.88 Å, released 2025-09-03, `PMID:40864846`, DOI `10.1021/acs.jmedchem.5c01231`) bound to `NAD` and `SWL` (`2-[butyl(oxidanyl)-l3-sulfanyl]-4-(2,3-dimethylimidazol-4-yl)-6-(1,3-thiazol-2-yl)thieno[2,3-b]pyridin-3-amine`), a thieno[2,3-b]pyridine SW033291-class chemotype (entry title cites "compound 8b").
- **Pre-fetched NCT hygiene:** `NCT03912714` (appendectomy) and `NCT04916756` (baricitinib in Sjögren's) are unrelated false positives; **`0` clinical trials** test filgotinib in aging or sarcopenia.
- **Metabolite identity check:** CES2 hydrolyzes the cyclopropanecarboxamide of filgotinib to the **primary heteroaromatic amine** `GS-829845` (`CHEMBL3360840`, `Nc1nc2cccc(-c3ccc(CN4CCS(=O)(=O)CC4)cc3)n2n1`, MW `357.44 Da`, TPSA `93.59 Å²`, ALogP `1.21`), **not** a carboxylic acid (correcting common web-summary errors).

---

## 1. Patent / FTO & Prior-Art Landscape

| Layer / Scope | Key Identifier(s) | Assignee / Owner | Key Dates & Status | FTO Impact |
| :--- | :--- | :--- | :--- | :--- |
| **US CoM / Methods** | `US8853240B2` (PCT/EP `WO2010149769A1` family) | Galapagos NV | Priority `2008-07-25`; PCT `2009-07-24`; Granted `2014-10-07`; calc. expiry **`2029-11-08`** | **HIGH (Blocking)** in US pending PTE/terminal disclaimer audit |
| **EU CoM + SPC** | `EP2445911B1` + EU SPC (`EU/1/20/1480`) | Galapagos NV (Jyseleca acquired by Alfasigma, Jan 2024) | Priority `2009-06-26`; Granted `2017-03-01`; base expiry **`2030-06-25`**; **SPC expiry `2035-06-25`** | **CRITICAL BLOCK** in EU/UK until mid-2035 |
| **Secondary Salt / Formulation** | `WO2015117980`, `WO2015117981` | Galapagos NV | Mid-2015 PCTs (maleate/HCl hydrates & tablet compositions); secondary estate to **~2035** | **HIGH** — restricts commercial oral salt/polymorph forms |
| **15-PGDH Muscle Regen MoU** | `EP3423067B1` | Academic / licensed 15-PGDH portfolio | **Granted EP** — 15-PGDH inhibitors for muscle regeneration | **CRITICAL BLOCK** on muscle-regeneration MoU in EU |
| **15-PGDH Aging / Sarcopenia MoU** | `WO2020252146A1`, `WO2021252936A1`, `US20240100027A1` | Stanford / translational 15-PGDH estate (cf. Epirium Bio `MF-300`, `NCT07921420`) | 2020–2024 filings (broad aged muscle, systemic organ & OA rejuvenation; ~2040–2041 potential term) | **HIGH–CRITICAL** — legal counsel claim-construction check required |
| **5,6-Fused Bicyclic Scaffold Crowding** | Patent Highlight `PMID:40104792` (`CHEMBL6115043`, DOI `10.1021/acsmedchemlett.5c00010`) | Third-party 15-PGDH modulators (2025) | Discloses 5,6- and 6,6-fused bicyclic 15-PGDH inhibitors (IC50 down to **`0.05 nM`** for `CHEMBL6151495`/`CHEMBL6170291`) | **MODERATE–HIGH** — crowds `[1,2,4]triazolo[1,5-a]pyridine` scaffold-hop space |
| **Filgotinib + 15-PGDH Prior Art** | EuropePMC (`0` mechanistic hits) | None | No patent/paper claiming filgotinib directly inhibits 15-PGDH | **LOW** (academic novelty intact; non-exclusive to CoM/MoU blocks) |

*Note:* Patent expiration dates exclude national litigation, pediatric extensions, or pending continuations; formal counsel opinion is mandatory before any commercial work. Note that **Epirium Bio's `MF-300`** (`NCT07921420`, Phase 2, `NOT_YET_RECRUITING`, adults ≥65 yr, 75/200 mg QD × 24 wk) directly anchors the competitive clinical benchmark in sarcopenia alongside tool inhibitor **SW033291** (`CHEMBL4061483`; `Ki = 0.1 nM` in `CHEMBL4049436`/`CHEMBL5214995`, `IC50 = 0.76–2.53 nM`; `PMID:26068857`, `PMID:33303683`).

---

## 2. ChEMBL Close-Analog Selectivity (≥0.70 Tanimoto), Off-Targets & Structural Alerts

- **Similarity search (`CHEMBL3301607`, ≥70% Tanimoto):** Returned **32 entries** (3 forms at 100%: `CHEMBL3301607`, `CHEMBL4298167`, `CHEMBL3301602`; **29 structural analogs**, 70.15%–82.14%, e.g., `CHEMBL5758609` 82.1%, `CHEMBL3360354` 81.0%, `CHEMBL3651601` 80.7%, `CHEMBL5800451` 79.3%, `CHEMBL6004521` 79.3%, `CHEMBL3360353` 78.0%, `CHEMBL5999374` 77.0%, `CHEMBL3651604` 72.1%).
- **15-PGDH (`CHEMBL1293255`) hits:** **0 / 32 analogs** (and **0 / 1** for metabolite `CHEMBL3360840`). Annotated analog pharmacology is **100% JAK-family dominated**: JAK1 (121 records), JAK2 (111), JAK3 (17), TYK2 (16) — e.g., `CHEMBL3360353` (morpholine) JAK1 `IC50 = 50.9–92 nM`; `CHEMBL5758609` (pyrrolidine) JAK2 `IC50 = 300 nM`; `CHEMBL6004521` (4-F-piperidine) JAK1/JAK2 `<100 nM`. **Zero SAR evidence** connects this scaffold to 15-PGDH or other short-chain dehydrogenases/reductases (SDRs).

| Target / Panel | ChEMBL ID / Source | Potency / Readout | Note / Selectivity Risk |
| :--- | :--- | :--- | :--- |
| **15-PGDH (`P15428`)** | `CHEMBL1293255` | **No data (0/32 analogs)** | Unvalidated computational hit only |
| **JAK1 (biochem / WB)** | `CHEMBL2835` (`CHEMBL3351789`, `PMID:25369270`) | **`10 nM`** / **`629 nM`** (IL-6/pSTAT1) | **Severe primary-target trap** (`363 nM` in `CHEMBL3297690`) |
| **JAK2 (biochem / WB)** | `CHEMBL2971` (`CHEMBL3351789`, `CHEMBL3621116`) | **`25–28 nM`** / `17,453 nM` (GM-CSF) | 2.8× biochem; spared in WB (`PMID:33741556`) |
| **TYK2 / JAK3 (biochem)** | `CHEMBL3553` / `CHEMBL2148` | `116 nM` / `810 nM` | 11.6× / 81× vs JAK1 (`CHEMBL3351789`) |
| **GS-829845 (JAK1 / JAK2)** | `CHEMBL3360840` (`CHEMBL3351789`) | `307 nM` (biochem), `11,900 nM` (WB JAK1) / `>100 µM` (WB JAK2) | Drives sustained JAK1 PD via long `t1/2` |
| **FLT4 (VEGFR3) / FLT3 / CSF1R** | `CHEMBL1955` / `CHEMBL1974` / `CHEMBL1844` | **`274 nM`** / **`338 nM`** / **`489 nM`** | Biochem RTK off-targets below `Cmax,u`! |
| **MER / FLT1 / TBK1 / ABL1** | `CHEMBL5331`/`1868`/`5408`/`1862` | `1,274` / `1,327` / `1,791` / `2,302 nM` | Near-`Cmax,u` kinase promiscuity (`CHEMBL5678809`) |
| **ERG-TBP-METTL3-m6A-EIF3A** | `PMID:41922492` (2026, PDAC) | JAK-STAT3-independent DNA damage | Novel non-canonical off-target mechanism |
| **8 Dehydrogenases / Reductases** | `CHEMBL3991601` (kinobeads) | **`Kd > 30,000 nM`** (ACAD10/11, VLCAD, DHCR24, IMPDH2, NDUFA13, NQO2, GRK2) | Argues against promiscuous NAD-pocket binding |
| **hERG (`KCNH2`)** | `CHEMBL240` (`CHEMBL3351789`, `4219073`) | **`>100 µM`** (manual) / **`85 µM`** (auto patch) | Clean (PMDA: 14.3% @ 10 µM, 15.7% @ 30 µM) |
| **CYPs (1A2 / 2C19 / 2B6,2C8,2C9,2D6,3A4)** | `CHEMBL5150077`, `3351789` | `65.6` / `88.2` / `>70–100 µM` | Low CYP DDI risk |

**Structural Alerts & Assay-Interference Audit:**
- **PAINS / ChEMBL alerts:** `0` ChEMBL `compound_structural_alert` flags; `0` ChEMBL `drug_warning` entries (note database lag vs PRAC 2023 restrictions). Manual functional-group inspection identifies **no PAINS motif** (no rhodanine, quinone, catechol, Michael acceptor, or hydrazone) and low intrinsic aggregation/autofluorescence risk at MW `425.51`, ALogP `1.98`, TPSA `96.67 Å²`, pH 7.4 solubility `40 µg/mL` (pH 3: `243 µg/mL`).
- **Reactive metabolites / bioactivation:** Thiomorpholine-1,1-dioxide blocks S-oxidation liabilities; cyclopropanecarboxamide undergoes **non-CYP CES2 hydrolysis** to 2-amino-[1,2,4]triazolo[1,5-a]pyridine (`GS-829845`). Although heteroaromatic amines warrant mutagenicity scrutiny in silico, **both parent and GS-829845 tested negative in Ames, mouse lymphoma, and rat micronucleus assays** (EMA EPAR).
- **Transporters & ADMET (`CHEMBL3351789`, `PMID:34498807`):** Caco-2 `Papp(A→B) = 3.5 × 10⁻⁶ cm/s`, **efflux ratio = `16.0`** (P-gp substrate; itraconazole raises filgotinib `Cmax` +64%, `AUCinf` +45%, GS-829845 unchanged). HLM stability `87%` (60 min); >80% excreted renally as metabolite (`PMID:35637376`). No clinically relevant OCT2/MATE1/2K/OATP/BCRP inhibition.

---

## 3. Clinical PK, Unbound `Cmax,u` Math & Therapeutic Window

From EMA EPAR steady-state RA patient data (**200 mg QD**; parent MW `425.51`, metabolite MW `357.44`) and clinical pharmacology review (`PMID:35637376`, `PMID:35072287`), using EMA plasma protein binding (**filgotinib 55–59% bound, `fu = 0.41–0.45`**; note `CHEMBL3351789` reports 31.8% in vitro; **GS-829845 39–44% bound, `fu = 0.56–0.61`**):

$$C_{\max,\text{total}} = \frac{2,150\text{ ng/mL}}{425.51\text{ g/mol}} = 5.05\text{ }\mu\text{M} \quad \Rightarrow \quad C_{\max,u} = 5.05 \times (0.41\text{–}0.45) = \mathbf{2.07\text{–}2.27\text{ }\mu\text{M}}$$

$$C_{\text{avg},u} = \frac{6,770 / 24}{425.51} \times 0.43 = \mathbf{0.285\text{ }\mu\text{M}} \quad;\quad \text{GS-829845: } C_{\max,u} = \frac{4,430}{357.44} \times (0.56\text{–}0.61) = \mathbf{6.94\text{–}7.56\text{ }\mu\text{M}}$$

| Scenario | Species | `Cmax,total` (µM) | `Cmax,u` (µM) | `Cavg,u` (µM) | `t1/2` (h) | Key Ratio / Margin |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **200 mg QD SS** (EMA EPAR) | Filgotinib | `5.05` (CV 48.1%) | **`2.07–2.27`** | `0.285` | `4.9–10.7` | `Cmax,u/JAK1` = **207–227×**; `Cmax,tot/WB JAK1` = **8.0×** |
| **200 mg QD SS** (EMA EPAR) | GS-829845 | `12.39` (CV 29.3%) | **`6.94–7.56`** | `5.67` | `19.6–27.3` | AUC ratio **12.3× mass / 14.6× molar** (16–20× in healthy PK, `PMID:35637376`) |
| **100 mg QD** (dose-prop. 0.5×) | Filgotinib | `2.53` | **`1.04–1.14`** | `0.142` | `4.9–10.7` | `Cmax,u/JAK1` = **104–114×** (still saturating!) |
| **100 mg QD** (dose-prop. 0.5×) | GS-829845 | `6.20` | **`3.47–3.78`** | `2.84` | `19.6–27.3` | Sustained systemic JAK1 suppression |
| **200 mg + Itraconazole** (`PMID:34498807`) | Filgotinib | `8.29` (+64%) | **`3.40–3.73`** | — | — | `hERG (85 µM)/Cmax,u` shrinks to **22.8×** |

**Key Free-Concentration Safety Margins (200 mg QD SS, filgotinib `Cmax,u = 2.07–2.27 µM`):**
- **hERG:** `85 µM / 2.27 µM =` **`37.4×`** (manual `>100 µM`: **`>44×`**; borderline **`22.8×`** with strong P-gp inhibition). Dedicated TQT study negative (`PMID:35637376`).
- **RTK off-targets:** `Cmax,u / FLT4 (274 nM) = 7.6–8.3×`; `FLT3 (338 nM) = 6.1–6.7×`; `CSF1R (489 nM) = 4.2–4.6×` (biochemical; intracellular shift applies).
- **CYPs:** `CYP1A2 (65.6 µM) / Cmax,u = 28.9–31.7×`; `CYP2C19 (88.2 µM) / Cmax,u = 38.8–42.6×`.
- **15-PGDH Therapeutic Window Trap:** Even at **100 mg QD**, `Cmax,u` (`1.04–1.14 µM`) and `GS-829845` (`3.47–3.78 µM`) produce therapeutic immunosuppression. To engage 15-PGDH **without** JAK1-driven immunosuppression, filgotinib would require `15-PGDH IC50 ≤ 0.1–1 nM` (matching SW033291 `Ki = 0.1 nM`) **plus ≥100× selectivity over JAK1** — untenable for a 10 nM JAK1 drug without structural redesign.

---

## 4. Safety, Toxicology & Chronic vs Pulse Feasibility

- **Genotoxicity & Carcinogenicity (EMA EPAR):** Negative in Ames, mouse lymphoma, and rat bone marrow micronucleus (parent + GS-829845). 6-month *rasH2* mouse negative; **2-year rat showed benign Leydig cell tumors at 45 mg/kg/day** (linked to rodent endocrine/testicular toxicity).
- **Testicular / FDA CRL (`NCT03201445`, `NCT03926195`):** Rat/dog spermatogenic toxicity triggered the Aug 2020 US FDA CRL. Pooled 13-week **MANTA/MANTA-RAy** (`PMID:37137672`) showed no meaningful impairment (≥50% sperm concentration drop: **6.7% filgotinib vs 8.3% placebo**), supporting EU/JP labels, but FDA approval was never pursued.
- **DILI / Hepatic:** Transient ALT/AST elevations (≥3× ULN) require routine monitoring (class liability); mild/moderate hepatic impairment needs no dose adjustment (`PMID:35637376`).
- **PRAC Article 20 (2023) & Long-Term Safety (`DARWIN 3`, `PMID:39884731`):** Following *ORAL Surveillance*, EMA restricts Jyseleca in patients **≥65 yr**, smokers, or with CV/cancer risk factors to **no-alternative use only** (MACE, VTE, malignancy, serious infections). Note **DARWIN 3 final 8-year RA data** (`NCT02065700`, n=739, **3,706.3 PYE**): TEAEs **67.0**, serious TEAEs **3.8**, infections **23.3**, serious infections **1.3**, herpes zoster **1.3**, MACE **0.19**, malignancies **0.6** /100 PYE (VTE ~0.1 /100 PYE); **67.3% (497/739) discontinued prematurely** (266 TEAEs).
- **Chronic vs Pulse Regimen Feasibility:** **Chronic dosing is NOT viable** for healthy aging/sarcopenia (≥65 yr PRAC restriction + JAK1 immunosuppression + herpes zoster + SPC block). **Pulse dosing** cannot decouple `GS-829845`'s `t1/2` (`19.6–27.3 h`, 4-day wash-in/out) from sustained JAK1 suppression, and sub-JAK1 micro-dosing (<5 mg/day) would yield `Cmax,u < 50 nM`, leaving 15-PGDH unengaged unless potency were sub-nanomolar.

---

## 5. Master FTO & Liability Summary & Recommendation

| Risk Domain | Rating | Quantitative Evidence / Basis | Gate / Mitigation |
| :--- | :--- | :--- | :--- |
| **Compound CoM / SPC FTO** | **CRITICAL (`PATENT_BLOCK`)** | `EP2445911B1` + SPC to **`2035-06-25`** (EU); `US8853240B2` to **`2029-11-08`**; `WO2015117980/81` | Stop direct repurposing; requires Alfasigma license |
| **15-PGDH Aging MoU FTO** | **CRITICAL (`PATENT_BLOCK`)** | `EP3423067B1`, `WO2020252146A1`, `WO2021252936A1`, `US20240100027A1`; scaffold art `PMID:40104792` | Formal FTO + non-bicyclic scaffold hop required |
| **Target Evidence / SAR** | **CRITICAL** | `0/993` ChEMBL hits; `0/32` analogs ≥0.70; 8 dehydrogenases `Kd > 30 µM`; no `Tyr151/Ser138` | Recombinant `P15428` IC50 assay **before** any follow-up |
| **Primary-Target Trap (JAK1)** | **CRITICAL** | `Cmax,u/JAK1 = 207–227×` (200 mg); `GS-829845` AUC 12–20×; `t1/2 = 20–27 h` | Requires >100–1,000× JAK1 loss via medicinal chemistry |
| **Geriatric Label / Safety** | **HIGH** | EMA PRAC 2023 restricts **≥65 yr** (MACE/VTE/cancer/zoster); Aug 2020 FDA CRL | Unacceptable risk–benefit for sarcopenia vs `MF-300` |
| **hERG / QT / Genotox / DILI** | **LOW–MOD** | hERG `85–>100 µM` (`37×` margin); TQT/Ames/MN negative; Leydig (rat); ALT/AST monitoring | Acceptable baseline; watch P-gp DDIs (`22.8×`) |
| **Assay Interference / PAINS** | **LOW** | 0 ChEMBL alerts; clean MW `425.5`, ALogP `1.98`, sol. `40 µg/mL` (pH 7.4) | Standard counter-screen with detergent + orthogonal SPR |

**Final Action:** **HALT direct repurposing** of filgotinib for 15-PGDH/aging (`PATENT_BLOCK`). Only if an inexpensive recombinant human `15-PGDH` (`P15428`) biochemical screen (with `SW033291` positive control and `NAD+`-coupled/LC-MS orthogonal readout) unexpectedly reveals `IC50 < 100 nM` should the team consider a **de novo, JAK1-sparing scaffold hop** outside `[1,2,4]triazolo[1,5-a]pyridine` and outside `EP3423067B1` / `PMID:40104792` claim space.