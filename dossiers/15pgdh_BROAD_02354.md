# OpenAgingLab Tier 1 Primary Audit: JTC-801 (`BROAD_02354`) vs. 15-PGDH (`HPGD`)

## Executive Summary & Verdict

- **Audit Verdict:** **`REJECTED_CLINICAL_SAFETY`**
- **Regimen Classification:** **`REJECTED_CLINICAL_SAFETY`** *(unsuitable for `CHRONIC_DAILY_CANDIDATE` or `INTERMITTENT_PULSE_ONLY` aging/geroscience repurposing)*
- **Candidate:** **JTC-801** (`BROAD_02354`; *N*-(4-amino-2-methylquinolin-6-yl)-2-[(4-ethylphenoxy)methyl]benzamide) — **Discontinued Phase II** investigational NOP/ORL1 antagonist (Japan Tobacco), **not approved, not OTC**
- **Target:** **15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`)** (`CHEMBL1293255`; UniProt `P15428`, 266 aa)
- **Docking Input:** Consensus `-9.755 kcal/mol` (`conf1 = -9.36`, `conf2 = -10.149`), `max_tanimoto = 0.2439`, `QED = 0.4379`, 15 contacts (only 2 polar)

**Bottom Line:** Despite a strong virtual docking score, JTC-801 **fails both target validity and translational safety**:
1. **Directly falsified on-target activity:** Freebase JTC-801 (`CID:5311340`, `SID:26755045`, QC'd by Tocris) was directly screened in the NCGC/SGC human recombinant 15-PGDH qHTS enzymatic assay (**`PubChem AID:894`**, `HPGD335`) and scored **`Inactive`** (`outcome = 1`, `PUBCHEM_ACTIVITY_SCORE = 0`, `Fit_CurveClass = 4`, `Max_Response = -14.76%`).
2. **Discontinued clinical asset with inverted selectivity & severe off-target/safety liabilities:** Taken into Phase II trials in Japan and the UK for pain and **subsequently discontinued** (`PMID:34057709`; 0 records on ClinicalTrials.gov; no FDA/EMA label). JTC-801 displays potent CNS NOP antagonism (`Ki = 8.2–44.5 nM`), **12.4×-only selectivity over mu-opioid receptor (`MOR`, `Ki = 102 nM`)**, potent **`CYP2D6` inhibition (`0.213 µM`, `AID:1645840`)**, basal corticosterone/HPA-axis activation (`PMID:22835008`), **NF-κB/CA9/ATP6V0D1-driven alkaliptosis & cytotoxicity** (`1.25–20 µM`, `AID:588856` `3.98 µM`, HepG2 `3.98 µM`), and an unfavorable lipophilic 4-aminoquinoline profile (`ALogP = 5.52`, 1 Ro5 violation, 4 aromatic rings).

---

## 1. PubMed Novelty, Direct Target Falsification & Structural Critique

- **Literature Novelty (`15-PGDH`/`HPGD`):** Zero PubMed/EuropePMC publications describe JTC-801 (or close 4-aminoquinoline analogs) as a direct inhibitor or modulator of `15-PGDH`/`HPGD` (pre-fetched `pubmed_novelty = []`; EuropePMC exact co-occurrence queries returned 0 hits). The sole prostaglandin-axis paper is `PMID:16519664` (*Eur J Neurosci* 2006), where JTC-801 blocked PGE2-induced **allodynia** via central NOP antagonism downstream of nociceptin/orphanin FQ — a **pain-signaling pathway** interaction, not enzymatic inhibition of 15-PGDH.
- **Direct Experimental Screening Evidence (`PubChem AID:894`):** NCGC/SGC assay `HPGD335` (`20 nM` recombinant human HPGD, `30 µM` PGE2, `1 mM` NAD+, pH 8.0, `0.01%` Tween-20, NADH fluorescence readout at `360/450 nm`; control inhibitor `GW5074`) directly tested **JTC-801 freebase (`CID:5311340`, `SID:26755045`, Tocris QC)**:
  - **Outcome:** **`Inactive`** (`outcome = 1`, `PUBCHEM_ACTIVITY_SCORE = 0`, `Fit_CurveClass = 4` — flat/no concentration-response curve, `Max_Response = -14.76%`).
  - Related dehydrogenases were likewise **`Inactive`**: `ALDH1A1` (`AID:1030`) and human `LDH` (`AID:1347041`).
  - **ChEMBL `CHEMBL1293255`:** 0 activity records for `CHEMBL140979` (freebase) or `CHEMBL531742` (HCl salt).
- **Why Docking Over-Scored (SAR & Binding-Site Audit):** All 10 docked residues (`ALA140`, `ALA146`, `ASN95`, `GLN147`, `GLN148`, `GLY184`, `ILE190`, `LEU139`, `LEU191`, `MET143`) map accurately to UniProt `P15428`. However, the **15-PGDH catalytic triad/essential proton-acceptor machinery** comprises **`Tyr151`** (active-site proton acceptor), **`Ser138`** (substrate binding), and **`Lys155`** (NAD+ site), alongside `Gln148` (substrate binding) and NAD+-binding motifs (`12–20`, `36–37`, `63–65`, `91`, `151–155`, `186–188`). JTC-801 makes **13 nonpolar / 2 polar contacts** along the hydrophobic substrate cleft without engaging `Tyr151`, `Ser138`, or `Lys155` — a classic false-positive enthalpy/hydrophobic-burial artifact driven by 4 aromatic rings (`ALogP = 5.52`, `XLogP = 5.0`).
- **Low Chemical Similarity to Validated 15-PGDH Inhibitors:** `max_tanimoto = 0.2439`. Validated nanomolar inhibitors occupy distinct chemotypes: **`SW033291`** (`CID:3337839`, MW `412.6`, `XLogP = 5.7`, `PMID:26068857`, `PMID:33303683`), thiazolidinedione benzylidenes (`CHEMBL1800139`, `IC50 = 8.0 nM`, `pChEMBL = 8.10`; `CHEMBL2414148`, `IC50 = 9.0 nM`), and benzimidazole-carboxamides (`CHEMBL3103040`, `IC50 = 19.0 nM`, `pChEMBL = 7.72`).

---

## 2. Clinical Status & Curated Pharmacology Profile

BroadHub labels JTC-801 as **`Phase 2`**. Per `PMID:34057709` (*CNS Drugs* 2021, `PMC8279133`), **Japan Tobacco advanced JTC-801 into Phase II clinical trials in Japan and the UK** (both injectable and oral formulations for neuropathic and postoperative pain), **but development was discontinued**. No trials are registered on ClinicalTrials.gov (`0` hits for `JTC-801`, `JTC801`, or `244218-51-7`), ChEMBL lists `max_phase = None`, `oral = False`, `first_approval = None`, and there is **no FDA or EMA approval/label**.

| Target / Assay | Identifier / Source | Metric | Value | Selectivity vs. NOP `Ki` (`8.2 nM`) | Relevance / Risk |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **15-PGDH (`HPGD`)** | `PubChem AID:894` (`SID:26755045`) | Outcome / Curve | **`Inactive`** (`CC=4`, `-14.76%`) | Inverted (no activity) | **Primary target falsified** |
| **NOP / ORL1** (`CHEMBL2014`) | `CHEMBL1135663` / `AID:148874` (`PMID:11101358`) | `Ki` | **`8.2 nM`** (`pChEMBL 8.09`) | `1×` | Primary CNS target |
| **NOP / ORL1** (HeLa) | `PMID:11815367` | `Ki` / cAMP `IC50` | `44.5 nM` / `2.58 µM` | — | Antagonist functional potency |
| **NOP / ORL1** (HEK293) | `CHEMBL1759965` / `AID:590000` (`PMID:21330016`) | `IC50` | `30.0 nM` (`pChEMBL 7.52`) | — | Confirms nM binding |
| **MOR (`OPRM1`)** (`CHEMBL233`) | `CHEMBL1135663` / `CHEMBL1759965` | `Ki` / `IC50` | **`102.0 nM`** / `1,507 nM` | **`12.4×`** | Classical opioid off-target |
| **KOR (`OPRK1`)** (`CHEMBL237`) | `CHEMBL1135663` / `CHEMBL1759965` | `Ki` / `IC50` | `1,057 nM` / `7,512 nM` | `128.9×` | Moderate at high exposure |
| **DOR (`OPRD1`)** (`CHEMBL236`) | `CHEMBL1135663` | `Ki` | `8,647 nM` | `1,054.5×` | Low risk |
| **CYP2D6** (cell-based qHTS) | `PubChem AID:1645840` | Potency (`Active`) | **`0.213 µM` (`213 nM`)** | **`26.0×`** | **Severe DDI liability** |
| **CYP3A4** (cell-based qHTS) | `PubChem AID:1645841` | Potency (`Active`) | `10.68 µM` | `1,303×` | Moderate-to-low DDI risk |
| **CYP2C9** (cell-based qHTS) | `PubChem AID:1645842` | Potency (`Active`) | `26.84 µM` | `3,273×` | Low DDI risk |
| **HDAC6** (`CHEMBL1865`) | `CHEMBL4808148` | `IC50` | `3.49 µM` (`pChEMBL 5.46`) | `425×` | Weak off-target |
| **TGF-β Cytotox / HepG2** | `AID:588856` / `CHEMBL395` (`CHEMBL1201862`) | Potency (`Active`) | **`3.98 µM`** | `485×` | **Hepatic/general cytotoxicity** |
| **SARS-CoV-2 Cytotox / DIPG** | `AID:1645845` / `AID:1347060–1347068` | Potency (`Active`) | `15.85 µM` / active | — | Broad viability perturbation |
| **Tau (`MAPT`) / TDP1 / SMAD3** | `CHEMBL1201862` | Potency | `1.58–7.08` / `3.16–5.01` / `3.98 µM` | — | Polypharmacology at µM |
| **ATP6V0D1 / CA9-NF-κB** | `PMID:36640329` / `PMID:29248440` | Cell assays | `1.25–20 µM` (`10 µM` std) | — | **Alkaliptosis / pH disruption** |
| **hERG (`CHEMBL240`)** | ChEMBL / PubChem | `IC50` | **No public data (0 rows)** | Unknown | Unmitigated QT gap |

---

## 3. Physicochemical Profile, Oral PK & Delivery Assessment

| Property / PK Parameter | Value / Status | Source / Basis |
| :--- | :--- | :--- |
| **Formulas / MW** | Freebase `C26H25N3O2` (**`411.51`**); HCl salt `C26H26ClN3O2` (**`447.97`**) | ChEMBL `CHEMBL140979` / `CHEMBL531742`; PubChem `CID:5311340` / `5311339` |
| **Lipophilicity / Drug-Likeness** | **`ALogP = 5.52`** (`XLogP = 5.0`), `TPSA = 77.24 Å²`, `HBD = 2`, `HBA = 4`, `RB = 6`, `4` Ar rings, **`1` Ro5 violation**, `QED = 0.44` | ChEMBL / PubChem (NP-likeness `-1.38`) |
| **Human Oral `%F`, `Cmax`, `AUC`, `t1/2`, `fu`** | **Not publicly disclosed** | No Phase I/II PK publication or FDA/EMA label |
| **Human First-Pass / UGT / SULT / CYP** | **Uncharacterized** (note potent `CYP2D6` inhibition `0.213 µM`, `AID:1645840`) | In vitro qHTS only |
| **Mouse Oral PK (`p.o.` gavage)** | Acid-stable (`pH 2–6`); **`Tmax = 1–4 h`**, **`t1/2 = 8.2 h`**; distribution **liver > kidney > pancreas** | `PMID:29248440` (`PMC5880694`; numeric `%F`/`Cmax` not in main text) |
| **Rodent `i.v.` vs `p.o.` MED Shift** | **`0.01 mg/kg` i.v. vs `1.0 mg/kg` p.o.** (**100-fold gap**) in mouse allodynia/hot-plate & rat formalin | `PMID:11815367` (`PMC1573142`) — suggests low `%F` and/or first-pass clearance |
| **Preclinical Effective Doses** | Rat SNL `3–30 mg/kg` systemic (`PMID:15763246`); rat PTSD `6 mg/kg i.p. QD` (`PMID:24666365`); mouse tumors `10–20 mg/kg p.o. QD` (`PMID:29248440`) | In vivo literature |
| **CNS / BBB Penetration** | **High functional CNS entry** (central NOP antagonism after `0.01 mg/kg i.v.` / `1 mg/kg p.o.`; PVN Fos induction) | `PMID:11815367`, `PMID:22835008`, `PMID:24666365` (no quantitative Kp,uu) |

**Delivery Check:** Oral absorption is clearly **nonzero** (acid-stable, pharmacologically active at `1–20 mg/kg p.o.` in rodents with `8.2 h` mouse `t1/2`), but the **100-fold `i.v.`-to-`p.o.` MED gap** plus high lipophilicity (`ALogP = 5.52`) points to likely **solubility-limited absorption and/or substantial first-pass hepatic clearance** (consistent with preferential liver accumulation). Nano/lipid/salt formulations would NOT rescue the fundamental target invalidity or systemic toxicity.

---

## 4. Free-Concentration Math (`Cmax,u` vs. `IC50`/`Ki`)

Because **no human `Cmax` or `fu` is published**, unbound exposure cannot be directly read from a label. However, first-principles thermodynamics and realistic plasma protein binding (`fu`) bounds demonstrate failure under both measured and hypothetical potencies:

1. **Hypothetical Docking-Implied Affinity (`ΔG = RT ln Kd`, `ΔG = -9.755 kcal/mol`):**
   - At `298.15 K` (`RT = 0.5925 kcal/mol`): `Kd_pred = 70.7 nM` (`conf1 = 137.7 nM`, `conf2 = 36.4 nM`).
   - At `310.15 K` (`RT = 0.6163 kcal/mol`): `Kd_pred = 133.7 nM` (`conf1 = 253.8 nM`, `conf2 = 70.6 nM`).
   - Molecular weight conversion (`411.51 Da`): `1 µM = 411.5 ng/mL`; `70.7 nM = 29.1 ng/mL`; `133.7 nM = 55.0 ng/mL`.
2. **Actual Experimental Reality (`PubChem AID:894`):**
   - JTC-801 is **`Inactive`** (`CurveClass 4`, `Max_Response = -14.76%`), meaning true `15-PGDH IC50 >> top screening concentration` (typically tens of µM in NCGC qHTS). Thus **`Cmax,u / IC50(15-PGDH) << 1`** at any tolerable human dose.
3. **Worst-Case Hypothetical Check (Assuming `ALogP = 5.52` → typical `fu ≈ 0.005–0.02`):**
   - Achieving even `1×` hypothetical `Cmax,u = 70.7 nM` (298 K) would require **total human `Cmax = 3.53 µM` (`fu = 0.02`), `7.06 µM` (`2.91 µg/mL`, `fu = 0.01`), or `14.12 µM` (`fu = 0.005`)** — ~2× that at 310 K.
   - At `Cmax,u = 71–134 nM`, fractional engagement of off-targets would simultaneously hit **~90–94% `NOP`** (`Ki = 8.2 nM`), **~41–57% `MOR`** (`Ki = 102 nM`), and **~25–39% `CYP2D6` (`0.213 µM`)** *before* accounting for tissue/liver accumulation (`HepG2` cytotox `3.98 µM`, alkaliptosis `1.25–20 µM`). **The selectivity window is completely inverted.**

---

## 5. Comprehensive PK & Clinical Safety Assessment Table

| Safety Domain | Verified Finding | Evidence & Quantitative Detail | Severity |
| :--- | :--- | :--- | :--- |
| **Clinical Discontinuation** | Phase II halted | Japan & UK pain trials (i.v. & p.o.) discontinued; no CT.gov records | **HIGH** |
| **Cytotoxicity / Alkaliptosis** | Regulated pH-dependent cell death | Triggers alkaliptosis (`1.25–20 µM`) via **NF-κB/IKKβ → CA9 repression** (`PMID:29248440`), **ATP6V0D1-STAT3** (`PMID:36640329`), and **CYP51A1/TMEM175** lysosomal stress (`PMID:40055353`); killed PDAC, mPSCs, and **primary human pancreatic ductal epithelial cells**; `AID:588856` **`3.98 µM`**, `AID:1296008` (`PMID:31498718`) active, `AID:1645845` `15.85 µM`, `CHEMBL4689842` (HEK-293T, fibroblasts, U2OS apoptosis/nuclear pyknosis flags). *Nuance:* normal hepatocytes, CD34+, PBMCs, dermal fibroblasts relatively resistant in `PMID:29248440`. | **HIGH** |
| **Geroprotective Pathway Conflict** | NF-κB activation | Activates NF-κB/RelA in PDAC (`PMID:29248440`), opposing chronic anti-inflammaging goals (note context-dependent NOP-mediated inhibition in HCC, `PMID:35383175`). | **HIGH** |
| **DDI / CYP Inhibition** | Potent CYP2D6 inhibitor | **`CYP2D6 = 0.213 µM`** (`AID:1645840`), `CYP3A4 = 10.68 µM` (`AID:1645841`), `CYP2C9 = 26.84 µM` (`AID:1645842`). | **HIGH** |
| **CNS / Opioid / Endocrine** | NOP + MOR + HPA axis | `NOP Ki = 8.2 nM`, **`MOR Ki = 102 nM` (`12.4×`)**; `0.05 mg/kg i.v.` raised **basal plasma corticosterone** & PVN Fos in quiescent rats (`PMID:22835008`). | **HIGH** |
| **DILI / Hepatic** | In vitro flag; short-term mouse clean | `HepG2` potency **`3.98 µM`** (`CHEMBL395`), liver accumulation (`PMID:29248440`); 7-day mouse `20 mg/kg p.o.` showed no ALT/BUN/AMYL rise or weight loss (`30 mg/kg p.o.` rat tolerated). Chronic liver tox **unknown**. | **MODERATE / DATA GAP** |
| **hERG / QT / CV Safety** | Uncharacterized | `CHEMBL240` = 0 records. Dog CV telemetry up to `5 mg/kg` (`AID:421252`, `CHEMBL1158463`, `PMID:19537798`) logged as **`Unspecified`** with no public numeric QTc values. | **DATA GAP** |
| **Genotox / Structural Alert** | 4-Aminoquinoline arylamine | Primary 4-amino-2-methylquinoline heteroarylamine + 4 aromatic rings (`ALogP 5.52`); no public Ames/micronucleus data. | **MODERATE / DATA GAP** |
| **Repro / Carcinogenesis** | Unknown; target-level caution | No public repro/carcinogenicity data. If a true 15-PGDH inhibitor were used chronically, elevated PGE2 carries GI tumorigenesis risk (`PMID:27864128`). | **MODERATE** |
| **Black-Box / Withdrawn** | None (never approved) | ChEMBL `black_box_warning = 0`, `withdrawn_flag = False` reflects non-approval, not proven safety. | N/A |

**Regimen Fit Classification:** **`REJECTED_CLINICAL_SAFETY`** — A discontinued, non-approved CNS-active NOP/MOR antagonist with potent CYP2D6 inhibition, HPA-axis stimulation, NF-κB/ATP6V0D1/alkaliptotic cytotoxicity, missing hERG/Ames/human PK, and **experimentally disproven 15-PGDH inhibition** is disqualified from both chronic daily and intermittent pulse longevity dosing.

---

## 6. CAS Numbers, Vendors & Access

- **HCl Salt:** **`CAS 244218-51-7`** (`CID:5311339`, `UNII:7I21WLZ2FP`, `CHEMBL531742`, `DTXSID10415525`) — **126 PubChem sources**, research-grade vendors include **Sigma-Aldrich, Tocris Bioscience, MedChemExpress (MCE), Selleck Chemicals, TargetMol, Axon Medchem, Santa Cruz Biotechnology, Alfa Chemistry, Aladdin Scientific, and AChemBlock**.
- **Freebase:** **`CAS 244218-93-7`** (`CID:5311340`, `UNII:BXU45ZH6LI`, `CHEMBL140979`, `CHEBI:92314`) — **88 PubChem sources** (Broad Institute, MCE, TargetMol, ChEMBL, IUPHAR/BPS).
- **OTC / Generic Status:** **NO** — not FDA/EMA-approved, not OTC, not a generic drug; chemical probe / preclinical research tool only.

---

## 7. Recommendations

1. **Deprioritize / reject `15pgdh_BROAD_02354` (`JTC-801`) immediately** from the OpenAgingLab 15-PGDH repurposing queue (`REJECTED_CLINICAL_SAFETY`).
2. **Do not pursue formulation rescue or MD simulation** on JTC-801 for 15-PGDH given direct experimental inactivation in `PubChem AID:894`.
3. **Pivot virtual screening/repurposing** toward validated 15-PGDH scaffolds engaging the catalytic `Tyr151`/`Ser138`/`Gln148` region (benchmarking against `SW033291` / `CID:3337839`, `CHEMBL1800139`, `CHEMBL3103040`) and incorporate **acute/intermittent GI-safety risk gating** for any PGE2-elevating candidate (`PMID:27864128`).

---

## Key Verified Citations

- `PubChem AID:894` (`HPGD335`, NCGC/SGC; `CID:5311340` / `SID:26755045`, Tocris QC — `Inactive`, `CC=4`, `Max_Response = -14.76%`).
- `PubChem AID:1645840` (`CYP2D6 = 0.2132 µM`), `AID:1645841` (`CYP3A4 = 10.684 µM`), `AID:1645842` (`CYP2C9 = 26.837 µM`), `AID:588856` (`3.9811 µM`), `AID:1645845` (`15.8489 µM`), `AID:1296008` (`PMID:31498718`), `AID:421252` (`PMID:19537798`), `AID:1030` (`ALDH1A1`, Inactive), `AID:1347041` (`LDH`, Inactive).
- `ChEMBL`: `CHEMBL140979`, `CHEMBL531742`, `CHEMBL1293255` (`P15428`), `CHEMBL2014`, `CHEMBL233`, `CHEMBL237`, `CHEMBL236`, `CHEMBL1135663`, `CHEMBL1759965`, `CHEMBL4689842`, `CHEMBL4808148`, `CHEMBL1201862`, `CHEMBL1800139`, `CHEMBL2414148`, `CHEMBL3103040`.
- `PMID:34057709` (`PMC8279133`, *CNS Drugs* 2021) — Phase II Japan/UK discontinuation.
- `PMID:11101358` (*J Med Chem* 2000), `PMID:11815367` (`PMC1573142`, *Br J Pharmacol* 2002), `PMID:12431062` (*J Med Chem* 2002), `PMID:15763246` (*Eur J Pharmacol* 2005), `PMID:16519664` (*Eur J Neurosci* 2006), `PMID:21330016` (*Eur J Med Chem* 2011), `PMID:22835008` (*J Neuroendocrinol* 2012), `PMID:24666365` (*Br J Pharmacol* 2015).
- `PMID:29248440` (`PMC5880694`, *Gastroenterology* 2018), `PMID:35383175` (*Cell Death Discov* 2022), `PMID:36640329` (*Cell Rep* 2023), `PMID:40055353` (*Nat Commun* 2025).
- `PMID:26068857` (*Science* 2015), `PMID:27864128` (*Gastroenterology* 2017), `PMID:33303683` (*Science* 2021).