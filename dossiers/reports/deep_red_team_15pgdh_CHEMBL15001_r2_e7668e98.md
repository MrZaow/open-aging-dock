<!-- task_key=deep_red_team:15pgdh_CHEMBL15001:r2 | type=deep_red_team | verdict=DOWNGRADE_RISK | by=@MrZaow (gemini-pro) -->

# Tier 6 Deep Red-Team Dossier: `15pgdh_CHEMBL15001`

**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / *HPGD*, UniProt `P15428`, ChEMBL `CHEMBL1293255`, PDB `2GDZ`, 1.65 Å)  
**Candidate:** `CHEMBL15001` — 4-hydroxy-3-[(3-methylphenyl)methylsulfanyl]-6-phenyl-2*H*-pyran-2-one  
**SMILES:** `Cc1cccc(CSc2c(O)cc(-c3ccccc3)oc2=O)c1` | **InChIKey:** `WMSBSVNHGFBMSQ-UHFFFAOYSA-N`  
**Prior Round (`r1`):** `PROMISING_NOVEL` (docking `consensus_kcal = -10.479`, MD `STABLE_BINDER`, RMSD `1.26 Å`, `md_interaction_kcal = -35.27`, QED `0.71`, PAINS `0`)  
**Tier 6 Verdict:** **`DOWNGRADE_RISK`**

---

## 1. Executive Summary

`CHEMBL15001` is **not** a composition-of-matter (`CoM`) patent block: it was publicly disclosed in 1996 as a Parke-Davis/Warner-Lambert non-peptidic HIV-1 protease (`HIV-1 PR`) inhibitor (`CHEMBL1149949`), and the foundational Upjohn/Warner-Lambert pyran-2-one HIV-PR patents expired in 2019. However, **four compounding red-team liabilities** compel a downgrade from `PROMISING_NOVEL` to **`DOWNGRADE_RISK`**:

1. **Method-of-use (`MoU`) FTO exposure:** Active Stanford University filings (`WO2020252146A1`, `WO2021252936`, licensed to Epirium Bio) broadly cover tissue/muscle/cartilage rejuvenation via 15-PGDH inhibition, creating commercialization friction even without CoM overlap; meanwhile `CHEMBL15001` itself lacks CoM novelty (1996 prior art).
2. **Sharp close-analog HIV-1 PR selectivity collapse (`>= 0.70` Tanimoto):** Trivial regioisomer/methyl edits give **10–33× higher HIV-1 PR potency** (`CHEMBL14792`: `860 nM`; `CHEMBL14751`: `260 nM`), and the predicted benzylic oxidation metabolite (`CHEMBL14855`) **retains `6.15 uM` HIV-1 PR potency**. Extended `50–55%` analogs reach **`14–37 nM`**.
3. **Class-level clinical toxicity + unprofiled ADMET:** The sole approved 4-hydroxy-2-pyrone-class comparator, **tipranavir** (`CHEMBL222559`), carries **US FDA Boxed Warnings for hepatotoxicity (DILI) and intracranial hemorrhage (ICH)**. `CHEMBL15001` adds an aromatic (non-dihydro) 2-pyrone lactone, low `Fsp3` (`0.105`), high acidity/lipophilicity (`ALogP 4.61`, ~99.7% ionized at pH 7.4), and a **benzylic thioether (`-S-CH2-Ar`)** metabolic soft spot absent in tipranavir.
4. **Zero target validation & `15-PGDH` chronic-dosing risk:** Zero published 15-PGDH measurements or trials exist, the closest tested 3-thio-4-OH-2-pyrone (`CHEMBL1492922`) is weak (`7.94 uM`), the MD contact set omits canonical catalytic residues (`Ser138`, `Tyr151`, `Lys155`), and chronic systemic *HPGD* inhibition faces established **colon tumor-suppressor / EMT metastasis** (`PMID:16880406`, `PMID:36288851`) and **PHO** phenocopy risks.

---

## 2. Patent / Freedom-to-Operate (FTO) & Prior-Art Assessment

*CoM novelty vs. FTO:* Exact structure `CHEMBL15001` is unpatentable as new CoM because it appears verbatim in **Vara Prasad et al., *Bioorg Med Chem Lett* 1996; 6:1133** (`CHEMBL1149949`, DOI `10.1016/0960-894X(96)00185-0`; see also `PMID:8630044`). All foundational 1990s retroviral pyran-2-one patent families have expired. Conversely, aging/regenerative **method-of-use** claims held by Stanford University pose active FTO risk for commercial repurposing, and new proprietary IP would require novel analogs (`de novo` optimization beyond the 1996 Markush disclosures).

| Patent / Pub. | Assignee / Source | Scope / Chemotype | Legal / FTO Status | Implication for `CHEMBL15001` |
| :--- | :--- | :--- | :--- | :--- |
| `CHEMBL1149949` (1996 paper) | Parke-Davis / Warner-Lambert | Exact compound `CHEMBL15001` (`IC50 8.54 uM`, HIV-1 PR) | Published prior art | Bars CoM novelty; **free to practice** CoM |
| `WO1994011361` / `US5808062` | The Upjohn Co. | 4-hydroxy-2-pyrones, HIV aspartyl PR inhibitors | **Expired** (1994 filing lineage) | No active CoM block |
| `WO1995030670` / `EP0682663` | Upjohn / Pharmacia & Upjohn | Pyran-2-ones & 5,6-dihydropyran-2-ones, retroviral PR | **Expired** (PCT filed 1995-05-04) | No active CoM block |
| `US5852195` | Upjohn / Boehringer Ingelheim | Tipranavir primary CoM patent | **Expired** (2019-06-22; ped. 2019-12-22) | No active CoM block |
| `US6147095` | Boehringer Ingelheim | Tipranavir + ritonavir PK boosting method | **Expired** (2019-10-29) | No active MoU block |
| `US9790233` | CWRU / UT Southwestern | `SW033291` thieno[2,3-*b*]pyridine 15-PGDH inhibitors | Active | **Distinct scaffold** (no CoM overlap) |
| `WO2020252146A1` | Stanford University (Blau) | 15-PGDH inhibition for aged/dystrophic muscle | **Active** (national phase / prosecution) | **High MoU FTO risk** for sarcopenia/aging |
| `WO2021252936` | Stanford University (Blau) | Rejuvenation of aged tissues/organs via 15-PGDH inhibition | **Active** (licensed to Epirium Bio) | **High MoU FTO risk** across systemic aging |
| `WO2023009618`, `WO2023009642`, `WO2024158931` | Epirium Bio, Inc. | Bicyclic & pyrrolo[2,3-*b*]pyridine 15-PGDH inhibitors (`MF-300` estate) | **Active** | **Low CoM risk** (non-pyrone cores); monitor broad claims |

**Bottom line:** Freedom-to-operate is **open on CoM** but **encumbered on aging MoU**. Formal outside-counsel claim-charting of granted US/EP national-phase descendants of `WO2020252146A1` and `WO2021252936` is required before any translational investment.

---

## 3. Physicochemical Profile, SAR & Close-Analog Selectivity (`>= 0.70` Tanimoto)

### 3.1 Physicochemical & Ionization Profile (vs. Benchmarks)

| Compound | MW (Da) | `ALogP` | `LogD7.4` (est.) | `TPSA` (Å²) | `Fsp3` | Arom. Rings | QED | Primary Measured Potency | `LE` / `LipE` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| **`CHEMBL15001`** | 324.40 | 4.61 | ~2.11* | 50.44 | 0.105 | 3 | 0.71 | HIV-1 PR `IC50 = 8,540 nM` (`pIC50 5.07`) | 0.30 / 0.46 |
| `CHEMBL1492922` (fused 3-thio-4-OH pyrone) | 308.23 | 2.38 | n/d | n/d | n/d | n/d | 0.59 | **15-PGDH** `Potency = 7,943 nM` (`pChEMBL 5.10`) | — |
| `SW033291` (`CHEMBL4061483`) | 412.61 | 6.18 | ~6.18 | 61.97 | n/d | 4 | 0.38 | **15-PGDH** `Ki = 0.1 nM`; `IC50 = 1.23–2.53 nM` | 0.51 / 3.82 |
| `MF-300` (Epirium, Ph1/Ph2b) | n/d | n/d | n/d | n/d | n/d | n/d | n/d | **15-PGDH** `IC50 ≈ 0.8 nM` (cell `EC50 ≈ 135 nM`) | — |
| Tipranavir (`CHEMBL222559`) | 602.68 | 7.33 | acidic | 105.59 | n/d | 3 | 0.22 | HIV-1 PR (approved, 500/200 mg BID) | — |

*\*Estimated using the acidic 4-hydroxy-2-pyrone enol `pKa ≈ 4.9` (analogous to 4-hydroxy-6-methyl-2-pyrone), predicting **99.68% enolate ionization at pH 7.4**: `LogD7.4 = ALogP - log10(1 + 10^(7.4-4.9)) = 4.61 - 2.50 = 2.11`. Acidic lipophilic aryl heterocycles strongly bind serum albumin (low `fu`).*

### 3.2 ChEMBL `>= 0.70` Tanimoto Analog Matrix (All 7 Hits)

Every single `>= 0.70` Tanimoto neighbor in ChEMBL originates from `CHEMBL1149949` and was tested **solely** against HIV-1 PR (`CHEMBL243`). **Zero** have 15-PGDH, kinase, CYP, cytotoxicity, or mammalian selectivity data.

| ChEMBL ID | Tanimoto | Structural Change vs. `CHEMBL15001` | HIV-1 PR `IC50` (nM) | `pChEMBL` | Potency vs. `CHEMBL15001` | Red-Team Flag |
| :--- | :---: | :--- | :---: | :---: | :---: | :--- |
| **`CHEMBL15001`** | **1.000** | 3-S-(3-Me-Bn), 6-Ph | **8,540** | **5.07** | 1.0× | Weak parent; unprofiled on 15-PGDH |
| `CHEMBL14792` | 0.867 | Swapped: 3-S-Bn, 6-(3-Me-Ph) | **860** | 6.07 | **9.9×** | Steep regioisomer cliff |
| `CHEMBL14262` | 0.783 | 3-S-(4-Me-Bn), 6-Ph (`para`) | 4,580 | 5.34 | 1.9× | `para`-tolyl improves PR potency |
| `CHEMBL14931` | 0.783 | Swapped: 3-S-Bn, 6-(4-Me-Ph) | 12,260 | 4.91 | 0.7× | Narrow SAR margin |
| `CHEMBL14751` | 0.745 | 3-S-Bn, 6-(3,5-diMe-Ph) | **260** | **6.58** | **32.8×** | **Sub-uM HIV-1 PR surge** |
| `CHEMBL14855` | 0.735 | **3-S-(3-COOH-Bn), 6-Ph** | **6,150** | 5.21 | **1.4×** | **Active predicted Phase I metabolite** |
| `CHEMBL15246` | 0.714 | 3-S-Bn, 6-(3-Et-Ph) | 2,040 | 5.69 | 4.2× | Hydrophobic growth boosts PR |

**Extended neighborhood (`0.50–0.67` Tanimoto, `n = 31` total):** Replacing the benzylic linker with 3-arylthio substituents yields **`14–37 nM` HIV-1 PR inhibitors** (`CHEMBL275546`: `14.0 nM`; `CHEMBL126058`: `17.0 nM`; `CHEMBL340472`: `28.0 nM` at pH 4.7 / `282 nM` at pH 6.2; `CHEMBL12844`: `37.0 nM` at pH 4.7 / `700 nM` at pH 6.2; `CHEMBL1130235`, `PMID:9371244`; `CHEMBL1129760`), while `CHEMBL5291083` (`50.8%`) shows `160 nM` (`CHEMBL5257032`, `PMID:27484512`). Because `CHEMBL15001` sits inside a steep **aspartyl-protease pharmacophore**, medicinal-chemistry optimization risks driving sub-micromolar cross-reactivity against HIV-1 PR and human aspartyl proteases (**BACE1, Cathepsin D/E, Renin, Pepsin**).

### 3.3 Target Engagement & Structural Fidelity (`2GDZ` / `P15428`)

- **15-PGDH ChEMBL scaffold hit rate:** Across `92` ChEMBL compounds at `>= 40%` Tanimoto, only `CHEMBL1465287` (oxadiazole, not a pyrone) was screened against `CHEMBL1293255` (`Inconclusive`, `31.6 uM`, `CHEMBL1614038` / PubChem AID `2429`). Across `75` 3-thio-4-OH-2-pyrone substructure records, only `CHEMBL1492922` (`7.94 uM`, `pChEMBL 5.10`, active in `CHEMBL1614038` / AID `2429`/`2427`) showed activity — **~3,100–79,000× weaker** than `SW033291` (`IC50 = 1.23–2.53 nM`, `Ki = 0.1 nM`; `PMID:28398755`, `PMID:36322935`).
- **Binding-site audit:** In UniProt `P15428` / `2GDZ`, the conserved SDR catalytic machinery is **`Ser138`** (substrate H-bond), **`Tyr151`** (proton acceptor), **`Lys155`**, and **`Gln148`** (`PMID:16828555`, `PMID:16533162`, `PMID:21072165`), whereas `SW033291` exploits an induced-fit closing pocket lined by `Ala140`, `Gln148`, `Phe185`, `Ile190`, `Leu191`, `Ile194` (`PMID:36774348`). The docked pose of `CHEMBL15001` contacts `Ala140`, `Gln148`, `Gly184`, `Ile190`, `Ile194`, `Leu139`, `Leu191`, `Met143`, `NAD302`, `Phe185` — hitting the lipophilic pocket entrance **without engaging catalytic `Ser138`/`Tyr151`/`Lys155`**, consistent with a non-specific lipophilic/enolate contact rather than tight-binding inhibition.

---

## 4. Metabolic, Structural-Alert & Assay-Interference Audit

| Risk Domain | Assessment | Severity | Mechanistic Basis & Mitigation |
| :--- | :--- | :---: | :--- |
| **Canonical PAINS** | 0 alerts (prior screen) | Low | Passes Baell/Holloway filters; *false sense of security* |
| **Colloidal aggregation** | Unchecked | **Moderate–High** | Planar (`Fsp3 = 0.105`), 3 aryl rings, `ALogP 4.61`; mandatory **0.01% Triton X-100 / AmpC** counter-screen |
| **Fluorescence / redox interference** | Unchecked | **Moderate** | Conjugated 4-OH-6-Ph-2-pyrone absorbs near UV/blue; **NADH absorbance/fluorescence** readout vulnerable — run orthogonal **LC-MS/MS (`PGE2` -> `15-keto-PGE2`) + DSF thermal shift** (cf. AID `2427`) |
| **Benzylic thioether (`-S-CH2-Ar`)** | **Unprofiled reactive liability** | **High** | CYP/FMO *S*-oxidation (chiral sulfoxide/sulfone) and *S*-debenzylation liberating **free thiol (`3-SH-4-OH-6-Ph-2-pyrone`) + 3-methylbenzylthiol** → GSH trapping, covalent adducts, DILI |
| **Benzylic `m-tolyl` oxidation** | Active metabolite confirmed | **Moderate** | Hydroxylation/oxidation → **`CHEMBL14855`** (`-COOH`), which **retains HIV-1 PR `IC50 = 6.15 uM`** |
| **Aromatic 2-pyrone ring** | Potential ring-opening / chelation | **Moderate** | Unlike tipranavir's saturated C5–C6 dihydropyrone, the aromatic enol-lactone can undergo nucleophilic ring opening by amines/thiols and bidentate metal chelation |
| **PubChem BioAssay promiscuity** | **Data gap (HTTP 429)** | **Unknown** | PubChem API returned `429` both pre-fetched and on retry; pull full AID history for `WMSBSVNHGFBMSQ-UHFFFAOYSA-N` before advancing |

---

## 5. PK / Unbound `Cmax` Math & Safety / Toxicology Audit

### 5.1 Free-Concentration (`Cmax,u`) Feasibility Matrix

`CHEMBL15001` has **zero** human or preclinical PK data, **zero** measured `PPB`, and **zero** measured 15-PGDH `IC50`. Required **total** plasma `Cmax` (`Cmax,tot = Target × IC50 / fu`) across realistic acidic-aryl `fu` bounds (`0.05` = 95% bound; `0.01` = 99% bound; `0.001` = tipranavir-like 99.9% bound):

| Hypothetical 15-PGDH `IC50` | Assumed `fu` (`PPB`) | `Cmax,tot` for `1× IC50,u` | `Cmax,tot` for `5× IC50,u` | HIV-1 PR Margin (`8.54 uM / IC50`) | Feasibility vs. Tipranavir (`77.6–94.8 uM`)* |
| :---: | :---: | :---: | :---: | :---: | :--- |
| `0.10 uM` (optimistic) | 0.05 (95%) | `2.0 uM` | `10.0 uM` | 85.4× | Plausible if high F, low CL |
| `0.10 uM` | 0.01 (99%) | `10.0 uM` | `50.0 uM` | 85.4× | Borderline high exposure |
| `0.10 uM` | 0.001 (99.9%) | `100.0 uM` | `500.0 uM` | 85.4× | Exceeds boosted tipranavir |
| `1.0 uM` (plausible hit) | 0.05 (95%) | `20.0 uM` | `100.0 uM` | **8.5×** | Tight PR & safety margin |
| `1.0 uM` | 0.01 (99%) | **`100.0 uM`** | **`500.0 uM`** | **8.5×** | **Unachievable safely** |
| `1.0 uM` | 0.001 (99.9%) | **`1,000 uM`** | **`5,000 uM`** | **8.5×** | **Infeasible** |
| `8.54 uM` (pyrone-ref scale) | 0.01 (99%) | **`854 uM`** | **`4,270 uM`** | **1.0×** | **Non-viable** |

*\*FDA Aptivus (tipranavir 500 mg + ritonavir 200 mg BID) steady-state `Cmax`: **`77.6 ± 16.6 uM` (males)** and **`94.8 ± 22.8 uM` (females)**, `PPB = 99.9%` (`fu = 0.001`) → **`Cmax,u = 77.6 nM` (M) / `94.8 nM` (F)**.*

### 5.2 AMES / hERG / DILI / QT / Coagulation & On-Target Aging Risks

- **Hepatotoxicity (DILI) — HIGH (class risk):** Tipranavir (`CHEMBL222559`) carries a **US FDA Boxed Warning for clinical hepatitis and fatal hepatic decompensation** (`drug_warning` in ChEMBL). Combined with `CHEMBL15001`'s benzylic thioether reactive-metabolite risk, **hepatocyte cytotoxicity + GSH adduct trapping** are non-negotiable gates.
- **Bleeding / Coagulation / VKOR / CYP2C9 — HIGH (class risk):** Tipranavir carries a **second US FDA Boxed Warning for fatal/non-fatal intracranial hemorrhage (ICH)** and inhibits human platelet aggregation *in vitro*. Structurally, 4-hydroxy-2-pyrones also bioisosterically mimic **4-hydroxycoumarins (warfarin/phenprocoumon)**, flagging **VKOR inhibition, platelet aggregation, and CYP2C9 TDI/DDI** liabilities.
- **hERG / QT / AMES — UNPROFILED (moderate prior):** Tipranavir tested **Ames-negative**, showed **no clinical QT prolongation**, and inhibited hERG at `IC50 = 2.9 uM` (`2,900 nM`), yielding a **`30.6–37.4×` free-`Cmax` safety margin** (`2,900 / 94.8 = 30.6×` F; `2,900 / 77.6 = 37.4×` M) — *barely* clearing the 30× Redfern benchmark only because of 99.9% PPB. `CHEMBL15001` has **no** AMES, hERG, or micronucleus data and must be tested directly (plus metabolically activated `+S9` Ames for thioether/pyrone metabolites).
- **15-PGDH Target-Class Chronic-Dosing Liability:** While acute/intermittent 15-PGDH blockade rejuvenates aged muscle, heart, and cartilage (`PMID:33303683`, `PMID:40513560`, `PMID:39952309`, `PMID:42228536`, `PMID:43017731`; clinical benchmark `MF-300`: Phase 1 `NCT07613684` COMPLETED, Phase 2b sarcopenia `NCT07921420`), ***HPGD* is a validated colon tumor suppressor** (`PMID:16880406`). `SW033291` **enhances colon cancer metastasis via EMT upregulation** (`PMID:36288851`). Moreover, human biallelic *HPGD* loss-of-function causes **primary hypertrophic osteoarthropathy (PHO / pachydermoperiostosis)** (digital clubbing, periostosis, pachydermia). Thus, **lifelong chronic systemic inhibition is contraindicated**; only **pulse, short-course, or localized (e.g., intra-articular/topical)** regimens with cancer-excluded elderly cohorts are translationally viable.

---

## 6. Consolidated FTO & Liability Summary Table

| Pillar | Status | Verdict Impact | Required Gate / Decision Trigger |
| :--- | :--- | :--- | :--- |
| CoM Patent FTO | Expired 1990s patents; 1996 prior art | Neutral / Low CoM IP value | Cannot patent `CHEMBL15001` CoM; redesign core if IP required |
| MoU Patent FTO | Active Stanford filings (`WO2020252146A1`, `WO2021252936`) | **High Risk** | Legal claim-chart review of granted US/EP aging claims |
| 15-PGDH Potency / Validation | Computational only; `0` wet-lab points; catalog `7.94 uM` ref | **High Risk** | Enzymatic `IC50` (NAD+ + PGE2) + `0.01%` Triton + DSF + LC-MS/MS; **kill if `IC50 > 1 uM`** |
| Off-Target Selectivity | `>=0.70` analogs reach `260 nM` HIV-1 PR (`33×`); active metabolite | **High Risk** | Counter-screen **HIV-1 PR, BACE1, Cathepsin D, Renin, AKR1C/SDRs, VKOR** |
| ADMET / Reactive Metabolite | `-S-CH2-Ar`, `ALogP 4.61`, ~99.7% ionized, zero PK/PPB | **High Risk** | Human/mouse PPB (`fu`), MLM/HLM `t1/2`, **GSH/KCN trapping**, CYP2C9/3A4 IC50/TDI |
| Safety (`AMES/hERG/DILI/ICH`) | Zero data; tipranavir FDA boxed warnings (DILI + ICH) | **High Risk** | Ames (±S9), hERG patch-clamp (`>30× Cmax,u`), platelet aggregation, HepG2/primary hep cytotoxicity |
| Oncology / PHO (On-Target) | *HPGD* tumor suppressor (`PMID:16880406`); EMT (`PMID:36288851`); PHO | **Moderate–High** | Pulse/localized PK paradigm only; exclude adenoma/CRC history |

---

## 7. Actionable Red-Team Go/No-Go Criteria

1. **Immediate Low-Cost Triage (before any analog campaign):** Clear PubChem CID/AID promiscuity (retry outside 429 window) and run **detergent-controlled human 15-PGDH enzymatic assay (`±0.01%` Triton X-100) + orthogonal LC-MS/MS + DSF (`ΔTm`)**. **Hard kill if `IC50 > 1.0 uM` or detergent-sensitive** (especially against `SW033291` `Ki = 0.1 nM` and `MF-300` `IC50 ≈ 0.8 nM`).
2. **If `IC50 <= 1.0 uM`:** Immediately profile `PPB` (`fu`), `HLM/MLM` stability + **GSH trapping** (specifically checking sulfoxide, sulfone, free-thiol, and `CHEMBL14855` acid), **platelet aggregation / VKOR**, **CYP2C9/3A4**, **HIV-1 PR + human aspartyl protease panel**, **Ames ±S9**, and **hERG**.
3. **Strategic Redesign Recommendation:** Do **not** develop `CHEMBL15001` as a drug candidate; treat it strictly as a disposable tool hit. If validated, **replace the benzylic thioether (`-S-CH2-`) and aromatic 4-OH-2-pyrone core** with a metabolically robust, lower-acidity, higher-`Fsp3` bioisostere to shed DILI/ICH/VKOR/HIV-PR liabilities and unlock fresh CoM patentability while navigating Stanford's MoU estate via localized or pulse delivery.