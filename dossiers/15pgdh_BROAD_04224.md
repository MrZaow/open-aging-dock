# OpenAgingLab Tier 1 Primary Audit: Talniflumate (`BROAD_04224`) vs. 15-PGDH (`CHEMBL1293255`)

**Verdict:** `REJECTED_CLINICAL_SAFETY`  
**Regimen Classification:** `REJECTED_CLINICAL_SAFETY` (Unsuitable for chronic daily **or** pulsed longevity repurposing)  
**Target:** 15-Hydroxyprostaglandin dehydrogenase [NAD(+)] (`15-PGDH` / `HPGD`, `CHEMBL1293255`, UniProt `P15428`, EC `1.1.1.141`)  
**Candidate:** Talniflumate (`CHEMBL1081506`, CAS `66898-62-2`, phthalidyl ester prodrug of niflumic acid `CHEMBL63323`, CAS `4394-00-7`)

---

## 1. Executive Summary & Docking Assessment

Talniflumate (`consensus_kcal = -10.115`; `conf1 = -10.269`, `conf2 = -9.961`; `max_tanimoto = 0.2262`; `QED = 0.6141`; 15 contacts / 4 polar including `GLN148_A`, `GLY184_A`, `ILE190_A`, `ILE194_A`, `ILE210_A`, `LEU139_A`, `LEU191_A`, `MET143_A`, `MET213_A`, `NAD302_A`) fails translational repurposing across **four independent axes**:

1. **Prodrug Docking Artifact:** Talniflumate is a rapidly esterase-hydrolyzed **phthalidyl ester prodrug** of **niflumic acid** (`CHEMBL63323`). Human PK studies monitor niflumic acid rather than intact talniflumate (`PMID:27879193`, `PMID:19010744`); the docked intact ester (`ALogP = 4.87`, 3 aromatic rings) represents a negligibly circulating species in vivo.
2. **Lack of True Target Novelty & Extreme Potency Deficit:** While talniflumate itself lacks curated `CHEMBL1293255` entries, its active metabolite niflumic acid is **already reported** to inhibit human NAD⁺-dependent 15-PGDH weakly with **IC₅₀ = 58 µM** (`0.058 mM`; Cho & Tai, 2002, `PMID:12468268`, curated in BRENDA) — **~580,000-fold weaker** than benchmark nanomolar 15-PGDH inhibitors such as **SW033291** (`Ki ≈ 0.1 nM`, `PMID:26068857`) and ChEMBL leaders (`CHEMBL6151495`, `IC50 = 0.05 nM`).
3. **Mechanistic Paradox & Unbound Exposure Disconnect:** Niflumic acid blocks **COX-2** (`IC50 = 0.1–0.92 µM`; `PMID:7947975`, `CHEMBL1909046`) **63–580× more potently** than 15-PGDH (`58 µM`), resulting in net **PGE₂ suppression** rather than the pro-regenerative PGE₂ elevation sought via 15-PGDH inhibition. At a standard `370 mg` oral dose, unbound niflumic acid `Cmax,u` (`10–102 nM`) sits **571–5,707× below** the 15-PGDH `IC50`.
4. **Disqualifying Chronic Safety & DDI Profile:** Beyond systemic NSAID class risks (GI ulceration/bleeding, acute kidney injury, cardiovascular thrombotic events), chronic dosing of this **CF₃-containing arylamine** releases ionized fluoride and causes **documented human iatrogenic skeletal fluorosis / osteosclerosis** (`PMID:107572`, `PMID:7379406`, `PMID:2260035`), compounded by **potent UGT1A9 inhibition** (`Ki = 0.10–0.40 µM`, `PMID:21245288`).

---

## 2. Compound Identity, Physicochemistry & Access

| Property | Talniflumate (Prodrug / Docked) | Niflumic Acid (Active Metabolite) |
| :--- | :--- | :--- |
| **ChEMBL ID** | `CHEMBL1081506` | `CHEMBL63323` |
| **CAS Number** | `66898-62-2` | `4394-00-7` |
| **Formula / MW** | `C21H13F3N2O4` / `414.34 g/mol` | `C13H9F3N2O2` / `282.22 g/mol` |
| **ALogP / PSA / QED** | `4.87` / `77.52 Å²` / `0.61` (`Ro5 = 0`) | `3.54` / `62.22 Å²` / `0.90` (`Ro5 = 0`) |
| **HBD / HBA / RotB** | `1` / `6` / `4` | `2` / `3` / `3` |
| **Canonical SMILES** | `O=C1OC(OC(=O)c2cccnc2Nc2cccc(C(F)(F)F)c2)c2ccccc21` | `O=C(O)c1cccnc1Nc1cccc(C(F)(F)F)c1` |
| **Regulatory Status** | Not FDA/EMA-approved; ChEMBL `max_phase 2.0` (`withdrawn_flag: false`). Historically **Rx-only** in Argentina (`Somalgen®`) & South Korea (`Flumagen®`/`Somalgen®`). Genaera CF Phase II (`MSI-1995`) discontinued (`PMID:15202731`). | Approved regionally as Rx NSAID (e.g., France `Nifluril®` 250 mg capsules, ANSM SmPC); not FDA-approved. |
| **OTC / Lab Access** | **No OTC availability**; regional Rx generics only (South Korea). Widely sold for research use (Cayman: ~\$42/5 mg, \$79/10 mg, \$183/25 mg, \$343/50 mg; MCE: ~\$89/10 mg; Sigma-Aldrich ≥98% HPLC 25 mg). | **No OTC oral systemic** (regional Rx). Inexpensive chemical/API standard globally. |

*(Note: Task SMILES specifies a single `(R/S)` stereocenter `[C@H]` at the phthalidyl carbon; commercial talniflumate is the racemic ester, and stereochemical identity is rapidly erased upon esterase cleavage.)*

---

## 3. Target Novelty, Pharmacology & Selectivity Matrix

- **PubMed / EuropePMC Novelty:** The pre-fetched empty novelty query missed the **active metabolite**. Cho & Tai (2002, `PMID:12468268`) screened NSAIDs against human NAD⁺-dependent 15-PGDH (`EC 1.1.1.141`) and documented **niflumic acid IC₅₀ = 0.058 mM (58 µM)** (BRENDA entry). Conversely, in a panel study evaluating recombinant 15-PGDH vs. PTGR1/LTB₄DH (`PMID:11688989`, 2001), classical NSAIDs showed poor 15-PGDH inhibition relative to PTGR1, underscoring weak non-specific fenamate activity. A >160k-compound qHTS (`PMID:21072165`, 2010) and subsequent medicinal chemistry yielded potent selective probes (`SW033291`, `PMID:26068857`, `Ki ≈ 0.1 nM`; ChEMBL `CHEMBL4061483`, `Ki = 0.1 nM`), rendering the 58 µM niflumic acid signal **>5×10⁵-fold inferior**.
- **ChEMBL (`CHEMBL1293255`) Direct Records:** `0` curated rows for talniflumate and `0` for niflumic acid.
- **Representative Off-Target & Primary Pharmacology:**

| Target / Pathway | Entity / ChEMBL ID | Species | Potency (Metric) | Source |
| :--- | :--- | :--- | :--- | :--- |
| **15-PGDH (`HPGD`)** | Niflumic acid (`CHEMBL63323`) | Human | **IC₅₀ = 58 µM** (`58,000 nM`) | `PMID:12468268` (BRENDA) |
| **15-PGDH (Benchmark)** | `SW033291` / `CHEMBL4061483` | Human | **Ki ≈ 0.1 nM** | `PMID:26068857` / `CHEMBL4049436` |
| **15-PGDH (Top ChEMBL)** | `CHEMBL6151495` | Human | **IC₅₀ = 0.05 nM** (`pChEMBL 10.30`) | `CHEMBL6115043` |
| **COX-2 (`PTGS2`)** | Niflumic acid | Human | **IC₅₀ = 0.1 µM** (`100 nM`) | `PMID:7947975` (Barnett 1994) |
| **COX-2 (`CHEMBL230`)** | Niflumic acid | Human | **IC₅₀ = 918 nM** (`pChEMBL 6.04`) | `CHEMBL1909046` (DrugMatrix) |
| **COX-2 (`CHEMBL230`)** | Niflumic acid / Talniflumate | Human | **AC₅₀ = 9.4 µM** / `>30 µM` | `CHEMBL5291721` (`PMID:37468498`) |
| **COX-1 (`PTGS1`)** | Niflumic acid | Human | **IC₅₀ = 16 µM** (`PMID:7947975`) / **1.06 µM** | `CHEMBL1909046` (DrugMatrix) |
| **UGT1A9 (DDI)** | Niflumic acid | Human | **Ki = 0.10–0.40 µM** (mixed) | `PMID:21245288` (Miners 2011) |
| **UGT1A1 / UGT2B15** | Niflumic acid | Human | **Ki = 14–18 µM** / **~62 µM** (`UGT1A1 IC₅₀ 53 µM`) | `PMID:21245288` / `CHEMBL1287617` |
| **HLM MPA Glucuronidation** | Niflumic acid | Human | **IC₅₀ = 8.0 µM** | `CHEMBL63323` (`CHEMBL612545`) |
| **Transthyretin (`CHEMBL3194`)** | Niflumic acid | Human | **Kd = 260–592 nM**; **IC₅₀ = 289 nM** | ChEMBL |
| **GPR35 (`CHEMBL1293267`)** | Niflumic acid | Human | **EC₅₀ = 1.11–1.15 µM**; **Ki = 3.61 µM** | ChEMBL |
| **TEAD4 (`CHEMBL4295828`)** | Niflumic acid | Human | **IC₅₀ = 5.9 µM** (`Kd = 28 µM`) | ChEMBL |
| **DHODH (`CHEMBL1966`)** | Niflumic acid | Human | **IC₅₀ = 17 µM** | ChEMBL |
| **CaCC / TMEM16A & GCNT3** | Talniflumate / Niflumic acid | Human/Mouse | Known pleiotropic modulators | `PMID:40568930`, `PMID:37996891` |
| **ASCT2 / NLRP3** | Talniflumate | Mouse PD model | Pathway disruption reported | `PMID:36873178` |
| **hERG (`CHEMBL240`)** | Talniflumate & Niflumic acid | Human | **AC₅₀ > 30 µM** (membrane filtration) | `CHEMBL5291721` (`PMID:37468498`) |
| **BSEP / MRP2–4** | Talniflumate | Human (Sf9/Sf21) | **IC₅₀ > 133 µM** (BSEP Sf21 `>1,000 µM`) | ChEMBL (`CHEMBL6020`/`5748`/`5918`/`1743128`) |

*(Note: qHTS ChEMBL flags on niflumic acid also include CYP1A2 `5.0 µM` [`CHEMBL3356`], CYP3A4 `7.9–20.0 µM` [`CHEMBL340`], and CYP2C9 `31.6 µM` [`CHEMBL3397`]; PK GWAS in 23 Korean volunteers linked `CYP2C9 rs17847036` and `ABCA4 rs11165069` to talniflumate/niflumic acid exposure [`PMID:32095470`].)*

**Pathway Contradiction:** Even if niflumic acid engaged 15-PGDH weakly, **COX-2 inhibition (IC₅₀ 0.1–0.92 µM) dominates by 63–580-fold**, depleting upstream PGH₂/PGE₂ synthesis rather than stabilizing PGE₂ levels.

---

## 4. Human Oral PK, Bioavailability & Free-Concentration (`Cmax,u`) Math

- **Solubility & Absorption:** Talniflumate is **practically insoluble** in water across pH 1.2–6.8 without surfactant; even with 2% Tween 80, dissolution reaches `54%` at pH 4.0, `15%` at pH 1.2, and only `0.5%` at pH 6.0 (`PMID:21327911`). Food or co-administered `1 g Mg(OH)₂` increases niflumic acid `Cmax` **2.0-fold**, `AUCinf` **1.9-fold**, and absorption rate **2.8-fold** (`PMID:21327911`). Formulation optimization (e.g., lipid/amorphous dispersion or alkaline micro-environment) could raise bioavailability of *niflumic acid*, but **cannot prevent esterase cleavage** of the phthalidyl prodrug or fix its poor 15-PGDH potency.
- **Core Human PK Parameters (active metabolite niflumic acid):** High systemic availability approaching `~100%` for oral niflumic acid preparations, total clearance **`CL ≈ 45 mL/min`**, terminal half-life **`t₁/₂ ≈ 2 h`**, small volume of distribution **`Vd ≈ 0.12 L/kg`** (`PMID:6852999`, Houin et al. 1983, `n = 12`). Because `t₁/₂ ≈ 2 h`, maintaining steady-state trough coverage would require frequent dosing.
- **Plasma Protein Binding (PPB) & `fu`:** Niflumic acid is a weak acid strongly bound to plasma proteins (primarily albumin). ANSM `Nifluril®` 250 mg SmPC specifies **PPB >90%** (`fu < 0.10`); no single high-precision human equilibrium-dialysis `fu` constant is reported in standard abstracts retrieved, so free exposure is bracketed across `fu = 0.10` (upper SmPC bound) through `0.02–0.01` (`98–99%` bound, typical for lipophilic fenamates).
- **BBB / CNS Penetration:** No human CSF/brain PK data confirm intact talniflumate CNS exposure. For ionized niflumic acid (`Vd = 0.12 L/kg`, PPB `>90–99%`), extracellular restriction implies very low free CNS penetration (despite preclinical mouse Parkinson's efficacy attributed to talniflumate modulating ASCT2/NLRP3 in `PMID:36873178`).

### Quantitative Free-Concentration Comparison vs. 15-PGDH (`IC₅₀ = 58 µM`)

*(Using MW niflumic acid = `282.22 g/mol`; `1 µg/L = 3.543 nM`.)*

| Regimen / Scenario | Total `Cmax` (NFA) | Assumed `fu` | `Cmax,u` (nM / µM) | `Cmax,u / IC₅₀` (`58 µM`) | Fold Below 15-PGDH `IC₅₀` | `Cmax,u / UGT1A9 Ki` (`0.10–0.40 µM`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **370 mg Talniflumate** (`Somalgen®`, `PMID:27879193`)¹ | `286.8 µg/L` (`1.02 µM`) | `0.10` (SmPC bound) | `101.6 nM` (`0.10 µM`) | `0.00175` | **571× below** | `0.25–1.0×` |
| **370 mg Talniflumate** (`Somalgen®`, `PMID:27879193`)¹ | `286.8 µg/L` (`1.02 µM`) | `0.02` (`98%` PPB) | `20.3 nM` (`0.02 µM`) | `0.00035` | **2,854× below** | `0.05–0.20×` |
| **370 mg Talniflumate** (`Somalgen®`, `PMID:27879193`)¹ | `286.8 µg/L` (`1.02 µM`) | `0.01` (`99%` PPB) | `10.2 nM` (`0.01 µM`) | `0.00018` | **5,707× below** | `0.03–0.10×` |
| **740 mg Talniflumate** (~2× scaled; `PMID:32095470`)² | `~574 µg/L` (`~2.03 µM`) | `0.01–0.10` | `20.3–203.3 nM` | `0.00035–0.0035` | **285–2,854× below** | `0.05–2.0×` |
| **Oral NFA ceiling** (`35 mg/L` ref. upper range)³ | `35,000 µg/L` (`124.0 µM`) | `0.01–0.02` | `1.24–2.48 µM` | `0.021–0.043` | **23–47× below** | `3.1–24.8×` |

¹Test `Flumagen®` 370 mg: `Cmax = 290.7 ± 199 µg/L` (`1.03 µM`), `AUClast = 1,154 ± 643 µg·h/L` vs. ref `Somalgen®` `AUClast = 1,151 ± 577 µg·h/L`.  
²Approximate linear doubling from 370 mg; note `Mg(OH)₂` co-administration doubles exposure further (`PMID:21327911`), still leaving `Cmax,u` **>140–1,400×** below `58 µM`.  
³Reference therapeutic/high-dose niflumic acid compendium range (`2–35 mg/L` = `7.1–124 µM` total); even at the `35 mg/L` ceiling and permissive `fu = 0.10`, `Cmax,u = 12.4 µM` remains `4.7×` below `58 µM` while severely saturating COX-2 and UGT1A9.

---

## 5. Clinical Safety, DDI & Clinical Trials Summary

| Safety Domain | Finding & Quantitative / Clinical Evidence | Risk Severity |
| :--- | :--- | :--- |
| **Chronic Skeletal Fluorosis (`CF₃` liability)** | Each `250 mg` niflumic acid dose carries **~50 mg fluorine** (`3 F/mol`). Metabolic defluorination releases F⁻ causing **axial osteosclerosis, hyperosteoidosis, and elevated bone/urine fluoride**: 2 RA patients (8.5–10 yr, `PMID:107572`), 35F RA patient (`PMID:7379406`), 86M (500 mg/day × 20 yr with severe renal insufficiency, `PMID:2260035`). | **CRITICAL (Chronic disqualifier)** |
| **NSAID GI / Renal / CV Class Toxicity** | Preferential COX-2 / COX-1 inhibition suppresses mucosal and renal prostaglandins, risking GI ulceration/bleeding, AKI, hyperkalemia, and CV thrombotic events (systemic NSAID class carries FDA boxed warnings, though talniflumate itself is not FDA-approved). Renal impairment also worsens F⁻ accumulation (`PMID:2260035`). | **HIGH** |
| **Drug–Drug Interactions (`UGT1A9`)** | Potent selective mixed inhibition of **human UGT1A9 (`Ki = 0.10–0.40 µM`, `PMID:21245288`)**; alters clearance of propofol, acetaminophen, mycophenolic acid (`IC₅₀ 8.0 µM`), and UGT1A9 substrates. Inhibits UGT1A1 (`14–18 µM`) and UGT2B15 (`~62 µM`) at higher levels. | **HIGH** |
| **Hepatotoxicity / DILI & Transporters** | No major direct BSEP/MRP2/MRP3/MRP4 vesicle inhibition for talniflumate (`IC₅₀ > 133 µM`, BSEP Sf21 `>1,000 µM`). However, carboxylic acid NSAIDs form potentially reactive **acyl glucuronides**, contributing to idiosyncratic DILI/hypersensitivity risk. | **MODERATE** |
| **hERG / Cardiotoxicity** | Both talniflumate & niflumic acid: **`KCNH2/hERG AC₅₀ > 30 µM`** (`CHEMBL5291721`, `PMID:37468498`). No high-affinity hERG blockade signal. | **LOW (hERG)**; **HIGH (NSAID CV)** |
| **Active / Recent Clinical Trials** | `NCT06777537` (Phase 4 breast cancer neoadjuvant chemo ± talniflumate, Shandong Univ., `NOT_YET_RECRUITING`); `NCT02384928` (completed sciatica/Shinbaro, phase NA); `NCT05761015` (Phase 4 OA, niflumic acid, `RECRUITING`). No aging/longevity or 15-PGDH trials exist. | **No longevity precedent** |

---

## 6. Clinical Repurposing Audit Checklist

1. **PubMed Novelty:** Active metabolite niflumic acid is **already published** as a weak `58 µM` 15-PGDH inhibitor (`PMID:12468268`). Not novel.
2. **Oral Bioavailability & Delivery:** Intact talniflumate is poorly soluble (`0%` aqueous dissolution without surfactant, `PMID:21327911`) and rapidly cleaved by esterases to niflumic acid (~100% oral availability for niflumic acid preparations, `PMID:6852999`; `t₁/₂ ≈ 2 h`, PPB `>90–99%`). Formulation changes cannot stabilize the prodrug for systemic 15-PGDH binding or rescue its weak potency.
3. **Clinical PK / Dose Realism:** Unbound niflumic acid `Cmax,u` (`10–102 nM` at 370 mg) is **571–5,707× below** 15-PGDH `IC₅₀` (`58 µM`), while already engaging COX-2 and UGT1A9.
4. **Regimen & Safety Fit:** **`REJECTED_CLINICAL_SAFETY`** — unacceptable chronic toxicity (iatrogenic skeletal fluorosis, NSAID GI/renal/CV risks, potent UGT1A9 DDI) and inverted PGE₂ pharmacology (COX inhibition > 15-PGDH inhibition).
5. **Lab & OTC Access:** Talniflumate CAS `66898-62-2` (research reagents \$42–\$343; regional Rx-only, **no OTC**); niflumic acid CAS `4394-00-7` (regional Rx-only NSAID, **no OTC oral systemic**).

---

## 7. Verified Citations & Database Identifiers

- `PMID:12468268` (`10.1054/plef.2002.0457`) — Cho & Tai (2002), *Prostaglandins Leukot Essent Fatty Acids*: 15-PGDH inhibition by NSAIDs (BRENDA: niflumic acid `0.058 mM`).
- `PMID:26068857` (`10.1126/science.aaa2340`) — Zhang et al. (2015), *Science*: SW033291 15-PGDH inhibitor benchmark.
- `PMID:21072165` (`10.1371/journal.pone.0013719`) — 2010 qHTS of >160k compounds for human 15-PGDH.
- `PMID:11688989` (`10.1006/bbrc.2001.5841`) — 2001 NSAIDs vs. recombinant 15-PGDH & PG-LXR/LTB₄DH.
- `PMID:7947975` (`10.1016/0167-4838(94)90148-1`) — Barnett et al. (1994), *BBA*: human COX-2 (`0.1 µM`) / COX-1 (`16 µM`).
- `PMID:27879193` (`10.5414/cp202707`) — 2017 Korean bioequivalence of 370 mg talniflumate (`Flumagen®`/`Somalgen®`).
- `PMID:21327911` (`10.1007/s00228-010-0980-5`) — 2011 pH-dependent dissolution & `Mg(OH)₂` interaction (740 mg talniflumate).
- `PMID:19010744` (`10.1016/j.jchromb.2008.10.010`) — 2008 LC-MS assay for niflumic acid post-talniflumate.
- `PMID:32095470` (`10.12793/tcp.2017.25.4.166`) — 2017 GWAS of 740 mg talniflumate PK (`ABCA4`, `CYP2C9`).
- `PMID:6852999` — Houin et al. (1983): human niflumic acid PK (`CL 45 mL/min`, `t₁/₂ ≈ 2 h`, `Vd 0.12 L/kg`).
- `PMID:21245288` (`10.1124/dmd.110.037036`) — Miners et al. (2011), *Drug Metab Dispos*: UGT1A9 inhibition (`Ki 0.10–0.40 µM`).
- `PMID:107572`, `PMID:7379406` (`10.1097/00003086-198005000-00048`), `PMID:2260035` — Iatrogenic skeletal fluorosis from chronic niflumic acid.
- `PMID:37468498` (`10.1038/s41467-023-40064-9`) — Preclinical secondary pharmacology (`CHEMBL5291721`: hERG `>30 µM`).
- `PMID:36873178`, `PMID:37996891`, `PMID:40568930`, `PMID:15202731` — ASCT2/NLRP3 PD, GCNT3/PDAC, chloride channels, Genaera CF development.
- ChEMBL: `CHEMBL1293255` (`P15428`), `CHEMBL1081506`, `CHEMBL63323`, `CHEMBL1909046`, `CHEMBL4061483`, `CHEMBL6151495`, `CHEMBL4049436`, `CHEMBL6115043`. Trials: `NCT06777537`, `NCT02384928`, `NCT05761015`.